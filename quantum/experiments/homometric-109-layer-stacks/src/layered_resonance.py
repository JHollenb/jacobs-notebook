"""Tune a base-109 air gap so two individually reflecting Maxwell blocks transmit."""

import argparse
import cmath
import json
import math
from pathlib import Path

from layered_maxwell import RADIX, multiply, scaled_transfer, shifted_sum, transmission


DESIGN_PHASE = math.pi / 4


def phase_matrix(n, angle):
    c, s = math.cos(n * angle), math.sin(n * angle)
    return c, s / n, -n * s, c


def stack_matrix(sites, angle):
    matrix = (1.0, 0.0, 0.0, 1.0)
    occupied = set(sites)
    for i in range(RADIX):
        matrix = multiply(phase_matrix(2 if i in occupied else 1, angle), matrix)
    return matrix


def matrix_power(matrix):
    a, b, c, d = matrix
    return 4 / ((a + d) ** 2 + (b - c) ** 2)


def gap_power(block, angle, fractional_half_wavelength):
    # The physical gap width stays fixed when angle varies. At the design
    # wavelength it is 4d times the supplied fraction.
    gap = phase_matrix(1, 4 * angle * fractional_half_wavelength)
    return matrix_power(multiply(block, multiply(gap, block)))


def tuned_power(single_power, offset):
    return single_power**2 / (single_power**2 + 4 * (1 - single_power) * math.sin(offset / 2)**2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('layered-resonance.json'))
    args = parser.parse_args()
    sites = shifted_sum(1)
    transfer = scaled_transfer(sites)
    single_power = float(transmission(transfer))
    a, b, c, d = map(float, transfer)
    reflection = complex(a - d, -(b + c)) / complex(a + d, c - b)
    phase_fraction = (-cmath.phase(reflection**2) / (2 * math.pi)) % 1
    design_block = stack_matrix(sites, DESIGN_PHASE)
    rows = []
    for depth in (1, 2, 3):
        levels = RADIX**depth
        digit = round(levels * phase_fraction) % levels
        gap = digit / levels
        predicted = tuned_power(single_power, 2 * math.pi * (gap - phase_fraction))
        matrix_result = gap_power(design_block, DESIGN_PHASE, gap)
        worst = tuned_power(single_power, math.pi / levels)
        if not math.isclose(matrix_result, predicted, rel_tol=1e-11, abs_tol=1e-12):
            raise ValueError('Resonance formula and independent transfer product disagree')
        rows.append({'gap_fraction_base_109': [(digit // RADIX**p) % RADIX for p in reversed(range(depth))],
                     'gap_fraction_of_half_design_wavelength': gap, 'phase_levels': levels,
                     'power_formula': predicted, 'power_matrix': matrix_result,
                     'guaranteed_power_nearest_gap_for_any_resonance_phase': worst})
    anti_resonance = (phase_fraction + 0.5) % 1
    selected_gap = rows[1]['gap_fraction_of_half_design_wavelength']
    offsets = (-0.02, -0.01, -0.005, -0.001, 0, 0.001, 0.005, 0.01, 0.02)
    band = []
    for offset in offsets:
        angle = DESIGN_PHASE * (1 + offset)
        block = stack_matrix(sites, angle)
        band.append({'fractional_wavenumber_offset': offset,
                     'single_block_power': matrix_power(block),
                     'fixed_two_digit_gap_doublet_power': gap_power(block, angle, selected_gap)})
    report = {'single_reflecting_block_power': single_power,
              'resonance_gap_fraction_of_half_design_wavelength': phase_fraction,
              'continuous_gap_tuned_power_matrix': gap_power(design_block, DESIGN_PHASE, phase_fraction),
              'continuous_gap_antiresonance_power_matrix': gap_power(design_block, DESIGN_PHASE, anti_resonance),
              'nearest_radix_gaps': rows, 'fixed_gap_nondispersive_detuning': band}
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + '\n')
    print(f'Two-digit gap power {rows[1]["power_matrix"]:.9f}, antiresonance {report["continuous_gap_antiresonance_power_matrix"]:.9f}')


if __name__ == '__main__':
    main()
