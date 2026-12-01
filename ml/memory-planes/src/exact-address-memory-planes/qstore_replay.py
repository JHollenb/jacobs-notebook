"""qstore replay: mix the frozen model with the untrained stores, from qstore_score.py outputs (CPU only, no model).

Mixture at a scored position: p(v) = (1 - sum_r l_r) p_model(v) + sum_r l_r p_store_r(v).
The weights l are chosen on the 12 validation articles only (grid search maximising validation log-likelihood),
then applied unchanged to the 40 test articles and the 8 planted articles.
  X              model alone, X = A (window) or B (full document prefix)
  X+cache        r = cache, one weight
  X+store        r = doc suffix-count store, one weight per matched order 0..8 (order 0 = no match: store is empty)
  X+ctrl_realw   r = ctrl (another document's store), the real store's weights, indexed by ctrl's own matched order
  X+ctrl_ownw    r = ctrl, its own weights fitted on validation the same way
  X+store+cache  r = store and cache, a weight pair per matched store order (2-D grid)
  X+storeconf, X+storeconf+cache   as +store / +store+cache, but the weight is indexed by (matched order, bin of the
                 store's own top-1 probability: <.5, .5-.9, .9-<1, =1): 36 cells instead of 9.  Still untrained:
                 the cells are chosen on validation like every other weight.
W = 128 only: paired comparisons against the trained qattach heads on the same positions (lp_<tag>_test.npz).
Top-1: argmax of the mixture over the candidate set U; flagged exact where best(U) >= the largest value any token
outside U can reach ((1 - sum l) max p_model outside U + sum l_r max p_store_r outside store r's top-K).
Run qstore_replay.py --help for input paths.
"""
import argparse
import json
import os
from pathlib import Path

import numpy as np

from qstore import target_split

L2 = np.log(2)
G = np.unique(np.concatenate([[0], np.linspace(0.005, 0.1, 20), np.linspace(0.1, 0.99, 30)]))
G2 = [(a, b) for a in G for b in G if a + b <= 0.99 + 1e-9]
NB = 2000


def load(d, g):
    fs = sorted(d.glob(f'{g}_[0-9][0-9][0-9][0-9].npz'))
    zs = []
    for path in fs:
        with np.load(path) as archive:
            zs.append(dict(archive))
    if not zs:
        return None
    # position axis: 0 for U (P, M), else 1 ((2|3, P) and (2|3, P, M))
    o = {k: np.concatenate([z[k] for z in zs], axis=0 if k == 'U' else 1)
         for k in ('lp', 'top', 'lptop', 'ps', 'order', 'om_ps', 'om_lp', 'U', 'lpU', 'psU')}
    p, ws = zs[0]['p'], zs[0]['ws']
    if any(not np.array_equal(z['p'], p) or not np.array_equal(z['ws'], ws) for z in zs):
        raise ValueError(f'{g} documents use different scoring positions or windows')
    o['p'], o['ws'] = p.astype(np.int64), ws.astype(np.int64)
    P = len(p)
    o['doc'] = np.repeat(np.arange(len(zs)), P)
    o['xs'] = [z['x'].astype(np.int64) for z in zs]
    o['tgt'] = np.concatenate([z['x'][z['p']] for z in zs]).astype(np.int64)
    o['size0'] = np.stack([z['size0'] for z in zs])
    o['ctrl_src'] = [str(z['ctrl_src']) for z in zs]
    o['P'] = P
    return o


ARMS = ['', '+cache', '+store', '+ctrl_realw', '+ctrl_ownw', '+store+cache', '+storeconf', '+storeconf+cache']
NBK = 36
CONF = np.array([0.5, 0.9, 1.0])


def conf_bin(D):
    """bin of the doc store's top-1 probability (its top-K tokens are all in U, so the max over U is exact)"""
    top = D['psU'][0].max(1)
    return np.where(top >= 1.0, 3, np.searchsorted(CONF, top, side='right'))


def stores_of(arm):
    return {'': [], '+cache': [2], '+store': [0], '+ctrl_realw': [1], '+ctrl_ownw': [1], '+store+cache': [0, 2],
            '+storeconf': [0], '+storeconf+cache': [0, 2]}[arm]


def bucket_of(arm, D):
    if arm == '+cache':
        return np.zeros(D['order'].shape[1], np.int64)
    if arm.startswith('+ctrl'):
        return D['order'][1].astype(np.int64)
    if arm.startswith('+storeconf'):
        return D['order'][0].astype(np.int64) * 4 + conf_bin(D)
    return D['order'][0].astype(np.int64)


def fit(arm, a, D):
    """weights table (NBK, n_stores) chosen on validation D (cells without validation positions stay 0)"""
    rs = stores_of(arm)
    lam = np.zeros((NBK, len(rs)))
    if not rs:
        return lam
    b = bucket_of(arm, D)
    pm = np.exp(D['lp'][a].astype(np.float64))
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


def evaluate(arm, a, lam, D):
    rs = stores_of(arm)
    b = bucket_of(arm, D)
    l = lam[b] if rs else np.zeros((len(b), 0))                       # (n, n_stores)
    ls = l.sum(1)
    pt = (1 - ls) * np.exp(D['lp'][a].astype(np.float64))
    mu = (1 - ls)[:, None] * np.exp(D['lpU'][a].astype(np.float64))
    bound = (1 - ls) * np.exp(D['om_lp'][a].astype(np.float64))
    for j, r in enumerate(rs):
        pt = pt + l[:, j] * D['ps'][r]
        mu = mu + l[:, j, None] * D['psU'][r]
        bound = bound + l[:, j] * D['om_ps'][r]
    k = mu.argmax(1)
    best = mu[np.arange(len(k)), k]
    pred = D['U'][np.arange(len(k)), k]
    return -np.log2(pt), (pred == D['tgt']), best >= bound


def splits(D):
    sp = [target_split(x, D['p'], D['ws']) for x in D['xs']]
    out = {k: np.concatenate([s[k] for s in sp]) for k in sp[0]}
    out['store_match'] = D['order'][0] > 0
    out['store_nomatch'] = D['order'][0] == 0
    return out


def boot(d, doc, m, rng):
    nd = int(doc.max()) + 1
    s = np.bincount(doc[m], d[m], nd)
    c = np.bincount(doc[m], None, nd).astype(np.float64)
    idx = rng.integers(0, nd, (NB, nd))
    r = s[idx].sum(1) / np.maximum(c[idx].sum(1), 1)
    return [float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))]


PAIRS = [('A', 'A+store'), ('A', 'A+cache'), ('A+cache', 'A+store'), ('A+ctrl_ownw', 'A+store'),
         ('A+ctrl_realw', 'A+store'), ('A+cache', 'A+store+cache'), ('A', 'A+store+cache'), ('B', 'B+store'),
         ('B', 'B+cache'), ('B+cache', 'B+store'), ('B+cache', 'B+store+cache'), ('A+store+cache', 'B'),
         ('A+store', 'A+storeconf'), ('A+store+cache', 'A+storeconf+cache'), ('A+cache', 'A+storeconf+cache')]
HEADS = {'qattach C@L20 bothc': 'W128_L20_bothc', 'qattach C final add': 'W128_final_add',
         'qattach D@L20 shuf': 'W128_L20_shuf', 'qattach D final shuf': 'W128_final_shuf'}
HPAIRS = [('A+store+cache', 'qattach C@L20 bothc'), ('A+storeconf+cache', 'qattach C@L20 bothc'),
          ('A+store+cache', 'qattach C final add'), ('A+store+cache', 'qattach D final shuf'),
          ('A+store+cache', 'qattach D@L20 shuf'), ('A+cache', 'qattach D final shuf'), ('A+cache', 'qattach D@L20 shuf')]


def mean_or_none(values):
    return float(values.mean()) if values.size else None


def fraction_recovered(base, full, arm):
    if None in (base, full, arm) or base == full:
        return None
    return (base - arm) / (base - full)


def paired_summary(diff, doc, mask, rng):
    if not mask.any():
        return {'bits_saved': None, 'ci95': None}
    return {'bits_saved': float(diff[mask].mean()), 'ci95': boot(diff, doc, mask, rng)}


def one(d, qattach_dir=None):
    sm = json.loads((d / 'score_manifest.json').read_text())
    W, S = sm['W'], sm['S']
    te, va, pl = load(d, 'test'), load(d, 'val'), load(d, 'planted')
    if te is None or va is None:
        raise ValueError(f'{d}: replay requires test and validation receipts')
    res_lam = {}
    res = {'W': W, 'S': S, 'positions_test': int(len(te['tgt'])), 'n_test': len(te['xs']), 'n_val': len(va['xs']),
           'n_planted': len(pl['xs']) if pl else 0, 'score_checks': sm['checks'], 'weights': {}, 'arms': {}, 'paired': {}}
    spl = splits(te)
    bits, top = {}, {}
    for a, X in ((0, 'A'), (1, 'B')):
        for arm in ARMS:
            nm = X + arm
            if arm == '+ctrl_realw':
                lam = res_lam[X + '+store']
            else:
                lam = fit(arm, a, va)
            res_lam[nm] = lam
            if stores_of(arm):
                if arm == '+cache':
                    res['weights'][nm] = float(lam[0, 0])
                elif arm.startswith('+storeconf'):
                    res['weights'][nm] = {f'order{o // 4}_conf{["<.5", ".5-.9", ".9-1", "=1"][o % 4]}': [round(float(v), 4) for v in lam[o]]
                                          for o in range(NBK) if lam[o].any()}
                else:
                    res['weights'][nm] = {f'order{o}': [round(float(v), 4) for v in lam[o]] for o in range(9)}
            bt, t1, ex = evaluate(arm, a, lam, te)
            bits[nm], top[nm] = bt, t1
            row = {'bits': float(bt.mean()), 'top1': float(t1.mean()), 'top1_exact_frac': float(ex.mean())}
            for k, m in spl.items():
                row[k] = {'n': int(m.sum()), 'bits': mean_or_none(bt[m]), 'top1': mean_or_none(t1[m])}
            bv, _, _ = evaluate(arm, a, lam, va)
            row['val_bits'] = float(bv.mean())
            res['arms'][nm] = row
    A, B = res['arms']['A']['bits'], res['arms']['B']['bits']
    for nm, r in res['arms'].items():
        r['gap_recovered'] = fraction_recovered(A, B, r['bits'])
        r['far_only_gap_recovered'] = fraction_recovered(
            res['arms']['A']['far_only']['bits'], res['arms']['B']['far_only']['bits'], r['far_only']['bits'])
    rng = np.random.default_rng(109)
    allm = np.ones(len(te['tgt']), bool)
    for a1, a2 in PAIRS:
        dd = bits[a1] - bits[a2]                         # > 0: a2 is better (bits saved by a2 relative to a1)
        res['paired'][f'{a1} -> {a2}'] = {k: paired_summary(dd, te['doc'], m, rng)
                                          for k, m in [('all', allm)] + [(k, spl[k]) for k in ('inwin', 'far_only', 'far_any', 'new')]}
    if W == 128 and qattach_dir is not None:
        res['qattach_heads'] = {}
        for hn, tag in HEADS.items():
            fn = qattach_dir / f'lp_{tag}_test.npz'
            if not os.path.exists(fn):
                continue
            with np.load(fn) as archive:
                h = dict(archive)
            assert (h['doc'] == te['doc']).all()
            dA = float(np.abs(h['lpA'] - te['lp'][0]).max())
            mA = float(np.abs(h['lpA'] - te['lp'][0]).mean())
            # final-layer heads store the captured A (exact); L20 heads store A from rerunning layers 20..27 in bf16
            # (QATTACH-FINDINGS: mean 0.012, max 0.22 nats per position): same positions, kernel noise only
            assert dA < (1e-4 if 'final' in tag else 0.5) and mA < 0.05, (tag, dA, mA)
            bits[hn] = -h['lpC'].astype(np.float64) / L2
            res['qattach_heads'][hn] = {'bits': float(bits[hn].mean()), 'top1': float((h['topC'] == te['tgt']).mean()),
                                        'lpA_maxabs_vs_ours': dA, 'lpA_meanabs_vs_ours': mA,
                                        **{k: {'bits': mean_or_none(bits[hn][m])} for k, m in spl.items()}}
        for a1, a2 in HPAIRS:
            if a2 in bits:
                dd = bits[a1] - bits[a2]
                res['paired'][f'{a1} -> {a2}'] = {k: paired_summary(dd, te['doc'], m, rng)
                                                  for k, m in [('all', allm)] + [(k, spl[k]) for k in ('inwin', 'far_only', 'far_any', 'new')]}
    # store statistics on test
    o = te['order'][0]
    res['store'] = {'match_rate': float((o > 0).mean()), 'order_hist': np.bincount(o, minlength=9).tolist(),
                    'target_in_store_frac': float((te['ps'][0] > 0).mean()),
                    'target_in_store_frac_given_match': mean_or_none(te['ps'][0][o > 0] > 0),
                    'ctrl_match_rate': float((te['order'][1] > 0).mean()),
                    'target_in_cache_frac': float((te['ps'][2] > 0).mean()),
                    'entries_mean_per_doc_(context,next)': float(te['size0'][:, 0].mean()),
                    'distinct_contexts_mean_per_doc': float(te['size0'][:, 1].mean())}
    # planted queries
    if pl:
        query_path = d / 'planted_queries.json'
        if not query_path.is_file() and sm.get('cap'):
            query_path = Path(sm['cap']) / 'planted_queries.json'
        if not query_path.is_file():
            raise ValueError(f'{d}: copy planted_queries.json beside the score manifest')
        qs = json.loads(query_path.read_text())
        if len(qs) < len(pl['xs']):
            raise ValueError('planted query metadata is missing documents')
        offsets = {pos: index for index, pos in enumerate(pl['p'])}
        idx, kinds = [], []
        for di, q in enumerate(qs[:len(pl['xs'])]):
            for kind, pp, tg, src in q:
                if pp not in offsets or not 0 <= src < pp or pl['xs'][di][pp] != tg or pl['xs'][di][src] != tg:
                    raise ValueError(f'planted document {di} does not match its query metadata')
                idx.append(di * pl['P'] + offsets[pp])
                kinds.append(kind)
        idx, kinds = np.array(idx, dtype=np.int64), np.array(kinds, dtype=str)
        res['planted'] = {}
        for a, X in ((0, 'A'), (1, 'B')):
            for arm in ARMS:
                nm = X + arm
                bt, t1, ex = evaluate(arm, a, res_lam[nm], pl)
                res['planted'][nm] = {k: {'n': int((kinds == k).sum()), 'bits': mean_or_none(bt[idx][kinds == k]),
                                          'top1': mean_or_none(t1[idx][kinds == k])} for k in ('pair', 'triple')}
        res['planted']['store_order_at_queries'] = {k: np.bincount(pl['order'][0][idx][kinds == k], minlength=9).tolist()
                                                    for k in ('pair', 'triple')}
        res['planted']['store_p_target_at_queries'] = {k: mean_or_none(pl['ps'][0][idx][kinds == k]) for k in ('pair', 'triple')}
    return res


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('output', type=Path)
    parser.add_argument('score_dirs', type=Path, nargs='+')
    parser.add_argument('--qattach-dir', type=Path, help='optional folder of existing paired head receipts')
    args = parser.parse_args()
    out = {}
    for d in args.score_dirs:
        result = one(d, args.qattach_dir)
        key = f"W{result['W']}"
        if key in out:
            parser.error(f'more than one receipt directory for {key}')
        out[key] = result
        print(key, {name: round(row['bits'], 4) for name, row in result['arms'].items()}, flush=True)
    args.output.write_text(json.dumps(out, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    main()
