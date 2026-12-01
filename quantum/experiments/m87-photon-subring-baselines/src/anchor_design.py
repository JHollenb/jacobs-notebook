"""Certify a common compact baseline set using a relaxation of the ground constraints."""

import argparse
import json
import os
from pathlib import Path

import numpy as np

from baseline_design import ANGLES, GROUND_TOL, LENGTHS, ground_anchors, ground_data, match, sky_dictionary


def analyze(images, output, separation):
    ground, _, metadata = ground_data()
    anchors = ground_anchors(ground, [])
    theta = np.column_stack([np.cos(ANGLES), np.sin(ANGLES)])
    grid = (LENGTHS[LENGTHS <= 25, None, None] * theta).reshape(-1, 2)
    with np.load(images) as pixels:
        matrix, subrings, fractions = sky_dictionary(np.vstack([ground[anchors], grid]), pixels)
    start = len(anchors)
    targets = (1 - np.asarray(fractions)) * matrix[:, :2] + np.asarray(fractions) * subrings

    def score(indices):
        rows = np.r_[np.arange(start), start + indices]
        return [match(matrix[rows], targets[rows, model], 0.30, ground_count=start, dual=True)
                for model in (0, 1)]

    all_points = np.arange(len(grid))
    full = score(all_points)
    ranked = np.argsort(-np.maximum(full[0][2], full[1][2]), kind="stable")
    tested_prefixes = {len(ranked): [case[0] for case in full]}
    best = None
    if min(tested_prefixes[len(ranked)]) >= separation:
        low, high = 1, len(ranked)
        while low < high:
            middle = (low + high) // 2
            errors = [case[0] for case in score(ranked[:middle])]
            tested_prefixes[middle] = errors
            if min(errors) >= separation:
                high = middle
            else:
                low = middle + 1
        best = {"sample_count": high, "uv_Glambda": grid[ranked[:high]].tolist(),
                "maximum_length_Glambda": float(np.linalg.norm(grid[ranked[:high]], axis=1).max()),
                "certified_component_errors": tested_prefixes[high]}

    outcome = {"ground_csv": metadata, "ground_anchor_indices": anchors.tolist(),
               "ground_anchor_coordinates_Glambda": ground[anchors].tolist(),
               "ground_component_tolerance": GROUND_TOL, "compact_fraction_cap": 0.30,
               "chosen_reporting_margin": separation, "subring_fractions": fractions,
               "full_grid_Glambda": grid.tolist(), "full_grid_certified_errors": [case[0] for case in full],
               "full_grid_dual_weights": [case[2].tolist() for case in full],
               "tested_prefixes": tested_prefixes, "common_witness": best}
    print(f"Ground relaxation {len(anchors)} rows, full-grid bounds {[case[0] for case in full]}", flush=True)
    if best:
        print(f"Common witness {best['sample_count']} samples, bounds {best['certified_component_errors']}", flush=True)
    output.write_text(json.dumps(outcome, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--separation", type=float, default=0.001)
    args = parser.parse_args()
    analyze(args.images, args.output, args.separation)
