#!/usr/bin/env python3
"""Figure 6 with identity-clustered 95% intervals.

The plotting code is the paper's original Figure 6 function (`fig6_blind_band_families` in the paper's
`figures/make_figures.py`), copied with its style settings. One thing changed: medians and intervals are read
from `clustered_intervals.json` (`identity_clustered_bootstrap`) instead of the experiment's `analysis.json`
(item bootstrap). Before plotting, the script checks that every plotted median equals the published median
recorded in the same file's sanity gate to within 1e-6, and that the gate passed.

usage: python3 fig6_blind_band_families.py clustered_intervals.json --out fig6-blind-band-families.png \
           [--provenance fig6_blind_band_families.json]
"""
import argparse
import hashlib
import json
import os
import platform
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Okabe-Ito colour-blind-safe palette (as in make_figures.py).
OI = {
    "black": "#000000", "orange": "#E69F00", "skyblue": "#56B4E9",
    "green": "#009E73", "yellow": "#F0E442", "blue": "#0072B2",
    "vermillion": "#D55E00", "purple": "#CC79A7", "grey": "#9A9A9A",
}
CELLS = {"olmo2": "olmo2_blind", "pythia14b": "pythia14b_blind", "phi2": "phi2_blind", "gpt2xl": "gpt2xl_blind"}
ARM_KEY = {"block_removed": "block", "rescue_recovered": "rescue", "wrong_identity_retained": "wrong"}


def set_style():
    plt.rcParams.update({
        "figure.dpi": 300, "savefig.dpi": 300,
        "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "savefig.bbox": "tight",
        "font.family": "DejaVu Sans",
        "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
        "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
        "legend.frameon": False,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": "#E2E2E2", "grid.linewidth": 0.5,
        "axes.axisbelow": True, "lines.linewidth": 1.0, "errorbar.capsize": 2.0,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })


def asym_err(med, lo, hi):
    """Return a (2,1) yerr column clipped to non-negative distances."""
    return np.array([[max(0.0, med - lo)], [max(0.0, hi - med)]])


def load_cells(path):
    J = json.load(open(path))
    if not J.get("sanity_gate_all_pass"):
        raise SystemExit("GATE FAIL: clustered_intervals.json sanity gate did not pass")
    by_key = {c["key"]: c for c in J["cells"]}
    cells = {}
    for fam, key in CELLS.items():
        c = by_key[key]
        cells[fam] = {}
        for arm, k in ARM_KEY.items():
            v = c["identity_clustered_bootstrap"][k]
            pub = c["sanity_gate"][k]["published_median"]
            if abs(v["median"] - pub) > 1e-6:
                raise SystemExit(f"GATE FAIL: {key} {k} median {v['median']} != published {pub}")
            cells[fam][arm] = {"median": v["median"], "lo": v["lo"], "hi": v["hi"], "n_ids": v["n_ids"],
                               "n_rows": v["n_rows"]}
    return J, cells


def fig6_blind_band_families(cells, out):
    order = ["olmo2", "pythia14b", "phi2", "gpt2xl"]
    names = {"olmo2": "OLMo-2-1B", "pythia14b": "Pythia-1.4B",
             "phi2": "Phi-2", "gpt2xl": "GPT-2 XL"}
    arms = [
        ("__seed__", "seed", OI["grey"]),
        ("block_removed", "block removed", OI["vermillion"]),
        ("rescue_recovered", "rescue recovered", OI["blue"]),
        ("wrong_identity_retained", "wrong-identity retained", OI["orange"]),
    ]
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    nfam, narm = len(order), len(arms)
    w = 0.8 / narm
    for j, (key, lab, col) in enumerate(arms):
        xs, ys, errs = [], [], []
        for i, fam in enumerate(order):
            x = i + (j - (narm - 1) / 2) * w
            if key == "__seed__":
                xs.append(x); ys.append(1.0); errs.append(None)
            else:
                v = cells[fam][key]
                xs.append(x); ys.append(v["median"])
                errs.append(asym_err(v["median"], v["lo"], v["hi"]))
        ax.bar(xs, ys, width=w, color=col, label=lab, edgecolor="white",
               linewidth=0.4, hatch=("//" if key == "__seed__" else None))
        for x, y, e in zip(xs, ys, errs):
            if e is not None:
                ax.errorbar(x, y, yerr=e, fmt="none", ecolor=OI["black"],
                            elinewidth=0.7, capsize=2.0)
    ax.axhline(1.0, color=OI["grey"], lw=0.7, ls=":")
    ax.axhline(0.0, color=OI["black"], lw=0.7)
    ax.set_xticks(range(nfam))
    ax.set_xticklabels([names[f] for f in order])
    ax.set_ylabel("fraction of per-row seed effect")
    ax.set_ylim(-0.4, 1.85)
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.15),
              columnspacing=1.2, handlelength=1.2)
    fig.savefig(out)
    plt.close(fig)
    return out


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clustered")
    ap.add_argument("--out", required=True)
    ap.add_argument("--provenance")
    a = ap.parse_args()
    J, cells = load_cells(a.clustered)
    # Intervals must lie inside the plotted y range, or a whisker would be clipped silently.
    for fam, arms in cells.items():
        for arm, v in arms.items():
            if not (-0.4 <= v["lo"] and v["hi"] <= 1.85):
                raise SystemExit(f"GATE FAIL: {fam} {arm} interval [{v['lo']}, {v['hi']}] outside ylim")
    set_style()
    fig6_blind_band_families(cells, a.out)
    prov = {
        "figure": Path(a.out).name, "interval_source": "identity_clustered_bootstrap",
        "job_id": os.environ.get("MRUN_JOB_ID"),
        "inputs": [{"file": Path(a.clustered).name, "sha256": sha256(a.clustered),
                    "producer_job_id": J.get("job_id"), "n_boot": J.get("n_boot"), "seed": J.get("seed")}],
        "script": {"name": Path(__file__).name, "sha256": sha256(__file__)},
        "output_sha256": sha256(a.out),
        "runtime": {"python": sys.version.split()[0], "numpy": np.__version__, "matplotlib": matplotlib.__version__,
                    "machine": platform.machine(), "system": platform.system()},
        "plotted": cells,
    }
    s = json.dumps(prov, indent=1)
    print(s)
    if a.provenance:
        Path(a.provenance).write_text(s + "\n")


if __name__ == "__main__":
    main()
