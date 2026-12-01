#!/usr/bin/env python3
"""Split-half stability of the joint-window band selection (Table 2 causal-band rows).

The causal band for GPT-2 XL and Phi-2 was chosen on the same admitted rows it was then scored
on. This script re-derives the split-half check the paper describes: choose the window on a random
half, evaluate the median joint block on the other half, repeat over seeded random splits.

Selection rule (taken verbatim from the experiment's own code, pick_joint_band.py lines 37-45 and
analyze.py lines 126-131 of 2026-10-05-e20-causal-band-phi2-gpt2xl):
  * per window, the median over admitted rows of the per-row joint `block_removed_fraction`
    (None and non-finite values dropped, as in worker_joint_window.aggregate /
    run_sae_comparison.bootstrap_median_ci; a window with no finite value counts as 0.0);
  * candidate windows exclude any window that contains the fixed seed layer
    (all windows are used if that leaves none);
  * the band is the argmax of that median; ties go to the earliest window
    (python max with key (median, -start)).

Two split types, each with --n-splits splits:
  rows        random half of admitted rows (selection half = floor(n/2) rows, held-out = the rest)
  identities  random half of admitted identities (`subject`; selection half = floor(S/2)
              identities with all their admitted rows, held-out = the remaining identities)

Before any split is run, a gate checks that the full-data per-window medians reproduce the
report's own saved curve (summary.mean_curves.joint_block_removed) to 1e-6 and that the full-data
selection reproduces the nominated band in the experiment's analysis.json.

Usage:
  python3 split_half.py DATA_ROOT --out split_half.json [--n-splits 200] [--seed 0]
DATA_ROOT holds 2026-10-05-e20-causal-band-phi2-gpt2xl/results/...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path

import numpy as np

CAUSAL = "2026-10-05-e20-causal-band-phi2-gpt2xl/results"
# (key, label, joint-window sweep report, covered by the paper's split-half claim, claimed agreement)
MODELS = [
    ("gpt2xl", "GPT-2 XL", f"{CAUSAL}/gpt2xl_sweep-c72733e97a6d/report.json", True, 197),
    ("phi2", "Phi-2", f"{CAUSAL}/phi2_sweep-aab783079db4/report.json", True, 200),
    ("olmo2", "OLMo-2-0425-1B (positive control)", f"{CAUSAL}/olmo2_sweep-6bab78828717/report.json", False, None),
    ("pythia14b", "Pythia-1.4B (positive control)", f"{CAUSAL}/pythia14b_sweep-b854a8f773a7/report.json", False, None),
]
ANALYSIS = f"{CAUSAL}/analysis.json"
SPLIT_TYPES = ("rows", "identities")
GATE_TOL = 1e-6


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def window_medians(B: np.ndarray, idx: np.ndarray) -> list:
    """Median per window over the given rows; NaN marks None/non-finite; empty -> None."""
    meds = []
    for s0 in range(B.shape[1]):
        v = B[idx, s0]
        v = v[np.isfinite(v)]
        meds.append(float(np.median(v)) if v.size else None)
    return meds


def select(meds: list, windows: list, seed_layer: int) -> int:
    jb = [0.0 if m is None else m for m in meds]
    cand = [s for s, w in enumerate(windows) if not (w[0] <= seed_layer <= w[1])]
    pool = cand if cand else list(range(len(windows)))
    return max(pool, key=lambda s: (jb[s], -s))


def med_at(B: np.ndarray, idx: np.ndarray, s0: int):
    v = B[idx, s0]
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def dist(xs):
    a = np.asarray([x for x in xs if x is not None], dtype=float)
    if a.size == 0:
        return None
    return {"median": float(np.median(a)), "mean": float(a.mean()), "p2_5": float(np.percentile(a, 2.5)),
            "p97_5": float(np.percentile(a, 97.5)), "min": float(a.min()), "max": float(a.max()), "n": int(a.size)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data_root", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--n-splits", type=int, default=200)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--job-id", default=os.environ.get("MRUN_JOB_ID"))
    args = ap.parse_args()
    root = args.data_root
    analysis = json.loads((root / ANALYSIS).read_text())

    out = {
        "schema": "tfc-split-half-band-selection-v1",
        "selection_rule": ("argmax over width-w windows not containing the seed layer of the median "
                           "(admitted rows, finite values) per-row joint block_removed_fraction; "
                           "empty window median -> 0.0; ties -> earliest window. Source: "
                           "pick_joint_band.py l.37-45, analyze.py l.126-131."),
        "split_definition": {"rows": "selection half = floor(n_rows/2) random admitted rows; held-out = rest",
                             "identities": "selection half = floor(n_ids/2) random identities (all their "
                                           "admitted rows); held-out = remaining identities"},
        "agreement_definition": "selected window == window selected on all admitted rows (the published band)",
        "n_splits": args.n_splits, "seed": args.seed,
        "rng": "numpy.random.default_rng([seed, model_index, split_type_index]); one permutation per split",
        "job_id": args.job_id,
        "script": {"name": Path(__file__).name, "sha256": sha256(Path(__file__))},
        "runtime": {"python": sys.version.split()[0], "numpy": np.__version__,
                    "machine": platform.machine(), "system": platform.system()},
        "inputs": [{"file": ANALYSIS, "sha256": sha256(root / ANALYSIS), "bytes": (root / ANALYSIS).stat().st_size}],
        "models": [],
    }
    all_ok = True
    for mi, (key, label, rel, claimed, claimed_agree) in enumerate(MODELS):
        rp = root / rel
        out["inputs"].append({"file": rel, "sha256": sha256(rp), "bytes": rp.stat().st_size})
        rep = json.loads(rp.read_text())
        windows = rep["summary"]["windows"]
        seed_layer = int(rep["seed_layer"]); width = int(rep["window_width"])
        rows = [r for r in rep["rows"] if r.get("admitted")]
        n_w = len(windows)
        B = np.full((len(rows), n_w), np.nan)
        for i, r in enumerate(rows):
            for s0 in range(n_w):
                pw = r["per_window"][str(s0)]
                assert pw["window"] == windows[s0], (key, i, s0)
                v = pw["block_removed_fraction"]
                if v is not None and math.isfinite(v):
                    B[i, s0] = v
        subjects = sorted({r["subject"] for r in rows})
        subj_of = np.array([subjects.index(r["subject"]) for r in rows])
        all_idx = np.arange(len(rows))

        # ---- gate: reproduce the saved curve and the published nomination
        full = window_medians(B, all_idx)
        saved = rep["summary"]["mean_curves"]["joint_block_removed"]
        curve_diff = max(abs((a if a is not None else 0.0) - (b if b is not None else 0.0))
                         for a, b in zip(full, saved))
        s_full = select(full, windows, seed_layer)
        published_band = analysis["models"][key]["joint_window_sweep"]["nominated_band"]
        gate = {"max_abs_diff_vs_saved_curve": curve_diff, "curve_match_1e6": curve_diff < GATE_TOL,
                "full_data_selected_window": windows[s_full], "published_nominated_band": published_band,
                "selection_match": windows[s_full] == published_band,
                "n_admitted_matches_report": len(rows) == rep["summary"]["n_admitted"]}
        gate_ok = gate["curve_match_1e6"] and gate["selection_match"] and gate["n_admitted_matches_report"]
        all_ok &= gate_ok
        ranked = sorted([s for s in range(n_w) if not (windows[s][0] <= seed_layer <= windows[s][1])],
                        key=lambda s: (-(full[s] or 0.0), s))[:4]
        m = {"key": key, "label": label, "report": rel, "covered_by_paper_claim": claimed,
             "claimed_agreement_of_200": claimed_agree,
             "n_layers": rep.get("n_layers"), "window_width": width, "seed_layer": seed_layer,
             "n_windows": n_w, "n_admitted_rows": len(rows), "n_identities": len(subjects),
             "rows_per_identity": {s: int((subj_of == j).sum()) for j, s in enumerate(subjects)},
             "full_data": {"selected_window": windows[s_full], "median_block_at_selected": full[s_full],
                           "top_candidate_windows": [{"window": windows[s], "median_block": full[s]} for s in ranked]},
             "gate": gate, "gate_pass": bool(gate_ok), "split_types": {}}
        print(f"\n=== {label}: rows={len(rows)} ids={len(subjects)} w={width} seed L{seed_layer} "
              f"full-data band={windows[s_full]} ({full[s_full]:.4f}) gate={'PASS' if gate_ok else 'FAIL'}")
        if gate_ok:
            for ti, stype in enumerate(SPLIT_TYPES):
                rng = np.random.default_rng([args.seed, mi, ti])
                per = []
                for k in range(args.n_splits):
                    if stype == "rows":
                        perm = rng.permutation(len(rows))
                        h = len(rows) // 2
                        sel, held = np.sort(perm[:h]), np.sort(perm[h:])
                    else:
                        perm = rng.permutation(len(subjects))
                        h = len(subjects) // 2
                        sel_ids = set(perm[:h].tolist())
                        mask = np.array([j in sel_ids for j in subj_of])
                        sel, held = all_idx[mask], all_idx[~mask]
                    s_sel = select(window_medians(B, sel), windows, seed_layer)
                    per.append({"split": k, "n_select_rows": int(sel.size), "n_heldout_rows": int(held.size),
                                "selected_window": windows[s_sel], "agree": bool(s_sel == s_full),
                                "insample_median_at_selected": med_at(B, sel, s_sel),
                                "heldout_median_at_selected": med_at(B, held, s_sel),
                                "heldout_median_at_full_data_band": med_at(B, held, s_full)})
                counts = {}
                for p in per:
                    kw = f"L{p['selected_window'][0]}-{p['selected_window'][1]}"
                    counts[kw] = counts.get(kw, 0) + 1
                opt = [p["insample_median_at_selected"] - p["heldout_median_at_selected"] for p in per
                       if p["insample_median_at_selected"] is not None and p["heldout_median_at_selected"] is not None]
                loss = [p["heldout_median_at_full_data_band"] - p["heldout_median_at_selected"] for p in per
                        if p["heldout_median_at_full_data_band"] is not None and p["heldout_median_at_selected"] is not None]
                summ = {"agree": sum(p["agree"] for p in per), "of": len(per),
                        "selected_window_counts": dict(sorted(counts.items(), key=lambda kv: -kv[1])),
                        "selection_half_size": f"{per[0]['n_select_rows']} rows" if stype == "rows"
                        else f"{len(subjects) // 2} of {len(subjects)} identities",
                        "heldout_median_at_selected": dist([p["heldout_median_at_selected"] for p in per]),
                        "insample_median_at_selected": dist([p["insample_median_at_selected"] for p in per]),
                        "heldout_median_at_full_data_band": dist([p["heldout_median_at_full_data_band"] for p in per]),
                        "optimism_insample_minus_heldout": dist(opt),
                        "selection_loss_heldout_fullband_minus_selected": dist(loss),
                        "per_split": per}
                m["split_types"][stype] = summ
                hm = summ["heldout_median_at_selected"]
                print(f"  {stype:10s} agree {summ['agree']}/{summ['of']}  windows={summ['selected_window_counts']}  "
                      f"held-out median at selected: median {hm['median']:.4f} [{hm['p2_5']:.4f}, {hm['p97_5']:.4f}]  "
                      f"optimism mean {summ['optimism_insample_minus_heldout']['mean']:+.4f}")
        out["models"].append(m)

    out["gate_all_pass"] = bool(all_ok)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=2) + "\n")
    print("\nGATE:", "ALL PASS" if all_ok else "FAIL", "| wrote", args.out)
    return 0 if all_ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
