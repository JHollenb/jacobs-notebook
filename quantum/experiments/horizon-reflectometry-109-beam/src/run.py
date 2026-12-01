"""Blind numerical reflectometry for an idealized spin-1 Schwarzschild barrier."""

import argparse
import hashlib
import json
import platform
import socket
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import lambertw
from scipy.stats import rankdata


ELL = 54
SOURCE_COUNT = 109
REFERENCE_GHZ = 10.0
SEED = 10954


def radial_modes(omega, wall=None, outer=95.0, tolerance=2e-12, ell=ELL):
    """Integrate a unit ingoing horizon mode or an independent Dirichlet solution."""
    angular = ell * (ell + 1)

    def potential(x):
        y = lambertw(np.exp(x - 1)).real
        return angular * y / (1 + y) ** 3, angular * y * (1 - 2 * y) / (1 + y) ** 5

    def rhs(x, wave):
        return wave[1], (potential(x)[0] - omega**2) * wave[0]

    start = -30.0 if wall is None else wall
    incident = np.exp(-1j * omega * start)
    initial = [incident, -1j * omega * incident] if wall is None else [0j, 1 + 0j]
    result = solve_ivp(
        rhs, (start, outer), initial, method="DOP853", rtol=tolerance,
        atol=tolerance * 0.01, dense_output=wall is None,
    )
    if not result.success:
        raise RuntimeError(result.message)
    field, derivative = result.y[:, -1]
    v, dv = potential(outer)
    k = np.sqrt(omega**2 - v)
    dk = -dv / (2 * k)
    delta = (derivative + dk * field / (2 * k)) / (1j * k)
    factor = np.sqrt(k / omega) / 2
    return factor * (field - delta), factor * (field + delta), result.sol


def resonant_exterior():
    omega = 2 * np.pi * 3.30
    a, b, field = radial_modes(omega)
    barrier_left = -b.conjugate() / a

    def wall_reflection(solution, x):
        value = solution(x)[0]
        return -value / value.conjugate()

    phase_guess = np.angle(-barrier_left)
    turn = round((omega * (-32.0) - phase_guess) / (2 * np.pi))
    x_guess = (phase_guess + 2 * np.pi * turn) / (2 * omega)
    wall = brentq(
        lambda x: np.angle(barrier_left * wall_reflection(field, x)),
        x_guess - 0.001, x_guess + 0.001, xtol=1e-14,
    )

    def cavity(w, outer=95.0):
        incoming, outgoing, solution = radial_modes(w, outer=outer)
        rho = wall_reflection(solution, wall)
        round_trip = -outgoing.conjugate() * rho / incoming
        delta = rho / (incoming**2 * (1 - round_trip))
        return outgoing / incoming, delta, round_trip, abs(incoming) ** -2

    exterior, peak, _, transmission = cavity(omega)
    half_power = abs(peak) ** 2 / 2
    left = brentq(lambda w: abs(cavity(w)[1]) ** 2 - half_power, omega - .002, omega)
    right = brentq(lambda w: abs(cavity(w)[1]) ** 2 - half_power, omega, omega + .002)
    direct_error, outer_error = [], []
    for w in (left, omega, right):
        base, delta, _, _ = cavity(w)
        wall_a, wall_b, _ = radial_modes(w, wall=wall)
        direct_error.append(abs(wall_b / wall_a - (base + delta)))
        outer_error.append(abs(abs(cavity(w, outer=175.0)[1]) - abs(delta)))
    step = 1e-6
    phase_slope = np.angle(cavity(omega + step)[2] / cavity(omega - step)[2]) / (2 * step)
    free_spectral_range = 2 * np.pi / phase_slope
    diagnostics = {
        "ell": ELL,
        "frequency_omega_rh_over_c": omega,
        "wall_tortoise_radius_over_rh": wall,
        "wall_offset_above_would_be_horizon_over_rh": float(lambertw(np.exp(wall - 1)).real),
        "transmission": transmission,
        "peak_complex_delta": abs(peak),
        "peak_reflected_power_delta": abs(exterior + peak) ** 2 - abs(exterior) ** 2,
        "relative_fwhm": (right - left) / omega,
        "fwhm_hz_at_reference_ghz": (right - left) / omega * REFERENCE_GHZ * 1e9,
        "local_free_spectral_range_hz_at_reference_ghz": free_spectral_range / omega * REFERENCE_GHZ * 1e9,
        "dirichlet_complex_max_error": max(direct_error),
        "outer_radius_peak_magnitude_max_change": max(outer_error),
    }
    if not 0 < transmission < 1 or max(direct_error) > 1e-7 or max(outer_error) > 1e-5:
        raise RuntimeError(f"Radial propagation failed its mechanics check: {diagnostics}")
    return diagnostics


def complex_normal(rng, shape):
    return (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)


def drive(rng, size, name):
    """Common receive mode m=54 with unit summed input source power."""
    positions = 2 * np.pi * np.arange(SOURCE_COUNT) / SOURCE_COUNT
    if name == "single_beam":
        return np.full(size, 1 / np.sqrt(SOURCE_COUNT), dtype=complex)
    winding = 55 if name == "conjugate_with_jitter" else 54
    phase_noise = np.deg2rad(1) * rng.standard_normal((size, SOURCE_COUNT))
    return np.exp(1j * ((winding - 54) * positions + phase_noise)).mean(axis=1)


def bounced_response(points, transmission, amplitude, phase):
    """Synthesize the voltage from individual returned trips before sampling."""
    q = np.sqrt(1 - transmission)
    count = max(1, int(np.ceil(np.log(1e-13) / np.log(q))))
    harmonic = np.arange(1, count + 1)
    terms = -transmission * amplitude[:, None] * (q * amplitude[:, None]) ** (harmonic - 1)
    terms = terms * np.exp(1j * phase[:, None] * harmonic)
    spectrum = np.zeros((len(amplitude), points), dtype=complex)
    # Wrap the delay indices into their sampled frequency-period classes.
    for start in range(0, count, points):
        section = slice(start, min(start + points, count))
        spectrum[:, harmonic[section] % points] += terms[:, section]
    spectrum[:, 0] += q
    return np.fft.ifft(spectrum, axis=1) * points


def feedback_response(points, transmission, amplitude, phase, delay):
    """An external feed-forward tap plus a delayed feedback loop."""
    theta = 2 * np.pi * np.arange(points) / points
    propagation = np.exp(1j * (delay[:, None] * theta + phase[:, None]))
    q = np.sqrt(1 - transmission)
    single_return = -transmission * amplitude[:, None] * propagation
    feedback = q * amplitude[:, None] * propagation
    return q + single_return / (1 - feedback)


def make_group(rng, points, trials, transmission, kind, amplitude, input_mode):
    phase = rng.uniform(-np.pi, np.pi, trials)
    surface = np.full(trials, amplitude)
    ripple = kind == "ordinary_echo"
    delay = np.ones(trials)
    if kind == "detuned_wall":
        delay = rng.uniform(.85, 1.15, trials)
    if kind in ("external_cavity", "detuned_wall"):
        response = feedback_response(points, transmission, surface, phase, delay)
    else:
        response = bounced_response(points, transmission, surface, phase)
    theta = 2 * np.pi * np.arange(points) / points
    gain = (1 + .025 * rng.standard_normal(trials)) * np.exp(1j * rng.uniform(-np.pi, np.pi, trials))
    # Smooth complex gain includes an endpoint mismatch, so detrending cannot
    # rely on a perfectly periodic calibration background.
    x = theta / np.pi - 1
    drift = 1 + .025 * complex_normal(rng, (trials, 1)) * x + .012 * complex_normal(rng, (trials, 1)) * x**2
    response = response * gain[:, None] * drift
    if ripple:
        for _ in range(2):
            delay = rng.uniform(.35, 2.5, (trials, 1))
            curvature = rng.uniform(-1.2, 1.2, (trials, 1))
            magnitude = rng.uniform(.025, .24, (trials, 1))
            offset = rng.uniform(-np.pi, np.pi, (trials, 1))
            response += magnitude * np.exp(1j * (delay * theta + curvature * x**2 + offset))
    illumination = drive(rng, trials, input_mode)
    return response * illumination[:, None], phase, delay, illumination


def score_rows(traces, transmission):
    """Search the unknown phase with analytic templates derived separately from the simulator."""
    points = traces.shape[1]
    x = np.linspace(-1, 1, points)
    basis, _ = np.linalg.qr(np.stack((np.ones(points), x, x*x), axis=1))
    residual = traces - (traces @ basis) @ basis.T
    coeff = np.fft.fft(residual, axis=1) / points
    # Ignore the first few delay coefficients so a single early echo cannot
    # by itself count as the long-lived cavity response.
    modes = np.arange(3, min(points // 2, 160))
    q = np.sqrt(1 - transmission)
    scores = np.zeros(len(traces))
    shifts = max(1024, points * 2)
    for candidate in (.86, .93, .98, 1.0):
        weights = (q * candidate) ** (modes - 3)
        weights /= np.linalg.norm(weights)
        correlations = np.fft.fft(coeff[:, modes] * weights, n=shifts, axis=1)
        scores = np.maximum(scores, np.max(np.abs(correlations), axis=1))
    return scores


def summarize(scores, null, threshold, auc_key="auroc_against_absorber_and_ordinary_echo"):
    ranks = rankdata(np.r_[scores, null])
    n, m = len(scores), len(null)
    count = int(np.count_nonzero(scores > threshold))
    p = count / n
    z = 1.95996398454005
    center = (p + z*z / (2*n)) / (1 + z*z / n)
    margin = z * np.sqrt(p * (1 - p) / n + z*z / (4*n*n)) / (1 + z*z / n)
    return {
        "count_above_threshold": count,
        "trials": n,
        "rate": p,
        "wilson_95": [max(0., center - margin), min(1., center + margin)],
        auc_key: float((ranks[:n].sum() - n*(n+1)/2) / (n*m)),
    }


def acquire_sweep(rng, response, noise):
    return response + noise * complex_normal(rng, response.shape)


def acquire_pulses(rng, response, coherence, count=32):
    """Estimate a transfer function from recorded direct and delayed voltages."""
    numerator = np.zeros_like(response)
    denominator = np.zeros(response.shape)
    for _ in range(count):
        emitted = complex_normal(rng, response.shape)
        direct = emitted + .12 * complex_normal(rng, response.shape)
        delayed_source = coherence * emitted + np.sqrt(1-coherence**2) * complex_normal(rng, response.shape)
        delayed = response * delayed_source + .60 * complex_normal(rng, response.shape)
        numerator += delayed * direct.conjugate()
        denominator += abs(direct)**2
    return numerator / denominator


def run_panel(points, transmission, seed, input_mode, coherence=None):
    """Split nuisance calibration from hidden, independently generated specimens."""
    rng = np.random.default_rng(seed)
    names = ["absorber", "ordinary_echo", "wall_a1", "wall_a0.99", "external_cavity"]
    if coherence is None:
        names += ["wall_a0.95", "wall_a0.85", "detuned_wall"]
    calibration_size, evaluation_size = 384, 384
    null_groups = names[:2]
    noise = .22 * np.sqrt(points / 512)  # Same total sweep integration budget.
    raw = {}
    representative = {}
    trials = {}
    for split, groups, size in (("cal", null_groups, calibration_size), ("eval", names, evaluation_size)):
        acquisitions = []
        for group in groups:
            if group.startswith("wall_a"):
                amplitude = float(group.split("_a")[1])
            else:
                amplitude = float(group in ("external_cavity", "detuned_wall"))
            response, phase, delay, illumination = make_group(rng, points, size, transmission, group, amplitude, input_mode)
            traces = acquire_sweep(rng, response, noise) if coherence is None else acquire_pulses(rng, response, coherence)
            acquisitions.append(traces)
            label = split + "/" + group
            raw[label + "/phase"] = phase
            raw[label + "/round_trip_delay_over_nominal"] = delay
            raw[label + "/receive_mode_amplitude"] = illumination
            representative[label] = traces[:4]
        hide = rng.permutation(len(groups) * size)
        inverse = np.argsort(hide)
        blinded = np.concatenate(acquisitions, axis=0)[hide]
        scores = {
            "complex": score_rows(blinded, transmission)[inverse],
            "power": score_rows(abs(blinded)**2, transmission)[inverse],
        }
        for detector, values in scores.items():
            for group, rows in zip(groups, np.split(values, len(groups)), strict=True):
                trials[split, detector, group] = rows
                raw[f"{split}/{group}/{detector}"] = rows
    panel = {"frequency_points": points, "input_mode": input_mode, "coherence": coherence, "detectors": {}}
    panel["complex_noise_rms_at_each_sweep_point"] = noise if coherence is None else None
    for detector in ("complex", "power"):
        calibration = np.concatenate([trials["cal", detector, group] for group in null_groups])
        threshold = float(np.quantile(calibration, .95, method="higher"))
        ordinary = np.concatenate([trials["eval", detector, group] for group in null_groups])
        panel["detectors"][detector] = {
            "threshold": threshold,
            "target_null_rate_from_calibration": .05,
            "groups": {group: summarize(trials["eval", detector, group], ordinary, threshold) for group in names},
        }
    return panel, raw, representative


def write_result(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results"))
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    physical = resonant_exterior()
    if args.smoke:
        phase = np.array([.037, 1.9])
        count = 128
        gamma = physical["transmission"]
        y = np.exp(1j * (2*np.pi*np.arange(count)/count + phase[:, None]))
        q = np.sqrt(1 - gamma)
        expected = (q - y) / (1 - q*y)
        np.testing.assert_allclose(bounced_response(count, gamma, np.ones(2), phase), expected, atol=2e-12)
        np.testing.assert_allclose(feedback_response(count, gamma, np.ones(2), phase, np.ones(2)), expected, atol=2e-12)
        print(json.dumps(physical, indent=2))
        return
    args.output.mkdir(parents=True, exist_ok=False)
    print(f"results path {args.output.resolve()}", flush=True)
    print(f"radial calibration {physical['fwhm_hz_at_reference_ghz']:.0f} Hz at 10 GHz", flush=True)
    write_result(args.output / "radial.json", physical)
    settings = [
        ("sweep_128", 128, "w54_with_jitter", None),
        ("sweep_512", 512, "w54_with_jitter", None),
        ("sweep_2048", 2048, "w54_with_jitter", None),
        ("single_512", 512, "single_beam", None),
        ("conjugate_512", 512, "conjugate_with_jitter", None),
        ("pulse_coherence_100", 512, "w54_with_jitter", 1.),
        ("pulse_coherence_050", 512, "w54_with_jitter", .5),
        ("pulse_coherence_010", 512, "w54_with_jitter", .1),
        ("pulse_coherence_000", 512, "w54_with_jitter", 0.),
    ]
    report = {
        "schema": "109-horizon-reflectometry-v1",
        "host": socket.gethostname(),
        "architecture": platform.machine(),
        "backend": "CPU SciPy DOP853 and NumPy FFT",
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "seed": SEED,
        "control_design": {
            "matched_exterior_cavity": "a separate calibrated external feedback circuit with the same transfer",
            "detuned_wall": "unknown round-trip delay uniform in 0.85–1.15 of nominal, no delay optimization",
            "ordinary_echo": "two weaker off-grid delayed paths with additional quadratic phase",
            "pulse_operator": "synthetic matched direct and delayed voltages, 32 pulses per trace",
        },
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "radial": physical,
        "panels": {},
    }
    for key, points, mode, coherence in settings:
        seed = SEED + points + (5000 if coherence is not None else 0)
        panel, raw, examples = run_panel(points, physical["transmission"], seed, mode, coherence)
        panel["seed"] = seed
        report["panels"][key] = panel
        np.savez_compressed(args.output / f"{key}.npz", **raw, **{f"{k}/example_trace": v for k, v in examples.items()})
        iq = panel["detectors"]["complex"]["groups"]
        pw = panel["detectors"]["power"]["groups"]
        print(f"{key}: lossless recall IQ {iq['wall_a1']['rate']:.3f}, power {pw['wall_a1']['rate']:.3f}; ordinary echoes flagged {iq['ordinary_echo']['rate']:.3f}", flush=True)
        write_result(args.output / "summary.json", report)
    files = sorted(p for p in args.output.iterdir() if p.is_file())
    digest = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files)
    (args.output / "SHA256SUMS").write_text(digest)
    print("complete", flush=True)


if __name__ == "__main__":
    main()
