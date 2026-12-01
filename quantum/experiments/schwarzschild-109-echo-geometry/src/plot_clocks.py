"""Plot the modular orbit census from a saved replay receipt."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    census = json.loads(args.receipt.read_text())["survey"]
    colors = {"excluded": "#e1e3e7", "split": "#147a70", "nonsplit": "#695588",
              "unipotent": "#e5a73f"}
    codes = {label: i for i, label in enumerate(colors)}
    rows = census["109"]["radius_rows"]
    clocks = {"proper": "Proper time", "killing": "Killing time", "azimuth": "Azimuth",
              "newtonian": "Newtonian time"}
    raster = [[codes[rows.get(str(r), {}).get(clock, "excluded")] for r in range(109)]
              for clock in clocks]

    fig, (ax, controls) = plt.subplots(2, 1, figsize=(10.8, 5.7),
                                      gridspec_kw={"height_ratios": (1, 1.6)})
    fig.subplots_adjust(left=0.15, right=0.96, top=0.91, bottom=0.11, hspace=1.04)
    ax.imshow(raster, interpolation="none", aspect="auto", cmap=ListedColormap(colors.values()),
              vmin=-0.5, vmax=3.5)
    ax.set_xticks(range(0, 109, 12))
    ax.set_yticks(range(4), clocks.values())
    ax.set_title("Radial mode types by clock and radius modulo 109", loc="left", pad=11)
    ax.set_xlabel("Radius residue r/M")
    ax.legend(handles=[Patch(color=color, label=label.capitalize()) for label, color in colors.items()],
              loc="lower right", bbox_to_anchor=(1, 1.055), frameon=False, ncols=4, fontsize=8)
    ax.tick_params(axis="y", length=0)

    primes, traces = zip(*[(int(p), row["schwarzschild_trace"]) for p, row in census.items()
                           if int(p) < 260], strict=True)
    controls.axhline(0, color="#c7cad0", linewidth=1, zorder=0)
    controls.scatter(primes, traces, color="#566581", s=22)
    controls.scatter([109], [6], color=colors["split"], s=70, zorder=3)
    controls.annotate("109: trace 6", (109, 6), xytext=(119, 17), fontsize=9,
                      arrowprops={"arrowstyle": "-", "color": colors["split"]})
    controls.set_xlabel("Prime p")
    controls.set_ylabel("Frobenius trace")
    controls.set_title("The proper-time count across primes", loc="left", pad=10)
    for axis in (ax, controls):
        axis.spines[["top", "right"]].set_visible(False)
        axis.spines[["left", "bottom"]].set_color("#afb4bd")
    fig.savefig(args.output, dpi=170, facecolor="white")


if __name__ == "__main__":
    main()
