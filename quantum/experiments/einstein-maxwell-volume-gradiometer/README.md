# A finite proper-volume gradiometer for an Einstein–Maxwell standing wave

## Summary

Two electromagnetic standing waves of opposite sign, $\pm f$, have the same stress tensor, so in Einstein–Maxwell theory they source the same metric. A common reference wave added to each breaks this degeneracy and creates a cross term in the energy density. We derived the first-order metric of such a preparation and read it with an ideal cloud of free-falling test masses whose proper volume is sampled at three times. The contrast between the two preparations has the closed form $-2\cos(2\Omega\tau)\,\mathrm{sinc}(2kA)\,\mathrm{sinc}^2(\Omega\delta)$ in units of $8\pi Gu_0/c^2$. At aperture $A=\ell/8$ and lag $\delta=P/8$ the two attenuation factors multiply to $16/\pi^3=51.60\%$, giving the contrast $-32/\pi^3=-1.032049$. A replay that builds the volume records directly from the metric reproduces this value with the expected $O(n^{-2})$ midpoint-quadrature error, $n^2\times\text{error}\approx-0.42442$ at every grid size tested, including $n=107,109,113$. The linearized field equations are checked **exactly** (symbolic). The volume replay is **simulation** (floating-point quadrature).

The same interference principle gives an exact energy-density contrast for a circulating null field on the round Poincaré sphere. [Reference-field contrast on the Poincaré sphere](../../../math/maxwell-return-on-the-poincare-sphere.md#3-what-the-stress-tensor-recovers)

## Question

Can a finite, physically realizable gravitational read (a cloud of test masses with a clock, not a point curvature probe) see the cross term between two electromagnetic preparations that are indistinguishable through their own stress? What is its value for a definite aperture and clock lag, and which settings null it?

## Setup

- **Conventions.** Signature $(-+++)$. Physical wavelength $\ell$, $k=2\pi/\ell$, $\Omega=ck$ and period $P=2\pi/\Omega$. Dimensionless coordinates are $(s,X,Y,Z)=(\Omega t,kx,ky,kz)$, where $x,y$ lie along two orthogonal wavevectors of equal length. In the code these are the lattice vectors $(-91,60)$ and $(-60,-91)$ on a periodic square tile. This fixes only the orientation of the tile and does not affect the local result.
- **Preparations.** The signed profile is $f=\cos X-\cos Y$ and the common reference is $g=\cos X+\cos Y$. The two prepared fields are $g\pm f$, that is, standing waves $2\cos X$ and $2\cos Y$ of equal energy. For the first, $\mathbf E_+=2E_0\cos X\cos s\,\hat z$ and $\mathbf B_+=-(2E_0/c)\sin X\sin s\,\hat y$. The second is a quarter-turn in the $xy$ plane. With $u_0=\epsilon_0E_0^2$, the energy densities differ by $u_+-u_-=u_0\cos2s\,[\cos2X-\cos2Y]$.
- **Metric.** With $\varepsilon=8\pi Gu_0/(c^4k^2)$, a synchronous first-order solution for the $X$ preparation is
$$k^2d\mathfrak s^2=-ds^2+dX^2+(1+\varepsilon H_Y)dY^2+(1+\varepsilon H_Z)dZ^2,$$
$$H_Y+H_Z=-X^2-s^2+\tfrac12\cos2X\cos2s,\qquad H_Y-H_Z=\cos2X-\cos2s.$$
The second preparation's metric is the rotated copy.
- **Detector.** Test masses at fixed $(X,Y,Z)$ are geodesics. Their labels fill a cube of half-width $A$ centered at $(\ell/4,0,0)$. $V(\tau)$ is the proper volume at proper time $\tau$ and $V_*=(2A)^3$. The read is
$$\mathcal R_\delta[V](\tau)=-\frac{V(\tau+\delta)-2V(\tau)+V(\tau-\delta)}{V_*\delta^2}.$$
It cancels any affine drift of the volume. At first order its pointwise limit is the volume average of $c^2R_{\hat0\hat0}$ (Raychaudhuri).

## Method

1. **Field equations (symbolic, sympy).** Check the Bianchi identity and the flat-space divergence of the Maxwell field. Check that its stress is invariant under $F\to-F$ and traceless. Compare all 16 linearized Ricci components of the metric above with the Maxwell stress.
2. **Prediction.** The first variation of the volume element is $\varepsilon S/2$, with $S=H_Y+H_Z$. Integrating a $\cos2X$ profile over the cube gives $\mathrm{sinc}(2kA)$. The centered second difference of a $\cos2s$ signal gives $\mathrm{sinc}^2(\Omega\delta)$ times its second derivative. The time-quadratic mean-focusing term is the same for both preparations and cancels. The result is
$$\frac{\mathcal R_\delta[V_+]-\mathcal R_\delta[V_-]}{8\pi Gu_0/c^2}=-2\cos(2\Omega\tau)\,\mathrm{sinc}(2kA)\,\mathrm{sinc}^2(\Omega\delta).$$
3. **Replay (numpy).** Build both volume records at $\tau-\delta,\tau,\tau+\delta$ from the metric with an $n$-point midpoint rule along the varying axis, then apply the read. The physical geometry ($A=\ell/8$, $\delta=P/8$, $\tau=0$) is held fixed while $n$ varies over $17,33,65,101,107,109,113,129,257,1025$. For a midpoint grid the exact discrete transfer is $\sin(2kA)/[n\sin(2kA/n)]$. The replay asserts agreement with it to $2\times10^{-13}$.
4. **Controls at $n=109$.** Spatial null ($A=\ell/4$), clock-lag null ($\delta=P/2$), quarter-period sign reversal ($\tau=P/4$) and clock-quadrature null ($\tau=P/8$).
5. **Finite amplitude.** Evaluate the exact determinant of the truncated metric at $\varepsilon=10^{-2},\dots,10^{-5}$.

## Results

From `results/standing-wave-volume-gradiometer.json`. Contrast in units of $8\pi Gu_0/c^2$, with continuum value $-32/\pi^3=-1.0320491018624$.

| Check | Value | Status |
|---|---|---|
| Linearized Ricci components matching Maxwell stress | 16 of 16 | exact |
| Maxwell closure, divergence, sign invariance, zero trace | all true | exact |
| Attenuation product $\mathrm{sinc}(\pi/2)\,\mathrm{sinc}^2(\pi/4)$ | $16/\pi^3=0.5160245509$ | exact |

| Axis samples $n$ | Contrast from volume read | Minus continuum | $n^2\times$(minus continuum) | Status |
|---:|---:|---:|---:|---|
| 17 | $-1.033519123684$ | $-1.4700\times10^{-3}$ | $-0.42484$ | simulation |
| 101 | $-1.032090708093$ | $-4.1606\times10^{-5}$ | $-0.42443$ | simulation |
| 107 | $-1.032086172685$ | $-3.7071\times10^{-5}$ | $-0.42442$ | simulation |
| 109 | $-1.032084824736$ | $-3.5723\times10^{-5}$ | $-0.42442$ | simulation |
| 113 | $-1.032082340389$ | $-3.3239\times10^{-5}$ | $-0.42442$ | simulation |
| 257 | $-1.032055527623$ | $-6.4258\times10^{-6}$ | $-0.42442$ | simulation |
| 1025 | $-1.032049505825$ | $-4.0396\times10^{-7}$ | $-0.42441$ | simulation |

The rows for $n=33,65,129$ are also in the file. The $n^2$ column is computed from the file. The largest deviation of any row or control from the discrete midpoint prediction is $8.9\times10^{-16}$.

| Control ($n=109$) | Contrast | Status |
|---|---|---|
| Quarter-period reversal, $\tau=P/4$ | $+1.032084824736$ | simulation |
| Spatial null, $A=\ell/4$ | $-1.1\times10^{-15}$ | simulation |
| Clock-lag null, $\delta=P/2$ | $4.4\times10^{-16}$ | simulation |
| Clock-quadrature null, $\tau=P/8$ | $-1.1\times10^{-16}$ | simulation |

**Finite amplitude** ($n=109$). The exact truncated-metric determinant minus the linear read gives $-1.046\times10^{-2}$, $-1.033\times10^{-3}$, $-1.032\times10^{-4}$ and $-1.032\times10^{-5}$ at $\varepsilon=10^{-2},10^{-3},10^{-4},10^{-5}$, so it is linear in $\varepsilon$ as expected (simulation). These are differences of `normalized_contrast` entries. The file's `contrast_minus_continuum` field for these rows also contains the $n=109$ grid error of $-3.57\times10^{-5}$.

## What it does and doesn't show

- **Shown:** at first order in classical Einstein–Maxwell theory, an ideal finite cloud of test masses with a three-sample clock read sees the cross term between two preparations with identical stress. Its value, sign reversal and three nulls are given in closed form and reproduced numerically.
- **The grid size is not special.** Meshes with 107, 109 and 113 points follow the same $n^{-2}$ midpoint error law, with $n^2\times\text{error}\approx-0.4244$. No grid size gives a better result than its neighbors.
- **First order only.** Maxwell propagation on the perturbed metric and the second-order detector response are not included. The finite-amplitude residuals are the size of that missing order.
- **Ideal detector.** Clock synchronization and volume ranging are assumed perfect. If each volume reading has fractional error $\eta$ relative to $V_*$, the worst-case error on the contrast of two reads is $8\eta/\delta^2$. That bound is a property of the detector, separate from the numerical accuracy above.
- **Not included.** The source paper reports an independent check by Gauss–Legendre quadrature with DOP853 time integration (agreement within $3\times10^{-12}$), and a quantum stress-pointer extension. Their code is not part of this directory, and neither was rerun here.

## Reproduce

```bash
cd src
python3 -B standing_wave_volume_gradiometer.py > standing-wave-volume-gradiometer.json
```

Dependencies: Python 3, numpy, sympy (tested with sympy 1.14.0). Runtime: about 1 s. The script was rerun for this note, and its output was byte-identical to `results/standing-wave-volume-gradiometer.json`. `src/maxwell_receipt.py` supplies the Maxwell stress tensor and is imported by the main script.

## References

1. A. Raychaudhuri, "Relativistic cosmology. I," Phys. Rev. 98, 1123 (1955), doi:10.1103/PhysRev.98.1123.
2. C. W. Misner, K. S. Thorne, J. A. Wheeler, *Gravitation*, W. H. Freeman (1973), Ch. 18 (weak gravitational fields).
