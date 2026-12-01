"""Replay the synthetic phase test on three synchronized public strain files."""

import hashlib
import json
from io import BytesIO

import h5py
import numpy as np
import requests


EVENT = "GW200129_065458"
EVENT_URL = f"https://gwosc.org/eventapi/json/GWTC-3-confident/{EVENT}/v1/"
DETECTORS = ("H1", "L1", "V1")
SAMPLE_RATE = 4096
DURATION = 32
FIRST_BIN, END_BIN = 730, 750
FIT_END = 16
SEED = 18
INJECTION_AMPLITUDE = 1.5


def load_strain(record):
    response = requests.get(record["url"], timeout=30)
    if response.status_code == 206:
        response = requests.get(record["url"], params={"replay": "full"}, timeout=30)
    response.raise_for_status()
    with h5py.File(BytesIO(response.content), "r") as file:
        stream = file["strain/Strain"][:]
        start = int(file["meta/GPSstart"][()])
        duration = int(file["meta/Duration"][()])
    if duration != DURATION or stream.shape != (DURATION * SAMPLE_RATE,):
        raise ValueError(f"Unexpected strain shape for {record['detector']}")
    return start, stream, hashlib.sha256(response.content).hexdigest()


def cross_spectrum(records, i, j, windows):
    return np.mean(records[i, windows] * records[j, windows].conj())


def phase_residual(records, i, j, windows, phases, sign):
    predicted_phase = sign * (phases[i] - phases[j])
    return np.angle(cross_spectrum(records, i, j, windows) * np.exp(-1j * predicted_phase))


def main():
    catalog = requests.get(EVENT_URL, timeout=30)
    catalog.raise_for_status()
    event = catalog.json()["events"][f"{EVENT}-v1"]
    records = {
        row["detector"]: row
        for row in event["strain"]
        if (row["duration"], row["sampling_rate"], row["format"])
        == (DURATION, SAMPLE_RATE, "hdf5")
    }
    starts, streams, hashes = zip(*(load_strain(records[name]) for name in DETECTORS))
    if len(set(starts)) != 1:
        raise ValueError("The detector files do not share a GPS start")

    samples = np.stack(streams)
    if not np.isfinite(samples).all():
        raise ValueError("The detector files contain nonfinite strain samples")
    band = np.fft.rfft(samples.reshape(len(DETECTORS), DURATION, SAMPLE_RATE), axis=-1)
    noise = band[:, :, FIRST_BIN:END_BIN]
    noise /= np.sqrt(np.median(np.abs(noise) ** 2, axis=1, keepdims=True))

    rng = np.random.default_rng(SEED)
    shape = (DURATION, END_BIN - FIRST_BIN)
    signal = (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)
    phases = np.array([0.0, 0.7, -1.1])
    fit_windows = slice(0, FIT_END)
    holdout_windows = slice(FIT_END, DURATION)
    outcomes = []
    for injected_sign in (1, -1):
        weights = np.exp(1j * injected_sign * phases[:, None, None])
        observed = noise + INJECTION_AMPLITUDE * weights * signal
        recovered_sign = min(
            (1, -1),
            key=lambda sign: abs(phase_residual(observed, 0, 1, fit_windows, phases, sign)),
        )
        residuals = {
            f"{DETECTORS[i]}-V1": float(
                np.rad2deg(phase_residual(observed, i, 2, holdout_windows, phases, recovered_sign))
            )
            for i in (0, 1)
        }
        outcomes.append(
            {
                "injected_sign": injected_sign,
                "recovered_sign": recovered_sign,
                "held_out_phase_residual_degrees": residuals,
            }
        )

    result = {
        "scope": "Synthetic two-hypothesis phase replay in real detector strain noise",
        "event": EVENT,
        "catalog_api": EVENT_URL,
        "gps_start": starts[0],
        "duration_seconds": DURATION,
        "sample_rate_hz": SAMPLE_RATE,
        "files": {
            name: {"url": records[name]["url"], "sha256": digest}
            for name, digest in zip(DETECTORS, hashes)
        },
        "fft_window_seconds": 1,
        "frequency_bins_hz_inclusive": [FIRST_BIN, END_BIN - 1],
        "fit_baseline": "H1-L1",
        "fit_window_indices": [0, FIT_END - 1],
        "holdout_window_indices": [FIT_END, DURATION - 1],
        "amplitude_in_local_median_fft_noise_units": INJECTION_AMPLITUDE,
        "phase_offsets_radians_for_positive_sign": dict(zip(DETECTORS, phases.tolist())),
        "seed": SEED,
        "outcomes": outcomes,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
