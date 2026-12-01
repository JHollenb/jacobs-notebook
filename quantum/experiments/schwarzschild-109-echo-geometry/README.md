# Logarithmic echo geometry of Schwarzschild at radix 109

**Date of the runs:** 2026-11-27. **Status:** numerical ray quadrature (simulation) checked against exact asymptotic limits, plus an exact modular census. No new physics is claimed.

## Summary

A light ray that passes close to the Schwarzschild photon sphere ($r=3M$) circles it for a time that grows logarithmically as its impact parameter $b$ approaches the critical value $b_c=3\sqrt3\,M$. We refine the offset $\epsilon=b/b_c-1$ by successive powers of a radix, $\epsilon=109^{-e}$, and integrate the total azimuth and the elapsed Killing time of the round trip between two crossings of a matching sphere $r=30M$. Each extra base-109 digit of $\epsilon$ adds $4.6913478818$ radians and $24.3769586619\,M$ ($GM/c^3$ in ordinary units) at depth $5\to6$. These agree with the exact strong-deflection limits $\ln 109=4.6913478822$ and $3\sqrt3\,M\ln109=24.3769586640\,M$ to $5\times10^{-10}$ and $2\times10^{-9}$ respectively. Controls with a different matching sphere, a charged (Reissner–Nordström) hole, other radices and the squared radix $109^2$ behave as the formula predicts. A separate horizon logarithm, $4M\ln109\approx18.765\,M$ of retarded time per factor of 109 in the outgoing Kruskal coordinate, is an exact identity and was not simulated. The same date's companion replay is an exact census of the radial stability of circular Schwarzschild orbits modulo 109. Its headline is that the curve counting split modes, $y^2=x^3-9x$, has Frobenius trace $a_{109}=6$, with quartic Jacobi sum $J=3+10i$.

## Question

1. When an escaping ray's impact parameter is refined by one more factor of 109 toward the critical value, how much extra angle and how much extra travel (echo) time does it acquire, and is the increment set by the radix or by the orbit?
2. Which circular-orbit radii, read modulo 109, have radial perturbations that split (real exponential growth/decay), do not split (oscillation), or are degenerate, and how does that depend on the choice of clock?

## Setup and notation

Geometric units $G=c=1$; mass $M$ (set to $1$ in the code). Schwarzschild metric $ds^2=-f\,dt^2+f^{-1}dr^2+r^2d\Omega^2$, $f=1-2M/r$. The Killing time $t$ is normalised at infinity.

**Rays.** A null geodesic in the equatorial plane with impact parameter $b$. The unstable photon orbit is at $r=3M$ with $b_c=3\sqrt3\,M$. Its orbital angular frequency $\Omega_c$ and Lyapunov exponent $\lambda_t$ (both with respect to $t$) are equal, $\Omega_c=\lambda_t=1/(3\sqrt3M)=0.19245/M$. The offset is $\epsilon=b/b_c-1>0$, and the ray turns at a radius slightly above $3M$. For a matching radius $R$ the code computes

- $\Phi(\epsilon)$: total azimuth swept between the inward and outward crossings of $r=R$;
- $T(\epsilon)$: Killing time elapsed between the same two crossings.

**Radix and depth.** We use $\epsilon=p^{-e}$ for a radix $p$ (mostly $p=109$) and depth $e=1,\dots,6$. The *per-digit increment* is $\Delta\Phi_e=\Phi(p^{-e})-\Phi(p^{-(e-1)})$, and likewise $\Delta T_e$. "109" here is simply the prime that the wider project uses as a base; nothing in the ray calculation depends on it being prime.

**Strong-deflection law** [Bozza 2002; Cardoso et al. 2009]. $\Phi=-(\Omega_c/\lambda_t)\ln\epsilon+O(1)$ and $T=-(1/\lambda_t)\ln\epsilon+O(1)$, so

$$\Delta\Phi_e\to\frac{\Omega_c}{\lambda_t}\ln p,\qquad \Delta T_e\to\frac{\ln p}{\lambda_t}=3\sqrt3\,M\ln p\quad(\text{Schwarzschild}).$$

**Horizon logarithm.** With $u=t-r_*$, $r_*=r+2M\ln(r/2M-1)$ and outgoing Kruskal coordinate $U=-e^{-u/4M}$, dividing $|U|$ by $p$ adds exactly $4M\ln p$ to retarded time $u$. This is the scale that sets echo delays near a horizon [Kruskal 1960; Cardoso et al. 2016]; it involves the surface gravity $1/4M$, whereas the photon-sphere delay above involves the orbit at $3M$.

**Modular clock census.** For a circular orbit at radius $r$ (in units of $M$) with angular momentum fixed, a small radial displacement obeys $u''=K\,u$. The slope $K$ depends on the clock used as the independent variable: proper time, $K_\tau=(6-r)/(r^3(r-3))$; Killing time; azimuth; and a Newtonian control $K=-1/r^3$. Reduce $K$ modulo $p=109$. The mode is **split** if $K$ is a nonzero square mod $p$ (the growth/decay rates $\pm\sqrt K$ lie in $\mathbb F_p$), **nonsplit** if $K$ is a nonsquare, and **unipotent** if $K\equiv0$. The proper-time count is governed by the elliptic curve $\mathcal E: y^2=r(r-3)(6-r)=x^3-9x$ ($x=3-r$), whose Frobenius trace is $a_p=p+1-\#\mathcal E(\mathbb F_p)=-\sum_x\chi_2(x^3-9x)$, with $\chi_2$ the Legendre symbol. For $p\equiv1\pmod 4$, $a_p=-2\chi_2(6)\operatorname{Re}J$ with $J=J(\chi_4,\chi_4)$ the quartic Jacobi sum [Ireland and Rosen 1990].

## Method

- `src/logarithmic_geometry.py` solves for the turning point by root-finding and evaluates $\Phi$ and $T$ by adaptive quadrature (SciPy `quad`, relative tolerance $10^{-11}$) after substituting the distance from the turning point to remove the square-root singularity. Towers: radices 10, 107, 109, 113 at $R=30M$, depth 1–6; radix $109^2$ at depth 1–3; $p=109$ at $R=10M$ (endpoint control); $p=109$ with charge $Q/M=0.9$ (charged control). The script asserts that the depth-2/4/6 rays of the 109 tower are bit-identical to the depth-1/2/3 rays of the $109^2$ tower, and that every final increment is within $5\times10^{-3}$ of its limit. The same script also records exact Bruhat–Tits tree loop Green functions and 109-adic boost logarithms. Those parts are not discussed here.
- `src/replay.py` runs the modular census in exact integer and rational arithmetic (Python `Fraction`, SymPy). It covers all primes $7\le p<260$ and $p=7741$. It lifts the Frobenius unit root to six 109-adic digits and cross-checks it against ratios of Hasse coefficients and against a direct point count over $\mathbb F_{109^2}$. It also tests midpoint (Cayley) and Verlet transfer matrices, the projective null cone, and a radial holonomy. Every stated identity is an `assert`, so a completed run is a check.

## Results

All numbers are copied from `results/logarithmic-geometry.json` (rays) and `results/schwarzschild-replay.json` (census).

**Per-digit increments, Schwarzschild, $R=30M$**

| Radix $p$ | Depth step | $\Delta\Phi$ (rad) | $\Delta T/M$ | Limit $\ln p$ | Limit $3\sqrt3\ln p$ | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 109 | 1→2 | 4.671957641096007 | 24.322999666784924 | 4.6913478822291435 | 24.376958664004587 | simulation |
| 109 | 3→4 | 4.691344249629218 | 24.37694376402672 | 〃 | 〃 | simulation |
| 109 | 5→6 | **4.691347881758148** | **24.37695866189179** | 〃 | 〃 | simulation |
| 107 | 5→6 | 4.672828833944656 | 24.280730866761985 | 4.672828834461906 | 24.280730869082635 | simulation |
| 113 | 5→6 | 4.727387818395833 | 24.564227665910863 | 4.727387818712341 | 24.564227667275944 | simulation |
| 10 | 5→6 | 2.3025492960305076 | 11.964443867338389 | 2.302585092994046 | 11.964583109449185 | simulation |
| $109^2$ | 2→3 | 9.382695721513553 | 48.75391714166949 | 9.382695764458287 | 48.75391732800917 | simulation |

The limit columns are the exact asymptotic values (status: exact). At depth 6 the 109 ray has $\Phi=30.541373083077215$ rad and $T=215.50539268715156\,M$ (simulation).

**Controls, $p=109$, depth 5→6**

| Control | $\Delta\Phi$ (rad) | $\lambda_t\Delta T$ or $\gamma\Delta\Phi$ | Status |
| --- | --- | --- | --- |
| Matching sphere $R=10M$ | 4.69134788181168 | $\lambda_t\Delta T=4.6913478818760845$ | simulation |
| Reissner–Nordström $Q/M=0.9$ (photon sphere $2.2937M$) | 5.63920931398156 (limit 5.639209314662956) | $\gamma\Delta\Phi=4.691347881662279$ | simulation |

In the charged control the raw angle increment changes, because $\Omega_c/\lambda_t\neq1$. Rescaling it by the orbit's angular instability $\gamma=\lambda_t/\Omega_c$ returns $\ln109$. The radix sets $\ln p$ and the orbit sets the prefactor.

**Horizon logarithm.** $4M\ln109=18.7654\,M$ of retarded time per factor of 109 in $|U|$ (status: exact identity). It is not in the result files.

**Modular census at $p=109$**

| Quantity | Value | Status |
| --- | --- | --- |
| Frobenius trace $a_{109}$ of $y^2=x^3-9x$ | 6 | exact |
| $\#\mathcal E(\mathbb F_{109})$ (projective) | 104 | exact |
| Quartic Jacobi sum $J$ (with $\chi_4(11)=i$) | $3+10i$ | exact |
| Unit root of $T^2-6T+109$ in $\mathbb Z_{109}$, first three residues | 6, 1968, 869281 (equal to Hasse-coefficient ratios) | exact |
| Order of the unit root mod $109^e$ | $108\cdot109^{e-1}$ for $e=1..6$; first principal-unit digit 56 | exact |
| $\#\mathcal E(\mathbb F_{109^2})$ | 12064 | exact |
| Proper-time clock: split / nonsplit / unipotent radii | 50 / 55 / 1 | exact |
| Killing-time and azimuth clocks | 52 / 53 / 1 each | exact |
| Newtonian control | 53 / 53 / 0 | exact |
| Midpoint-step periods (radius 8 split, 6 unipotent, 4 nonsplit) | 108, 109, 110 | exact |
| Kerr $a/M=1/2$ prograde azimuth curve, trace | −1 | exact |

The full trace list for every surveyed prime is in the census file. For example $a_{97}=18$, $a_{101}=2$, $a_{113}=14$, and $a_p=0$ for $p\equiv3\pmod4$.

Figures: `results/logarithmic-geometry.png` shows cumulative extra azimuth and Lyapunov-scaled time against depth, and the per-digit increments with the charged control. `results/schwarzschild-clocks.png` shows the split/nonsplit/unipotent type of every radius residue for each clock, and $a_p$ against $p$.

## What it does and doesn't show

- **It shows** that refining the impact parameter by a factor $p$ adds $\ln p$ radians and $\ln p/\lambda_t$ of Killing time near the photon sphere, to $\sim10^{-9}$ relative at depth 6. The finite matching radius drops out of the increments. This is the known strong-deflection law [Bozza 2002], confirmed numerically. The value 109 is an input, and every radix tested behaves the same way.
- **It does not** compute wave echoes. The ray limit is geometric optics. Finite-frequency Maxwell scattering rounds off the logarithm at large depth, and that was studied separately and not reproduced here. The Kruskal $4M\ln p$ statement is an identity, not a simulation.
- **The modular census** is exact arithmetic about the reduction of real orbit slopes modulo a prime. It is a statement about the curve $y^2=x^3-9x$ (a CM curve, so $a_p=0$ for $p\equiv3\bmod4$). It does not show that any physical observable is discretised modulo 109, and that the same real orbit falls into different square classes for different clocks is a property of the reduction, not of the spacetime.
- **Provenance.** The census replay originally imported two modules from sibling project directories. The copy in `src/` is the self-contained port, which differs only in its import lines (`schwarzschild_orbit.py` replaces the sibling circular-orbit module). `logarithmic_geometry.py` reads the census output and an archived input, `src/receipts/negative-geometry.json`, from an earlier experiment not described here. It uses them only for the boost-logarithm and quantum-log sections, not for the rays.

## Reproduce

Python 3.10+, NumPy, SciPy, SymPy; Matplotlib for the figures.

```sh
cd src
python3 replay.py > receipts/schwarzschild.json            # census, ~1 s
python3 logarithmic_geometry.py > ../results/logarithmic-geometry.json   # rays, <1 s
python3 plot_logarithmic_geometry.py ../results/logarithmic-geometry.json ../results/logarithmic-geometry.png
python3 plot_clocks.py receipts/schwarzschild.json ../results/schwarzschild-clocks.png
```

`logarithmic_geometry.py` must run after `replay.py`, because it reads `receipts/schwarzschild.json`. Re-run locally on 2026-12-01 (macOS, Python 3.10): both JSON outputs were byte-identical to the archived files in `results/` (`schwarzschild-replay.json` is the archived `receipts/schwarzschild.json`). Total runtime is about 1.5 s.

## References

1. V. Bozza, "Gravitational lensing in the strong field limit," Phys. Rev. D 66, 103001 (2002), arXiv:gr-qc/0208075.
2. V. Cardoso, A. S. Miranda, E. Berti, H. Witek, V. T. Zanchin, "Geodesic stability, Lyapunov exponents and quasinormal modes," Phys. Rev. D 79, 064016 (2009), arXiv:0812.1806.
3. M. D. Kruskal, "Maximal extension of Schwarzschild metric," Phys. Rev. 119, 1743 (1960), doi:10.1103/PhysRev.119.1743.
4. V. Cardoso, S. Hopper, C. F. B. Macedo, C. Palenzuela, P. Pani, "Gravitational-wave signatures of exotic compact objects and of quantum corrections at the horizon scale," Phys. Rev. D 94, 084031 (2016), arXiv:1608.08637.
5. K. Ireland, M. Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Springer GTM 84 (1990), doi:10.1007/978-1-4757-2103-4.
