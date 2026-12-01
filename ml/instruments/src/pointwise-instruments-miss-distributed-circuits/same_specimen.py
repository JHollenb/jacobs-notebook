"""B3: single-site sweep and all-step route arms on one FLUX.2 Klein 4B specimen and one seed.

Prereg: same-specimen-prereg.md (written before any model run). One process, one model load.

Derived from saturn-lab experiments/bfl_demo_controls/run.py (exp1 route arm): the same
saturn_pub Flux2KleinAdapter block driver, stepped-vs-native parity oracle, CPU-normalised
decode and route sites (text rows of joint.2/3/4 and single.0). Changes: arms are the
four-quadrant cells of the paper (16 single-site necessity, 16 single-site sufficiency,
all-step ablate, all-step insert), donor values are replaced rather than dosed, the initial
noise is built exactly like the archived workers (float32 CPU randn, passed as latents), and
four arms are re-run through the debugger's Session API (fork from a captured cut,
Act.replace, continue_) and must agree byte for byte with the block driver.

Usage (on the GPU host, PYTHONPATH holding saturn_pub and mdb from tag mdb-v0.3.1):
    python same_specimen.py --model <model dir> [--smoke] --out result.json
The model directory enters through the command line; nothing host-specific is stored here.
"""

from __future__ import annotations

import argparse
import base64
import gc
import hashlib
import io
import json
import os
import platform
import resource
import sys
import time
from pathlib import Path

import numpy as np
import torch

from saturn_pub import Act, Session
from saturn_pub.values import clone

DTYPE = torch.bfloat16
REVISION = "e7b7dc27f91deacad38e78976d1f2b499d76a294"
SIZE, STEPS, SEED, MAX_SEQ = 256, 4, 31337, 512
SITES = ("after:joint.2", "after:joint.3", "after:joint.4", "after:single.0")
PROMPTS = {
    "S": "a photorealistic black cat sitting in fresh snow at dawn, soft blue light",
    "T": "a photorealistic red fox sitting in fresh snow at dawn, soft blue light",
}
# circuit-panel-ledger.json, row identity_cat_fox, seed 31337 (reported, does not gate)
ARCHIVE = {
    "route_ablation_progress": 0.0013330407005516243,
    "target_progress": 0.9112289503387431,
    "source_target_mad": 41.64561462402344,
}
SESSION_ARMS = ("A3", "A4", "A1:after:joint.2@0", "A2:after:joint.2@0")
MARK = "B3-JSON"


def _cuda():
    return torch.cuda.is_available()


def _free():
    gc.collect()
    if _cuda():
        torch.cuda.empty_cache()


def _sha(t: torch.Tensor) -> str:
    raw = t.detach().cpu().contiguous().reshape(-1).view(torch.uint8)
    return hashlib.sha256(raw.numpy().tobytes()).hexdigest()


def _file_sha(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def mad(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.abs(a.astype(np.float64) - b.astype(np.float64)).mean())


def progress(x: np.ndarray, s_img: np.ndarray, t_img: np.ndarray) -> float:
    """The paper's metric: fraction of the S->T transition present in x (archived workers' form)."""
    return float(1.0 - mad(x, t_img) / (mad(s_img, t_img) + 1e-8))


# ---------------------------------------------------------------- model + inputs
def encode(model_dir: str, device: str) -> dict:
    from diffusers import Flux2KleinPipeline

    pipe = Flux2KleinPipeline.from_pretrained(
        model_dir, transformer=None, torch_dtype=DTYPE, local_files_only=True
    )
    pipe.text_encoder.to(device)
    out = {}
    with torch.no_grad():
        for name, prompt in PROMPTS.items():
            embeds, txt_ids = pipe.encode_prompt(
                prompt=prompt, device=device, num_images_per_prompt=1, max_sequence_length=MAX_SEQ
            )
            out[name] = (embeds.detach().cpu().clone(), txt_ids.detach().cpu().clone())
    del pipe
    _free()
    return out


def load_denoiser(model_dir: str, device: str):
    from diffusers import Flux2KleinPipeline

    from saturn_pub.adapters.flux2 import Flux2KleinAdapter

    pipe = Flux2KleinPipeline.from_pretrained(
        model_dir, text_encoder=None, tokenizer=None, torch_dtype=DTYPE, local_files_only=True
    )
    pipe.set_progress_bar_config(disable=True)
    pipe.vae.to("cpu")
    adapter = Flux2KleinAdapter.from_pipeline(pipe, residency="resident", device=device)
    return pipe, adapter


def sampling_inputs(pipe, adapter, device):
    from diffusers.pipelines.flux2.pipeline_flux2_klein import compute_empirical_mu, retrieve_timesteps

    initial = torch.randn(
        (1, 128, SIZE // 16, SIZE // 16),
        generator=torch.Generator("cpu").manual_seed(SEED),
        dtype=torch.float32,
    )
    latent, img_ids = pipe.prepare_latents(
        1, adapter.model.config.in_channels // 4, SIZE, SIZE, DTYPE, device, None, latents=initial
    )
    sigmas = (
        None
        if pipe.scheduler.config.get("use_flow_sigmas", False)
        else np.linspace(1.0, 1.0 / STEPS, STEPS)
    )
    timesteps, _ = retrieve_timesteps(
        pipe.scheduler,
        STEPS,
        device,
        sigmas=sigmas,
        mu=compute_empirical_mu(image_seq_len=latent.shape[1], num_steps=STEPS),
    )
    return {
        "latent": latent.detach().cpu(),
        "img_ids": img_ids.detach().cpu(),
        "timesteps": timesteps.detach().cpu(),
        "sigmas": pipe.scheduler.sigmas.detach().cpu(),
        "initial_sha256": _sha(initial),
    }


def init_state(adapter, inputs, cond):
    session = adapter.session(
        latent=inputs["latent"],
        conditioning=cond[0],
        img_ids=inputs["img_ids"],
        txt_ids=cond[1],
        timesteps=inputs["timesteps"],
        sigmas=inputs["sigmas"],
    )
    return clone(session._state)


# ---------------------------------------------------------------- block driver (bfl_demo_controls)
def _site(adapter, state) -> str:
    b = adapter.boundary(state)
    return b.split("/", 1)[1] if "/" in b else b


def drive(adapter, state, *, cells=None, capture=False):
    """Run a copy of ``state`` to the end through Flux2KleinAdapter.advance.

    cells: {(step, site): text tensor} replaces the text slot at those boundaries.
    Returns (final state, {(step, site): captured clean text}, per-step latent sha256).
    """
    state = clone(state)
    total = len(state["timesteps"])
    captured, per_step, used = {}, [None] * total, set()
    while state["step"] < total:
        state = adapter.advance(state)
        step, site = state["step"], _site(adapter, state)
        if site == "project" and step >= 1:
            per_step[step - 1] = _sha(state["latent"])
        if state["text"] is None or site not in SITES:
            continue
        if capture:
            captured[(step, site)] = state["text"].detach().to("cpu").clone()
        if cells and (step, site) in cells:
            new = cells[(step, site)]
            if new.shape != state["text"].shape or new.dtype != state["text"].dtype:
                raise ValueError("replacement shape/dtype mismatch")
            state["text"] = new.to(state["text"].device)
            used.add((step, site))
    if cells and used != set(cells):
        raise RuntimeError(f"cells never reached: {sorted(set(cells) - used)}")
    return state, captured, per_step


def native_trajectory(adapter, state):
    """Ordinary diffusers full forward on the same inputs (parity oracle, G1)."""
    from diffusers import FlowMatchEulerDiscreteScheduler

    latent = state["latent"].clone()
    sched = FlowMatchEulerDiscreteScheduler.from_config(adapter.scheduler_config)
    sched.timesteps, sched.sigmas = state["timesteps"], state["sigmas"]
    sched.set_begin_index(0)
    per_step = []
    with torch.inference_mode():
        for t in state["timesteps"]:
            noise = adapter.model(
                hidden_states=latent,
                encoder_hidden_states=state["conditioning"],
                timestep=t.expand(1).to(latent.dtype) / 1000,
                img_ids=state["img_ids"],
                txt_ids=state["txt_ids"],
                return_dict=False,
            )[0]
            latent = sched.step(noise, t, latent, return_dict=False)[0]
            per_step.append(_sha(latent))
    return per_step


def decode(adapter, final_state) -> np.ndarray:
    image = adapter.decode(Session(adapter, final_state), height=SIZE, width=SIZE)
    return np.asarray(image.convert("RGB"))


# ---------------------------------------------------------------- debugger session path (G3, G4)
def _parse(boundary: str):
    head, _, site = boundary.partition("/")
    return int(head.split(":", 1)[1]), site


def session_run(parent: Session, cut, cells, device):
    """Fork from a captured cut, Act.replace the text slot at each cell, continue to the end."""
    branch = parent.fork(cut)
    total = STEPS
    applied = 0
    while True:
        step, site = _parse(branch.inspect().boundary)
        if step == total:
            break
        if (step, site) in cells:
            branch.apply(Act.replace("text", cells[(step, site)].to(device), name=f"b3:{site}@{step}"))
            applied += 1
        branch.continue_()
    if applied != len(cells):
        raise RuntimeError("session path missed cells")
    return _sha(branch.read("latent")), len(branch.receipts)


def session_to(adapter, base_state, boundary: str) -> tuple[Session, object]:
    s = Session(adapter, base_state)
    while s.inspect().boundary != boundary:
        s.continue_()
    return s, s.capture()


# ---------------------------------------------------------------- contact sheet
def sheet(cells, labels, px=96, cols=8) -> bytes:
    from PIL import Image, ImageDraw

    rows = (len(cells) + cols - 1) // cols
    pad, lh = 4, 12
    out = Image.new("RGB", (cols * (px + pad) + pad, rows * (px + pad + lh) + pad), (245, 245, 245))
    draw = ImageDraw.Draw(out)
    for i, arr in enumerate(cells):
        r, c = divmod(i, cols)
        x, y = pad + c * (px + pad), pad + r * (px + pad + lh)
        out.paste(Image.fromarray(arr.astype(np.uint8), "RGB").resize((px, px)), (x, y))
        draw.text((x + 1, y + px + 1), labels[i][:16], fill=(10, 10, 10))
    buf = io.BytesIO()
    out.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def outcome(F, A, I, Smax) -> dict:
    """Decision rules copied from same-specimen-prereg.md."""
    if A > 0.05 or I < 0.80:
        main = "all-step arms do not reproduce (A > 0.05 or I < 0.80): replace no number"
    elif F >= 0.20:
        main = "pattern holds on one specimen and seed (F >= 0.20, A <= 0.05, I >= 0.80)"
    elif F > 0.05:
        main = "pattern holds, floor lower (0.05 < F < 0.20)"
    else:
        main = "a single cell is necessary (F <= 0.05)"
    return {"main": main, "single_site_sufficiency_needs_revision": bool(Smax >= 0.50)}


# ---------------------------------------------------------------- main
def run(args) -> dict:
    t0 = time.perf_counter()
    device = "cuda"
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    here = Path(__file__).resolve().parent
    report = {
        "schema": "b3-same-specimen-v1",
        "mode": "smoke" if args.smoke else "full",
        "job_id": os.environ.get("MRUN_JOB_ID"),
        "script_sha256": _file_sha(Path(__file__)),
        "prereg_sha256": _file_sha(here / "same-specimen-prereg.md"),
        "revision_file": (here / "REVISION").read_text().strip() if (here / "REVISION").is_file() else None,
        "specimen": {
            "model": "black-forest-labs/FLUX.2-klein-4B",
            "revision": REVISION,
            "dtype": "bfloat16",
            "size": SIZE,
            "steps": STEPS,
            "guidance": 1.0,
            "seed": SEED,
            "max_sequence_length": MAX_SEQ,
            "initial_noise": "torch.randn((1,128,16,16), CPU generator manual_seed(seed), float32)",
            "prompts": PROMPTS,
        },
        "sites": list(SITES),
    }
    import diffusers
    import PIL
    import transformers

    import mdb
    import saturn_pub

    report["environment"] = {
        "python": platform.python_version(),
        "torch": torch.__version__,
        "cuda": torch.version.cuda,
        "gpu": torch.cuda.get_device_name(0),
        "diffusers": diffusers.__version__,
        "transformers": transformers.__version__,
        "numpy": np.__version__,
        "pillow": PIL.__version__,
        "saturn_pub": saturn_pub.__version__,
        "mdb": mdb.__version__,
    }
    model_dir = Path(args.model)
    report["model_files_sha256"] = {
        name: _file_sha(model_dir / name)
        for name in (
            "model_index.json",
            "transformer/config.json",
            "scheduler/scheduler_config.json",
            "vae/config.json",
            "transformer/diffusion_pytorch_model.safetensors.index.json",
        )
    }

    conds = encode(args.model, device)
    report["conditioning_sha256"] = {k: _sha(v[0]) for k, v in conds.items()}
    pipe, adapter = load_denoiser(args.model, device)
    report["model_identity"] = adapter.model_identity
    report["execution"] = dict(adapter.execution)
    inputs = sampling_inputs(pipe, adapter, device)
    report["initial_noise_sha256"] = inputs.pop("initial_sha256")
    base = {k: init_state(adapter, inputs, conds[k]) for k in PROMPTS}
    t_load = time.perf_counter()

    # clean runs + captures
    clean, caps = {}, {}
    gates = {}
    for k in PROMPTS:
        final, caps[k], steps_digest = drive(adapter, base[k], capture=True)
        clean[k] = final
        gates[f"G1_stepped_equals_native_{k}"] = steps_digest == native_trajectory(adapter, base[k])
    cells_all = sorted(caps["S"])
    if len(cells_all) != 16 or set(cells_all) != set(caps["T"]):
        raise RuntimeError(f"expected 16 route cells, got {len(cells_all)}")
    latent_sha = {k: _sha(clean[k]["latent"]) for k in PROMPTS}

    # G2 exact no-op: own values at all 16 cells
    for k in PROMPTS:
        noop, _, _ = drive(adapter, base[k], cells=dict(caps[k]))
        gates[f"G2_self_replace_noop_{k}"] = _sha(noop["latent"]) == latent_sha[k]

    # G4 cut resume from a captured cut at step 2
    parent_T, cut_T2 = session_to(adapter, base["T"], "diffusion-step:2/project")
    resumed, _ = session_run(parent_T, cut_T2, {}, device)
    gates["G4_cut_resume_T"] = resumed == latent_sha["T"]
    del parent_T, cut_T2

    imgs = {k: decode(adapter, clean[k]) for k in PROMPTS}
    S_img, T_img = imgs["S"], imgs["T"]
    st_mad = mad(S_img, T_img)
    report["baseline"] = {
        "source_target_mad": st_mad,
        "pixels_sha256": {k: hashlib.sha256(v.tobytes()).hexdigest() for k, v in imgs.items()},
        "final_latent_sha256": latent_sha,
    }
    t_gates = time.perf_counter()

    # arm definitions: (arm id, base run, {cell: donor value})
    arms = []
    for cell in cells_all:
        step, site = cell
        arms.append((f"A1:{site}@{step}", "T", {cell: caps["S"][cell]}))
        arms.append((f"A2:{site}@{step}", "S", {cell: caps["T"][cell]}))
    arms.append(("A3", "T", {c: caps["S"][c] for c in cells_all}))
    arms.append(("A4", "S", {c: caps["T"][c] for c in cells_all}))
    if args.smoke:
        arms = [a for a in arms if a[0] in {"A1:after:joint.2@0"}]

    rows, arm_latent, sheet_cells, sheet_labels = [], {}, [S_img, T_img], ["S clean", "T clean"]
    for arm, base_key, cells in arms:
        t = time.perf_counter()
        final, _, _ = drive(adapter, base[base_key], cells=cells)
        img = decode(adapter, final)
        arm_latent[arm] = _sha(final["latent"])
        row = {
            "arm": arm,
            "base": base_key,
            "cells": [f"{site}@{step}" for step, site in sorted(cells)],
            "mad_vs_target": mad(img, T_img),
            "mad_vs_source": mad(img, S_img),
            "pixels_sha256": hashlib.sha256(img.tobytes()).hexdigest(),
            "final_latent_sha256": arm_latent[arm],
            "seconds": time.perf_counter() - t,
        }
        if args.smoke:  # the smoke reports mechanics only, no arm value
            row["mad_vs_target"] = row["mad_vs_source"] = None
        else:
            row["progress"] = progress(img, S_img, T_img)
        rows.append(row)
        sheet_cells.append(img)
        sheet_labels.append(arm.replace("after:", ""))
    t_arms = time.perf_counter()

    # G3 debugger session path: fork from a captured step-0 cut, Act.replace, continue_
    session_check = {}
    parents = {k: session_to(adapter, base[k], "diffusion-step:0/after:joint.2") for k in PROMPTS}
    for arm, base_key, cells in arms:
        if arm not in SESSION_ARMS:
            continue
        parent, cut = parents[base_key]
        digest, receipts = session_run(parent, cut, cells, device)
        session_check[arm] = {"equal": digest == arm_latent[arm], "receipts": receipts}
    gates["G3_session_equals_driver"] = bool(session_check) and all(
        v["equal"] for v in session_check.values()
    )
    del parents
    report["session_check"] = session_check
    report["gates"] = gates
    report["gates_passed"] = all(gates.values())
    report["rows"] = rows

    if not args.smoke and report["gates_passed"]:
        by = {r["arm"]: r for r in rows}
        a1 = {k: v for k, v in by.items() if k.startswith("A1:")}
        a2 = {k: v for k, v in by.items() if k.startswith("A2:")}
        f_arm = min(a1, key=lambda k: a1[k]["progress"])
        s_arm = max(a2, key=lambda k: a2[k]["progress"])
        F, Smax = a1[f_arm]["progress"], a2[s_arm]["progress"]
        A, I = by["A3"]["progress"], by["A4"]["progress"]
        report["summary"] = {
            "F_single_site_floor": F,
            "F_cell": f_arm,
            "Smax_single_site_sufficiency": Smax,
            "Smax_cell": s_arm,
            "A_all_step_ablate_remaining": A,
            "I_all_step_insert_carried": I,
        }
        report["archive_check"] = {
            "archived": ARCHIVE,
            "delta_A": A - ARCHIVE["route_ablation_progress"],
            "delta_I": I - ARCHIVE["target_progress"],
            "delta_source_target_mad": st_mad - ARCHIVE["source_target_mad"],
            "within_0.02": bool(
                abs(A - ARCHIVE["route_ablation_progress"]) <= 0.02
                and abs(I - ARCHIVE["target_progress"]) <= 0.02
            ),
        }
        report["outcome"] = outcome(F, A, I, Smax)

    png = sheet(sheet_cells, sheet_labels)
    report["contact_sheet_png_b64"] = base64.b64encode(png).decode("ascii")
    report["contact_sheet_labels"] = sheet_labels
    report["timing_s"] = {
        "load_and_encode": t_load - t0,
        "clean_and_gates": t_gates - t_load,
        "arms": t_arms - t_gates,
        "session_check": time.perf_counter() - t_arms,
        "total": time.perf_counter() - t0,
    }
    report["peak_vram_mb"] = torch.cuda.max_memory_allocated() / 2**20
    report["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**10
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model", required=True, help="local FLUX.2-klein-4B directory")
    ap.add_argument("--smoke", action="store_true", help="gates, one arm, no progress values")
    ap.add_argument("--out", default="result.json")
    args = ap.parse_args()
    if not _cuda():
        raise SystemExit("CUDA is required")
    torch.set_grad_enabled(False)
    report = run(args)
    text = json.dumps(report, sort_keys=True)
    Path(args.out).write_text(text)
    outbox = os.environ.get("MRUN_OUTBOX")
    if outbox:
        Path(outbox).mkdir(parents=True, exist_ok=True)
        Path(outbox, Path(args.out).name).write_text(text)
    print(f"=={MARK}-BEGIN==", flush=True)
    print(text, flush=True)
    print(f"=={MARK}-END==", flush=True)
    brief = {k: report.get(k) for k in ("gates", "summary", "outcome", "timing_s", "peak_vram_mb")}
    print("B3 SUMMARY " + json.dumps(brief, sort_keys=True), flush=True)
    return 0 if report["gates_passed"] else 3


if __name__ == "__main__":
    sys.exit(main())
