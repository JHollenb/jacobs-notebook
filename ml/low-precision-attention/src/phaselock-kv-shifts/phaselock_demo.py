"""PhaseLock cache-shift demo: re-rotating a BF16 key cache versus the immutable integer-phase ring.

One explicit decode consumer runs Qwen2.5-1.5B-Instruct's own modules (embedding, projections,
norms, MLPs, head) one token at a time. Only the K/V cache policy differs between arms; all arms
use the same attention code (sink and window scores in one FP32 softmax):

  reference      raw keys, rotated at read every step (pristine sliding-window reference)
  rerotate_bf16  rotated keys; every shift rewrites each surviving key by -1 position, BF16 math
  rerotate_fp32  the same with FP32 rotation math, BF16 storage
  ring           PhaseLock: a key is rotated once at its absolute position on the 2^32 integer
                 phase ring and never rewritten; a shift moves a head pointer and an origin

Per arm it measures K/V bytes changed and CUDA kernels per shift, decode ms/token at window
1,024 (real stream) and 32,768 (synthetic full cache), steady NLL on WikiText-2 test, top-1
agreement with the reference, and whether save -> new process -> restore reproduces the next
logits bit for bit. `run` does all of it; `resume` is the restarted process it spawns.
"""
from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import io
import json
import os
import subprocess
import sys
import time
from pathlib import Path

os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import numpy as np
import torch
import torch.nn.functional as F
from safetensors.torch import load_file, save_file

MODEL = ("Qwen/Qwen2.5-1.5B-Instruct", "989aa7980e4cf806f80c7fef2b1adb7bc71aa306")
DATA = ("wikitext", "b08601e04326c79dfdd32d625aee71d232d685c3", "wikitext-2-raw-v1/test-*.parquet")
INPUT_SHA_20K = "0b79a8e8eaabaa2bc731ceaf7b10db9679b6fb892afebf87b0d921aa2e7185da"  # the paper's stream
ARMS = ("reference", "rerotate_bf16", "rerotate_fp32", "ring")
SINKS = 4
BF16 = torch.bfloat16


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rotate_half(x):
    h = x.shape[-1] // 2
    return torch.cat((-x[..., h:], x[..., :h]), dim=-1)


def rope(x, cos, sin, math=torch.float32):
    x = x.to(math)
    return x * cos.to(math) + rotate_half(x) * sin.to(math)


def phase_table(inv_freq, count, law, device):
    """cos/sin [count, dim] for positions 0..count-1. `float`: fp64 angle p*inv_freq.
    `int`: PhaseLock law, angle (p * F_c) mod 2^32 with F_c = rint(inv_freq_c / 2pi * 2^32)."""
    pos = np.arange(count, dtype=np.int64)[:, None]
    if law == "float":
        angle = pos.astype(np.float64) * inv_freq[None]
    else:
        omega = np.rint(inv_freq / (2 * np.pi) * 2.0**32).astype(np.int64)
        angle = ((pos * omega[None]) & (2**32 - 1)).astype(np.float64) * (2 * np.pi / 2.0**32)
    both = lambda a: torch.as_tensor(np.concatenate([a, a], -1), dtype=torch.float32, device=device)
    return both(np.cos(angle)), both(np.sin(angle))


class Qwen:
    def __init__(self, model):
        cfg = model.config
        self.model, self.m, self.layers = model, model.model, model.model.layers
        self.n_heads, self.n_kv = cfg.num_attention_heads, cfg.num_key_value_heads
        self.dim = getattr(cfg, "head_dim", None) or cfg.hidden_size // cfg.num_attention_heads
        self.groups, self.scale = self.n_heads // self.n_kv, self.dim ** -0.5
        self.device = next(model.parameters()).device
        rot = self.m.rotary_emb
        assert rot.inv_freq.dtype == torch.float32 and float(getattr(rot, "attention_scaling", 1.0)) == 1.0
        self.inv_freq = rot.inv_freq.detach().cpu().double().numpy()


def attend(qm, qs, qw, ks, vs, kw, vw):
    """Sink keys scored with the sink-frame query, window keys with the window-frame query;
    one FP32 softmax over both; GQA by broadcast. Returns [1, heads * dim]."""
    G, D = qm.groups, qm.dim
    ss = qs.view(qm.n_kv, G, 1, D) @ ks[:, None].transpose(-1, -2)
    sw = qw.view(qm.n_kv, G, 1, D) @ kw[:, None].transpose(-1, -2)
    p = torch.softmax(torch.cat([ss, sw], -1).float() * qm.scale, -1).to(BF16)
    ns = ks.shape[1]
    return (p[..., :ns] @ vs[:, None] + p[..., ns:] @ vw[:, None]).reshape(1, -1)


class Cache:
    """One arm's K/V store: per layer [kv_heads, SINKS + window, dim] BF16 for K and for V."""

    def __init__(self, qm, arm, window, tables):
        self.qm, self.arm, self.W, self.cap = qm, arm, window, SINKS + window
        shape = (qm.n_kv, self.cap, qm.dim)
        self.k = [torch.zeros(shape, dtype=BF16, device=qm.device) for _ in qm.layers]
        self.v = [torch.zeros(shape, dtype=BF16, device=qm.device) for _ in qm.layers]
        self.n = 0        # tokens consumed
        self.head = 0     # ring: physical window slot of the oldest key
        self.origin = 0   # shifts so far (ring: the integer origin; nothing else moves)
        self.cos, self.sin = tables["int" if arm == "ring" else "float"]
        if arm.startswith("rerotate"):
            math = BF16 if arm == "rerotate_bf16" else torch.float32
            back = -qm.inv_freq  # rotate by -1 position
            c = torch.as_tensor(np.concatenate([np.cos(back)] * 2), device=qm.device, dtype=math)
            s = torch.as_tensor(np.concatenate([np.sin(back)] * 2), device=qm.device, dtype=math)
            self.twiddle = (c, s, math)

    def shift(self):
        self.origin += 1
        if self.arm == "ring":
            self.head = (self.head + 1) % self.W
            return
        for k, v in zip(self.k, self.v):
            if self.arm == "reference":
                k[:, SINKS:-1] = k[:, SINKS + 1:].clone()
            else:
                c, s, math = self.twiddle
                k[:, SINKS:-1] = rope(k[:, SINKS + 1:], c, s, math).to(BF16)
            v[:, SINKS:-1] = v[:, SINKS + 1:].clone()

    def forward(self, token):
        qm, n = self.qm, self.n
        local = min(n, self.cap - 1)                 # query position in the sliding frame
        if self.arm == "ring":
            slot = n if n < self.cap else SINKS + (self.head + self.W - 1) % self.W
            kpos, qwpos = n, n                       # absolute positions
        else:
            slot, kpos, qwpos = local, local, local
        ns = min(n + 1, SINKS)
        L = min(n + 1, self.cap)
        ck, sk = self.cos[kpos:kpos + 1], self.sin[kpos:kpos + 1]
        cs, ss = self.cos[local:local + 1], self.sin[local:local + 1]
        cw, sw = self.cos[qwpos:qwpos + 1], self.sin[qwpos:qwpos + 1]
        x = qm.m.embed_tokens(torch.tensor([token], device=qm.device))
        for i, layer in enumerate(qm.layers):
            att, K, V = layer.self_attn, self.k[i], self.v[i]
            h = layer.input_layernorm(x)
            q = att.q_proj(h).view(qm.n_heads, 1, qm.dim)
            k = att.k_proj(h).view(qm.n_kv, qm.dim)
            V[:, slot] = att.v_proj(h).view(qm.n_kv, qm.dim)
            if self.arm == "reference":
                K[:, slot] = k
                keys = rope(K[:, :L], self.cos[:L], self.sin[:L]).to(BF16)
            else:
                K[:, slot] = rope(k, ck, sk).to(BF16)
                keys = K[:, :L]
            qs = rope(q, cs, ss).to(BF16)
            qw = qs if qwpos == local else rope(q, cw, sw).to(BF16)
            x = x + att.o_proj(attend(qm, qs, qw, keys[:, :ns], V[:, :ns], keys[:, ns:L], V[:, ns:L]))
            x = x + layer.mlp(layer.post_attention_layernorm(x))
        self.n += 1
        return qm.model.lm_head(qm.m.norm(x))[0]

    def step(self, token):
        if self.n >= self.cap:
            self.shift()
        return self.forward(token)

    def snapshot(self):
        return [(k.clone(), v.clone()) for k, v in zip(self.k, self.v)]

    def changed(self, before):
        """Bytes and slot rows (per layer, per K or V) that differ from `before`."""
        nbytes = rows = 0
        for (kb, vb), k, v in zip(before, self.k, self.v):
            for a, b in ((kb, k), (vb, v)):
                d = a.view(torch.uint8) != b.view(torch.uint8)
                nbytes += int(d.sum())
                rows += int(d.any(-1).any(0).sum())
        return {"bytes": nbytes, "rows": rows, "rows_total": 2 * len(self.k) * self.cap}


def kernels(fn):
    from torch.profiler import ProfilerActivity, profile
    torch.cuda.synchronize()
    with profile(activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA]) as prof:
        t0 = time.perf_counter_ns()
        fn()
        torch.cuda.synchronize()
        wall = time.perf_counter_ns() - t0
    ev = [e for e in prof.events() if e.device_type == torch.autograd.DeviceType.CUDA]
    return {"cuda_kernels": len(ev), "cuda_time_us": float(sum(e.device_time_total for e in ev)),
            "wall_us_profiled": wall / 1e3}


@torch.inference_mode()
def steady(qm, arm, window, tables, token, steps):
    """Synthetic full cache (seeded normal K/V): one profiled shift, one profiled step, then
    timed decode steps. Loss is meaningless here; this panel is cost only."""
    cache = Cache(qm, arm, window, tables)
    g = torch.Generator(device=qm.device).manual_seed(0)
    for k, v in zip(cache.k, cache.v):
        k.normal_(generator=g)
        v.normal_(generator=g)
    cache.n = cache.cap
    before = cache.snapshot()
    t0 = time.perf_counter_ns()
    cache.shift()
    shift_host_ns = time.perf_counter_ns() - t0
    torch.cuda.synchronize()
    out = {"shift_changed": cache.changed(before), "shift_host_ns_unprofiled": shift_host_ns}
    cache.forward(token)
    out["step_changed"] = cache.changed(before)
    del before
    out["shift_profile"] = kernels(cache.shift)
    cache.forward(token)
    out["step_profile"] = kernels(lambda: cache.step(token))
    ms = []
    for i in range(steps + 3):
        torch.cuda.synchronize()
        t0 = time.perf_counter()
        cache.step(token)
        torch.cuda.synchronize()
        if i >= 3:
            ms.append((time.perf_counter() - t0) * 1e3)
    out.update(ms_per_token_median=float(np.median(ms)), ms_per_token=ms)
    return out


@torch.inference_mode()
def stream(qm, arm, ids, window, tables, cut, after, outdir):
    """Teacher-forced decode of `ids`. After token `cut`, save a restart checkpoint and keep the
    next `after` logits; count what changes in one step and in `after` steps since it."""
    cache = Cache(qm, arm, window, tables)
    T = len(ids) - 1
    target = torch.tensor(ids[1:], device=qm.device)
    nll = torch.empty(T, device=qm.device)
    top1 = torch.empty(T, dtype=torch.int64, device=qm.device)
    kept, paused, out = [], 0.0, {}
    torch.cuda.synchronize()
    t_fill = None
    for t in range(T):
        if t == cache.cap:
            torch.cuda.synchronize()
            t_fill = time.perf_counter()
        logits = cache.step(ids[t])
        nll[t] = -F.log_softmax(logits.float(), -1)[target[t]]
        top1[t] = logits.argmax()
        if cut < t <= cut + after:
            kept.append(logits.clone())
        if t in (cut, cut + 1, cut + after):
            torch.cuda.synchronize()
            p0 = time.perf_counter()
            if t == cut:
                before = cache.snapshot()
                state = torch.tensor([cache.n, cache.head, cache.origin])
                tensors = {f"k{i}": k for i, k in enumerate(cache.k)}
                tensors.update({f"v{i}": v for i, v in enumerate(cache.v)})
                tensors.update(state=state, tokens=torch.tensor(ids[cut + 1:cut + 1 + after]))
                path = outdir / f"ckpt-{arm}.safetensors"
                save_file({k: v.contiguous().cpu() for k, v in tensors.items()}, str(path))
                out["checkpoint"] = {"after_token": cut, "state_n_head_origin": state.tolist(),
                                     "bytes": path.stat().st_size, "sha256": sha(path.read_bytes())}
            elif t == cut + 1:
                out["real_step_changed"] = cache.changed(before)
            if t == cut + after:
                out["changed_since_checkpoint"] = cache.changed(before)
                del before
            torch.cuda.synchronize()
            paused += time.perf_counter() - p0
    torch.cuda.synchronize()
    post = time.perf_counter() - t_fill - paused
    logits_after = torch.stack(kept).cpu()
    save_file({"logits": logits_after}, str(outdir / f"parent-{arm}.safetensors"))
    nll, top1 = nll.cpu().numpy(), top1.cpu().numpy()
    steady_nll = nll[cache.cap:]
    out.update(tokens=len(ids), shifts=cache.origin, steady_tokens=int(steady_nll.size),
               steady_nll=float(steady_nll.mean()), steady_ppl=float(np.exp(steady_nll.mean())),
               prefill_nll=float(nll[:cache.cap].mean()),
               ms_per_token_postfill=post * 1e3 / (T - cache.cap))
    return out, nll, top1, logits_after


@torch.inference_mode()
def resume(qm, outdir, window, tables):
    """The restarted process: rebuild each arm's cache from its checkpoint file alone and decode
    the same next tokens."""
    for arm in ARMS:
        saved = load_file(str(outdir / f"ckpt-{arm}.safetensors"), device=str(qm.device))
        cache = Cache(qm, arm, window, tables)
        for i in range(len(cache.k)):
            cache.k[i].copy_(saved[f"k{i}"])
            cache.v[i].copy_(saved[f"v{i}"])
        cache.n, cache.head, cache.origin = (int(x) for x in saved["state"].tolist())
        logits = torch.stack([cache.step(int(t)) for t in saved["tokens"].tolist()])
        save_file({"logits": logits.cpu()}, str(outdir / f"resumed-{arm}.safetensors"))
    print(json.dumps({"resume_peak_mem_mb": torch.cuda.max_memory_allocated() / 2**20}), flush=True)


def load(args):
    from transformers import AutoModelForCausalLM, AutoTokenizer
    model = AutoModelForCausalLM.from_pretrained(MODEL[0], revision=MODEL[1], dtype=BF16,
                                                 device_map="cuda").eval()
    qm = Qwen(model)
    count = max(args.tokens, SINKS + args.big_window + args.steps + 64)
    tables = {law: phase_table(qm.inv_freq, count, law, qm.device) for law in ("float", "int")}
    return qm, tables


def tokens(count):
    """The paper's held-out stream: WikiText-2 raw test, non-empty rows joined by newlines,
    first 20,000 tokens (checked against its SHA-256), then the first `count`."""
    import pyarrow.parquet as pq
    from huggingface_hub import snapshot_download
    from transformers import AutoTokenizer
    root = Path(snapshot_download(DATA[0], repo_type="dataset", revision=DATA[1], allow_patterns=DATA[2]))
    (source,) = sorted(root.glob(DATA[2]))
    rows, chosen, chars = pq.read_table(source).column("text").to_pylist(), [], 0
    for row in rows:
        if row.strip():
            chosen.append(row)
            chars += len(row) + 1
        if chars >= 240_000:
            break
    tok = AutoTokenizer.from_pretrained(MODEL[0], revision=MODEL[1])
    ids = tok("\n".join(chosen)).input_ids[:20_000]
    ids_sha = sha(np.asarray(ids, dtype=np.int32).tobytes())
    ids = ids[:count]
    return ids, {"dataset": f"{DATA[0]}@{DATA[1]}/{source.name}", "dataset_file_sha256": sha(source.read_bytes()),
                 "first_20k_sha256": ids_sha, "first_20k_matches_paper": ids_sha == INPUT_SHA_20K,
                 "used_tokens": len(ids), "used_sha256": sha(np.asarray(ids, dtype=np.int32).tobytes())}


def run(args):
    import transformers
    started = time.perf_counter()
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    qm, tables = load(args)
    ids, inputs = tokens(args.tokens)
    assert inputs["first_20k_matches_paper"], inputs
    assert SINKS + args.window <= args.cut and args.cut + args.after < args.tokens - 1
    result = {
        "schema": "phaselock-demo-v1", "model": f"{MODEL[0]}@{MODEL[1]}", "dtype": "bfloat16",
        "config_sha256": sha(qm.model.config.to_json_string(use_diff=False).encode()),
        "script_sha256": sha(Path(__file__).read_bytes()), "inputs": inputs, "sinks": SINKS,
        "args": {k: v for k, v in vars(args).items() if k not in ("cmd", "out")}, "seed": 0,
        "env": {"python": sys.version.split()[0], "torch": torch.__version__, "cuda": torch.version.cuda,
                "transformers": transformers.__version__, "gpu": torch.cuda.get_device_name(0),
                "cublas_workspace_config": os.environ["CUBLAS_WORKSPACE_CONFIG"]},
        "steady": {}, "stream": {}, "restart": {}}
    token = ids[0]
    t0 = time.perf_counter()
    for window in (args.window, args.big_window):
        result["steady"][str(window)] = {arm: steady(qm, arm, window, tables, token, args.steps) for arm in ARMS}
        torch.cuda.empty_cache()
    result["steady_panel_s"] = time.perf_counter() - t0
    rows, parent = {}, {}
    for arm in ARMS:
        t0 = time.perf_counter()
        result["stream"][arm], nll, top1, parent[arm] = stream(qm, arm, ids, args.window, tables,
                                                               args.cut, args.after, outdir)
        result["stream"][arm]["wall_s"] = time.perf_counter() - t0
        rows[f"{arm}_nll"], rows[f"{arm}_top1"] = nll, top1
        print(json.dumps({"arm": arm, **{k: v for k, v in result["stream"][arm].items()
                                         if k.startswith(("steady", "ms_"))}}), flush=True)
    cap = SINKS + args.window
    for arm in ARMS[1:]:
        a, b = rows[f"{arm}_nll"][cap:], rows["reference_nll"][cap:]
        result["stream"][arm]["steady_nll_minus_reference"] = float((a - b).mean())
        result["stream"][arm]["top1_agreement_with_reference"] = float(
            (rows[f"{arm}_top1"][cap:] == rows["reference_top1"][cap:]).mean())
    result["peak_mem_mb"] = torch.cuda.max_memory_allocated() / 2**20
    torch.cuda.empty_cache()  # the restarted process shares the GPU
    t0 = time.perf_counter()
    child = subprocess.run([sys.executable, __file__, "resume", "--out", str(outdir),
                            "--window", str(args.window), "--tokens", str(args.tokens),
                            "--big-window", str(args.big_window), "--steps", str(args.steps)],
                           capture_output=True, text=True)
    print(child.stderr[-2000:], file=sys.stderr)
    assert child.returncode == 0, child.returncode
    result["restart_process_s"] = time.perf_counter() - t0
    result["restart_child"] = json.loads(child.stdout.strip().splitlines()[-1])
    for arm in ARMS:
        a = parent[arm]
        b = load_file(str(outdir / f"resumed-{arm}.safetensors"))["logits"]
        result["restart"][arm] = {
            "logits_compared": int(a.shape[0]), "bit_equal": bool(torch.equal(a.view(torch.int16), b.view(torch.int16))),
            "max_abs_diff": float((a.float() - b.float()).abs().max()),
            "parent_sha256": sha(a.view(torch.int16).numpy().tobytes()),
            "resumed_sha256": sha(b.view(torch.int16).numpy().tobytes())}
    result["wall_s"] = time.perf_counter() - started
    buf = io.BytesIO()
    np.savez(buf, **rows)
    raw = buf.getvalue()
    result["rows_npz_sha256"] = sha(raw)
    (outdir / "rows.npz").write_bytes(raw)
    (outdir / "result.json").write_text(json.dumps(result, indent=1))
    print("RESULT_JSON " + json.dumps(result), flush=True)
    print("ROWS_NPZ_GZ_B64 " + base64.b64encode(gzip.compress(raw)).decode(), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("run", "resume"))
    ap.add_argument("--tokens", type=int, default=4096)
    ap.add_argument("--window", type=int, default=1024)
    ap.add_argument("--big-window", type=int, default=32768)
    ap.add_argument("--steps", type=int, default=32, help="timed steps per steady panel")
    ap.add_argument("--cut", type=int, default=3000, help="restart checkpoint after this token")
    ap.add_argument("--after", type=int, default=16, help="logits compared after restart")
    ap.add_argument("--out", default="out")
    args = ap.parse_args()
    if args.cmd == "run":
        run(args)
    else:
        qm, tables = load(args)
        resume(qm, Path(args.out), args.window, tables)


if __name__ == "__main__":
    main()
