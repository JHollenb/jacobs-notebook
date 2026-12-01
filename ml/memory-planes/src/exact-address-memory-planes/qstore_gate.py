#!/usr/bin/env python3
"""Confidence-gated qstore mixture, fitted on natural-text validation only, from the saved score receipts.

No model is run. Inputs are the qstore score receipts written by `src/qstore_score.py`, one directory per window
(`W32/`, `W128/`, `W512/`), each holding `{val,test,planted}_NNNN.npz` and `score_manifest.json`, plus
`planted_queries.json` (beside the receipts, or in the capture directory the manifest names), and the archived
replay output `qstore_results.json` used as the reproduction target.

Mixture at a scored position with longest matched store order o (o = 0: no match, store weight 0):
    p(v) = (1 - ls) [ (1 - lu) p_A(v) + lu p_cache(v) ] + ls p_store(v)
    ls = sigmoid(bs[o] + w . z) if o > 0 else 0,      lu = sigmoid(bu[o])
p_A is frozen Qwen2.5-1.5B restricted to the window (receipt `lp[0]`), p_store the exact document suffix-count
store at order o (`ps[0]`), p_cache the document unigram cache (`ps[2]`). bs, bu (9 + 9 scalars) and w are fitted
by L-BFGS on the 12 validation articles only (mean bits/token), initialised at the paper's static store+cache
weights with w = 0, then frozen and applied to the 40 test articles and the 8 planted articles.

Gate features z (all causal: built from tokens before the target and from model outputs at earlier positions or
at the target position before the target is seen), standardised with validation means/stds over matched positions:
  key_surprisal  sum over the o key tokens x[p-o..p-1] of -log2 p_A(token) (receipt `lp[0]` at those positions,
                 which are themselves scored), clipped to [0, 24].  Key tokens before the first scored position
                 (only the first <= 7 positions of each document) take the validation mean per-token surprisal.
  top1_surprisal -log2 of the windowed model's top-1 probability at p (`lptop[0]`), clipped to [0, 16].  This is
                 a lower bound on the model's full-vocabulary entropy; the entropy itself is not in the receipts.
  far            1 if the most recent earlier occurrence of the matched context and its follower does not lie
                 entirely inside the model's visible window (context start < window start), else 0.
  log_count      log2(1 + number of earlier occurrences of the matched context).
  follower_max   largest follower probability of the matched context (store concentration).
  key_x_far      key_surprisal * far.
Arms fitted here: order_only (w = 0: same parametrisation, no features), gate_full (all six), gate_no_boundary
(drops far and key_x_far), gate_shuffled_surprisal (key_surprisal permuted across matched positions within each
document, in validation, test and planted alike, key_x_far rebuilt from the permuted value).
Arms reproduced from `src/qstore_replay.py` (grid search on validation, code copied): A, A+store, A+store+cache,
A+storeconf, A+storeconf+cache. B (full-document Qwen) is reported for reference.

Gates (fail loudly before any new arm is reported): (1) receipt integrity: the store order, target store
probability and follower maximum recomputed from the token IDs equal the receipts; scored positions are contiguous;
(2) reproduction: the five replay arms' test bits, validation bits and planted bits / top-1 equal the archived
`qstore_results.json` to 1e-6.  The paper's printed values are compared too and reported, not gated.

Usage:
  python3 qstore_gate.py DATA_DIR --out qstore_gate.json [--windows W32 W128 W512] [--n-boot 10000] [--seed 0]
DATA_DIR holds the window directories and `qstore_results.json`.  Needs Python 3 and numpy only.
"""
import argparse
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path

import numpy as np

L2 = np.log(2)
MAXO = 8
T0 = time.time()
# ---- copied from src/qstore_replay.py (static arms) ----
G = np.unique(np.concatenate([[0], np.linspace(0.005, 0.1, 20), np.linspace(0.1, 0.99, 30)]))
G2 = [(a, b) for a in G for b in G if a + b <= 0.99 + 1e-9]
NBK = 36
CONF = np.array([0.5, 0.9, 1.0])
STATIC = ['A', 'A+store', 'A+store+cache', 'A+storeconf', 'A+storeconf+cache']
FEATS = ['key_surprisal', 'top1_surprisal', 'far', 'log_count', 'follower_max', 'key_x_far']
GATES = {'order_only': [], 'gate_full': FEATS,
         'gate_no_boundary': ['key_surprisal', 'top1_surprisal', 'log_count', 'follower_max'],
         'gate_shuffled_surprisal': FEATS}
# paper section 4.1 / planted table, printed values (compared, not gated)
PRINTED = {
    'W128': {'A': 3.519, 'A+store': 3.427, 'A+store+cache': 3.3945, 'B': 3.034,
             'planted': {'A+store': {'pair': (5.06, 0.125), 'triple': (4.18, 0.25)}}},
    'W32': {'A': 4.118, 'A+store': 3.908, 'A+store+cache': 3.848, 'B': 3.038},
    'W512': {'A': 3.181, 'A+store': 3.159, 'A+store+cache': 3.156, 'B': 3.032},
}


def log(*a):
    print(f'[{time.time() - T0:7.1f}s]', *a, flush=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def target_split(tokens, positions, starts):
    """copied from src/qstore.py: classify each target using only occurrences before it"""
    first, last = {}, {}
    new = np.zeros(len(positions), dtype=bool)
    inwin = np.zeros_like(new)
    far_any = np.zeros_like(new)
    row = 0
    for index, token in enumerate(tokens.tolist()):
        if index == positions[row]:
            new[row] = token not in last
            inwin[row] = last.get(token, -1) >= starts[row]
            far_any[row] = first.get(token, index) < starts[row]
            row += 1
            if row == len(positions):
                break
        first.setdefault(token, index)
        last[token] = index
    return {'new': new, 'inwin': inwin, 'far_only': (~new) & (~inwin), 'far_any': far_any}


def store_features(x, pos):
    """Exact causal doc store at each scored p: longest order o <= 8, count of earlier occurrences of the matched
    context, most recent follower index, follower max prob and the follower dict (for checking)."""
    x = x.tolist()
    st, want = {}, set(pos.tolist())
    o_, n_, j_, q_, tp_ = [], [], [], [], []
    for t in range(1, int(pos.max()) + 1):
        j = t - 1
        for k in range(1, MAXO + 1):
            if j - k < 0:
                break
            c = st.setdefault(tuple(x[j - k:j]), [{}, -1])
            c[0][x[j]] = c[0].get(x[j], 0) + 1
            c[1] = j
        if t in want:
            o, n, jl, qm, tp = 0, 0, -1, 0.0, 0.0
            for k in range(MAXO, 0, -1):
                if t - k < 0:
                    continue
                c = st.get(tuple(x[t - k:t]))
                if c:
                    tot = sum(c[0].values())
                    o, n, jl, qm = k, tot, c[1], max(c[0].values()) / tot
                    tp = c[0].get(x[t], 0) / tot
                    break
            o_.append(o), n_.append(n), j_.append(jl), q_.append(qm), tp_.append(tp)
    return (np.array(o_, np.int64), np.array(n_, np.int64), np.array(j_, np.int64), np.array(q_), np.array(tp_))


def load(d, g, W):
    fs = sorted(d.glob(f'{g}_[0-9][0-9][0-9][0-9].npz'))
    zs = []
    for path in fs:
        with np.load(path) as archive:
            zs.append(dict(archive))
    if not zs:
        return None, []
    o = {k: np.concatenate([z[k] for z in zs], axis=0 if k == 'U' else 1)
         for k in ('lp', 'top', 'lptop', 'ps', 'order', 'om_ps', 'om_lp', 'U', 'lpU', 'psU')}
    p, ws = zs[0]['p'].astype(np.int64), zs[0]['ws'].astype(np.int64)
    if any(not np.array_equal(z['p'], p) or not np.array_equal(z['ws'], ws) for z in zs):
        raise SystemExit(f'GATE FAIL {g}: documents use different scoring positions')
    if not np.array_equal(p, W + np.arange(len(p))):
        raise SystemExit(f'GATE FAIL {g}: scored positions are not contiguous from W')
    o['p'], o['ws'], o['P'] = p, ws, len(p)
    o['doc'] = np.repeat(np.arange(len(zs)), len(p))
    o['xs'] = [z['x'].astype(np.int64) for z in zs]
    o['tgt'] = np.concatenate([z['x'][z['p']] for z in zs]).astype(np.int64)
    return o, fs


# ---- static arms: copied logic of src/qstore_replay.py ----
def conf_bin(D):
    top = D['psU'][0].max(1)
    return np.where(top >= 1.0, 3, np.searchsorted(CONF, top, side='right'))


def stores_of(arm):
    return {'A': [], 'A+store': [0], 'A+store+cache': [0, 2], 'A+storeconf': [0], 'A+storeconf+cache': [0, 2]}[arm]


def bucket_of(arm, D):
    if arm.startswith('A+storeconf'):
        return D['order'][0].astype(np.int64) * 4 + conf_bin(D)
    return D['order'][0].astype(np.int64)


def static_fit(arm, D):
    rs = stores_of(arm)
    lam = np.zeros((NBK, len(rs)))
    if not rs:
        return lam
    b = bucket_of(arm, D)
    pm = np.exp(D['lp'][0].astype(np.float64))
    for o in np.unique(b):
        m = b == o
        ps = [D['ps'][r][m].astype(np.float64) for r in rs]
        if len(rs) == 1:
            ll = [np.log((1 - g) * pm[m] + g * ps[0]).sum() for g in G]
            lam[o] = [G[int(np.argmax(ll))]]
        else:
            ll = [np.log((1 - g - h) * pm[m] + g * ps[0] + h * ps[1]).sum() for g, h in G2]
            lam[o] = G2[int(np.argmax(ll))]
    return lam


def static_weights(arm, lam, D):
    """per-position (l_store, l_cache) of a static arm"""
    rs = stores_of(arm)
    b = bucket_of(arm, D)
    n = len(b)
    ls, lc = np.zeros(n), np.zeros(n)
    if 0 in rs:
        ls = lam[b, rs.index(0)]
    if 2 in rs:
        lc = lam[b, rs.index(2)]
    return ls, lc


def mix_eval(ls, lc, D):
    """bits, top-1 correct, top-1 exact flag for p = (1 - ls - lc) p_A + ls p_store + lc p_cache"""
    la = 1 - ls - lc
    pt = la * np.exp(D['lp'][0].astype(np.float64)) + ls * D['ps'][0] + lc * D['ps'][2]
    mu = la[:, None] * np.exp(D['lpU'][0].astype(np.float64)) + ls[:, None] * D['psU'][0] + lc[:, None] * D['psU'][2]
    bound = la * np.exp(D['om_lp'][0].astype(np.float64)) + ls * D['om_ps'][0] + lc * D['om_ps'][2]
    k = mu.argmax(1)
    best = mu[np.arange(len(k)), k]
    pred = D['U'][np.arange(len(k)), k]
    return -np.log2(pt), pred == D['tgt'], best >= bound


# ---- gate ----
def features(D, mean_tok_surprisal, rng=None):
    """raw feature matrix (n, 6) in FEATS order; rng: permute key_surprisal within each document over matched rows"""
    s = -D['lp'][0].astype(np.float64) / L2                      # surprisal of the target at each scored row
    P = D['P']
    o, n_occ, jl, qm = D['f_order'], D['f_count'], D['f_last'], D['f_qmax']
    key = np.zeros(len(o))
    rows = np.arange(len(o))
    q_in_doc = rows % P
    for u in range(1, MAXO + 1):                                 # key token at p - u is scored row q - u
        use = o >= u
        ok = use & (q_in_doc - u >= 0)
        key[ok] += s[rows[ok] - u]
        key[use & ~ok] += mean_tok_surprisal
    key = np.clip(key, 0, 24)
    if rng is not None:
        for d in np.unique(D['doc']):
            m = np.flatnonzero((D['doc'] == d) & (o > 0))
            key[m] = key[rng.permutation(m)]
    top1 = np.clip(-D['lptop'][0].astype(np.float64) / L2, 0, 16)
    ws = np.tile(D['ws'], len(D['xs']))
    far = ((jl - o) < ws).astype(np.float64) * (o > 0)
    return np.stack([key, top1, far, np.log2(1 + n_occ), qm, key * far], 1)


def sig(v):
    return 1 / (1 + np.exp(-v))


def gate_lams(theta, Z, o, nf):
    bs, bu, w = theta[:9], theta[9:18], theta[18:18 + nf]
    eta = np.clip(bs[o] + (Z @ w if nf else 0), -60, 60)
    ls = sig(eta) * (o > 0)
    lu = sig(bu[o])
    return ls, lu


def gate_loss(theta, Z, o, pa, ps, pc, nf):
    ls, lu = gate_lams(theta, Z, o, nf)
    base = (1 - lu) * pa + lu * pc
    p = (1 - ls) * base + ls * ps
    N = len(p)
    f = float(-np.log(p).sum() / N / L2)
    dLdp = -1.0 / (p * N * L2)
    gs = dLdp * (ps - base) * ls * (1 - ls)                       # zero where o == 0 (ls == 0)
    gu = dLdp * (1 - ls) * (pc - pa) * lu * (1 - lu)
    g = np.zeros_like(theta)
    g[:9] = np.bincount(o, gs, 9)
    g[9:18] = np.bincount(o, gu, 9)
    if nf:
        g[18:] = gs @ Z
    return f, g


def lbfgs(fg, x0, maxit=1000, m=10):
    x = x0.copy()
    fx, g = fg(x)
    S, Y = [], []
    small, it, status = 0, 0, 'maxit'
    for it in range(1, maxit + 1):
        q = g.copy()
        al = []
        for s, y in reversed(list(zip(S, Y))):
            rho = 1.0 / (y @ s)
            a = rho * (s @ q)
            q -= a * y
            al.append((rho, a))
        r = q * ((S[-1] @ Y[-1]) / (Y[-1] @ Y[-1])) if S else q / max(1.0, float(np.abs(q).max()))
        for (s, y), (rho, a) in zip(zip(S, Y), reversed(al)):
            r += s * (a - rho * (y @ r))
        d = -r
        if g @ d >= 0:
            d, S, Y = -g, [], []
        t = 1.0
        while True:
            xn = x + t * d
            fn, gn = fg(xn)
            if np.isfinite(fn) and fn <= fx + 1e-4 * t * (g @ d):
                break
            t *= 0.5
            if t < 1e-14:
                return x, fx, it, 'linesearch_stalled'
        s, y = xn - x, gn - g
        if s @ y > 1e-16:
            S.append(s), Y.append(y)
            S, Y = S[-m:], Y[-m:]
        small = small + 1 if fx - fn < 1e-12 else 0
        x, fx, g = xn, fn, gn
        if np.abs(g).max() < 1e-9:
            status = 'gtol'
            break
        if small >= 10:
            status = 'ftol'
            break
    return x, fx, it, status


def logit(v):
    v = np.clip(v, 1e-4, 1 - 1e-4)
    return np.log(v / (1 - v))


def gate_eval(theta, Zs, D, nf):
    ls, lu = gate_lams(theta, Zs, D['f_order'], nf)
    return mix_eval(ls, (1 - ls) * lu, D) + (ls,)


# ---- statistics ----
def boot_ratio(vals, doc, mask, idx):
    nd = idx.shape[1]
    s = np.bincount(doc[mask], vals[mask], nd)
    c = np.bincount(doc[mask], None, nd).astype(np.float64)
    r = s[idx].sum(1) / np.maximum(c[idx].sum(1), 1)
    return [float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))]


def summary(vals, doc, mask, idx):
    if not mask.any():
        return {'n': 0, 'mean': None, 'ci95': None}
    return {'n': int(mask.sum()), 'mean': float(vals[mask].mean()), 'ci95': boot_ratio(vals, doc, mask, idx)}


def one(d, W, args, rng_shuf, rng_boot, archived, inputs, rel):
    log(W, 'loading', rel)
    sm = json.loads((d / 'score_manifest.json').read_text())
    inputs.append({'file': f'{rel}/score_manifest.json', 'sha256': sha256(d / 'score_manifest.json')})
    sets = {}
    for g in ('val', 'test', 'planted'):
        D, fs = load(d, g, sm['W'])
        if D is None:
            raise SystemExit(f'GATE FAIL {W}: no {g} receipts')
        for f in fs:
            inputs.append({'file': f'{rel}/{f.name}', 'sha256': sha256(f)})
        sets[g] = D
    integ = {'order_mismatch': 0, 'target_store_prob_maxabs': 0.0, 'follower_max_maxabs': 0.0, 'rows': 0}
    for g, D in sets.items():
        fo, fn, fj, fq, ftp = [], [], [], [], []
        for x in D['xs']:
            o, n, j, q, tp = store_features(x, D['p'])
            fo.append(o), fn.append(n), fj.append(j), fq.append(q), ftp.append(tp)
        D['f_order'], D['f_count'], D['f_last'] = np.concatenate(fo), np.concatenate(fn), np.concatenate(fj)
        D['f_qmax'], tp = np.concatenate(fq), np.concatenate(ftp)
        integ['rows'] += len(tp)
        integ['order_mismatch'] += int((D['f_order'] != D['order'][0]).sum())
        integ['target_store_prob_maxabs'] = max(integ['target_store_prob_maxabs'], float(np.abs(tp - D['ps'][0]).max()))
        qr = np.where(D['order'][0] > 0, D['psU'][0].max(1), 0.0)
        integ['follower_max_maxabs'] = max(integ['follower_max_maxabs'], float(np.abs(D['f_qmax'] - qr).max()))
    if integ['order_mismatch'] or integ['target_store_prob_maxabs'] > 1e-6 or integ['follower_max_maxabs'] > 1e-6:
        raise SystemExit(f'GATE FAIL {W}: receipts disagree with stores recomputed from token ids: {integ}')
    log(W, 'integrity ok', integ)
    va, te, pl = sets['val'], sets['test'], sets['planted']
    spl = {g: None for g in sets}
    for g, D in sets.items():
        sp = [target_split(x, D['p'], D['ws']) for x in D['xs']]
        spl[g] = {k: np.concatenate([s[k] for s in sp]) for k in sp[0]}
    # planted query rows
    qpath = d / 'planted_queries.json'
    if not qpath.is_file():
        qpath = Path(sm['cap']) / 'planted_queries.json'
    inputs.append({'file': f'{rel}/planted_queries.json' if qpath.parent == d else
                   f'capture:{Path(sm["cap"]).name}/planted_queries.json', 'sha256': sha256(qpath)})
    qs = json.loads(qpath.read_text())
    offsets = {int(pos): i for i, pos in enumerate(pl['p'])}
    pidx, kinds = [], []
    for di, q in enumerate(qs[:len(pl['xs'])]):
        for kind, pp, tg, src in q:
            if pp not in offsets or not 0 <= src < pp or pl['xs'][di][pp] != tg or pl['xs'][di][src] != tg:
                raise SystemExit(f'GATE FAIL {W}: planted document {di} does not match its query metadata')
            pidx.append(di * pl['P'] + offsets[pp])
            kinds.append(kind)
    pidx, kinds = np.array(pidx), np.array(kinds)
    pdoc = pidx // pl['P']

    # ---- static arms (replay) and reproduction gate ----
    res = {'W': sm['W'], 'S': sm['S'], 'n_val': len(va['xs']), 'n_test': len(te['xs']), 'n_planted': len(pl['xs']),
           'positions': {'val': int(len(va['tgt'])), 'test': int(len(te['tgt']))}, 'integrity': integ}
    bits, top, lam_s, planted = {}, {}, {}, {}
    weights = {}
    repro = []
    for arm in STATIC:
        lam = static_fit(arm, va)
        ls, lc = static_weights(arm, lam, te)
        b, t1, ex = mix_eval(ls, lc, te)
        bits[arm], top[arm], lam_s[arm] = b, t1, ls
        vb = mix_eval(*static_weights(arm, lam, va), va)[0].mean()
        pb, pt1, _ = mix_eval(*static_weights(arm, lam, pl), pl)
        planted[arm] = (pb[pidx], pt1[pidx], static_weights(arm, lam, pl)[0][pidx])
        if arm == 'A+store+cache':
            weights['A+store+cache'] = {f'order{o}': [float(v) for v in lam[o]] for o in range(9)}
            static_sc = lam
        a = archived['arms'][arm]
        chk = {'arm': arm, 'test_bits': float(b.mean()), 'archived_test_bits': a['bits'],
               'val_bits': float(vb), 'archived_val_bits': a['val_bits']}
        ok = abs(chk['test_bits'] - a['bits']) < 1e-6 and abs(chk['val_bits'] - a['val_bits']) < 1e-6
        for k in ('pair', 'triple'):
            ap_ = archived['planted'][arm][k]
            mb, mt = float(pb[pidx][kinds == k].mean()), float(pt1[pidx][kinds == k].mean())
            chk[f'planted_{k}'] = [mb, mt]
            chk[f'archived_planted_{k}'] = [ap_['bits'], ap_['top1']]
            ok &= abs(mb - ap_['bits']) < 1e-6 and abs(mt - ap_['top1']) < 1e-9
        chk['match'] = bool(ok)
        repro.append(chk)
    res['reproduction'] = repro
    if not all(c['match'] for c in repro):
        raise SystemExit(f'GATE FAIL {W}: static arms do not reproduce the archived replay: '
                         + json.dumps([c for c in repro if not c['match']]))
    log(W, 'reproduction ok', {c['arm']: round(c['test_bits'], 5) for c in repro})
    bits['B'] = -te['lp'][1].astype(np.float64) / L2
    top['B'] = te['top'][1] == te['tgt']
    pB = -pl['lp'][1].astype(np.float64) / L2
    planted['B'] = (pB[pidx], (pl['top'][1] == pl['tgt'])[pidx], np.zeros(len(pidx)))
    printed = []
    for k, v in PRINTED.get(W, {}).items():
        if k == 'planted':
            for arm, kk in v.items():
                for kind, (pbits, ptop) in kk.items():
                    mb = float(planted[arm][0][kinds == kind].mean())
                    mt = float(planted[arm][1][kinds == kind].mean())
                    printed.append({'item': f'planted {arm} {kind}', 'printed': [pbits, ptop], 'recomputed': [mb, mt],
                                    'rounds_to_printed': round(mb, 2) == pbits and abs(mt - ptop) < 1e-9})
            continue
        dec = len(str(v).split('.')[1])
        got = float(bits[k].mean())
        printed.append({'item': f'test bits {k}', 'printed': v, 'recomputed': got, 'rounds_to_printed': round(got, dec) == v})
    res['printed_check'] = printed

    # ---- gate arms ----
    mtok = float((-va['lp'][0].astype(np.float64) / L2).mean())
    raw = {g: features(D, mtok) for g, D in sets.items()}
    raw_sh = {g: features(D, mtok, rng_shuf) for g, D in sets.items()}
    matched = va['f_order'] > 0
    pa = np.exp(va['lp'][0].astype(np.float64))
    ps_, pc_ = va['ps'][0].astype(np.float64), va['ps'][2].astype(np.float64)
    ls0, lc0 = static_sc[:9, 0], static_sc[:9, 1]                 # static store+cache weights per matched order
    theta0_base = np.concatenate([logit(ls0), logit(lc0 / (1 - ls0))])   # lu = l_cache / (1 - l_store)
    theta0_base[0] = 0.0                                          # order 0 store weight is masked to zero
    res['feature_definition'] = FEATS
    res['gates'] = {}
    for gname, fl in GATES.items():
        src = raw_sh if gname == 'gate_shuffled_surprisal' else raw
        cols = [FEATS.index(f) for f in fl]
        mu = src['val'][matched][:, cols].mean(0) if cols else np.zeros(0)
        sd = src['val'][matched][:, cols].std(0) if cols else np.zeros(0)
        sd = np.where(sd > 0, sd, 1.0)
        Zs = {g: (src[g][:, cols] - mu) / sd if cols else np.zeros((len(src[g]), 0)) for g in sets}
        nf = len(cols)
        th0 = np.concatenate([theta0_base, np.zeros(nf)])
        fg = lambda th: gate_loss(th, Zs['val'], va['f_order'], pa, ps_, pc_, nf)
        f0 = fg(th0)[0]
        th, fv, iters, status = lbfgs(fg, th0)
        b, t1, ex, ls = gate_eval(th, Zs['test'], te, nf)
        bits[gname], top[gname], lam_s[gname] = b, t1, ls
        pb, pt1, _, pls = gate_eval(th, Zs['planted'], pl, nf)
        planted[gname] = (pb[pidx], pt1[pidx], pls[pidx])
        res['gates'][gname] = {'features': fl, 'n_params': 18 + nf, 'val_bits_at_init': f0, 'val_bits_fitted': fv,
                               'lbfgs_iters': iters, 'lbfgs_status': status,
                               'order_bias': th[:9].tolist(), 'cache_logit': th[9:18].tolist(),
                               'feature_weight_standardised': dict(zip(fl, th[18:].tolist())),
                               'feature_mean_val_matched': dict(zip(fl, mu.tolist())),
                               'feature_std_val_matched': dict(zip(fl, sd.tolist())),
                               'test_top1_exact_frac': float(ex.mean())}
        log(W, gname, 'val', round(f0, 5), '->', round(fv, 5), status, iters, 'test', round(float(b.mean()), 5))

    # ---- tables ----
    arms = ['A', 'B'] + STATIC[1:] + list(GATES)
    nd = len(te['xs'])
    idx = rng_boot.integers(0, nd, (args.n_boot, nd))
    masks = {'all': np.ones(len(te['tgt']), bool), **spl['test'],
             'store_match': te['f_order'] > 0, 'match_far': raw['test'][:, 2] > 0}
    key_te = raw['test'][:, 0]
    masks['rare_far_wrong_follower'] = (te['f_order'] > 0) & (raw['test'][:, 2] > 0) & (key_te >= 10) & (te['ps'][0] == 0)
    masks['rare_far_right_follower'] = (te['f_order'] > 0) & (raw['test'][:, 2] > 0) & (key_te >= 10) & (te['ps'][0] > 0)
    A_, B_ = float(bits['A'].mean()), float(bits['B'].mean())
    res['natural_test'] = {}
    for a in arms:
        row = {k: summary(bits[a], te['doc'], m, idx) for k, m in masks.items()}
        row['top1'] = float(top[a].mean())
        row['gap_recovered'] = (A_ - row['all']['mean']) / (A_ - B_)
        if a in lam_s:
            row['mean_store_weight_matched'] = float(lam_s[a][masks['store_match']].mean())
        res['natural_test'][a] = row
    res['paired_test'] = {}
    for ref in ('A+store+cache', 'A+storeconf+cache', 'order_only'):
        for a in arms:
            if a == ref or a in ('A', 'B'):
                continue
            dd = bits[ref] - bits[a]                               # > 0: arm a saves bits relative to ref
            res['paired_test'][f'{ref} -> {a}'] = {k: summary(dd, te['doc'], m, idx) for k, m in masks.items()}
    pidx_boot = rng_boot.integers(0, len(pl['xs']), (args.n_boot, len(pl['xs'])))
    res['planted'] = {}
    for a in arms:
        pb, pt1, pls = planted[a]
        res['planted'][a] = {}
        for k in ('pair', 'triple'):
            m = kinds == k
            res['planted'][a][k] = {'n': int(m.sum()), 'bits': float(pb[m].mean()),
                                    'bits_ci95_doc': boot_ratio(pb, pdoc, m, pidx_boot),
                                    'top1': float(pt1[m].mean()),
                                    'top1_ci95_doc': boot_ratio(pt1.astype(np.float64), pdoc, m, pidx_boot),
                                    'mean_store_weight': float(pls[m].mean()),
                                    'pass': bool(pb[m].mean() < 1.0 and pt1[m].mean() >= 0.75)}
    # feature context: planted query keys vs natural matched keys
    kp = raw['planted'][pidx, 0]
    kv = raw['val'][matched, 0]
    res['key_surprisal_context'] = {
        'planted_pair_mean': float(kp[kinds == 'pair'].mean()), 'planted_triple_mean': float(kp[kinds == 'triple'].mean()),
        'planted_far_frac': float(raw['planted'][pidx, 2].mean()),
        'planted_log_count_mean': float(raw['planted'][pidx, 3].mean()),
        'val_matched_percentiles_50_90_99': [float(np.percentile(kv, q)) for q in (50, 90, 99)],
        'val_matched_frac_ge_planted_pair_mean': float((kv >= kp[kinds == 'pair'].mean()).mean()),
        'val_matched_far_frac': float(raw['val'][matched, 2].mean()),
        'test_rare_far_wrong_follower_n': int(masks['rare_far_wrong_follower'].sum()),
        'test_rare_far_right_follower_n': int(masks['rare_far_right_follower'].sum())}
    res['static_weights'] = weights
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('data_dir', type=Path)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--windows', nargs='+', default=['W32', 'W128', 'W512'])
    ap.add_argument('--archived', default='qstore_results.json', help='archived replay output, relative to DATA_DIR')
    ap.add_argument('--n-boot', type=int, default=10000)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--job-id', default=os.environ.get('MRUN_JOB_ID'))
    args = ap.parse_args()
    arch_path = args.data_dir / args.archived
    archived = json.loads(arch_path.read_text())
    inputs = [{'file': args.archived, 'sha256': sha256(arch_path)}]
    out = {'analysis': 'A4 qstore confidence gate (exact-address memory planes)', 'seed': args.seed,
           'n_boot': args.n_boot, 'job_id': args.job_id,
           'script': {'name': Path(__file__).name, 'sha256': sha256(Path(__file__))},
           'runtime': {'python': sys.version.split()[0], 'numpy': np.__version__, 'platform': platform.platform()},
           'bootstrap': 'document-level resampling, percentile 95% interval of the pooled per-token mean',
           'windows': {}}
    rng_shuf = np.random.default_rng(args.seed)
    rng_boot = np.random.default_rng(args.seed + 1)
    for W in args.windows:
        out['windows'][W] = one(args.data_dir / W, W, args, rng_shuf, rng_boot, archived[W], inputs, W)
    out['inputs'] = inputs
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1, allow_nan=False) + '\n')
    log('wrote', args.out)


if __name__ == '__main__':
    main()
