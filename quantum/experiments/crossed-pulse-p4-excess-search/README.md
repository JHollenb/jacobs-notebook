# A false P⁴ excess from known QED in a crossed-pulse estimator

## Summary

Two counterpropagating, orthogonally polarized light pulses in the local one-loop Heisenberg–Euler effective theory produce a probe signal that is cubic in the probe amplitude, with coefficient set by the $P^4$ term of the action ($P=\mathbf E\cdot\mathbf B$). We simulated the collision in a planar model and asked whether a signed-amplitude estimator can measure that coefficient and detect a small added $P^4$ term. With four shots (probe gains $\pm\tfrac12,\pm1$), the estimator absorbed the known higher-order one-loop terms ($F^{10}$, $F^{12}$, including $P^6$) into the target. At $0.16$ of the Schwinger field it reported an apparent excess of **9.90%** of the one-loop $P^4$ coefficient, with no new physics present. Six shots that also cancel a fifth-order response reduce this bias to $1.0\times10^{-7}$ (gains $\pm\tfrac14,\pm\tfrac12,\pm1$) or $2.5\times10^{-7}$ (gains at the extrema of the Chebyshev polynomial $T_5$). Injected 1% and 10% shifts of the $P^4$ coefficient were recovered to better than $10^{-8}$ relative in these noiseless runs. All numbers are from **simulation** and **synthetic injection**. No laboratory data are used.

## Question

The leading probe signature of $P^4$ is cubic in the signed probe amplitude. A known one-loop $P^6$ term adds a fifth-order response. If the estimator cancels only the linear response, how much of the known higher-order QED does it report as a new $P^4$ term? What amplitude schedule removes that bias, and what does the removal cost in shot noise?

## Setup

**Units and action.** Heaviside–Lorentz units with $\hbar=c=1$. Fields $\mathbf E,\mathbf B$ are measured in units of the Schwinger field $E_{\rm S}=m_e^2/e$, and the Lagrangian density in units of $E_{\rm S}^2$. The invariants are $S=\tfrac12(E^2-B^2)$ and $P=\mathbf E\cdot\mathbf B$. The local action is

$$
\mathcal L=S+aS^2+bP^2+hS^3+jSP^2+d_sS^4+d_{sp}S^2P^2+d_pP^4+\sum_{(m,n)}c_{mn}S^mP^n ,
$$

with $(m,n)$ running over the ten-field terms $(5,0),(3,2),(1,4)$ and the twelve-field terms $(6,0),(4,2),(2,4),(0,6)$. All coefficients are the weak-field expansion of the one-loop constant-field (Heisenberg–Euler) Lagrangian, with overall factor $4\alpha/\pi$. For example, $(a,b)=\tfrac{4\alpha}{\pi}(4,7)/360$, and $d_p^{(1)}=\tfrac{4\alpha}{\pi}\cdot\tfrac{19}{945}$ is the one-loop $P^4$ coefficient. In the units of the [Edwards–Huet–Schubert note](../../equations/edwards-huet-schubert-two-loop-reducible-heisenberg-euler.md), it is the same $\tfrac{19}{945\pi^2}$. The coefficients are listed in `coefficients()` and `higher_qed_coefficients()` in `src/maxwell_pulse_collision.py`. The model is local, so it contains no derivative corrections and no length scale. Positions and times below are therefore in arbitrary units.

**Four actions.** (i) QED through $F^8$, meaning all terms up to $S^4,S^2P^2,P^4$. (ii) QED through $F^{12}$, adding the ten- and twelve-field terms. (iii) Action (ii) with $d_p\to d_p+0.01\,d_p^{(1)}$. (iv) Action (ii) with $d_p\to d_p+0.10\,d_p^{(1)}$.

**Pulses.** The geometry is planar, with propagation along $x$ on a periodic box of length 64. A pump moves right and a probe moves left, with orthogonal linear polarizations. Each pulse has the envelope $\exp\!\bigl(1-1/(1-(x/7)^2)\bigr)$ on $|x|<7$. The carriers are 1.8 (pump) and 2.2 (probe), and the pulses start centered at $\mp9$. The peak field is $E_0/E_{\rm S}=0.16$ or $0.08$. The probe is multiplied by a signed gain $\pm g$ with $g\in\{0.25,\ 1/(2\varphi),\ 0.5,\ \varphi/2,\ 1\}$, where $\varphi=(1+\sqrt5)/2$.

**Read.** The read is the nonlinear change $y_{\pm g}(x)$ of the outgoing probe waveform in its own polarization, after evolution to time 18.

## Method

1. **Evolution.** The two directions are evolved in translating Fourier frames, which removes free propagation, using fourth-order Runge–Kutta in time. The constitutive relation $\mathbf D=\mathcal L_S\mathbf E+\mathcal L_P\mathbf B$ is inverted for $\mathbf E$ by fixed-point iteration, and the nonlinear term is dealiased with the 2/3 rule. Three resolutions are run: (512 points, 288 steps, $0.16E_{\rm S}$), (1024, 576, $0.16E_{\rm S}$) and (512, 288, $0.08E_{\rm S}$). All four actions and all ten signed gains are evolved in one batch.
2. **Odd part.** $u_g=\tfrac12(y_{+g}-y_{-g})$ removes every response even in the probe sign.
3. **Estimator.** For a design with positive gains $g_1,\dots,g_K$, the weights $w$ solve $\sum_iw_ig_i^p=\delta_{p,3}$ for $p\in\{1,3\}$ ($K=2$, the *four-shot* design $\{0.5,1\}$) or $p\in\{1,3,5\}$ ($K=3$). Two six-shot designs are used: *original six* $\{0.25,0.5,1\}$ and *Chebyshev six* $\{1/(2\varphi),\varphi/2,1\}=\{\cos\tfrac{2\pi}5,\cos\tfrac\pi5,1\}$, the nonnegative extrema of $T_5$. The combination $\sum_iw_iu_{g_i}$ is projected onto the leading-order cubic template $T(x)=-16\,\Delta x\sum\text{pump}^4\,\partial_x(\text{probe}^3)$. Dividing by $d_p^{(1)}\langle T,T\rangle$ gives the fitted coefficient $\hat d_p/d_p^{(1)}$.
4. **Reported quantities.** The *QED bias* is $\hat d_p$(action ii) minus $\hat d_p$(action i). The *recovered excess* is $\hat d_p$(iii or iv) minus $\hat d_p$(ii). The *shot-noise multiplier* is $\lVert w\rVert/\sqrt2$, the standard deviation of $\hat d_p$ per unit shot noise with one shot per signed gain.
5. **Optical scale.** A separate leading-order plane-wave estimate assumes 800 nm, 25 fs FWHM pulses at $10^{23}$ W/cm² per beam.

## Results

All values are from `results/summary.json`.

**Estimator bias and recovery** (relative to $d_p^{(1)}$):

| Field, grid | Design | QED $F^{10}$–$F^{12}$ bias | Recovered 1% injection | Recovered 10% injection | Shot-noise multiplier | Status |
|---|---|---|---|---|---|---|
| $0.16$, 512 | four | $0.09895212$ | $0.009999974$ | $0.09999974$ | 2.108 | simulation / synthetic injection |
| $0.16$, 512 | original six | $1.0079\times10^{-7}$ | $0.0100000001$ | $0.1000000014$ | 22.78 | simulation / synthetic injection |
| $0.16$, 512 | Chebyshev six | $2.5243\times10^{-7}$ | $0.0100000005$ | $0.1000000052$ | 9.139 | simulation / synthetic injection |
| $0.16$, 1024 | four | $0.09895212$ | $0.009999974$ | $0.09999974$ | 2.108 | simulation / synthetic injection |
| $0.16$, 1024 | original six | $1.0117\times10^{-7}$ | $0.0100000001$ | $0.1000000013$ | 22.78 | simulation / synthetic injection |
| $0.16$, 1024 | Chebyshev six | $2.5337\times10^{-7}$ | $0.0100000005$ | $0.1000000052$ | 9.139 | simulation / synthetic injection |
| $0.08$, 512 | four | $0.0061845$ | $0.0099999985$ | $0.0999999849$ | 2.108 | simulation / synthetic injection |
| $0.08$, 512 | original six | $3.83\times10^{-10}$ | $0.0100000000$ | $0.1000000000$ | 22.78 | simulation / synthetic injection |
| $0.08$, 512 | Chebyshev six | $9.32\times10^{-10}$ | $0.0100000000$ | $0.1000000000$ | 9.139 | simulation / synthetic injection |

- The headline **9.90%** is the four-shot bias $0.0989521$ at $0.16E_{\rm S}$. It agrees between grids to $2\times10^{-9}$. Halving the field reduces it by a factor of $16.0$ (ratio computed from the file).
- The Chebyshev six-shot design has a shot-noise multiplier $22.78/9.139=2.49$ times smaller than the original six-shot design, and $9.139/2.108=4.3$ times larger than the biased four-shot design.
- The worst relative energy-conservation errors of the three runs are $1.2\times10^{-14}$, $6.3\times10^{-16}$ and $9.5\times10^{-16}$.
- For action (i), every design reports $\hat d_p/d_p^{(1)}\approx0.99963$ rather than 1. The template is leading order. This common offset cancels in every difference above.

**Optical scale** (simulation; leading-order plane-wave estimate for the assumed beams): the normalized peak field is $6.56\times10^{-4}E_{\rm S}$. The leading quadrature signal is $4.87\times10^{-9}$ of the probe peak, the one-loop $P^4$ third harmonic is $2.97\times10^{-21}$, and a 10% excess is $2.97\times10^{-22}$.

## What it does and doesn't show

- **Shown, in this model:** a four-shot cubic estimator is biased by known one-loop physics at the 10% level at $0.16E_{\rm S}$. Adding a fifth-order nuisance column removes the bias to $\lesssim3\times10^{-7}$ and recovers injected shifts. The Chebyshev amplitudes reduce the cost of that removal by 2.49× in standard deviation.
- **Noiseless.** No shot noise, calibration error, pointing jitter or backgrounds are simulated. The noise multipliers are algebraic properties of the weights.
- **One loop only.** The baseline is the one-loop action. The corrected two-loop QED shift of the $P^4$ coefficient is $+1.6983\%$ of the one-loop value ([EHS note, §3.4](../../equations/edwards-huet-schubert-two-loop-reducible-heisenberg-euler.md)). That is larger than the 1% injection tested here, so a real search must subtract a two-loop baseline before quoting an excess.
- **Higher alias.** With an independent seventh-order response allowed, the six-shot design has an exact blind direction. A unit $x^7$ coefficient contributes $-13/16$ to the cubic read at the sampled gains. A ten-shot follow-up in the source repository separates it at higher noise cost. That follow-up is not included here.
- **Local, planar, constant-field action.** Derivative corrections, finite transverse size, focusing, pair creation and dispersion are absent. The optical-scale numbers are a single-pass estimate for assumed parameters, not a facility sensitivity.

## Reproduce

```bash
cd src
python3 maxwell_excess_search.py out   # writes out/summary.json and three traces-*.npz (not kept here)
```

Dependencies: Python 3, numpy, scipy. Runtime: 66 s on a laptop CPU, measured for this note (numpy 2.1.1, scipy 1.14.1). The rerun reproduced every `runs` entry of `results/summary.json` exactly. The two `optical_scale` entries agreed to $4\times10^{-11}$ relative, a difference attributable to the physical-constant tables of the installed scipy. The trace archives (about 600 kB) are raw waveforms and are omitted.

## References

1. W. Heisenberg, H. Euler, "Folgerungen aus der Diracschen Theorie des Positrons," Z. Phys. 98, 714 (1936), doi:10.1007/BF01343663; English translation arXiv:physics/0605038.
2. J. Schwinger, "On gauge invariance and vacuum polarization," Phys. Rev. 82, 664 (1951), doi:10.1103/PhysRev.82.664.
3. Yu. N. Obukhov, G. F. Rubilar, "Fresnel analysis of the wave propagation in nonlinear electrodynamics," Phys. Rev. D 66, 024042 (2002), arXiv:gr-qc/0204028.
4. P. Sasorov, F. Pegoraro, T. Esirkepov, S. Bulanov, "Generation of high order harmonics in Heisenberg–Euler electrodynamics," New J. Phys. (2021), doi:10.1088/1367-2630/ac28cb, arXiv:2106.03465.
5. J. P. Edwards, A. Huet, C. Schubert, "On the low-energy limit of the QED N-photon amplitudes: part 2," Nucl. Phys. B 935, 198 (2018), arXiv:1807.10697.
