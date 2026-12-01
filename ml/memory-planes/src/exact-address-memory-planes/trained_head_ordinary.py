#!/usr/bin/env python3
"""Archived layer-20 `bothc` head (the paper's trained arm, `qattach` L20 `bothc`, W = 128) on the ordinary-key
planted documents. Evaluation only: no training and no refit (`trained-head-ordinary-prereg.md`).

The head is loaded strictly into the pipeline's own `QHead` and scored by the pipeline's own
`qattach_mid.evaluate` with the pointer mixture on, as in the paper's run. Planted rows are read with the
pipeline's `qattach_mid.load_group` from two existing captures that both hold the residual entering layer 20:

  ARCH_CAP  the paper's random-key planted capture (`cap_W128_L20`)
  NEW_CAP   the ordinary-key planted capture from experiment 1(b)

Gates (fail loudly, before any ordinary-key number is computed):
  G1  hash of the frozen upper layers + final norm + embedding equals the archived run's frozen_sha256_before
  G2  on the random-key set the archived head reproduces the archived per-query result (ARCH_RES planted_check):
      mean bits within 0.01 per key length, top-1 differing on at most one query, paper rounding 2.62/0.66, 1.84/0.94
  G3  all 64 ordinary-key queries present, captured target equals the planted value, window-only bits > 5

Intervals: 95% document bootstrap over the 8 planted documents, resample indices drawn as in `ordinary_gate.py`
(numpy default_rng(seed + 1); random-key indices first, then ordinary-key indices).

usage: python trained_head_ordinary.py ARCH_CAP NEW_CAP HEAD ARCH_RES PREREG --out OUT.json [--n-boot 10000] [--seed 0]
needs the paper pipeline (`qattach_mid.py`, `qattach_train.py`, `qattach_common.py` and their imports) importable.
"""
import argparse
import hashlib
import json
import math
import os
import platform
import sys
import time
from glob import glob
from pathlib import Path

import numpy as np
import torch

import qattach_common as Q
import qattach_mid as QM
from qattach_train import QHead

W, S, LAYER = 128, 32, 20
KINDS = {'pair': 'one_token', 'triple': 'two_token'}
PAPER = {'pair': (2.62, 0.66), 'triple': (1.84, 0.94)}
T0 = time.time()


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def boot_ratio(vals, doc, mask, idx):
    """Copied from qstore_gate.boot_ratio: per-resample sum over drawn documents / count over drawn documents."""
    nd = idx.shape[1]
    s = np.bincount(doc[mask], vals[mask], nd)
    c = np.bincount(doc[mask], None, nd).astype(np.float64)
    r = s[idx].sum(1) / np.maximum(c[idx].sum(1), 1)
    return [float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))]


@torch.no_grad()
def head_diag(head, d, E, bs=8):
    """Head-side quantities at every scored row, from the same head call qattach_mid.forward makes:
    lam = pointer-mixture weight, mass = pointer mass off the null slot, qy = share of that mass on slots whose
    value is the target, in_slots = target among candidate slot values, g1 = residual-add gate, mass_far."""
    nw = d['hres'].shape[0]
    keys = ('lam', 'mass', 'qy', 'in_slots', 'g1', 'mass_far')
    out = {k: [] for k in keys}
    for s in range(0, nw, bs):
        wi = torch.arange(s, min(nw, s + bs))
        h = d['hres'][wi].to(QM.DEV)
        n, ln, D = h.shape
        y = d['y'].view(-1, S)[wi].to(QM.DEV).reshape(-1)
        b = {k: d[k][wi].to(QM.DEV).reshape(n * ln, *d[k].shape[2:]) for k in QM.FEATS}
        _, a, hl = head(h.float().reshape(n * ln, D), b, E)
        sc = lambda t: t.reshape(n, ln, *t.shape[1:])[:, W - 1:].reshape(n * S, *t.shape[1:])
        a_s, b_s, hl_s = sc(a), {k: sc(v) for k, v in b.items()}, sc(hl)
        mass = a_s.sum(-1)
        hit = (b_s['vtok'] == y[:, None]).float()
        out['lam'].append((torch.sigmoid(head.gate_logit(hl_s, b_s, second=True))[:, 0] * mass).clamp(max=1 - 1e-6))
        out['mass'].append(mass)
        out['qy'].append((a_s * hit).sum(-1) / mass.clamp(min=1e-30))
        out['in_slots'].append(hit.amax(-1) > 0)
        out['g1'].append(torch.sigmoid(head.gate_logit(hl_s, b_s))[:, 0])
        out['mass_far'].append((a_s * (~b_s['inwin']).float()).sum(-1))
    return {k: torch.cat(v).cpu().numpy() for k, v in out.items()}


def score_split(m, head, cap, E):
    d = QM.load_group(cap, 'planted', W, S, LAYER, False)
    qs = json.load(open(os.path.join(cap, 'planted_queries.json')))
    if d is None or d['n_docs'] != len(qs):
        raise SystemExit(f'GATE FAIL: {cap}: planted documents with hL{LAYER}: {None if d is None else d["n_docs"]}, '
                         f'queries for {len(qs)}')
    rA = QM.evaluate(m, LAYER, None, d, E, W, S)                   # window-only A, upper layers rerun (no head)
    QM.MIX[0] = True                                                # bothc: pointer mixture on, as in the paper's run
    rC = QM.evaluate(m, LAYER, head, d, E, W, S)
    dg = head_diag(head, d, E)
    p, _, _ = Q.scored(W, S)
    y = d['y'].cpu().numpy()
    rows = []
    for di, q in enumerate(qs):
        for kind, pp, tgt, src in q:
            i = di * len(p) + (pp - W)
            if int(y[i]) != int(tgt):
                raise SystemExit(f'GATE FAIL: {cap} doc {di} p {pp}: captured target {y[i]} != planted value {tgt}')
            rows.append({'kind': kind, 'doc': di, 'p': int(pp), 'src': int(src), 'tgt': int(tgt),
                         'bitsA': float(-rA['lp'][i] / math.log(2)), 'bitsB': float(-d['lpB'][i] / math.log(2)),
                         'bitsC': float(-rC['lp'][i] / math.log(2)), 'topA': bool(rA['top'][i] == tgt),
                         'topB': bool(d['topB'][i] == tgt), 'topC': bool(rC['top'][i] == tgt),
                         **{k: (bool(v[i]) if k == 'in_slots' else float(v[i])) for k, v in dg.items()}})
    a_diff = np.abs(rA['lp'] - d['lpA'])
    return rows, {'n_docs': d['n_docs'], 'A_rerun_vs_captured_maxdiff_nats': float(a_diff.max()),
                  'A_rerun_vs_captured_meandiff_nats': float(a_diff.mean()),
                  'head_mass_far_mean_all_rows': float(rC['mass_far'].mean())}


def table(rows, idx):
    doc = np.array([r['doc'] for r in rows])
    kind = np.array([r['kind'] for r in rows])
    res = {}
    for k, name in KINDS.items():
        m = kind == k
        e = {'n': int(m.sum())}
        for arm in ('A', 'B', 'C'):
            b = np.array([r['bits' + arm] for r in rows])
            t = np.array([r['top' + arm] for r in rows], np.float64)
            e[arm] = {'bits': float(b[m].mean()), 'bits_ci95_doc': boot_ratio(b, doc, m, idx),
                      'top1': float(t[m].mean()), 'top1_ci95_doc': boot_ratio(t, doc, m, idx)}
        for f in ('lam', 'mass', 'qy', 'g1', 'mass_far'):
            e['head_' + f + '_mean'] = float(np.mean([r[f] for r, mm in zip(rows, m) if mm]))
        e['target_in_slots'] = float(np.mean([r['in_slots'] for r, mm in zip(rows, m) if mm]))
        res[name] = e
    return res


def main():
    ap = argparse.ArgumentParser()
    for a in ('arch_cap', 'new_cap', 'head', 'arch_res', 'prereg'):
        ap.add_argument(a)
    ap.add_argument('--out', required=True)
    ap.add_argument('--n-boot', type=int, default=10000)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--job-id', default=os.environ.get('MRUN_JOB_ID'))
    args = ap.parse_args()
    torch.manual_seed(109)
    torch.backends.cuda.matmul.allow_tf32 = False

    inputs = []
    for tag, cap in (('arch_cap', args.arch_cap), ('new_cap', args.new_cap)):
        for f in sorted(glob(os.path.join(cap, 'planted_[0-9][0-9][0-9][0-9].npz'))) + \
                [os.path.join(cap, 'planted_queries.json'), os.path.join(cap, 'manifest.json')]:
            inputs.append({'file': f'{tag}/{os.path.basename(f)}', 'sha256': sha256(f)})
    for tag, f in (('head', args.head), ('arch_res', args.arch_res), ('prereg', args.prereg)):
        inputs.append({'file': f'{tag}/{os.path.basename(f)}', 'sha256': sha256(f)})
    man = {t: json.load(open(os.path.join(c, 'manifest.json'))) for t, c in (('arch_cap', args.arch_cap),
                                                                             ('new_cap', args.new_cap))}
    if man['arch_cap']['model_safetensors_sha256'] != man['new_cap']['model_safetensors_sha256']:
        raise SystemExit('GATE FAIL: the two captures were made with different model weights')
    arch = json.load(open(args.arch_res))

    m = QM.load_upper(LAYER)
    E = m.model.embed_tokens.weight.float()
    sha_up = QM.upper_sha(m, LAYER)
    g1 = sha_up == arch['frozen_sha256_before']
    log('G1 frozen upper layers match archived run', g1)
    if not g1:
        raise SystemExit('GATE FAIL G1: frozen upper layers differ from the archived run')

    head = QHead(1536, 1.0, count=True, both=True).to(QM.DEV)      # s0 only initialises logscale; loaded below
    st = torch.load(args.head, map_location=QM.DEV)
    head.load_state_dict(st['head'], strict=True)
    head.eval()
    npar = sum(p.numel() for p in head.parameters())
    if npar != arch['head_params']:
        raise SystemExit(f'GATE FAIL: head has {npar} parameters, archived run {arch["head_params"]}')

    rng_b = np.random.default_rng(args.seed + 1)
    idx_o = rng_b.integers(0, 8, (args.n_boot, 8))
    idx_n = rng_b.integers(0, 8, (args.n_boot, 8))

    # random-key set first: reproduction gate G2
    rows_o, info_o = score_split(m, head, args.arch_cap, E)
    arows = arch['planted_check']['rows']
    g2 = {}
    for k in KINDS:
        mine = [r for r in rows_o if r['kind'] == k]
        old = [r for r in arows if r['kind'] == k]
        db = abs(np.mean([r['bitsC'] for r in mine]) - np.mean([r['bitsC'] for r in old]))
        nflip = sum(a['topC'] != b['topC'] for a, b in zip(mine, old))
        bits_m, top_m = float(np.mean([r['bitsC'] for r in mine])), float(np.mean([r['topC'] for r in mine]))
        g2[KINDS[k]] = {'n': len(mine), 'n_archived': len(old), 'bits': bits_m, 'top1': top_m,
                        'bits_archived': float(np.mean([r['bitsC'] for r in old])),
                        'abs_diff_mean_bits': float(db),
                        'max_abs_diff_query_bits': float(max(abs(a['bitsC'] - b['bitsC']) for a, b in zip(mine, old))),
                        'top1_flips': int(nflip),
                        'paper_rounding_match': (round(bits_m, 2), round(top_m, 2)) == PAPER[k],
                        'pass': bool(len(mine) == len(old) == 32 and db <= 0.01 and nflip <= 1
                                     and (round(bits_m, 2), round(top_m, 2)) == PAPER[k])}
    log('G2', json.dumps(g2))
    if not all(v['pass'] for v in g2.values()):
        json.dump({'gate_failed': 'G2', 'G2': g2, 'inputs': inputs}, open(args.out, 'w'), indent=1)
        raise SystemExit('GATE FAIL G2: archived head does not reproduce the paper on random keys; stopping')

    # ordinary-key set
    rows_n, info_n = score_split(m, head, args.new_cap, E)
    tab_o, tab_n = table(rows_o, idx_o), table(rows_n, idx_n)
    g3 = {name: {'n': tab_n[name]['n'], 'bitsA': tab_n[name]['A']['bits'],
                 'pass': bool(tab_n[name]['n'] == 32 and tab_n[name]['A']['bits'] > 5.0)} for name in KINDS.values()}
    log('G3', json.dumps(g3))
    valid = all(v['pass'] for v in g3.values())

    per = {}
    for name in KINDS.values():
        c = tab_n[name]['C']
        lo, hi = tab_o[name]['C']['bits_ci95_doc']
        per[name] = {'pass': bool(c['bits'] < 1.0 and c['top1'] >= 0.75), 'bits': c['bits'], 'top1': c['top1'],
                     'random_key_bits': tab_o[name]['C']['bits'], 'drop_bits': c['bits'] - tab_o[name]['C']['bits'],
                     'random_key_halfwidth': (hi - lo) / 2,
                     'drop_exceeds_halfwidth': bool(c['bits'] - tab_o[name]['C']['bits'] > (hi - lo) / 2)}
    if all(v['pass'] for v in per.values()):
        verdict = 'PASS'
    elif any(v['pass'] for v in per.values()):
        verdict = 'PARTIAL'
    elif all(v['bits'] >= 3.0 for v in per.values()):
        verdict = 'CLEAR FAIL'
    else:
        verdict = 'FAIL (not clear)'
    if not valid:
        verdict += ' (design condition G3 not met)'
    log('verdict', verdict, json.dumps(per))

    import transformers
    res = {
        'question': 'archived qattach L20 bothc head (W=128), no training or refit, on ordinary-key planted facts',
        'job_id': args.job_id, 'seed': args.seed, 'n_boot': args.n_boot, 'torch_manual_seed': 109,
        'bootstrap': 'document bootstrap over 8 planted documents; idx = default_rng(seed+1).integers(0, 8, (n_boot, 8)), '
                     'random-key draw first, then ordinary-key draw (as ordinary_gate.py)',
        'gates': {'G1_frozen_upper_sha256': sha_up, 'G1_pass': g1, 'G2_reproduction_random_keys': g2,
                  'G3_ordinary_validity': g3},
        'verdict': verdict, 'per_key_length': per,
        'random_keys': {'table': tab_o, **info_o}, 'ordinary_keys': {'table': tab_n, **info_n},
        'rows': {'random_keys': rows_o, 'ordinary_keys': rows_n},
        'head': {'params': npar, 'checkpoint_hist': st.get('hist')},
        'model': {'name': 'Qwen2.5-1.5B', 'safetensors_sha256': man['new_cap']['model_safetensors_sha256'],
                  'dtype': 'bfloat16 weights, sdpa, fp32 logits through tied embedding, tf32 off'},
        'runtime': {'python': sys.version.split()[0], 'numpy': np.__version__, 'torch': torch.__version__,
                    'transformers': transformers.__version__, 'device': torch.cuda.get_device_name(0),
                    'machine': platform.machine(), 'system': platform.system(),
                    'peak_vram_mb': torch.cuda.max_memory_allocated() / 2**20},
        'script': {'name': Path(__file__).name, 'sha256': sha256(__file__)},
        'imports': [{'name': n, 'sha256': sha256(Path(__file__).with_name(n))}
                    for n in ('qattach_mid.py', 'qattach_train.py', 'qattach_common.py', 'hybrid_tf_core.py',
                              'hybrid_v2_core.py') if Path(__file__).with_name(n).is_file()],
        'inputs': inputs,
    }
    json.dump(res, open(args.out, 'w'), indent=1)
    log('saved', args.out)


if __name__ == '__main__':
    main()
