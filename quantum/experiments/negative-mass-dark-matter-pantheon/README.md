# Negative-mass cosmology and negative-mass dark matter against Pantheon+ and the Milky Way

## Summary

Negative-mass proposals have been put forward as a single explanation for dark matter and dark energy [Farnes 2018], and antimatter with negative active gravitational mass underlies the Dirac–Milne coasting universe [Benoit-Lévy and Chardin 2012]. We fitted these cosmologies to the 1,580 Pantheon+ type Ia supernovae with $z>0.01$ (diagonal errors) and compared them with flat ΛCDM. A mixture of positive and negative dust with free curvature is worse by $\Delta\chi^2=+32.02$ at the same number of parameters, needs $\Omega_k=1.068$, and its expansion history bounces at $z\approx15$, before recombination. A constant negative density is worse by $\Delta\chi^2=+649.88$ and is pinned at zero by the data; Dirac–Milne is worse by $+36.37$. Separately, Gauss's law caps the circular speed supported by the Milky Way's baryons at 92.7 km/s at 30 kpc, and negative mass can only lower it, against about 200 km/s observed. Negative-mass dark matter and negative-mass cosmology are **ruled out** by these tests; the supernova numbers are **measured** on public data with diagonal errors only.

## Question

1. Does any negative-mass Friedmann–Robertson–Walker (FRW) model fit the supernova distance–redshift relation as well as flat ΛCDM, and is the best fit physically viable?
2. Can a negative-mass halo produce a flat rotation curve?

## Setup

**Cosmology.** Write $E(z)^2=H(z)^2/H_0^2$. The models are

| Model | $E(z)^2$ | Free parameter |
| --- | --- | --- |
| Flat ΛCDM | $\Omega_m(1+z)^3+1-\Omega_m$ | $\Omega_m\in[0,1]$ |
| Positive + negative dust, free curvature, no Λ | $\Omega_d(1+z)^3+(1-\Omega_d)(1+z)^2$ | net dust $\Omega_d\in[-3,1]$; $\Omega_k=1-\Omega_d$ |
| Flat dust + constant negative density | $(1-\Omega_c)(1+z)^3+\Omega_c$ | $\Omega_c\in[-3,0]$ |
| Dirac–Milne coasting | $(1+z)^2$ | none |
| Einstein–de Sitter (reference) | $(1+z)^3$ | none |

In general relativity a component with constant density must have pressure $p=-\rho$ by stress-tensor conservation, so a constant negative density is a negative cosmological constant and decelerates: $q_0=\Omega_m/2+|\Omega_c|>0$. For each model the comoving distance $\chi(z)=\int_0^z dz'/E(z')$, the transverse distance $S_k(\chi)$ (sinh for $\Omega_k>0$), and the distance modulus $\mu=5\log_{10}[(1+z)S_k]+{\rm const}$. The constant, which absorbs $H_0$ and the supernova absolute magnitude, is marginalized analytically.

**Data.** Pantheon+SH0ES distance table [Scolnic et al. 2022; Brout et al. 2022]: rows with `zHD > 0.01` and `IS_CALIBRATOR == 0`, using `MU_SH0ES` and `MU_SH0ES_ERR_DIAG`. This leaves $N=1580$ supernovae up to $z=2.261$. The statistical-plus-systematic covariance matrix was **not** used.

**Rotation curve.** For a sphere-averaged radial field, Gauss's law gives $\langle g_r\rangle=-GM_{\rm enc}/r^2$, so the circular speed obeys $v_c^2\le GM_{\rm enc}/r$. Negative mass inside $r$ lowers $M_{\rm enc}$, and negative mass outside $r$ contributes nothing to the sphere average. Taking the baryons as the only positive mass, $M_b=6\times10^{10}\,M_\odot$ (an assumed round number), with $G=4.30091\times10^{-6}$ kpc (km/s)² $M_\odot^{-1}$.

## Method

Each one-parameter model is fitted by bounded scalar minimization of $\chi^2$ (SciPy); integrals use the trapezoid rule on the sorted supernova redshifts. For the best net-negative dust fit, radiation $\Omega_r=9\times10^{-5}$ is added and the bounce redshift is the first $z$ on a log grid ($10^{-3}$ to $10^4$) where $E^2\le0$. The rotation bound is evaluated at 10, 20 and 30 kpc.

## Results

From `results/kb3_antimatter_and_negative_mass.json`, block `pantheon_plus` ($N=1580$, diagonal errors). Status: **measured** (public data); verdict **ruled out**.

| Model | Best fit | $\chi^2$ | $\Delta\chi^2$ vs flat ΛCDM | $q_0$ |
| --- | --- | ---: | ---: | ---: |
| Flat ΛCDM | $\Omega_m=0.349$ | 681.26 | 0 | $-0.476$ |
| Positive + negative dust, free curvature | $\Omega_d=-0.068$, $\Omega_k=1.068$ | 713.28 | $+32.02$ | $-0.034$ |
| Flat dust + constant negative density | $\Omega_c=-3.5\times10^{-6}$ (at the boundary) | 1331.14 | $+649.88$ | $+0.500$ |
| Dirac–Milne coasting | — | 717.64 | $+36.37$ | 0 |
| Einstein–de Sitter reference | — | 1331.14 | $+649.88$ | $+0.500$ |

| Derived quantity | Value | Status |
| --- | --- | --- |
| Bounce redshift of the best net-negative dust model (with $\Omega_r=9\times10^{-5}$) | $z=15.07$ | measured (from the fit) |
| Fitted $\Omega_k$ distance from a flat-curvature prior $\Omega_k=0.001\pm0.002$ | $533\sigma$ | measured fit vs an unverified prior value (see below) |
| Gauss bound $v_c\le\sqrt{GM_b/r}$ at 10 / 20 / 30 kpc | 160.6 / 113.6 / 92.7 km/s | exact, given the assumed $M_b$ |
| Enclosed positive mass needed for 200 km/s at 30 kpc | $2.79\times10^{11}\,M_\odot$ | exact |

The same formula gives 101.6 km/s at 25 kpc. The Milky Way rotation curve measured by Eilers et al. (2019) is 229 km/s at the Sun, falling by about 1.7 km/s per kpc, which is about 200 km/s at 25 kpc.

## What it does and doesn't show

- **Diagonal errors only.** The Pantheon+ covariance matrix was not used, so the absolute $\chi^2$ and $\Delta\chi^2$ values will change under a full analysis. The ranking and the $z\approx15$ bounce are driven by the shape of the distance–redshift curve and are expected to survive, but this was not checked.
- **The negative-dust fit does accelerate.** Net-negative dust in a strongly open universe gives $q_0<0$, so supernovae alone do not exclude it as cleanly as one might expect. It is excluded jointly by the worse fit at equal parameter count, by the large curvature, and by the bounce before recombination ($z\approx1090$), which leaves no cosmic microwave background or nucleosynthesis epoch.
- **The curvature prior was not checked.** The value $\Omega_k=0.001\pm0.002$ used for the $533\sigma$ figure was entered from memory as a Planck-like constraint and was not verified against Planck 2018. Any constraint of that order gives the same conclusion.
- **The rotation bound is spherical.** It uses an assumed round baryon mass. A non-spherical external negative mass can only add a tidal field that grows with radius, which gives a rising rather than flat curve; that statement is asserted in the source, not computed.
- **Continuous creation.** Farnes's model includes a creation term; in general relativity any Λ-like acceleration in that model has to come from the creation term, not from the negative mass. We did not model the creation term itself.
- **Scope of the script.** `src/kb3_antimatter_and_negative_mass.py` also computes an unrelated CP-violation identity check and a Standard Model CP-violation size estimate (JSON blocks `cp_mixed_read` and `sm_cp_estimate`). Those are not part of this write-up.

## Reproduce

```bash
pip install numpy scipy
mkdir -p data
curl -L -o data/Pantheon+SH0ES.dat \
  "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat"
python3 -B src/kb3_antimatter_and_negative_mass.py data/Pantheon+SH0ES.dat
```

The script writes `results/kb3_antimatter_and_negative_mass.json`, overwriting the committed copy. The original run took 4.3 s on one core. Not re-run for this note (it needs the Pantheon+ download); the source recorded the data file's SHA-256 only in truncated form (`1cb0fc37…cf8`).

## References

1. J. S. Farnes, "A unifying theory of dark energy and dark matter: negative masses and matter creation within a modified ΛCDM framework," Astron. Astrophys. 620, A92 (2018), arXiv:1712.07962.
2. H. Socas-Navarro, "Can a negative-mass cosmology explain dark matter and dark energy?," Astron. Astrophys. 626, A5 (2019), arXiv:1902.08287.
3. A. Benoit-Lévy, G. Chardin, "Introducing the Dirac–Milne universe," Astron. Astrophys. 537, A78 (2012), arXiv:1110.3054.
4. D. Scolnic et al., "The Pantheon+ analysis: the full data set and light-curve release," Astrophys. J. 938, 113 (2022), arXiv:2112.03863.
5. D. Brout et al., "The Pantheon+ analysis: cosmological constraints," Astrophys. J. 938, 110 (2022), arXiv:2202.04077.
6. A.-C. Eilers, D. W. Hogg, H.-W. Rix, M. K. Ness, "The circular velocity curve of the Milky Way from 5 to 25 kpc," Astrophys. J. 871, 120 (2019), arXiv:1810.09466.
7. Planck Collaboration, "Planck 2018 results. VI. Cosmological parameters," Astron. Astrophys. 641, A6 (2020), arXiv:1807.06209.
