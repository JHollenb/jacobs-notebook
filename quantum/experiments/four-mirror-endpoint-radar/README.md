# Four-mirror endpoint radar

*Experiment dated 2026-11-24. Numerical bench simulation; no hardware.*

## Summary

A probe pulse enters a cavity through a weak coupler (single-pass power coupling $\Gamma=0.019168$, the barrier transmission of the companion [horizon reflectometry](../horizon-reflectometry-109-beam/README.md) experiment) and bounces off a far endpoint whose reflection sign is set shot by shot by a hidden $\pm1$ code. A coherent receiver demodulates with the code, finds the round-trip delay on one half of the shots, and scores the first and third echoes on the other half. At complex noise 0.015 the tagged endpoint recovers the correct delay in 128/128 trials, against 6/128 for an untagged local loop and 46/128 when demodulating with the wrong code. The predicted third echo separates a true recirculating endpoint from a pickup that copies only the first echo (AUC 1.0). It does not separate the endpoint from a live local relay that applies the same tag: that relay reproduces the endpoint's complex response to $1.4\times10^{-17}$, and the held first-echo AUC between them is 0.5006. The readout identifies a delay and a tagged recirculation, not where the recirculation happens.

## Question

Given only a coherent reflection trace, can a phase-tagged far endpoint be told apart from ordinary alternatives: an untagged loop, a wrong code, a pickup that imitates the first echo, and a nearby relay that applies the same tag?

## Setup

**Notation.** $\Gamma=0.019168$ is the single-pass power coupling and $R=\sqrt{1-\Gamma}$ the retained amplitude. A trace has 80 time samples. The unknown round-trip delay $d$ is drawn uniformly from $\{12,\dots,24\}$ samples. The endpoint reflectivity on shot $k$ is $s_k e^{i\phi}$, where $s_k=\pm1$ is the challenge code and $\phi$ is an unknown phase. The impulse response is $R$ at lag 0 and $-\Gamma\,s_ke^{i\phi}(R\,s_ke^{i\phi})^{n-1}$ at lag $nd$.

**Shots.** Each trial has 48 shots split into a fitting half and a held-out half of 24, with the code balanced ($12$ of each sign) independently in each half. Each shot has a gain error ($0.5\%$ amplitude, $1^\circ$ phase RMS), four fixed clutter returns of amplitude 0.01–0.04 at random lags, and complex white noise of RMS $\sigma\in\{0.015,0.04,0.10\}$.

**Cases** (all share the same gain, clutter and noise draws within a trial):

| Case | What it is |
| --- | --- |
| connected | the tagged endpoint, demodulated with the true code |
| fixed local loop | the same delay and phase but with no tag ($s_k=1$) |
| mismatched code | the connected trace, demodulated with a re-permuted code |
| first-echo pickup | untagged loop whose first echo is replaced by the tagged one |
| live ordinary relay | a local coupler plus delayed feedback state with the same tag, built to realize the same boundary map |

## Method

1. Demodulate each half: average the shots weighted by their code sign.
2. On the fitting half, take the delay estimate $\hat d$ as the lag in $\{12,\dots,24\}$ with the largest demodulated magnitude and record the complex first echo $f$.
3. On the held-out half, score the first echo at $\hat d$ projected on the phase of $f$ ("held first, aligned"), and the third echo at $3\hat d$ projected on the phase of the prediction $(R/\Gamma)^2f^3$ ("held third, aligned").
4. Compare each control against the connected case by AUC over 128 trials per noise level.
5. Diagnostics: the maximum difference between the reflected power for $s=+1$ and $s=-1$ over a 512-point frequency grid, and the maximum complex difference between the connected and relay responses.

The phase reads in `four_mirror_radar.py` use four receiver "mirror" ticks $\{14,41,68,95\}$ on a 109-tick phase circle: the design matrix $[1,\cos(2\pi t/109),\sin(2\pi t/109)]$ over those ticks has rank 3, so a pseudo-inverse recovers the offset, I and Q of each complex read. Ticks 14 and 95, and 41 and 68, are conjugate pairs ($t\mapsto109-t$). This file also contains port-delay and two-echo ranging checks and a replay on an archived BTZ receiver bank; that output is not on disk (see Reproduce).

## Results

All entries: **simulation** ([summary.json](results/summary.json)). Seed 109241204, 128 trials per case and noise level.

**Correct delays out of 128.**

| Noise RMS | connected | fixed local loop | mismatched code | first-echo pickup | live ordinary relay |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.015 | 128 | 6 | 46 | 128 | 128 |
| 0.04 | 114 | 8 | 16 | 114 | 114 |
| 0.10 | 36 | 13 | 13 | 36 | 36 |

**AUC of connected vs each control** (held first aligned / held third aligned).

| Noise RMS | fixed local loop | mismatched code | first-echo pickup | live ordinary relay |
| ---: | --- | --- | --- | --- |
| 0.015 | 1.0 / 1.0 | 1.0 / 0.99994 | 0.5 / 1.0 | 0.5006 / 0.5006 |
| 0.04 | 0.9315 / 0.8568 | 0.9319 / 0.8361 | 0.5 / 0.8420 | 0.5012 / 0.5010 |
| 0.10 | 0.5846 / 0.5266 | 0.5263 / 0.5400 | 0.5 / 0.5250 | 0.5001 / 0.5002 |

**Diagnostics.** Maximum reflected-power difference between the two tag states: $6.84\times10^{-14}$. Maximum complex difference, connected vs live relay: $1.39\times10^{-17}$. The summary records `mechanics_status: pass` (both below $10^{-12}$), `instrument_status: exercised in simulation`, and `terminal_status: not evaluated`.

Median held first-echo amplitude for the connected case falls from 0.0190 at $\sigma=0.015$ to 0.0010 at $\sigma=0.10$, which is where delay recovery fails (36/128).

## What it does and doesn't show

- **Shows (simulation):** the tag is invisible to power (the two tag states differ in reflected power by $7\times10^{-14}$) but readable by coherent demodulation. The third-echo prediction from the fitted first echo is a working control against a first-echo imitator.
- **Does not locate the endpoint.** A live local relay with the same tag is numerically identical to the endpoint ($1.4\times10^{-17}$) and every score ties (AUC ≈ 0.5). The readout cannot say whether the recirculation is far away or next to the receiver.
- **Noise ceiling.** At $\sigma=0.10$ all discrimination is near chance.
- **Scope.** A discrete-time impulse model with prescribed gain, clutter and noise. No propagation, dispersion or hardware model. The terminal question (whether such an endpoint exists physically) was not evaluated.
- **Four-mirror replay not on disk.** `four_mirror_radar.py` is included because it defines the four-tick phase read and is named in the source record, but its output file and the BTZ bank it reads were not found in the experiment directory. No number in this README comes from it.

## Reproduce

Dependencies: Python 3.10+, NumPy. From `src/`:

```bash
python run.py out    # < 1 s on a laptop CPU; re-run for this write-up, summary.json and trial-scores.csv byte-identical to the recorded run
```

The per-trial scores (`trial-scores.csv`, 1,920 rows) are written by the same command and are not included here. `python four_mirror_radar.py <btz_bank.json> <output.json>` needs an archived BTZ receiver bank that is not part of this directory; not re-run.

## References

1. J. A. Hanley, B. J. McNeil, "The meaning and use of the area under a receiver operating characteristic (ROC) curve," Radiology 143, 29 (1982), doi:10.1148/radiology.143.1.7063747.
2. Z. Mark, A. Zimmerman, S. M. Du, Y. Chen, "A recipe for echoes from exotic compact objects," Phys. Rev. D 96, 084002 (2017), arXiv:1706.06155.
