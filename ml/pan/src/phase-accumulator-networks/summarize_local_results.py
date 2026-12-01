"""Summarize the locally surviving PAN result CSVs copied into the notebook and draw one figure.

No training, no model evaluation: pure aggregation over copied CSV files.
"""
import csv, json, statistics, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N = Path(sys.argv[1])  # .../ml/pan
R = N / "results/phase-accumulator-networks"
I = N / "images/phase-accumulator-networks"

def rows(p):
    with open(p) as f:
        return list(csv.DictReader(f))

out = {"source_note": "aggregated by a script from the CSVs in this directory; no training or evaluation was run"}

# Same-config compare reruns (P=113, K=9, seed 42, 50k budget, early stop)
compare = {}
for tag in ["2026-04-17", "2026-06-13"]:
    rs = rows(R / f"compare_{tag}/runs.csv")
    compare[tag] = {r["label"]: {"grok_step": int(r["grok_step"]), "final_val_acc": round(float(r["final_val_acc"]), 4),
                                 "param_count": int(r["param_count"]) if "param_count" in r and r["param_count"] else None,
                                 "elapsed_s": round(float(r["elapsed_s"]), 1)} for r in rs}
# The 2026-04-18 paper run survives only as transcribed values in the verification report.
compare["2026-04-18 (paper; values transcribed in pan_paper_v5_verification_2026-04-18.md)"] = {
    "pan": {"grok_step": 39400, "peak_val_acc": 0.9918, "param_count": 1319, "elapsed_s": 48.69},
    "tf": {"grok_step": 7200, "peak_val_acc": 0.9932, "param_count": 227200, "elapsed_s": 14.55}}
out["compare_reruns"] = compare

# Parameter counts by arithmetic
P, K = 113, 9
pan = 2 * K + K * 2 * K + K + K * P + P
d, h, m = 128, 4, 512
tf = (P + 1) * d + 3 * d + (3 * d * d + 3 * d) + (d * d + d) + (d * m + m) + (m * d + d) + d * P
out["param_count_arithmetic"] = {"pan_P113_K9": pan, "transformer_P113_d128_mlp512": tf, "ratio": round(tf / pan, 1)}

# K=10 Fourier-init cross-prime sweep (100k budget) + P=97 500k reruns
rs = rows(R / "primes_primary_k_K10_fourier_runs.csv")
main = [r for r in rs if not r["label"].startswith("p97-long")]
per_p = {}
for r in main:
    per_p.setdefault(int(r["p"]), []).append(r)
table = {}
for p, rr in sorted(per_p.items()):
    g = [int(r["grok_step"]) for r in rr if r["grokked"] == "True"]
    table[p] = {"grokked": f"{len(g)}/{len(rr)}", "median_grok_step": statistics.median(g) if g else None,
                "param_count": int(rr[0]["param_count"]),
                "failed_seeds_peak_val_acc": {r["label"]: round(float(r["peak_val_acc"]), 3) for r in rr if r["grokked"] != "True"}}
out["k10_fourier_cross_prime"] = {"total_grokked": f"{sum(r['grokked']=='True' for r in main)}/{len(main)}", "per_prime": table}
longr = {r["label"]: int(r["grok_step"]) for r in rs if r["label"].startswith("p97-long")}
short97 = {r["label"]: int(r["grok_step"]) for r in main if r["p"] == "97"}
out["p97_500k_vs_100k_grok_step"] = {"500k": longr, "100k": short97}

(R / "summary.json").write_text(json.dumps(out, indent=2) + "\n")

# Figure: grok step for the same config across three runs
labels = ["2026-04-17", "2026-04-18\n(paper)", "2026-06-13"]
pan_steps = [compare["2026-04-17"]["pan"]["grok_step"], 39400, compare["2026-06-13"]["pan"]["grok_step"]]
tf_steps = [compare["2026-04-17"]["tf"]["grok_step"], 7200, compare["2026-06-13"]["tf"]["grok_step"]]
fig, ax = plt.subplots(figsize=(6.4, 3.6))
x = range(len(labels)); w = 0.38
ax.bar([i - w / 2 for i in x], pan_steps, w, label="PAN, K=9 (1,319 params)", color="#3b6ea8")
ax.bar([i + w / 2 for i in x], tf_steps, w, label="1-layer transformer (227,200 params)", color="#c8763a")
for i in x:
    ax.text(i - w / 2, pan_steps[i], f"{pan_steps[i]:,}", ha="center", va="bottom", fontsize=8)
    ax.text(i + w / 2, tf_steps[i], f"{tf_steps[i]:,}", ha="center", va="bottom", fontsize=8)
ax.set_xticks(list(x)); ax.set_xticklabels(labels)
ax.set_ylabel("first step with val_acc >= 0.99")
ax.set_title("Same config (P=113, seed 42, MPS), three runs", fontsize=10)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(I / "fig_compare_reruns.png", dpi=150)

# Figure: K=10 Fourier cross-prime grok steps per seed
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for p, rr in sorted(per_p.items()):
    for r in rr:
        if r["grokked"] == "True":
            ax.scatter(p, int(r["grok_step"]), color="#3b6ea8", s=22)
        else:
            ax.scatter(p, 100000, marker="x", color="#b33", s=30)
ax.axhline(100000, color="#999", lw=0.6, ls="--")
ax.text(42, 101500, "100k budget (x = did not reach 0.99)", fontsize=8, color="#555", va="bottom")
ax.set_xlabel("modulus P"); ax.set_ylabel("grok step")
ax.set_title("PAN K=10, Fourier init, 3 seeds per prime: 20/24 grok", fontsize=10)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(I / "fig_k10_fourier_cross_prime.png", dpi=150)
print(json.dumps(out, indent=1))
