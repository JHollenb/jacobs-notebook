# Yunes and Sopuerta (arXiv:0712.1028), Eqs. (29)–(30): the linearized Pontryagin density of an axial perturbation of Schwarzschild

## Abstract

Eq. (30) of N. Yunes and C. F. Sopuerta, *Perturbations of Schwarzschild black holes in Chern–Simons modified gravity*, gives the Pontryagin density of a perturbed Schwarzschild black hole at first order as ${}^*RR=-\frac{24M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\Psi_{\rm CPM}Y$. With the paper's own definitions the coefficient is 12, not 24. Those definitions are ${}^*RR=\tfrac12R_{\alpha\beta\gamma\delta}\eta^{\alpha\beta\mu\nu}R^{\gamma\delta}{}_{\mu\nu}$ (its Eq. (2)), the axial perturbation $g_{tA}=h_tS_A$, $g_{rA}=h_rS_A$ with $\eta_{\theta\varphi}=\sin\theta$ (Eqs. (16), (18)), and the Cunningham–Price–Moncrief function of Eq. (21). The factor of 2 is already present in Eq. (29), from which Eq. (30) follows, and it carries into the scalar-field source of Eq. (B2), where 6 should be 3. This is an error and not a choice of convention. The overall sign depends on the orientation of $\eta$, but no normalization stated in the paper gives 24; the printed value is what Eq. (2) would give without its factor $\tfrac12$. Three independent derivations give 12. The first goes through the magnetic part of the Weyl tensor. The second uses the slowly rotating Kerr metric, an $\ell=1$ axial perturbation whose exact Pontryagin density is known in closed form. The third is a direct tensor computation for arbitrary $h_t(t,r)$ and $h_r(t,r)$. Two later papers on dynamical Chern–Simons gravity print coefficients, 6 and $576\pi$, that require the corrected value. The paper's conclusion that the Pontryagin constraint forces $\Psi_{\rm CPM}=0$ is unaffected, because that constraint is homogeneous.

## 1. The published equation

**Source.** N. Yunes and C. F. Sopuerta, *Perturbations of Schwarzschild black holes in Chern–Simons modified gravity*, arXiv:0712.1028v1 (the only arXiv version), published as Phys. Rev. D **77**, 064007 (2008), DOI [10.1103/PhysRevD.77.064007](https://doi.org/10.1103/PhysRevD.77.064007). Equation numbers are those of arXiv v1. Crossref metadata for the DOI lists no erratum or update. The typeset journal article could not be accessed for this note.

### 1.1 Notation

- The background is Schwarzschild, $ds^2=-f\,dt^2+f^{-1}dr^2+r^2d\Omega^2$ with $f=1-2M/r$. Indices $A,B\in\{t,r\}$ and $a,b\in\{\theta,\varphi\}$.
- The Pontryagin density is defined in Eq. (2) of [YS]:

$${}^*R\,R:=R_{\alpha\beta\gamma\delta}{}^*R^{\alpha\beta\gamma\delta}=\frac12R_{\alpha\beta\gamma\delta}\,\eta^{\alpha\beta\mu\nu}R^{\gamma\delta}{}_{\mu\nu},\qquad\text{(YS 2)}$$

where $\eta^{\alpha\beta\mu\nu}$ is the Levi-Civita tensor. A footnote states that the dual is taken on the second index pair and that the results do not depend on this choice.
- Axial perturbations are $h_{\mu\nu}^{{\rm a},\ell m}$ with $h_{Aa}=h_A^{\ell m}S_a^{\ell m}$ and $h_{ab}=H^{\ell m}S_{ab}^{\ell m}$ (Eq. (16)). The vector harmonic is $S_a^{\ell m}=\eta_a{}^bY^{\ell m}_{:b}$, with $\eta_{\theta\varphi}=\sin\theta$ (Eq. (18)). The Regge–Wheeler gauge sets $H^{\ell m}=0$ (Eq. (23)).
- The Cunningham–Price–Moncrief function is (Eq. (21))

$$\Psi^{\ell m}_{\rm CPM}=-\frac{r}{\lambda_\ell}\Big(h^{\ell m}_{r,t}-h^{\ell m}_{t,r}+\frac2rh^{\ell m}_t\Big),\qquad\lambda_\ell=\frac{(\ell+2)(\ell-1)}{2}.\qquad\text{(YS 21)}$$

### 1.2 The equations

Eqs. (29) and (30) of [YS] read

$${}^*R\,R=\frac{96M}{r^6}\Big[h^{\ell m}_t+\frac r2\big(h^{\ell m}_{r,t}-h^{\ell m}_{t,r}\big)\Big]\ell(\ell+1)\,Y^{\ell m},\qquad\text{(YS 29)}$$

$${}^*R\,R=-\frac{24M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\,\Psi^{\ell m}_{\rm CPM}\,Y^{\ell m}.\qquad\text{(YS 30)}$$

(YS 30) follows from (YS 29) and (YS 21): $h_t+\frac r2(h_{r,t}-h_{t,r})=-\tfrac12\lambda_\ell\Psi_{\rm CPM}$, and $\lambda_\ell\,\ell(\ell+1)=\tfrac12(\ell+2)!/(\ell-2)!$. So the two equations carry the same factor.

(YS 30) is then used as the source of the scalar-field equation, Eq. (73) of [YS], whose left side is $\epsilon\,\tfrac14\delta({}^*RR)$. Its harmonic decomposition, Eq. (B2) of [YS], has right side $\frac{6M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\Psi^{\ell m}_{\rm CPM}$, which is $\tfrac14$ of the coefficient in (YS 30).

## 2. The issue

With the definitions of Sec. 1.1, the first-order Pontryagin density of an axial perturbation of Schwarzschild is half of (YS 29) and (YS 30). Its sign depends on the orientation of $\eta$ and is not at issue here.

The factor of 2 is not a matter of convention. Each convention that could affect the normalization is fixed in the paper:

- the factor $\tfrac12$ in (YS 2) is explicit;
- the choice of index pair for the dual does not matter in vacuum, as the footnote to (YS 2) says;
- the normalizations of $Y$ and $S_a$ do not matter, because (YS 29) is linear in $h_AS_a$. The slowly rotating Kerr test (Sec. 4.4) involves only the metric component $g_{t\varphi}$, so it does not depend on them either;
- the normalization of $\Psi_{\rm CPM}$ does not enter (YS 29).

No stated convention produces 24. The printed coefficient is what one obtains from $R_{\alpha\beta\gamma\delta}\eta^{\alpha\beta\mu\nu}R^{\gamma\delta}{}_{\mu\nu}$, that is, from (YS 2) without its factor $\tfrac12$.

## 3. Corrected form

**Corrected Eqs. (29)–(30).** With the definitions of [YS], and with the orientation $\eta^{tr\theta\varphi}=-1/\sqrt{-g}$, for which the sign agrees with the printed one,

$$\boxed{{}^*R\,R=\frac{48M}{r^6}\Big[h^{\ell m}_t+\frac r2\big(h^{\ell m}_{r,t}-h^{\ell m}_{t,r}\big)\Big]\ell(\ell+1)\,Y^{\ell m}=-\frac{12M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\,\Psi^{\ell m}_{\rm CPM}\,Y^{\ell m}}$$

The right side of Eq. (B2) becomes $\frac{3M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\Psi^{\ell m}_{\rm CPM}$.

## 4. Derivation

Because ${}^*RR$ is a scalar and rotations act on each $\ell$ multiplet, it suffices to take $m=0$. Then $Y$ depends on $\theta$ only, $S_\theta=\eta_\theta{}^\varphi Y_{,\varphi}=0$ and $S_\varphi=\eta_\varphi{}^\theta Y_{,\theta}=-\sin\theta\,\partial_\theta Y$. The only perturbed components are $h_{t\varphi}=h_tS_\varphi$ and $h_{r\varphi}=h_rS_\varphi$. They are off-diagonal, so $\sqrt{-g}=r^2\sin\theta$ is unchanged at first order. Write

$$F_{tr}=\partial_t\Big(\frac{h_r}{r^2}\Big)-\partial_r\Big(\frac{h_t}{r^2}\Big)=\frac{1}{r^2}\Big(h_{r,t}-h_{t,r}+\frac2rh_t\Big),\qquad r^3F_{tr}=2\Big[h_t+\frac r2(h_{r,t}-h_{t,r})\Big]=-\lambda_\ell\Psi_{\rm CPM}.$$

### 4.1 The Pontryagin density in terms of $E$ and $B$

The Pontryagin density equals that of the Weyl tensor, ${}^*RR={}^*CC$, in any spacetime, as the footnote to (YS 2) also notes. In an orthonormal frame with $e_0$ timelike, define $E_{ij}=C_{0i0j}$, $B_{ij}=\tfrac12\epsilon_{jkl}C_{0ikl}$, and the dual ${}^*C_{abcd}=\tfrac12\eta_{cd}{}^{ef}C_{abef}$, with $\eta_{0jkl}=\epsilon_{jkl}$. Counting the index positions where 0 appears gives $C_{abcd}C^{abcd}=4E^2-8B^2+4E^2=8(E^2-B^2)$, and by polarization $X_{abcd}Y^{abcd}=8(E_X\!\cdot\!E_Y-B_X\!\cdot\!B_Y)$ for any two tensors with the symmetries of a Weyl tensor. For the dual, $E_{{}^*C}=\tfrac12\epsilon_{jkl}C_{0ikl}=B$, and $B_{{}^*C}=\tfrac12\epsilon_{jkl}\cdot\tfrac12\eta_{kl}{}^{ef}C_{0ief}=-E$, using $\eta_{kl}{}^{0m}=-\epsilon_{mkl}$. Hence

$${}^*RR=C_{abcd}{}^*C^{abcd}=8\big(E\!\cdot\!B-B\!\cdot\!(-E)\big)=16\,E_{ij}B_{ij},\qquad\text{(a)}$$

with the sign set by the orientation.

### 4.2 Reduction to one curvature component

In the static frame $e_{\hat t}=f^{-1/2}\partial_t$, $e_{\hat r}=f^{1/2}\partial_r$, $e_{\hat\theta}=r^{-1}\partial_\theta$, $e_{\hat\varphi}=(r\sin\theta)^{-1}\partial_\varphi$, the background has $E^{(0)}=\frac{M}{r^3}{\rm diag}(-2,1,1)$ in the order $(\hat r,\hat\theta,\hat\varphi)$, and $B^{(0)}=0$. At first order, (a) gives $\delta({}^*RR)=16\,E^{(0)}_{ij}\delta B_{ij}$. The trace $\delta B_{ii}=\tfrac12\epsilon_{ikl}\delta C_{0ikl}$ vanishes by the cyclic identity, so $E^{(0)}_{ij}\delta B_{ij}=\frac{M}{r^3}(-2\delta B_{\hat r\hat r}+\delta B_{\hat\theta\hat\theta}+\delta B_{\hat\varphi\hat\varphi})=-\frac{3M}{r^3}\delta B_{\hat r\hat r}$, and

$$\delta({}^*RR)=-\frac{48M}{r^3}\,\delta B_{\hat r\hat r},\qquad\delta B_{\hat r\hat r}=\delta C_{\hat t\hat r\hat\theta\hat\varphi}=\delta R_{\hat t\hat r\hat\theta\hat\varphi}=\frac{\delta R_{tr\theta\varphi}}{r^2\sin\theta}.\qquad\text{(b)}$$

Three facts are used in (b). First, $C_{\hat t\hat r\hat\theta\hat\varphi}=R_{\hat t\hat r\hat\theta\hat\varphi}$, because the Ricci terms of the Weyl decomposition involve $g_{t\theta},g_{t\varphi},g_{r\theta},g_{r\varphi}$, which vanish in the background. Second, perturbing the orthonormal frame does not change $R_{\hat t\hat r\hat\theta\hat\varphi}$ at first order. The background Riemann tensor in the static frame is nonzero only when its two index pairs are the same pair, and a first-order change of one leg (which mixes $\hat t$ or $\hat r$ with $\hat\varphi$) cannot produce such a component from $(\hat t\hat r\hat\theta\hat\varphi)$. Third, $\sqrt{f\cdot f^{-1}}=1$ in the frame factors.

### 4.3 The component $\delta R_{tr\theta\varphi}$

Use $R_{abcd}=\tfrac12(\partial_b\partial_cg_{ad}+\partial_a\partial_dg_{bc}-\partial_a\partial_cg_{bd}-\partial_b\partial_dg_{ac})+\Gamma^e{}_{bc}\Gamma_{e,ad}-\Gamma^e{}_{bd}\Gamma_{e,ac}$, with $\Gamma_{e,ad}=g_{ef}\Gamma^f{}_{ad}$ and $(a,b,c,d)=(t,r,\theta,\varphi)$.

- **Second derivatives.** For $m=0$, with $h_{r\theta}=h_{t\theta}=0$, they give $\tfrac12(\partial_r\partial_\theta h_{t\varphi}-\partial_t\partial_\theta h_{r\varphi})=\tfrac12\,\partial_\theta S_\varphi\,(h_{t,r}-h_{r,t})$.
- **The first product.** $\Gamma^e{}_{r\theta}\Gamma_{e,t\varphi}$: the background $\Gamma_{e,t\varphi}$ vanishes for every $e$, so only $\Gamma^\theta{}_{r\theta}=1/r$ times $\delta\Gamma_{\theta,t\varphi}=\tfrac12(\partial_th_{\theta\varphi}+\partial_\varphi h_{\theta t}-\partial_\theta h_{t\varphi})=-\tfrac12\partial_\theta h_{t\varphi}$ survives.
- **The second product.** $-\Gamma^e{}_{r\varphi}\Gamma_{e,t\theta}$: similarly only $-\Gamma^\varphi{}_{r\varphi}\,\delta\Gamma_{\varphi,t\theta}=-\frac1r\cdot\tfrac12\partial_\theta h_{t\varphi}$ survives.

The two products sum to $-\frac1rh_t\,\partial_\theta S_\varphi$. With the Legendre equation $\frac{1}{\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta Y)=-\ell(\ell+1)Y$, $\partial_\theta S_\varphi=\ell(\ell+1)\sin\theta\,Y$. Hence

$$\delta R_{tr\theta\varphi}=-\tfrac12\,\partial_\theta S_\varphi\Big(h_{r,t}-h_{t,r}+\frac2rh_t\Big)=-\tfrac12\ell(\ell+1)\sin\theta\,Y\,r^2F_{tr},\qquad\delta R_{\hat t\hat r\hat\theta\hat\varphi}=-\frac{\ell(\ell+1)}{2}F_{tr}\,Y.\qquad\text{(c)}$$

Combining (b) and (c), with $r^3F_{tr}=2[h_t+\frac r2(h_{r,t}-h_{t,r})]=-\lambda_\ell\Psi_{\rm CPM}$ and $2\lambda_\ell\,\ell(\ell+1)=(\ell+2)!/(\ell-2)!$:

$$\delta({}^*RR)=\frac{24M}{r^3}\ell(\ell+1)F_{tr}Y=\frac{48M}{r^6}\Big[h_t+\frac r2(h_{r,t}-h_{t,r})\Big]\ell(\ell+1)Y=-\frac{12M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\Psi_{\rm CPM}Y.\qquad\text{(d)}$$

This is the corrected form. The overall sign of (a) depends on orientation; the direct computation of Sec. 4.5 with $\eta^{tr\theta\varphi}=-1/\sqrt{-g}$ gives exactly the sign of (YS 29).

### 4.4 Slowly rotating Kerr: an $\ell=1$ test of the normalization

To first order in $a$, the Kerr metric in Boyer–Lindquist coordinates is Schwarzschild plus $g_{t\varphi}=-2Ma\sin^2\theta/r$. In the conventions of [YS], take $Y=\cos\theta$ (any normalization of $Y$ is absorbed into $h_t$). Then $S_\varphi=-\sin\theta\,\partial_\theta\cos\theta=\sin^2\theta$, so this is the $\ell=1$ axial perturbation $h_t=-2Ma/r$, $h_r=0$. (YS 29) applies to $\ell=1$, since it is written in terms of $h_A$; (YS 30) does not, since $\lambda_1=0$. Here $h_t-\frac r2h_{t,r}=-2Ma/r-Ma/r=-3Ma/r$ and $\ell(\ell+1)=2$, so

$$\text{(YS 29)}:\ -\frac{576M^2a\cos\theta}{r^7},\qquad\text{(d)}:\ -\frac{288M^2a\cos\theta}{r^7}.\qquad\text{(e)}$$

The exact Pontryagin density of Kerr–Newman is given in closed form in [CBCR]. Its dual includes the factor $\tfrac12$, as in (YS 2); this is confirmed by its $K_3=-K_1=-48M^2/r^6$ at $a=Q=0$. For $Q=0$ it is

$$K_2=\frac{96\,a\cos\theta}{(r^2+a^2\cos^2\theta)^6}\,M^2r\,\big(3r^4-10r^2a^2\cos^2\theta+3a^4\cos^4\theta\big)=\frac{288M^2a\cos\theta}{r^7}+O(a^3),$$

and [CBCR] prints the small-$a$ expansion $K_2=288M^2a\cos\theta/r^7-\dots$ explicitly. The magnitude agrees with (d) and is half of (YS 29). The sign depends on orientation. Listing 1 also evaluates the exact Kerr density from the metric, with the normalization of (YS 2), at $r=3M$, $a=M/2$, $\cos\theta=3/5$, and reproduces the closed form above.

### 4.5 Direct tensor computation

Listing 1 builds the linearized Christoffel symbols and Riemann tensor of $g+\epsilon h$ for $\ell=1$ and $\ell=2$ ($m=0$), with $h_t(t,r)$ and $h_r(t,r)$ arbitrary functions, so that no field equations are imposed. It contracts with $\eta^{cdef}=-[cdef]/\sqrt{-g}$ and $\sqrt{-g}=r^2\sin\theta$, and it raises indices with the perturbed inverse metric. In both cases $\delta({}^*RR)$ equals exactly $\tfrac12\times$(YS 29). For $\ell=2$ it also confirms (c), $\delta({}^*RR)=-48(M/r^3)\delta B_{\hat r\hat r}$, and $\delta({}^*RR)=-12(M/r^6)\,4!\,\Psi_{\rm CPM}Y$. The angular factor $\ell(\ell+1)Y$ for general $\ell$ comes from $\partial_\theta S_\varphi$ in Sec. 4.3, and the radial factor does not depend on $\ell$.

## 5. Independent checks

### 5.1 Consistency with the published dynamical Chern–Simons equations

Cardoso and Gualtieri [CG] and Molina, Pani, Cardoso and Gualtieri [MPCG] derive the coupled axial equations of dynamical Chern–Simons gravity on Schwarzschild directly from the field equations. They use the same normalization ${}^*RR=\tfrac12R_{abcd}\epsilon^{abef}R^{cd}{}_{ef}$ ([CG] Eq. (6); [MPCG] Eq. (2.2), which writes $\epsilon^{baef}$, the opposite sign). Their scalar equation is $\Box\vartheta=-\frac{1}{4\beta}{}^*RR$ ([CG] Eq. (4); [MPCG] Eq. (2.4) has $\alpha/4\beta$). Their scalar ansatz is $\vartheta=\frac{\Theta}{r}Ye^{-i\omega t}$, and the Regge–Wheeler function $Q$ is defined by $h_1=f^{-1}rQ$ ([CG] Eq. (15)). Their resulting scalar equation ([CG] Eq. (18)) is

$$\frac{d^2\Theta}{dr_*^2}+\left[\omega^2-f\left(\frac{\ell(\ell+1)}{r^2}\Big(1-\frac{576\pi M^2}{r^6\beta}\Big)+\frac{2M}{r^3}\right)\right]\Theta=-f\frac{(\ell+2)!}{(\ell-2)!}\frac{6iM}{\omega r^5\beta}Q.$$

[MPCG] Eq. (2.9) has the same structure with $1+\frac{576\pi M^2\alpha^2}{r^6\beta}$ on the left and $+f\frac{(\ell+2)!}{(\ell-2)!}\frac{6M\alpha}{r^5\beta}\Psi$, $\Psi=iQ/\omega$, on the right. [MPCG] notes that the sign of the $576\pi$ term in [CG] came from a sign error in the definition of ${}^*RR$; the two papers differ by the sign of ${}^*RR$.

Both coefficients follow from the axial Pontryagin density, and both fix its normalization. Suppose $\delta({}^*RR)=s\,c\,\frac{M}{r^6}\frac{(\ell+2)!}{(\ell-2)!}\Psi_{\rm CPM}Ye^{-i\omega t}$, with $s=\pm1$ an orientation sign; (YS 30) has $c=24$ and (d) has $c=12$. Two steps lead to the scalar equation.

- **The wave operator.** For $\vartheta=\frac{\Theta}{r}Ye^{-i\omega t}$, $\Box\vartheta=\frac{1}{rf}\big[\Theta_{,r_*r_*}+\big(\omega^2-f(\tfrac{\ell(\ell+1)}{r^2}+\tfrac{2M}{r^3})\big)\Theta\big]Ye^{-i\omega t}$.
- **$\Psi_{\rm CPM}$ in their variables.** The metric equation $E_2$ of [CG], Eq. (12), is $-i\omega r^3(2h_0-ir\omega h_1-rh_0')+r^2f(\ell^2+\ell-2)h_1-96\pi iM\omega\Theta=0$. With $e^{-i\omega t}$, (YS 21) gives $\Psi_{\rm CPM}=-\frac{1}{\lambda_\ell}(2h_0-i\omega rh_1-rh_0')$. Eliminating $h_0'$ and using $h_1=rQ/f$ gives

$$\Psi_{\rm CPM}=\frac{2iQ}{\omega}+\frac{96\pi M\,\Theta}{\lambda_\ell\,r^3}.\qquad\text{(f)}$$

The relative sign between the axial harmonics of [CG] and [YS] flips $h_A$ and $\Psi_{\rm CPM}$ together, so it does not change (f).

Substituting into $rf\,\Box\vartheta=-\frac{rf}{4\beta}\delta({}^*RR)$ and using $\frac{(\ell+2)!}{(\ell-2)!}/\lambda_\ell=2\ell(\ell+1)$ gives

$$\Theta_{,r_*r_*}+\left[\omega^2-f\left(\frac{\ell(\ell+1)}{r^2}\Big(1-\frac{48\pi\,s\,c\,M^2}{r^6\beta}\Big)+\frac{2M}{r^3}\right)\right]\Theta=-\frac{s\,c}{2}\,f\frac{(\ell+2)!}{(\ell-2)!}\frac{iM}{\omega r^5\beta}\,Q.\qquad\text{(g)}$$

With $c=12$ and $s=+1$, (g) is exactly [CG] Eq. (18), signs included. With $c=12$ and $s=-1$, the opposite sign of ${}^*RR$ adopted in [MPCG], (g) is exactly [MPCG] Eq. (2.9) at $\alpha=1$, after writing $Q=-i\omega\Psi$. So the published coefficients $6$ and $576\pi=48\pi\times12$ both require $c=12$. With $c=24$, as in (YS 30), they would be $12$ and $1152\pi$. Listing 1 checks (f), (g) and both identifications symbolically.

### 5.2 What Listing 1 verifies

- the direct tensor result for $\ell=1,2$ with arbitrary $h_t(t,r)$ and $h_r(t,r)$, which is half of (YS 29) with the same sign;
- that (YS 29) and (YS 30) agree with each other, and the form $-12(M/r^6)\,4!\,\Psi_{\rm CPM}Y$ for $\ell=2$;
- the magnetic route, (b) and (c);
- the slowly rotating Kerr value (e);
- the exact Kerr density at a rational point, against the closed form of [CBCR];
- ${}^*CC=\pm16E\!\cdot\!B$ for random vacuum Weyl data;
- on shell in general relativity, $\Psi_{\rm CPM}=2iQ/\omega$ with $Q=fh_1/r$, which is (f) at $\Theta=0$;
- the scalar wave operator, (f) and (g).

## 6. Impact

- **The Pontryagin constraint.** The constraint of [YS], ${}^*RR=0$, is homogeneous, so its consequence $\Psi_{\rm CPM}=0$ for $\ell\ge2$, and the relation between $h_{r,t}$ and $h_{t,r}$ that follows, are unchanged. So is the statement that the constraint involves only axial modes.
- **The sourced scalar field.** Where (YS 30) acts as a source, its strength is overstated by a factor of 2. This applies to Eq. (73) and its harmonic form, Eq. (B2), in the analysis with a background scalar field. For given metric perturbations, the scalar perturbation sourced through the right side of (B2) is half of what the printed coefficient implies.
- **Later work.** The later dynamical Chern–Simons equations of [CG] and [MPCG] were derived independently and carry coefficients consistent with the corrected value (Sec. 5.1).
- **Review.** S. Alexander and N. Yunes, *Chern–Simons modified general relativity*, Phys. Rept. 480 (2009) 1, arXiv:0907.2562v3, reprints (YS 29) and (YS 30) as its Eqs. (158) and (159), with the coefficients $96$ and $-24$ and with the same definition of ${}^*RR$, including the factor $\tfrac12$ (its Eqs. (6)–(7)). The same factor of 2 applies there if its harmonic conventions are those of [YS]; the review refers to earlier work for them, and we have not checked them separately.

## 7. References

- [YS] N. Yunes and C. F. Sopuerta, *Perturbations of Schwarzschild black holes in Chern–Simons modified gravity*, Phys. Rev. D **77**, 064007 (2008), DOI [10.1103/PhysRevD.77.064007](https://doi.org/10.1103/PhysRevD.77.064007), [arXiv:0712.1028](https://arxiv.org/abs/0712.1028).
- [CG] V. Cardoso and L. Gualtieri, *Perturbations of Schwarzschild black holes in dynamical Chern–Simons modified gravity*, Phys. Rev. D **80**, 064008 (2009); Erratum Phys. Rev. D **81**, 089903 (2010), DOI [10.1103/PhysRevD.80.064008](https://doi.org/10.1103/PhysRevD.80.064008), [arXiv:0907.5008v2](https://arxiv.org/abs/0907.5008v2). Equation numbers refer to arXiv v2.
- [MPCG] C. Molina, P. Pani, V. Cardoso and L. Gualtieri, *Gravitational signature of Schwarzschild black holes in dynamical Chern–Simons gravity*, Phys. Rev. D **81**, 124021 (2010), DOI [10.1103/PhysRevD.81.124021](https://doi.org/10.1103/PhysRevD.81.124021), [arXiv:1004.4007v2](https://arxiv.org/abs/1004.4007v2).
- [CBCR] C. Cherubini, D. Bini, S. Capozziello and R. Ruffini, *Second order scalar invariants of the Riemann tensor: applications to black hole spacetimes*, Int. J. Mod. Phys. D **11**, 827–841 (2002), DOI [10.1142/S0218271802002037](https://doi.org/10.1142/S0218271802002037), [arXiv:gr-qc/0302095](https://arxiv.org/abs/gr-qc/0302095).

## Appendix A. Listing 1

Requirements: Python 3 with SymPy. Runs in under 10 s and ends with `ALL PASS`.

```python
# Linearized Pontryagin density *RR = (1/2) R_abcd eta^{cdef} R^ab_ef of an axial perturbation of Schwarzschild.
import itertools as it, random, time
import sympy as sp
T0 = time.time(); R = sp.Rational; res = {}
N = range(4); Q4 = list(it.product(N, repeat=4)); lc = sp.LeviCivita
t, r, th, ph, M, a_, w = sp.symbols('t r theta phi M a omega', positive=True); X = (t, r, th, ph)
def J_first_order(g0, g1):
    """d/d eps of J = (1/2) eta^{cdef} R_abcd R^ab_ef for g0 + eps g1 (eta^{0123} = -1/sqrt(-g)); det g has no O(eps) term here."""
    gi0 = g0.inv(); gi1 = -gi0*g1*gi0
    def gam(gi, dg):   # Christoffel symbols of the first kind contracted with gi
        return [[[sum(gi[a,m]*(dg[m][b][c] + dg[m][c][b] - dg[b][c][m]) for m in N)/2 for c in N] for b in N] for a in N]
    dg0 = [[[sp.diff(g0[a,b], X[c]) for c in N] for b in N] for a in N]; dg1 = [[[sp.diff(g1[a,b], X[c]) for c in N] for b in N] for a in N]
    G0 = gam(gi0, dg0); G1 = [[[gam(gi0, dg1)[a][b][c] + gam(gi1, dg0)[a][b][c] for c in N] for b in N] for a in N]
    def riem(Ga, Gb, lin):
        out = {}
        for a,b,c,d in Q4:
            v = sp.diff(Gb[a][d][b], X[c]) - sp.diff(Gb[a][c][b], X[d])
            v += sum(Ga[a][c][e]*Gb[e][d][b] - Ga[a][d][e]*Gb[e][c][b] for e in N)
            if lin: v += sum(Gb[a][c][e]*Ga[e][d][b] - Gb[a][d][e]*Ga[e][c][b] for e in N)
            out[a,b,c,d] = v
        return out
    Ru0, Ru1 = riem(G0, G0, False), riem(G0, G1, True)
    R0 = {k: sp.cancel(sum(g0[k[0],m]*Ru0[(m,)+k[1:]] for m in N)) for k in Q4}
    R1 = {k: sum(g0[k[0],m]*Ru1[(m,)+k[1:]] + g1[k[0],m]*Ru0[(m,)+k[1:]] for m in N) for k in Q4}
    sq = r**2*sp.sin(th); eps_up = {k: -lc(*k)/sq for k in Q4 if lc(*k) != 0}
    raise2 = lambda Rd, A, B: {(a,b,e,f): sum(A[a,g]*B[b,h]*Rd[g,h,e,f] for g in N if A[a,g] != 0 for h in N if B[b,h] != 0) for a,b,e,f in Q4}
    Rup0 = raise2(R0, gi0, gi0)
    A1, A2, A3 = raise2(R1, gi0, gi0), raise2(R0, gi1, gi0), raise2(R0, gi0, gi1)
    Rup1 = {k: A1[k] + A2[k] + A3[k] for k in Q4}
    J1 = sum(v*(R1[a,b,c,d]*Rup0[a,b,e,f] + R0[a,b,c,d]*Rup1[a,b,e,f]) for (c,d,e,f), v in eps_up.items() for a in N for b in N if a != b)/2
    return sp.simplify(J1), R0, R1, gi1
f = 1 - 2*M/r; g0 = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
# (1) direct tensor, l = 1, 2 (m = 0), arbitrary h_t(t,r), h_r(t,r); conventions of YS Eqs. (16), (18): g_tA = h_t S_A,
#     S_A = eta_A^B d_B Y with eta_{theta phi} = sin(theta), so S_phi = -sin(theta) dY/dtheta and S_theta = 0 for m = 0
ht, hr = sp.Function('h_t')(t, r), sp.Function('h_r')(t, r)
bracket = ht + r/2*(sp.diff(hr, t) - sp.diff(ht, r))     # h_t + (r/2)(h_{r,t} - h_{t,r})
ok29 = True
for ell in (1, 2):
    L = ell*(ell+1); Y = sp.legendre(ell, sp.cos(th)); S_phi = -sp.sin(th)*sp.diff(Y, th)
    g1 = sp.zeros(4); g1[0,3] = g1[3,0] = ht*S_phi; g1[1,3] = g1[3,1] = hr*S_phi
    out = J_first_order(g0, g1); J1 = out[0]
    if ell == 2: J1, R0, R1, gi1 = keep = out
    ratio = sp.simplify(J1/(96*M/r**6*bracket*L*Y))           # printed YS Eq. (29) has 96
    print('l=%d: delta(*RR) / [YS Eq. (29)] =' % ell, ratio, ' %.1f s' % (time.time()-T0))
    ok29 &= ratio in (R(1,2), R(-1,2))
res['direct tensor, l = 1, 2: delta(*RR) = (48 M/r^6)[h_t + (r/2)(h_r,t - h_t,r)] l(l+1) Y, half of YS Eq. (29)'] = ok29
# l = 2 for YS Eq. (30) and the magnetic route
J1, R0, R1, gi1 = keep; ell = 2; L = ell*(ell+1); Y = sp.legendre(ell, sp.cos(th)); S_phi = -sp.sin(th)*sp.diff(Y, th)
Ftr = (sp.diff(hr, t) - sp.diff(ht, r) + 2*ht/r)/r**2      # = d_t A_r - d_r A_t with A_B = h_B/r^2
lam = (ell+2)*(ell-1)/R(2); Psi = -(r/lam)*(sp.diff(hr, t) - sp.diff(ht, r) + 2*ht/r); K = L*(L-2)   # YS Eq. (21); K = (l+2)!/(l-2)!
ys29 = 96*M/r**6*bracket*L*Y; ys30 = -24*M/r**6*K*Psi*Y
res['l=2: printed YS Eqs. (29) and (30) agree with each other; delta(*RR) = (+-)12 (M/r^6) K Psi_CPM Y'] = \
    sp.simplify(ys29 - ys30) == 0 and sp.simplify(J1/(12*M*K*Psi*Y/r**6)) in (1, -1)
dB = R1[0,1,2,3]/(r**2*sp.sin(th))                   # delta C(e_t, e_r, e_theta, e_phi): background terms vanish
res['magnetic route: delta R_trthph/(r^2 sin) = -(L/2) F_tr Y (Eq. (c)) and delta(*RR) = -48 (M/r^3) delta B_rr (up to orientation)'] = \
    sp.simplify(dB/(-L*Ftr*Y/2)) == 1 and sp.simplify(J1/(-48*M/r**3*dB)) in (1, -1)
# (2) on-shell: delta R_{r phi} = 0 with e^{-i omega t} gives r^3 F_tr = (L-2) f h_1 / (i omega r), so Psi_CPM = 2 i Q / omega, Q = f h_1/r
h0, h1 = sp.Function('h0')(r), sp.Function('h1')(r)
gi0 = g0.inv(); Ric1_rphi = sum(gi0[a,c]*R1[a,1,c,3] + gi1[a,c]*R0[a,1,c,3] for a in N for c in N)   # linearized Ricci
Ric1 = sp.simplify((Ric1_rphi.subs({ht: h0*sp.exp(-sp.I*w*t), hr: h1*sp.exp(-sp.I*w*t)}).doit())*sp.exp(sp.I*w*t)/S_phi)
r3F = sp.simplify((r*(-sp.I*w*h1 - sp.diff(h0, r) + 2*h0/r)))  # r^3 F_tr for e^{-i omega t}
target = (L-2)*f*h1/(sp.I*w*r)
sol = sp.solve(sp.Eq(Ric1, 0), sp.diff(h0, r))[0]
print('on shell: r^3 F_tr - (L-2) f h1/(i w r) =', sp.simplify(r3F.subs(sp.diff(h0, r), sol) - target))
res['on shell: Psi_CPM = 2 i Q / omega'] = sp.simplify(r3F.subs(sp.diff(h0, r), sol) - target) == 0
# (3) l = 1 slowly rotating Kerr: g_t phi = -2 M a sin^2(theta)/r, i.e. h_t = -2Ma/r with Y = cos(theta)
g1k = sp.zeros(4); g1k[0,3] = g1k[3,0] = -2*M*a_*sp.sin(th)**2/r
J1k, _, _, _ = J_first_order(g0, g1k)
htk = -2*M*a_/r; ys29k = 96*M/r**6*(htk + r/2*(0 - sp.diff(htk, r)))*2*sp.cos(th)
print('slow Kerr: delta(*RR) =', sp.factor(J1k), '| YS Eq. (29) gives', sp.factor(ys29k))
res['slow Kerr: |delta(*RR)| = 288 M^2 a cos(theta)/r^7, Eq. (e); YS Eq. (29) gives 576'] = sp.simplify(J1k**2 - (288*M**2*a_*sp.cos(th)/r**7)**2) == 0 and sp.simplify(ys29k**2 - (576*M**2*a_*sp.cos(th)/r**7)**2) == 0
# (4) exact Kerr at a rational point: J = 96 a M^2 r cos(th) (3r^2 - a^2 cos^2)(r^2 - 3a^2 cos^2)/Sigma^6 (half-dual normalization)
Mv, av, rv = 1, R(1,2), 3; c0 = R(3,5); thv = sp.acos(c0)
Sig = r**2 + a_**2*sp.cos(th)**2; Del = r**2 - 2*M*r + a_**2
gk = sp.zeros(4); gk[0,0] = -(1 - 2*M*r/Sig); gk[0,3] = gk[3,0] = -2*M*a_*r*sp.sin(th)**2/Sig
gk[1,1] = Sig/Del; gk[2,2] = Sig; gk[3,3] = (r**2 + a_**2 + 2*M*a_**2*r*sp.sin(th)**2/Sig)*sp.sin(th)**2
pt = {M: Mv, a_: av, r: rv, th: thv}
dg = [[[sp.diff(gk[i,j], X[k]) for k in N] for j in N] for i in N]
G = gk.subs(pt); Gi = G.inv(); D1 = [[[sp.nsimplify(dg[i][j][k].subs(pt)) for k in N] for j in N] for i in N]
D2 = [[[[sp.nsimplify(sp.diff(dg[i][j][k], X[l]).subs(pt)) for l in N] for k in N] for j in N] for i in N]
G1 = [[[(D1[a][b][c] + D1[a][c][b] - D1[b][c][a])/2 for c in N] for b in N] for a in N]   # Christoffel symbols of the first kind
Rk = {(a,b,c,d): (D2[a][d][b][c] + D2[b][c][a][d] - D2[a][c][b][d] - D2[b][d][a][c])/2
      + sum(G[e,f_]*(sum(Gi[e,m]*G1[m][b][c] for m in N)*sum(Gi[f_,m]*G1[m][a][d] for m in N)
                    - sum(Gi[e,m]*G1[m][b][d] for m in N)*sum(Gi[f_,m]*G1[m][a][c] for m in N)) for e in N for f_ in N) for a,b,c,d in Q4}
sq = sp.sqrt(-G.det()); Rup = {(a,b,e,f_): sum(Gi[a,g_]*Gi[b,h]*Rk[g_,h,e,f_] for g_ in N for h in N) for a,b,e,f_ in Q4}
Jk = sp.nsimplify(sum(-lc(c,d,e,f_)/sq*Rk[a,b,c,d]*Rup[a,b,e,f_] for c,d,e,f_ in Q4 if lc(c,d,e,f_) != 0 for a in N for b in N)/2)
pub = (96*a_*M**2*r*sp.cos(th)*(3*r**2 - a_**2*sp.cos(th)**2)*(r**2 - 3*a_**2*sp.cos(th)**2)/Sig**6).subs(pt)
print('exact Kerr at r=3M, a=M/2, cos(theta)=3/5: J =', Jk, '| published formula', sp.nsimplify(pub))
res['exact Kerr invariant, half-dual normalization'] = sp.simplify(Jk**2 - pub**2) == 0
# (5) J = 16 E_ij B^ij in an orthonormal frame, random vacuum Weyl data
rng = random.Random(2)
def rand_tl():
    m = sp.Matrix(3, 3, lambda i, j: R(rng.randint(-5, 5), rng.randint(1, 3))); m = (m + m.T)/2; return m - m.trace()/3*sp.eye(3)
E, B = rand_tl(), rand_tl(); C = {k: 0 for k in Q4}
for i, j in it.product(range(3), repeat=2):
    C[0,i+1,0,j+1] = C[i+1,0,j+1,0] = E[i,j]; C[i+1,0,0,j+1] = C[0,i+1,j+1,0] = -E[i,j]
    for k in range(3):
        hh = sum(lc(j,k,l)*B[i,l] for l in range(3))
        C[0,i+1,j+1,k+1] = C[j+1,k+1,0,i+1] = hh; C[i+1,0,j+1,k+1] = C[j+1,k+1,i+1,0] = -hh
        for l in range(3): C[i+1,j+1,k+1,l+1] = -sum(lc(i,j,m)*lc(k,l,q)*E[m,q] for m in range(3) for q in range(3))
et = [-1, 1, 1, 1]
Jw = sum(-lc(c,d,e,f_)*C[a,b,c,d]*C[a,b,e,f_]*et[a]*et[b] for c,d,e,f_ in Q4 if lc(c,d,e,f_) != 0 for a in N for b in N)/2
EB = sum(E[i,j]*B[i,j] for i in range(3) for j in range(3))
print('J / (E.B) =', Jw/EB)
res['J = +-16 E.B'] = Jw/EB in (16, -16)
# (6) scalar wave operator used for the comparison with the dynamical theory: theta = Theta(r) Y e^{-i w t}/r
Th = sp.Function('Theta')(r)
box = (-sp.diff(Th/r*sp.exp(-sp.I*w*t), t, 2)/f + sp.diff(r**2*f*sp.diff(Th/r, r), r)/r**2*sp.exp(-sp.I*w*t) - L*Th/r**3*sp.exp(-sp.I*w*t))
rstar2 = f*sp.diff(f*sp.diff(Th, r), r)
res['box(Theta Y e^{-iwt}/r) = [Theta_{r*r*} + (w^2 - f(L/r^2 + 2M/r^3)) Theta]/(r f)'] = \
    sp.simplify(box*sp.exp(sp.I*w*t) - (rstar2 + (w**2 - f*(L/r**2 + 2*M/r**3))*Th)/(r*f)) == 0
# (7) the published dynamical-CS equations. Cardoso-Gualtieri Eq. (12) (E_2) with h_1 = r Q/f (their Eq. (15)) fixes Psi_CPM
#     in terms of Q and Theta; Box(theta) = -*RR/(4 beta) with *RR = s c (M/r^6) K Psi_CPM Y e^{-iwt} then gives the Theta equation.
h0r, h0p, Qs, Ths, beta, c, sgn = sp.symbols('h0 h0p Q Theta beta c s')
lam_l, Ll = sp.symbols('lambda_l L', positive=True)                         # lambda_l = (L - 2)/2
E2 = -sp.I*w*r**3*(2*h0r - sp.I*r*w*(r*Qs/f) - r*h0p) + r**2*f*(2*lam_l)*(r*Qs/f) - 96*sp.pi*sp.I*M*w*Ths
PsiCPM = -(2*h0r - sp.I*w*r*(r*Qs/f) - r*h0p)/lam_l                         # YS Eq. (21) with e^{-iwt}, h_t = h0, h_r = h1
PsiCPM_on = sp.simplify(PsiCPM.subs(h0p, sp.solve(E2, h0p)[0]))
res['CG Eqs. (12), (15): Psi_CPM = 2 i Q/omega + 96 pi M Theta/(lambda r^3), Eq. (f)'] = sp.simplify(PsiCPM_on - (2*sp.I*Qs/w + 96*sp.pi*M*Ths/(lam_l*r**3))) == 0
rhs = sp.expand(-r*f*sgn*c*M*(2*lam_l*Ll)*PsiCPM_on/(4*beta*r**6))         # r f Box(theta) per mode; K = 2 lambda_l L
src = sp.factor(rhs.coeff(Qs).subs(lam_l, (Ll-2)/2))                       # Theta'' + [w^2 - f(L/r^2 (1 + pot) + 2M/r^3)] Theta = src Q
pot = sp.factor(rhs.coeff(Ths)/(f*Ll/r**2))
print('Eq. (g): L/r^2 multiplied by 1 +', pot, '| source of Q:', src)
KK = Ll*(Ll-2)
cg18 = (1 - 576*sp.pi*M**2/(r**6*beta), -f*KK*6*sp.I*M/(w*r**5*beta))      # CG Eq. (18)
mpcg29 = (1 + 576*sp.pi*M**2/(r**6*beta), f*KK*6*M/(r**5*beta)*sp.I/w)     # MPCG Eq. (2.9) at alpha = 1, Psi = i Q/omega
same = lambda sub, pub: sp.simplify(1 + pot.subs(sub) - pub[0]) == 0 and sp.simplify(src.subs(sub) - pub[1]) == 0
res['Eq. (g) with c = 12 reproduces CG Eq. (18) (s = +1) and MPCG Eq. (2.9) (s = -1) exactly'] = same({c: 12, sgn: 1}, cg18) and same({c: 12, sgn: -1}, mpcg29)
res['with c = 24 (YS Eq. (30)) neither is reproduced'] = not any(same({c: 24, sgn: sg}, pub) for sg in (1, -1) for pub in (cg18, mpcg29))
for k, v in res.items(): print(k, ':', v)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time()-T0))
```
