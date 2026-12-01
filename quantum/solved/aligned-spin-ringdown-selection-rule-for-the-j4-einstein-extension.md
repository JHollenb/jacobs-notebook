# An aligned-spin ringdown selection rule for the $J^4$ extension of Einstein gravity

## Abstract

Consider Einstein gravity extended by the single parity-even operator $\lambda J^4$, where $J=C_{abcd}{}^\star C^{abcd}$ is the Pontryagin density of the Weyl tensor. We prove a selection rule for the ringdown of a black hole formed by a binary whose spins are aligned with the orbital angular momentum. The equatorial reflection of Kerr is a symmetry of the theory and of such a binary, so only quasinormal modes that are even under it are excited, at every viewing angle. Among the $\ell=2$ modes these are the polar $(2,\pm2,n)$ and $(2,0,n)$ modes and the axial $(2,\pm1,n)$ modes. At order $\lambda a^2$ the $J^4$ term does not act on polar perturbations at all, so the observed $(2,2,0)$ pole is unshifted, and the whole shift of the observed quadrupole modes sits in the axial $(2,\pm1,0)$ pole: $\delta(M\omega)=(1.802324-1.329985i)\,\Lambda$ with $\Lambda=(\lambda/M^{14})(a/M)^2$. We derive this coefficient from the curvature, reduce it to a single computed response coefficient of the Regge–Wheeler equation, and give a short script that reproduces it. Because the $(2,2,0)$ pole is unshifted, it fixes the remnant mass and spin, which removes the degeneracy that lets a single shifted pole be absorbed into the remnant parameters. We also explain why an isospectrality search that places zero prior density on a vanishing second branch does not constrain this operator through aligned-spin events.

## Problem

Higher-derivative corrections to general relativity shift the quasinormal frequencies of black holes and, for parity-preserving corrections, break the degeneracy (isospectrality) between axial and polar perturbations [Cano, Fransen, Hertog, Maenaut 2023; Cano, Capuano, Franchini, Maenaut, Völkel 2024]. To test such a correction with a ringdown one must know which modes of an actual merger carry the shift, and one must separate the shift from the unknown remnant mass $M$ and spin $a$. With a single observed complex pole and $(M,a)$ free, a small shift of the pole can generically be absorbed into $(M,a)$.

We study the action

$$
S=\frac1{16\pi G}\int d^4x\sqrt{-g}\,\bigl(R+\lambda J^4\bigr),\qquad J=C_{abcd}{}^\star C^{abcd},\quad {}^\star C_{abcd}=\tfrac12\epsilon_{ab}{}^{ef}C_{efcd},
$$

to first order in $\lambda$ and leading order in the spin, and ask: which ringdown poles of an aligned-spin binary are shifted at order $\lambda a^2$, by how much, and does the answer remove the mass–spin degeneracy?

## Main result

Let $Z$ be the equatorial reflection $\theta\mapsto\pi-\theta$ of the Kerr spacetime in Boyer–Lindquist coordinates. Call a perturbation **mirror-even** or **mirror-odd** if $Z^\ast h=h$ or $Z^\ast h=-h$. Label quasinormal modes by $(\ell,m,n)$ and by their Regge–Wheeler type (axial or polar) at $a=0$, continued to small $a$.

**Theorem 1 (selection rule).**

1. $Z$ is a symmetry of the theory and of Kerr, and it commutes with $\partial_t$ and $\partial_\phi$. At each $m$ the quasinormal spectrum splits into mirror-even and mirror-odd sectors.
2. The mirror parity of a polar $(\ell,m)$ mode is $(-1)^{\ell+m}$ and that of an axial $(\ell,m)$ mode is $(-1)^{\ell+m+1}$.
3. A binary whose spins are parallel or antiparallel to the orbital angular momentum, with the orbit in the equatorial plane, excites only mirror-even modes of the remnant, at every viewing angle.
4. At order $\lambda a^2$ the correction to the quadratic action depends on the axial part of the perturbation only. The polar spectrum is unchanged at this order, and the axial spectrum is shifted.

Hence, for an aligned-spin event at order $\lambda a^2$: the observed modes with $\ell+m$ even, such as $(2,\pm2,n)$, $(2,0,n)$ and $(3,\pm3,n)$, are polar and unshifted; the observed modes with $\ell+m$ odd, such as $(2,\pm1,n)$ and $(3,\pm2,n)$, are axial and shifted. The shifted axial $(2,0,n)$ and $(2,\pm2,n)$ modes and the unshifted polar $(2,\pm1,n)$ modes are mirror-odd and are not excited.

**Proposition 2 (the coefficient, computed).** With $\Lambda=(\lambda/M^{14})(a/M)^2$ and $M,a$ the remnant mass and spin,

$$
\delta(M\omega_{2,\pm1,0})=(1.802324-1.329985\,i)\,\Lambda+O(\lambda a^3).
$$

The derivation reduces this to the closed form $-\tfrac{6561}{4}\,w_m\,(r_He_{24})\,\Lambda$, with $w_{\pm1}=3/7$ and one numerically computed Regge–Wheeler response coefficient $r_He_{24}=-0.0025638908+0.0018919664\,i$. The mirror-odd axial modes $(2,0,0)$ and $(2,\pm2,0)$ would shift by $(2.202840-1.625537i)\Lambda$ and $(0.600775-0.443328i)\Lambda$, but they are not excited in aligned-spin events.

**Corollary 3 (the unshifted pole fixes the remnant).** Let $f_{22}(\chi)=M\omega^{\rm Kerr}_{2,2,0}$ as a function of $\chi=a/M$, and suppose $\tfrac{d}{d\chi}\bigl(\operatorname{Im}f_{22}/\operatorname{Re}f_{22}\bigr)\ne0$. Then at order $\lambda a^2$ the measured $(2,2,0)$ pole determines $(M,\chi)$ locally uniquely, exactly as in general relativity. With $Z_1=1.802324-1.329985i$ and $r=M\bigl(\omega^{\rm obs}_{2,1,0}-\omega^{\rm Kerr}_{2,1,0}(M,\chi)\bigr)$,

$$
\Lambda=\frac{\operatorname{Re}(\bar Z_1r)}{|Z_1|^2},\qquad \operatorname{Im}(\bar Z_1r)=0\ \text{(consistency check)}.
$$

Without the unshifted pole, a single shifted pole $\omega_{2,1,0}$ with free $(M,\chi)$ can absorb $Z_1\Lambda$ whenever the corresponding Jacobian is nonzero.

**Remark 4 (isospectrality searches).** A search that models the observed $(2,2,0)$ ringdown as two branches with weights $1-\delta A$ and $\delta A$ and independent frequency shifts, with a prior density on $\delta A$ that vanishes at $\delta A=0$, places zero prior density on what $J^4$ predicts for an aligned-spin event at order $\lambda a^2$: the shifted branch has exactly zero amplitude. Such a search therefore does not constrain $J^4$ through aligned-spin events; see the Scope section.

## Setup and notation

- Units $G=c=1$ except where $G$ is displayed. The Kerr metric has mass $M$ and spin $a=\chi M$. Spatial indices $i,j$ refer to an orthonormal frame of a timelike unit vector field $u$; $E_{ij}=C_{aibj}u^au^b$ and $B_{ij}={}^\star C_{aibj}u^au^b$ are the electric and magnetic parts of the Weyl tensor.
- The two quadratic Weyl invariants satisfy $I_1+iI_2=48M^2/(r+ia\cos\theta)^6$ on Kerr, with $I_1=C_{abcd}C^{abcd}$ and $I_2={}^\star C_{abcd}C^{abcd}=J$ [Abdelqader, Lake, Eq. (A.2)]. We write $J_K$ for $J$ on Kerr.
- $J$ is a pseudoscalar: under an orientation-reversing diffeomorphism $\psi$ it obeys $J[\psi^\ast g]=-\psi^\ast J[g]$, because $\epsilon_{abcd}$ changes sign. $J^4$ is a true scalar.
- On Schwarzschild ($a=0$), with $f=1-2M/r$, $L_\ell=\ell(\ell+1)$ and $K_\ell=L_\ell(L_\ell-2)$, axial perturbations in Regge–Wheeler gauge are $\delta g_{aB}=h_a(t,r)S_B$, $a\in\{t,r\}$, with $S_B=\epsilon_B{}^C\nabla_CY_{\ell m}$ on the unit sphere. Put $A_a=h_a/r^2$, $F_{tr}=\partial_tA_r-\partial_rA_t$, and $\Psi=-2r^3F_{tr}/(L_\ell-2)$, the Cunningham–Price–Moncrief master function in the normalization of Martel and Poisson [Martel, Poisson 2005, Eq. (5.13)]. Polar perturbations are built from $Y_{\ell m}$, its gradient, and the sphere metric. We use real harmonics when writing actions and $X=\sqrt{K_\ell}\,\Psi$.
- The tortoise coordinate is $dr_\ast=dr/f$, and the axial (Regge–Wheeler) potential is $V_\ell=f\,(L_\ell/r^2-6M/r^3)$.
- **Parametrized response coefficients** [Cardoso, Kimura, Maselli, Berti, Macedo, McManus 2019]. If the tortoise-coordinate potential of the axial $\ell=2$ equation is changed by $\delta V=f\,\alpha_j(r_H/r)^j/r_H^2$, with $r_H=2M$ and a small constant $\alpha_j$, the fundamental frequency changes by $\alpha_je_j+O(\alpha_j^2)$. These authors tabulate $r_He_j$; for example $r_He_{10}=0.0036853+0.0065244i$ (their Table I).
- An **aligned-spin binary** is a binary of two black holes whose orbit lies in a plane and whose spins are parallel or antiparallel to the normal of that plane. We call that plane equatorial.

## Proof

**Lemma 1 (the mirror is a symmetry).** $Z:(t,r,\theta,\phi)\mapsto(t,r,\pi-\theta,\phi)$ is an orientation-reversing isometry of Kerr that commutes with $\partial_t$ and $\partial_\phi$. The action $S$ is invariant under all diffeomorphisms, including orientation-reversing ones. Hence $Z^\ast$ maps solutions to solutions and commutes with the linearized field operator about Kerr, which therefore preserves the mirror-even and mirror-odd subspaces at each $m$.

*Proof.* The Kerr metric depends on $\theta$ only through $\cos^2\theta$ and $\sin^2\theta$, and $Z$ has Jacobian determinant $-1$. $R$ and $J^4$ are true scalars, so $\sqrt{-g}(R+\lambda J^4)$ transforms as a density under every diffeomorphism. On Kerr, $J_K\propto a\cos\theta$ to leading order, which is odd under $Z$, consistent with $J$ being a pseudoscalar. $\square$

**Lemma 2 (mirror parity of the harmonics).** Under $Z$, polar perturbations of type $(\ell,m)$ are multiplied by $(-1)^{\ell+m}$ and axial ones by $(-1)^{\ell+m+1}$.

*Proof.* $Z$ fixes $t$ and $r$ and acts on the sphere as the reflection $\theta\mapsto\pi-\theta$. Since $P_\ell^m(-x)=(-1)^{\ell+m}P_\ell^m(x)$, $Z^\ast Y_{\ell m}=(-1)^{\ell+m}Y_{\ell m}$. Pullback commutes with $d$ and preserves the sphere metric, so every polar harmonic built from $Y$, $\nabla Y$ and the metric gets the same sign. The axial vector $S_B=\epsilon_B{}^C\nabla_CY$ also contains the sphere's volume form, which changes sign under the orientation-reversing $Z$, giving one more factor $-1$. The same holds for axial tensor harmonics. $\square$

**Lemma 3 (aligned-spin sources excite only mirror-even modes).** The spacetime of an aligned-spin binary is invariant under the reflection through the orbital plane. Its remnant perturbation is mirror-even, and every mirror-odd quasinormal mode has zero amplitude.

*Proof.* The reflection fixes positions and velocities in the plane. Spins are axial vectors, so a spin along the normal is unchanged by a reflection through the plane, while a polar vector along the normal would flip. The initial data are therefore invariant. By Lemma 1 the reflected spacetime solves the same equations with the same data. In general relativity uniqueness of the Cauchy development (up to diffeomorphism) gives invariance of the whole spacetime; for the $J^4$ term, treated perturbatively in $\lambda$ as an effective theory, each order is sourced by invariant lower-order fields, so invariance holds order by order. At late times the spacetime is the remnant black hole, which is invariant, plus a perturbation $h$ with $Z^\ast h=h$ in an adapted gauge. The linearized evolution commutes with $Z^\ast$ (Lemma 1), so the mirror-odd part $\tfrac12(h-Z^\ast h)=0$ of the perturbation evolves independently and is identically zero; every mirror-odd quasinormal mode therefore has zero excitation. This holds for the whole perturbation, hence at every viewing angle. $\square$

In the strain at infinity this is the familiar statement that, for mirror-symmetric sources, mass (polar) multipoles feed only the modes with $\ell+m$ even and current (axial) multipoles only those with $\ell+m$ odd, and $h_{\ell,-m}=(-1)^\ell h_{\ell m}^\ast$. Kidder derives this split for nonspinning circular orbits in post-Newtonian theory [Kidder 2008, Eqs. (77)–(78)]. Lemma 3 extends it to aligned spins and to the full nonlinear evolution.

**Lemma 4 (the order-$\lambda a^2$ term).** To first order in $\lambda$ and second order in $a$, the background is Kerr and the only correction to the quadratic action for perturbations is

$$
\delta S^{(2)}=\frac{6\lambda}{16\pi G}\int d^4x\sqrt{-g_S}\;J_K^2\,\bigl(J^{(1)}[h]\bigr)^2,
$$

where $J^{(1)}[h]$ is the linearization of $J$ about Schwarzschild and $J_K=\pm288M^2a\cos\theta/r^7$.

*Proof.* The field equations get a term from varying $\sqrt{-g}J^4$, which is proportional to $J^3$ and its derivatives, so the stationary solution is corrected only at order $\lambda a^3$. Expanding $\sqrt{-g}J^4$ to second order in $h$ gives $\sqrt{-g_K}\,[6J_K^2(J^{(1)})^2+4J_K^3J^{(2)}]+4(\sqrt{-g})^{(1)}J_K^3J^{(1)}+(\sqrt{-g})^{(2)}J_K^4$. Every term except the first is $O(a^3)$. In the first, $J_K^2=O(a^2)$, so $J^{(1)}$ and $\sqrt{-g_K}$ may be taken at $a=0$. Expanding $48M^2/(r+ia\cos\theta)^6$ to first order in $a$ gives $J_K=-288M^2a\cos\theta/r^7+O(a^3)$, and the overall sign does not matter because $J_K$ enters squared. $\square$

**Lemma 5 ($J^{(1)}$ on Schwarzschild).** For polar perturbations $J^{(1)}=0$. For an axial $(\ell,m)$ perturbation,

$$
J^{(1)}=\pm\frac{12M}{r^6}K_\ell\,\Psi\,Y_{\ell m}.
$$

*Proof.* Use $J=\pm16E_{ij}B^{ij}$, valid for any unit timelike $u$. On Schwarzschild $B=0$, so $J^{(1)}=\pm16\bar E_{ij}\,\delta B^{ij}$. In the static orthonormal frame $\bar E=\operatorname{diag}(-2,1,1)M/r^3$ and $\delta B$ is traceless at linear order, so $J^{(1)}=\mp48(M/r^3)\,\delta B_{\hat r\hat r}$.

*Polar.* The map $h\mapsto\delta B_{\hat r\hat r}[h]$ commutes with rotations, so for a polar $(\ell,m)$ perturbation $\delta B_{\hat r\hat r}=c(t,r)Y_{\ell m}$. Let $\Pi$ be the antipodal map $(\theta,\phi)\mapsto(\pi-\theta,\phi+\pi)$, an orientation-reversing isometry with $\Pi^\ast Y_{\ell m}=(-1)^\ell Y_{\ell m}$ and $\Pi^\ast h=(-1)^\ell h$ for polar $h$. Since $B$ is built with one $\epsilon$, $\delta B_{\hat r\hat r}[\Pi^\ast h]=-\Pi^\ast\delta B_{\hat r\hat r}[h]$. Then $(-1)^\ell cY=-(-1)^\ell cY$, so $c=0$.

*Axial.* Take the slicing $t=$ const with lapse $\sqrt f$ and shift $N_A=h_tS_A$. Its extrinsic curvature has the mixed component $K_{rA}=\frac1{2\sqrt f}\bigl(\partial_th_r-\partial_rh_t+\tfrac2rh_t\bigr)S_A=\frac{r^2}{2\sqrt f}F_{tr}S_A$, using the Christoffel symbols $\Gamma^C{}_{rA}=\delta^C_A/r$. In vacuum the magnetic Weyl tensor of the slice normal is $B_{ij}=\epsilon_{(i}{}^{kl}D_kK_{j)l}$, up to a sign convention. For $ij=rr$ the symmetric parts of $D_AK_{Br}$ drop out under $\epsilon^{AB}$, and with $\epsilon_r{}^{\theta\phi}=1/(\sqrt f\,r^2\sin\theta)$ and the sphere identity $\hat\epsilon^{AB}\nabla_AS_B=-\nabla^2Y=L_\ell Y$,

$$
\delta B_{\hat r\hat r}=f\,\delta B_{rr}=\frac{L_\ell}{2}F_{tr}Y_{\ell m}.
$$

Substituting $F_{tr}=-(L_\ell-2)\Psi/(2r^3)$ gives the formula. $\square$

*Normalization check.* The slow-rotation Kerr metric is an $\ell=1$ axial perturbation of Schwarzschild, $g_{t\phi}=-2Ma\sin^2\theta/r$. With $Y=\cos\theta$ one has $S_\phi=\sin^2\theta$, so $h_t=-2Ma/r$, $A_t=-2Ma/r^3$, $F_{tr}=-6Ma/r^4$, and Lemma 5's intermediate formula gives $J=\mp48(M/r^3)\cdot\tfrac22F_{tr}\cos\theta=\pm288M^2a\cos\theta/r^7$. This agrees with the exact Kerr invariant of Lemma 4, which confirms the combined normalization of $J=\pm16E\cdot B$ and the 3+1 expression for $B$.

**Lemma 6 (no polar shift at order $\lambda a^2$).** By Lemmas 4 and 5, $\delta S^{(2)}$ depends on $h$ only through its axial part at $a=0$. So the polar–polar and polar–axial blocks of the quadratic action are those of general relativity at this order. A polar mode is a simple, isolated eigenvalue in its mirror sector at fixed $m$ (the other members of the sector have different $\ell$ and different frequencies), so its first-order shift is the matrix element of the perturbation in the unperturbed mode. That mode's axial components are $O(a)$, and $\delta S^{(2)}$ is quadratic in them, so the shift vanishes at order $\lambda a^2$. $\square$

This proves item 4 of Theorem 1; items 1 to 3 are Lemmas 1 to 3.

**Lemma 7 (the axial potential).** For one real axial harmonic, the order-$\lambda a^2$ correction to the axial potential is

$$
\delta V^{(m)}_{\ell\ell}=-D\,\lambda M^6a^2\,K_\ell\,w_{\ell m}\,\frac{f}{r^{24}},\qquad D=48\,(288\cdot12)^2,\qquad w_{\ell m}=\langle Y_{\ell m},\cos^2\theta\,Y_{\ell m}\rangle,
$$

and $w_{2m}=(11-2m^2)/21$. The angular factor $\cos^2\theta$ also couples $\ell$ to $\ell\pm2$ at the same $m$.

*Proof.* The axial sector of the quadratic Einstein–Hilbert action, written for $X=\sqrt{K_\ell}\Psi$ of one real harmonic, is $\tfrac1{128\pi G}\int dt\,dr_\ast\,[\dot X^2-(\partial_{r_\ast}X)^2-V_\ell X^2]$. The overall factor is fixed by requiring that the canonical energy flux $2c\dot X^2$ of an action $c\int(\dot X^2-X'^2)$ equal the radiated power $\tfrac1{64\pi}K_\ell\dot\Psi^2$ per real harmonic [Martel, Poisson 2005, Eq. (6.16)]. The correction $\delta S^{(2)}$ depends on the axial field only through $F_{tr}$. The axial Einstein–Hilbert Lagrangian in Regge–Wheeler gauge has the form $c_\ell\bigl[\tfrac{r^4}2F_{tr}^2+(\text{terms quadratic in }A_t,A_r\text{ without derivatives})\bigr]$ for a constant $c_\ell$. In its first-order form, $\tfrac{r^4}2F^2$ is replaced by $PF-P^2/(2r^4)$, and eliminating the vector potential instead of the auxiliary $P$ gives the action for the master variable, with $P\propto r^4F\propto r\Psi$. A small change $\tfrac{r^4}2\varepsilon F^2$ of the $F^2$ coefficient becomes $+\varepsilon P^2/(2r^4)$ to first order, which is the same functional evaluated on the unperturbed relation $P=r^4F$. So $\delta S^{(2)}$ enters the master action as the same functional of $X$. With $(J^{(1)})^2=144M^2K_\ell X^2Y^2/r^{12}$, $J_K^2=288^2M^4a^2\cos^2\theta/r^{14}$, $\sqrt{-g_S}\,d^4x=r^2\,dt\,dr\,d\Omega$ and $dr=f\,dr_\ast$,

$$
\delta S^{(2)}=\frac{6\cdot288^2\cdot144\,\lambda M^6a^2K_\ell w_{\ell m}}{16\pi G}\int dt\,dr_\ast\frac{f}{r^{24}}X^2\equiv-\frac1{128\pi G}\int dt\,dr_\ast\,\delta V\,X^2,
$$

so $\delta V=-\tfrac{128\cdot6}{16}\,288^2\cdot144\,\lambda M^6a^2K_\ell w_{\ell m}f/r^{24}$, which is the stated $D=48\cdot(288\cdot12)^2$. For $\ell=2$, $\langle\cos^2\theta\rangle_{\ell m}=\tfrac13+\tfrac23\frac{L_\ell-3m^2}{(2\ell-1)(2\ell+3)}$ gives $(11-2m^2)/21$. $\square$

**Proof of Proposition 2.** The diagonal part of Lemma 7 at $\ell=2$ has the parametrized form $f\alpha_{24}(r_H/r)^{24}/r_H^2$ with $r_H=2M$ and $\alpha_{24}=-D K_2 w_m\,\lambda M^6a^2(2M)^{-22}$. Since $\lambda M^6a^2=\Lambda M^{22}$ and $DK_2/2^{22}=6561/2$, $\alpha_{24}=-\tfrac{6561}2w_m\Lambda$. The couplings to $\ell=4$ enter an isolated $\ell=2$ frequency only at second order, because the unperturbed $\ell=2$ and $\ell=4$ frequencies differ. The $(2,\pm1,0)$ mode is simple and isolated in its mirror sector, so to first order $\delta\omega=\alpha_{24}e_{24}$ and $M\delta\omega=\alpha_{24}(r_He_{24})/2=-\tfrac{6561}4w_m(r_He_{24})\Lambda$. With the computed $r_He_{24}=-0.0025638908+0.0018919664i$ and $w_{\pm1}=3/7$ this is $\tfrac{19683}{28}(0.0025638908-0.0018919664i)\Lambda=(1.802324-1.329985i)\Lambda$. The values $w_0=11/21$ and $w_{\pm2}=1/7$ give the other two entries. $\square$

**Proof of Corollary 3.** Write $\omega^{\rm Kerr}_{2,2,0}=f_{22}(\chi)/M$. As a map $(M,\chi)\mapsto\mathbb C\cong\mathbb R^2$ its Jacobian columns are $-f_{22}/M^2$ and $f'_{22}/M$, whose real determinant is $-\operatorname{Im}(\bar f_{22}f'_{22})/M^3$. This is nonzero exactly when the phase of $f_{22}$, equivalently $\operatorname{Im}f_{22}/\operatorname{Re}f_{22}$, varies with $\chi$, and then the inverse function theorem gives local invertibility. By Theorem 1 the measured $(2,2,0)$ pole equals the Kerr pole up to $O(\lambda a^3)$, so it fixes $(M,\chi)$ as in general relativity. Then $r=Z_1\Lambda+O(\lambda a^3)$ with $\Lambda$ real, which gives the formula and the check. For the last sentence, if only $\omega_{2,1,0}$ is used, the same Jacobian argument for $f_{21}$ shows that a change $(\delta M,\delta\chi)$ of order $\Lambda$ reproduces any shift $Z_1\Lambda/M$. $\square$

The Kerr $(2,2,0)$ quality factor increases monotonically with spin in the numerical fit $Q_{220}=0.7000+1.4187(1-\chi)^{-0.4990}$ of Berti, Cardoso and Will [Berti, Cardoso, Will 2006, Eq. (E2) and its $\ell=2$ table], so the condition of Corollary 3 holds in practice; we did not prove it.

## Checks and worked example

**Numbers.** The script below (well under one second) does four things.

1. It solves the Regge–Wheeler equation for $s=2$, $\ell=2$ with $r_H=1$ by a Chebyshev collocation in $x=1-r_H/r\in[0,1]$. It writes $\psi=(r-1)^{-i\omega}r^{2i\omega}e^{i\omega(r-1)}u(x)$, which makes $u$ regular at both ends exactly for quasinormal frequencies. The equation for $u$ is
   $$
   x(1-x)^2u''+\bigl[(1-x)(1-3x)+2i\omega(-1+4x-2x^2)\bigr]u'+\bigl[-(L_\ell-3(1-x))+4i\omega(1-x)+4\omega^2(2-x)-\alpha_j(1-x)^{j-2}\bigr]u=0,
   $$
   a quadratic eigenvalue problem in $\omega$. It computes $e_j=d\omega/d\alpha_j$ at $\alpha_j=0$ from the left and right eigenvectors of the linearized pencil.
2. It checks the leading coefficient $288$ of $J_K$ from $I_1+iI_2=48M^2/(r+ia\cos\theta)^6$.
3. It checks $w_{2m}=(11-2m^2)/21$ by Gauss–Legendre quadrature.
4. It assembles the three shifts.

Output, with the error control visible in the agreement across collocation sizes:

| Quantity | Value |
| --- | --- |
| $r_H\omega_0$, $\ell=2$ axial fundamental | $0.7473433688-0.1779246314i$ at $N=30,40,50$ |
| $r_He_{10}$ (control; tabulated $0.0036853+0.0065244i$) | $0.0036853144+0.0065244445i$ |
| $r_He_{24}$ | $-0.002563890761+0.001891966419i$, stable to $3\times10^{-12}$ across $N=30,40,50$ |
| $J_K/(M^2a\cos\theta/r^7)$ at $a=10^{-4}$ | $287.99999992$ |
| $\alpha_{24}/\Lambda$ for $\lvert m\rvert=0,1,2$ | $-24057/14$, $-19683/14$, $-6561/14$ |
| $M\delta\omega/\Lambda$ for $\lvert m\rvert=0,1,2$ | $2.202840-1.625537i$, $1.802324-1.329985i$, $0.600775-0.443328i$ |
| Mirror parity of the axial mode, $\lvert m\rvert=0,1,2$ | odd, even, odd |

```python
import numpy as np, scipy.linalg as sl
from fractions import Fraction as Fr

def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N); c = np.hstack([2, np.ones(N - 1), 2]) * (-1) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T; D = np.outer(c, 1 / c) / (X - X.T + np.eye(N + 1))
    return D - np.diag(D.sum(1)), x

def response(js, N=40, ell=2, target=0.747343 - 0.177925j):
    """Regge-Wheeler (s=2) QNM with r_H=1 on x=1-1/r in [0,1]; returns omega and d(omega)/d(alpha_j)."""
    D, t = cheb(N); x = (1 - t) / 2; D = -2 * D; D2 = D @ D; L = ell * (ell + 1)
    A0 = np.diag(x * (1 - x) ** 2) @ D2 + np.diag((1 - x) * (1 - 3 * x)) @ D - np.diag(L - 3 * (1 - x))
    A1 = np.diag(2j * (-1 + 4 * x - 2 * x ** 2)) @ D + np.diag(4j * (1 - x))
    A2 = np.diag(4 * (2 - x)).astype(complex)
    n = N + 1; Z = np.zeros((n, n)); I = np.eye(n)
    A = np.block([[Z, I], [-A0, -A1]]); B = np.block([[I, Z], [Z, A2]])
    w, vl, vr = sl.eig(A, B, left=True, right=True); k = np.nanargmin(abs(w - target))
    y, v = vl[:, k], vr[:, k]; out = {}
    for j in js:   # delta V = alpha f (r_H/r)^j / r_H^2  ->  -alpha (1-x)^(j-2) in the u-equation
        dA = np.zeros((2 * n, 2 * n), complex); dA[n:, :n] = np.diag((1 - x) ** (j - 2))
        out[j] = (y.conj() @ dA @ v) / (y.conj() @ B @ v)
    return w[k], out

for N in (30, 40, 50):
    w0, e = response((10, 24), N)
    print("N=%d  r_H*omega0=%.10f%+.10fi  r_H*e10=%.10f%+.10fi  r_H*e24=%.12f%+.12fi"
          % (N, w0.real, w0.imag, e[10].real, e[10].imag, e[24].real, e[24].imag))
e24 = response((24,), 40)[1][24]

M, r, c = 1.0, 7.3, 0.41      # I1 + i I2 = 48 M^2 / (r + i a cos(theta))^6, I2 = C.*C
for a in (1e-3, 1e-4):
    J = -48 * np.imag(M**2 / (r + 1j * a * c) ** 6)
    print("J_K / (M^2 a cos(theta)/r^7) at a=%g: %.8f" % (a, J / (M**2 * a * c / r**7)))

# angular weights <Y_2m| cos^2 theta |Y_2m> = (11 - 2 m^2)/21 by Gauss-Legendre in mu = cos(theta)
mu, wq = np.polynomial.legendre.leggauss(20)
for m, Y2 in ((0, (3 * mu**2 - 1) ** 2), (1, (1 - mu**2) * mu**2), (2, (1 - mu**2) ** 2)):
    print("m=%d  <cos^2> = %.12f  (11-2m^2)/21 = %.12f" % (m, (wq * Y2 * mu**2).sum() / (wq * Y2).sum(),
                                                          (11 - 2 * m * m) / 21))

# assemble the coefficient: delta V = -D lambda M^6 a^2 K w f / r^24, D = 48 (288*12)^2, K = L(L-2) = 24
D = 48 * (288 * 12) ** 2; K = 24
for m in (0, 1, 2):
    w = Fr(11 - 2 * m * m, 21)
    alpha24 = -Fr(D * K, 2 ** 22) * w            # per Lambda = (lambda/M^14)(a/M)^2, with r_H = 2M
    shift = float(alpha24) * e24 / 2              # M delta omega = alpha24 * (r_H e24) / 2
    print("|m|=%d  alpha24/Lambda = %s  M*delta(omega)/Lambda = %.6f%+.6fi" % (m, alpha24, shift.real, shift.imag))
```

**Worked inversion.** Suppose an aligned-spin event gives a $(2,2,0)$ pole consistent with Kerr at $(M,\chi)$ and a $(2,1,0)$ residual $r=M(\omega^{\rm obs}_{210}-\omega^{\rm Kerr}_{210})$. Corollary 3 gives $\Lambda=\operatorname{Re}(\bar Z_1r)/|Z_1|^2=(1.802324\operatorname{Re}r-1.329985\operatorname{Im}r)/5.017230$, and requires $1.802324\operatorname{Im}r+1.329985\operatorname{Re}r\approx0$ within errors. Then $\lambda=\Lambda M^{14}/\chi^2$. Because $\lambda^{1/14}$ scales with the remnant mass, a fractional frequency bound translates into a length bound set mainly by $GM_f/c^2$.

## Scope and remarks

- **What is proved and what is computed.** Theorem 1 is proved. The coefficient in Proposition 2 is derived up to one numerical input, $r_He_{24}$, which we computed with the script above and which the same code checks against the published $r_He_{10}$. Two normalizations are taken from the literature and cross-checked: the 3+1 expression for $B_{ij}$ together with $J=\pm16E\cdot B$, checked against the exact Kerr invariant, and the axial action normalization, taken from the Martel–Poisson energy flux.
- **Order of validity.** Everything is first order in $\lambda$ and leading order in spin. The polar modes may shift at order $\lambda a^3$ or higher; that coefficient is not computed. The slow-spin expansion has no error bound here at the spins typical of binary-black-hole remnants, $\chi\approx0.7$. Lower-spin remnants, for example from unequal-mass binaries with small spins, are where Proposition 2 applies directly.
- **What is known.** Higher-derivative shifts of Kerr quasinormal modes and the breaking of axial–polar isospectrality are computed by Cano and collaborators for the effective field theory of gravity up to eight derivatives [Cano et al. 2023; Cano et al. 2024]. $J^4$ is of degree eight in curvature and lies outside that truncation. The mirror selection of mode content for symmetric binaries is the standard mass/current multipole split [Kidder 2008]. What we did not find in the literature is the combination: the statement that, at order $\lambda a^2$, the $J^4$ shift of aligned-spin ringdowns sits entirely in the $\ell+m$ odd modes, with the $(2,2,0)$ pole unshifted and usable as a calibrator.
- **Generality of the selection.** Items 1 to 3 of Theorem 1 hold for any correction whose action is invariant under orientation reversal, possibly combined with a sign flip of pseudoscalar fields. Item 4 and Proposition 2 are specific to $J^4$. For genuinely parity-violating operators the modes have no definite parity [Cano et al. 2023] and the rule does not apply.
- **The isospectrality search of Chung, Dyer, Kinowski and Moore.** These authors search for a splitting of the $(2,2,0)$ mode by modelling the waveform as a weighted sum, with weights $1-\delta A$ and $\delta A$, of two otherwise identical inspiral–merger–ringdown waveforms whose $(2,2,0)$ frequencies and damping times carry independent fractional shifts. The splitting is $\Delta f=|\delta f^{(1)}-\delta f^{(2)}|$. They take $\delta A\in[0,1/2]$ with prior density proportional to $\delta A$, motivated by the argument that seeing only one perturbation type requires fine-tuned angles, and report a combined 90% upper limit $\Delta f<28.5\%$; they map their limits onto several theories, not including $J^4$ [Chung, Dyer, Kinowski, Moore 2026].
  - For an aligned-spin source in any theory that is invariant under orientation reversal, Lemma 3 shows that the mirror-odd member of the $(2,2)$ pair is not excited at all. One perturbation type is then seen because of an exact symmetry, not because of fine tuning. For $J^4$ at order $\lambda a^2$ the excited polar branch is unshifted and the shifted axial branch has $\delta A=0$ exactly.
  - At $\delta A=0$ the likelihood does not depend on the second branch's shift, so $\Delta f$ is not constrained by the data, and the prior density at that point is zero. A limit on $\Delta f$ obtained this way from aligned-spin events does not translate into a limit on $J^4$.
  - This is a statement about applicability, not an error in their analysis. Their prior is a reasonable agnostic choice for generic orientations and for theories in which both branches are excited. Real binaries are only approximately aligned. For precessing events the mirror-odd amplitude is set by the precession geometry, so for $J^4$ the prior on $\delta A$ would have to be replaced by that geometric amplitude event by event. We did not check which of their events show measurable precession. In addition, $\Lambda$ scales as $M_f^{-14}$, so a combined fractional limit that assumes a common splitting does not map to a single $\lambda$.
- **No observational bound is claimed.** We use no data. A bound on $\lambda$ needs a resolved $(2,1,0)$ deviation posterior from a nearly mirror-symmetric, low-spin event, analysed with the $(2,2,0)$ deviation fixed to zero, together with a bound on the neglected spin orders.

## References

1. P. A. Cano, K. Fransen, T. Hertog, S. Maenaut, "Quasinormal modes of rotating black holes in higher-derivative gravity," arXiv:2307.07431.
2. P. A. Cano, L. Capuano, N. Franchini, S. Maenaut, S. H. Völkel, "Higher-derivative corrections to the Kerr quasinormal mode spectrum," arXiv:2409.04517.
3. A. K.-W. Chung, R. Dyer, T. Kinowski, C. J. Moore, "Black hole fine structure," arXiv:2610.18989.
4. L. E. Kidder, "Using full information when computing modes of post-Newtonian waveforms from inspiralling compact binaries in circular orbit," Phys. Rev. D 77, 044016 (2008), arXiv:0710.0614.
5. V. Cardoso, M. Kimura, A. Maselli, E. Berti, C. F. B. Macedo, R. McManus, "Parametrized black hole quasinormal ringdown: Decoupled equations for nonrotating black holes," Phys. Rev. D 99, 104077 (2019), arXiv:1901.01265.
6. K. Martel, E. Poisson, "Gravitational perturbations of the Schwarzschild spacetime: A practical covariant and gauge-invariant formalism," Phys. Rev. D 71, 104003 (2005), arXiv:gr-qc/0502028.
7. M. Abdelqader, K. Lake, "Invariant characterization of the Kerr spacetime: Locating the horizon and measuring the mass and spin of rotating black holes using curvature invariants," arXiv:1412.8757.
8. E. Berti, V. Cardoso, C. M. Will, "Gravitational-wave spectroscopy of massive black holes with the space interferometer LISA," Phys. Rev. D 73, 064030 (2006), arXiv:gr-qc/0512160.
