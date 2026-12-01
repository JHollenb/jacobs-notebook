"""Exact 109-layer optical twins and transmission through radix-109 gaps."""

import argparse
import cmath
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import random
import statistics


RADIX = 109
U = (0, 1, 12)
V = (0, 5, 15, 32)


def shifted_sum(sign):
    offset = 0 if sign == 1 else max(V)
    sites = sorted(u + sign * v + offset for u in U for v in V)
    if len(set(sites)) != len(sites) or min(sites) < 0 or max(sites) >= RADIX:
        raise ValueError("The optical motifs require distinct sites inside one block")
    return sites


def differences(sites):
    return Counter(a - b for a in sites for b in sites)


def multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h


def scaled_transfer(sites):
    # At k0*d=pi/4, these integer matrices are sqrt(2) M_air and 2 M_index2.
    occupied = set(sites)
    total = (1, 0, 0, 1)
    for index in range(RADIX):
        layer = (0, 1, -4, 0) if index in occupied else (1, 1, -1, 1)
        total = multiply(layer, total)
    exponent = (RADIX - len(occupied) - 1) // 2 + len(occupied)
    return tuple(Fraction(value, 2**exponent) for value in total)


def transmission(scaled_matrix):
    # The matrix supplied here is sqrt(2) times the actual transfer matrix.
    a, b, c, d = scaled_matrix
    if a * d - b * c != 2:
        raise ValueError("Lossless transfer must have unit determinant")
    return Fraction(8, (a + d) ** 2 + (b - c) ** 2)


def detuning_transmission(sites, fractional_wavenumber_offset):
    occupied = set(sites)
    incident_phase = math.pi / 4 * (1 + fractional_wavenumber_offset)
    total = (1.0, 0.0, 0.0, 1.0)
    for index in range(RADIX):
        n = 2 if index in occupied else 1
        c, s = math.cos(n * incident_phase), math.sin(n * incident_phase)
        total = multiply((c, s / n, -n * s, c), total)
    a, b, c, d = total
    return 4 / ((a + d) ** 2 + (b - c) ** 2)


def log_transmission_ensemble(scaled, levels, trials, blocks, seed):
    a, b, c, d = (float(value) / math.sqrt(2) for value in scaled)
    wave_denominator = complex(a + d, c - b)
    t = 2 / wave_denominator
    r_left = -complex(a - d, b + c) / wave_denominator
    r_right = complex(a - d, -b - c) / wave_denominator
    log_t = math.log(abs(t) ** 2)
    log_decrement = -log_t
    accumulators = {count: [] for count in blocks}
    rng = random.Random(seed)
    for _ in range(trials):
        total_log = log_t
        reflection = r_right
        accumulators[1].append(total_log)
        for count in range(2, max(blocks) + 1):
            phase = cmath.exp(2j * math.pi * rng.randrange(levels) / levels)
            denominator = 1 - r_left * reflection * phase
            total_log += log_t - 2 * math.log(abs(denominator))
            reflection = r_right + t * t * reflection * phase / denominator
            if count in accumulators:
                accumulators[count].append(total_log)

    # Product over one set of Mth roots of unity is 1-z**M. With |z|<=|r|,
    # these bounds hold conditional on the entire previously acquired chain.
    tail = abs(r_left) ** levels
    minimum = log_decrement + 2 * math.log1p(-tail) / levels
    maximum = log_decrement + 2 * math.log1p(tail) / levels
    return {
        "phase_levels": levels,
        "log_decrement_per_appended_block_bounds": [minimum, maximum],
        "continuous_phase_log_decrement_per_block": log_decrement,
        "ensemble": [
            {
                "blocks": count,
                "mean_log_power_transmission": statistics.mean(values),
                "standard_error": statistics.stdev(values) / math.sqrt(trials),
                "mean_log_bounds": [log_t - (count - 1) * maximum, log_t - (count - 1) * minimum],
            }
            for count, values in accumulators.items()
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("layered-maxwell.json"))
    parser.add_argument("--trials", type=int, default=4096)
    args = parser.parse_args()
    if args.trials < 2:
        parser.error("--trials must be at least 2")

    sites_a, sites_b = shifted_sum(1), shifted_sum(-1)
    if differences(sites_a) != differences(sites_b):
        raise ValueError("The two structures must have identical oriented difference multisets")
    inputs = (sites_a, sites_b)
    matrices = [scaled_transfer(sites) for sites in inputs]
    powers = [transmission(matrix) for matrix in matrices]
    if powers != [Fraction(2048, 67073), Fraction(1)]:
        raise ValueError("Exact transfer result differs from the 109-layer certificate")
    seed = 109
    blocks = (1, 2, 4, 8, 12)
    report = {
        "radix": RADIX,
        "n_air": 1,
        "n_occupied": 2,
        "vacuum_wavenumber_times_layer_width": "pi/4",
        "oriented_difference_multisets_equal_over_integers": True,
        "single_block": [
            {"occupied_slots": sites, "sqrt2_times_transfer_row_major": list(map(str, matrix)),
             "power_transmission_exact": str(power), "power_transmission": float(power)}
            for sites, matrix, power in zip(inputs, matrices, powers)
        ],
        "gap_width_definition": "vacuum wavelength * digit / (2 * phase_levels)",
        "seed": seed,
        "trials_per_depth": args.trials,
        "stack_a": [log_transmission_ensemble(matrices[0], RADIX**depth, args.trials, blocks, seed)
                    for depth in (1, 2)],
        "stack_b_power_for_every_gap_sequence": 1,
        "single_block_nondispersive_detuning": [
            {"fractional_wavenumber_offset": offset,
             "power_transmission_A_B": [detuning_transmission(sites, offset) for sites in inputs]}
            for offset in (-0.02, -0.01, -0.005, -0.001, 0, 0.001, 0.005, 0.01, 0.02)
        ],
    }
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(f"Exact normal-incidence power transmissions {powers[0]} and {powers[1]}")


if __name__ == "__main__":
    main()
