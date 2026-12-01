# Longer baselines and the first M87* photon subring

*Experiment dated 2026-11-24. Synthetic sky sampled at real 2017 EHT baseline coordinates; no telescope visibilities are fitted.*

## Summary

We ask whether adding longer interferometer baselines to the 2017 Event Horizon Telescope (EHT) M87* coverage could force a model to include the first lensed photon subring. A ray-traced Kerr image (spin 0.94, inclination 17°) supplies a synthetic sky made of a direct image plus its first subring. A competing family, the two direct images plus 504 compact Gaussian spots and no subring, is fitted to the same visibilities. One shared set of 71 added samples spanning 9 to 25 Gλ separates both synthetic injections from that family: any competing sky that fits the ground data must miss at least one visibility component by 0.100% of total flux for the first emission profile and 0.327% for the second. Single added samples never suffice, and a hypothetical extra station's closure ratios can be matched by compact alternatives to $3.2\times10^{-7}$. The longer full-ground sweep for the second profile hit its time limit and did not finish.

## Question

With a fixed synthetic M87* sky, which added long-baseline visibility samples (if any) separate a sky with a first photon subring from every sky in a broad no-subring family, given the 2017 ground coverage and a stated error budget?

## Setup

**Image model.** Equatorial emission around a Kerr black hole ray-traced with AART [2]: spin $a=0.94$, observer inclination 17°, angular scale 3.8 μas per gravitational radius $M$. Two stationary emissivity profiles with AART shape parameter $\gamma_p=-1.5$ (profile 1) and $-2.0$ (profile 2). Each profile gives a direct image ($n=0$) and a first subring ($n=1$). The subring carries 8.21% (profile 1) and 6.10% (profile 2) of total flux in the target sky. Images are generated at two grid spacings; the refined set (1.5× finer) is used for all results except the single-sample scan.

**Ground coverage.** The $(u,v)$ coordinates and station labels of the April 11, 2017 (day 101) M87* calibrated Stokes I release, low and high bands, 15,505 rows in total [3, 4]. The longest ground baseline is 8.33 Gλ. Only the coordinates are used; every visibility value comes from the synthetic sky.

**Competing family.** Nonnegative unit-flux mixtures of the two direct images and 504 Gaussian spots (FWHM 1 and 4 μas; centers on a polar grid of radii 8–32 μas in steps of 4 and angles every 10°). The spots share one flux budget capped at 30% of total flux (10% in one closure check).

**Error metric.** For a set of samples, the fit error is the largest absolute error in the real or imaginary part of any complex visibility, in units of total flux. The ground error budget is 0.005 per component, unless the ground-only optimum needs more. "Separates" at margin $\epsilon$ means: every member of the competing family that fits the ground data within budget misses some added sample by more than $\epsilon$. The reporting margin is $\epsilon=0.001$ (0.10% of flux).

**Candidate added samples.** A grid of 204 points at lengths 9–25 Gλ and position angles 0–165° in 15° steps (single-sample scan: 504 points to 50 Gλ).

## Method

1. Solve each fit as a linear program (minimax error over the selected samples), adding ground constraints by constraint generation and checking candidate fits against all 15,505 ground coordinates.
2. **Single-sample scan.** For each of 504 candidate points (9–50 Gλ), ask whether one added sample separates profile 1.
3. **Adaptive sets.** Greedily add 12 samples, at length limits 25, 40 and 50 Gλ, for each profile.
4. **Shared witness.** Rank the 204-point grid and take the shortest prefix whose certified lower bound reaches 0.10% for both profiles, using 75 ground constraints chosen by coordinate binning. Dropping ground constraints only enlarges the competing family, so the bound under 75 constraints is a lower bound for the bound under all 15,505.
5. **Full-ground sweep** (`grid_envelope.py`). Re-solve the 204-point grid with all ground constraints for each profile, spot cap (0.3, 0.1) and length limit (25, 40, 50 Gλ), and recheck the error on the samples that carry dual weight.
6. **Closure check.** With one hypothetical extra station at two candidate positions, compute gain-invariant closure ratios $V_{SA}V_{BC}/(V_{SC}V_{BA})$ (which cancel station gains $g_i\bar g_j$) and test whether compact alternatives reproduce them. A positive certificate margin would prove separation; a nonpositive margin leaves the question open unless a matching sky is exhibited.

## Results

Status: **simulation** for every entry (synthetic sky, real coordinates). The separation numbers are certified lower bounds from linear-program duality for this model family, not measurements.

| Quantity | Profile 1 ($\gamma_p=-1.5$) | Profile 2 ($\gamma_p=-2.0$) | Source |
| --- | ---: | ---: | --- |
| Shared 71-sample witness (9–25 Gλ), certified component error | 0.10003% | 0.32712% | [results-common-witness.json](results/results-common-witness.json) |
| Dense 204-point grid to 25 Gλ, 75 ground constraints | 0.2126% | 0.3519% | same |
| 204-point grid, all 15,505 ground constraints | 0.2169% | not completed (time limit) | [case-profile0-compact0.3-limit25.json](results/case-profile0-compact0.3-limit25.json) |

Certified errors for shorter prefixes of the ranking (profile 1 / profile 2): 51 samples 0.0197% / 0.277%; 64: 0.0837% / 0.316%; 68: 0.0893% / 0.324%; 70: 0.0936% / 0.326%; 71: 0.1000% / 0.327%. The full-ground profile 1 value, re-solved on the 99 grid samples that carry dual weight, is 0.21689%.

**Negative results.**

- Single added sample ([results-natural.json](results/results-natural.json)): in all 504 candidates (9–50 Gλ) a competing sky fits the added sample of profile 1 within 0.10% (largest residual 0.086%).
- Adaptive 12-sample sets ([results-joint.json](results/results-joint.json)): for both profiles and all three length limits (25, 40, 50 Gλ), the joint minimax error after each step was 0, so these sets did not separate.
- Closure ratios with an extra station ([results-check.json](results/results-check.json)): at both candidate positions, compact alternatives fitted to six calibrated samples reproduce both closure ratios to within $3.20\times10^{-7}$; every certificate margin is negative (largest $-0.00235$), so closure separation is not shown.

![Candidate grid, 2017 ground anchors, and the shared 71-sample separating set](results/m87-baseline-witness.png)

## What it does and doesn't show

- **Shows (simulation):** for this synthetic sky and this competing family, a specific set of 71 long-baseline samples forces a nonzero miss of at least 0.10% of flux for any no-subring fit consistent with the 2017 ground coverage.
- **Does not show** that the subring is detectable in real data. The sky is fixed and synthetic; orbit tracks, thermal noise, plasma variability and time-dependent station gains are not simulated. A 0.10% component difference is far below the error budget of current calibrated EHT data.
- **Family-dependent.** Separation holds against direct images plus compact Gaussian spots under a flux cap. A richer family (for example, an arbitrary thin ring) could fit better.
- **Second-profile full-ground sweep incomplete.** The longer full-ground grid sweep (`grid_envelope.py`) reached its time limit before completing profile 2; its output file is not on disk. The profile 2 values above come from the 75-constraint relaxation only, which is a valid lower bound.
- **Closure question open.** Negative certificate margins mean the test was inconclusive, not that the alternatives are equivalent.

## Reproduce

Dependencies: Python 3.10+, NumPy, SciPy; image generation also needs `aart==2.1.10`, h5py, matplotlib, imageio and scikit-image. The analysis scripts download the two EHT CSV files at runtime and record their SHA-256 in the outputs. Run from `src/`:

```bash
python generate_images.py aart-images.npz
python generate_images.py aart-images-refined.npz --refinement 1.5
python baseline_design.py aart-images.npz results-natural.json
python joint_design.py aart-images-refined.npz results-joint.json
python anchor_design.py aart-images-refined.npz results-common-witness.json
python grid_envelope.py aart-images-refined.npz results-envelope.json   # hit its time limit on profile 2 in the original run
python check_design.py aart-images-refined.npz results-natural.json results-check.json
```

Not re-run for this write-up; the original runtimes were not recorded. The image files (`.npz`, 1.6 MB and 3.4 MB) are not included and are regenerated by the first two commands. The script that drew the figure is not on disk. `grid_envelope.py` writes one checkpoint per case; the included full-ground profile 1 file is its first checkpoint (profile 1, spot cap 0.3, 25 Gλ), saved before the sweep timed out.

## References

1. Event Horizon Telescope Collaboration, "First M87 Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole," Astrophys. J. Lett. 875, L1 (2019), arXiv:1906.11238.
2. A. Cárdenas-Avendaño, A. Lupsasca, H. Zhu, "Adaptive analytical ray tracing of black hole photon rings," Phys. Rev. D 107, 043030 (2023), arXiv:2211.07469.
3. Event Horizon Telescope Collaboration, "First M87 Event Horizon Telescope Results. III. Data Processing and Calibration," Astrophys. J. Lett. 875, L3 (2019), arXiv:1906.11240.
4. Event Horizon Telescope Collaboration, "First M87 EHT results: calibrated data," data release 2019-D01-01, doi:10.25739/g85n-f134.
5. M. D. Johnson et al., "Universal interferometric signatures of a black hole's photon ring," Sci. Adv. 6, eaaz1310 (2020), arXiv:1907.04329.
