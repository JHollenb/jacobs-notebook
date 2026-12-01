"""Check a synthetic coherent echo against real archived CHIME receiver voltages."""

import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.fft import fft, fftfreq, ifft, next_fast_len, rfft, irfft


EVENT = 24366209
ARCHIVE_MD5 = "e0bec2d07c48943ebe297bcecffa621f"
BLOCK = 7000
DIRECT_START = 800
DIRECT_SIZE = 160
ECHO_DELAY = 1024
LAGS = np.arange(200, 2001)


def archive_background(path):
    with path.open("rb") as data:
        digest = hashlib.file_digest(data, "md5").hexdigest()
    if digest != ARCHIVE_MD5:
        raise ValueError(f"Expected the CANFAR archive checksum, got {digest}")

    with h5py.File(path) as file:
        if file.attrs["event_id"] != EVENT:
            raise ValueError("Unexpected CHIME event identifier")
        voltage = file["tiedbeam_baseband"][:]
        freq = file["index_map/freq"]["centre"]
        time0 = file["time0"][:]
        dt = float(file.attrs["delta_time"])
        dm = float(file["tiedbeam_power"].attrs["DM_coherent"])

    finite = np.isfinite(voltage)
    frequency_offset = fftfreq(voltage.shape[-1], d=dt * 1e6)[None, :]
    center = freq[:, None]
    dispersion = dm / 0.000241
    # Apply the intra-channel dispersion correction from the catalog example.
    phase = 2 * np.pi * 1e6 * dispersion * frequency_offset**2 / ((frequency_offset + center) * center**2)
    dedispersed = ifft(fft(np.where(finite, voltage, 0), axis=-1) * np.exp(1j * phase[:, None, :]))
    time = time0["ctime"] - time0["ctime"].min() + time0["ctime_offset"]
    delay = dispersion * (freq**-2 - freq.max()**-2)
    offsets = np.rint((time - delay) / dt).astype(int)
    offsets -= offsets.min()

    # Choose a background interval away from the burst, on the common time grid.
    start = round(0.075 / dt)
    starts = start - offsets
    inside = (starts >= 0) & (starts + 2 * BLOCK <= voltage.shape[-1])
    rows = [i for i in np.flatnonzero(inside) if finite[i, :, starts[i]:starts[i] + 2 * BLOCK].all()]
    background = np.stack([dedispersed[i, :, starts[i]:starts[i] + 2 * BLOCK] for i in rows])
    background -= background.mean(axis=-1, keepdims=True)
    background /= np.sqrt(np.mean(np.abs(background)**2, axis=-1, keepdims=True))
    return dt, freq[rows], background


def phase_score(trace):
    direct = trace[..., DIRECT_START:DIRECT_START + DIRECT_SIZE]
    window = trace[..., DIRECT_START:]
    size = next_fast_len(window.shape[-1] + DIRECT_SIZE - 1)
    cross_spectrum = fft(window, size) * np.conj(fft(direct, size))
    # The selected delays are integer CHIME frames. Their carrier phase is
    # identical for all channels since each center is on the 1/dt grid.
    correlation = ifft(cross_spectrum.sum(axis=(0, 1)))[LAGS]
    return np.abs(correlation)


def power_profile(trace):
    power = np.mean(np.abs(trace)**2, axis=(0, 1))
    reference = power[DIRECT_START:DIRECT_START + DIRECT_SIZE] - 1
    window = power[DIRECT_START:] - 1
    size = next_fast_len(window.size + reference.size - 1)
    return irfft(rfft(window, size) * np.conj(rfft(reference, size)), size)[LAGS]


def summarize(score):
    known = int(np.searchsorted(LAGS, ECHO_DELAY))
    return {
        "peak_lag_frames": int(LAGS[np.argmax(score)]),
        "injected_lag_rank": int(1 + np.count_nonzero(score > score[known])),
        "injected_lag_score_to_median_absolute": float(score[known] / np.median(np.abs(score))),
    }


def check(background, seed):
    rng = np.random.default_rng(seed)
    shape = background.shape[:2] + (DIRECT_SIZE,)
    field = (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)
    time = np.arange(DIRECT_SIZE) - (DIRECT_SIZE - 1) / 2
    field *= np.exp(-0.25 * (time / 30)**2)
    direct = slice(DIRECT_START, DIRECT_START + DIRECT_SIZE)
    delayed = slice(DIRECT_START + ECHO_DELAY, DIRECT_START + ECHO_DELAY + DIRECT_SIZE)
    source_only = background.copy()
    source_only[..., direct] += field
    echo = source_only.copy()
    echo[..., delayed] += 0.1 * np.exp(0.8j) * field
    scrambled = source_only.copy()
    scrambled[..., delayed] += 0.1 * np.exp(1j * rng.uniform(-np.pi, np.pi, (shape[0], 1, 1))) * field
    cases = {"direct_only": source_only, "coherent_echo": echo, "phase_scrambled_echo": scrambled}
    return {
        name: {"phase": summarize(phase_score(trace)), "power": summarize(power_profile(trace))}
        for name, trace in cases.items()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="FRB20181231C_24366209_beamformed.h5 from CANFAR DOI 10.11570/23.0029")
    args = parser.parse_args()
    dt, frequencies_mhz, background = archive_background(args.file)
    carrier_grid = frequencies_mhz * 1e6 * dt
    if not np.allclose(carrier_grid, np.rint(carrier_grid), rtol=0, atol=1e-9):
        raise ValueError("The phase score requires channel centers on the 1/dt lattice")
    report = {
        "event_id": EVENT,
        "archive_md5": ARCHIVE_MD5,
        "noise_channels": len(frequencies_mhz),
        "noise_frequency_range_mhz": [float(frequencies_mhz.min()), float(frequencies_mhz.max())],
        "frame_us": dt * 1e6,
        "searched_lags": len(LAGS),
        "injected_delay_ms": ECHO_DELAY * dt * 1e3,
        "injected_echo_to_direct_power": 0.01,
        "background_blocks": [check(block, 109 + i) for i, block in enumerate(np.split(background, 2, axis=-1))],
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
