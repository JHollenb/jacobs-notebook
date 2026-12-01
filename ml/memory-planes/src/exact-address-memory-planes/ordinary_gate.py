#!/usr/bin/env python3
"""Experiment 1(b) scoring: apply the frozen qstore gate (no refit) to the ordinary-key planted receipts.

Inputs
  ARCH_DIR   archived W = 128 receipts (val_*, planted_*, score_manifest.json): the gate's validation statistics and the
             paper's random-key planted split, read in place.
  NEW_DIR    receipts written by `qstore_score.py` from the ordinary-key capture: val_* (the same 12 validation
             documents, re-captured: a pipeline check) and planted_* + planted_queries.json (the new split).
  GATE_JSON  qstore_gate.json (frozen gate parameters, standardisation, static weights).
  SEL_JSON   selection.json from ordinary_plant.py (key texts and selection-time surprisal).
  PREREG     the pass/fail note written before this run (hashed into the output).
Arms: A, B, static exact store (paper), static store + cache (paper), gate_full, gate_no_boundary (control b),
gate_shuffled_surprisal (control a: its own frozen parameters, key surprisal permuted across matched positions within
each planted document with a fresh generator seeded --seed).  Pass rule and clear-fail rule: see PREREG; the constants
below are the ones written there.

Gates (fail loudly): receipt integrity (stores recomputed from token ids); the re-captured validation receipts equal the
archived ones in token ids and store order, and in model log-probs to 1e-3 nats; the frozen parameters reproduce the
stored planted bits and top-1 on the paper's random-key split (gate_full, gate_no_boundary, static arms).

usage: python3 ordinary_gate.py ARCH_DIR NEW_DIR GATE_JSON SEL_JSON PREREG --out ordinary_gate.json [--n-boot 10000] [--seed 0]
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

PASS_BITS, PASS_TOP1, CLEAR_FAIL_BITS = 1.0, 0.75, 3.0
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def prep(d, g, inputs, tag):
    sm = json.loads((d / 'score_manifest.json').read_text())
    D, fs = G.load(d, g, sm['W'])
    for f in fs:
        inputs.append({'file': f'{tag}/{f.name}', 'sha256': G.sha256(f)})
    fo, fn, fj, fq, ftp = [], [], [], [], []
    for x in D['xs']:
        o, n, j, q, tp = G.store_features(x, D['p'])
        fo.append(o), fn.append(n), fj.append(j), fq.append(q), ftp.append(tp)
    D['f_order'], D['f_count'], D['f_last'] = np.concatenate(fo), np.concatenate(fn), np.concatenate(fj)
    D['f_qmax'] = np.concatenate(fq)
    if (D['f_order'] != D['order'][0]).any() or np.abs(np.concatenate(ftp) - D['ps'][0]).max() > 1e-6:
        raise SystemExit(f'GATE FAIL {tag} {g}: receipts disagree with stores recomputed from token ids')
    return D, sm


def theta_of(gj):
    fl = gj['features']
    th = np.array(gj['order_bias'] + gj['cache_logit'] + [gj['feature_weight_standardised'][f] for f in fl])
    mu = np.array([gj['feature_mean_val_matched'][f] for f in fl])
    sd = np.array([gj['feature_std_val_matched'][f] for f in fl])
    return fl, th, mu, sd


def zs(raw, fl, mu, sd):
    cols = [G.FEATS.index(f) for f in fl]
    return (raw[:, cols] - mu) / sd


def query_rows(D, qs):
    off = {int(pos): i for i, pos in enumerate(D['p'])}
    pidx, kinds = [], []
    for di, q in enumerate(qs[:len(D['xs'])]):
        for kind, pp, tg, src in q:
            if pp not in off or D['xs'][di][pp] != tg or D['xs'][di][src] != tg:
                raise SystemExit(f'GATE FAIL: planted document {di} does not match its query metadata')
            pidx.append(di * D['P'] + off[pp])
            kinds.append(kind)
    return np.array(pidx), np.array(kinds)


def arms_on(D, pidx, gw, lam_sc, lam_s, mtok, rng):
    raw = G.features(D, mtok)
    raw_sh = G.features(D, mtok, rng)
    tgt = D['tgt']
    out = {'A': (-D['lp'][0].astype(np.float64) / G.L2, D['top'][0] == tgt, np.zeros(len(tgt))),
           'B': (-D['lp'][1].astype(np.float64) / G.L2, D['top'][1] == tgt, np.zeros(len(tgt)))}
    for arm, lam in (('A+store', lam_s), ('A+store+cache', lam_sc)):
        ls, lc = G.static_weights(arm, lam, D)
        b, t1, _ = G.mix_eval(ls, lc, D)
        out[arm] = (b, t1, ls)
    for gname in ('gate_full', 'gate_no_boundary', 'gate_shuffled_surprisal'):
        fl, th, mu, sd = theta_of(gw['gates'][gname])
        src = raw_sh if gname == 'gate_shuffled_surprisal' else raw
        b, t1, _, ls = G.gate_eval(th, zs(src, fl, mu, sd), D, len(fl))
        out[gname] = (b, t1, ls)
    return {a: (v[0][pidx], v[1][pidx], v[2][pidx]) for a, v in out.items()}, raw


def table(arms, kinds, pdoc, idx):
    res = {}
    for a, (b, t1, ls) in arms.items():
        res[a] = {}
        for k in ('pair', 'triple'):
            m = kinds == k
            res[a][k] = {'n': int(m.sum()), 'bits': float(b[m].mean()), 'bits_ci95_doc': G.boot_ratio(b, pdoc, m, idx),
                         'top1': float(t1[m].mean()), 'top1_ci95_doc': G.boot_ratio(t1.astype(np.float64), pdoc, m, idx),
                         'mean_store_weight': float(ls[m].mean()),
                         'pass': bool(b[m].mean() < PASS_BITS and t1[m].mean() >= PASS_TOP1)}
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('arch_dir', type=Path)
    ap.add_argument('new_dir', type=Path)
    ap.add_argument('gate_json', type=Path)
    ap.add_argument('sel_json', type=Path)
    ap.add_argument('prereg', type=Path)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--n-boot', type=int, default=10000)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--job-id', default=os.environ.get('MRUN_JOB_ID'))
    args = ap.parse_args()
    gw = json.loads(args.gate_json.read_text())['windows']['W128']
    sel = json.loads(args.sel_json.read_text())
    inputs = [{'file': p.name, 'sha256': G.sha256(p)} for p in (args.gate_json, args.sel_json, args.prereg)]
    va, sm_a = prep(args.arch_dir, 'val', inputs, 'archived_W128')
    po, _ = prep(args.arch_dir, 'planted', inputs, 'archived_W128')
    vn, sm_n = prep(args.new_dir, 'val', inputs, 'new_W128')
    pn, _ = prep(args.new_dir, 'planted', inputs, 'new_W128')
    if sm_a['W'] != 128 or sm_n['W'] != 128:
        raise SystemExit('GATE FAIL: expected W = 128 receipts')

    # re-captured validation receipts vs archived
    rc = {'docs': len(vn['xs']), 'x_equal': all(np.array_equal(a, b) for a, b in zip(va['xs'], vn['xs'])),
          'order_equal': bool(np.array_equal(va['order'], vn['order'])),
          'ps_maxabs': float(np.abs(va['ps'] - vn['ps']).max()),
          'lp_maxabs_nats': float(np.abs(va['lp'] - vn['lp']).max()),
          'lptop_maxabs_nats': float(np.abs(va['lptop'] - vn['lptop']).max()),
          'top_agree': float((va['top'] == vn['top']).mean())}
    log('re-capture check', rc)
    if len(vn['xs']) != len(va['xs']) or not rc['x_equal'] or not rc['order_equal'] or rc['lp_maxabs_nats'] > 1e-3:
        raise SystemExit(f'GATE FAIL: re-captured validation receipts differ from the archive: {rc}')

    mtok = float((-va['lp'][0].astype(np.float64) / G.L2).mean())
    lam_sc = G.static_fit('A+store+cache', va)
    lam_s = G.static_fit('A+store', va)
    stored = np.array([gw['static_weights']['A+store+cache'][f'order{o}'] for o in range(9)])
    if np.abs(lam_sc[:9] - stored).max() > 1e-12:
        raise SystemExit('GATE FAIL: refitted static weights differ from qstore_gate.json')
    nboot = args.n_boot

    # paper's random-key split: reproduction of the stored planted results
    qo = json.loads((Path(sm_a['cap']) / 'planted_queries.json').read_text()) if not (args.arch_dir / 'planted_queries.json').is_file() \
        else json.loads((args.arch_dir / 'planted_queries.json').read_text())
    pio, ko = query_rows(po, qo)
    rng_o = np.random.default_rng(args.seed)
    ao, rawo = arms_on(po, pio, gw, lam_sc, lam_s, mtok, rng_o)
    repro = []
    for a in ('A+store', 'A+store+cache', 'gate_full', 'gate_no_boundary'):
        ok = True
        for k in ('pair', 'triple'):
            m = ko == k
            ok &= abs(float(ao[a][0][m].mean()) - gw['planted'][a][k]['bits']) < 1e-9
            ok &= abs(float(ao[a][1][m].mean()) - gw['planted'][a][k]['top1']) < 1e-12
        repro.append({'arm': a, 'match': bool(ok)})
    if not all(r['match'] for r in repro):
        raise SystemExit(f'GATE FAIL: frozen parameters do not reproduce the stored planted results: {repro}')
    log('frozen-gate planted reproduction ok')

    # ordinary-key split
    qpath = args.new_dir / 'planted_queries.json'
    qpath = qpath if qpath.is_file() else Path(sm_n['cap']) / 'planted_queries.json'
    inputs.append({'file': 'new_W128/planted_queries.json', 'sha256': G.sha256(qpath)})
    qn = json.loads(qpath.read_text())
    pin, kn = query_rows(pn, qn)
    rng_n = np.random.default_rng(args.seed)
    an, rawn = arms_on(pn, pin, gw, lam_sc, lam_s, mtok, rng_n)
    rng_b = np.random.default_rng(args.seed + 1)
    idx_o = rng_b.integers(0, len(po['xs']), (nboot, len(po['xs'])))
    idx_n = rng_b.integers(0, len(pn['xs']), (nboot, len(pn['xs'])))
    tab_o = table(ao, ko, pio // po['P'], idx_o)
    tab_n = table(an, kn, pin // pn['P'], idx_n)

    # validity of the new split and the achieved key-surprisal distribution
    key_va = G.features(va, mtok)[va['f_order'] > 0, 0]
    q20, q50, q80 = (float(np.percentile(key_va, q)) for q in (20, 50, 80))
    kq = rawn[pin, 0]
    rows = []
    seldocs = [d for doc in sel['docs'][:len(pn['xs'])] for d in doc]
    for j, (r, k) in enumerate(zip(pin, kn)):
        s = seldocs[j]
        assert s['query_p'] == int(pn['p'][r % pn['P']]) and s['kind'] == k
        rows.append({'doc': int(r // pn['P']), 'kind': k, 'p': s['query_p'], 'key_text': s['key_text'],
                     'value_text': s['value_text'], 'order': int(pn['f_order'][r]), 'count': int(pn['f_count'][r]),
                     'far': int(rawn[r, 2]), 'store_target_prob': float(pn['ps'][0][r]),
                     'key_surprisal_receipt': float(kq[j]), 'key_surprisal_selection': s['selection_key_bits'],
                     'key_percentile_in_natural_matched': float((key_va < kq[j]).mean() * 100),
                     'top1_surprisal': float(rawn[r, 1]),
                     'bits_A': float(an['A'][0][j]), 'bits_static_sc': float(an['A+store+cache'][0][j]),
                     'bits_gate': float(an['gate_full'][0][j]), 'top1_gate': bool(an['gate_full'][1][j]),
                     'store_weight_gate': float(an['gate_full'][2][j])})
    validity = {}
    for k, need in (('pair', 1), ('triple', 2)):
        rr = [r for r in rows if r['kind'] == k]
        ks = np.array([r['key_surprisal_receipt'] for r in rr])
        validity[k] = {
            'V1_store_once_seen_far': all(r['order'] == need and r['count'] == 1 and r['far'] == 1 and r['store_target_prob'] == 1.0 for r in rr),
            'V2_mean_A_bits': float(np.mean([r['bits_A'] for r in rr])),
            'V2_value_unguessable': bool(np.mean([r['bits_A'] for r in rr]) > 5.0),
            'V3_key_median_bits': float(np.median(ks)),
            'V3_key_iqr_bits': [float(np.percentile(ks, 25)), float(np.percentile(ks, 75))],
            'V3_key_min_max_bits': [float(ks.min()), float(ks.max())],
            'V3_frac_in_natural_q20_q80': float(((ks >= q20) & (ks <= q80)).mean()),
            'V3_median_near_natural': bool(abs(np.median(ks) - q50) <= 1.5),
            'V3_ok': bool(abs(np.median(ks) - q50) <= 1.5 and ((ks >= q20) & (ks <= q80)).mean() >= 0.75),
            'selection_vs_receipt_key_bits_maxabs': float(max(abs(r['key_surprisal_receipt'] - r['key_surprisal_selection']) for r in rr)),
        }
    g = tab_n['gate_full']
    verdict = {k: {'pass': g[k]['pass'], 'clear_fail': g[k]['bits'] >= CLEAR_FAIL_BITS} for k in ('pair', 'triple')}
    verdict['overall'] = ('PASS' if verdict['pair']['pass'] and verdict['triple']['pass'] else
                          'CLEAR FAIL' if verdict['pair']['clear_fail'] and verdict['triple']['clear_fail'] else
                          'PARTIAL' if verdict['pair']['pass'] or verdict['triple']['pass'] else 'FAIL (not clear)')
    verdict['design_valid'] = all(validity[k]['V1_store_once_seen_far'] and validity[k]['V2_value_unguessable'] and
                                  validity[k]['V3_ok'] for k in ('pair', 'triple'))
    out = {'analysis': 'Experiment 1(b): frozen qstore gate on ordinary-word planted keys (W = 128)',
           'rule': {'pass': f'gate_full bits < {PASS_BITS} and top-1 >= {PASS_TOP1}, per key length',
                    'clear_fail': f'gate_full bits >= {CLEAR_FAIL_BITS} on both key lengths'},
           'seed': args.seed, 'n_boot': nboot, 'job_id': args.job_id,
           'script': {'name': Path(__file__).name, 'sha256': G.sha256(Path(__file__))},
           'imports': {'name': 'qstore_gate.py', 'sha256': G.sha256(Path(G.__file__))},
           'runtime': {'python': sys.version.split()[0], 'numpy': np.__version__, 'platform': platform.platform()},
           'recapture_check': rc, 'frozen_reproduction': repro,
           'natural_matched_key_surprisal_q20_q50_q80': [q20, q50, q80], 'target_T_bits': sel['T_bits'],
           'selection_meta': {k: sel[k] for k in ('model', 'torch', 'transformers', 'device', 'dtype', 'attn',
                                                  'base_docs_sha256', 'planted_docs_sha256', 'word_vocab_size')},
           'validity': validity, 'verdict': verdict,
           'ordinary_keys': tab_n, 'paper_random_keys': tab_o, 'rows': rows,
           'paper_random_keys_mean_key_surprisal': {k: float(rawo[pio[ko == k], 0].mean()) for k in ('pair', 'triple')},
           'inputs': inputs}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1, allow_nan=False) + '\n')
    log('verdict', json.dumps(verdict))
    log('gate_full', json.dumps({k: (round(g[k]['bits'], 3), round(g[k]['top1'], 3)) for k in ('pair', 'triple')}))
    log('validity', json.dumps(validity))
    log('wrote', args.out)


if __name__ == '__main__':
    main()
