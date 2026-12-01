"""Check an extra P^4 search against the QED null and an optical field estimate."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.constants import c, elementary_charge, electron_mass, epsilon_0, hbar
from scipy.fft import irfft, rfft, rfftfreq

from maxwell_pulse_collision import (
    LENGTH, coefficients, evolve, higher_qed_coefficients, pump_or_probe,
)


PHI = (1 + np.sqrt(5)) / 2
DESIGNS = {
    "four": (0.5, 1.0),
    "original_six": (0.25, 0.5, 1.0),
    "golden_six": (1 / (2 * PHI), PHI / 2, 1.0),
}
INJECTIONS = (0.01, 0.10)
MODELS = ("QED through F8", "QED through F12", "F12 plus 1% P4", "F12 plus 10% P4")
GAINS = np.asarray(sorted({gain for design in DESIGNS.values() for gain in design}))


def optical_scale():
    """Leading planar result for two assumed optical pulses of equal intensity."""
    wavelength, duration, intensity = 800e-9, 25e-15, 1e23
    schwinger = electron_mass**2 * c**3 / (elementary_charge * hbar)
    field = np.sqrt(2 * intensity * 1e4 / (c * epsilon_0)) / schwinger
    length = c * duration
    wavenumber = 2 * np.pi / wavelength

    def pump_moment(order, harmonics):
        # Integrate each cosine harmonic of the carrier power against the Gaussian.
        envelope = 2 * order * np.log(2)
        scale = (wavenumber * length)**2 / (4 * envelope)
        carrier = sum(weight * np.exp(-index**2 * scale) for index, weight in harmonics)
        return length * field**order * np.sqrt(np.pi / envelope) * carrier

    b, d_p = coefficients()[2, [1, 6]]
    leading = 2 * b * wavenumber * pump_moment(2, ((0, 0.5), (2, 0.5)))
    harmonic = 12 * d_p * wavenumber * pump_moment(4, ((0, 3/8), (2, 1/2), (4, 1/8))) * field**2
    return {
        "assumed_intensity_per_beam_w_cm2": intensity,
        "assumed_pump_intensity_fwhm_fs": duration * 1e15,
        "assumed_wavelength_nm": wavelength * 1e9,
        "normalized_peak_field": field,
        "leading_quadrature_over_probe_peak": leading,
        "one_loop_P4_third_harmonic_over_probe_peak": harmonic,
        "ten_percent_excess_over_probe_peak": harmonic / 10,
    }


def study(count, steps, amplitude):
    baseline = coefficients()[2]
    reference = baseline[-1]
    higher = higher_qed_coefficients()
    full = np.r_[baseline, higher]
    actions = [np.r_[baseline, np.zeros_like(higher)], full]
    for injection in INJECTIONS:
        altered = full.copy()
        altered[6] += injection * reference
        actions.append(altered)

    signed = np.column_stack((GAINS, -GAINS)).ravel()
    cell = LENGTH / count
    position = -LENGTH / 2 + cell * np.arange(count)
    pump = pump_or_probe(position + 9, amplitude, 1.8)
    probe = pump_or_probe(position - 9, amplitude, 2.2)
    shape = (len(actions) * len(signed), 2, count)
    right, left = np.zeros(shape), np.zeros(shape)
    right[:, 0] = pump
    left[:, 1] = np.tile(signed, len(actions))[:, None] * probe
    action = np.repeat(actions, len(signed), axis=0).T[:, :, None]
    changes, energy, _ = evolve(position, right, left, action, steps)
    shots = changes[:, 1].reshape((len(actions), len(signed), count))
    odd = (shots[:, ::2] - shots[:, 1::2]) / 2
    grad = irfft(1j * 2 * np.pi * rfftfreq(count, cell) * rfft(probe**3), n=count)
    template = -16 * cell * np.sum(pump**4) * grad

    traces = dict(coordinate=position - 9, projected_shots=shots, cubic_template=template)
    summary = {
        "spatial_points": count, "time_steps": steps, "peak_field_over_schwinger_field": amplitude,
        "max_relative_energy_error": float(np.max(energy)), "receivers": {},
    }
    for name, design in DESIGNS.items():
        rows = [1, 3, 5][:len(design)]
        targets = [0, 1, 0][:len(design)]
        weights = np.linalg.solve([[gain**power for gain in design] for power in rows], targets)
        indices = [int(np.searchsorted(GAINS, gain)) for gain in design]
        response = np.einsum("g,lgn->ln", weights, odd[:, indices])
        reference_norm = np.dot(template, template) * reference
        fitted = response @ template / reference_norm
        matched_cubic_background = 0.10 * reference * template
        same_shape_error = (
            np.linalg.norm(response[-1] - response[1] - matched_cubic_background)
            / np.linalg.norm(matched_cubic_background)
        )
        summary["receivers"][name] = {
            "fitted_P4_over_one_loop_reference": fitted.tolist(),
            "qed_F10_F12_bias_relative_to_P4": fitted[1] - fitted[0],
            "recovered_excess_relative_to_P4": (fitted[2:] - fitted[1]).tolist(),
            "unit_shot_noise_multiplier_one_per_sign": float(np.linalg.norm(weights) / np.sqrt(2)),
            "ten_percent_injection_shape_error_vs_matched_cubic_background": float(same_shape_error),
        }
        traces[name] = response
    return summary, traces


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    result = {
        "models": MODELS, "positive_gains": GAINS.tolist(), "optical_scale": optical_scale(), "runs": [],
    }
    for count, steps, amplitude in ((512, 288, 0.16), (1024, 576, 0.16), (512, 288, 0.08)):
        summary, traces = study(count, steps, amplitude)
        summary["traces"] = f"traces-{count}-{amplitude:.2f}.npz"
        np.savez_compressed(args.output / summary["traces"], **traces)
        result["runs"].append(summary)
        print(json.dumps(summary), flush=True)
    (args.output / "summary.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
