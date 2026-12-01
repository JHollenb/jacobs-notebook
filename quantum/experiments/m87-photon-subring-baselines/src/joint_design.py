"""Choose groups of baseline samples against successive best-fitting compact alternatives."""

import argparse
import json
import os
from pathlib import Path

import numpy as np

from baseline_design import (
    ANGLES, GROUND_TOL, LENGTHS, fit_new, ground_anchors, ground_data,
    minimum_ground, residual, sky_dictionary,
)


def design(image_path, output_path):
    ground, _, metadata = ground_data()
    count = len(ground)
    directions = np.column_stack([np.cos(ANGLES), np.sin(ANGLES)])
    grid = (LENGTHS[:, None, None] * directions).reshape(-1, 2)
    with np.load(image_path) as images:
        matrix, subrings, fractions = sky_dictionary(np.vstack([ground, grid]), images)
    seed = ground_anchors(ground, [])
    curves = []
    for model in (0, 1):
        compact_cap = 0.30
        fraction = fractions[model]
        target = (1 - fraction) * matrix[:, model] + fraction * subrings[:, model]
        low, high, initial, rows = minimum_ground(matrix, target, count, seed, compact_cap)
        tolerance = max(GROUND_TOL, high + 1e-6)
        for max_length in (25, 40, 50):
            max_norm = np.linalg.norm(grid, axis=1)
            pool = np.flatnonzero(max_norm <= max_length + 1e-8)
            active, steps = [], []
            weights = initial
            for _ in range(12):
                remaining = np.setdiff1d(pool, active)
                misses = residual(matrix[count + remaining], target[count + remaining], weights)
                point = remaining[misses.argmax()]
                active.append(point)
                chosen = count + np.asarray(active)
                gap, weights = fit_new(matrix, target, count, rows, matrix[chosen], target[chosen],
                                       compact_cap, tolerance)
                steps.append({"added_uv_Glambda": grid[point].tolist(),
                              "added_visibility_modulus": float(abs(target[count + point])),
                              "added_error_before_refit": float(misses.max()),
                              "joint_minimax_error": gap})
            curves.append({"model": model, "subring_fraction": fraction, "ground_minimax": [low, high],
                           "ground_component_tolerance": tolerance, "compact_cap": compact_cap,
                           "max_length_Glambda": max_length, "steps": steps})
            print(f"Model {model} up to {max_length} Gλ: {[round(q['joint_minimax_error'], 6) for q in steps]}",
                  flush=True)
    output_path.write_text(json.dumps({"ground_csv": metadata, "curves": curves}, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    design(args.images, args.output)
