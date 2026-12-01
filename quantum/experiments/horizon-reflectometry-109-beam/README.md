# Horizon reflectometry with a 109-beam ring

*Experiment dated 2026-11-24. All detection numbers come from simulations. No hardware or astronomical measurement was made.*

## Summary

We compare two objects with the same non-rotating Schwarzschild exterior for a spin-1 (electromagnetic) wave: one with an absorbing horizon, and one with a lossless reflecting wall just outside where the horizon would be. At the operating point, one pass through the angular-momentum barrier transmits 1.9168% of the incident power, so the wall changes the reflected power by only 0.01917 of the incident power. Near a cavity resonance, though, it changes the complex reflected amplitude by 1.9904 times the incident amplitude. In a blinded simulation with 512 frequency samples, a phase-sensitive (complex) detector flagged 384/384 lossless-wall cases while a power-spectrum detector flagged 0/384. A second test predicts the phase in one angular mode from the wall position inferred from another mode. It passed 640/640 shared-wall pairs and 44/640 shuffled pairs at the lowest noise. An exterior feedback network tuned to the same transfer reproduces both responses, so the simulation detects repeated feedback but cannot locate the reflector.

## Question

Can a wave measurement that keeps phase distinguish an absorbing horizon from a near-horizon reflecting surface when the reflected power barely changes? And can one angular mode predict a second mode's response, so that the test checks one common surface rather than an arbitrary echo?

## Setup

**Ring and modes.** A ring of 109 equally spaced source directions at angles $\theta_j=2\pi j/109$ drives beam $j$ with phase $54\,\theta_j$ (the "winding-54" source). Summing the beams cancels every azimuthal order $m$ except $m\equiv54\pmod{109}$; the two lowest surviving orders are $m=+54$ and $m=-55$. They look identical on the original ring because they differ by 109. The number 109 is a design choice for the ring; the black-hole equations have no special dependence on it.

**Radial model.** The spin-1 Regge–Wheeler problem on Schwarzschild with horizon radius $r_h$ at angular order $\ell=54$ and dimensionless frequency $\omega r_h/c=20.7345$. Let $\Gamma$ be the one-pass power transmission through the barrier, $a$ the amplitude reflectivity of the wall, and $\theta$ the round-trip phase. After removing a common phase, the reflected amplitude is

$$
S=\frac{q-z}{1-qz},\qquad q=\sqrt{1-\Gamma},\qquad z=a\,e^{i\theta}.
$$

An absorber has $a=0$ and $S=q$; a lossless wall at resonance has $z=1$ and $S=-1$. The wall sits at tortoise coordinate $r_*=-15.97\,r_h$, which is $4.26\times10^{-8}\,r_h$ above the would-be horizon. Frequencies are scaled so that the operating point is 10 GHz.

**Comparison groups.** Absorber; lossless wall ($a=1$); partial walls with $a=0.99,0.95,0.85$; a detuned wall with unknown round-trip delay uniform in 0.85–1.15 of nominal; "ordinary echo" controls (two weaker off-grid delayed paths with extra quadratic phase); and a matched exterior cavity (a separate external feedback circuit with the same transfer as the wall). The simulated instrument has 1° RMS phase error per beam, an unknown resonance position within the sweep, smooth gain drift and complex measurement noise.

## Method

1. **Radial calibration.** Solve the $\ell=54$ radial problem for $\Gamma$, the resonance width and the free spectral range. Cross-check by direct integration outward from a Dirichlet wall against the composed scattering response.
2. **Single-channel blind sweep.** Drive the winding-54 source and read the $m=+54$ channel. Each configuration has separate calibration and held-out sets. The complex score searches the unknown round-trip phase and removes the first two returned harmonics; the power score uses the power spectrum after removing its smooth level. Thresholds are calibrated to a nominal 5% false-alarm rate on an equal mixture of absorbers and ordinary echoes. All sweeps use the same total integration budget, so per-sample noise rises with the number of samples (complex noise RMS 0.11, 0.22, 0.44 for 128, 512, 2048 samples).
3. **Variants at 512 samples.** A single emitter at the same summed source power; the conjugate winding read in the same $m=+54$ channel; and a synthetic pulse model with 32 direct-plus-delayed pulse pairs per trace at shared field coherence 1.0, 0.5, 0.1 and 0 (coherence = correlation between the direct and delayed complex fields).
4. **Two-band test.** Rotate the receive ring by half a sample step, $\pi/109$ rad, and remove the common phase of $m=+54$. The $m=-55$ mode then flips sign relative to $m=+54$, so the two readings give $A+B$ and $A-B$ and separate the modes. Calibrate band 1 ($\ell=54$, $m=+54$, 10 GHz) and band 2 ($\ell=55$, $m=-55$, 10.1856 GHz) to the same one-pass transmission. Estimate the wall displacement from band 1's phase (prior: one band-1 phase cycle) and predict band 2's phase without refitting. The control shuffles band-2 traces within each split, which preserves both single-band trace sets and breaks only the pairing.
5. **Real-noise instrument check.** Inject a synthetic direct pulse plus a copy delayed by 2.62144 ms at 1% power into two background windows of a public CHIME voltage recording of FRB 20181231C, and rank the injected lag among 1,801 searched lags for a coherent (phase) score and a power-profile score.

## Results

Status labels: **simulation** = numerical output of the model in this directory; **exact** = algebraic identity checked numerically to rounding; **measured** = computed on real recorded data.

**Radial calibration** ([radial.json](results/radial.json)).

| Quantity | Value | Status |
| --- | ---: | --- |
| One-pass power transmission $\Gamma$ | 0.019168 | simulation |
| Peak change in complex reflected amplitude | 1.99037 | simulation |
| Peak change in reflected power | 0.019168 | simulation |
| Max complex error, Dirichlet integration vs composed response | $4.98\times10^{-9}$ | simulation |
| Resonance FWHM at 10 GHz reference | 219.0 kHz | simulation |
| Local free spectral range at 10 GHz | 71.10 MHz | simulation |

**Single-channel blind sweep**, held-out cases above threshold out of 384 ([single-channel-summary.json](results/single-channel-summary.json)). All entries are **simulation**.

| Frequency samples | Lossless wall, complex | Lossless wall, power | Ordinary echoes flagged, complex | Wall $a=0.99$, complex | Matched exterior cavity, complex |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 128 | 293 | 0 | 32 | 118 | 299 |
| 512 | 384 | 0 | 30 | 192 | 384 |
| 2,048 | 384 | 0 | 49 | 271 | 384 |

Walls with $a=0.95$ and $a=0.85$ were flagged 0/384 by the complex detector at every sample count.

**Variants at 512 samples**, lossless wall, complex detector, out of 384 (**simulation**): single emitter 26; conjugate winding 19; pulse pairs at coherence 1.0: 384, 0.5: 384, 0.1: 16, 0: 7. At coherence 0.5 the matched exterior cavity was also flagged 384/384 and ordinary echoes 40/384.

**Two-band test**, out of 640 held-out pairs ([two-band-summary.json](results/two-band-summary.json)).

| Complex noise RMS | Shared wall passed | Shuffled (unrelated) pairs passed | Status |
| ---: | ---: | ---: | --- |
| 0.22 | 640 | 44 | simulation |
| 0.44 | 640 | 36 | simulation |
| 0.88 | 563 | 38 | simulation |

The two-mode receiver reconstruction error is $6.92\times10^{-15}$ (**exact** identity, checked numerically). A jointly matched exterior cavity agrees with the wall response to $3.80\times10^{-13}$ in voltage before noise (**simulation**). The figure shows the modeled phase across one resonance (left) and the distribution of band-2 phase-prediction errors at noise 0.22 (right); the dashed cutoff is the calibrated threshold, 0.1804 rad (10.3°).

![Reflected phase near resonance, and band-2 prediction error for shared-wall and shuffled pairs](results/phase-test.png)

**CHIME injection check** ([chime-injection-check.json](results/chime-injection-check.json)), rank of the injected 2.62144 ms lag among 1,801 lags in two background windows (101 dual-polarization channels, 400.8–445.7 MHz). Status: **measured** (real noise, synthetic injected signal).

| Injection | Phase score rank | Power score rank |
| --- | ---: | ---: |
| Coherent delayed copy | 1, 1 | 452, 493 |
| Delayed copy with phase scrambled across channels | 793, 300 | 460, 546 |
| Direct pulse only | 629, 862 | 1096, 1136 |

## What it does and doesn't show

- **Shows (simulation):** in this model, a phase-keeping readout separates a lossless near-horizon wall from an absorber where a smooth-level-removed power readout does not, and the separation degrades smoothly with wall loss ($a=0.99$ is partially detected, $a\le0.95$ not at all). One angular mode predicts the other's phase far better than shuffled pairs with identical single-band data.
- **Does not locate the reflector.** A matched exterior feedback circuit is flagged as often as the wall (384/384 at 512 samples), and a jointly tuned exterior network matches both bands to $3.8\times10^{-13}$. The two-band test distinguishes a common reflector from uncorrelated echoes, not a horizon-scale wall from exterior feedback.
- **Power zeros are detector-specific.** The power score removes the smooth power level. An absolutely calibrated power measurement could still look for the 0.019 offset.
- **Pulse model depends on coherence.** The synthetic pulse result collapses from 384/384 to 16/384 when the shared field coherence drops from 0.5 to 0.1. It uses a known delay and bandwidth.
- **CHIME check is an instrument test only.** It injects a synthetic signal into two windows from one recording. It gives no sensitivity estimate for any astronomical source.
- **Astrophysical scale (asserted, arithmetic only).** For a $4.30\times10^6\,M_\odot$ black hole the operating point $\omega r_h/c=20.73$ corresponds to 0.0779 Hz; at 10 GHz the dimensionless frequency would be $2.66\times10^{12}$ (figures from the source record). The source-to-telescope radio transfer was not computed. Rotation and plasma were not modeled.
- **Correction from the source record.** The first two-band run stored its counts correctly, but a reused field in its summary was labelled as an AUROC against "absorber and ordinary echo" when it was computed against the unrelated-cavity comparator. A replay with the same seed renamed the field; its counts and thresholds are identical. Only the replay summary is included here.
- **Blog rounding.** The companion blog post quotes the jointly matched exterior agreement as $3.9\times10^{-13}$; the result file gives $3.803\times10^{-13}$.

## Reproduce

Dependencies: Python 3.10+, NumPy, SciPy (the recorded run used NumPy 2.5.1 and SciPy 1.18.0 on x86_64 CPU). Run from `src/`:

```bash
python run.py --smoke                  # radial calibration + response identity asserts; ~45 s on a laptop CPU (re-run for this write-up, passed)
python run.py --output out-single      # full single-channel sweep; 58.75 s wall, 715 MB peak RSS on the GPU host's CPU (not re-run)
python cross_channel.py --output out-two-band   # two-band test, imports run.py (not re-run)
python archive_check.py FRB20181231C_24366209_beamformed.h5   # needs h5py; CHIME file from the data release in Reference 6 (not re-run)
```

The smoke run's Dirichlet cross-check error was $4.96\times10^{-9}$ against the recorded $4.98\times10^{-9}$. Seeds are fixed in the scripts. Raw per-trial arrays (`.npz`) from the original runs are not included. The figure's plotting script is not on disk.

## Files

- `src/run.py`: radial model, acquisition model and single-channel blind sweep.
- `src/cross_channel.py`: two-band receiver separation and cross-mode prediction.
- `src/archive_check.py`: CHIME real-noise injection check.
- `results/radial.json`, `results/single-channel-summary.json`, `results/two-band-summary.json`, `results/chime-injection-check.json`, `results/phase-test.png`.

## References

1. L. C. B. Crispino, S. R. Dolan, E. S. Oliveira, "Electromagnetic wave scattering by Schwarzschild black holes," Phys. Rev. Lett. 102, 231103 (2009), arXiv:0905.3339.
2. V. Cardoso, E. Franzin, P. Pani, "Is the gravitational-wave ringdown a probe of the event horizon?," Phys. Rev. Lett. 116, 171101 (2016), arXiv:1602.07309.
3. Z. Mark, A. Zimmerman, S. M. Du, Y. Chen, "A recipe for echoes from exotic compact objects," Phys. Rev. D 96, 084002 (2017), arXiv:1706.06155.
4. GRAVITY Collaboration, "Mass distribution in the Galactic Center based on interferometric astrometry of multiple stellar orbits," Astron. Astrophys. 657, L12 (2022), arXiv:2112.07478.
5. Z. Kader et al., "High-time-resolution search for compact objects using fast radio burst gravitational lens interferometry with CHIME/FRB," Phys. Rev. D 106, 043016 (2022), doi:10.1103/PhysRevD.106.043016.
6. CHIME/FRB Collaboration, beamformed voltage data release, doi:10.11570/23.0029.
