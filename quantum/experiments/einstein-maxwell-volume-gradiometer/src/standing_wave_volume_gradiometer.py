"""Check the Einstein–Maxwell standing-wave metric and read finite cloud volumes."""

import json
from itertools import combinations
from math import cos, pi

import numpy as np
from sympy import Matrix, Rational, cos as symbolic_cos, diag, diff, sin, symbols, trigsimp, zeros

from maxwell_receipt import maxwell_stress


def transverse_metric(cosine, phase, position):
    """Coefficients of the two transverse metric perturbations at unit coupling."""
    spatial = cosine(2 * position)
    temporal = cosine(2 * phase)
    trace = -position**2 - phase**2 + spatial * temporal / 2
    difference = spatial - temporal
    return (trace + difference) / 2, (trace - difference) / 2


def check_field_equations():
    """Compare all linearized Ricci components with the flat Maxwell stress."""
    coordinates = symbols("s x y z", real=True)
    phase, x = coordinates[:2]
    flat = diag(-1, 1, 1, 1)
    h_y, h_z = transverse_metric(symbolic_cos, phase, x)
    metric_variation = diag(0, 0, h_y, h_z)
    field = zeros(4)
    field[0, 3] = -2 * symbolic_cos(x) * symbolic_cos(phase)
    field[1, 3] = 2 * sin(x) * sin(phase)
    field -= field.T
    raised = flat * field * flat
    assert all(
        diff(field[j, k], coordinates[i])
        + diff(field[k, i], coordinates[j])
        + diff(field[i, j], coordinates[k]) == 0
        for i, j, k in combinations(range(4), 3)
    )
    assert all(sum(diff(raised[i, j], coordinates[i]) for i in range(4)) == 0 for j in range(4))
    stress = maxwell_stress(field, flat, flat)
    assert maxwell_stress(-field, flat, flat) == stress
    assert trigsimp((flat * stress).trace()) == 0

    derivative = [metric_variation.diff(coordinate) for coordinate in coordinates]
    gamma = [
        Matrix(4, 4, lambda b, c: flat[a, a] * Rational(1, 2)
               * (derivative[b][a, c] + derivative[c][a, b] - derivative[a][b, c]))
        for a in range(4)
    ]
    ricci = sum((gamma[a].diff(coordinates[a]) for a in range(4)), zeros(4))
    connection_trace = [sum(gamma[a][a, b] for a in range(4)) for b in range(4)]
    ricci -= Matrix(4, 4, lambda b, c: diff(connection_trace[b], coordinates[c]))
    assert (ricci - stress).applyfunc(trigsimp) == zeros(4)
    return {"flat_maxwell_closure": True, "flat_maxwell_divergence": True,
            "stress_invariant_under_field_sign": True, "stress_trace_zero": True,
            "linearized_ricci_components_checked": 16}


def volume_read(axis_samples, aperture, lag, clock, coupling=0.0):
    """Use three proper-volume readings of a comoving test-mass box."""
    centers = np.array([pi / 2, 0.0])  # + and - standing-wave propagation axes
    offsets = (np.arange(axis_samples) + 0.5) * (2 * aperture / axis_samples) - aperture
    positions = centers[:, None] + offsets
    phases = clock + np.array([-lag, 0, lag])
    h_1, h_2 = transverse_metric(np.cos, phases[None, :, None], positions[:, None, :])

    # Rationalize (sqrt(det(g_spatial)) - 1) / coupling to retain the linear signal.
    trace = h_1 + h_2
    product = h_1 * h_2
    determinant = (1 + coupling * h_1) * (1 + coupling * h_2)
    assert np.min(1 + coupling * h_1) > 0 and np.min(1 + coupling * h_2) > 0
    volume_change = ((trace + coupling * product) / (np.sqrt(determinant) + 1)).mean(axis=-1)
    individual_reads = -(volume_change @ np.array([1, -2, 1])) / lag**2
    contrast = individual_reads[0] - individual_reads[1]
    continuum = -2 * cos(2 * clock) * np.sinc(2 * aperture / pi) * np.sinc(lag / pi)**2
    midpoint = continuum / np.sinc(2 * aperture / (pi * axis_samples))
    return {
        "axis_samples": axis_samples,
        "half_width_in_wavelengths": aperture / (2 * pi),
        "clock_lag_in_periods": lag / (2 * pi),
        "clock_center_in_periods": clock / (2 * pi),
        "metric_coupling": coupling,
        "volume_first_variations_or_scaled_changes": volume_change.tolist(),
        "volume_reads": individual_reads.tolist(),
        "normalized_contrast": float(contrast),
        "continuum_linear_prediction": float(continuum),
        "midpoint_linear_prediction": float(midpoint),
        "contrast_minus_continuum": float(contrast - continuum),
    }


def main():
    equation_checks = check_field_equations()
    aperture, lag = pi / 4, pi / 4
    grids = [volume_read(count, aperture, lag, 0.0)
             for count in (17, 33, 65, 101, 107, 109, 113, 129, 257, 1025)]
    controls = {
        "spatial_null": volume_read(109, pi / 2, lag, 0.0),
        "clock_lag_null": volume_read(109, aperture, pi, 0.0),
        "quarter_period_reversal": volume_read(109, aperture, lag, pi / 2),
        "clock_quadrature_null": volume_read(109, aperture, lag, pi / 4),
    }
    for row in [*grids, *controls.values()]:
        # Float64 parity with a separately derived discrete formula.
        assert abs(row["normalized_contrast"] - row["midpoint_linear_prediction"]) < 2e-13

    # This only checks the determinant evaluation of the linearized metric.
    determinant_checks = [volume_read(109, aperture, lag, 0.0, coupling)
                          for coupling in (1e-2, 1e-3, 1e-4, 1e-5)]
    print(json.dumps({
        "scope": "Classical, first-order Einstein–Maxwell and ideal comoving test masses",
        "source": {
            "optical_norm": 109**2,
            "wavevectors": [[-91, 60], [-60, -91]],
            "aperture_center_in_axis_wavelengths": [0.25, 0.0, 0.0],
            "normalization": "8*pi*G*epsilon_0*E_0**2/c**2",
        },
        "equation_checks": equation_checks,
        "fixed_physics_grid_sweep": grids,
        "controls": controls,
        "truncated_metric_determinant_checks": determinant_checks,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
