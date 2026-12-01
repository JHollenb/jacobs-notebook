# Recovering a flow-direction phase pattern from real LIGO–Virgo noise

## Summary

Wave-like dark matter, such as an axion field, that flows past a pair of separated detectors gives each pair a cross-spectrum phase proportional to the projection of the flow velocity on the baseline. Reversing the flow flips the sign of that phase and leaves every single-detector power spectrum unchanged. We tested whether such a sign can be read out against real interferometer noise. A common synthetic narrowband signal with detector-dependent phase offsets was added to 32 s of public strain from LIGO Hanford (H1), LIGO Livingston (L1) and Virgo (V1) around GW200129_065458. Two trials used the same injected power and opposite phase patterns. In both trials the H1–L1 baseline in the first 16 s chose the correct pattern, and that choice predicted the two withheld Virgo baseline phases in the last 16 s to within 10.5°. The detector strain is real and the signal is a **synthetic injection**. This is a test of the phase readout in real instrumental noise; it is not a dark-matter search, and the band used (730–749 Hz) has no physical connection to an axion mass.

## Question

Given three synchronized detectors and two hypotheses that differ only in the sign of the inter-detector phase pattern (equal power in every detector under both), can one baseline fitted on part of the data choose the correct sign, and does that choice predict the phases on the other baselines in data it has not seen?

## Setup

**Physics motivation.** A non-relativistic wave of mass $m_a$ and velocity $\mathbf v$ has spatial phase $m_a\mathbf v\cdot\mathbf x/\hbar$. Across a baseline $\mathbf b$ between two detectors, the cross-spectrum $\langle X_i\overline{X_j}\rangle$ therefore carries phase $m_a\mathbf v\cdot\mathbf b/\hbar$. Flows $\mathbf v$ and $-\mathbf v$ of equal speed give identical power at each detector and opposite cross-spectrum phase [Foster et al. 2021]. A single power spectrum cannot tell them apart; a calibrated baseline phase can.

**Data.** GWOSC event-release files for GW200129_065458 (GWTC-3 confident catalog) from H1, L1 and V1. All three start at GPS 1264316101, last 32 s and are sampled at 4096 Hz. The SHA-256 of each file is recorded in the result JSON.

**Model.** Split each stream into 32 one-second windows and take the real FFT of each. Keep bins 730–749 Hz (20 bins). Normalize each detector's bins by the square root of the median bin power over the 32 windows, so the noise has unit median power per bin. Draw one complex Gaussian signal $s_{w,f}$ (window $w$, bin $f$, unit variance, seed 18), common to all detectors. For sign $\sigma\in\{+1,-1\}$ the observed coefficient at detector $k$ is

$$
X_{k,w,f}=n_{k,w,f}+A\,e^{i\sigma\phi_k}\,s_{w,f},\qquad A=1.5,\quad(\phi_{\rm H1},\phi_{\rm L1},\phi_{\rm V1})=(0,\,0.7,\,-1.1)\ \text{rad},
$$

where $n_{k,w,f}$ is the normalized real strain. The offsets $\phi_k$ were fixed in advance and are synthetic; they do not come from detector geometry. Both signs give the same injected power at every detector.

## Method

1. **Fit.** On windows 0–15, compute the H1–L1 cross-spectrum $C_{\rm HL}=\operatorname{mean}_{w,f}X_{{\rm H1}}\overline{X_{{\rm L1}}}$. For each candidate sign $\sigma'$, the residual is $\arg\bigl(C_{\rm HL}\,e^{-i\sigma'(\phi_{\rm H1}-\phi_{\rm L1})}\bigr)$. Choose the $\sigma'$ with the smaller absolute residual.
2. **Held-out check.** On windows 16–31, compute the H1–V1 and L1–V1 cross-spectra and report their phase minus the phase predicted by the chosen sign.

## Results

From `results/gwosc-phase-replay-results.json`. Status of every row: **synthetic injection** into real public strain.

| Injected sign | Recovered sign | H1–V1 held-out residual | L1–V1 held-out residual |
| --- | --- | ---: | ---: |
| $+1$ | $+1$ | $-9.84°$ | $-4.25°$ |
| $-1$ | $-1$ | $+4.65°$ | $+10.41°$ |

For scale, the two hypotheses predict H1–V1 phases that differ by $2\times1.1=2.2$ rad (126°) and L1–V1 phases that differ by $2\times1.8=3.6$ rad (154° the short way round), so residuals of about 10° separate them cleanly.

## What it does and doesn't show

- **Shows.** With a signal 1.5 times the median noise amplitude per bin, a phase-sign choice made on one baseline and half the data transfers to two other baselines and to the other half of the data, in real non-Gaussian interferometer noise.
- **Does not show detection sensitivity or a false-alarm rate.** This is one 32 s segment, one noise normalization, one injection amplitude and one random seed. Sensitivity would need a scan over amplitudes and many independent segments.
- **Normalization uses the full clip.** The per-bin noise scale is taken from all 32 windows, including the held-out half. The sign choice itself uses only windows 0–15 and only the H1–L1 baseline.
- **Not a dark-matter measurement.** The gravitational-wave detectors are not axion-sensitive, the 730–749 Hz band and the phase offsets are arbitrary, and the injected signal is identical across detectors apart from a fixed phase, with no Earth-rotation dependence. A directional axion search needs at least two simultaneous, phase-calibrated, axion-sensitive receivers that record the complex signal or the pairwise cross-spectrum, and a flow fit that predicts a held-out baseline as Earth rotates. The source audit found no public axion-detector release with separate simultaneous phase-calibrated channels.

## Reproduce

```bash
pip install numpy h5py requests
python3 src/gwosc_phase_replay.py > gwosc-phase-replay-results.json
```

The script downloads the three 32 s GWOSC files (via the GWOSC event API for GW200129_065458, GWTC-3-confident, v1), checks their length and GPS start, and prints the result JSON. It needs network access. Not re-run for this note; the result file above is the original output, and the recorded SHA-256 hashes identify the input files.

## References

1. J. W. Foster, Y. Kahn, R. Nguyen, N. L. Rodd, B. R. Safdi, "Dark matter interferometry," Phys. Rev. D 103, 076018 (2021), arXiv:2009.14201.
2. LIGO Scientific, Virgo and KAGRA Collaborations, "GWTC-3: Compact binary coalescences observed by LIGO and Virgo during the second part of the third observing run," Phys. Rev. X 13, 041039 (2023), arXiv:2111.03606.
3. LIGO Scientific, Virgo and KAGRA Collaborations, "Open data from the third observing run of LIGO, Virgo, KAGRA and GEO," Astrophys. J. Suppl. 267, 29 (2023), arXiv:2302.03676. Data: Gravitational Wave Open Science Center (GWOSC), event GW200129_065458.
