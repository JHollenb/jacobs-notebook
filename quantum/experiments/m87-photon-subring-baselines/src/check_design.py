"""Repeat selected design checks at finer pixel spacing with a changed emissivity."""

import argparse
import json
import os
from pathlib import Path
from itertools import combinations

import numpy as np

from baseline_design import (
    GROUND_TOL, closure_certificate, fit_new, ground_anchors, ground_data,
    minimum_ground, residual, sky_dictionary,
)


def verify(images_path, designs_path, output_path):
    designs = json.loads(designs_path.read_text())
    ground, _, sources = ground_data()
    assert sources == designs["ground_csv"]
    fixed = np.asarray(designs["closure_triangle"]["BC_BA_CA_Glambda"])
    solutions = [row for row in designs["calibrated_scan"] if row["minimax_error"] is not None]
    reports = solutions or designs["calibrated_scan"]
    calibrated = [max(reports, key=lambda row: row["minimax_error"] or 0)]
    for threshold in (0.001, 0.003, 0.005):
        choices = [row for row in solutions if row["minimax_error"] >= threshold]
        if choices:
            earliest = min(choices, key=lambda row: (round(row["length_Glambda"]), -row["minimax_error"]))
            if earliest not in calibrated:
                calibrated.append(earliest)
    closure = designs["closure_tested_sites"]
    selected_sites = sorted(closure, key=lambda row: row["certificate_margin"], reverse=True)[:2]
    positive = [site for site in closure if site["certificate_margin"] > 0]
    if positive:
        shortest = min(positive, key=lambda row: max(row["lengths_Glambda"]))
        if shortest not in selected_sites:
            selected_sites.append(shortest)

    fixed_ids = np.arange(len(ground), len(ground) + 3)
    first = fixed_ids[-1] + 1
    calibrated_ids = np.arange(first, first + len(calibrated))
    site_ids = np.arange(first + len(calibrated), first + len(calibrated) + 3 * len(selected_sites)).reshape(-1, 3)
    uv = np.vstack([ground, fixed, [q["uv_Glambda"] for q in calibrated],
                    np.asarray([q["uv_Glambda"] for q in selected_sites]).reshape(-1, 2)])
    with np.load(images_path) as images:
        spacings = images["spacing_M"].tolist()
        dictionary, subrings, fluxes = sky_dictionary(uv, images)
    print(f"Finer-grid n=1 flux fractions {fluxes} at spacings {spacings}", flush=True)
    seed = ground_anchors(ground, fixed_ids)
    results = []
    for model, cap in ((0, 0.30), (1, 0.30), (0, 0.10), (1, 0.10)):
        target = dictionary[:, model] * (1 - fluxes[model]) + subrings[:, model] * fluxes[model]
        lo, hi, weights, rows = minimum_ground(dictionary, target, first, seed, cap)
        tolerance = max(GROUND_TOL, hi + 1e-6)

        def solve(matrix, expectation):
            return fit_new(dictionary, target, first, rows, matrix, expectation, cap, tolerance)

        singles = [solve(dictionary[[pos]], target[[pos]])[0] for pos in calibrated_ids]
        pairs = []
        for i, j in combinations(range(len(calibrated)), 2):
            ids = calibrated_ids[[i, j]]
            gap, _ = solve(dictionary[ids], target[ids])
            pairs.append({"sample_indices": [i, j], "minimax_error": gap})
        sites = []
        for ids in site_ids:
            tests = [closure_certificate(dictionary, target, ids, fixed_ids, solve, tolerance, cap, use)
                     for use in ((0,), (1,), (0, 1))]
            six = np.r_[ids, fixed_ids]
            joint_gap, witness = solve(dictionary[six], target[six])
            predicted = dictionary[six] @ witness

            def ratios(vis):
                sa, sb, sc, bc, ba, ca = vis
                return np.array([sa * bc / (sc * ba), sb * ca.conjugate() / (sc * ba.conjugate())])

            closure_miss = abs(ratios(predicted) - ratios(target[six]))
            sites.append({"uv_Glambda": uv[ids].tolist(), "target_visibility_moduli": abs(target[ids]).tolist(),
                          "SA_SC": tests[0], "SB_SC": tests[1], "joint": tests[2],
                          "six_calibrated_gap": joint_gap,
                          "six_sample_witness_closure_miss": closure_miss.tolist()})
        results.append({"model": model, "compact_cap": cap, "flux_fraction": fluxes[model],
                        "ground_minimax_bounds": [lo, hi], "ground_tolerance": tolerance,
                        "ground_fit_compact_flux": float(weights[2:].sum()), "single_errors": singles,
                        "ground_fit_visibility_differences": residual(dictionary[calibrated_ids], target[calibrated_ids], weights).tolist(),
                        "calibrated_pairs": pairs, "sites": sites})
        print(f"Model {model} compact cap {cap}: ground {hi:.6g}; singles {singles}", flush=True)
    output_path.write_text(json.dumps({"spacing_M": spacings,
                                      "calibrated_samples": [row["uv_Glambda"] for row in calibrated],
                                      "results": results}, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path)
    parser.add_argument("designs", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    verify(args.images, args.designs, args.output)
