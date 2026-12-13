"""Propagate finite-bandwidth one-photon Maxwell modes through Schwarzschild."""

import argparse
import json
from dataclasses import dataclass
from math import log, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from scipy.special import wrightomega


@dataclass(frozen=True)
class Boundary:
    """Tortoise position at the horizon end and areal radius at the far end."""

    inner: float
    outer_radius: float
    series_order: int
    tolerance: float

    @property
    def outer(self):
        return self.outer_radius + 2 * log(self.outer_radius / 2 - 1)


def propagate(frequency, angular, boundary, limits, initial):
    def rhs(tortoise, state):
        field, derivative = state.reshape(2, -1)
        z = wrightomega((tortoise - 2) / 2)
        potential = angular * z / (4 * (1 + z) ** 3)
        return np.concatenate((derivative, (potential - frequency**2) * field))

    trajectory = solve_ivp(
        rhs, limits, np.concatenate(initial), method="DOP853",
        rtol=boundary.tolerance, atol=boundary.tolerance / 50,
    )
    if not trajectory.success:
        raise RuntimeError(trajectory.message)
    return trajectory.y[:, -1].reshape(2, -1)


def outgoing_basis(frequency, angular, boundary):
    """Outgoing infinity solution and derivative, expanded in inverse areal radius."""
    radius = boundary.outer_radius
    term = np.ones_like(frequency, dtype=complex)
    previous_term = np.zeros_like(term)
    envelope = term.copy()
    radial_derivative = np.zeros_like(term)
    for n in range(1, boundary.series_order + 1):
        term, previous_term = (
            (((n - 1) * n - angular) * term / radius
             - 2 * (n - 2) * n * previous_term / radius**2) / (2j * frequency * n),
            term,
        )
        envelope += term
        radial_derivative -= n * term / radius
    phase = np.exp(1j * frequency * boundary.outer)
    return (
        phase * envelope,
        phase * (1j * frequency * envelope + (1 - 2 / radius) * radial_derivative),
    )


def scatter(frequency, ell, boundary):
    """Reflection and horizon transmission for a unit incident wave from infinity."""
    angular = ell * (ell + 1)
    at_horizon = np.exp(-1j * frequency * boundary.inner)
    field, derivative = propagate(
        frequency, angular, boundary, (boundary.inner, boundary.outer),
        (at_horizon, -1j * frequency * at_horizon),
    )
    outgoing, outgoing_derivative = outgoing_basis(frequency, angular, boundary)
    incoming = outgoing.conj()
    incoming_derivative = outgoing_derivative.conj()
    wronskian = incoming * outgoing_derivative - incoming_derivative * outgoing
    incident = (field * outgoing_derivative - derivative * outgoing) / wronskian
    reflected = (incoming * derivative - incoming_derivative * field) / wronskian
    return reflected / incident, 1 / incident


def reverse_scatter(frequency, ell, boundary):
    """Independent integration direction, starting with the outgoing infinity mode."""
    angular = ell * (ell + 1)
    field, derivative = propagate(
        frequency, angular, boundary, (boundary.outer, boundary.inner),
        outgoing_basis(frequency, angular, boundary),
    )
    horizon_phase = np.exp(1j * frequency * boundary.inner)
    toward_exterior = (field + derivative / (1j * frequency)) / (2 * horizon_phase)
    toward_horizon = (field - derivative / (1j * frequency)) / (2 * horizon_phase.conj())
    return -toward_horizon.conj() / toward_exterior, 1 / toward_exterior


def packet_weights(frequency, center, width):
    weights = np.exp(-0.5 * ((frequency - center) / width) ** 2)
    weights[[0, -1]] *= 0.5
    return weights / weights.sum()


def calibrated_reference(frequency, weights, reflection):
    """Align the reference pulse by delay only, with a constant phase read separately."""
    def correlation(delay):
        return np.sum(weights * reflection * np.exp(-1j * frequency * delay))

    delays = np.linspace(-80, 80, 321)
    index = int(np.argmax([abs(correlation(delay)) for delay in delays]))
    if index in (0, len(delays) - 1):
        raise RuntimeError("Reference delay maximum reached the search edge")
    peak = minimize_scalar(
        lambda delay: -abs(correlation(delay)) ** 2,
        bounds=(delays[index - 1], delays[index + 1]), method="bounded",
        options={"xatol": 1e-10},
    )
    if not peak.success:
        raise RuntimeError(peak.message)
    return peak.x, correlation(peak.x), correlation(0.0)


def photon_detector(frequency, weights, reflection, transmission):
    reflected = np.sum(weights * abs(reflection) ** 2)
    absorbed = np.sum(weights * abs(transmission) ** 2)
    delay, overlap, unaligned_overlap = calibrated_reference(frequency, weights, reflection)
    matched = abs(overlap) ** 2
    # Form the actual two-port amplitudes at the phase that aligns the overlap.
    pulse = np.sqrt(weights)
    reference = pulse * np.exp(1j * (frequency * delay + np.angle(overlap)))
    signal = pulse * reflection
    bright = np.linalg.norm((reference + signal) / 2) ** 2
    dark = np.linalg.norm((reference - signal) / 2) ** 2
    return {
        "exterior_probability": reflected,
        "horizon_probability": absorbed,
        "reference_delay_over_M": delay,
        "overlap_real": overlap.real,
        "overlap_imag": overlap.imag,
        "matched_mode_probability": matched,
        "orthogonal_exterior_probability": reflected - matched,
        "conditional_mode_fidelity": matched / reflected,
        "visibility_aligned": (bright - dark) / (bright + dark),
        "visibility_unaligned": 2 * abs(unaligned_overlap) / (1 + reflected),
        "bright_port_max": bright,
        "bright_port_min": dark,
        "interferometer_erasure": absorbed / 2,
        "probability_closure_error": abs(1 - bright - dark - absorbed / 2),
    }


def angular_detector(weights, reflection, transmission, alternate_reflection, alternate_transmission):
    """Send an equal l=8,9 superposition and sort the two outgoing angular modes."""
    same = np.sum(weights * abs((reflection + alternate_reflection) / 2) ** 2)
    orthogonal = np.sum(weights * abs((reflection - alternate_reflection) / 2) ** 2)
    horizon = np.sum(weights * (abs(transmission) ** 2 + abs(alternate_transmission) ** 2)) / 2
    phase_blind = (same + orthogonal) / 2
    return {
        "original_angular_mode_probability": same,
        "orthogonal_angular_mode_probability": orthogonal,
        "horizon_probability": horizon,
        "each_mode_after_dephasing": phase_blind,
        "probability_closure_error": abs(1 - same - orthogonal - horizon),
    }


def threshold_tower(boundary, ell):
    critical = sqrt(ell * (ell + 1) / 27)
    step = 1e-5
    rows = [(depth, sign, critical / (1 + sign / 109**depth))
            for depth in range(1, 5) for sign in (1, -1)]
    rows.append((0, 0, critical))
    centers = np.array([row[2] for row in rows])
    reflection, transmission = scatter(
        np.concatenate((centers - step, centers, centers + step)), ell, boundary,
    )
    lower, central, upper = np.split(reflection, 3)
    delays = np.angle(upper / lower) / (2 * step)
    probabilities = abs(np.split(transmission, 3)[1]) ** 2
    return [{
        "depth": depth,
        "ray_side": {1: "escapes", -1: "captures", 0: "critical"}[sign],
        "omega_M": center,
        "reflected_probability": abs(value) ** 2,
        "horizon_probability": probability,
        "reflection_group_delay_over_M": delay,
    } for (depth, sign, center), value, probability, delay
        in zip(rows, central, probabilities, delays, strict=True)]


def complex_pairs(values):
    return np.column_stack((values.real, values.imag)).tolist()


def run():
    ell = 8
    critical = sqrt(ell * (ell + 1) / 27)
    coarse = Boundary(inner=-52, outer_radius=64, series_order=12, tolerance=2e-10)
    fine = Boundary(inner=-68, outer_radius=112, series_order=18, tolerance=2e-12)
    frequency = np.linspace(0.90, 2.37, 433)
    reflection, transmission = scatter(frequency, ell, fine)
    other_reflection, other_transmission = scatter(frequency, ell + 1, fine)
    low_reflection, low_transmission = scatter(frequency[::2], ell, coarse)

    probes = critical + np.array([-0.14, -0.05, 0.0, 0.05, 0.14])
    forward_r, forward_t = scatter(probes, ell, fine)
    reverse_r, reverse_t = reverse_scatter(probes, ell, fine)
    free_r, free_t = scatter(probes, 0, fine)
    flux_error = np.max(abs(abs(reflection) ** 2 + abs(transmission) ** 2 - 1))
    controls = {
        "byte_ordering": "complex spectra are listed as [real, imaginary]",
        "forward_reverse_max_reflection_difference": np.max(abs(forward_r - reverse_r)),
        "forward_reverse_max_transmission_difference": np.max(abs(forward_t - reverse_t)),
        "zero_potential_max_reflection": np.max(abs(free_r)),
        "zero_potential_max_transmission_error": np.max(abs(free_t - 1)),
        "max_flux_error": flux_error,
        "alternate_ell_max_flux_error": np.max(
            abs(abs(other_reflection) ** 2 + abs(other_transmission) ** 2 - 1)),
        "boundary_and_tolerance_max_reflection_difference": np.max(abs(reflection[::2] - low_reflection)),
        "boundary_and_tolerance_max_transmission_difference": np.max(
            abs(transmission[::2] - low_transmission)),
    }

    packets = []
    for center, width in ((1.49, 0.03), (critical, 0.03), (critical, 0.08), (1.78, 0.03)):
        weights = packet_weights(frequency, center, width)
        detector = photon_detector(frequency, weights, reflection, transmission)
        coarse_detector = photon_detector(
            frequency[::2], packet_weights(frequency[::2], center, width),
            low_reflection, low_transmission,
        )
        packets.append({
            "center_omega_M": center,
            "rms_bandwidth_omega_M": width,
            **detector,
            "coarse_to_fine_horizon_difference": abs(
                detector["horizon_probability"] - coarse_detector["horizon_probability"]),
            "coarse_to_fine_visibility_difference": abs(
                detector["visibility_aligned"] - coarse_detector["visibility_aligned"]),
            "coarse_to_fine_mode_fidelity_difference": abs(
                detector["conditional_mode_fidelity"] - coarse_detector["conditional_mode_fidelity"]),
        })

    angular = angular_detector(
        packet_weights(frequency, critical, 0.03),
        reflection, transmission, other_reflection, other_transmission,
    )
    if max(controls["max_flux_error"], controls["alternate_ell_max_flux_error"],
           controls["forward_reverse_max_reflection_difference"],
           controls["forward_reverse_max_transmission_difference"],
           controls["zero_potential_max_reflection"],
           controls["zero_potential_max_transmission_error"]) > 1e-7:
        raise RuntimeError(f"Scattering normalization or propagation check failed: {controls}")
    return {
        "schema": "schwarzschild-photon-detector-v1",
        "ell": ell,
        "critical_omega_M": critical,
        "coarse_boundary": vars(coarse),
        "fine_boundary": vars(fine),
        "controls": controls,
        "packets": packets,
        "angular_receiver": angular,
        "109_threshold_tower": threshold_tower(fine, ell),
        "spectrum": {
            "omega_M": frequency.tolist(),
            "reflection_ell_8": complex_pairs(reflection),
            "transmission_ell_8": complex_pairs(transmission),
            "reflection_ell_9": complex_pairs(other_reflection),
            "transmission_ell_9": complex_pairs(other_transmission),
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the receipt to this path")
    args = parser.parse_args()
    receipt = json.dumps(run(), indent=2, allow_nan=False) + "\n"
    if args.output is None:
        print(receipt, end="")
    else:
        args.output.write_text(receipt)
        print(f"Wrote {args.output}")
