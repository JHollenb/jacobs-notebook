"""Find extra M87-like baseline samples that constrain a compact direct-emission model."""

import argparse
from collections import defaultdict
import csv
from hashlib import sha256
import io
from itertools import combinations
import json
import os
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from scipy.optimize import linprog


EHT = "https://raw.githubusercontent.com/eventhorizontelescope/2019-D01-01/master/csv/"
GLAMBDA_UAS = np.deg2rad(1 / 3.6e9) * 1e9
UAS_PER_M = 3.8
GROUND_TOL = 0.005
ANGLES = np.deg2rad(np.arange(0, 180, 15))
LENGTHS = np.arange(9, 51, 1)
LP_METHOD = os.environ.get("M87_LP_METHOD", "highs")


def ground_data():
    coordinates, epochs, metadata = [], defaultdict(dict), []
    for band in ("lo", "hi"):
        url = EHT + f"SR1_M87_2017_101_{band}_hops_netcal_StokesI.csv"
        with urlopen(url, timeout=30) as response:
            source = response.read()
        count = 0
        for row in csv.reader(io.StringIO(source.decode())):
            if not row or row[0].startswith("#"):
                continue
            time, first, second, u, v = row[:5]
            uv = np.array([float(u), float(v)]) / 1e9
            coordinates.append(uv)
            epochs[(band, float(time))][first, second] = uv
            epochs[(band, float(time))][second, first] = -uv
            count += 1
        metadata.append({"url": url, "sha256": sha256(source).hexdigest(), "rows": count})
    return np.asarray(coordinates), epochs, metadata


def pixel_visibility(uv, grid, pixels):
    x, y = np.unique(grid[:, 0]), np.unique(grid[:, 1])
    image = np.zeros((len(x), len(y)))
    image[np.searchsorted(x, grid[:, 0]), np.searchsorted(y, grid[:, 1])] = pixels
    flux = pixels.sum() * (x[1] - x[0]) * (y[1] - y[0])
    image /= pixels.sum()
    pieces = []
    for chunk in np.array_split(uv, max(1, (len(uv) + 511) // 512)):
        k = -2j * np.pi * GLAMBDA_UAS * UAS_PER_M * chunk
        px = np.exp(k[:, 0, None] * x)
        py = np.exp(k[:, 1, None] * y)
        pieces.append(np.einsum("ki,ki->k", px @ image, py))
    return np.concatenate(pieces), float(flux)


def sky_dictionary(uv, images):
    direct, subring, fluxes = [], [], []
    for model in (0, 1):
        v0, f0 = pixel_visibility(uv, images["grid_0"], images[f"light_{model}_0"])
        v1, f1 = pixel_visibility(uv, images["grid_1"], images[f"light_{model}_1"])
        direct.append(v0)
        subring.append(v1)
        fluxes.append(f1 / (f0 + f1))
    radii = np.arange(8, 33, 4)
    angles = np.deg2rad(np.arange(0, 360, 10))
    centers = (radii[:, None, None] * np.column_stack([np.cos(angles), np.sin(angles)])).reshape(-1, 2)
    knots = np.exp(-2j * np.pi * GLAMBDA_UAS * uv @ centers.T)
    widths = (1., 4.)
    profiles = [knots * np.exp(-(np.pi * GLAMBDA_UAS * w)**2 * (uv**2).sum(1) / (4 * np.log(2)))[:, None]
                for w in widths]
    return np.column_stack([*direct, *profiles]), np.column_stack(subring), fluxes


def ground_anchors(ground, extra):
    # Enforce the fit on every measured coordinate via constraint generation.
    # This sparse seed ensures both bands and the shortest spatial scales enter early.
    _, rows = np.unique(np.round(ground / 0.35), axis=0, return_index=True)
    return np.unique(np.r_[rows, np.asarray(extra, dtype=int)])


def real_system(matrix, target):
    return np.concatenate([matrix.real, matrix.imag]), np.r_[target.real, target.imag]


def match(matrix, target, compact_cap, ground_count=0, ground_tol=GROUND_TOL, dual=False):
    """Minimize worst component error, optionally subject to a separate ground budget."""
    fit, expect = real_system(matrix[ground_count:], target[ground_count:])
    count = matrix.shape[1]
    upper = [np.column_stack([fit, -np.ones(len(fit))]),
             np.column_stack([-fit, -np.ones(len(fit))]), np.r_[0, 0, np.ones(count - 2), 0][None, :]]
    limits = [expect, -expect, [compact_cap]]
    if ground_count:
        known, desired = real_system(matrix[:ground_count], target[:ground_count])
        upper.extend([np.column_stack([known, np.zeros(len(known))]),
                      np.column_stack([-known, np.zeros(len(known))])])
        limits.extend([desired + ground_tol, -desired + ground_tol])
    solution = linprog(np.r_[np.zeros(count), 1], A_ub=np.vstack(upper), b_ub=np.concatenate(limits),
                       A_eq=np.r_[np.ones(count), 0][None, :], b_eq=[1], bounds=(0, None),
                       method=LP_METHOD)
    if not solution.success:
        raise RuntimeError(solution.message)
    if dual:
        n = len(expect) // 2
        active = np.abs(solution.ineqlin.marginals[:4 * n]).reshape(4, n).sum(axis=0)
        return float(solution.fun), solution.x[:-1], active
    return float(solution.fun), solution.x[:-1]


def residual(matrix, target, weights):
    error = matrix @ weights - target
    return np.maximum(abs(error.real), abs(error.imag))


def choose_triangle(epochs):
    candidates = []
    allowed = {"AA", "AZ", "LM", "PV", "SM"}
    for (band, time), coordinates in epochs.items():
        if band != "lo":
            continue
        for a, b, c in combinations(sorted(allowed), 3):
            if (b, a) not in coordinates or (c, a) not in coordinates or (b, c) not in coordinates:
                continue
            ba, ca, bc = (coordinates[key] for key in ((b, a), (c, a), (b, c)))
            if np.linalg.norm(ba - ca - bc) < 0.001:
                area = abs(ba[0] * ca[1] - ba[1] * ca[0])
                candidates.append((area, time, (a, b, c), ba, ca, bc))
    _, time, stations, ba, ca, bc = max(candidates, key=lambda row: row[0])
    # [A, B, C] relative to A, followed by exact published BC, BA, CA.
    return time, stations, np.array([np.zeros(2), ba, ca]), np.array([bc, ba, ca])


def add_worst_rows(rows, errors):
    remaining = np.setdiff1d(np.arange(len(errors)), rows)
    if len(remaining) == 0:
        raise RuntimeError("Ground constraints disagree with the optimizer's fit")
    largest = np.argsort(errors[remaining])[-12:]
    return np.union1d(rows, remaining[largest])


def minimum_ground(dictionary, target, ground_count, seed, cap):
    rows = seed.copy()
    while True:
        lower, weights = match(dictionary[rows], target[rows], cap)
        errors = residual(dictionary[:ground_count], target[:ground_count], weights)
        upper = float(errors.max())
        if upper - lower < 1e-7:
            return lower, upper, weights, rows
        rows = add_worst_rows(rows, errors)


def fit_new(dictionary, target, ground_count, seed, new_matrix, new_target, cap, tolerance, dual=False):
    rows = seed.copy()
    while True:
        solved = match(np.vstack([dictionary[rows], new_matrix]), np.r_[target[rows], new_target],
                       cap, ground_count=len(rows), ground_tol=tolerance, dual=dual)
        value, weights = solved[:2]
        errors = residual(dictionary[:ground_count], target[:ground_count], weights)
        if errors.max() <= tolerance + 1e-7:
            return (value, weights, solved[2]) if dual else (value, weights)
        # A minimax tie can put many unneeded ground constraints on their
        # boundaries. Among solutions with the same new-point error, seek one
        # with the smallest old-point error before generating more constraints.
        _, weights = match(np.vstack([new_matrix, dictionary[rows]]),
                           np.r_[new_target, target[rows]], cap, ground_count=len(new_matrix),
                           ground_tol=value + 1e-8)
        errors = residual(dictionary[:ground_count], target[:ground_count], weights)
        if errors.max() <= tolerance + 1e-7:
            return (value, weights, solved[2]) if dual else (value, weights)
        rows = add_worst_rows(rows, errors)


def closure_certificate(matrix, target, space, ground, solve, tolerance, compact_cap, use=(0, 1)):
    # Two complex quadrangles with S->C as common reference: multipath station
    # gains cancel exactly when each Fourier sample is corrupted by g_i conj(g_j).
    sa, sb, sc = space
    bc, ba, ca = ground
    products = [(sa, target[bc], target[ba]), (sb, target[ca].conj(), target[ba].conj())]
    linear_model, clos_targets, correction = [], [], []
    eps = np.sqrt(2) * tolerance
    direct_bound = abs(matrix[sc, :2]).max()
    knot_bound = abs(matrix[sc, 2:]).max()
    sc_bound = direct_bound + compact_cap * max(0., knot_bound - direct_bound)
    if abs(target[sc]) < 1e-10:
        return None
    for row in use:
        index, num, den = products[row]
        ratio = target[index] / target[sc]
        if abs(num) <= eps or abs(den) <= eps:
            return None
        closure_target = ratio * num / den
        linear_model.append(matrix[index] - ratio * matrix[sc])
        clos_targets.append(closure_target)
        ratio_error = eps * (1 + abs(den / num)) / (abs(num) - eps)
        correction.append(float(abs(closure_target) * sc_bound * ratio_error))
    linear_model = np.asarray(linear_model)
    bound, weights = solve(linear_model, np.zeros(len(use)))
    # If both quadrangles matched exactly, the joint residual could be no larger
    # than this correction. The bound therefore certifies all fitted mixtures.
    fitted = matrix @ weights
    closures = np.array([fitted[sa] * fitted[bc] / (fitted[sc] * fitted[ba]),
                         fitted[sb] * fitted[ca].conj() / (fitted[sc] * fitted[ba].conj())])
    # The calculation below explicitly checks that the ratio is gain free.
    ga, gb, gc, gs = np.array([1.4 + 0.6j, 0.5 - 1.1j, -0.2 + 0.9j, 2.3 - 0.8j])
    factors = np.array([gs * ga.conjugate(), gs * gb.conjugate(), gs * gc.conjugate(),
                        gb * gc.conjugate(), gb * ga.conjugate(), gc * ga.conjugate()])
    gain_target = target[np.r_[space, ground]] * factors
    with_gains = [gain_target[0] * gain_target[3] / (gain_target[2] * gain_target[4]),
                  gain_target[1] * gain_target[5].conj() / (gain_target[2] * gain_target[4].conj())]
    return {"linear_mismatch_lower": bound, "ground_ratio_error_upper": max(correction),
            "certificate_margin": bound - max(correction),
            "target_closures": [[float(z.real), float(z.imag)] for z in clos_targets],
            "example_null_closures": [[float(closures[row].real), float(closures[row].imag)] for row in use],
            "gain_invariance_max_error": float(np.max(np.abs(np.asarray(clos_targets) - np.asarray(with_gains)[list(use)])))}


def main(image_file, result_file, cap, injected_fraction, model):
    ground, epochs, metadata = ground_data()
    count = len(ground)
    time, stations, offsets, fixed_ground = choose_triangle(epochs)
    directions = np.column_stack([np.cos(ANGLES), np.sin(ANGLES)])
    search = (LENGTHS[:, None, None] * directions).reshape(-1, 2)
    # One hypothetical site per position. The three added baselines share that site.
    sites = search
    site_baselines = sites[:, None, :] - offsets
    usable = np.linalg.norm(site_baselines, axis=2).max(axis=1) <= 50
    sites, site_baselines = sites[usable], site_baselines[usable]
    uv = np.vstack([ground, fixed_ground, search, site_baselines.reshape(-1, 2)])
    print(f"Evaluating {len(uv)} Fourier samples on the ray-traced images", flush=True)
    with np.load(image_file) as images:
        dictionary, subrings, fluxes = sky_dictionary(uv, images)
    fraction = fluxes[model] if injected_fraction is None else injected_fraction
    target = (1 - fraction) * dictionary[:, model] + fraction * subrings[:, model]
    fixed_ids = np.arange(count, count + 3)
    seed = ground_anchors(ground, fixed_ids)
    fit_ground_count = count + 3
    lower, upper, weights, seed = minimum_ground(dictionary, target, fit_ground_count, seed, cap)
    tolerance = max(GROUND_TOL, upper + 1e-6)
    compact_fitted = float(weights[2:].sum())
    print(f"Natural n=1 flux fractions {fluxes}; test fraction {fraction:.6f}", flush=True)
    print(f"Ground minimax {lower:.6g}..{upper:.6g}, compact fraction {compact_fitted:.5f}, budget {tolerance:.6g}", flush=True)

    def solve(matrix, expectation):
        return fit_new(dictionary, target, fit_ground_count, seed, matrix, expectation, cap, tolerance)

    search_ids = np.arange(fit_ground_count, fit_ground_count + len(search))
    upper_errors = residual(dictionary[search_ids], target[search_ids], weights)
    measurements = []
    for index, candidate in enumerate(search_ids):
        # The witness above is feasible, so its mismatch is an upper bound.
        measurements.append([float(upper_errors[index]), None])
        if upper_errors[index] > 0.001:
            gap, witness = solve(dictionary[[candidate]], target[[candidate]])
            measurements[-1][1] = gap
            upper_errors = np.minimum(upper_errors, residual(dictionary[search_ids], target[search_ids], witness))
        if (index + 1) % 100 == 0:
            print(f"Calibrated grid: {index + 1} of {len(search)}", flush=True)
    print(f"Calibrated sample grid fit complete ({len(search)} locations)", flush=True)

    # Rank feasible three-baseline sites using the example fit. This is a screen
    # for the more expensive joint refits, not a claim of exhaustive site search.
    site_ids = np.arange(search_ids[-1] + 1, len(uv)).reshape(-1, 3)
    proxy = []
    for ids in site_ids:
        sc = ids[-1]
        if abs(target[sc]) < 1e-10:
            proxy.append(0.)
        else:
            linear = dictionary[ids[:2]] - (target[ids[:2]] / target[sc])[:, None] * dictionary[sc]
            proxy.append(float(np.abs(linear @ weights).max() * abs(target[sc])))
    shortlist = set(np.argsort(proxy)[-20:])
    for bound in (15, 20, 25, 30, 40, 50):
        maximum = np.linalg.norm(site_baselines, axis=2).max(axis=1)
        subset = np.flatnonzero(maximum <= bound)
        if len(subset):
            shortlist.update(subset[np.argsort(np.asarray(proxy)[subset])[-5:]])
    closures = []
    for index in sorted(shortlist):
        ids = site_ids[index]
        finding = closure_certificate(dictionary, target, ids, fixed_ids, solve, tolerance, cap)
        if finding:
            finding.update({"space_uv_relative_to_first_Glambda": sites[index].tolist(),
                            "lengths_Glambda": np.linalg.norm(site_baselines[index], axis=1).tolist(),
                            "uv_Glambda": site_baselines[index].tolist(),
                            "target_visibility_moduli": np.abs(target[ids]).tolist()})
            closures.append(finding)
    print(f"Closure refits complete ({len(closures)} candidate sites)", flush=True)
    outcome = {
        "image_model_index": model,
        "angular_scale_uas_per_M": UAS_PER_M,
        "ground_release_max_Glambda": float(np.linalg.norm(ground, axis=1).max()),
        "ground_csv": metadata,
        "natural_subring_flux_fractions": fluxes,
        "injected_subring_flux_fraction": fraction,
        "compact_fraction_cap": cap,
        "compact_fraction_best_ground_fit": compact_fitted,
        "ground_minimax_bounds": [lower, upper],
        "requested_ground_component_tolerance": GROUND_TOL,
        "used_ground_component_tolerance": tolerance,
        "calibrated_scan": [{"uv_Glambda": point.tolist(), "length_Glambda": float(np.linalg.norm(point)),
                             "angle_deg": float(np.mod(np.rad2deg(np.arctan2(point[1], point[0])), 180)),
                             "target_visibility_modulus": float(abs(target[candidate])),
                             "example_error_upper": row[0], "minimax_error": row[1]}
                            for point, candidate, row in zip(search, search_ids, measurements)],
        "closure_triangle": {"utc_decimal_hours": time, "stations": stations,
                             "BC_BA_CA_Glambda": fixed_ground.tolist()},
        "closure_candidate_count": len(sites),
        "closure_tested_sites": closures,
    }
    result_file.write_text(json.dumps(outcome, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image_file", type=Path)
    parser.add_argument("result_file", type=Path)
    parser.add_argument("--compact-cap", type=float, default=0.30)
    parser.add_argument("--injected-fraction", type=float)
    parser.add_argument("--model", type=int, choices=(0, 1), default=0)
    args = parser.parse_args()
    main(args.image_file, args.result_file, args.compact_cap, args.injected_fraction, args.model)
