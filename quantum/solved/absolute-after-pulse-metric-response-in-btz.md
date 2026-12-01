# Absolute after-pulse metric response in a BTZ annulus

## Abstract

We consider semiclassical three-dimensional Einstein gravity with negative cosmological constant, coupled to a massless minimally coupled scalar field in its ground state on an annulus of the BTZ black-hole exterior bounded by two Dirichlet walls. A short, compactly supported metric pulse is applied, and the Einstein tensor is read later in a time window disjoint from the pulse. We prove that, to second order in the gravitational coupling $\kappa$, this after-pulse read equals an absolutely convergent sum over scalar pair states built from the separated retarded commutator of two stress-tensor smearings. It contains no free parameter: it does not depend on the renormalization of the scalar stress tensor, on contact terms, or on curvature-squared terms in the gravitational action whose coefficients are of the size produced by matter loops. We then compute the read for a lapse pulse and an angular-shift read at angular harmonics $M=3$ and $M=112$ and three delays. The values are enclosed to a relative radius of at most $2.3\times10^{-8}$ for $M=3$ and $2.2\times10^{-6}$ for $M=112$, and every enclosure excludes zero. The enclosure uses proved decay exponents with measured constants; it is not an interval-arithmetic certificate. A short script reproduces all six values to $1.4\times10^{-6}$ relative or better.

## Problem

In semiclassical gravity the metric responds to the expectation value of the renormalized matter stress tensor. Its linear response to a metric perturbation is a retarded stress–stress correlator [Anderson, Molina-París, Mottola 2002]. That response is ambiguous: renormalization adds local conserved tensors, the operator products contain contact terms at coincident times, and the gravitational action may contain curvature-squared terms with unknown coefficients. A prediction that is to be compared with a measurement should not depend on any of these choices.

The question here: for a pulse of metric perturbation applied to a scalar vacuum in a BTZ background, is the curvature read after the pulse a parameter-free prediction at order $\kappa^2$? If so, what is its value for a definite pulse, and how accurately can it be computed?

## Main result

The setup, ports, windows and pair sums are defined in the next section.

**Theorem 1 (the after-pulse read).** Let a drive $h_1=\kappa\,p(t)\,a_{\mu\nu}$ act with a port $a$ of compact support in the open annulus and a time profile $p$ supported in $[t_-,t_+]$. Let $q$ be a read window supported in $(t_+,\infty)$, and let $b$ be a second port of compact support. Then the pulse-induced change of the curvature read obeys

$$
\int dt\,q(t)\,C_b(t)=-\kappa^2\int dt\,dt'\,q(t)\,K_{ba}(t-t')\,p(t')+O(\kappa^3),
$$

with

$$
K_{ba}(t)=2\,\theta(t)\sum_{\rm pairs}\bigl[\operatorname{Re}Z_{ba}\sin(Et)-\operatorname{Im}Z_{ba}\cos(Et)\bigr],\qquad Z_{ba}=\overline{\Gamma^b_{\lambda\mu}}\,\Gamma^a_{\lambda\mu},\quad E=\omega_\lambda+\omega_\mu .
$$

If $|\hat p(E)\hat q(E)|\le c\,(1+E)^{-5}$, the smeared pair sum converges absolutely and does not depend on the regulator used to define it. The read does not depend on the renormalization prescription of the scalar stress tensor or on any contact term. It is therefore determined by the background, the walls, the ports, the windows and $\kappa$ alone.

**Proposition 2 (curvature-squared terms drop out).** Add to the gravitational action any local term $\int\sqrt{-g}\,\mathcal L_4$, with $\mathcal L_4$ built from curvature, vanishing to second order on the background, and carrying the same overall factor as the matter action (that is, suppressed by $\kappa$ relative to the Einstein term, as the counterterms of a matter loop are). An example is $a(R+6)^2+b(R_{\mu\nu}+2g_{\mu\nu})(R^{\mu\nu}+2g^{\mu\nu})$. Then the after-pulse read of Theorem 1 is unchanged at order $\kappa^2$.

**Computation 3 (values).** For the lapse pulse, the angular-shift read and the windows defined below, with $\kappa=4\times10^{-4}$ and $\varphi=(1+\sqrt5)/2$:

| Harmonic | Delay $\Delta$ | After-pulse read | Relative enclosure radius |
| --- | --- | --- | --- |
| $M=3$ | $\varphi$ | $4.822665687\times10^{-9}$ | $2.3\times10^{-8}$ |
| $M=3$ | $\varphi^2$ | $-3.507443335\times10^{-8}$ | $1.7\times10^{-9}$ |
| $M=3$ | $\varphi^3$ | $-2.320128013\times10^{-8}$ | $8.4\times10^{-10}$ |
| $M=112$ | $\varphi$ | $-4.866864132\times10^{-17}$ | $2.2\times10^{-6}$ |
| $M=112$ | $\varphi^2$ | $1.030414895\times10^{-15}$ | $1.0\times10^{-7}$ |
| $M=112$ | $\varphi^3$ | $-1.374713494\times10^{-15}$ | $7.8\times10^{-8}$ |

Every enclosure excludes zero, so all six signs are fixed within the method. The method, described in the Checks section, uses decay exponents proved here and constants measured from the computation. It is not interval arithmetic.

## Setup and notation

**Geometry.** Units $\hbar=c=1$ and AdS radius $\ell=1$. The BTZ exterior with horizon radius $r_+=1$ and zero rotation [Bañados, Teitelboim, Zanelli 1992] is

$$
ds^2=-F_0\,dt^2+\frac{dr^2}{F_0}+r^2d\theta^2,\qquad F_0=r^2-1,\quad\theta\sim\theta+2\pi .
$$

It solves $G_{\mu\nu}-g_{\mu\nu}=0$. The tortoise coordinate is $y=\operatorname{artanh}(-1/r)$, so $dy=dr/F_0$, $r=-1/\tanh y$ and $ds^2=F_0(-dt^2+dy^2)+r^2d\theta^2$. Put $W=F_0/r^2$ and $\sigma=F_0/(2r)$; then $d\sigma/dy=F_0(1+r^{-2})/2$. Two walls sit at $r_{\rm in}=\tan0.81\approx1.05046$ and $r_{\rm out}=\tan1.55\approx48.0785$, with tortoise values $y_{\rm in}<y_{\rm out}$ and $L=y_{\rm out}-y_{\rm in}\approx1.83156$.

**Scalar field.** A massless minimally coupled real scalar $\phi$ obeys Dirichlet conditions at both walls. In ADM form, with lapse $N=\sqrt{F_0}$, zero shift and spatial metric $\gamma=\operatorname{diag}(F_0,r^2)$ in $(y,\theta)$, its Hamiltonian is

$$
H=\int dy\,d\theta\Bigl[\frac{N}{2\sqrt\gamma}\pi^2+\frac{N\sqrt\gamma}{2}\gamma^{ij}\partial_i\phi\,\partial_j\phi+N^i\pi\,\partial_i\phi\Bigr]=\int dy\,d\theta\Bigl[\frac{\pi^2}{2r}+\frac r2(\partial_y\phi)^2+\frac{rW}2(\partial_\theta\phi)^2\Bigr]\ \text{on the background.}
$$

**Modes.** For each integer $k\ge0$ let $\Omega_k^2=-\partial_y^2+V_k$ on $[y_{\rm in},y_{\rm out}]$ with Dirichlet conditions, where $V_k=\sigma^2+\sigma'+k^2W$. Its eigenpairs are $(\omega_{k,j}^2,v_{k,j})$, $j=1,2,\dots$, with real $v_{k,j}$ and $\int v_{k,j}^2dy=1$. Write $D_y=\partial_y-\sigma$, so that $\Omega_k^2=D_y^\ast D_y+k^2W$. A one-particle label is $\lambda=(m,j)$ with $m\in\mathbb Z$. The field is $\phi=\sum_\lambda(a_\lambda u_\lambda+a^\dagger_\lambda\bar u_\lambda)$ with

$$
u_\lambda=\frac{v_{|m|,j}(y)\,e^{-i\omega_\lambda t+im\theta}}{\sqrt{4\pi\omega_\lambda r}},\qquad[a_\lambda,a_\mu^\dagger]=\delta_{\lambda\mu}.
$$

The **reference state** $|0\rangle$ is the ground state, annihilated by all $a_\lambda$. A **pair** is an unordered two-particle state $a^\dagger_\lambda a^\dagger_\mu|0\rangle$, normalized; $E=\omega_\lambda+\omega_\mu$ is its energy.

**Ports and vertices.** A port is a smooth metric perturbation $a_{\mu\nu}$ of compact support in the open annulus, described by $\delta N=N\alpha_a$, $\delta N^i=v_a^i$ and $\delta\gamma_{ij}=S_{a,ij}$. Its vertex $O_a$ is the first-order change of $H$ at fixed $(\phi,\pi)$, with mixed products symmetrically ordered. By the standard Legendre identity $\partial_\varepsilon H|_{\phi,\pi}=-\partial_\varepsilon L|_{\phi,\dot\phi}$, $O_a=-\tfrac12\int dy\,d\theta\sqrt{-\bar g}\,a_{\mu\nu}T^{\mu\nu}$ up to a c-number. The **creation matrix** $\Gamma^a$ is defined by $O_a\supset\tfrac12\sum_{\lambda\mu}\Gamma^a_{\lambda\mu}a^\dagger_\lambda a^\dagger_\mu$ at $t=0$, with $\Gamma^a$ symmetric. The amplitude of $O_a|0\rangle$ on a pair is $\Gamma^a_{\lambda\mu}$ for $\lambda\ne\mu$ and $\Gamma^a_{\lambda\lambda}/\sqrt2$ for a repeated mode. So $\sum_{\rm pairs}\overline{\Gamma^b}\Gamma^a=\tfrac12\sum_{\lambda,\mu}\overline{\Gamma^b_{\lambda\mu}}\Gamma^a_{\lambda\mu}$ (ordered sum).

We use two ports with a fixed angular harmonic $M\ge1$:

- the **lapse port** $a$: $\alpha_a=f(y)\cos M\theta$, that is $a_{tt}=-2F_0f\cos M\theta$;
- the **shift port** $b$: $v_b^\theta=\beta(y)\sin M\theta$, that is $b_{t\theta}=r^2\beta\sin M\theta$.

The profiles are $f(y)=\psi\bigl((y-y_{\rm in}-0.43L)/(0.17L)\bigr)$ and $\beta(y)=\psi\bigl((y-y_{\rm in}-0.62L)/(0.17L)\bigr)$, with $\psi(x)=\exp\bigl(1-1/(1-x^2)\bigr)$ for $|x|<1$ and $0$ otherwise.

**Windows.** Let $B(t)=3\varphi\,\mathbf 1_{|t|\le1/(6\varphi)}$, a box of unit integral, and $w=B\ast B\ast B\ast B\ast B\ast B$. Then $w$ is supported in $[-1/\varphi,1/\varphi]$ and

$$
\hat w(E)=\int w(t)e^{iEt}dt=s(E)^6,\qquad s(E)=\frac{\sin(E/6\varphi)}{E/6\varphi}.
$$

The pulse profile is $p=w$ and the read window is $q(t)=w(t-\Delta)$. For $\Delta>2/\varphi\approx1.236$ the supports are disjoint. We use $\Delta\in\{\varphi,\varphi^2,\varphi^3\}$.

**Parent theory and reads.** The metric is $g=\bar g+h$ and obeys the semiclassical equation $G_{\mu\nu}[g]-g_{\mu\nu}=\kappa\bigl(T^{\rm ext}_{\mu\nu}+\langle T_{\mu\nu}\rangle_{\rm ren}\bigr)$, expanded in $\kappa$. The metric is classical and graviton loops are not included. Let $X[h]$ be the linearization of $G_{\mu\nu}-g_{\mu\nu}$ about $\bar g$. The drive is the prescribed leading metric $h_1=\kappa\,p\,a$, produced by the conserved external source $T^{\rm ext}=X[p\,a]$. The metric perturbation and the source vanish before the pulse, and $h_1$ preserves the induced metric on the walls. The **curvature read** along a port $b$ is

$$
C_b(t)=-\tfrac12\int dy\,d\theta\,\sqrt{-\bar g}\;b_{\mu\nu}X^{\mu\nu}[h](t),
$$

and by **after-pulse read** we mean the part of $\int q\,C_b\,dt$ that is linear in the drive amplitude, at order $\kappa^2$. Because $X$ is the linearized Einstein operator, $C_b$ is a curvature read: in three dimensions the Ricci tensor determines the Riemann tensor.

## Proof

**Lemma 1 (modes).** The functions $u_\lambda$ solve the wave equation, are Klein–Gordon normalized, and the $\omega_{k,j}$ satisfy

$$
\omega_{k,j}^2\ge(j\pi/L)^2+V_k(r_{\rm in}).
$$

In particular the number $N(R)$ of one-particle modes with $\omega\le R$ obeys $N(R)\le(2R/\sqrt{W(r_{\rm in})}+1)\,RL/\pi$.

*Proof.* With $\sqrt{-g}=F_0r$ the wave equation is $-r\ddot\phi+\partial_y(r\partial_y\phi)+(F_0/r)\partial_\theta^2\phi=0$. Put $\phi=r^{-1/2}\chi$ and use $\partial_yr=F_0$. Then $r\partial_y\phi=r^{1/2}D_y\chi$ and $\partial_y(r^{1/2}D_y\chi)=r^{1/2}[\chi''-(\sigma^2+\sigma')\chi]$, so $\ddot\chi=\chi''-(\sigma^2+\sigma')\chi+W\partial_\theta^2\chi$, whose separated solutions are the $u_\lambda$. The conjugate momentum is $\pi=r\dot\phi$, and the Klein–Gordon product of $u_\lambda$ with itself is $2\omega_\lambda\int r|u_\lambda|^2dy\,d\theta=1$. Each term of $V_k$ increases with $r$: $\sigma^2=(r^2-1)^2/(4r^2)$, $\sigma'=(r^2-r^{-2})/2$ and $k^2W=k^2(1-r^{-2})$. So $V_k\ge V_k(r_{\rm in})$, and the min–max principle compared with $-\partial_y^2+V_k(r_{\rm in})$ on the same interval gives the bound. A mode with $\omega\le R$ then has $|m|\sqrt{W(r_{\rm in})}\le R$ and $j\pi/L\le R$. $\square$

**Lemma 2 (vertices).** For a pair with $m+n=\pm M$, write $v=v_{|m|,i}$, $w=v_{|n|,j}$, $\omega_i,\omega_j$ for their frequencies, and $c=1/(4\sqrt{\omega_i\omega_j})$. Then

$$
\Gamma^a=c\int dy\,f\bigl[(D_yv)(D_yw)-(\omega_i\omega_j+mnW)\,vw\bigr]\equiv A,\qquad
\Gamma^b=\mp i\,c\int dy\,\beta\,(\omega_in+\omega_jm)\,vw\equiv\mp i\,S,
$$

and $\Gamma^a=\Gamma^b=0$ unless $m+n=\pm M$. The $-M$ branch has the same products $\overline{\Gamma^b}\Gamma^a$ as the $+M$ branch under $(m,n)\mapsto(-m,-n)$. Hence

$$
\sum_{\rm pairs}F(E)\,Z_{ba}=i\sum_{m+n=M}\ \sum_{i,j}F(E)\,A\,S
$$

for any function $F$, where the right side is the ordered sum over signed $m$ with $n=M-m$ and over all radial indices.

*Proof.* The creation parts of the fields at $t=0$ are $\phi^-=\sum_\lambda a^\dagger_\lambda\bar u_\lambda$ and $\pi^-=\sum_\lambda a^\dagger_\lambda\,i\omega_\lambda r\bar u_\lambda$. By Lemma 1, $\sqrt r\,\partial_y\bar u_\lambda=D_yv\,e^{-im\theta}/\sqrt{4\pi\omega_\lambda}$ and $\partial_\theta\bar u_\lambda=-im\bar u_\lambda$. The lapse vertex is $O_a=\tfrac12\int f\cos M\theta\,[\pi^2/r+r(\partial_y\phi)^2+rW(\partial_\theta\phi)^2]$. Its $a^\dagger a^\dagger$ part is $\tfrac12\sum_{\lambda\mu}a^\dagger_\lambda a^\dagger_\mu\int dy\,d\theta\,f\cos M\theta\,e^{-i(m+n)\theta}[D_yvD_yw-(\omega_i\omega_j+mnW)vw]/(4\pi\sqrt{\omega_i\omega_j})$. The angular integral is $\pi(\delta_{m+n,M}+\delta_{m+n,-M})$, which gives $\Gamma^a$. The shift vertex is $O_b=\int\beta\sin M\theta\,\tfrac12(\pi\partial_\theta\phi+\partial_\theta\phi\,\pi)$. Symmetrizing its $a^\dagger a^\dagger$ coefficient over $\lambda\leftrightarrow\mu$ gives $\tfrac12(\omega_in+\omega_jm)\,vw\,e^{-i(m+n)\theta}/(4\pi\sqrt{\omega_i\omega_j})$, and $\int\sin M\theta\,e^{-iK\theta}d\theta=-i\pi(\delta_{K,M}-\delta_{K,-M})$ gives $\Gamma^b$. Under $(m,n)\mapsto(-m,-n)$, $A$ is unchanged, $S$ changes sign and the branch factor $\mp i$ changes sign, so $\overline{\Gamma^b}\Gamma^a=i\,S\,A$ on both branches. The ordered sum over both branches is twice the ordered sum over one, and the pair sum is half the ordered sum. $\square$

**Lemma 3 (growth of the pair measure).** There is a constant $c_{ab}$ with $\sum_{{\rm pairs},\,E\le R}|Z_{ba}|\le c_{ab}R^4$ for $R\ge1$.

*Proof.* Fix a sector $k=|m|$ and put $e_\lambda=(D_yv_\lambda,\ \omega_\lambda v_\lambda,\ m\sqrt W v_\lambda)/\omega_\lambda\in L^2([y_{\rm in},y_{\rm out}];\mathbb R^3)$. Since $\langle D_yv_\lambda,D_yv_\mu\rangle+m^2\langle Wv_\lambda,v_\mu\rangle=\langle v_\lambda,\Omega_k^2v_\mu\rangle=\omega_\mu^2\delta_{\lambda\mu}$, we get $\langle e_\lambda,e_\mu\rangle=2\delta_{\lambda\mu}$. So $c\mapsto\sum_\lambda c_\lambda e_\lambda$ has norm $\sqrt2\,\|c\|$. By Lemma 2, $A_{\lambda\mu}=\tfrac14\sqrt{\omega_\lambda\omega_\mu}\,\langle e_\lambda,F e_\mu\rangle$ with the pointwise matrix $F=f\operatorname{diag}(1,-1,-1)$. Likewise $S_{\lambda\mu}=\tfrac14\sqrt{\omega_\lambda\omega_\mu}\,[\langle e^{(2)}_\lambda,(\beta/\sqrt W)e^{(3)}_\mu\rangle+\langle e^{(3)}_\lambda,(\beta/\sqrt W)e^{(2)}_\mu\rangle]$, using $W\ge W(r_{\rm in})>0$. Restrict to modes with $\omega\le R$. Each block between sectors $m$ and $n=M-m$ then has operator norm at most $\tfrac12\|f\|_\infty R$ for $\Gamma^a$ and $\|\beta/\sqrt W\|_\infty R$ for $\Gamma^b$. Each branch of the restricted matrix maps each sector to exactly one sector, so its norm is the largest block norm. Its squared Hilbert–Schmidt norm is at most its rank, $N(R)$, times its squared norm, which is $O(R^4)$ by Lemma 1. A pair with $E\le R$ has both frequencies $\le R$, so Cauchy–Schwarz gives the claim. $\square$

**Lemma 4 (Kubo formula).** Let $H(t)=H_0+\kappa\,p(t)\,O_a$, regularized by keeping only modes with $\omega\le R$. Then to first order $\delta\langle O_b(t)\rangle=-\kappa\,(K^R_{ba}\ast p)(t)$, where $K^R_{ba}$ is the kernel of Theorem 1 with the pair sum restricted to the regularized modes.

*Proof.* First-order time-dependent perturbation theory gives $\delta\langle O_b(t)\rangle=-i\kappa\int_{-\infty}^tdt'\,p(t')\langle0|[O_b(t),O_a(t')]|0\rangle$ [Kubo 1957]. Only the $aa$ part of $O_b$ and the $a^\dagger a^\dagger$ part of $O_a$ contribute to $\langle0|O_b(t)O_a(t')|0\rangle$ beyond c-numbers, which cancel in the commutator. This gives $\langle0|O_b(t)O_a(0)|0\rangle=\sum_{\rm pairs}Z_{ba}e^{-iEt}+\text{const}$, and the reversed product is its complex conjugate. So $i\theta(t)\langle[O_b(t),O_a(0)]\rangle=i\theta(t)\sum(Z e^{-iEt}-\bar Ze^{iEt})=2\theta(t)\sum[\operatorname{Re}Z\sin Et-\operatorname{Im}Z\cos Et]$. $\square$

**Proof of Theorem 1.** Expand $h=\kappa h_1'+\kappa^2h_2+O(\kappa^3)$ with $h_1'=p\,a$. At order $\kappa$, $X[h_1']=T^{\rm ext}$, which holds by construction. At order $\kappa^2$, $X[h_2]=T_1$, where $\kappa T_1$ is the pulse-induced change of $\langle T_{\mu\nu}\rangle_{\rm ren}$ caused by the metric $\kappa\,p\,a$.

The static backreaction of $\langle T\rangle_{\rm ren}$ on the background is independent of the pulse. It changes the pulse-induced response only at relative order $\kappa$, hence the read only at order $\kappa^3$.

On the read window $h_1'=0$, so the metric there is the background to order $\kappa$. Any renormalization prescription for $\langle T_{\mu\nu}\rangle$ at a point depends only on the metric near that point through local geometric subtractions [Décanini, Folacci 2008]. On the read window the subtraction is therefore the background one, which cancels in the pulse-induced change. Prescriptions differ by local conserved tensors built from the metric, and these vanish there for the same reason. The explicit metric dependence of the stress operator is likewise local in $h_1$ and vanishes there. What remains is the response of the operator through the evolution, and for the paired quantity $-\tfrac12\int\sqrt{-\bar g}\,b_{\mu\nu}T^{\mu\nu}=O_b+\text{const}$ Lemma 4 gives it. Hence on the read window

$$
C_b(t)=\kappa^2\Bigl(-\tfrac12\int\sqrt{-\bar g}\,b_{\mu\nu}T_1^{\mu\nu}\Bigr)=\kappa\,\delta\langle O_b(t)\rangle=-\kappa^2(K_{ba}\ast p)(t)+O(\kappa^3).
$$

Contact terms of $K$, that is distributions supported at $t=t'$, do not contribute because $q(t)p(t')=0$ whenever $t\le t'$.

For the regularized kernel, integrate against $q$ and $p$. Since $t-t'>0$ on the supports, $\theta=1$ there, and $\int\!\!\int q(t)p(t')e^{iE(t-t')}=\hat q(E)\overline{\hat p(E)}$. The integrand of the pair sum is then bounded by $2|Z|\,|\hat p\hat q|\le2c|Z|(1+E)^{-5}$. With $\mu(E)=\sum_{E'\le E}|Z|\le c_{ab}E^4$ (Lemma 3), integration by parts gives $\int(1+E)^{-5}d\mu(E)\le5\int\mu(E)(1+E)^{-6}dE<\infty$. So the sum converges absolutely, uniformly in the regulator. Any bounded regulator that tends to one pair by pair (hard energy cutoffs, smooth damping) gives the same limit by dominated convergence. $\square$

For the windows above, $\hat p\hat q=s(E)^{12}e^{iE\Delta}$, which satisfies the hypothesis, and Lemma 2 gives the explicit form used in the computation:

$$
\int q\,C_b\,dt=2\kappa^2\sum_{m+n=M}\ \sum_{i,j}A\,S\,s(E)^{12}\cos(E\Delta)+O(\kappa^3).
$$

**Proof of Proposition 2.** With the extra term, the linearized equation becomes $X[h]+\kappa\mathcal L[h]=\kappa(T^{\rm ext}+\delta\langle T\rangle)$. Here $\mathcal L$ is a linear local differential operator, the linearization of the field-equation contribution of $\mathcal L_4$. That contribution vanishes on the background because $\mathcal L_4$ vanishes there to second order, and the factor $\kappa$ is the stated normalization. Expanding as before, the order-$\kappa$ equation is unchanged. At order $\kappa^2$, $X[h_2]=T_1-\mathcal L[p\,a]$. The second term is supported where $p\,a\ne0$, so on the read window $X[h_2]=T_1$ exactly as before. $T_1$ is the scalar response to $\kappa\,p\,a$, which does not involve $\mathcal L$. Whether one holds the source $T^{\rm ext}$ or the leading metric fixed changes the metric only at order $\kappa^2$ inside the pulse, and that reaches the read only at order $\kappa^3$. $\square$

If instead curvature-squared terms enter at the same order as the Einstein term, they change the classical theory. For example, a $(R+6)^2$ term then propagates an additional scalar degree of freedom with its own after-pulse tails. That is a different parent theory, and Proposition 2 does not apply to it.

**Lemma 5 (pure-gauge identity).** Let $C$ be the shift port $v_C^y=-f'(y)\cos M\theta$, $v_C^\theta=M\,W f\sin M\theta$. Then $\Gamma^C=iE\,\Gamma^a$ on every pair.

*Proof.* The perturbation $\mathcal L_\xi\bar g$ with $\xi=P\,\partial_t$ and $P=p(t)f(y)\cos M\theta$ has $h_{tt}=-2F_0\dot P$ and $h_{ti}=-F_0\partial_iP$, and $h_{ij}=0$. In ADM form this is $\delta N/N=\dot P$ and $\delta N^i=-F_0\gamma^{ij}\partial_jP$, so $\delta H=\dot p\,O_a+p\,O_C$. To first order in the interaction picture, the amplitude it creates on a pair is $-i\int dt\,e^{iEt}[\dot p\,\Gamma^a+p\,\Gamma^C]=-i\,\hat p(E)\,[-iE\,\Gamma^a+\Gamma^C]$. A diffeomorphism of compact support leaves the late-time field and state unchanged, so this amplitude vanishes for every $p$, which gives the identity. $\square$

The identity involves the vertex formulas of Lemma 2, including their normalization, and serves as a numerical check of the implementation.

**Remark (no free local term in the in-pulse response either).** A local ambiguity of the renormalized stress tensor of a massless field in three dimensions would be the metric variation of $\int\sqrt{-g}\,\mathcal L$ with $\mathcal L$ of mass dimension 3. No dimensionful parameter is available. Parity-even curvature scalars have even dimension, and the only dimension-3 local term, the gravitational Chern–Simons form, is parity-odd. Décanini and Folacci find for $D=3$ the ambiguity $Am^3g_{\mu\nu}+Bm\,G_{\mu\nu}$, which vanishes at $m=0$ [Décanini, Folacci 2008, Sec. IV A 2, Eq. (135); the printed equation has $m^2$ on the Einstein-tensor term, but their text names the Lagrangian $mR$, so the power is $m$ by dimension]. Theorem 1 does not need this remark. It matters only for reads that overlap the pulse, which we do not compute.

## Checks and worked example

**The computation.** For each $|m|$ the radial operator $\Omega_{|m|}^2$ is discretized in the Dirichlet sine basis $\sqrt{2/L}\sin(p\pi(y-y_{\rm in})/L)$, $p=1,\dots,N_s$. The potential matrix elements are computed by quadrature, and the lowest $n_r$ eigenpairs are kept. Angular labels are restricted to $|m|,|n|\le m_{\max}$. The read is the explicit form above, folded by the symmetry $(m,i)\leftrightarrow(n,j)$: weight 2 for $m\ne n$ and 1 for $m=n$. A panel is one choice $(N_s,m_{\max},n_r)$. The values in Computation 3 come from panels $(N_s,m_{\max},n_r)=$ $(192,224,88)$, $(216,324,108)$, $(220,330,110)$, $(324,432,162)$, $(432,540,216)$ and $(648,864,324)$, plus $(864,1188,432)$ for $M=112$, with Simpson quadrature on 4096 cells. In those panels every pair sum was also recorded in unit energy bins.

**The enclosure recipe.** Write the continuum read as $S(R_c)+T(R_c)+G$.

1. *Completeness energy.* Any pair missing from a panel contains a mode whose radial index exceeds $n_r$ or whose angular label exceeds $m_{\max}$, and its partner has angular label $M-m$. Lemma 1 bounds both frequencies from below. Minimizing the sum of the two bounds over the missing configurations gives an energy $R_c$ below which every continuum pair is in the panel. For the largest panels the angular limit is binding. For example, for $M=3$ the cheapest missing pair has $|m|=865$, $|n|=862$, and $\sqrt{(\pi/L)^2+V_{865}(r_{\rm in})}+\sqrt{(\pi/L)^2+V_{862}(r_{\rm in})}\approx528.8$. The results are $R_c=528$ ($M=3$) and $R_c=693$ ($M=112$), rounded down.
2. *Tail above $R_c$.* Since $|s(E)|^{12}\le(6\varphi/E)^{12}$, if the measure $\mu(E)=\sum_{E'\le E}|A\,S|$ (ordered and folded as above) obeys $\mu(E)\le CE^4$ for $E\ge R_c$, integration by parts gives $|T|\le2\kappa^2\cdot\tfrac{12}{8}(6\varphi)^{12}C R_c^{-8}=3\kappa^2(6\varphi)^{12}CR_c^{-8}$. The exponent 4 is Lemma 3. The constant is measured: $C$ is the largest value of $\mu(R)/R^4$ on $[R_c/2,R_c]$, which gives $C=2.61\times10^{-8}$ ($M=3$) and $1.67\times10^{-5}$ ($M=112$).
3. *Discretization.* $G$ is bounded by twice the change of the read between the two largest panels. This covers geometric convergence with ratio at most $2/3$ per panel step.
4. *Point value and radius.* The point value is the read on the largest panel, and the radius is the sum of the bounds in steps 2 and 3. Because the window tail decays like $R_c^{-8}$, no extrapolation in the cutoff is needed for these reads. The same method extrapolates frequency-domain reads, whose tails decay slowly, by a Richardson power-law fit on three complete cutoffs [Richardson 1911]; we do not report those reads here.

The step-3 term dominates the radius for $M=3$ (for example $1.1\times10^{-16}$ absolute at $\Delta=\varphi$). The step-2 term dominates for $M=112$ ($1.06\times10^{-22}$ absolute at every delay). This is a convergence-plus-bound enclosure: the exponents are proved, but $C$ and the panel-to-panel change are measured, and step 3 assumes the stated convergence rate. An interval-arithmetic certificate would also need validated eigenpairs and a proved bound on $C$. We did not do that.

**Reproduction on a small panel.** The script below implements the same formulas independently, using Gauss–Legendre quadrature with 1600 nodes for the matrix elements and the overlaps. It runs in about 3 seconds on one core. It also checks the exact identity of Lemma 5 by reporting $\max|\Gamma^C-iE\Gamma^a|/\max|E\Gamma^a|$ over pairs with $E<75$. Measured output:

| Panel $(N_s,n_r,m_{\max})$ | $M$ | Reads at $\Delta=\varphi,\varphi^2,\varphi^3$ | Max relative deviation from Computation 3 | Ward residual |
| --- | --- | --- | --- | --- |
| $(56,24,64)$ | 3 | $4.823059687\times10^{-9}$, $-3.507464515\times10^{-8}$, $-2.320122107\times10^{-8}$ | $8.2\times10^{-5}$ | $1.9\times10^{-4}$ |
| $(96,40,112)$ | 3 | $4.822693904\times10^{-9}$, $-3.507444878\times10^{-8}$, $-2.320127497\times10^{-8}$ | $5.9\times10^{-6}$ | $7.1\times10^{-6}$ |
| $(192,88,224)$ | 3 | $4.822666251\times10^{-9}$, $-3.507443366\times10^{-8}$, $-2.320128003\times10^{-8}$ | $1.2\times10^{-7}$ | $2.5\times10^{-8}$ |
| $(96,40,112)$ | 112 | $-4.866437966\times10^{-17}$, $1.030394337\times10^{-15}$, $-1.374966540\times10^{-15}$ | $1.8\times10^{-4}$ | $1.3\times10^{-8}$ |
| $(192,88,224)$ | 112 | $-4.866870773\times10^{-17}$, $1.030414893\times10^{-15}$, $-1.374713507\times10^{-15}$ | $1.4\times10^{-6}$ | $9.1\times10^{-11}$ |

The small panels converge toward the enclosed values. On the largest panel of the script the deviations, $1.2\times10^{-7}$ and $1.4\times10^{-6}$, are of the size expected from a panel smaller than those used for the enclosure. The $(56,24,64)$ panel with $M=112$ is omitted from the table: its angular limit is below the harmonic, so it misses most pairs and is off by 86%.

```python
import time
import numpy as np

PHI = (1 + 5 ** 0.5) / 2
KAPPA = 4e-4
Y_IN, Y_OUT = np.arctanh(-1 / np.tan(0.81)), np.arctanh(-1 / np.tan(1.55))   # walls r = tan 0.81, tan 1.55
L = Y_OUT - Y_IN
xg, wg = np.polynomial.legendre.leggauss(1600)
y = Y_IN + (xg + 1) * L / 2; wy = wg * L / 2                                   # quadrature in tortoise y
r = -1 / np.tanh(y); F0 = r * r - 1; a = F0 / (2 * r); W = F0 / r ** 2


def bump(x):
    out = np.zeros_like(x); s = abs(x) < 1
    out[s] = np.exp(1 - 1 / (1 - x[s] ** 2)); return out


def bump_prime(x):
    out = np.zeros_like(x); s = abs(x) < 1
    out[s] = -2 * x[s] / (1 - x[s] ** 2) ** 2 * np.exp(1 - 1 / (1 - x[s] ** 2)); return out


H = 0.17 * L
f = bump((y - Y_IN - 0.43 * L) / H); fp = bump_prime((y - Y_IN - 0.43 * L) / H) / H   # lapse profile
b = bump((y - Y_IN - 0.62 * L) / H)                                                     # shift profile


def panel(N, keep):
    """Dirichlet sine-Galerkin radial modes: Omega_k^2 = -d_y^2 + a^2 + a' + k^2 W."""
    p = np.arange(1, N + 1)
    S = np.sqrt(2 / L) * np.sin(np.outer(p, y - Y_IN) * np.pi / L)
    dS = np.sqrt(2 / L) * (p[:, None] * np.pi / L) * np.cos(np.outer(p, y - Y_IN) * np.pi / L)
    cache = {}

    def radial(k):
        if k not in cache:
            V = a * a + F0 * (1 + r ** -2) / 2 + k * k * W
            ev, C = np.linalg.eigh(np.diag((p * np.pi / L) ** 2) + (S * (wy * V)) @ S.T)
            v = C[:, :keep].T @ S
            cache[k] = (np.sqrt(ev[:keep]), v, C[:, :keep].T @ dS - v * a)   # omega, v, D_y v
        return cache[k]
    return radial


def after_pulse(M, N, keep, ang, delays=PHI ** np.arange(1, 4)):
    radial = panel(N, keep); out = np.zeros(len(delays)); ward = ref = 0.0
    ip = lambda u, g, w: (u * (wy * g)) @ w.T
    for m in range(M - ang, M // 2 + 1):                     # ordered sum over m + n = M, folded
        n = M - m
        om, v, dv = radial(abs(m)); on, w, dw = radial(abs(n))
        wi, wj = om[:, None], on[None, :]; E = wi + wj; c = 1 / (4 * np.sqrt(wi * wj))
        A = c * (ip(dv, f, dw) - wi * wj * ip(v, f, w) - m * n * ip(v, f * W, w))      # lapse vertex
        S = c * (wi * n + wj * m) * ip(v, b, w)                                          # M_B = -i S
        G = -c * (wi * ip(v, fp, dw) + wj * ip(dv, fp, w) + M * (wi * n + wj * m) * ip(v, f * W, w))
        low = E < 75                                                                     # Ward: G = E A
        ward = max(ward, np.abs(G - E * A)[low].max(initial=0)); ref = max(ref, np.abs(E * A)[low].max(initial=0))
        win = np.sinc(E / (6 * PHI) / np.pi) ** 12                                       # p-hat * q-hat
        out += [np.sum((1 if m == n else 2) * 2 * A * S * win * np.cos(E * d)) for d in delays]
    return KAPPA ** 2 * out, ward / ref


t0 = time.time()
enclosed = {3: (4.822665687e-9, -3.507443335e-8, -2.320128013e-8),
            112: (-4.866864132e-17, 1.030414895e-15, -1.374713494e-15)}
for N, keep, ang in ((56, 24, 64), (96, 40, 112), (192, 88, 224)):
    for M in (3, 112):
        R, ward = after_pulse(M, N, keep, ang)
        rel = np.abs(R / np.array(enclosed[M]) - 1)
        print("sines %3d  levels %2d  |m|<=%3d  M=%3d  reads %s  max rel. dev. %.1e  Ward %.1e"
              % (N, keep, ang, M, np.array2string(R, formatter={'float_kind': lambda x: '%.9e' % x}), rel.max(), ward))
print("time %.1f s" % (time.time() - t0))
```

In the script, `G` is $-i\,\Gamma^C$ and `S` is $i\,\Gamma^b$ on the $+M$ branch, so Lemma 5 reads `G = E A`.

## Scope and remarks

- **What is proved.** Theorem 1 and Proposition 2 are proved at the level of rigor of semiclassical perturbation theory. The regularization argument shows that the after-pulse sum is regulator-independent. We do not construct the renormalized stress tensor on the walled annulus, and the locality of renormalization ambiguities is taken from the cited literature.
- **What is computed.** Computation 3 is a numerical result, enclosed by the convergence-plus-bound recipe above with proved exponents and measured constants. It is not interval arithmetic, and we did not rerun the large panels for this note. The script reproduces the values on smaller panels.
- **Parent theory.** Semiclassical Einstein gravity with $\Lambda=-1$, a classical metric, one massless minimally coupled scalar in its ground state, Dirichlet walls, and a drive of compact support. Graviton loops are excluded by this definition. We expect them to add no local curvature in the source-free interior, because three-dimensional gravity has no local propagating gravitons; wall and edge contributions were not computed.
- **Not covered.** Reads that overlap the pulse, frequency-domain reads (which need subtraction of the low-order Taylor coefficients of the kernel), and orders beyond $\kappa^2$.
- **Novelty.** The structural facts used here are standard in semiclassical linear response: the retarded commutator, the locality of renormalization ambiguities, and the irrelevance of contact terms at separated times. We did not find in the literature this specific statement, that the after-pulse BTZ read is parameter-free at order $\kappa^2$ and independent of curvature-squared counterterms, nor an enclosed value of it.

## References

1. M. Bañados, C. Teitelboim, J. Zanelli, "The black hole in three-dimensional space-time," Phys. Rev. Lett. 69, 1849 (1992), arXiv:hep-th/9204099.
2. R. Kubo, "Statistical-mechanical theory of irreversible processes. I. General theory and simple applications to magnetic and conduction problems," J. Phys. Soc. Jpn. 12, 570 (1957), doi:10.1143/JPSJ.12.570.
3. P. R. Anderson, C. Molina-París, E. Mottola, "Linear response, validity of semi-classical gravity, and the stability of flat space," arXiv:gr-qc/0209075.
4. Y. Décanini, A. Folacci, "Hadamard renormalization of the stress-energy tensor for a quantized scalar field in a general spacetime of arbitrary dimension," Phys. Rev. D 78, 044025 (2008), arXiv:gr-qc/0512118.
5. L. F. Richardson, "The approximate arithmetical solution by finite differences of physical problems involving differential equations, with an application to the stresses in a masonry dam," Phil. Trans. R. Soc. Lond. A 210, 307 (1911), doi:10.1098/rsta.1911.0009.
