#!/usr/bin/env python3
"""Paired tests for the two "chance" comparisons of the instrument audit, over the 84 Tracr models.

The paper calls the concept subspace trace "statistically indistinguishable" from a matched-rank
random subspace (0.665 vs 0.644) and calls the two lab instruments in their mandated forms "at
chance" (grad x act 0.499 and write-site 0.462 against a 0.493 null). Only means were reported.
This script adds, for each comparison, on the primary metric (no-embedding node AUROC under the
benchmark's own data generators):

  * the per-model paired difference d_i = AUROC(method)_i - AUROC(comparator)_i,
  * its mean and median, with paired bootstrap 95% (and 90%) percentile intervals over models,
  * a two-sided Wilcoxon signed-rank test: exact (conditional on the observed mid-ranks, zero
    differences dropped) and a normal approximation with tie correction and no continuity
    correction, plus scipy's value when scipy is importable.

Comparisons (primary, `auroc_noemb`, comparator is the same model's own value):
  subspace  - subspace_rand   "statistically indistinguishable"
  gradxact  - null_noemb      "at chance" (instrument A lab form)
  writesite - null_noemb      "at chance" (instrument B lab form)
The same three are repeated on the secondary all-nodes universe (`auroc_all`, `null_all`).

Model set: as in the experiment's `analyze_rerun.py`, Tracr records with ok=True in the real-generator
file whose `case` also appears in the synthetic file (84 models).

Gate (fails loudly, before any test): the per-method means over that model set must reproduce the
paper's printed Section 5.1 table (real and synthetic columns, 16 rows each) to the printed three
decimals, and the model count must be 84.

Usage:
  python3 paired_tests.py DATA_DIR --out paired_tests.json [--n-boot 10000] [--seed 0]
DATA_DIR holds `real_full.json` (real-generator rerun) and `audit_ext.json` (synthetic first pass).
Needs Python 3 and numpy; scipy is optional (cross-check only).
"""
import argparse
import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path

import numpy as np

# Paper Section 5.1, no-embedding universe, means over 84 Tracr models (printed to 3 decimals).
# key -> (synthetic, real)
PRINTED = {
    "act_patch": (0.994, 0.990),
    "eap_ig": (0.970, 0.976),
    "eap": (0.935, 0.892),
    "gradxact_std_raw": (0.826, 0.842),
    "gradxact_mag": (0.798, 0.827),
    "writesite_rms_raw": (0.806, 0.809),
    "writesite_rms": (0.757, 0.778),
    "writesite_raw": (0.731, 0.708),
    "subspace": (0.662, 0.665),
    "subspace_rand": (0.667, 0.644),
    "subspace_rank1": (0.717, 0.635),
    "gradxact_mag_norm": (0.493, 0.523),
    "gradxact_rms": (0.484, 0.506),
    "gradxact": (0.481, 0.499),
    "writesite": (0.479, 0.462),
    "null": (0.493, 0.493),
}

COMPARISONS = [
    # name, method, comparator ("null" = the model's own random null), paper wording
    ("subspace_vs_matched_rank_random", "subspace", "subspace_rand", "statistically indistinguishable"),
    ("gradxact_lab_form_vs_null", "gradxact", "null", "at chance"),
    ("writesite_lab_form_vs_null", "writesite", "null", "at chance"),
]
UNIVERSES = [("no_embedding_primary", "auroc_noemb", "null_noemb"),
             ("all_nodes_secondary", "auroc_all", "null_all")]
EQUIV_MARGIN = 0.05   # the paper's own V1/V2/V3 tolerances ("<= null + 0.05", "|edge| < 0.05")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def model_set(real, synth):
    synth_cases = {r["case"] for r in synth}
    return [r for r in real if r.get("ok") and r.get("kind") == "tracr" and r["case"] in synth_cases]


def values(records, key, nkey, name):
    if name == "null":
        return [r.get(nkey) for r in records]
    return [(r.get(key) or {}).get(name) for r in records]


def gate(tracr, synth):
    rows, ok = [], len(tracr) == 84
    for name, (p_syn, p_real) in PRINTED.items():
        got = {}
        for label, recs in (("real", tracr), ("synthetic", synth)):
            v = [x for x in values(recs, "auroc_noemb", "null_noemb", name) if x is not None]
            got[label] = (float(np.mean(v)) if v else None, len(v))
        r_ok = got["real"][0] is not None and round(got["real"][0], 3) == p_real
        s_ok = got["synthetic"][0] is not None and round(got["synthetic"][0], 3) == p_syn
        ok &= r_ok and s_ok
        rows.append({"method": name, "printed_real": p_real, "recomputed_real": got["real"][0], "n_real": got["real"][1],
                     "printed_synthetic": p_syn, "recomputed_synthetic": got["synthetic"][0],
                     "n_synthetic": got["synthetic"][1], "match": bool(r_ok and s_ok)})
    return ok, rows


def wilcoxon_exact(d):
    """Two-sided exact signed-rank p, conditional on the observed |d| mid-ranks; zeros dropped."""
    d = d[d != 0]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "T_plus": None, "p_exact": None, "p_normal": None, "z": None}
    a = np.abs(d)
    order = np.argsort(a, kind="mergesort")
    ranks = np.empty(n)
    i = 0
    sa = a[order]
    while i < n:
        j = i
        while j + 1 < n and sa[j + 1] == sa[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    r2 = np.rint(2 * ranks).astype(np.int64)          # doubled mid-ranks are integers
    t2 = int(r2[d > 0].sum())
    total = int(r2.sum())
    dist = np.zeros(total + 1)
    dist[0] = 1.0
    for r in r2:                                       # each rank is + or - with probability 1/2
        new = dist * 0.5
        new[r:] += dist[:total + 1 - r] * 0.5
        dist = new
    cdf_lo = dist[:t2 + 1].sum()
    cdf_hi = dist[t2:].sum()
    p_exact = float(min(1.0, 2 * min(cdf_lo, cdf_hi)))
    # normal approximation with tie correction, no continuity correction
    _, counts = np.unique(ranks, return_counts=True)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - float(((counts ** 3) - counts).sum()) / 48.0
    t_plus = t2 / 2.0
    z = (t_plus - mu) / math.sqrt(var)
    p_norm = math.erfc(abs(z) / math.sqrt(2))
    return {"n_nonzero": n, "T_plus": t_plus, "T_minus": total / 2.0 - t_plus, "p_exact": p_exact,
            "z": z, "p_normal": p_norm, "n_tied_rank_groups": int((counts > 1).sum())}


def scipy_wilcoxon(d):
    try:
        import scipy
        from scipy.stats import wilcoxon
    except Exception:
        return None
    out = {"scipy": scipy.__version__}
    try:
        r = wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="auto")
        out["p_auto"] = float(r.pvalue)
        r = wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="approx", correction=False)
        out["p_approx"] = float(r.pvalue)
    except Exception as e:  # pragma: no cover
        out["error"] = repr(e)
    return out


def bootstrap(d, rng, n_boot):
    idx = rng.integers(0, len(d), (n_boot, len(d)))
    s = d[idx]
    means, meds = s.mean(1), np.median(s, 1)
    pct = lambda x, q: [float(np.percentile(x, q[0])), float(np.percentile(x, q[1]))]
    return {"mean_ci95": pct(means, (2.5, 97.5)), "mean_ci90": pct(means, (5, 95)),
            "median_ci95": pct(meds, (2.5, 97.5))}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data_dir", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--n-boot", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--job-id", default=os.environ.get("MRUN_JOB_ID"))
    args = ap.parse_args()
    files = ["real_full.json", "audit_ext.json"]
    real = json.loads((args.data_dir / files[0]).read_text())
    synth = json.loads((args.data_dir / files[1]).read_text())
    tracr = model_set(real, synth)
    gate_ok, gate_rows = gate(tracr, synth)
    out = {
        "analysis": "A3 paired tests, instrument audit (InterpBench, 84 Tracr models)",
        "seed": args.seed, "n_boot": args.n_boot, "job_id": args.job_id,
        "script": {"name": Path(__file__).name, "sha256": sha256(Path(__file__))},
        "inputs": [{"file": f, "sha256": sha256(args.data_dir / f), "bytes": (args.data_dir / f).stat().st_size}
                   for f in files],
        "runtime": {"python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform()},
        "n_models": len(tracr),
        "gate": {"passed": bool(gate_ok), "rule": "per-method means round to the printed Section 5.1 values "
                 "(3 decimals), real and synthetic columns; 84 models", "rows": gate_rows},
    }
    if not gate_ok:
        args.out.write_text(json.dumps(out, indent=1) + "\n")
        for r in gate_rows:
            if not r["match"]:
                print("GATE MISMATCH", r, file=sys.stderr)
        sys.exit("gate failed: recomputed means do not reproduce the printed table")
    print(f"gate passed: {len(tracr)} models, 32 printed means reproduced", flush=True)
    rng = np.random.default_rng(args.seed)
    out["equivalence_margin"] = EQUIV_MARGIN
    out["results"] = {}
    for uni, key, nkey in UNIVERSES:
        out["results"][uni] = {}
        for name, m, c, wording in COMPARISONS:
            a = values(tracr, key, nkey, m)
            b = values(tracr, key, nkey, c) if c != "null" else values(tracr, key, nkey, "null")
            pairs = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
            x = np.array([p[0] for p in pairs], dtype=np.float64)
            y = np.array([p[1] for p in pairs], dtype=np.float64)
            d = x - y
            bs = bootstrap(d, rng, args.n_boot)
            wx = wilcoxon_exact(d)
            res = {
                "method": m, "comparator": c if c != "null" else nkey, "paper_wording": wording,
                "n_pairs": int(len(d)), "n_zero_diff": int((d == 0).sum()),
                "mean_method": float(x.mean()), "mean_comparator": float(y.mean()),
                "mean_diff": float(d.mean()), "median_diff": float(np.median(d)),
                "n_method_above": int((d > 0).sum()), "n_method_below": int((d < 0).sum()),
                **bs, "wilcoxon": wx, "wilcoxon_scipy": scipy_wilcoxon(d),
                "ci95_excludes_zero": bool(bs["mean_ci95"][0] > 0 or bs["mean_ci95"][1] < 0),
                "ci90_within_margin": bool(-EQUIV_MARGIN < bs["mean_ci90"][0] and bs["mean_ci90"][1] < EQUIV_MARGIN),
            }
            out["results"][uni][name] = res
            print(f"{uni:22s} {name:34s} n={res['n_pairs']} diff={res['mean_diff']:+.4f} "
                  f"CI95=[{bs['mean_ci95'][0]:+.4f},{bs['mean_ci95'][1]:+.4f}] "
                  f"Wilcoxon p_exact={wx['p_exact']:.4g} p_norm={wx['p_normal']:.4g}", flush=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", args.out)


if __name__ == "__main__":
    main()
