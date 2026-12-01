#!/usr/bin/env python3
"""Identity-clustered 95% intervals for the six Table 2 rows that print item-bootstrap intervals.

Extends the identity-clustered re-estimate used for the first four rows of Table 2
(P1-B, analyze_B_clustered.py) to the four blind-band rows and the two causal-band rows.
numpy only; reads the archived per-row report.json files and changes nothing.

For each cell:
  * admitted rows only; identity = the row's `subject` field;
  * sanity gate: the recomputed item-level median of every arm must equal the published
    median (each experiment's own results/analysis.json) to 1e-6, otherwise no interval is
    reported for that cell and the script exits non-zero;
  * item bootstrap (resample rows), identical to the experiment's own estimator;
  * identity-clustered bootstrap (resample identities with replacement, pool all admitted rows
    of each drawn identity, recompute the median), identical to analyze_B_clustered.py;
  * 2.5 / 97.5 percentiles, 10,000 replicates, numpy default_rng(seed) per arm.

Usage:
  python3 clustered_intervals.py DATA_ROOT --out clustered_intervals.json [--n-boot 10000] [--seed 0]

DATA_ROOT is the directory that holds the two experiment trees
  2026-10-05-e20-nonqwen-families/results/...
  2026-10-05-e20-causal-band-phi2-gpt2xl/results/...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

NONQWEN = "2026-10-05-e20-nonqwen-families/results"
CAUSAL = "2026-10-05-e20-causal-band-phi2-gpt2xl/results"

# (key, label, report path relative to DATA_ROOT, analysis.json relative path, how to read it)
CELLS = [
    ("olmo2_blind", "OLMo-2-0425-1B (blind band L12-15)",
     f"{NONQWEN}/olmo2_identity-fac79d734926/report.json", f"{NONQWEN}/analysis.json", "olmo2_identity-fac79d734926"),
    ("pythia14b_blind", "Pythia-1.4B (blind band L13-18)",
     f"{NONQWEN}/pythia14b_identity-e093b5325d6a/report.json", f"{NONQWEN}/analysis.json", "pythia14b_identity-e093b5325d6a"),
    ("phi2_blind", "Phi-2 (blind band L14-21)",
     f"{NONQWEN}/phi2_identity-fb1e48741857/report.json", f"{NONQWEN}/analysis.json", "phi2_identity-fb1e48741857"),
    ("phi2_causal", "Phi-2 (causal band L21-28)",
     f"{CAUSAL}/phi2_causal-44dad3c44dcb/report.json", f"{CAUSAL}/analysis.json", "phi2"),
    ("gpt2xl_blind", "GPT-2 XL (blind band L36-47)",
     f"{NONQWEN}/gpt2xl_identity-3c01953f57c1/report.json", f"{NONQWEN}/analysis.json", "gpt2xl_identity-3c01953f57c1"),
    ("gpt2xl_causal", "GPT-2 XL (causal band L31-42)",
     f"{CAUSAL}/gpt2xl_causal-9b2004c8795d/report.json", f"{CAUSAL}/analysis.json", "gpt2xl"),
]

# Published full-precision medians, transcribed from each experiment's results/analysis.json
# (the source of Table 2 rows 5-10). "outside" = retained fraction under the matched-width
# earlier-band block; Table 2's "earlier-band removed" column is 1 - outside.
PUBLISHED = {
    "olmo2_blind": {"block": 1.0873967854962112, "rescue": 0.9413636707690718,
                    "wrong": -0.0032414913005120874, "outside": 1.0581188151176684},
    "pythia14b_blind": {"block": 1.2943021343581353, "rescue": 1.6238607024195766,
                        "wrong": -0.2235312806548902, "outside": 1.279090078606142},
    "phi2_blind": {"block": 0.03308191746475556, "rescue": 0.6418326205495452,
                   "wrong": -0.24860803200518175, "outside": 0.8963128622576289},
    "phi2_causal": {"block": 0.48502397603294933, "rescue": 0.8622341868002774,
                    "wrong": -0.17681567765850834, "outside": 1.0 - 0.017164302368482653},
    "gpt2xl_blind": {"block": 0.16008283390867914, "rescue": 0.6577653146339988,
                     "wrong": 0.09472055274490727, "outside": 0.6356442287980252},
    "gpt2xl_causal": {"block": 0.8877219137407704, "rescue": 1.2026269897471085,
                      "wrong": 0.046230175558462205, "outside": 1.0 - (-0.17778413630213308)},
}

# What Table 2 of the paper currently prints for these rows (3-decimal medians, item CIs,
# identities column). Recorded for the side-by-side; not used by the gate.
PAPER = {
    "olmo2_blind": {"ids_printed": "14*", "rows_printed": 42, "block": [1.087, 0.975, 1.276],
                    "rescue": [0.941, 0.917, 1.001], "earlier_removed": -0.058, "wrong": -0.003},
    "pythia14b_blind": {"ids_printed": "14*", "rows_printed": 34, "block": [1.294, 1.167, 1.360],
                        "rescue": [1.624, 1.553, 1.782], "earlier_removed": -0.279, "wrong": -0.224},
    "phi2_blind": {"ids_printed": "14*", "rows_printed": 41, "block": [0.033, -0.034, 0.058],
                   "rescue": [0.642, 0.578, 0.709], "earlier_removed": 0.104, "wrong": -0.249},
    "phi2_causal": {"ids_printed": "14**", "rows_printed": 41, "block": [0.485, 0.402, 0.517],
                    "rescue": [0.862, 0.789, 0.942], "earlier_removed": 0.017, "wrong": -0.177},
    "gpt2xl_blind": {"ids_printed": "14*", "rows_printed": 37, "block": [0.160, 0.105, 0.195],
                     "rescue": [0.658, 0.620, 0.688], "earlier_removed": 0.364, "wrong": 0.095},
    "gpt2xl_causal": {"ids_printed": "14**", "rows_printed": 37, "block": [0.888, 0.829, 1.022],
                      "rescue": [1.203, 1.097, 1.270], "earlier_removed": -0.178, "wrong": 0.046},
}

ARMS = {
    "block": lambda r: r.get("mediated_fraction_of_seed_effect"),
    "rescue": lambda r: r["arms"]["recipient_plus_seeded_band_rescue"]["fraction_of_actual_seed_effect"],
    "wrong": lambda r: r["arms"]["recipient_plus_wrong_seeded_band"]["fraction_of_actual_seed_effect"],
    "outside": lambda r: r["arms"]["seed_plus_precommit_outside_block"]["fraction_of_actual_seed_effect"],
}
GATE_TOL = 1e-6


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def finite(xs):
    return [x for x in xs if x is not None and math.isfinite(x)]


def item_bootstrap(values, n_boot, seed):
    vals = np.asarray(finite(values), dtype=float)
    if vals.size == 0:
        return {"median": None, "lo": None, "hi": None, "n_rows": 0}
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, vals.size, size=(n_boot, vals.size))
    meds = np.median(vals[idx], axis=1)
    return {"median": float(np.median(vals)), "lo": float(np.percentile(meds, 2.5)),
            "hi": float(np.percentile(meds, 97.5)), "n_rows": int(vals.size)}


def cluster_bootstrap(rows_by_subject, armfn, n_boot, seed):
    """Resample identities with replacement; carry all of a drawn identity's admitted rows."""
    per_subj = {s: finite([armfn(r) for r in rs]) for s, rs in rows_by_subject.items()}
    per_subj = {s: v for s, v in per_subj.items() if v}
    subjects = list(per_subj.keys())
    if not subjects:
        return {"median": None, "lo": None, "hi": None, "n_ids": 0, "n_rows": 0}
    all_vals = [x for s in subjects for x in per_subj[s]]
    rng = np.random.default_rng(seed)
    S = len(subjects)
    meds = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        pick = rng.integers(0, S, size=S)
        pooled = []
        for j in pick:
            pooled.extend(per_subj[subjects[j]])
        meds[b] = np.median(pooled)
    return {"median": float(np.median(all_vals)), "lo": float(np.percentile(meds, 2.5)),
            "hi": float(np.percentile(meds, 97.5)), "n_ids": S, "n_rows": len(all_vals)}


def excludes_zero(ci):
    if ci.get("lo") is None:
        return None
    return bool(ci["lo"] > 0 or ci["hi"] < 0)


def published_from_analysis(analysis: dict, selector: str) -> dict:
    """Read the published medians back out of the experiment's own analysis.json."""
    if "new_cells" in analysis:  # blind-band experiment
        cell = next(c for c in analysis["new_cells"] if c["job"] == selector)
        return {"block": cell["block_removed"]["median"], "rescue": cell["rescue_recovered"]["median"],
                "wrong": cell["wrong_identity_retained"]["median"],
                "outside": cell["outside_band_retained"]["median"]}
    rr = analysis["models"][selector]["rerun"]  # causal-band experiment
    return {"block": rr["block_removed"]["median"], "rescue": rr["rescue_recovered"]["median"],
            "wrong": rr["wrong_identity_retained"]["median"],
            "outside": 1.0 - rr["outside_band_removed_median"]}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data_root", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--n-boot", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--job-id", default=os.environ.get("MRUN_JOB_ID"))
    args = ap.parse_args()
    root = args.data_root

    out = {
        "schema": "tfc-table2-identity-clustered-v1",
        "method": ("admitted rows only; identity = `subject`. Item bootstrap resamples rows; "
                   "identity-clustered bootstrap resamples identities with replacement and pools "
                   "all admitted rows of each drawn identity, then recomputes the arm median. "
                   "2.5/97.5 percentiles. Sanity gate: recomputed item median == published median "
                   f"(experiment's analysis.json) within {GATE_TOL}, else no interval is reported."),
        "n_boot": args.n_boot, "seed": args.seed,
        "rng": "numpy.random.default_rng(seed), re-seeded per (cell, arm, estimator)",
        "job_id": args.job_id,
        "script": {"name": Path(__file__).name, "sha256": sha256(Path(__file__))},
        "runtime": {"python": sys.version.split()[0], "numpy": np.__version__,
                    "machine": platform.machine(), "system": platform.system()},
        "inputs": [], "cells": [],
    }
    seen_inputs = set()
    all_ok = True
    for key, label, rel, analysis_rel, selector in CELLS:
        rp, apath = root / rel, root / analysis_rel
        for r in (rel, analysis_rel):
            if r not in seen_inputs:
                seen_inputs.add(r)
                out["inputs"].append({"file": r, "sha256": sha256(root / r), "bytes": (root / r).stat().st_size})
        rep = json.loads(rp.read_text())
        analysis = json.loads(apath.read_text())
        pub_file = published_from_analysis(analysis, selector)
        transcription_ok = all(abs(pub_file[a] - PUBLISHED[key][a]) < 1e-12 for a in ARMS)

        rows = [r for r in rep["rows"] if r.get("admitted")]
        by_subj = defaultdict(list)
        for r in rows:
            by_subj[r["subject"]].append(r)
        panel = list(rep.get("resolved_subjects") or [])
        all_subjects = sorted({r["subject"] for r in rep["rows"]})
        cell = {
            "key": key, "label": label, "report": rel,
            "mediator_layers": rep.get("mediator_layers"), "seed_layer": rep.get("seed_layer"),
            "outside_layers": rep.get("outside_layers"),
            "n_rows_total": len(rep["rows"]), "n_admitted_rows": len(rows),
            "n_identities_admitted": len(by_subj),
            "n_identities_in_panel": len(panel) if panel else len(all_subjects),
            "identities_with_no_admitted_row": sorted(set(panel or all_subjects) - set(by_subj)),
            "rows_per_identity": {s: len(v) for s, v in sorted(by_subj.items())},
            "paper_table2": PAPER[key],
            "published_medians_transcription_matches_analysis_json": transcription_ok,
            "sanity_gate": {}, "item_bootstrap": {}, "identity_clustered_bootstrap": {},
        }
        gate_ok = transcription_ok
        for arm, fn in ARMS.items():
            vals = finite([fn(r) for r in rows])
            got = float(np.median(vals)) if vals else None
            exp = PUBLISHED[key][arm]
            ok = got is not None and abs(got - exp) < GATE_TOL
            cell["sanity_gate"][arm] = {"published_median": exp, "recomputed_median": got,
                                        "abs_diff": None if got is None else abs(got - exp),
                                        "match_1e6": ok}
            gate_ok &= ok
        cell["sanity_gate_pass"] = bool(gate_ok)
        all_ok &= gate_ok
        if gate_ok:
            for arm, fn in ARMS.items():
                ib = item_bootstrap([fn(r) for r in rows], args.n_boot, args.seed)
                cb = cluster_bootstrap(by_subj, fn, args.n_boot, args.seed)
                ib["excludes_zero"] = excludes_zero(ib)
                cb["excludes_zero"] = excludes_zero(cb)
                cell["item_bootstrap"][arm] = ib
                cell["identity_clustered_bootstrap"][arm] = cb
            o_cb = cell["identity_clustered_bootstrap"]["outside"]
            cell["earlier_band_removed"] = {"median": 1.0 - o_cb["median"],
                                            "clustered_lo": 1.0 - o_cb["hi"], "clustered_hi": 1.0 - o_cb["lo"]}
            # Does the recomputed item interval reproduce the interval printed in the paper?
            cell["item_ci_matches_paper_3dp"] = {
                arm: [round(cell["item_bootstrap"][arm][k], 3) for k in ("median", "lo", "hi")] == PAPER[key][arm]
                for arm in ("block", "rescue")}
        out["cells"].append(cell)

        print(f"\n=== {label}: rows={len(rows)} ids={len(by_subj)} "
              f"(missing: {cell['identities_with_no_admitted_row']}) gate={'PASS' if gate_ok else 'FAIL'}")
        if gate_ok:
            for arm in ARMS:
                ib = cell["item_bootstrap"][arm]; cb = cell["identity_clustered_bootstrap"][arm]
                print(f"  {arm:8s} median={ib['median']:+.4f}  item[{ib['lo']:+.3f},{ib['hi']:+.3f}]"
                      f"  clustered[{cb['lo']:+.3f},{cb['hi']:+.3f}]  excl0={cb['excludes_zero']}")
        else:
            for arm, g in cell["sanity_gate"].items():
                print(f"  {arm:8s} published={g['published_median']} recomputed={g['recomputed_median']}")

    out["sanity_gate_all_pass"] = bool(all_ok)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=2) + "\n")
    print("\nSANITY GATE:", "ALL PASS" if all_ok else "FAIL", "| wrote", args.out)
    return 0 if all_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
