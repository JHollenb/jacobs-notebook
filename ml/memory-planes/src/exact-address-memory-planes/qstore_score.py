"""qstore score: untrained exact count stores beside frozen Qwen2.5-1.5B, scored from the qattach captures (no model run).

Source: $QATTACH_OUT/cap_W{W}[_L20]/{test,val,planted}_NNNN.npz from qattach_capture.py: x (2048 token ids) and the bf16
final post-norm hidden states hA (window of W..W+S-1 tokens) and hB (whole document prefix) at the scored positions
p = qattach_common.scored(W, W//4) (target x[p]).  Qwen's exact distribution there = softmax(h.float() @ E.float().T),
E = the tied embedding read from model.safetensors, fp32, TF32 off (the same formula qattach used for lpA / lpB).

Stores at scored p are built from tokens strictly before p only (causal), with exact tuple keys (python dicts over
whole Qwen ids: no address packing, so hybrid_tf_core.prev_chains is not used):
  r = 0 doc      suffix-count store of x[0:p]: for k = 8..1 the longest k with an earlier occurrence of x[p-k:p];
                 p_store(v) = count(x[p-k:p] -> v) / count(x[p-k:p] -> any).  order[0] = k (0 = no match).
  r = 1 ctrl     the same store built from another document's prefix y[0:p] (next document of the same group, cyclic),
                 queried with x's context: same statistics, wrong document.  order[1] = its own matched k.
  r = 2 cache    document unigram cache: p_cache(v) = count of v in x[0:p] / p.
Saved per p (P positions, U = candidate set, M = 2 + 3K slots, -1 padded):
  lp (2,P) target log-prob [A, B]; top (2,P) / lptop (2,P) model top-1 id and its log-prob
  ps (3,P) target prob under each store (exact, full support); order (2,P)
  U (P,M) = {top_A, top_B} + top-K of each store by count; lpU (2,P,M) model log-probs, psU (3,P,M) store probs (exact)
  om_ps (3,P) largest store prob outside that store's top-K (0 if none); om_lp (2,P) largest model log-prob outside U
  -> the replay's mixture top-1 over U is provably exact wherever best(U) >= max possible value outside U.
Run qstore_score.py --help for input and output paths.
"""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path
from shutil import copy2

import numpy as np
import torch

from qstore import K, M, MAXO, brute_store, cache_snap, ngram_snap, prob, scored, sha256, topk
CH = 128                     # positions per fp32 logit chunk (128 x 151936 x 4 B = 78 MB)
T_SHIFT = 1024               # smoke with one document per group: the control store reads x rotated by T_SHIFT
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('capture_dir', type=Path)
    parser.add_argument('output_dir', type=Path)
    parser.add_argument('--weights', type=Path, required=True, help='local model.safetensors containing tied embeddings')
    parser.add_argument('--device', default='cpu')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    cap, out = args.capture_dir.resolve(), args.output_dir.resolve()
    device = torch.device(args.device)
    man = json.loads((cap / 'manifest.json').read_text())
    if man.get('partial'):
        parser.error('capture manifest is marked partial')
    W, S = man['W'], man['S']
    p, ws, _ = scored(W, S, man.get('document_length', 2048))
    P = len(p)
    expected_sha = man.get('model_safetensors_sha256')
    if expected_sha and sha256(args.weights) != expected_sha:
        parser.error('weights do not match the capture manifest')
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        parser.error('output directory must be empty')
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    from safetensors import safe_open
    with safe_open(args.weights, framework='pt', device='cpu') as f:
        keys = set(f.keys())
        assert 'lm_head.weight' not in keys, 'expected tied embeddings'
        E = f.get_tensor('model.embed_tokens.weight')
    if E.dtype != torch.bfloat16:
        parser.error('expected bfloat16 tied embeddings from the capture checkpoint')
    e_sha = hashlib.sha256(E.view(torch.int16).numpy().tobytes()).hexdigest()
    Ef = E.float().to(device)
    del E
    log('E', tuple(Ef.shape), 'sha', e_sha[:16], 'W', W, 'S', S, 'P', P)

    groups = {
        group: [path.name for path in sorted(cap.glob(f'{group}_[0-9][0-9][0-9][0-9].npz'))]
        for group in ('test', 'val', 'planted')
    }
    if not groups['test'] or not groups['val']:
        parser.error('capture directory must contain test and validation documents')
    if groups['planted'] and not (cap / 'planted_queries.json').is_file():
        parser.error('planted captures require planted_queries.json')
    checks = {'lp_recompute_maxabs': 0.0, 'brute_store_mismatch': 0, 'brute_store_checked': 0,
              'brute_cache_mismatch': 0, 'u_overflow': 0}
    for g, fs in groups.items():
        for i, fn in enumerate(fs):
            dst = os.path.join(out, fn)
            t1 = time.time()
            with np.load(cap / fn) as capture:
                z = dict(capture)
            if z['x'].ndim != 1 or z['x'].dtype.kind not in 'ui':
                raise ValueError(f'{fn}: token IDs must be a one-dimensional integer array')
            x = z['x'].astype(np.int64)
            if len(x) != man.get('document_length', 2048):
                raise ValueError(f'{fn}: unexpected document length')
            with np.load(cap / fs[(i + 1) % len(fs)]) as control:
                y = control['x'].astype(np.int64)
            if len(fs) == 1:
                y = np.roll(x, T_SHIFT)       # smoke with a single doc: rotated copy as the "other" document
            hs = [torch.from_numpy(z[k].view(np.int16)).view(torch.bfloat16).to(device) for k in ('hA', 'hB')]
            # model pass 1: target lp, top-1 (check against the capture)
            tg = torch.from_numpy(x[p]).to(device)
            lp, top, lptop, lse = np.zeros((2, P), np.float32), np.zeros((2, P), np.int64), np.zeros((2, P), np.float32), []
            with torch.no_grad():
                for a, h in enumerate(hs):
                    ls = []
                    for c in range(0, P, CH):
                        zz = h[c:c + CH].float() @ Ef.t()
                        l = torch.logsumexp(zz, -1)
                        ls.append(l)
                        lp[a, c:c + CH] = (zz.gather(1, tg[c:c + CH, None])[:, 0] - l).cpu().numpy()
                        v_, a_ = zz.max(-1)
                        top[a, c:c + CH], lptop[a, c:c + CH] = a_.cpu().numpy(), (v_ - l).cpu().numpy()
                    lse.append(torch.cat(ls))
            d = max(float(np.abs(lp[0] - z['lpA']).max()), float(np.abs(lp[1] - z['lpB']).max()))
            checks['lp_recompute_maxabs'] = max(checks['lp_recompute_maxabs'], d)
            # stores (integer plane, CPU)
            o0, d0, size0 = ngram_snap(x, x, p)
            o1, d1, _ = ngram_snap(x, y, p)
            d2 = cache_snap(x, p)
            stores = (d0, d1, d2)
            U = -np.ones((P, M), np.int64)
            psU = np.zeros((3, P, M), np.float32)
            ps = np.zeros((3, P), np.float32)
            om_ps = np.zeros((3, P), np.float32)
            for q in range(P):
                u = [int(top[0, q]), int(top[1, q])]
                for r in range(3):
                    tk, om = topk(stores[r][q])
                    om_ps[r, q] = om
                    u += tk
                u = list(dict.fromkeys(u))
                if len(u) > M:
                    checks['u_overflow'] += 1
                U[q, :len(u)] = u
                for r in range(3):
                    sd = stores[r][q]
                    ps[r, q] = prob(sd, int(x[p[q]]))
                    if sd:
                        tot = sum(sd.values())
                        psU[r, q, :len(u)] = [sd.get(v, 0) / tot for v in u]
            if args.check:                      # brute-force the stores at 64 random positions
                rng = np.random.default_rng(109 + i)
                for q in rng.choice(P, min(64, P), replace=False):
                    for r, yy, oo in ((0, x, o0), (1, y, o1)):
                        kb, cb = brute_store(x, yy, int(p[q]))
                        tb = 0.0 if cb is None else cb.get(int(x[p[q]]), 0) / sum(cb.values())
                        checks['brute_store_checked'] += 1
                        if kb != oo[q] or abs(tb - ps[r, q]) > 1e-6 or (cb or None) != (stores[r][q] or None):
                            checks['brute_store_mismatch'] += 1
                    pc = float((x[:p[q]] == x[p[q]]).sum()) / p[q]
                    if abs(pc - ps[2, q]) > 1e-6:
                        checks['brute_cache_mismatch'] += 1
            # model pass 2: log-probs on U and the largest log-prob outside U
            Ut = torch.from_numpy(U).to(device)
            lpU, om_lp = np.zeros((2, P, M), np.float32), np.zeros((2, P), np.float32)
            with torch.no_grad():
                for a, h in enumerate(hs):
                    for c in range(0, P, CH):
                        zz = h[c:c + CH].float() @ Ef.t() - lse[a][c:c + CH, None]
                        uu = Ut[c:c + CH]
                        us = torch.where(uu >= 0, uu, uu[:, :1])           # pads point at slot 0 (top_A, always in U)
                        g_ = zz.gather(1, us)
                        lpU[a, c:c + CH] = torch.where(uu >= 0, g_, torch.full_like(g_, -1e30)).cpu().numpy()
                        zz.scatter_(1, us, float('-inf'))
                        om_lp[a, c:c + CH] = zz.max(-1).values.cpu().numpy()
            np.savez(dst + '.tmp.npz', x=x.astype(np.int32), p=p, ws=ws, lp=lp, top=top, lptop=lptop, ps=ps,
                     order=np.stack([o0, o1]), U=U.astype(np.int32), lpU=lpU, psU=psU, om_ps=om_ps, om_lp=om_lp,
                     size0=np.array(size0), ctrl_src=np.array(fs[(i + 1) % len(fs)]))
            os.replace(dst + '.tmp.npz', dst)
            if i < 2 or i % 10 == 0:
                log(g, fn, 'sec', round(time.time() - t1, 2), 'lp diff', d, 'match rate', float((o0 > 0).mean()),
                    'A bits', float(-lp[0].mean() / np.log(2)), 'B bits', float(-lp[1].mean() / np.log(2)))
    if args.check:
        if checks['lp_recompute_maxabs'] >= 1e-3:
            raise ValueError(f'capture and embedding logits disagree: {checks}')
        if checks['brute_store_mismatch'] or checks['brute_cache_mismatch'] or checks['u_overflow']:
            raise ValueError(f'exact store checks failed: {checks}')
    if groups['planted']:
        copy2(cap / 'planted_queries.json', out / 'planted_queries.json')
    res = {'cap': str(cap), 'W': W, 'S': S, 'P': P, 'K': K, 'MAXO': MAXO,
           'E_sha256_bf16': e_sha, 'checks': checks,
           'groups': {g: len(f) for g, f in groups.items()}, 'cap_manifest': man,
           'torch': torch.__version__, 'device': str(device)}
    (out / 'score_manifest.json').write_text(json.dumps(res, indent=2) + '\n')
    log('done', json.dumps(checks))


if __name__ == '__main__':
    main()
