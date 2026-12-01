"""Test the whole baseline grid and extract sparse dual witnesses when it separates."""

import argparse
import json
import os
from pathlib import Path

import numpy as np

from baseline_design import (
    ANGLES, GROUND_TOL, LENGTHS, fit_new, ground_anchors, ground_data,
    minimum_ground, residual, sky_dictionary,
)


def analyze(image_path, output_path, limits, caps):
    ground, _, metadata = ground_data()
    count = len(ground)
    theta = np.column_stack([np.cos(ANGLES), np.sin(ANGLES)])
    grid = (LENGTHS[:, None, None] * theta).reshape(-1, 2)
    lengths = np.linalg.norm(grid, axis=1)
    with np.load(image_path) as images:
        dictionary, subrings, fractions = sky_dictionary(np.vstack([ground, grid]), images)
    seed = ground_anchors(ground, [])
    cases = []
    for model in (0, 1):
        fraction = fractions[model]
        target = (1 - fraction) * dictionary[:, model] + fraction * subrings[:, model]
        for cap in caps:
            lo, hi, _, rows = minimum_ground(dictionary, target, count, seed, cap)
            tolerance = max(GROUND_TOL, hi + 1e-6)
            for limit in limits:
                within = np.flatnonzero(lengths <= limit + 1e-8)
                ids = count + within
                d, weights, active = fit_new(dictionary, target, count, rows, dictionary[ids], target[ids],
                                              cap, tolerance, dual=True)
                measured = residual(dictionary[ids], target[ids], weights)
                strong = active > 1e-10
                rechecked = None
                if d > 2e-7 and strong.any():
                    witness_ids = ids[strong]
                    rechecked = fit_new(dictionary, target, count, rows, dictionary[witness_ids],
                                        target[witness_ids], cap, tolerance)[0]
                cases.append({"model": model, "compact_cap": cap, "ground_minimax_bounds": [lo, hi],
                              "ground_component_tolerance": tolerance, "length_limit_Glambda": limit,
                              "grid_count": len(ids), "minimax_error": d,
                              "example_grid_max_error": float(measured.max()),
                              "example_ground_max_error": float(residual(dictionary[:count], target[:count], weights).max()),
                              "example_compact_fraction": float(weights[2:].sum()),
                              "example_dictionary_weights": weights.tolist(),
                              "dual_witness_uv_Glambda": grid[within[strong]].tolist(),
                              "dual_witness_weights": active[strong].tolist(),
                              "dual_witness_rechecked_error": rechecked})
                print(f"Model {model}, compact cap {cap}, <= {limit} Gλ: {d:.7g}, dual support {strong.sum()}",
                      flush=True)
                pending = output_path.with_suffix(output_path.suffix + ".tmp")
                pending.write_text(json.dumps({"ground_csv": metadata, "natural_subring_flux_fractions": fractions,
                                               "cases": cases}, indent=2) + "\n")
                pending.replace(output_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--limits", type=int, nargs="+", default=(25, 40, 50))
    parser.add_argument("--caps", type=float, nargs="+", default=(0.30, 0.10))
    args = parser.parse_args()
    analyze(args.images, args.output, args.limits, args.caps)
