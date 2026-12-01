"""Verify the modulo-109 array and optionally render the baseline coverage figure."""

import argparse
from collections import Counter
import json
from math import isqrt
from pathlib import Path

import numpy as np


PRIME = 109
VERTICAL_POSITIONS = (0, 6, 12, 14, 21, 31, 32, 36, 59, 72, 75, 88)
WRAP_BASELINES = (((-4, -16), (105, -16)), ((0, -21), (0, 88)))


def baseline_counts(positions):
    differences = (positions[:, None] - positions[None, :]) % PRIME
    nonself = ~np.eye(len(positions), dtype=bool)
    indices = differences[..., 0] * PRIME + differences[..., 1]
    counts = np.bincount(indices[nonself], minlength=PRIME**2)
    return counts.reshape((PRIME, PRIME))


def norm_obstruction():
    # At an auxiliary prime of residue degree two, a cyclotomic norm has even valuation.
    prime = 1307
    assert prime % PRIME == PRIME - 1
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    previous, current = 2, -10
    norm = 1 + current
    for _ in range(2, (PRIME - 1) // 2 + 1):
        previous, current = current, -10 * current - previous
        norm += current
    assert norm % prime == 0
    residue = norm % prime**2
    assert residue
    return {"prime": prime, "norm_mod_prime_squared": residue, "valuation": 1}


def plot_layout(path, parabola, extra, before, after):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import BoundaryNorm, ListedColormap
    from matplotlib.patches import Patch

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelcolor": "#273a43",
        "xtick.color": "#273a43",
        "ytick.color": "#273a43",
    })
    fig, axes = plt.subplots(1, 3, figsize=(11.8, 4.25))
    fig.subplots_adjust(left=0.063, right=0.98, bottom=0.24, top=0.87, wspace=0.33)
    base_ink, extra_ink = "#17647a", "#af391e"
    positions = axes[0]
    positions.scatter(*parabola.T, s=12, color=base_ink, label="109 on the parabola")
    positions.scatter(*extra.T, s=15, color=extra_ink, marker="s", label="11 on the vertical axis")
    positions.set(title="Receiver positions", xlabel="Horizontal grid step", ylabel="Vertical grid step")
    positions.set_aspect("equal")
    positions.set_xticks([0, 54, 108])
    positions.set_yticks([0, 54, 108])
    positions.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.24), frameon=False,
        borderaxespad=0, fontsize=9,
    )

    colors = [extra_ink, "#deedf1", "#7ca9b9", base_ink]
    cmap = ListedColormap(colors)
    norm = BoundaryNorm(np.arange(-0.5, 4.5), len(colors))
    bound = PRIME / 2
    for ax, counts, title in zip(axes[1:], (before, after), ("Parabola alone", "After adding the vertical receivers")):
        grid = counts.copy()
        grid[0, 0] = 1  # A separate calibrated total-power reading supplies this bin.
        ax.imshow(
            np.fft.fftshift(grid).T, origin="lower", interpolation="none",
            extent=(-bound, bound, -bound, bound), cmap=cmap, norm=norm,
        )
        ax.set(title=title, xlabel="Horizontal lag (mod 109)")
        ax.set_xticks([-54, 0, 54])
        ax.set_yticks([-54, 0, 54])
    axes[1].set_ylabel("Vertical lag (mod 109)")
    fig.legend(
        [Patch(facecolor=color) for color in colors], ["Missing", "1 pair", "2 pairs", "3 pairs"],
        loc="lower center", bbox_to_anchor=(0.665, 0.062), ncol=4,
        frameon=False, fontsize=9, columnspacing=1.4,
    )
    fig.savefig(path, dpi=180, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", type=Path, help="Optional path for the coverage figure")
    args = parser.parse_args()

    vertical = np.array(VERTICAL_POSITIONS)
    differences = (vertical[:, None] - vertical[None, :]) % PRIME
    assert set(differences.flat) == set(range(PRIME))
    x = np.arange(PRIME)
    parabola = np.column_stack((x, x**2 % PRIME))
    extra = np.column_stack((np.zeros(len(vertical) - 1, dtype=int), vertical[1:]))
    positions = np.vstack((parabola, extra))
    before, after = baseline_counts(parabola), baseline_counts(positions)
    assert not before[0].any() and (before[1:] == 1).all()
    assert np.count_nonzero(after) == PRIME**2 - 1

    contrast = np.broadcast_to(np.cos(2 * np.pi * x / PRIME), (PRIME, PRIME))
    bright = np.fft.fft2(1 + 0.5 * contrast)
    dark = np.fft.fft2(1 - 0.5 * contrast)
    assert np.allclose(bright[before > 0], dark[before > 0], atol=1e-10)
    assert np.isclose(bright[0, 0], dark[0, 0])
    assert not np.isclose(bright[0, 1], dark[0, 1])

    rng = np.random.default_rng(PRIME)
    powers = rng.exponential(size=(PRIME, PRIME))
    powers /= powers.sum()
    visibilities = np.fft.fft2(powers)
    baselines = (positions[:, None] - positions[None, :]) % PRIME
    nonself = ~np.eye(len(positions), dtype=bool)
    u, v = baselines[nonself].T
    observed = visibilities[u, v]
    assembled = np.zeros_like(visibilities)
    np.add.at(assembled, (u, v), observed / after[u, v])
    assembled[0, 0] = powers.sum()
    recovered = np.fft.ifft2(assembled).real
    error = float(np.linalg.norm(recovered - powers) / np.linalg.norm(powers))
    assert error < 1e-12

    lost = [
        PRIME**2 - 1 - np.count_nonzero(baseline_counts(np.delete(positions, i, axis=0)))
        for i in range(len(positions))
    ]
    assert min(lost) == 10 and max(lost) == 212

    physical = {tuple(d) for d in (positions[:, None] - positions[None, :]).reshape(-1, 2)}
    source = np.array([41.07, 33.21]) / PRIME
    offsets = []
    for b1, b2 in WRAP_BASELINES:
        assert b1 in physical and b2 in physical
        ratio = np.exp(-2j * np.pi * ((np.array(b2) - b1) @ source))
        offsets.append(float(-np.angle(ratio) / (2 * np.pi)))
    assert np.allclose(offsets, [0.07, 0.21])

    results = {
        "prime": PRIME,
        "receivers": len(positions),
        "vertical_positions": VERTICAL_POSITIONS,
        "parabola_nonzero_lags": int(np.count_nonzero(before)),
        "patched_nonzero_lags": int(np.count_nonzero(after)),
        "directional_power_bins": PRIME**2,
        "nonzero_lag_multiplicities": Counter(after[after > 0].tolist()),
        "single_loss_missing_lag_range": [min(lost), max(lost)],
        "relative_power_reconstruction_error": error,
        "modular_norm_obstruction": norm_obstruction(),
        "wrapped_physical_baseline_pairs": WRAP_BASELINES,
        "recovered_offsets_in_bins": offsets,
    }
    if args.figure:
        plot_layout(args.figure, parabola, extra, before, after)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
