"""Blind coherent readout of a phase-tagged endpoint in a numerical bench."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np


COUPLING_POWER = 0.019168
RETENTION = np.sqrt(1 - COUPLING_POWER)
DELAYS = np.arange(12, 25)
SAMPLES = 80
SHOTS_PER_SPLIT = 24
TRIALS = 128
NOISE_LEVELS = (0.015, 0.04, 0.10)
SEED = 109_241_204


def challenge(rng):
    """Balance signs independently in the fitting and validation intervals."""
    signs = np.repeat([-1, 1], SHOTS_PER_SPLIT // 2)
    return np.r_[rng.permutation(signs), rng.permutation(signs)]


def endpoint_response(delay, reflectivity):
    response = np.zeros((len(reflectivity), SAMPLES), dtype=complex)
    response[:, 0] = RETENTION
    multiplier = np.ones(len(reflectivity), dtype=complex)
    for sample in range(delay, SAMPLES, delay):
        response[:, sample] = -COUPLING_POWER * reflectivity * multiplier
        multiplier *= RETENTION * reflectivity
    return response


def local_relay_response(delay, reflectivity):
    """Realize the same boundary map with a coupler and a delayed feedback state."""
    response = np.zeros((len(reflectivity), SAMPLES), dtype=complex)
    outgoing = np.zeros_like(response)
    coupling = np.sqrt(COUPLING_POWER)
    response[:, 0] = RETENTION
    outgoing[:, 0] = coupling
    for sample in range(delay, SAMPLES):
        incoming = reflectivity * outgoing[:, sample - delay]
        response[:, sample] = -coupling * incoming
        outgoing[:, sample] = RETENTION * incoming
    return response


def observed_trace(response, gain, clutter, noise):
    return gain[:, None] * (response + clutter) + noise


def demodulate(traces, signs):
    return np.einsum('i,ij->j', signs, traces) / len(signs)


def aligned_amplitude(measured, reference):
    return float(np.real(measured * np.conj(reference) / abs(reference))) if reference else 0.0


def read_blind(traces, signs):
    """Fit delay and complex first return, then score even/odd echoes on fresh shots."""
    train = demodulate(traces[:SHOTS_PER_SPLIT], signs[:SHOTS_PER_SPLIT])
    held = demodulate(traces[SHOTS_PER_SPLIT:], signs[SHOTS_PER_SPLIT:])
    lag = int(DELAYS[np.argmax(np.abs(train[DELAYS]))])
    first_fit = train[lag]
    predicted_third = (RETENTION / COUPLING_POWER) ** 2 * first_fit ** 3
    return {
        'estimated_delay': lag,
        'fitted_first_abs': float(abs(first_fit)),
        'held_first_aligned': aligned_amplitude(held[lag], first_fit),
        'held_second_abs': float(abs(held[2 * lag])),
        'predicted_third_abs': float(abs(predicted_third)),
        'held_third_aligned': aligned_amplitude(held[3 * lag], predicted_third),
    }


def perturbations(rng, rms):
    shots = 2 * SHOTS_PER_SPLIT
    gain = (1 + rng.normal(0, 0.005, shots)) * np.exp(1j * rng.normal(0, np.pi / 180, shots))
    clutter = np.zeros(SAMPLES, dtype=complex)
    clutter_lags = rng.choice(np.arange(6, 78), size=4, replace=False)
    clutter[clutter_lags] = rng.uniform(0.01, 0.04, 4) * np.exp(1j * rng.uniform(-np.pi, np.pi, 4))
    shape = (shots, SAMPLES)
    noise = rms / np.sqrt(2) * (rng.standard_normal(shape) + 1j * rng.standard_normal(shape))
    return gain, clutter, noise


def one_trial(rng, rms, trial):
    delay = int(rng.choice(DELAYS))
    phase = np.exp(1j * rng.uniform(-np.pi, np.pi))
    signs = challenge(rng)
    replay_signs = np.r_[rng.permutation(signs[:SHOTS_PER_SPLIT]), rng.permutation(signs[SHOTS_PER_SPLIT:])]
    endpoint = endpoint_response(delay, signs * phase)
    fixed = endpoint_response(delay, np.full(len(signs), phase))
    # An ordinary pickup carries the correct code at the same candidate first lag.
    # Its first echo therefore matches the endpoint without any tagged recirculation.
    pickup = fixed.copy()
    pickup[:, delay] = endpoint[:, delay]
    relay = local_relay_response(delay, signs * phase)
    gain, clutter, noise = perturbations(rng, rms)
    connected_trace = observed_trace(endpoint, gain, clutter, noise)
    cases = {
        'connected': (connected_trace, signs),
        'fixed_local_loop': (observed_trace(fixed, gain, clutter, noise), signs),
        'mismatched_code': (connected_trace, replay_signs),
        'first_echo_pickup': (observed_trace(pickup, gain, clutter, noise), signs),
        'live_ordinary_relay': (observed_trace(relay, gain, clutter, noise), signs),
    }
    rows = [
        {'noise_rms': rms, 'trial': trial, 'case': case, 'true_delay': delay, **read_blind(*cases[case])}
        for case in rng.permutation(list(cases))
    ]
    unit_delay = np.exp(-2j * np.pi * np.arange(512) * delay / 512)
    power = [abs((RETENTION - state * phase * unit_delay) / (1 - RETENTION * state * phase * unit_delay)) ** 2
             for state in (-1, 1)]
    checks = {
        'reflection_power_difference': float(np.max(np.abs(power[0] - power[1]))),
        'live_relay_complex_difference': float(np.max(np.abs(endpoint - relay))),
    }
    return rows, checks


def auc(positive, negative):
    delta = np.subtract.outer(positive, negative)
    return float(np.mean(delta > 0) + 0.5 * np.mean(delta == 0))


def summary(rows):
    output = {}
    for rms in NOISE_LEVELS:
        cases = {}
        metrics = {}
        for case in sorted({row['case'] for row in rows}):
            subset = sorted((row for row in rows if row['noise_rms'] == rms and row['case'] == case),
                            key=lambda row: row['trial'])
            metrics[case] = {key: [row[key] for row in subset] for key in
                             ('held_first_aligned', 'held_second_abs', 'held_third_aligned')}
            cases[case] = {
                'correct_delays': sum(row['true_delay'] == row['estimated_delay'] for row in subset),
                **{f'{key}_median': float(np.median(values)) for key, values in metrics[case].items()},
            }
        comparisons = {}
        for case, values in metrics.items():
            if case != 'connected':
                comparisons[case] = {
                    key: auc(metrics['connected'][key], values[key])
                    for key in ('held_first_aligned', 'held_third_aligned')
                }
        output[str(rms)] = {'cases': cases, 'connected_vs_control_auc': comparisons}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='new directory for trial scores and summary')
    args = parser.parse_args()
    rng = np.random.default_rng(SEED)
    rows = []
    diagnostics = []
    for rms in NOISE_LEVELS:
        for trial in range(TRIALS):
            batch, checks = one_trial(rng, rms, trial)
            rows.extend(batch)
            diagnostics.append(checks)
    maximum = {key: max(row[key] for row in diagnostics) for key in diagnostics[0]}
    result = {
        'seed': SEED,
        'trials_per_case_and_noise': TRIALS,
        'candidate_delays_samples': DELAYS.tolist(),
        'shots_per_split': SHOTS_PER_SPLIT,
        'single_pass_coupling_power': COUPLING_POWER,
        'mechanics_status': 'pass' if max(maximum.values()) < 1e-12 else 'check-failed',
        'instrument_status': 'exercised in simulation',
        'trend_status': 'see dose-specific values',
        'terminal_status': 'not evaluated',
        'maximum_diagnostics': maximum,
        'by_complex_impulse_noise_rms': summary(rows),
    }
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / 'trial-scores.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.output / 'summary.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
