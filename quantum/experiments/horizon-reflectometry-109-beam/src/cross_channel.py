"""Test a common wall phase across the two lowest modes in winding 54."""

import argparse
import hashlib
import platform
import socket
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from run import bounced_response, complex_normal, feedback_response, radial_modes, summarize, write_result


POINTS = 512
TRIALS = 640
SCREEN = -15.972227287146229
SEED = 5510954


def wrap(phase):
    return (phase + np.pi) % (2*np.pi) - np.pi


def phase_calibration(ell, omega, positions):
    incoming, reflected, field = radial_modes(omega, ell=ell)
    q = field(positions)[0]
    wall_return = -q / q.conjugate()
    round_trip = -reflected.conjugate() * wall_return / incoming
    return abs(incoming) ** -2, np.angle(round_trip)


def receiver_repair():
    """Two staggered views separate m=54 and m=-55 at equal phase weights."""
    positions = 2*np.pi*np.arange(109)/109
    half_step = np.pi / 109
    modes = np.array([54, -55])
    emitted = np.exp(54j * positions) / np.sqrt(109)
    coupling = emitted @ np.exp(-1j * positions[:, None] * modes)
    np.testing.assert_allclose(coupling, np.sqrt(109), atol=1e-12)
    coefficients = np.array([.42-.06j, -.29+.32j])
    rows = []
    for shift in (0, half_step):
        probe = positions + shift
        measured = np.exp(1j * probe[:, None] * modes) @ coefficients
        rows.append(np.mean(measured * np.exp(-54j * probe)))
    reconstructed = np.array([(rows[0]+rows[1])/2, (rows[0]-rows[1])/2])
    np.testing.assert_allclose(reconstructed, coefficients, atol=1e-12)
    return {
        "offset_radians": half_step,
        "relative_second_mode_phase_at_offset": -1,
        "max_reconstruction_error": float(max(abs(reconstructed - coefficients))),
    }


def read_phase(signal, gamma):
    x = np.linspace(-1, 1, POINTS)
    basis, _ = np.linalg.qr(np.stack((np.ones(POINTS), x, x*x), axis=1))
    signal = signal - (signal @ basis) @ basis.T
    coeff = np.fft.fft(signal, axis=1) / POINTS
    modes = np.arange(3, 160)
    kernel = np.sqrt(1-gamma) ** (modes - modes[0])
    correlations = np.fft.fft(coeff[:, modes] * kernel, n=4096, axis=1)
    return wrap(2*np.pi*np.argmax(abs(correlations), axis=1) / 4096)


def acquire(rng, phases, gamma, noise):
    amplitude = np.ones(len(phases))
    response = bounced_response(POINTS, gamma, amplitude, phases)
    external = feedback_response(POINTS, gamma, amplitude, phases, amplitude)
    indistinguishable = float(np.max(abs(response - external)))
    if indistinguishable > 1e-10:
        raise RuntimeError(f"Feedback witness disagrees with cavity: {indistinguishable}")
    x = np.linspace(-1, 1, POINTS)
    gain = (1 + .025*rng.standard_normal(len(phases))) * np.exp(1j*rng.uniform(-np.pi, np.pi, len(phases)))
    drift = 1 + .025*complex_normal(rng, (len(phases), 1))*x
    read = response * gain[:, None] * drift + noise*complex_normal(rng, response.shape)
    return read_phase(read, gamma), indistinguishable


def pairing_residual(phi_a, phi_b, initial, ratio):
    # A prior interval no wider than one cycle removes the displacement
    # ambiguity in this first band. The second band predicts the held-out phase.
    projected = initial[1] + ratio * wrap(phi_a - initial[0])
    return abs(wrap(phi_b - projected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("cross-results"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    print(f"results path {args.output.resolve()}", flush=True)
    omega_a = 2*np.pi*3.30
    g_a, _ = phase_calibration(54, omega_a, SCREEN)
    estimate = omega_a * np.sqrt(56/54)
    omega_b = brentq(lambda w: phase_calibration(55, w, SCREEN)[0] - g_a, estimate-.08, estimate+.08, xtol=1e-11)
    rng = np.random.default_rng(SEED)
    positions = SCREEN + rng.uniform(-np.pi, np.pi, 2*TRIALS) / (2*omega_a)
    g_b, phase_b = phase_calibration(55, omega_b, positions)
    _, phase_a = phase_calibration(54, omega_a, positions)
    phase_centers = (phase_calibration(54, omega_a, SCREEN)[1], phase_calibration(55, omega_b, SCREEN)[1])
    report = {
        "schema": "109-horizon-cross-channel-v1",
        "host": socket.gethostname(),
        "architecture": platform.machine(),
        "backend": "CPU SciPy DOP853 and NumPy FFT",
        "seed": SEED,
        "source_sha256": {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest() for name in ("run.py", "cross_channel.py")},
        "receiver_repair": receiver_repair(),
        "bands": [
            {"ell": 54, "m": 54, "center_ghz": 10., "gamma": g_a, "center_phase": phase_centers[0]},
            {"ell": 55, "m": -55, "center_ghz": 10.*omega_b/omega_a, "gamma": g_b, "center_phase": phase_centers[1]},
        ],
        "coordinate_prior": "one first-band phase cycle of wall displacement",
        "control": "permute measured second-band rows within each split, preserving both marginal trace sets",
        "panels": {},
    }
    raw = {"wall_x": positions, "true_phase_a": phase_a, "true_phase_b": phase_b}
    for noise in (.22, .44, .88):
        est_a, parity_a = acquire(rng, phase_a, g_a, noise)
        est_b, parity_b = acquire(rng, phase_b, g_b, noise)
        common = pairing_residual(est_a, est_b, phase_centers, omega_b/omega_a)
        bins = np.arange(2 * TRIALS)
        control_order = bins.copy()
        for section in (slice(0, TRIALS), slice(TRIALS, 2*TRIALS)):
            # A random cyclic permutation breaks same-wall pairing in both splits.
            control_order[section] = np.roll(bins[section], rng.integers(1, TRIALS))
        independent = pairing_residual(est_a, est_b[control_order], phase_centers, omega_b/omega_a)
        threshold = -float(np.quantile(independent[:TRIALS], .05, method="lower"))
        null = -independent[TRIALS:]
        auc_key = "auroc_against_unrelated_cavities"
        panel = {
            "common_wall": summarize(-common[TRIALS:], null, threshold, auc_key=auc_key),
            "unrelated_cavities": summarize(null, null, threshold, auc_key=auc_key),
            "threshold_phase_radians": -threshold,
            "median_phase_error_a": float(np.median(abs(wrap(est_a - phase_a)))),
            "median_phase_error_b": float(np.median(abs(wrap(est_b - phase_b)))),
            "jointly_matched_exterior_cavity_max_voltage_delta": max(parity_a, parity_b),
        }
        key = str(noise)
        report["panels"][key] = panel
        raw.update({f"{key}/est_a": est_a, f"{key}/est_b": est_b, f"{key}/common": common, f"{key}/independent": independent, f"{key}/control_order": control_order})
        print(f"RMS {noise:.2f}: common wall {panel['common_wall']['rate']:.3f}, unrelated cavities {panel['unrelated_cavities']['rate']:.3f}", flush=True)
    write_result(args.output / "summary.json", report)
    np.savez_compressed(args.output / "trials.npz", **raw)
    files = sorted(args.output.iterdir())
    (args.output / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files))
    print("complete", flush=True)


if __name__ == "__main__":
    main()
