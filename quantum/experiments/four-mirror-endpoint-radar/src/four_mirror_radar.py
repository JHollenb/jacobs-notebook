"""Simulate coherent round-trip ranging with a four-mirror phase read and a loopback."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np


PERIOD = 109
MIRROR_TICKS = (14, 41, 68, 95)
QUADRATURE_TICKS = (0, 27, 54, 81)


def phase_design(ticks):
    angle = 2 * np.pi * (np.asarray(ticks) % PERIOD) / PERIOD
    return np.column_stack((np.ones(len(angle)), np.cos(angle), np.sin(angle)))


def phase_record(amplitudes, ticks, offset, noise, rng):
    design = phase_design(ticks)
    coordinates = np.stack((np.broadcast_to(offset, amplitudes.shape), amplitudes.real, amplitudes.imag))
    record = design @ coordinates
    if noise:
        record = record + noise * rng.standard_normal(record.shape)
    return record


def coherence(record, decoder):
    _, real, imag = decoder @ record
    return real + 1j * imag


def measure(frequencies, delays, weights, port_delay, decoder, noise, rng):
    # The loopback shares the electronics. The signal path adds the round trip.
    gain = (.94 + .07 * np.cos(2 * np.pi * frequencies)) * np.exp(1j * (.37 + .13 * np.sin(2 * np.pi * frequencies)))
    port = gain * np.exp(-2j * np.pi * frequencies * port_delay)
    response = np.exp(-2j * np.pi * np.outer(frequencies, delays)) @ weights
    loop_raw = phase_record(port, MIRROR_TICKS, .31 + .04 * frequencies, noise, rng)
    echo_raw = phase_record(port * response, MIRROR_TICKS, .23 - .03 * frequencies, noise, rng)
    loop, echo = coherence(loop_raw, decoder), coherence(echo_raw, decoder)
    return {
        "loop": loop, "echo": echo, "corrected": echo / loop,
        "true_loop": port, "true_echo": port * response,
    }


def resolve_frame_pair(coarse, shifted, tick):
    """Recover both exact delay digits in the declared range 0 through 217."""
    shift = tick / PERIOD**2
    wrap = np.exp(-2j * np.pi * shift * PERIOD)
    matrix = np.array([[1, 1], [1, wrap]], dtype=complex)
    first = np.fft.ifft(coarse)
    second = np.fft.ifft(shifted) * np.exp(2j * np.pi * shift * np.arange(PERIOD))
    coefficients = np.linalg.solve(matrix, np.stack((first, second))).ravel()
    return coefficients, float(np.linalg.cond(matrix))


def delay_peaks(coefficients, count):
    return sorted(np.argsort(abs(coefficients))[-count:].tolist())


def mirror_phase_audit(archive, decoder):
    rows = []
    rng = np.random.default_rng(0)
    ticks = (*QUADRATURE_TICKS, 109)
    mirrors = [(-tick) % PERIOD for tick in ticks]
    for entry in archive["rows"]:
        arms = entry["arms"]
        c, exchanged = (
            complex(*arms[name]["logical_coherence"])
            for name in ("opposite_orders_on_two_coherent_rails", "opposite_orders_swapped")
        )
        values = np.array([c, exchanged])
        recorded = phase_record(values, MIRROR_TICKS, .31, 0., rng)
        recovery = coherence(recorded, decoder)
        difference = recorded[:, 0] - recorded[:, 1]
        expected = 2 * phase_design(MIRROR_TICKS)[:, 2] * c.imag
        np.testing.assert_allclose(difference, expected, atol=5e-15, rtol=0)
        delta = np.array([0, (c - exchanged).real, (c - exchanged).imag])
        rows.append({
            "opening": entry["opening"], "source_grid": entry["source_grid"], "receiver_grid": entry["grid"],
            "four_mirrored_reads_forward_minus_reverse": difference.tolist(),
            "complex_recovery_absolute_error": float(np.max(abs(recovery - values))),
            "tick_mirrors": [
                {"tick": tick, "mirror": mirror,
                 "contrast": float(phase_design([tick])[0] @ delta),
                 "mirror_contrast": float(phase_design([mirror])[0] @ delta)}
                for tick, mirror in zip(ticks, mirrors, strict=True)
            ],
        })
    return rows


def port_twins(decoder):
    frequencies = np.arange(PERIOD) / PERIOD
    rng = np.random.default_rng(0)
    pairs = [(27, 13), (33, 7)]
    twins = [measure(frequencies, [delay], [.71+.19j], port, decoder, 0., rng) for delay, port in pairs]
    errors = [float(abs(first - second).max()) for first, second in (
        (twins[0]["true_echo"], twins[1]["true_echo"]),
        (twins[0]["echo"], twins[1]["echo"]),
    )]
    peaks = [delay_peaks(np.fft.ifft(row["corrected"]), 1)[0] for row in twins]
    np.testing.assert_array_equal(peaks, [27, 33])
    return {
        "truth_round_trip_and_port_delays": pairs, "equal_total_delay_echo_errors": errors,
        "recovered_round_trip_delays": peaks,
    }


def two_echoes(decoder, repetitions):
    rng = np.random.default_rng(109)
    base = np.arange(PERIOD) / PERIOD
    rows = []
    for index in range(repetitions + 1):
        fixed = index == 0
        residue = 27 if fixed else int(rng.integers(1, PERIOD))
        delays = [residue, residue + PERIOD]
        phase = np.array([.37, -1.11]) if fixed else rng.uniform(-np.pi, np.pi, 2)
        size = np.array([.72, .38]) if fixed else rng.uniform(.32, .72, 2)
        weights = size * np.exp(1j * phase)
        port = 7 if fixed else int(rng.integers(4, 17))
        noise = 0. if fixed else .02
        coarse = measure(base, delays, weights, port, decoder, noise, rng)
        coarse_spectrum = np.fft.ifft(coarse["corrected"])
        truth = np.zeros(2 * PERIOD, complex)
        truth[delays] = weights
        panel = []
        for tick in (1, 54, -54):
            shifted = measure(base + tick / PERIOD**2, delays, weights, port, decoder, noise, rng)
            coefficients, condition = resolve_frame_pair(coarse["corrected"], shifted["corrected"], tick)
            panel.append({
                "companion_tick": tick, "condition_number": condition,
                "recovered_delays": delay_peaks(coefficients, 2),
                "echo_amplitude_max_error": float(abs(coefficients[delays] - weights).max()),
                "whole_delay_vector_relative_error": float(np.linalg.norm(coefficients - truth) / np.linalg.norm(truth)),
            })
        rows.append({"one_quadrature_noise_std": noise, "port_delay": port,
                     "true_delays": delays, "first_frame_peak": delay_peaks(coarse_spectrum, 1)[0],
                     "true_echo_amplitudes": [[float(w.real), float(w.imag)] for w in weights],
                     "companion_reads": panel})
    return rows


def run(archive):
    design = phase_design(MIRROR_TICKS)
    decoder = np.linalg.pinv(design)
    return {
        "scope": "Simulated coherent ranging on a declared 218-sample delay window with one common electronic response. "
                 "The separate BTZ replay audits the four phase mirrors on archived quantum receiver outputs.",
        "phase_coordinates": {
            "mirror_ticks": MIRROR_TICKS, "quadrature_ticks": QUADRATURE_TICKS,
            "conjugate_tick_pairs": [[14, 95], [41, 68]],
            "coordinate_signs_I_Q": np.sign(design[:, 1:]).astype(int).tolist(),
            "design_rank": int(np.linalg.matrix_rank(design)),
            "design_condition_number": float(np.linalg.cond(design)),
        },
        "port_delay_twins": port_twins(decoder),
        "two_echo_round_trip_cases": two_echoes(decoder, 64),
        "btz_phase_mirror_replay": mirror_phase_audit(archive, decoder),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("btz_bank", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source = args.btz_bank.read_bytes()
    report = run(json.loads(source))
    report["input_sha256"] = sha256(source).hexdigest()
    report["source_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    with args.output.open("x") as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write("\n")
