# Chung, Dyer, Kinowski and Moore (arXiv:2610.18989): what the 28.5% isospectrality bound does not constrain

## Abstract

A. K.-W. Chung, R. Dyer, T. Kinowski and C. J. Moore, *Black hole fine structure*, search for a split of the fundamental $(2,2,0)$ quasinormal mode into two branches. Their waveform model is $h=(1-\delta A)\,h(\delta f^{(1)},\delta\tau^{(1)})+\delta A\,h(\delta f^{(2)},\delta\tau^{(2)})$, with a prior $\pi(\delta A)\propto\delta A$ on $[0,\tfrac12]$. They report a combined 90% upper limit of 28.5% on the relative frequency splitting and map it onto coupling lengths $\lesssim28$ km in five modified-gravity theories. This note concerns the scope of that bound, not an error in the analysis.

When the spins of a binary are aligned with the orbital angular momentum, the source is symmetric under reflection through the orbital plane. In any theory whose field equations respect that reflection, the remnant then rings only in mirror-even modes, at every viewing angle. For $\ell=2$ these are the polar $(2,\pm2)$ and $(2,0)$ modes and the axial $(2,\pm1)$ modes. So the $(2,\pm2,0)$ ringdown of such a source is purely polar, and in the paper's model $\delta A=0$ exactly. The paper's prior assigns probability $4\varepsilon^2$ to $\delta A<\varepsilon$, on the grounds that seeing a single parity requires fine-tuned angles; for these sources a single parity is required by symmetry. At $\delta A=0$ the likelihood does not depend on the second branch.

The bound therefore does not constrain three things:

- the $(2,2,0)$ splitting for reflection-symmetric sources;
- the mirror-odd $(2,2,0)$ frequency, for the same sources;
- parity-dependent shifts that first appear in other modes, such as the axial $(2,\pm1,0)$ mode.

Two examples make this concrete. In dynamical Chern–Simons gravity at zero spin the polar modes are unshifted. For an illustrative quartic-in-Pontryagin interaction, $\lambda(C\cdot{}^*C)^4$, the whole leading shift of the observed $\ell=2$ ringdown of an aligned-spin source sits in $(2,\pm1,0)$. A noise-free toy shows that the linear prior turns a single-branch signal into a bound on the absent branch, and that this bound tightens with signal-to-noise ratio. The bound does constrain the two-branch model as defined, which is appropriate for sources that excite both mirror parities. How precessing the analysed events are is not assessed here.

## 1. The published result

**Source.** A. K.-W. Chung, R. Dyer, T. Kinowski and C. J. Moore, *Black hole fine structure*, arXiv:2610.18989v1 (submitted 13 Oct 2026; no journal reference is listed). Equation and table numbers are those of arXiv v1. No journal version exists to compare.

### 1.1 Notation and model

The fundamental $(2,2,0)$ mode has frequency $f=f^{\rm GR}(1+\delta f)$ and damping time $\tau=\tau^{\rm GR}(1+\delta\tau)$ (Eq. (2)). The model is

$$h(t;\boldsymbol\Theta)=(1-\delta A)\,\underline h\big(t;\boldsymbol\Theta,\delta f^{(1)},\delta\tau^{(1)}\big)+\delta A\,\underline h\big(t;\boldsymbol\Theta,\delta f^{(2)},\delta\tau^{(2)}\big),\qquad\delta A\in[0,0.5],\qquad\text{(1)}$$

where $\underline h$ is the precessing effective-one-body model pSEOBNRv5PHM. That model includes the $(\ell,|m|)=(2,2),(2,1),(3,3),(3,2),(4,4),(4,3)$ multipoles, and only the $(2,2,0)$ frequency and damping time are varied. The splittings are

$$\Delta_f=\big|\delta f^{(1)}-\delta f^{(2)}\big|,\qquad\Delta_\tau=\big|\delta\tau^{(1)}-\delta\tau^{(2)}\big|.\qquad\text{(3)}$$

Branch 1 is defined as the louder one, and "the labels (1) and (2) serve only to distinguish the two branches and should not be interpreted as axial and polar parity sectors, nor as the plus and cross GW polarizations."

### 1.2 The prior and its stated rationale

Table S1 of the Supplemental Material lists "linear, $\pi(\delta A)\propto\delta A$ for $\delta A\in[0,1/2]$". The spin tilts are "uniform in cosine", so precession is allowed. The rationale is given twice:

> Note that we place a prior which is linear in $\delta A$, because $\delta A$ is unlikely to occur unless the orientation of the binary is fine tuned. More often than not, $\delta A>0$ if the binary is viewed from a random orientation.

> This was done to model the expected projection of the axial and polar perturbations on to the GW waveform. The observed mix of axial and polar perturbations is controlled by various angles (including the viewing direction) that control how each perturbation projects on to the two GW polarisation states. Seeing only one type of perturbation (axial, say) requires a fine-tuning of these angles and is therefore unlikely *a priori*. A roughly equal mix of the two perturbation types is more likely.

### 1.3 The result and its mapping

> We find no evidence for isospectrality breaking and place a combined 90% upper limit of $<28.5$% on the relative frequency splitting. We map these constraints onto several modified-gravity theories, constraining the coupling-lengths to be $\lesssim28$ km.

The main text obtains the 28.5% figure by combining "the 13 event-level posteriors". The theory mapping uses the 12 events that remain after excluding GW231028_153006. In the mapping, "we average the two possible assignments of the phenomenological sectors to the axial and polar modes with equal prior weight." Table II gives $\ell\le20.3$, $20.9$, $26.7$, $27.9$ and $24.2$ km for axi-dilaton, dynamical Chern–Simons (dCS), scalar Gauss–Bonnet, cubic and quartic gravity. For the per-event $\delta A$ posteriors, Table I reports medians between 0.27 and 0.40.

## 2. The issue

The bound is a statement about model (1) under the prior $\pi(\delta A)\propto\delta A$. Three facts limit what it says about a given theory.

1. **Reflection-symmetric sources excite one parity of $(2,\pm2,0)$, independent of angles.** For a binary with spins along the orbital angular momentum, the equatorial reflection $Z:\theta\mapsto\pi-\theta$ is a symmetry. In any theory whose field equations are $Z$-invariant, only $Z$-even modes are excited, at every viewing angle (Sec. 4.2). At $\ell=2$, $m=\pm2$, the $Z$-even mode is the polar one. So for such sources $\delta A=0$ exactly, and this is not fine-tuning. Viewing angles change how the polar $(2,\pm2)$ multipoles project onto $h_+$ and $h_\times$, but they do not change the axial-to-polar content of a given $(\ell,m)$ multipole.
2. **At $\delta A=0$ the data carry no information on branch 2.** Eq. (1) with $\delta A=0$ does not depend on $(\delta f^{(2)},\delta\tau^{(2)})$, so $\Delta_f$ is unconstrained by such a signal. Under the linear prior, $P(\delta A<\varepsilon)=4\varepsilon^2$; for example $P(\delta A<0.05)=1\%$. The prior's median is $0.354$ and its central 90% interval is $[0.112,\,0.487]$. With $\delta A$ held away from zero, the model treats a single-frequency signal as evidence that the two branches nearly coincide. The toy of Sec. 4.5 shows the size of this effect.
3. **Some theories put their leading parity-odd signature elsewhere.** The reflection rule sends the axial $\ell=2$ content of an aligned-spin ringdown into $(2,\pm1,0)$, which (1) does not vary. Sec. 4.4 gives two examples.

None of this contradicts the bound for sources that excite both mirror parities, which requires precession, nor for the phenomenological model as defined.

## 3. Sharpened statement

**What the 28.5% bound constrains, and what it does not.** The bound constrains $\Delta_f$ within model (1) under the prior $\pi(\delta A)\propto\delta A$, that is, under the assumption that both branches of $(2,2,0)$ are excited with comparable amplitude. It does not constrain:

- the $(2,2,0)$ splitting of sources with equatorial reflection symmetry (aligned spins), for which $\delta A=0$ exactly and the likelihood is independent of the second branch;
- the frequency of the mirror-odd $(2,2,0)$ branch from such sources;
- parity-dependent shifts that appear first in other mirror-even modes, such as the axial $(2,\pm1,0)$ mode.

$$\boxed{\text{aligned spins, any }Z\text{-invariant theory:}\quad(2,\pm2,0)\ \text{polar only}\ \Rightarrow\ \delta A=0,\qquad\frac{\partial\,\mathcal L}{\partial(\delta f^{(2)},\delta\tau^{(2)})}\Big|_{\delta A=0}=0}$$

## 4. Derivation

### 4.1 The reflection and its parity labels

The paper's own parity operator is $\hat{\rm P}f(t,r,\chi,\phi)=f(t,r,-\chi,\pi+\phi)$, with $\chi=\cos\theta$. Under it, axial and polar $(\ell,m)$ perturbations pick up $(-1)^{\ell+1}$ and $(-1)^\ell$. The equatorial reflection is $Z=\hat{\rm P}\circ R_\pi$, where $R_\pi:\phi\mapsto\phi+\pi$ is a rotation about the spin axis that multiplies an $e^{im\phi}$ mode by $(-1)^m$. Hence the mirror parities are

$$Z\big[\text{polar }(\ell,m)\big]=(-1)^{\ell+m},\qquad Z\big[\text{axial }(\ell,m)\big]=(-1)^{\ell+m+1}.$$

Directly: $Y_{\ell m}(\pi-\theta,\phi)=(-1)^{\ell+m}Y_{\ell m}(\theta,\phi)$, because $P_\ell^m(-x)=(-1)^{\ell+m}P_\ell^m(x)$. Polar tensors are built from $Y_{\ell m}$, its gradients and the metric. Axial ones also use the area form $\epsilon_{AB}$ of the sphere, which $Z$ reverses, and this gives the extra sign. At $\ell=2$ the mirror-even modes are polar $m=0,\pm2$ and axial $m=\pm1$, and the mirror-odd ones are axial $m=0,\pm2$ and polar $m=\pm1$. Kerr is invariant under $Z$, as are its counterparts in the theories considered; in dCS the scalar is odd, as a pseudoscalar must be. So $Z$ commutes with the linearized field equations and with $\partial_\phi$. At each $m$ the modes therefore split into mirror-even and mirror-odd sectors that do not mix. In particular, the isospectral polar–axial pair at a given $(\ell,m)$ has opposite mirror parity. A $Z$-invariant correction to the equations cannot mix the pair, so the axial-led and polar-led labels used in the paper's Eq. (4) are the eigenbasis for any such correction.

### 4.2 Reflection-symmetric sources excite only mirror-even modes

If the spins are parallel to the orbital angular momentum, the orbit lies in the plane $\theta=\pi/2$ and $Z$ maps the configuration to itself. Positions and velocities in the plane are unchanged, and spins along the axis are unchanged because spin is a pseudovector: $S_z=xp_y-yp_x$ is invariant under $z\mapsto-z$. $Z$-invariant field equations preserve this symmetry during the evolution, so the remnant's perturbation is $Z$-even, and only $Z$-even quasinormal modes are excited. This holds at every viewing angle, because the statement is about the field, not about its projection onto a detector.

In general relativity this is the familiar split of the strain multipoles. Mass multipoles contribute only to $\ell+m$ even and current multipoles only to $\ell+m$ odd, and $h^{\ell,-m}=(-1)^\ell h^{\ell m*}$. Kidder derives this for nonspinning circular binaries, Eqs. (77)–(78) of [K]; the reflection argument extends it to aligned spins. For $(\ell,m)=(2,\pm2)$ only the polar (mass) part survives.

In the notation of the paper's supplement, the ringdown is ${\cal C}_{\rm A}u_{\rm A}+{\cal C}_{\rm P}u_{\rm P}$. For $(2,\pm2,0)$ and a reflection-symmetric source, ${\cal C}_{\rm A}=0$, so with branch 1 the louder branch, $\delta A=0$. With $\delta A=0$, Eq. (1) reduces to $\underline h(t;\boldsymbol\Theta,\delta f^{(1)},\delta\tau^{(1)})$ and does not depend on $(\delta f^{(2)},\delta\tau^{(2)})$.

### 4.3 How much prior weight lies near $\delta A=0$

On $[0,\tfrac12]$ the normalized linear prior is $\pi(\delta A)=8\,\delta A$, with cumulative distribution $4\,\delta A^2$. So $P(\delta A<\varepsilon)=4\varepsilon^2$, the median is $1/\sqrt8=0.354$, and the 5% and 95% points are $\sqrt{0.0125}=0.112$ and $\sqrt{0.2375}=0.487$. The per-event posterior medians in Table I, 0.27 to 0.40, lie in this range.

### 4.4 Two examples where the $(2,2,0)$ splitting misses the leading signature

**dCS at zero spin.** On Schwarzschild, polar gravitational perturbations do not couple to the dCS scalar, and their modes are those of general relativity ([MPCG], text before Eq. (2.8); the Pontryagin density of [YS] involves only axial modes). The polar-led $(2,2,0)$ mode is therefore unshifted as the remnant spin goes to zero. For an aligned-spin source the observed $(2,\pm2,0)$ mode is this polar-led mode. Any dCS signature in it comes from the spin dependence of the polar-led correction, $\Omega_{\rm P}(a)$ in the paper's Eq. (4), not from a splitting.

**An illustrative operator, $\lambda J^4$ with $J=C_{abcd}{}^*C^{abcd}$.** This operator is not among the theories of the paper; it serves to show where a leading signature can sit. The chain of reasoning runs as follows.

- **The background.** For Kerr, $J_K=\pm288M^2a\cos\theta/r^7+O(a^3)$ [CBCR].
- **The wave term.** Expanding $(J_K+\delta J+\delta_2J)^4$, the part quadratic in the perturbation is $6J_K^2(\delta J)^2+4J_K^3\delta_2J$. Variations of $\sqrt{-g}$ multiply $J_K^4$ or $J_K^3\,\delta J$. The background correction is sourced by $J_K^3$. So at order $\lambda a^2$ the only term in the wave equation is $6\lambda J_K^2(\delta J)^2$, evaluated on Schwarzschild modes.
- **Polar modes do not shift.** On Schwarzschild $J=16E_{ij}B_{ij}$ with $B^{(0)}=0$, so $\delta J=16E^{(0)}_{ij}\delta B_{ij}\propto\delta B_{\hat r\hat r}$. For a polar $(\ell,m)$ perturbation, rotation covariance makes $\delta B_{\hat r\hat r}=b(t,r)Y_{\ell m}$, with parity $(-1)^\ell$. But $B$ is a pseudotensor, so it must carry $(-1)^{\ell+1}$, and hence $b=0$. Thus $\delta J=0$ for every polar perturbation, and at order $\lambda a^2$ only axial modes shift.
- **The relative shifts.** The angular factor is $J_K^2\propto\cos^2\theta$. To first order in $\lambda$ the axial $(2,m)$ shifts are proportional to $\langle Y_{2m}|\cos^2\theta|Y_{2m}\rangle=\tfrac{11}{21},\tfrac37,\tfrac17$ for $|m|=0,1,2$, times a common radial factor. The axial $(2,\pm1)$ shift is therefore 3 times the axial $(2,\pm2)$ shift.

For an aligned-spin source the observed $(2,\pm2,0)$ and $(2,0,0)$ modes are polar and unshifted at this order, and the observed $(2,\pm1,0)$ mode is axial and shifted. A $(2,2,0)$ splitting search sees no deviation from such a source at any value of $\lambda$, at this order.

### 4.5 A toy: one-branch data fitted with the two-branch model

Take a single damped sinusoid with quality factor $Q=\pi f\tau=3.3$ as the true ringdown, which corresponds to a source with $\delta A=0$. Fit it with the two-branch form of (1), with branch 1 fixed at the true frequency and branch 2 shifted by $\delta f^{(2)}$, and with $\delta f^{(2)}$ uniform on $[-\tfrac45,1]$ as in the paper. Use the noise-free expected log-likelihood $-\tfrac12\rho^2\|h_{\rm model}-h_{\rm true}\|^2/\|h_{\rm true}\|^2$, where $\rho$ is the ringdown signal-to-noise ratio. The 90% upper limits on $|\delta f^{(2)}|$ are:

| $\rho$ | linear prior on $\delta A$ | uniform prior on $\delta A$ |
|---|---|---|
| 10 | 0.60 | 0.76 |
| 20 | 0.41 | 0.74 |
| 30 | 0.26 | 0.72 |

The prior alone gives 0.82. Under the linear prior the data appear to bound the frequency of a branch the source did not excite, and the bound tightens with $\rho$. The source, however, is equally consistent with any value of that frequency. This is a toy, not a reanalysis: the paper's model varies both branches, the merger and the remnant parameters, and combines events.

## 5. Independent checks

The listing in Appendix A verifies:

- that $\delta J=0$ at first order for general polar $\ell=2$ perturbations of Schwarzschild ($m=0$ and $m=2$, arbitrary $H_0,H_1,H_2,K$ in Regge–Wheeler gauge), by direct tensor computation;
- the mirror parities $(-1)^{\ell+m}$ (polar) and $(-1)^{\ell+m+1}$ (axial) for $\ell=1,\dots,4$, from the explicit harmonics and the pull-back of the axial covector;
- the weights $\tfrac{11}{21},\tfrac37,\tfrac17$ and the ratio 3;
- the expansion $(J_K+\epsilon\,\delta J)^4\ni6\epsilon^2J_K^2(\delta J)^2$;
- the prior quantiles;
- the toy table.

It runs in under 10 s.

## 6. Impact

- **Within the model.** The bound on $\Delta_f$ within model (1) and its prior stands as reported.
- **Aligned-spin events.** In the theory mapping, events whose sources are close to reflection-symmetric contribute a constraint on the mirror-odd $(2,2,0)$ branch that is set by the prior on $\delta A$ rather than by the data: for an exactly reflection-symmetric source the likelihood does not depend on that branch. The assignment of branches to parities, averaged with equal weight, does not change this.
- **Size of the effect on Table II.** How much this changes the coupling-length bounds depends on how much precession each event has, and on the polar-led corrections $\Omega_{\rm P}(a)$ at the observed remnant spins. Neither is evaluated here.
- **A test that follows the reflection rule.** Such a test would set the mirror-odd fraction from the precession geometry of each event rather than through a free $\delta A$. For near-aligned events it would also let the axial $(2,\pm1,0)$ frequency vary, since that mode carries the leading axial $\ell=2$ signature.

## 7. References

- [CDKM] A. K.-W. Chung, R. Dyer, T. Kinowski and C. J. Moore, *Black hole fine structure*, [arXiv:2610.18989v1](https://arxiv.org/abs/2610.18989v1) (2026).
- [K] L. E. Kidder, *Using full information when computing modes of post-Newtonian waveforms from inspiralling compact binaries in circular orbit*, Phys. Rev. D **77**, 044016 (2008), DOI [10.1103/PhysRevD.77.044016](https://doi.org/10.1103/PhysRevD.77.044016), [arXiv:0710.0614](https://arxiv.org/abs/0710.0614).
- [MPCG] C. Molina, P. Pani, V. Cardoso and L. Gualtieri, *Gravitational signature of Schwarzschild black holes in dynamical Chern–Simons gravity*, Phys. Rev. D **81**, 124021 (2010), DOI [10.1103/PhysRevD.81.124021](https://doi.org/10.1103/PhysRevD.81.124021), [arXiv:1004.4007](https://arxiv.org/abs/1004.4007).
- [YS] N. Yunes and C. F. Sopuerta, *Perturbations of Schwarzschild black holes in Chern–Simons modified gravity*, Phys. Rev. D **77**, 064007 (2008), DOI [10.1103/PhysRevD.77.064007](https://doi.org/10.1103/PhysRevD.77.064007), [arXiv:0712.1028](https://arxiv.org/abs/0712.1028).
- [CBCR] C. Cherubini, D. Bini, S. Capozziello and R. Ruffini, *Second order scalar invariants of the Riemann tensor: applications to black hole spacetimes*, Int. J. Mod. Phys. D **11**, 827–841 (2002), DOI [10.1142/S0218271802002037](https://doi.org/10.1142/S0218271802002037), [arXiv:gr-qc/0302095](https://arxiv.org/abs/gr-qc/0302095).

## Appendix A. Listing

Requirements: Python 3 with NumPy and SymPy. Ends with `ALL PASS`.

```python
# Checks for the note on what the (2,2,0) splitting bound constrains.
import itertools as it, time
import numpy as np, sympy as sp
T0 = time.time(); R = sp.Rational; res = {}
t, r, th, ph, M = sp.symbols('t r theta phi M', positive=True); X = (t, r, th, ph); N = range(4); Q4 = list(it.product(N, repeat=4))
lc = sp.LeviCivita
def J_first_order(g0, g1):   # d/d eps of J = (1/2) R_abcd eta^{cdef} R^ab_ef; the variation of 1/sqrt(-g) multiplies the background J = 0
    gi0 = g0.inv(); gi1 = -gi0*g1*gi0
    gam = lambda gi, dg: [[[sum(gi[a,m]*(dg[m][b][c] + dg[m][c][b] - dg[b][c][m]) for m in N)/2 for c in N] for b in N] for a in N]
    dg0 = [[[sp.diff(g0[a,b], X[c]) for c in N] for b in N] for a in N]; dg1 = [[[sp.diff(g1[a,b], X[c]) for c in N] for b in N] for a in N]
    G0 = gam(gi0, dg0); Ga, Gb = gam(gi0, dg1), gam(gi1, dg0); G1 = [[[Ga[a][b][c] + Gb[a][b][c] for c in N] for b in N] for a in N]
    def riem(A, B, lin):
        out = {}
        for a,b,c,d in Q4:
            v = sp.diff(B[a][d][b], X[c]) - sp.diff(B[a][c][b], X[d]) + sum(A[a][c][e]*B[e][d][b] - A[a][d][e]*B[e][c][b] for e in N)
            if lin: v += sum(B[a][c][e]*A[e][d][b] - B[a][d][e]*A[e][c][b] for e in N)
            out[a,b,c,d] = v
        return out
    Ru0, Ru1 = riem(G0, G0, False), riem(G0, G1, True)
    R0 = {k: sp.cancel(sum(g0[k[0],m]*Ru0[(m,)+k[1:]] for m in N)) for k in Q4}
    R1 = {k: sum(g0[k[0],m]*Ru1[(m,)+k[1:]] + g1[k[0],m]*Ru0[(m,)+k[1:]] for m in N) for k in Q4}
    sq = r**2*sp.sin(th); eps_up = {k: -lc(*k)/sq for k in Q4 if lc(*k) != 0}
    raise2 = lambda Rd, A, B: {(a,b,e,f): sum(A[a,g]*B[b,h]*Rd[g,h,e,f] for g in N for h in N) for a,b,e,f in Q4}
    Rup0 = raise2(R0, gi0, gi0); A1, A2, A3 = raise2(R1, gi0, gi0), raise2(R0, gi1, gi0), raise2(R0, gi0, gi1)
    return sp.simplify(sum(v*(R1[a,b,c,d]*Rup0[a,b,e,f] + R0[a,b,c,d]*(A1[a,b,e,f] + A2[a,b,e,f] + A3[a,b,e,f]))
                           for (c,d,e,f), v in eps_up.items() for a in N for b in N)/2)
f = 1 - 2*M/r; g0 = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
# (1) a general polar l = 2 perturbation (Regge-Wheeler gauge, arbitrary H0, H1, H2, K of t, r) leaves J unchanged at first order
H0, H1, H2, K = [sp.Function(nm)(t, r) for nm in ('H0', 'H1', 'H2', 'K')]
for m, Ylm in ((0, sp.legendre(2, sp.cos(th))), (2, sp.sin(th)**2*sp.cos(2*ph))):
    g1 = sp.zeros(4); g1[0,0] = f*H0*Ylm; g1[0,1] = g1[1,0] = H1*Ylm; g1[1,1] = H2*Ylm/f; g1[2,2] = r**2*K*Ylm; g1[3,3] = r**2*sp.sin(th)**2*K*Ylm
    res['polar (2,%d): delta J = 0' % m] = J_first_order(g0, g1) == 0
    print('polar (2,%d) done %.1f s' % (m, time.time() - T0))
# (2) equatorial mirror Z: theta -> pi - theta. Polar scalar harmonics pick up (-1)^(l+m); axial vector harmonics (-1)^(l+m+1)
x = sp.symbols('x')
ok = True
for l in range(1, 5):
    for m in range(0, l+1):
        Y = sp.assoc_legendre(l, m, sp.cos(th))*sp.exp(sp.I*m*ph)
        Yz = Y.subs(th, sp.pi - th)
        pol = sp.simplify(Yz/Y)
        S_th, S_ph = sp.diff(Y, ph)/sp.sin(th), -sp.sin(th)*sp.diff(Y, th)      # S_A = eps_A^B d_B Y
        # pull back of the covector S_A dx^A under Z: theta-component flips sign with d theta, phi-component does not
        S_th_z, S_ph_z = -S_th.subs(th, sp.pi - th), S_ph.subs(th, sp.pi - th)
        ax_th = sp.simplify(S_th_z/S_th) if S_th != 0 else None; ax_ph = sp.simplify(S_ph_z/S_ph)
        ok &= pol == (-1)**(l+m) and ax_ph == (-1)**(l+m+1) and (ax_th is None or ax_th == (-1)**(l+m+1))
res['mirror parity: polar (-1)^(l+m), axial (-1)^(l+m+1), l = 1..4'] = ok
# (3) angular weights <Y_2m| cos^2 theta |Y_2m> and ratio of first-order axial shifts
w = {}
for m in range(3):
    Y = sp.assoc_legendre(2, m, sp.cos(th))
    w[m] = sp.simplify(sp.integrate(Y**2*sp.cos(th)**2*sp.sin(th), (th, 0, sp.pi))/sp.integrate(Y**2*sp.sin(th), (th, 0, sp.pi)))
print('weights', w, 'ratios', [w[m]/w[2] for m in range(3)])
res['weights 11/21, 3/7, 1/7; (2,1) shift = 3 x axial (2,2) shift'] = (w[0], w[1], w[2]) == (R(11,21), R(3,7), R(1,7)) and w[1]/w[2] == 3
# (4) second-order term of (J_K + dJ)^4 is 6 J_K^2 dJ^2
JK, dJ, e = sp.symbols('J_K dJ e')
res['(J_K + e dJ)^4 at O(e^2) = 6 J_K^2 dJ^2'] = sp.expand((JK + e*dJ)**4).coeff(e, 2) == 6*JK**2*dJ**2
# (5) linear prior pi(dA) = 8 dA on [0, 1/2]: CDF = 4 dA^2
dA, p = sp.symbols('dA p', positive=True)
cdf = sp.integrate(8*dA, (dA, 0, dA)); q = lambda pv: sp.solve(sp.Eq(cdf, pv), dA)[0]
print('prior: P(dA < 0.05) =', cdf.subs(dA, R(1,20)), '; median', float(q(R(1,2))), '; 5%', float(q(R(1,20))), '; 95%', float(q(R(19,20))))
res['prior mass below eps is 4 eps^2'] = cdf == 4*dA**2
# (6) toy: data from a source with delta A = 0 (one branch), fitted with the two-branch model of Eq. (1).
#     Noise-free expected log-likelihood -rho^2 ||h_model - h_true||^2 / (2 ||h_true||^2); one damped sinusoid with Q = 3.3,
#     branch 1 at the true frequency, branch 2 shifted by df2; priors: delta A linear or uniform on [0, 1/2], df2 uniform on [-4/5, 1].
Qf = 3.3; tau = Qf/np.pi; tt = np.linspace(0, 12*tau, 6001); dt = tt[1] - tt[0]
sig = lambda df: np.exp(-tt/tau)*np.cos(2*np.pi*(1 + df)*tt)
s0 = sig(0.0); n0 = np.sum(s0*s0)*dt
dAg = (np.arange(500) + 0.5)/1000; df2 = np.linspace(-0.8, 1.0, 1801)
mis = np.array([np.sum((sig(x) - s0)**2)*dt/n0 for x in df2])
def ul90(rho, prior):
    p = (np.exp(-0.5*rho**2*np.outer(dAg**2, mis))*prior[:, None]).sum(0); p /= p.sum()
    o = np.argsort(np.abs(df2)); return np.abs(df2)[o][np.searchsorted(np.cumsum(p[o]), 0.9)]
uls = {(rho, nm): ul90(rho, pr) for rho in (10, 20, 30) for nm, pr in (('linear', dAg), ('uniform', np.ones_like(dAg)))}
for key, val in uls.items(): print('toy: ringdown SNR %d, %s prior on delta A: 90%% upper limit on |df2| = %.2f' % (key + (val,)))
res['toy: one-branch data give a bound on the absent branch that tightens with SNR under the linear prior'] = \
    uls[(10, 'linear')] > uls[(20, 'linear')] > uls[(30, 'linear')] and all(uls[(r_, 'uniform')] > 0.7 for r_ in (10, 20, 30))
for k, v in res.items(): print(k, ':', v)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time() - T0))
```
