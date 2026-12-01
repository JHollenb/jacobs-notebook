"""Show the logarithmic scale and its photon-orbit normalization."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.receipt.read_text())
    natural_log = data["regular_log_109"]
    schwarzschild = data["schwarzschild_rays"]["109"]
    charged = data["charged_control"]
    rows = schwarzschild["rows"]
    depths = np.array([row["depth"] for row in rows])
    phase = np.array([row["total_azimuth_radians"] for row in rows])
    elapsed = np.array([row["killing_time_over_M"] for row in rows])

    teal, amber, ink = "#137b74", "#bc642d", "#304561"
    fig, (scale, orbit) = plt.subplots(1, 2, figsize=(10.5, 3.8))
    fig.subplots_adjust(left=0.085, right=0.97, bottom=0.19, top=0.79, wspace=0.31)
    fig.suptitle("Each refinement adds one logarithmic step", x=0.085, y=0.95, ha="left",
                 fontsize=16, color=ink)

    scale.plot(depths, (depths-1)*natural_log, color=ink, lw=1.2, ls="--", label="Expected from ln 109")
    scale.scatter(depths, phase-phase[0], s=27, color=teal, label="Extra azimuth", zorder=4)
    scale.scatter(depths, schwarzschild["lyapunov_times_M"]*(elapsed-elapsed[0]), s=60,
                  marker="s", facecolor="none", edgecolor=amber, label="Scaled travel time", zorder=3)
    scale.set_title("Fixed Schwarzschild geometry", loc="left", fontsize=11, pad=9)
    scale.set_xlabel("Depth e in 109⁻ᵉ")
    scale.set_ylabel("Increase from depth one")
    scale.legend(loc="upper left", frameon=False, fontsize=8)

    x = depths[1:]
    orbit.plot(x, [r["increment"]["angle"] for r in rows[1:]], marker="o", color=teal,
               lw=1.5, label="Schwarzschild azimuth")
    orbit.plot(x, [r["increment"]["angle"] for r in charged["rows"][1:]], marker="s", color=amber,
               lw=1.5, label="Charged azimuth")
    orbit.plot(x, [r["increment"]["angle_times_gamma"] for r in charged["rows"][1:]], marker="D",
               markerfacecolor="none", color=amber, lw=1, ls="--", label="Charged, scaled by instability")
    orbit.axhline(natural_log, color=ink, lw=1.1, ls=":", label="ln 109")
    orbit.set_title("Changing the photon orbit", loc="left", fontsize=11, pad=9)
    orbit.set_xlabel("Depth reached")
    orbit.set_ylabel("Increase per digit")
    orbit.set_ylim(4.50, 5.82)
    orbit.legend(loc="center right", frameon=False, fontsize=8)

    for axis, ticks in ((scale, depths), (orbit, x)):
        axis.set_xticks(ticks)
        axis.spines[["right", "top"]].set_visible(False)
        axis.spines[["left", "bottom"]].set_color("#c5ced8")
        axis.grid(axis="y", color="#e5ebf0", linewidth=0.7)
        axis.tick_params(labelsize=9)
    fig.savefig(args.output, dpi=175, facecolor="white")


if __name__ == "__main__":
    main()
