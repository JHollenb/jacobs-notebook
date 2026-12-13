# Maximal globally hyperbolic vacuum developments form a rich family

The Physics Commons registration request includes this proof. [Problem 5 registration](https://github.com/OpenRSI-Foundation/physics-commons/issues/695)

## Abstract

Panagiotopoulos, Sparling and Christodoulou call a family of spacetimes on $\mathbb R^4$ rich if a generically ergodic Polish group action Borel-reduces to isometry on the family; rich families admit no complete Borel observable with values in a Polish space. Their Problem 5 asks, among other cases, whether the family DCD of maximal globally hyperbolic developments of Cauchy data is rich. We prove that it is, already for vacuum data with $\Lambda=0$. We construct a continuous map $a\mapsto g_a$ from binary sequences $\{0,1\}^{\mathbb Z}$ to smooth Lorentzian metrics on $\mathbb R^4$ such that each $(\mathbb R^4,g_a)$ is the maximal globally hyperbolic development of explicit real-analytic vacuum Cauchy data on $\mathbb R^3$, and $g_a$, $g_b$ are isometric exactly when $a$ and $b$ differ by a shift. The metrics are of polarized Gowdy form with a non-compact spatial line, and the bits enter through a band-limited profile on that line. Maximality follows from a uniform curvature blow-up as the areal time goes to zero together with an extension of the two translation symmetries to the maximal development. The classification uses two curvature invariants with independent gradients and a Fourier-support argument with three reference modes. Symbolic identities used in the proof are checked by short sympy scripts that run in seconds.

## Problem

Let $M$ be a smooth manifold. A spacetime on $M$ is a smooth Lorentzian metric on $M$, a smooth section of $(TM\otimes TM)^*$, and the set of spacetimes carries the compact-open $C^\infty$ topology and its Borel $\sigma$-algebra. Two metrics satisfy $g\simeq_{\rm diff}\tilde g$ if there is a diffeomorphism $\Phi$ of $M$ with $\Phi^*\tilde g=g$. A Polish $G$-space $G\curvearrowright X$ is *generically ergodic* if some orbit is dense and every orbit is meager. In [PSC23]: "A family $S$ of spacetimes is called rich, if there exists a generically ergodic Polish $G$-space $G\curvearrowright X$ together with a Borel reduction $r$ from $(X,\simeq_G)$ to $(S,\simeq_{\rm diff})$", that is, a Borel map $r:X\to S$ with $\alpha\simeq_G\beta\iff r(\alpha)\simeq_{\rm diff}r(\beta)$. They prove that no concrete (Polish-valued) complete observable on a rich family is Borel definable (their Theorem 1), that the nonexistence of any complete concrete observable is consistent with ZF + DC (their Theorem 2), and that the vacuum solutions on $\mathbb R^4$ form a rich family, using plane waves (their Theorem 3). They then write [PSC23, p. 5]:

> Consider for example the collections AF, DCD, VS$_+$, VS$_-$ of all spacetimes on $\mathbb R^4$ which are asymptotically flat, maximal globally hyperbolic developments of a Cauchy data set, and Λ-vacuum solutions with positive or negative cosmological constant Λ, respectively. […] **Problem 5** Which of the families above are rich?
>
> Preliminary results not provided here suggest that DCD is indeed rich, but this requires some different techniques than the ones presented in this letter.

Plane waves are not globally hyperbolic [Pen65], so the plane-wave family of [PSC23] does not settle DCD. The letter does not say which field equations the Cauchy data satisfy. A family containing a rich family is rich (the same reduction works), so a proof for vacuum developments settles DCD under every reading that counts vacuum data as Cauchy data. This document treats DCD. The families AF and VS$_\pm$ are treated in the companion note [Rich vacuum families for Problem 5 of Panagiotopoulos–Sparling–Christodoulou](rich-vacuum-families-for-psc-problem-5.md).

## Main result

Let $X=\{0,1\}^{\mathbb Z}$ with the product topology and the shift action $(k\cdot\alpha)_n=\alpha_{n-k}$ of $\mathbb Z$; write $\alpha\simeq_{\mathbb Z}\beta$ if $\beta=k\cdot\alpha$ for some $k\in\mathbb Z$. Let $\mathrm{DCD}_0$ be the set of smooth Lorentzian metrics $g$ on $\mathbb R^4$ for which there are a smooth vacuum Cauchy data set $(\Sigma,h,K)$ ($\Lambda=0$), an embedding $\phi:\Sigma\to\mathbb R^4$ and a time orientation such that $(\mathbb R^4,g,\phi)$ is a maximal globally hyperbolic development of $(\Sigma,h,K)$ (Definitions 2.1–2.2 below).

**Theorem 6.1.** There is a continuous map $r:X\to\mathrm{DCD}_0$, for the compact-open $C^\infty$ topology on the target, such that each $(\mathbb R^4,r(a))$ is the maximal globally hyperbolic development of explicit real-analytic vacuum Cauchy data on $\mathbb R^3$, and for all $\alpha,\beta\in X$
$$\alpha\simeq_{\mathbb Z}\beta\iff r(\alpha)\simeq_{\rm diff}r(\beta).$$
Consequently $\mathrm{DCD}_0$ is rich, and so is every family of spacetimes on $\mathbb R^4$ containing $r(X)$; in particular DCD is rich under any reading of "Cauchy data set" that includes vacuum data.

**Corollary 6.2.** Let $S$ be any family of spacetimes on $\mathbb R^4$ containing $r(X)$ (for example $\mathrm{DCD}_0$, or DCD under the vacuum reading). (1) No complete observable on $S$ with values in a Polish (or standard Borel) space is Borel. (2) No countable family of Borel observables into Polish spaces is complete. (3) There is no Borel map $S\to S$ selecting one representative of each isometry class. (4) It is consistent with ZF + DC that no complete concrete observable on $S$ exists.

## Setup and notation

### 2.1 Descriptive set theory

A space is *Polish* if separable and completely metrizable. A set is *meager* if it is a countable union of nowhere dense sets, *comeager* if its complement is meager, and has the *Baire property* if it differs from an open set by a meager set. A map is *Baire-measurable* if preimages of open sets have the Baire property; Borel maps are Baire-measurable. $X=\{0,1\}^{\mathbb Z}$ is compact metrizable and perfect, $\mathbb Z$ is a discrete Polish group, and the shift is continuous. Basic open sets are cylinders $U_p=\{\alpha:\alpha|_A=p\}$, $A\subset\mathbb Z$ finite. An *observable* $f:S\to R$ is constant on isometry classes; it is *complete* if $f(g)=f(\tilde g)$ implies $g\simeq_{\rm diff}\tilde g$.

### 2.2 Spacetimes, Cauchy data and developments

Spacetimes have signature $(-,+,+,+)$. A piecewise $C^1$ curve is causal (timelike) if its tangents are nonzero and causal (timelike). A future-directed causal curve $\gamma:[0,b)\to M$ is future-inextendible if $\gamma(u)$ has no limit as $u\to b$; similarly in the past. A *Cauchy surface* is a subset met exactly once by every inextendible timelike curve; a spacetime is *globally hyperbolic* if it has one [Ger70]. The Kretschmann scalar is $R_{abcd}R^{abcd}$. A vector field $Y$ is Killing if $\mathcal L_Yg=0$. On a connected spacetime a Killing field is determined by its value and covariant derivative at one point, and two isometric embeddings of a connected spacetime into another of the same dimension that agree at one point with the same differential there agree everywhere [O'N83, Ch. 3, Ch. 9].

**Definition 2.1.** A *smooth vacuum Cauchy data set* is $(\Sigma,h,K)$: a smooth 3-manifold, a Riemannian metric, and a symmetric 2-tensor with $R[h]-|K|_h^2+(\operatorname{tr}_hK)^2=0$ and $\operatorname{div}_hK-d\operatorname{tr}_hK=0$.

**Definition 2.2.** A *globally hyperbolic development* (GHD) of $(\Sigma,h,K)$ is $(M,g,\phi)$ with $(M,g)$ time-oriented, globally hyperbolic and Ricci-flat, and $\phi:\Sigma\to M$ an embedding onto a Cauchy surface with $\phi^*g=h$ and $K$ the pull-back of the second fundamental form $\tfrac12\mathcal L_ng$ for the future unit normal $n$. It is *maximal* (an MGHD) if for every GHD $(M',g',\phi')$ of the same data there is a time-orientation-preserving isometric embedding $\iota:M'\to M$ with $\iota\circ\phi'=\phi$.

**Theorem 2.3** (Choquet-Bruhat–Geroch [CBG69]; see also [Sbi16], [Rin09]). Every smooth vacuum Cauchy data set has an MGHD, and any two MGHDs $(M_i,g_i,\phi_i)$ of the same data are related by a time-orientation-preserving isometry $\psi:M_1\to M_2$ with $\psi\circ\phi_1=\phi_2$.

### 2.3 Band-limited functions

$\hat f(k)=\int f(x)e^{-2\pi ikx}dx$, extended to tempered distributions; frequencies are in cycles per unit $x$. For $R>0$ let $\mathcal B_R=\{f\in C_b(\mathbb R):\operatorname{supp}\hat f\subset[-R,R]\}$ with $\|f\|=\sup|f|$.

**Lemma 2.5.** (a) $\mathcal B_R$ is a closed subspace of $C_b(\mathbb R)$, hence a Banach space. (b) Every $f\in\mathcal B_R$ is smooth, $f^{(j)}\in\mathcal B_R$ and $\|f^{(j)}\|\le(2\pi R)^j\|f\|$ (Bernstein). (c) If $f\in\mathcal B_R$ and $\phi$ is Schwartz, then $\phi*f$ is bounded and smooth with $\widehat{\phi*f}=\hat\phi\hat f$; in particular $\operatorname{supp}\widehat{\phi*f}\subset\operatorname{supp}\hat f$.

*Proof.* (a) Uniform convergence implies convergence in $\mathcal S'$, and the support condition passes to $\mathcal S'$-limits. (b) Let $\chi\in C_c^\infty$ equal $1$ near $[-R,R]$ and $\phi=\mathcal F^{-1}\chi$. Then $\hat f=\chi\hat f$, so $f=\phi*f$ is smooth and $f^{(j)}=\phi^{(j)}*f$ is bounded with the same Fourier support. By the Paley–Wiener–Schwartz theorem [Hör90, Thm. 7.3.1] $f$ extends to an entire function of exponential type at most $2\pi R$, bounded on $\mathbb R$, and Bernstein's inequality for such functions [Boa54, Ch. 11] gives $\|f'\|\le2\pi R\|f\|$; iterate. (c) Standard for the convolution of a Schwartz function with a tempered distribution. ∎

Write $C_j=(10\pi)^j$, the Bernstein constant of $\partial_x^j$ on $\mathcal B_5$.

## Proof

### 3.1 The profile

Let $\operatorname{sinc}(z)=\sin(\pi z)/(\pi z)$, $\operatorname{sinc}(0)=1$. For $a\in X$ put
$$F_a(x)=\sum_{n\in\mathbb Z}a_n\operatorname{sinc}^2(x-n),\qquad q_a(x)=\cos(6\pi x)+\cos(8\pi x)+\sin(10\pi x)+\sin^2(\pi x)F_a(x).\tag{3.1}$$
The first three terms are *reference modes* at frequencies $3,4,5$; the last is the *coding term*, with frequencies in $[-2,2]$.

**Lemma 3.1.**
1. $0\le F_a\le1$, $F_a(n)=a_n$, $F_a\in\mathcal B_1$, and $F_a'(0)=0$.
2. $q_a\in\mathcal B_5$, $\|q_a\|\le4$ and $\|q_a^{(j)}\|\le4C_j$.
3. $\hat q_a$ is $\tfrac12(\delta_3+\delta_{-3})+\tfrac12(\delta_4+\delta_{-4})+\tfrac1{2i}(\delta_5-\delta_{-5})$ plus a distribution supported in $[-2,2]$. In particular $5\in\operatorname{supp}\hat q_a$.
4. $q_a'''(0)=-(10\pi)^3$ for every $a$.
5. $q_{k\cdot a}(x)=q_a(x-k)$.
6. If $a^{(m)}\to a$ in $X$, then $q_{a^{(m)}}\to q_a$ pointwise.

*Proof.* (1) The function $\xi\mapsto e^{2\pi ix\xi}$ on $[-\tfrac12,\tfrac12]$ has Fourier coefficients $\operatorname{sinc}(x-n)$, so Parseval gives $\sum_n\operatorname{sinc}^2(x-n)=1$, and $0\le F_a\le1$. On $|x|\le\rho$ the tail $\sum_{|n|>N}\operatorname{sinc}^2(x-n)\le\sum_{|n|>N}\pi^{-2}(|n|-\rho)^{-2}\to0$, so the series converges locally uniformly. $\operatorname{sinc}^2(m)=\delta_{m0}$ gives $F_a(n)=a_n$. The transform of $\operatorname{sinc}^2(\cdot-n)$ is $e^{-2\pi ikn}\max(0,1-|k|)$; the partial sums $F_N$ are bounded by $1$ and converge pointwise, hence in $\mathcal S'$, so $\operatorname{supp}\hat F_a\subset[-1,1]$. With $\phi$ as in Lemma 2.5(b) for $R=1$, $F_N'=\phi'*F_N\to\phi'*F_a=F_a'$ pointwise by dominated convergence. Each $F_N'(0)=0$ because $(\operatorname{sinc}^2)'$ vanishes at every integer (double zeros at $m\neq0$, evenness at $0$). So $F_a'(0)=0$.
(2), (3) $\sin^2(\pi x)=\tfrac12-\tfrac14(e^{2\pi ix}+e^{-2\pi ix})$, so the coding term lies in $\mathcal B_2$ with sup norm at most $1$. The reference modes contribute the stated point masses, outside $[-2,2]$. The derivative bounds are Lemma 2.5(b).
(4) By Leibniz, $(\sin^2(\pi x)F)'''(0)=6\pi^2F'(0)$ for smooth $F$, which is $0$ for $F=F_a$; the reference modes contribute $-(10\pi)^3$.
(5) $F_{k\cdot a}(x)=\sum_na_{n-k}\operatorname{sinc}^2(x-n)=F_a(x-k)$, and the reference modes and $\sin^2(\pi x)$ have period $1$.
(6) If $a^{(m)}$ and $a$ agree on $[-N,N]$, then $|F_{a^{(m)}}(x)-F_a(x)|\le\sum_{|n|>N}\operatorname{sinc}^2(x-n)\to0$. ∎

### 3.2 The field equations

On $M=(0,\infty)\times\mathbb R^3$ with coordinates $(t,x,y,z)$ consider
$$g=N^2(-dt^2+dx^2)+t\bigl(e^{P}dy^2+e^{-P}dz^2\bigr),\qquad N^2=e^{\lambda/2}t^{-1/2},\tag{3.2}$$
with smooth $P(t,x)$, $\lambda(t,x)$. These are the polarized Gowdy equations in areal time [Gow74; IM90], here with every spatial coordinate ranging over $\mathbb R$.

**Lemma 3.2 (symbolic).** If
$$P_{tt}+t^{-1}P_t-P_{xx}=0,\qquad\lambda_t=t(P_t^2+P_x^2),\qquad\lambda_x=2tP_tP_x,\tag{3.3}$$
then $\operatorname{Ric}[g]=0$. Moreover $\partial_x[t(P_t^2+P_x^2)]-\partial_t[2tP_tP_x]=-2tP_x(P_{tt}+t^{-1}P_t-P_{xx})$ (3.4), and the Gram determinant of $\partial_y,\partial_z$ is $t^2$.

*Proof.* Direct computation with arbitrary $P,\lambda$; see Checks (`check_vacuum.py`, which also confirms that $\operatorname{Ric}\neq0$ before (3.3) is imposed). The last two identities are immediate by hand. ∎

### 3.3 Solving the wave equation

Fix $w=\tfrac12$ and $\varepsilon>0$, and look for $P_a=w\log t+\varepsilon Q_a$. Since $w\log t$ solves the wave equation in (3.3), $P_a$ does exactly when $Q_a$ does. With $s=-\log t$ we have $t\partial_t=-\partial_s$ and $Q_{tt}+t^{-1}Q_t=e^{2s}Q_{ss}$, so the equation becomes
$$Q_{ss}=e^{-2s}Q_{xx},\qquad Q(0,x)=q_a(x),\quad Q_s(0,x)=0,\tag{3.5}$$
that is, $Q(t{=}1)=q_a$, $Q_t(t{=}1)=0$.

**Lemma 3.3 (solution operator).** For $k\in\mathbb R$ let $m(s,k)$ solve $\partial_s^2m=-e^{-2s}(2\pi k)^2m$, $m(0,k)=1$, $\partial_sm(0,k)=0$. Fix a real even $\chi\in C_c^\infty(\mathbb R)$ with $\chi=1$ on $[-6,6]$, put $\psi_s=\mathcal F^{-1}[\chi\,m(s,\cdot)]$ (real, since $\chi m$ is real and even in $k$), and for $q\in\mathcal B_5$ put $Q(s,x)=(\psi_s*q)(x)$. Then:
1. For all $j,l\ge0$ and compact $I\subset\mathbb R$, $\sup_{s\in I}\|\partial_s^j\partial_x^l\psi_s\|_{L^1}<\infty$, and $s\mapsto\partial_s^j\partial_x^l\psi_s$ is continuous into $L^1$.
2. $Q\in C^\infty(\mathbb R^2)$, $\partial_s^j\partial_x^lQ=(\partial_s^j\partial_x^l\psi_s)*q$, and $|\partial_s^j\partial_x^lQ(s,x)|\le\|q\|\sup_I\|\partial_s^j\partial_x^l\psi_s\|_{L^1}$ for $s\in I$.
3. $Q$ solves (3.5) with data $q$.
4. $Q(s,\cdot)\in\mathcal B_5$ for every $s$, and $s\mapsto Q(s,\cdot)$ is continuous into $\mathcal B_5$; the same holds for $\partial_s^j\partial_x^lQ$.
5. If $q_2(x)=q_1(x+h)$ then $Q_2(s,x)=Q_1(s,x+h)$.

*Proof.* $m$ is $C^\infty$ on $\mathbb R^2$ by smooth dependence on parameters. For $f_{j,l}(s,k)=\chi(k)(2\pi ik)^l\partial_s^jm(s,k)$, integrating by parts twice in $k$ gives $(1+4\pi^2x^2)|\mathcal F^{-1}f_{j,l}(s,\cdot)(x)|\le\|f_{j,l}(s,\cdot)\|_{L^1}+\|\partial_k^2f_{j,l}(s,\cdot)\|_{L^1}$, bounded for $s\in I$; the left side is $(1+4\pi^2x^2)|\partial_s^j\partial_x^l\psi_s(x)|$. Continuity in $s$ follows by dominated convergence with envelope $C(1+x^2)^{-1}$. This gives (1), and (2) follows by differentiating under the integral. For (3), $\partial_s^2\psi_s=\mathcal F^{-1}[-e^{-2s}(2\pi k)^2\chi m]=e^{-2s}\partial_x^2\psi_s$, so $Q_{ss}=e^{-2s}Q_{xx}$; $\psi_0=\mathcal F^{-1}\chi$ and $\chi=1$ near $\operatorname{supp}\hat q$, so $Q(0,\cdot)=q$ by Lemma 2.5(c); and $\partial_s\psi_0=0$. For (4), Lemma 2.5(c) gives $\widehat{Q(s,\cdot)}=\chi m(s,\cdot)\hat q$, supported in $[-5,5]$, and $\|Q(s)-Q(s')\|\le\|\psi_s-\psi_{s'}\|_{L^1}\|q\|$; the same argument applies to derivatives. (5) is immediate from the convolution. ∎

Let $Q_a$ be given by Lemma 3.3 with $q=q_a$. We use the same symbol as a function of $(s,x)$ and of $(t,x)$, $t=e^{-s}$; in Sections 3.4 and 5 the first argument is $t$, so $Q_a(1,\cdot)=q_a$.

### 3.4 The metric $g_a$

Set
$$\lambda_a(t,x)=\varepsilon q_a(x)+\int_1^tr\bigl[(\partial_tP_a)^2+(\partial_xP_a)^2\bigr](r,x)\,dr,\tag{3.6}$$
and let $g_a$ be (3.2) with $P=P_a$, $\lambda=\lambda_a$.

**Proposition 3.4.** For every $a\in X$ and $\varepsilon>0$:
1. $g_a$ is a smooth Ricci-flat Lorentzian metric on $M$.
2. Every slice $\Sigma_{t_0}=\{t=t_0\}$ is a Cauchy surface. Hence $(M,g_a)$ is globally hyperbolic, and with the time orientation of $\partial_t$ and $\phi(x,y,z)=(1,x,y,z)$ it is a GHD of the data induced on $\Sigma_1\cong\mathbb R^3$.
3. The induced data are $h_a=e^{\varepsilon q_a/2}dx^2+e^{\varepsilon q_a}dy^2+e^{-\varepsilon q_a}dz^2$ and
$$K_a=\tfrac12e^{\varepsilon q_a/4}\bigl(\tfrac12\varepsilon^2q_a'^2-\tfrac38\bigr)dx^2+\tfrac34e^{3\varepsilon q_a/4}dy^2+\tfrac14e^{-5\varepsilon q_a/4}dz^2,$$
real-analytic because $q_a$ is the restriction of an entire function (Lemma 2.5(b)).

*Proof.* (1) $P_a$ and $\lambda_a$ are smooth, and $\lambda_t=t(P_t^2+P_x^2)$ by construction. Let $\mu=\partial_x\lambda_a-2tP_tP_x$. Then $\partial_t\mu=\partial_x[t(P_t^2+P_x^2)]-\partial_t[2tP_tP_x]=0$ by (3.4) and the wave equation. At $t=1$, $\partial_tP_a=w+\varepsilon\partial_tQ_a=w$ and $\partial_xP_a=\varepsilon q_a'$, so $\mu(1,x)=\varepsilon q_a'-2w\varepsilon q_a'=0$ because $w=\tfrac12$. Hence $\mu\equiv0$, (3.3) holds, and Lemma 3.2 applies. The coefficients $N^2$, $te^{\pm P}$ are positive, so $g_a$ is Lorentzian.
(2) For a causal curve, $N^2(-\dot t^2+\dot x^2)+te^P\dot y^2+te^{-P}\dot z^2\le0$ gives $|\dot x|\le|\dot t|$, and $\dot t\neq0$ (otherwise all components vanish). So $t$ is strictly monotone and can be used as parameter, with
$$|dx/dt|\le1,\qquad|dy/dt|\le Nt^{-1/2}e^{-P/2},\qquad|dz/dt|\le Nt^{-1/2}e^{P/2}.\tag{3.7}$$
Let $\gamma$ be inextendible, parametrized by $t\in(t_-,t_+)$. If $t_+<\infty$, then $x(t)$ converges and $(t,x(t))$ stays in a compact subset of $(0,\infty)\times\mathbb R$, where the right sides of (3.7) are bounded; so $y,z$ converge and $\gamma$ has an endpoint in $M$, a contradiction. The same argument excludes $t_->0$. So every inextendible causal curve meets each slice exactly once.
(3) At $t=1$: $P_a=\varepsilon q_a$, $\lambda_a=\varepsilon q_a$, $\partial_tP_a=w$, $\partial_xP_a=\varepsilon q_a'$, $\lambda_t=w^2+\varepsilon^2q_a'^2$, and $K_{ij}=(2N)^{-1}\partial_tg_{ij}$ (no shift). For instance $K_{yy}=(2N)^{-1}e^P(1+tP_t)=\tfrac12e^{-\varepsilon q_a/4}e^{\varepsilon q_a}\cdot\tfrac32$. The three components are checked symbolically (`check_vacuum.py`, item (f)). ∎

### 3.5 Shift equivariance and continuity

**Lemma 3.5.** (1) If $\beta=k\cdot\alpha$, then $T_k(t,x,y,z)=(t,x-k,y,z)$ satisfies $T_k^*g_\alpha=g_\beta$. (2) $a\mapsto(P_a,\lambda_a)$ is continuous from $X$ into $C^\infty((0,\infty)\times\mathbb R)^2$ with the compact-open $C^\infty$ topology; hence $a\mapsto g_a$ is continuous.

*Proof.* (1) $q_\beta(x)=q_\alpha(x-k)$ (Lemma 3.1(5)), so $Q_\beta(s,x)=Q_\alpha(s,x-k)$ (Lemma 3.3(5)) and $\lambda_\beta(t,x)=\lambda_\alpha(t,x-k)$ by (3.6); the coefficients do not depend on $y,z$. (2) Let $a^{(m)}\to a$. Then $q_{a^{(m)}}\to q_a$ pointwise with $|q_{a^{(m)}}|\le4$. On a compact rectangle $I\times J$ of the $(s,x)$-plane, Lemma 3.3(2) and dominated convergence give $\partial^\gamma Q_{a^{(m)}}\to\partial^\gamma Q_a$ pointwise for each multi-index $\gamma$, and the next-order derivatives are bounded uniformly in $m$, so the sequence is equi-Lipschitz and the convergence is uniform. Changing to $t=e^{-s}$ is a fixed smooth change of variables. By (3.6), derivatives of $\lambda_a$ are $\varepsilon q_a^{(j)}$ plus integrals over compact $t$-ranges of polynomials in derivatives of $P_a$, so they converge uniformly on compacts too. ∎

### 4. Maximality

Throughout this section $s=-\log t\ge0$ and
$$C_2=(10\pi)^2,\qquad K_0=4e^{3C_2/4},\qquad\varepsilon_1=\frac1{3C_2K_0}.$$
These constants are crude and uniform in $a$.

**Lemma 4.1.** For every $a\in X$, $s\ge0$, $j\ge0$:
1. $\|\partial_x^jQ_a(s)\|\le C_jK_0(1+s)$.
2. $A_a=\lim_{s\to\infty}\partial_sQ_a(s,\cdot)$ exists in $\mathcal B_5$, $\|A_a\|\le\tfrac34C_2K_0$ and $\|\partial_sQ_a(s)-A_a\|\le\tfrac34C_2K_0(1+s)e^{-2s}$.
3. $\|\partial_x\partial_sQ_a(s)\|\le\tfrac34\,10\pi\,C_2K_0$.

*Proof.* Taylor's formula in $s$ and (3.5) give
$$Q_a(s,x)=q_a(x)+\int_0^s(s-r)e^{-2r}\partial_x^2Q_a(r,x)\,dr,\qquad\partial_sQ_a(s,x)=\int_0^se^{-2r}\partial_x^2Q_a(r,x)\,dr.\tag{4.1}$$
By Lemma 3.3(4) and Bernstein, $\|\partial_x^2Q_a(r)\|\le C_2\|Q_a(r)\|$. Let $f(s)=\|Q_a(s)\|/(1+s)$, continuous. Using $s-r\le1+s$ and $\|q_a\|\le4$,
$$f(s)\le4+C_2\int_0^s(1+r)e^{-2r}f(r)\,dr,$$
and Gronwall gives $f(s)\le4\exp\bigl(C_2\int_0^\infty(1+r)e^{-2r}dr\bigr)=4e^{3C_2/4}=K_0$. Bernstein gives (1) for $j\ge1$. For (2), the integrand of $\partial_sQ_a$ in (4.1) has norm at most $C_2K_0(1+r)e^{-2r}$, integrable, so $A_a=\int_0^\infty e^{-2r}\partial_x^2Q_a(r)\,dr$ converges in $\mathcal B_5$, and the bounds follow from $\int_s^\infty(1+r)e^{-2r}dr=e^{-2s}(2s+3)/4\le\tfrac34(1+s)e^{-2s}$. (3) is Bernstein applied to $\partial_sQ_a(s)\in\mathcal B_5$, whose norm is at most $\tfrac34C_2K_0$ by (4.1). ∎

**Corollary 4.2.** Let $0<\varepsilon\le\varepsilon_1$ and $v_a=w-\varepsilon A_a$. Then $\tfrac14\le v_a\le\tfrac34$, and as $s\to\infty$, uniformly in $x$,
$$\mathsf a:=t\partial_tP_a\to v_a,\qquad\mathsf b:=t\partial_xP_a\to0,\qquad\mathsf c:=t^2\partial_x^2P_a\to0,\qquad\mathsf d:=t^2\partial_t\partial_xP_a\to0.$$
Moreover $\lambda_a(t,x)\le4\varepsilon$ for $0<t\le1$.

*Proof.* $\mathsf a=w-\varepsilon\partial_sQ_a$, $\mathsf b=\varepsilon e^{-s}\partial_xQ_a$, $\mathsf c=\varepsilon e^{-2s}\partial_x^2Q_a$, $\mathsf d=-\varepsilon e^{-s}\partial_x\partial_sQ_a$; Lemma 4.1 gives the limits. $|\varepsilon A_a|\le\varepsilon_1\tfrac34C_2K_0=\tfrac14$. Finally $\partial_s\lambda_a=-t\partial_t\lambda_a=-(\mathsf a^2+\mathsf b^2)\le0$, so $\lambda_a(s,x)\le\lambda_a(0,x)=\varepsilon q_a(x)\le4\varepsilon$. ∎

**Lemma 4.3 (Kretschmann scalar; symbolic).** Whenever (3.3) holds, $R_{abcd}R^{abcd}=e^{-\lambda}t^{-3}\Phi(\mathsf a,\mathsf b,\mathsf c,\mathsf d)$ with
$$4\Phi=\mathsf a^6-3\mathsf a^4\mathsf b^2+\mathsf a^4-8\mathsf a^3\mathsf c+3\mathsf a^2\mathsf b^4+6\mathsf a^2\mathsf b^2+24\mathsf a^2\mathsf b\mathsf d-5\mathsf a^2-24\mathsf a\mathsf b^2\mathsf c+8\mathsf a\mathsf c-\mathsf b^6+9\mathsf b^4+8\mathsf b^3\mathsf d-3\mathsf b^2-24\mathsf b\mathsf d+16\mathsf c^2-16\mathsf d^2+3.$$
In particular $\Phi(v,0,0,0)=\tfrac14(1-v^2)^2(v^2+3)$, which is decreasing on $[0,1)$ because $\tfrac{d}{du}[(1-u)^2(u+3)]=(u-1)(3u+5)<0$ for $u=v^2\in[0,1)$; so $\Phi(v,0,0,0)\ge\Phi(\tfrac34,0,0,0)=\tfrac{2793}{16384}$ for $v\in[\tfrac14,\tfrac34]$.

*Proof.* `check_kretschmann.py` derives $\Phi$ from the metric (3.2) on shell and cross-checks it against an independent computation for the Kasner metrics $P=v\log t$, $\lambda=v^2\log t$. The statements about $\Phi(v,0,0,0)$ are elementary algebra. ∎

**Lemma 4.4 (curvature blow-up).** Let $0<\varepsilon\le\varepsilon_1$. Then $R_{abcd}R^{abcd}[g_a](t,x)\to+\infty$ as $t\to0$, uniformly in $x\in\mathbb R$.

*Proof.* By Corollary 4.2, $(\mathsf a,\mathsf b,\mathsf c,\mathsf d)-(v_a,0,0,0)\to0$ uniformly in $x$, all quantities stay bounded, and the polynomial $\Phi$ is uniformly continuous on bounded sets. So $\Phi\ge\tfrac{2793}{32768}$ for $t\le t_1$, and there $R_{abcd}R^{abcd}\ge e^{-4\varepsilon}t^{-3}\cdot\tfrac{2793}{32768}$. ∎

Fix $a$ and $0<\varepsilon\le\varepsilon_1$. Let $(\tilde M,\tilde g,\tilde\phi)$ be the MGHD of $(\mathbb R^3,h_a,K_a)$, and $\iota:M\to\tilde M$ the time-orientation-preserving isometric embedding with $\iota\circ\phi=\tilde\phi$. $\tilde M$ is connected (every point lies on an inextendible timelike curve, which meets the connected Cauchy surface $\tilde\phi(\mathbb R^3)$), and $\iota(M)$ is open. Let $T^y_h(t,x,y,z)=(t,x,y+h,z)$, $T^z_h(t,x,y,z)=(t,x,y,z+h)$.

**Lemma 4.5 (extended translations).** There are isometries $\hat\tau_h$ of $(\tilde M,\tilde g)$, $h\in\mathbb R$, with:
1. $\hat\tau_h\circ\iota=\iota\circ T^y_h$, $\hat\tau_0=\mathrm{id}$, $\hat\tau_{h_1}\circ\hat\tau_{h_2}=\hat\tau_{h_1+h_2}$;
2. $(h,p)\mapsto\hat\tau_h(p)$ is $C^\infty$ on $(-\delta_p,\delta_p)\times V_p$ for some $\delta_p>0$ and neighbourhood $V_p$ of each $p\in\tilde M$;
3. $Y(p)=\partial_h\hat\tau_h(p)|_{h=0}$ is a smooth Killing field with $Y=\iota_*\partial_y$ on $\iota(M)$.

The same holds for $T^z_h$, giving a Killing field $Z$ with $Z=\iota_*\partial_z$ on $\iota(M)$.

*Proof.* *Step 1.* The translation $\theta_h$ of $\mathbb R^3$ in $y$ preserves $h_a$ and $K_a$. Then $(\tilde M,\tilde g,\tilde\phi\circ\theta_h)$ is a GHD of the same data, and it is maximal: given any GHD $(M',g',\phi')$, the triple $(M',g',\phi'\circ\theta_h^{-1})$ is also a GHD of the data, so maximality of $(\tilde M,\tilde g,\tilde\phi)$ gives $\iota'$ with $\iota'\circ\phi'\circ\theta_h^{-1}=\tilde\phi$, that is, $\iota'\circ\phi'=\tilde\phi\circ\theta_h$. Theorem 2.3 gives a time-orientation-preserving isometry $\hat\tau_h$ of $\tilde M$ with $\hat\tau_h\circ\tilde\phi=\tilde\phi\circ\theta_h$. The isometric embeddings $\hat\tau_h\circ\iota$ and $\iota\circ T^y_h$ of the connected $M$ agree on $\Sigma_1$ (both equal $\tilde\phi\circ\theta_h$ there), and both send the future unit normal of $\Sigma_1$ to the future unit normal of $\tilde\phi(\mathbb R^3)$, so their differentials agree on $\Sigma_1$; by rigidity they agree on $M$. The group law follows the same way: both sides are isometries of the connected $\tilde M$ with the same value and differential at points of $\tilde\phi(\mathbb R^3)$.
*Step 2.* Let $U$ be the set of $p$ for which (2) holds; it is open and contains $\iota(M)$, where $\hat\tau_h(\iota(q))=\iota(T^y_hq)$. Let $p\in\overline U$ and let $W$ be a convex normal neighbourhood of $p$ [O'N83, Ch. 5]. Pick $p'\in U\cap W$ and put $v(q)=(\exp_{p'}|_{W^*_{p'}})^{-1}(q)$ for $q\in W$, smooth. Since $p'\in U$, $h\mapsto\hat\tau_h(p')$ and $h\mapsto D\hat\tau_h(p')$ are smooth on $(-\delta_{p'},\delta_{p'})$, so $G(h,q)=(\hat\tau_h(p'),D\hat\tau_h(p')v(q))\in T\tilde M$ is smooth. Isometries map geodesics to geodesics, so $\hat\tau_h(q)=\hat\tau_h(\exp_{p'}v(q))=\exp(G(h,q))$, and the right side is smooth on $(-\delta_{p'},\delta_{p'})\times W$ (it lies in the open domain of $\exp$, on which $\exp$ is smooth). So $p\in U$, $U$ is closed, and $U=\tilde M$.
*Step 3.* By (1) and (2), $\hat\tau_h$ is the flow of the smooth field $Y$; differentiating $\hat\tau_h^*\tilde g=\tilde g$ at $h=0$ gives $\mathcal L_Y\tilde g=0$. On $\iota(M)$, $Y=\partial_h\iota(T^y_hq)|_{h=0}=\iota_*\partial_y$. ∎

(The existence of $Y$ and $Z$ also follows from the theory of Killing initial data [BC97]; the proof of Proposition 4.6 uses only their continuity.)

**Proposition 4.6 (maximality).** For $0<\varepsilon\le\varepsilon_1$ and every $a$, $\iota(M)=\tilde M$. Hence $(M,g_a,\phi)$ is an MGHD of $(\mathbb R^3,h_a,K_a)$.

*Proof.* Suppose $p\in\tilde M\setminus\iota(M)$. An inextendible timelike curve through $p$ meets $\tilde\phi(\mathbb R^3)\subset\iota(M)$; let $\gamma:[0,1]\to\tilde M$ be its segment from that point $\gamma(0)$ to $\gamma(1)=p$, and $u_*=\sup\{u:\gamma([0,u])\subset\iota(M)\}$. Then $u_*>0$ and $\gamma(u_*)\notin\iota(M)$ (as $\iota(M)$ is open). On $[0,u_*)$, $\gamma_0=\iota^{-1}\circ\gamma$ is a timelike curve in $M$ starting on $\Sigma_1$, $t$ is strictly monotone along it (Proposition 3.4(2)), and $t(\gamma_0(u))\to t_*\in[0,\infty]$, $t_*\neq1$.
- If $0<t_*<\infty$, the argument of Proposition 3.4(2) gives $\gamma_0(u)\to q\in M$, so $\gamma(u_*)=\iota(q)\in\iota(M)$, a contradiction.
- If $t_*=0$, then $R_{abcd}R^{abcd}[\tilde g](\gamma(u))=R_{abcd}R^{abcd}[g_a](\gamma_0(u))\to\infty$ by Lemma 4.4, contradicting continuity of the Kretschmann scalar of the smooth metric $\tilde g$ at $\gamma(u_*)$.
- If $t_*=\infty$, the function $\mathcal G=\tilde g(Y,Y)\tilde g(Z,Z)-\tilde g(Y,Z)^2$ is continuous on $\tilde M$ and $\mathcal G\circ\iota=t^2$ by Lemmas 3.2 and 4.5, so $\mathcal G(\gamma(u))\to\infty$, again a contradiction.

So $\iota$ is onto, hence an isometry, and $(M,g_a,\phi)$ has the defining property of an MGHD (compose any embedding into $\tilde M$ with $\iota^{-1}$). ∎

### 5. Isometries between members

**Two invariants.** Let $\mathcal R$ be the curvature operator on 2-forms, $\mathcal R^{ab}{}_{cd}=R^{ab}{}_{cd}$, and
$$I=\operatorname{tr}\mathcal R^2=\tfrac14R_{ab}{}^{cd}R_{cd}{}^{ab},\qquad J=\operatorname{tr}\mathcal R^3=\tfrac18R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab}.$$
These are scalar invariants: if $\Phi^*\tilde g=g$ then $I[g]=I[\tilde g]\circ\Phi$, and likewise for $J$. For $g_a$ they depend only on $(t,x)$. Let $\Delta_a=(\partial_tI\,\partial_xJ-\partial_xI\,\partial_tJ)[g_a]$ at $(t,x)=(1,0)$.

**Lemma 5.1.** There is $\varepsilon_0\in(0,\varepsilon_1]$ such that $\Delta_a\neq0$ for all $a\in X$ and $\varepsilon\in(0,\varepsilon_0]$.

*Proof.* *Step 1.* $\Delta_a$ is a fixed real-analytic function of the 3-jets of $P_a$ and $\lambda_a$ at $(1,0)$ (curvature involves second derivatives of the metric, its gradient third). These jets are determined by the wave equation, (3.3) and the data $Q_a(1,\cdot)=q_a$, $\partial_tQ_a(1,\cdot)=0$; for example $\partial_t^2Q_a(1,x)=q_a''(x)$ and $\partial_t^3Q_a(1,x)=-q_a''(x)$. They are polynomials in $\varepsilon$ and in the jet $j_a=(q_a(0),q_a'(0),q_a''(0),q_a'''(0))$, so $\Delta_a=\Delta(\varepsilon,j_a)$ for a smooth $\Delta$ on $\mathbb R\times\mathbb R^4$, and $j_a$ lies in the compact box $\mathcal K=\prod_{j=0}^3[-4C_j,4C_j]$ by Lemma 3.1(2).
*Step 2.* At $\varepsilon=0$ the metric is the Kasner metric $P=w\log t$, $\lambda=w^2\log t$, independent of $x$, so $\Delta(0,j)=0$. The derivative $\partial_\varepsilon\Delta(0,j)$ depends only on the first-order perturbation of the 3-jet of the metric. To first order, $\lambda_a=w^2\log t+2w\varepsilon Q_a+O(\varepsilon^2)$, with the $O(\varepsilon^2)$ uniform in the jet: indeed $\lambda_t=w^2/t+2w\varepsilon Q_t+O(\varepsilon^2)$, $\lambda_x=2w\varepsilon Q_x+O(\varepsilon^2)$, and $\lambda(1,\cdot)=\varepsilon q=2w\varepsilon q$ since $2w=1$. With this first-order metric, `check_invariant_gradients.py` computes exactly
$$\partial_\varepsilon\Delta(0,j)=\kappa\,q'''(0),\qquad\kappa=\frac{110565}{4194304},$$
with the terms in $q(0),q'(0),q''(0)$ cancelling. (Background values at $t=1$: $I=117/1024$, $J=243/32768$, $\partial_tI=-1521/4096$, $\partial_tJ=-9477/262144$, $\partial_xI=\partial_xJ=0$.)
*Step 3.* Let $R^*=\sup_{[0,1]\times\mathcal K}|\partial_\varepsilon^2\Delta|<\infty$. Taylor's theorem gives $|\Delta(\varepsilon,j)-\varepsilon\kappa q'''(0)|\le\tfrac12R^*\varepsilon^2$. Since $q_a'''(0)=-(10\pi)^3$ for every $a$ (Lemma 3.1(4)), $|\Delta_a|\ge\varepsilon(\kappa(10\pi)^3-\tfrac12R^*\varepsilon)>0$ for $\varepsilon<\min(\varepsilon_1,2\kappa(10\pi)^3/R^*)$; take $\varepsilon_0$ to be half that minimum. ∎

*Remark 5.2 (cross-check, not used).* On $t=1$, in the orthonormal frame adapted to the coordinates, the electric part of the Weyl tensor is $E=(1-w\varepsilon q)\operatorname{diag}(-\tfrac3{16},\tfrac3{64},\tfrac9{64})+\tfrac12\varepsilon q''\operatorname{diag}(0,-1,1)+O(\varepsilon^2)$, and the magnetic part vanishes on the background. In the normalization $I=\operatorname{tr}E^2$, $J=\operatorname{tr}E^3$ the combination $J_x-(3J_0/2I_0)I_x$ equals $\tfrac{945}{26624}\varepsilon q'''+O(\varepsilon^2)$, and $\kappa=4(w^2+3)I_0\cdot\tfrac{945}{26624}$ with $I_0=117/2048$. `check_electric_weyl.py` verifies these, giving an independent route to the constant $\kappa$.

**Lemma 5.3 (Killing algebra).** For $0<\varepsilon\le\varepsilon_0$, the Killing fields of $(M,g_a)$ are exactly the constant combinations $c_1\partial_y+c_2\partial_z$.

*Proof.* $\partial_y,\partial_z$ are Killing since the coefficients do not depend on $y,z$. Let $X$ be Killing. By Lemma 5.1 there is a connected open neighbourhood $U_0$ of $(1,0)$ in the $(t,x)$-plane with $dI\wedge dJ\neq0$ and $\partial_tP_a\neq0$ on $U_0$ (note $\partial_tP_a(1,x)=w$). On $W=U_0\times\mathbb R^2$, $X(I)=X(J)=0$, and since $I,J$ depend only on $(t,x)$ with independent differentials, $X^t=X^x=0$ on $W$. For $X=Y\partial_y+Z\partial_z$ the Killing equations are (`check_killing_isometry.py` (a))
$$Y_t=Y_x=Z_t=Z_x=0,\quad Y_y=0,\quad Z_z=0,\quad e^PY_z+e^{-P}Z_y=0.$$
So on $W$, $Y=Y(z)$, $Z=Z(y)$ and $e^{2P}Y'(z)+Z'(y)=0$. For fixed $(y,z)$, $e^{2P}$ takes two distinct values on $U_0$, so $Y'=Z'=0$. Then $X-c_1\partial_y-c_2\partial_z$ is a Killing field vanishing on the open set $W$, hence on the connected $M$. ∎

**Lemma 5.4 (normal form).** Let $0<\varepsilon\le\varepsilon_0$ and $\Phi:M\to M$ a diffeomorphism with $\Phi^*g_b=g_a$. There are $c>0$, $\eta,\sigma\in\{\pm1\}$ and $d,b_0\in\mathbb R$ with $t\circ\Phi=ct$, $x\circ\Phi=\eta cx+d$ and
$$P_a(t,x)=\sigma P_b(ct,\eta cx+d)+b_0.\tag{5.1}$$

*Proof.* *Step 1.* $\Phi_*$ maps Killing fields of $g_a$ to those of $g_b$, so by Lemma 5.3 (for $g_b$) there is $M=(M_{ij})\in GL(2,\mathbb R)$ with $\Phi_*\partial_y=M_{11}\partial_y+M_{21}\partial_z$, $\Phi_*\partial_z=M_{12}\partial_y+M_{22}\partial_z$. Flows are intertwined, and flows of constant combinations of $\partial_y,\partial_z$ are translations, so
$$\Phi(t,x,y,z)=\bigl(\tilde t(t,x),\ \xi(t,x),\ M(y,z)^{\mathsf T}+\beta(t,x)\bigr).$$
The Gram matrices of $(\partial_y,\partial_z)$ satisfy $\mathrm{Gram}_a(p)=M^{\mathsf T}\mathrm{Gram}_b(\Phi p)M$; taking determinants and using Lemma 3.2, $t^2=(\det M)^2\tilde t^2$, so $\tilde t=ct$ with $c=|\det M|^{-1}$.
*Step 2.* `check_killing_isometry.py` (b) computes $\Phi^*g_b$ for this form of $\Phi$. Its $(t,y),(t,z)$ components are a linear system in $\partial_t\beta$ with determinant $c^2t^2\det M\neq0$, and likewise the $(x,y),(x,z)$ components for $\partial_x\beta$; these components vanish for $g_a$, so $d\beta=0$. With $\beta$ constant, the $(t,x)$, $(x,x)$ and $(t,t)$ components give $N_b^2\xi_t\xi_x=0$, $N_b^2\xi_x^2=N_a^2$, $N_b^2(c^2-\xi_t^2)=N_a^2$ ($N_b$ evaluated at $\Phi(p)$). The second forces $\xi_x\neq0$, so $\xi_t=0$, $\xi_x^2=c^2$, and by connectedness $\xi=\eta cx+d$.
*Step 3.* The $(y,z)$ component is $ct\,e^{-P_b\circ\Phi}(M_{11}M_{12}e^{2P_b\circ\Phi}+M_{21}M_{22})$ and must vanish. Since $\Phi$ is onto and $P_b$ is not constant, $e^{2P_b\circ\Phi}$ takes two distinct values, so $M_{11}M_{12}=M_{21}M_{22}=0$ and invertibility makes $M$ diagonal or antidiagonal. In the diagonal case the $(y,y)$ component gives $te^{P_a}=ctM_{11}^2e^{P_b\circ\Phi}$, which is (5.1) with $\sigma=1$, $b_0=\log(cM_{11}^2)$; in the antidiagonal case it gives $te^{P_a}=ctM_{21}^2e^{-P_b\circ\Phi}$, which is (5.1) with $\sigma=-1$. ∎

**Proposition 5.5 (classification).** For $0<\varepsilon\le\varepsilon_0$ and $a,b\in X$: $g_a\simeq_{\rm diff}g_b$ if and only if $a\simeq_{\mathbb Z}b$.

*Proof.* "If" is Lemma 3.5(1). Conversely let $\Phi$ be an isometry with the data of Lemma 5.4.
*Step 1: $c=1$.* At $t=1$, (5.1) reads $\varepsilon q_a(x)=\sigma w\log c+\sigma\varepsilon Q_b(c,\eta cx+d)+b_0$. The left side has $5$ in its Fourier support (Lemma 3.1(3)). On the right, $Q_b(c,\cdot)\in\mathcal B_5$ (Lemma 3.3(4), valid for every $s\in\mathbb R$), composing with $x\mapsto\eta cx+d$ scales Fourier support by $c$, and the constants sit at $0$; so the right side has Fourier support in $[-5c,5c]$. Hence $c\ge1$. Applying this to $\Phi^{-1}$, whose constant is $1/c$, gives $c\le1$.
*Step 2: $\sigma=1$.* Differentiate (5.1) in $t$ at $t=1$. Since $\partial_tQ(1,\cdot)=0$ for every member, the left side is $w$ and the right side is $\sigma w$; as $w\neq0$, $\sigma=1$.
*Step 3: $d\in\mathbb Z$, $\eta=1$, $b_0=0$.* Now $\varepsilon q_a(x)=\varepsilon q_b(\eta x+d)+b_0$. The coding term of $q_b(\eta x+d)$ has Fourier support in $[-2,2]$ and the constant sits at $0$. Comparing the point masses at frequencies $3$ and $4$ (`check_profile.py` (f)): $\tfrac12=\tfrac12e^{6\pi i\eta d}$ and $\tfrac12=\tfrac12e^{8\pi i\eta d}$, so $3d,4d\in\mathbb Z$ and $d=4d-3d\in\mathbb Z$. Then $\sin(10\pi(\eta x+d))=\eta\sin(10\pi x)$, and the mass at frequency $5$ gives $\tfrac1{2i}=\tfrac\eta{2i}$, so $\eta=1$. The reference modes and $\sin^2(\pi x)$ have period $1$, so $\varepsilon\sin^2(\pi x)(F_a(x)-F_b(x+d))=b_0$, and $x=0$ gives $b_0=0$.
*Step 4.* Dividing by $\sin^2(\pi x)$ off the integers and using continuity, $F_a(x)=F_b(x+d)$ for all $x$; at $x=n$, $a_n=b_{n+d}$, that is, $a=(-d)\cdot b$. ∎

### 6. Main theorem and consequences

Let $\Psi:M\to\mathbb R^4$, $\Psi(t,x,y,z)=(\log t,x,y,z)$, and fix $\varepsilon\in(0,\varepsilon_0]$.

**Proof of Theorem 6.1.** Put $r(a)=(\Psi^{-1})^*g_a$. $\Psi$ is a fixed diffeomorphism, so $r$ is continuous by Lemma 3.5(2). $r(a)\in\mathrm{DCD}_0$ by Propositions 3.4 and 4.6, with embedding $\Psi\circ\phi$ of the real-analytic data $(\mathbb R^3,h_a,K_a)$. Pulling back by a fixed diffeomorphism preserves isometry classes, so the equivalence is Proposition 5.5. A continuous map is Borel. The shift is a generically ergodic Polish $\mathbb Z$-space: a sequence listing every finite word has a dense orbit, and every orbit is countable, hence meager because $X$ has no isolated points. So $r$ witnesses richness, and a reduction into a family is a reduction into any larger family. ∎

**Lemma 6.3.** Let $\hat f:X\to R$ be shift-invariant and Baire-measurable, $R$ Polish. Then $\hat f$ is constant on a comeager $C\subset X$, and $C$ meets at least two shift orbits.

*Proof.* *Step 1.* Let $A$ be invariant with the Baire property and not meager. Then $A\triangle U$ is meager for some nonempty open $U$, so $A$ is comeager in some cylinder $U_p\subset U$. For any cylinder $U_{p'}$ a large shift $k$ makes the coordinate sets of $k\cdot p$ and $p'$ disjoint, so $k\cdot U_p\cap U_{p'}\neq\emptyset$; hence $O=\bigcup_kk\cdot U_p$ is dense open. By invariance $A$ is comeager in each $k\cdot U_p$, hence in $O$, and $X\setminus O$ is nowhere dense, so $A$ is comeager. Thus invariant sets with the Baire property are meager or comeager. *Step 2.* With $(B_j)$ a countable basis of $R$, let $C$ be the intersection over $j$ of whichever of $\hat f^{-1}(B_j)$ and its complement is comeager. $C$ is comeager and points of $C$ lie in the same $B_j$'s, so $\hat f$ is constant on $C$. *Step 3.* A comeager subset of the compact perfect space $X$ is uncountable (Baire category theorem; countable sets are meager), and orbits are countable. ∎

**Proof of Corollary 6.2.** (1) If $f:S\to R$ were a complete Borel observable, $\hat f=f\circ r$ would be Borel and shift-invariant, hence constant on a comeager set containing inequivalent $\alpha,\beta$ (Lemma 6.3); then $f(r(\alpha))=f(r(\beta))$ while $r(\alpha)\not\simeq_{\rm diff}r(\beta)$, contradicting completeness. A standard Borel $R$ is Borel-isomorphic to a Borel subset of a Polish space. This is [PSC23, Thm. 1]. (2) $\prod_if_i$ is a single Borel observable into a Polish space. (3) Such a selector would be a complete Borel observable into the Polish space of metrics. (4) is [PSC23, Thm. 2] applied to the rich family $S$. ∎

## Checks

Every symbolic identity used above is checked by a sympy script in [checks/maximal-vacuum-developments-form-a-rich-family/](checks/maximal-vacuum-developments-form-a-rich-family/). Requirements: Python 3 and sympy (we used Python 3.10.14, sympy 1.14.0). Run `./run_all.sh` in that directory; the six scripts run in sequence in about seven seconds on a laptop and print one line each:

```
check_vacuum: PASS
check_kretschmann: PASS
check_invariant_gradients: PASS
check_electric_weyl: PASS
check_killing_isometry: PASS
check_profile: PASS
```

A script prints `PASS` as its last line only if all of its assertions hold.

| Step | Script | What is checked |
|---|---|---|
| Lemma 3.2, eq. (3.5), Prop. 3.4(3), Cor. 4.2 | `check_vacuum.py` | Ricci-flatness of (3.2) under (3.3) for arbitrary $P,\lambda$ (and nonvanishing without (3.3)); identity (3.4); $Q_{tt}+Q_t/t=e^{2s}Q_{ss}$; $w\log t$ solves the wave equation; $\partial_s\lambda=-(\mathsf a^2+\mathsf b^2)$; Gram determinant $t^2$; the data $K_a$ |
| Lemma 4.3 | `check_kretschmann.py` | the polynomial $\Phi$; $\Phi(v,0,0,0)$; monotonicity; $2793/16384$; Kasner cross-check |
| Lemma 5.1 | `check_invariant_gradients.py` | $\partial_\varepsilon\Delta(0,j)=\kappa q'''(0)$, $\kappa=110565/4194304$; cancellation of $q,q',q''$ |
| Remark 5.2 | `check_electric_weyl.py` | first-order electric Weyl tensor, $945/26624$, relation to $\kappa$ |
| Lemmas 5.3, 5.4 | `check_killing_isometry.py` | Killing equations; pulled-back metric; determinants of the $d\beta$ systems; transverse block |
| Lemma 3.1, Prop. 5.5 | `check_profile.py` | $\operatorname{sinc}^2$ and its derivative at integers; $(\sin^2(\pi x)F)'''(0)=6\pi^2F'(0)$; $q_a'''(0)=-(10\pi)^3$; Fourier content and periodicity of the reference modes; mode coefficients under $x\mapsto\eta x+d$; $\int_0^\infty(1+r)e^{-2r}dr=3/4$; a numerical spot check of $\sum_n\operatorname{sinc}^2(x-n)=1$ (proved above by Parseval) |

The scripts verify algebraic and differential identities exactly. The analytic steps (Lemmas 2.5, 3.3, 4.1, 4.4, 4.5, Proposition 4.6, Lemma 6.3) are proved in the text and are not machine-checked. In `check_invariant_gradients.py` derivatives of $Q$ at $(1,0)$ are replaced by the values forced by the linear wave equation and the data, with $q^{(k)}(0)$ left symbolic; the proof of Lemma 5.1 explains why the first-order metric used there computes $\partial_\varepsilon\Delta(0,j)$ exactly.

## Scope and remarks

**What is proved.** DCD is rich under the vacuum reading ($\Lambda=0$, smooth vacuum Cauchy data), and hence under every reading that includes vacuum data; the reduction is continuous, the Cauchy data are real-analytic on $\mathbb R^3$, and the members are maximal among smooth globally hyperbolic developments. Together with the companion note [Rich vacuum families for Problem 5](rich-vacuum-families-for-psc-problem-5.md), which shows that AF read literally is rich for an elementary reason (with extendible members) and gives inextendible rich families for $\Lambda\neq0$, this is the part of Problem 5 where maximality is built into the family, and it is the substantive answer.

**What is not claimed.**

- AF: the members here have two commuting spacelike translation symmetries and are not asymptotically flat. Rich families of maximal or inextendible asymptotically flat vacuum developments are not addressed here.
- VS$_\pm$: only $\Lambda=0$ is treated. The companion note's $\Lambda\neq0$ families are not shown to be globally hyperbolic, so the question for maximal developments with $\Lambda\neq0$ remains open.
- Maximality is among smooth globally hyperbolic developments. No claim is made about extensions that are not globally hyperbolic, about low-regularity extensions, or about geodesic completeness.
- Problem 6 of [PSC23] is not addressed.
- The thresholds $\varepsilon_1=e^{-75\pi^2}/(1200\pi^2)$ and $\varepsilon_0\le\varepsilon_1$ are crude; $\varepsilon_0$ is shown to exist but not computed. Neither affects the theorem, which fixes one sufficiently small $\varepsilon$ for the whole family.

**Priority.** The authors of [PSC23] state that unpublished preliminary results suggest that DCD is rich, using techniques different from those of their letter. The statement of Theorem 6.1 was therefore anticipated by them, and we make no priority claim for it. We have not seen their preliminary results, which may take a different route. A literature search on 25 November 2026 (INSPIRE and Semantic Scholar records citing [PSC23], arXiv listings of the three authors, arXiv keyword searches) found no published treatment of DCD; this shows only that these searches found nothing. The polarized Gowdy equations and their asymptotics on compact spatial manifolds are classical [Gow74; IM90; CIM90; Rin10]; we use the same local equations on a non-compact line and prove every estimate needed here directly.

**Ingredients, in one line each.** Maximality: bounded coordinate speed of causal curves on compact $(t,x)$-sets, uniform Kretschmann blow-up as $t\to0$, and continuity of the Gram determinant $t^2$ of the extended translation Killing fields. Classification: two invariants with independent gradients pin down the Killing algebra; the frequency ceiling at $5$ fixes the scale; the sign of $\partial_tP$ on the data slice fixes the transverse orientation; the reference modes at $3,4,5$ force an integer translation and fix the orientation of the line; the bits live in the band $[-2,2]$, which the reference modes avoid.

## References

- [BC97] R. Beig and P. T. Chruściel, *Killing initial data*, Class. Quantum Grav. 14 (1997) A83–A92, arXiv:gr-qc/9604040.
- [Boa54] R. P. Boas, *Entire Functions*, Academic Press, 1954 (Ch. 11, Bernstein's inequality).
- [CBG69] Y. Choquet-Bruhat and R. Geroch, *Global aspects of the Cauchy problem in general relativity*, Commun. Math. Phys. 14 (1969) 329–335, doi:10.1007/BF01645389.
- [CIM90] P. T. Chruściel, J. Isenberg and V. Moncrief, *Strong cosmic censorship in polarised Gowdy spacetimes*, Class. Quantum Grav. 7 (1990) 1671–1680.
- [Ger70] R. Geroch, *Domain of dependence*, J. Math. Phys. 11 (1970) 437–449.
- [Gow74] R. H. Gowdy, *Vacuum spacetimes with two-parameter spacelike isometry groups and compact invariant hypersurfaces: topologies and boundary conditions*, Ann. Phys. 83 (1974) 203–241.
- [Hör90] L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, 2nd ed., Springer, 1990.
- [IM90] J. Isenberg and V. Moncrief, *Asymptotic behavior of the gravitational field and the nature of singularities in Gowdy spacetimes*, Ann. Phys. 199 (1990) 84–122.
- [O'N83] B. O'Neill, *Semi-Riemannian Geometry with Applications to Relativity*, Academic Press, 1983.
- [Pen65] R. Penrose, *A remarkable property of plane waves in general relativity*, Rev. Mod. Phys. 37 (1965) 215–220.
- [PSC23] A. Panagiotopoulos, G. Sparling and M. Christodoulou, *Incompleteness theorems for observables in general relativity*, Phys. Rev. Lett. 131 (2023) 171402, arXiv:2305.04818.
- [Rin09] H. Ringström, *The Cauchy Problem in General Relativity*, EMS, 2009.
- [Rin10] H. Ringström, *Cosmic censorship for Gowdy spacetimes*, Living Rev. Relativ. 13 (2010) 2.
- [Sbi16] J. Sbierski, *On the existence of a maximal Cauchy development for the Einstein equations: a dezornification*, Ann. Henri Poincaré 17 (2016) 301–329, arXiv:1309.7591.
