# One photon, two outcomes

*Numerical experiment dated 2026-11-27.*

A finite-bandwidth photon sent toward a nonrotating black hole has a **52.1362%** chance of crossing the horizon and a **47.8638%** chance of returning to the exterior in our near-threshold test. The returning pulse changes shape as well as arrival time. A detector matched to a delay-corrected copy of the original pulse collects **45.3592%** of the incident probability. That leaves **5.23%** of the return outside the matched mode.

[Watch the 12-second replay](results/black-hole-scattering.mp4) · [Original research note](https://github.com/JHollenb/research/blob/main/papers/mathematics-of-hidden-information/schwarzschild-single-photon-detector.md)

![An inward pulse and a reflected pulse separate on either side of the curvature barrier](results/black-hole-scattering.png)

## Open the interactive replay

From the notebook root, serve the experiments directory and [open the viewer](http://127.0.0.1:8000/schwarzschild-photon-scattering/). Choose one of the four archived packets, then play or scrub through the scattering.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory quantum/experiments
```

The black hole illustration sits above the radial profile. The copper side leads toward the horizon and the blue side toward a distant observer. The arrival graph compares the returned pulse with a delay-aligned copy of the input at equal integrated intensity.

## Experiment

**Question.** Near the capture threshold, what fraction of a finite-bandwidth light pulse returns, and how much of that return still matches the incoming pulse shape after correcting for delay?

**Model.** We solve source-free Maxwell on fixed Schwarzschild spacetime. In units with $G=c=M=1$, a mode at angular index $\ell$ and frequency $\omega$ satisfies

$$
\frac{d^2\psi}{dx^2} + [\omega^2 - V_\ell(r)]\psi = 0,
\qquad
V_\ell(r) = \left(1-\frac{2}{r}\right)\frac{\ell(\ell+1)}{r^2},
\qquad
x = r + 2\ln(r/2-1).
$$

The potential peaks at $r=3M$. We solve for the complex reflection and transmission amplitudes $\mathcal R$ and $\mathcal T$ at 433 frequencies. For a Gaussian packet with spectral amplitude $f$, the reflected and horizon probabilities are the integrated squared amplitudes of $f\mathcal R$ and $f\mathcal T$. The matched-mode probability is the squared overlap of the return with the best delay-aligned copy of $f$.

## Results

All values below are **simulation** results for $\ell=8$ from the [archived solver receipt](results/schwarzschild-photon.json). Probabilities are percentages of the incident photon probability.

| Center $\omega M$ | RMS bandwidth $\sigma_\omega M$ | Crosses horizon | Returns | Matches delayed input |
| ---: | ---: | ---: | ---: | ---: |
| 1.4900 | 0.03 | 1.5487% | 98.4513% | 98.3550% |
| 1.6330 | 0.03 | 52.1362% | 47.8638% | 45.3592% |
| 1.6330 | 0.08 | 51.2625% | 48.7375% | 37.1719% |
| 1.7800 | 0.03 | 98.7942% | 1.2058% | 0.9666% |

Widening the near-threshold packet raises the return probability and lowers the probability of matching the original pulse shape. The [original result figure](results/schwarzschild-photon-detector.png) shows the smooth wave capture transition and the interference fringes for the two near-threshold bandwidths. Across the four packets, the 217- and 433-frequency solves agree on horizon probabilities within $1.82\times10^{-10}$. The assumed geometry is fixed and nonrotating, and the input is one photon in a prescribed angular mode.

## Reproduce

Run the archived [radial solver](src/schwarzschild_photon.py) with Python 3, NumPy, and SciPy. Write the replay to a separate file to keep the original receipt intact.

```sh
python3 -B quantum/experiments/schwarzschild-photon-scattering/src/schwarzschild_photon.py --output /tmp/schwarzschild-photon-replay.json
```

The browser reconstructs each radial mode with a Numerov step of $M/48$. The archived transmission coefficient fixes the horizon-side initial wave, and a Gaussian-weighted mode sum gives the displayed oscillation and envelope. The arrival graph uses the archived complex reflection coefficients and optimal reference delay. The [receipt](results/schwarzschild-photon.json), the Python solver, and the result figure are unchanged copies from the research repository.
