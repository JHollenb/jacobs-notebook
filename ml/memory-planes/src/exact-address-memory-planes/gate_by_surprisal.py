#!/usr/bin/env python3
"""Experiment 1(a): does the frozen qstore confidence gate help once-seen far keys at ordinary key surprisal, or only
in the tail?  No refit and no model run.

Inputs: the qstore score receipts (DATA_DIR/W{32,128,512}/{val,test,planted}_NNNN.npz + score_manifest.json, and
DATA_DIR/qstore_results.json) and the gate output `qstore_gate.json` written by `qstore_gate.py` (job-33a07026ec89).
The gate parameters, the feature standardisation and the static store+cache weights are read from `qstore_gate.json`
and applied unchanged.  Feature and mixture code is imported from `qstore_gate.py`.

Population (40 held-out test articles): positions where the exact store matched (order o > 0), the matched context
occurred exactly once before (count 1: a once-seen key), and that occurrence is not wholly inside the model's visible
window (far = 1).  Right follower: the store's single follower is the target (store target prob 1).  Wrong follower:
it is not (store target prob 0).  Bins: quintiles of key surprisal over all matched validation positions (the same
reference distribution `qstore_gate.json` used to place the planted keys), plus a descriptive tail row (key >= 20 bits).
Secondary: the same table restricted to matched order 1 (one-token keys) and order 2 (two-token keys).

Gates (fail loudly): (1) applying the frozen parameters reproduces the test bits and planted bits/top-1 stored in
`qstore_gate.json` for gate_full, gate_no_boundary, gate_shuffled_surprisal and A+store+cache (to 1e-9); the shuffled
control reproduces only when all three windows run in the original order with the original seed, so the script requires
that.  (2) the static store+cache weights refitted on validation by the copied replay code equal the stored weights.

Usage: python3 gate_by_surprisal.py DATA_DIR GATE_JSON --out gate_by_surprisal.json [--n-boot 10000] [--seed 0]
"""
import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path

import numpy as np

import qstore_gate as G

WINDOWS = ['W32', 'W128', 'W512']
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def theta_of(gj):
    fl = gj['features']
    th = np.array(gj['order_bias'] + gj['cache_logit'] + [gj['feature_weight_standardised'][f] for f in fl])
    mu = np.array([gj['feature_mean_val_matched'][f] for f in fl])
    sd = np.array([gj['feature_std_val_matched'][f] for f in fl])
    return fl, th, mu, sd


def zs(raw, fl, mu, sd):
    cols = [G.FEATS.index(f) for f in fl]
    return (raw[:, cols] - mu) / sd if cols else np.zeros((len(raw), 0))


def window(d, W, gw, rng_shuf, rng_boot, n_boot, inputs):
    sm = json.loads((d / 'score_manifest.json').read_text())
    inputs.append({'file': f'{W}/score_manifest.json', 'sha256': G.sha256(d / 'score_manifest.json')})
    sets = {}
    for g in ('val', 'test', 'planted'):
        D, fs = G.load(d, g, sm['W'])
        for f in fs:
            inputs.append({'file': f'{W}/{f.name}', 'sha256': G.sha256(f)})
        fo, fn, fj, fq, ftp = [], [], [], [], []
        for x in D['xs']:
            o, n, j, q, tp = G.store_features(x, D['p'])
            fo.append(o), fn.append(n), fj.append(j), fq.append(q), ftp.append(tp)
        D['f_order'], D['f_count'], D['f_last'] = np.concatenate(fo), np.concatenate(fn), np.concatenate(fj)
        D['f_qmax'] = np.concatenate(fq)
        if (D['f_order'] != D['order'][0]).any() or np.abs(np.concatenate(ftp) - D['ps'][0]).max() > 1e-6:
            raise SystemExit(f'GATE FAIL {W} {g}: receipts disagree with stores recomputed from token ids')
        sets[g] = D
    va, te, pl = sets['val'], sets['test'], sets['planted']
    # planted query rows (for the reproduction gate only)
    qpath = d / 'planted_queries.json'
    if not qpath.is_file():
        qpath = Path(sm['cap']) / 'planted_queries.json'
    qs = json.loads(qpath.read_text())
    off = {int(pos): i for i, pos in enumerate(pl['p'])}
    pidx = np.array([di * pl['P'] + off[pp] for di, q in enumerate(qs[:len(pl['xs'])]) for _, pp, _, _ in q])
    kinds = np.array([k for q in qs[:len(pl['xs'])] for k, _, _, _ in q])

    # static store+cache weights: refit (copied replay code) must equal the stored weights
    lam = G.static_fit('A+store+cache', va)
    stored = np.array([gw['static_weights']['A+store+cache'][f'order{o}'] for o in range(9)])
    if np.abs(lam[:9] - stored).max() > 1e-12:
        raise SystemExit(f'GATE FAIL {W}: refitted static weights differ from qstore_gate.json')
    mtok = float((-va['lp'][0].astype(np.float64) / G.L2).mean())
    raw = {g: G.features(D, mtok) for g, D in sets.items()}
    raw_sh = {g: G.features(D, mtok, rng_shuf) for g, D in sets.items()}   # same stream order as qstore_gate.py

    bits, top, lsw = {}, {}, {}
    planted = {}
    s_ls, s_lc = G.static_weights('A+store+cache', lam, te)
    b, t1, _ = G.mix_eval(s_ls, s_lc, te)
    bits['static'], top['static'], lsw['static'] = b, t1, s_ls
    pb, pt, _ = G.mix_eval(*G.static_weights('A+store+cache', lam, pl), pl)
    planted['static'] = (pb[pidx], pt[pidx])
    repro = []
    for gname in ('gate_full', 'gate_no_boundary', 'gate_shuffled_surprisal'):
        gj = gw['gates'][gname]
        fl, th, mu, sd = theta_of(gj)
        src = raw_sh if gname == 'gate_shuffled_surprisal' else raw
        b, t1, _, ls = G.gate_eval(th, zs(src['test'], fl, mu, sd), te, len(fl))
        bits[gname], top[gname], lsw[gname] = b, t1, ls
        pb, pt, _, _ = G.gate_eval(th, zs(src['planted'], fl, mu, sd), pl, len(fl))
        planted[gname] = (pb[pidx], pt[pidx])
    for arm, ref in (('static', 'A+store+cache'), ('gate_full', 'gate_full'), ('gate_no_boundary', 'gate_no_boundary'),
                     ('gate_shuffled_surprisal', 'gate_shuffled_surprisal')):
        want = gw['natural_test'][ref]['all']['mean']
        got = float(bits[arm].mean())
        ok = abs(got - want) < 1e-9
        for k in ('pair', 'triple'):
            wp = gw['planted'][ref][k]
            m = kinds == k
            ok &= abs(float(planted[arm][0][m].mean()) - wp['bits']) < 1e-9 and abs(float(planted[arm][1][m].mean()) - wp['top1']) < 1e-12
        repro.append({'arm': arm, 'test_bits': got, 'stored_test_bits': want, 'match': bool(ok)})
    if not all(r['match'] for r in repro):
        raise SystemExit(f'GATE FAIL {W}: frozen parameters do not reproduce qstore_gate.json: {repro}')
    log(W, 'frozen-gate reproduction ok', {r['arm']: round(r['test_bits'], 6) for r in repro})

    # ---- population and bins ----
    key_te, far_te = raw['test'][:, 0], raw['test'][:, 2]
    key_va = raw['val'][va['f_order'] > 0, 0]
    edges = [float(np.percentile(key_va, q)) for q in (20, 40, 60, 80)]
    o = te['f_order']
    once_far = (o > 0) & (te['f_count'] == 1) & (far_te > 0)
    right = once_far & (te['ps'][0] > 0)
    wrong = once_far & (te['ps'][0] == 0)
    if not np.all(te['ps'][0][right] == 1.0):
        raise SystemExit(f'GATE FAIL {W}: a count-1 context with the right follower has store prob != 1')
    qbin = np.searchsorted(np.array(edges), key_te, side='right')         # 0..4
    nd = len(te['xs'])
    idx = rng_boot.integers(0, nd, (n_boot, nd))
    doc = te['doc']
    lo = [float(key_va.min())] + edges
    hi = edges + [float(key_va.max())]

    def table(sel_order):
        rows = []
        ordm = np.ones(len(o), bool) if sel_order is None else (o == sel_order)
        bins = [(f'Q{i + 1}', qbin == i, [lo[i], hi[i]]) for i in range(5)]
        bins += [('tail_ge_20', key_te >= 20, [20.0, 24.0]), ('all', np.ones(len(o), bool), [lo[0], hi[-1]])]
        for name, bm, rng_ in bins:
            r_m, w_m = right & ordm & bm, wrong & ordm & bm
            row = {'bin': name, 'key_surprisal_range_bits': rng_, 'n_right': int(r_m.sum()), 'n_wrong': int(w_m.sum())}
            if r_m.any():
                row['right_key_surprisal_median'] = float(np.median(key_te[r_m]))
                for a in ('static', 'gate_full', 'gate_no_boundary', 'gate_shuffled_surprisal'):
                    row[f'right_bits_{a}'] = float(bits[a][r_m].mean())
                    row[f'right_top1_{a}'] = float(top[a][r_m].mean())
                    row[f'right_store_weight_{a}'] = float(lsw[a][r_m].mean())
                d_ = bits['static'] - bits['gate_full']
                row['right_saved_gate_vs_static'] = G.summary(d_, doc, r_m, idx)
                row['right_saved_shuffled_vs_static'] = G.summary(bits['static'] - bits['gate_shuffled_surprisal'], doc, r_m, idx)
            if w_m.any():
                d_ = bits['gate_full'] - bits['static']
                row['wrong_extra_gate_vs_static'] = G.summary(d_, doc, w_m, idx)
                row['wrong_store_weight_gate'] = float(lsw['gate_full'][w_m].mean())
                row['wrong_store_weight_static'] = float(lsw['static'][w_m].mean())
            both = r_m | w_m
            if both.any():
                row['net_saved_per_position'] = G.summary(bits['static'] - bits['gate_full'], doc, both, idx)
            rows.append(row)
        return rows

    res = {'W': sm['W'], 'n_test_docs': nd, 'n_test_positions': int(len(o)),
           'reproduction': repro,
           'reference': 'key surprisal quintile edges over all matched validation positions',
           'quintile_edges_bits': edges, 'val_matched_median_bits': float(np.median(key_va)),
           'population': {'matched': int((o > 0).sum()), 'once_seen_far': int(once_far.sum()),
                          'once_seen_far_right': int(right.sum()), 'once_seen_far_wrong': int(wrong.sum()),
                          'once_seen_far_right_key_surprisal_pct_10_50_90': [float(np.percentile(key_te[right], q)) for q in (10, 50, 90)],
                          'once_seen_far_right_order_counts': {str(k): int(((o == k) & right).sum()) for k in range(1, 9)}},
           'planted_reference': {'pair_key_mean': float(raw['planted'][pidx[kinds == 'pair'], 0].mean()),
                                 'pair_gate_bits': float(planted['gate_full'][0][kinds == 'pair'].mean()),
                                 'pair_gate_top1': float(planted['gate_full'][1][kinds == 'pair'].mean())},
           'all_orders': table(None), 'order1': table(1), 'order2': table(2)}
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('data_dir', type=Path)
    ap.add_argument('gate_json', type=Path)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--n-boot', type=int, default=10000)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--job-id', default=os.environ.get('MRUN_JOB_ID'))
    args = ap.parse_args()
    gw_all = json.loads(args.gate_json.read_text())
    if gw_all['seed'] != args.seed:
        raise SystemExit('GATE FAIL: --seed must equal the seed qstore_gate.json was produced with (shuffle stream)')
    inputs = [{'file': args.gate_json.name, 'sha256': G.sha256(args.gate_json)}]
    out = {'analysis': 'Experiment 1(a): frozen qstore gate on once-seen far keys, binned by key surprisal',
           'seed': args.seed, 'n_boot': args.n_boot, 'job_id': args.job_id,
           'script': {'name': Path(__file__).name, 'sha256': G.sha256(Path(__file__))},
           'imports': {'name': 'qstore_gate.py', 'sha256': G.sha256(Path(G.__file__))},
           'runtime': {'python': sys.version.split()[0], 'numpy': np.__version__, 'platform': platform.platform()},
           'windows': {}}
    rng_shuf = np.random.default_rng(args.seed)
    rng_boot = np.random.default_rng(args.seed + 2)
    for W in WINDOWS:
        out['windows'][W] = window(args.data_dir / W, W, gw_all['windows'][W], rng_shuf, rng_boot, args.n_boot, inputs)
        log(W, 'done')
    out['inputs'] = inputs
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1, allow_nan=False) + '\n')
    log('wrote', args.out)


if __name__ == '__main__':
    main()
