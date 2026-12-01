# Positivity of the coupling-even opening stress on a BTZ horizon

## Abstract

Two boundaries of an eternal BTZ black hole are coupled for a finite time by a double-trace interaction $\lambda\chi(t)\int d\theta\,O_LO_R$, the protocol that makes the wormhole traversable at first order in $\lambda$. We study the part of the null stress $\langle T_{UU}\rangle$ on the right future horizon that is even in $\lambda$, at all orders and for a fixed background. We prove five results. (1) For a conformally coupled scalar ($\Delta=\tfrac12$), the angular zero mode of the even stress is strictly positive at every horizon point after the switch, for every nonzero coupling and every single-sign switch. (2) At order $\lambda^2$, for a scalar of dimension $\Delta\in[\tfrac12,1)$, this zero-mode positivity holds for every single-sign switch exactly when $\Delta\le\tfrac23$. For $\tfrac23<\Delta<1$ some single-sign switch makes it negative at late times, and for $\tfrac34\le\Delta<1$ every switch does. (3) A KMS identity rewrites the order-$\lambda^2$ stress as a single commutator term, which is finite even during the switch, where its two parts diverge separately. (4) Given a standard energy-balance hypothesis, passivity of thermal states makes the Killing-weighted even null energy on the whole horizon non-negative, mode by mode, for every switch and coupling. (5) Explicit Bessel bounds show that each angular mode near the light front is the zero mode times $J_0(nA)$; with a measured sign window this gives positivity for detectors that see only finitely many modes. Several statements are measured only and are kept out of the theorems: the full angular sum is negative at angular caustics, single higher modes are negative, and positivity fails below $\Delta=\tfrac12$ for the tested switches.

## Problem

Gao, Jafferis and Wall [2] coupled the two boundaries of the eternal BTZ black hole [1] by $\delta H=-h\,O_RO_L$. At first order in $h$, and for one sign of $h$, the averaged null energy on the horizon is negative and the wormhole opens. The first-order effect is odd in the coupling. Effects that are even in the coupling enter at the next order, and they set how much the first-order opening can be trusted. Maldacena, Stanford and Yang [3] describe the signal as "a pulse of negative energy followed by a smaller pulse of positive energy".

The questions here, for a free bulk scalar on a fixed BTZ background:

1. What is the sign of the coupling-even null stress on the right horizon after the switch, pointwise and at all orders in the coupling?
2. For which scalar dimensions $\Delta$ does the answer hold?
3. Is the even stress finite during the switch, where its natural pieces diverge?
4. Is any averaged version positive for every switch, including sign-changing ones?
5. What survives when the detector sees only finitely many angular modes?

## Main result

Notation is fixed in the next section. Write $c=\cos\pi\Delta$ and $s=\sin\pi\Delta$. A switch $\chi$ is a bounded real function supported in $[t_0,t_1]$, not a.e. zero, and $U$ is the affine parameter on the right future horizon. The *post-switch* region is $U>e^{t_1}$. $E^{(n)}(U;\lambda)$ is the contribution of angular mode $n$ to $\langle T_{UU}\rangle$, and $E^{(n)}_{\rm even}=\tfrac12[E^{(n)}(\lambda)+E^{(n)}(-\lambda)]$ is its coupling-even part. $e_1^{(n)}(U)$ is the coefficient of $\mu^2$ in $E^{(n)}_{\rm even}$, where $\mu=4\pi\lambda$.

Hypotheses used below:

- **(R)** The right exterior is non-rotating BTZ with $r_+=\ell=1$, and the right reduced state is the Hartle–Hawking state. The bulk field is free with $m^2=\Delta(\Delta-2)$, $0<\Delta<1$, in the quantization in which the boundary operator $O_R$ has dimension $\Delta$.
- **(L)** The left boundary operator $O_L$ is a generalized free field whose mode-0 retarded kernel $G_L(\tau)$ is non-negative and bounded on $[0,t_1-t_0]$, for example the boundary of a BTZ exterior of any mass. The initial joint state is any $\lambda$-independent state. It may be entangled with the right.
- **(L$=$R)** The left system is a copy of the right one, and its reduced state is also thermal at temperature $1/2\pi$; for example the thermofield double of [2] with $M_L=M_R$. This implies (L).
- **(F)** Energy balance: after the switch, the change of the right exterior's Killing energy, mode by mode, equals the Killing-energy flux through the right future horizon.

**Theorem 1 (all-order sign theorem, $\Delta=\tfrac12$).** Assume (R) with $\Delta=\tfrac12$ and (L). Let $\chi$ have a single sign. Then for every $U>e^{t_1}$ and every real $\lambda\neq0$,

$$
E^{(0)}_{\rm even}(U;\lambda)=\sum_{k\ge1}\mu^{2k}\,e_k(U)>0,
$$

where the series converges for every $\lambda$ and the order-$\mu^2$ coefficient $e_1(U)$ is already $>0$.

**Theorem 2 (the $\Delta$ edge at order $\lambda^2$).** Assume (R) with $\tfrac12\le\Delta<1$ and (L$=$R). Let $f(t)=\chi(t)e^{-t}K_0'(Ue^{-t})$ as defined below.

- **(a) Sufficiency.** If $\tfrac12\le\Delta\le\tfrac23$ and $\chi$ has a single sign, then for every $U>e^{t_1}$
$$
e_1^{(0)}(U)>\frac{C_\Delta}{2\pi^3s}\int_{\mathbb R}|\hat f(\omega)|^2\,\bigl|\Gamma(\tfrac\Delta2+\tfrac{i\omega}2)\bigr|^4\bigl[c-\cos(2\pi\Delta)\cosh\pi\omega\bigr]d\omega\ \ge0,\qquad C_\Delta=\frac{\pi\,2^{\Delta-2}}{s\,\Gamma(\Delta)^2}.
$$
- **(b) Necessity above $\tfrac23$.** If $\tfrac23<\Delta<1$, there is a smooth $\chi\ge0$ with compact support and a $U_0$ with $e_1^{(0)}(U)<0$ for all $U>U_0$.
- **(c) Total failure from $\tfrac34$.** If $\tfrac34\le\Delta<1$, then for every switch $\chi$, of any sign, there is a $U_0$ with $e_1^{(0)}(U)<0$ for all $U>U_0$.

Hence, within $\tfrac12\le\Delta<1$: $e_1^{(0)}(U)>0$ for every single-sign switch at every post-switch $U$ **if and only if** $\Delta\le\tfrac23$. In AdS$_3$ units this window is $-\tfrac89\le m^2\ell^2\le-\tfrac34$. For $0<\Delta<\tfrac12$ the proof of (a) fails at its first step (Lemma 1(c)). Failures there are measured only; see Remark R6. For $\Delta\ge1$ the boundary kernel is not locally integrable and the order-$\lambda^2$ stress needs a contact counterterm, so it is not covered.

**Corollary 3 (late-time ratio).** Under the hypotheses of Theorem 2 with $\tfrac12<\Delta<1$, and for any switch $\chi$, the ratio of the return term to the noise term (defined below) tends as $U\to\infty$ to a limit $R_\infty$ that lies in the open interval $\bigl(\tfrac{c}{1+c},\,-\cot^2\pi\Delta\bigr)$. Both ends are approached: the lower one by wide flat switches, the upper one by narrow switches. In particular $R_\infty>-1$ for every switch iff $\Delta\le\tfrac23$, and $R_\infty<-1$ for every switch iff $\Delta\ge\tfrac34$.

**Theorem 4 (KMS commutator form; the during-switch term is finite).** Assume (R) with $\Delta=\tfrac12$ and (L$=$R), and let $\chi\in C_c^\infty$ be real with any sign. For every angular mode $n$ and every $U>0$, the point-split order-$\mu^2$ even stress

$$
e_1^{(n)}(U)=\lim_{U'\to U}e_1^{(n)}(U,U')=2\,\bigl\langle f,\;G\,[\chi,\mathcal K]\,j\bigr\rangle,\qquad
([\chi,\mathcal K]j)(t)=\frac1{2\pi}\int\coth\frac{t-t'}2\,\bigl(\chi(t)-\chi(t')\bigr)\,j(t')\,dt',
$$

exists and is finite. Here $j(t)=\partial_UK_n(Ue^{-t})$ includes its light-cone delta function, and $f=\chi j$. Post-switch this is an identity between finite numbers. During the switch ($e^{t_0}<U<e^{t_1}$, $\chi(\ln U)\ne0$) the noise term diverges to $+\infty$ and the return term to $-\infty$ as $U'\to U$, and their sum converges.

**Theorem 5 (passivity sum rule).** Assume (R) with $\Delta=\tfrac12$, (L$=$R) and (F). For $n\ge0$ let $\mathcal E_n=E^{(0)}_{\rm even}$ if $n=0$ and $\mathcal E_n=E^{(n)}_{\rm even}+E^{(-n)}_{\rm even}$ if $n\ge1$. Then for every real $\chi\in C_c^\infty$ and every real $\lambda$,

$$
\int_0^\infty U\,\mathcal E_n(U;\lambda)\,dU=\frac{W_n(\lambda)}{4\pi}\ \ge0 ,
$$

for a canonically normalized field. Another normalization multiplies the left side by a positive constant. Here $W_n\ge0$ is the work done by the switch on the sector $|n|$ of two independent thermal copies. The sum over $n$ is therefore also $\ge0$: the Killing-weighted whole-horizon even null energy is non-negative for every switch and coupling.

**Proposition 6 (Bessel footprint, $\Delta=\tfrac12$).** Let $A>0$, $w_0=\dfrac{A}{2\sinh(A/2)}$, $w_A=\sqrt{A/\sinh A}$ and $D(A)=2\sum_{k\ge2}\dfrac{k(k-1)A^{2k-3}}{(2k)!}$. Then, uniformly in $n\in\mathbb Z$,

$$
\Bigl|K_n(\cosh A)-\tfrac{w_0}{\sqrt2}J_0(nA)\Bigr|\le\frac{w_0-w_A}{\sqrt2},\qquad
\Bigl|K_n(\cosh A)-K_0(\cosh A)J_0(nA)\Bigr|\le\sqrt2(w_0-w_A)\approx\frac{A^2}{12\sqrt2},
$$
$$
\Bigl|\frac{d}{dA}K_n(\cosh A)+\frac{n\,w_0}{\sqrt2}J_1(nA)\Bigr|\le\frac{\sqrt2}{\pi}\,n\,(w_0-w_A)+\frac{D(A)}{\sqrt2}.
$$

**Corollary 7 (mode-limited detectors).** Assume (R) with $\Delta=\tfrac12$ and (L$=$R). Fix $N\ge0$, a single-sign switch of width $w=t_1-t_0$, and $U>e^{t_1}$ with $\operatorname{arccosh}(Ue^{-t_0})\le A_N$. Suppose that for every $|n|\le N$: $G_n>0$ on $(0,w]$, and $K_n'<0$ and $S_n'<0$ at all footprints $A\in(0,A_N]$. Then $\sum_{|n|\le N}E^{(n)}_{\rm even}(U;\lambda)>0$ for every $\lambda\ne0$. Proposition 6 verifies the $G_n$ and $K_n'$ conditions on explicit windows; the $S_n'$ window is measured (Table 2).

## Setup and notation

**Geometry.** Units $\hbar=c=\ell=1$. The right BTZ exterior with $r_+=1$ [1] is $ds^2=-(r^2-1)dt^2+dr^2/(r^2-1)+r^2d\phi^2$, $\phi\sim\phi+2\pi$, with temperature $1/2\pi$ and surface gravity $1$. It is the quotient of AdS$_3$, $-T_1^2-T_2^2+X_1^2+X_2^2=-1$, with exterior embedding $T_1=\sqrt{r^2-1}\sinh t$, $X_1=\sqrt{r^2-1}\cosh t$, $T_2=r\cosh\phi$, $X_2=r\sinh\phi$. A point of the right future horizon is $(T_1,X_1,T_2,X_2)=(U,U,\cosh\phi,\sinh\phi)$ with $U>0$. This is a straight null line in the embedding space, so $U$ is affine. The right Killing flow $t\mapsto t+\tau$ acts as $U\mapsto Ue^\tau$. A boundary point $(t,\theta)$ has direction $B=(\sinh t,\cosh t,\cosh\theta,\sinh\theta)$, and for a horizon point $P$ and a boundary point,

$$
-P\cdot B=\cosh(\phi-\theta)-Ue^{-t},\qquad -B\cdot B'=\cosh(\theta-\theta')-\cosh(t-t').
$$

We write $a=Ue^{-t}$ and, for $a\ge1$, $a=\cosh A$; $A$ is the *footprint*. A boundary point at the same angle is in the causal past of the horizon point iff $a>1$. So the horizon point $U$ is causally after the whole switch iff $U>e^{t_1}$, and before all of it iff $U<e^{t_0}$.

**Field, state and Wightman functions.** The field satisfies (R). The bulk–boundary and boundary–boundary Wightman functions of the AdS$_3$ vacuum are powers $(-P\cdot B)^{-\Delta}$ and $(-B\cdot B')^{-\Delta}$ of the invariants above [14]. For $\Delta<1$ this needs the alternate quantization [6, 7]. The Hartle–Hawking state is the image sum over $\phi\to\phi+2\pi k$ [4, 5]. Up to one positive normalization constant per function, which is irrelevant below (see "Normalization"),

$$
\langle\Phi(U,\phi)\,O(t,\theta)\rangle=\sum_{k\in\mathbb Z}\bigl[\cosh(\phi-\theta+2\pi k)-Ue^{-t}+i0\bigr]^{-\Delta},\qquad
\langle O(t,\theta)\,O(0,0)\rangle=\sum_{k}\bigl[\cosh(\theta+2\pi k)-\cosh(t-i0)\bigr]^{-\Delta},
$$

with the principal branch. Mode projections are $\Phi_n=\frac1{2\pi}\int_0^{2\pi}e^{-in\phi}\Phi\,d\phi$ and likewise for $O_n$. Unfolding the image sum gives $\langle\Phi_n(U)O_m(t)\rangle=\delta_{n+m,0}\,w_n(a-i0)$ and $\langle O_n(t)O_m(0)\rangle=\delta_{n+m,0}\,w_n(\cosh(t-i0))$, with

$$
w_n(z)=\frac1{2\pi}\int_{\mathbb R}\cos(n\theta)\,(\cosh\theta-z)^{-\Delta}\,d\theta ,
$$

which is analytic on $\mathbb C\setminus[1,\infty)$ and real on $(-\infty,1)$.

**Kernels.** For $a=\cosh A\ge1$ put

$$
P_n(a)=\int_0^A\cos(n\theta)\,(a-\cosh\theta)^{-\Delta}d\theta,\qquad Q_n(a)=\int_A^\infty\cos(n\theta)\,(\cosh\theta-a)^{-\Delta}d\theta,
$$
$$
K_n=\frac s\pi P_n,\qquad S_n=\frac{Q_n+c\,P_n}\pi,\qquad G_n(\tau)=\theta(\tau)\,K_n(\cosh\tau),\qquad H_n(\tau)=S_n(\cosh|\tau|).
$$

Evaluating $(x\pm i0)^{-\Delta}$ for $x<0$ gives $\operatorname{Im}w_n(a+i0)=K_n(a)$ and $\operatorname{Re}w_n(a\pm i0)=S_n(a)$ for $a>1$. Hence $K_n(a)\theta(a-1)=\tfrac i2\langle[\Phi_n(U),O_{-n}(t)]\rangle$ and $S_n=\tfrac12\langle\{\Phi_n(U),O_{-n}(t)\}\rangle$. For $a<1$ the commutator vanishes and $S_n(a)=w_n(a)$. On the boundary, $G_n=\tfrac i2\theta(\tau)\langle[O_n(\tau),O_{-n}(0)]\rangle$ and $H_n=\tfrac12\langle\{O_n(\tau),O_{-n}(0)\}\rangle$. So $2G_n$ and $2K_n$ are the retarded Green functions.

**Coupling and dynamics.** $H_{\rm int}(t)=\lambda\chi(t)\int_0^{2\pi}d\theta\,O_L(t,\theta)O_R(t,\theta)=2\pi\lambda\chi(t)\sum_nO_{L,n}O_{R,-n}$. The equations of motion are linear, so the Heisenberg operators solve, mode by mode and exactly,

$$
R=R_0-\mu T_RL,\qquad L=L_0-\mu T_LR,\qquad \partial_U\Phi(U)=D-\mu\int J(t)L(t)\,dt,\qquad \mu=4\pi\lambda .
$$

Here, for mode 0, $R$ and $L$ are $O_{R,0}$ and $O_{L,0}$ on $[t_0,t_1]$; $R_0,L_0,D$ are the free operators; $(T_{R,L}h)(t)=\int G_{R,L}(t-s)\chi(s)h(s)\,ds$; and $J(t)=\chi(t)\,\partial_UK_0(Ue^{-t})$. Each real angular mode ($\cos n\theta$ or $\sin n\theta$ component) obeys the same equations with $K_0,S_0,G_0,H_0$ replaced by $K_n,S_n,G_n,H_n$.

**Observable.** $E^{(n)}(U;\lambda)=\lim_{U'\to U}\bigl[\tfrac12\langle\{\partial_U\Phi_n(U),\partial_U\Phi_{-n}(U')\}\rangle_\lambda-(\lambda=0)\bigr]$. By rotation invariance $\langle T_{UU}\rangle=\sum_{n\in\mathbb Z}\langle\partial_U\Phi_n\partial_U\Phi_{-n}\rangle$ for the minimally coupled stress, so $\sum_nE^{(n)}$ is the local change of $\langle T_{UU}\rangle$, and the *full angular sum* is $E^{(0)}+2\sum_{n\ge1}E^{(n)}$. Post-switch the limit is trivial because everything below is continuous in $U,U'$.

**Smearings and the order-$\mu^2$ coefficient.** For fixed $U$ put $a_t=Ue^{-t}$ and

$$
j(t)=\partial_UK_n(Ue^{-t}),\quad s(t)=\partial_US_n(Ue^{-t}),\quad f=\chi j,\quad g=\chi s .
$$

Post-switch, $j(t)=e^{-t}K_n'(a_t)$ on the support of $\chi$. In general $j$ also has the light-cone term $K_n(1^+)\,\delta(t-\ln U)/U$, and $K_n(1^+)=1/\sqrt2$ at $\Delta=\tfrac12$. Fourier transforms are $\hat h(\omega)=\int h(t)e^{i\omega t}dt$. Expanding the solution to order $\mu^2$ and averaging over $\pm\lambda$ (proof of Theorem 1) gives $e_1^{(n)}=\text{noise}+\text{return}$ with

$$
\text{noise}=\int\!\!\int f(t)\,H_L(t,t')\,f(t')\,dt\,dt',\qquad
\text{return}=2\int\!\!\int_{t>t'}f(t)\,G_L(t-t')\,g(t')\,dt\,dt'\equiv2\langle f,Gg\rangle ,
$$

where $H_L(t,t')=\tfrac12\langle\{L_0(t),L_0(t')\}\rangle$ in the initial state. Under (L$=$R), $H_L(t,t')=H_n(t-t')$, $G_L=G_n$, and $\text{noise}=\frac1{2\pi}\int|\hat f|^2\hat H_n\,d\omega$.

**Normalization.** Multiplying the bulk–boundary function by $\nu_1>0$ and the boundary–boundary function by $\nu_2>0$ multiplies the order-$\mu^{2m}$ part of $E_{\rm even}$ by $\nu_1^2\nu_2^{2m-1}$. This is a rescaling of $\mu$ and of $E$ by positive factors, so no sign statement depends on the normalization. Numbers quoted below use unit coefficients, as displayed.

## Proof

### Lemma 1 (signs of the mode-0 kernels)

Let $a>1$, $b=a-1$.

- (a) $P_0(a)=b^{\frac12-\Delta}I(b)$ with $I(b)=\int_0^1x^{-1/2}(1-x)^{-\Delta}(2+bx)^{-1/2}dx$.
- (b) If $\Delta\ge\tfrac12$, then $K_0>0$ and $K_0'<0$ on $(1,\infty)$, and $G_0(\tau)>0$ for $\tau>0$. At $\Delta=\tfrac12$, $K_0(1^+)=1/\sqrt2=\sup G_0$.
- (c) If $\Delta<\tfrac12$, then $K_0(1^+)=0<K_0(a)$, so $K_0'>0$ at points arbitrarily close to $a=1$.
- (d) For every $\Delta\in(0,1)$, $dQ_0/da<0$ on $(1,\infty)$. At $\Delta=\tfrac12$, $S_0=Q_0/\pi$, so $S_0'<0$.

*Proof.* (a) Substitute $u=\cosh\theta$ and then $u=1+bx$: $d\theta=du/\sqrt{(u-1)(u+1)}$, $a-u=b(1-x)$, $u-1=bx$, $u+1=2+bx$. (b) The prefactor $b^{1/2-\Delta}$ is positive and nonincreasing, and $I$ is positive and strictly decreasing. At $\Delta=\tfrac12$, $I(0)=\pi/\sqrt2$ and $K_0=P_0/\pi$. (c) is immediate from (a). (d) With $\theta=A+y$, $\cosh\theta-a=2\sinh\frac y2\sinh(A+\frac y2)$, so $Q_0=\int_0^\infty[2\sinh\frac y2\sinh(A+\frac y2)]^{-\Delta}dy$. The integrand strictly decreases in $A$, and its $A$-derivative is bounded by $\Delta\coth A$ times the integrand, which is integrable. So $dQ_0/dA<0$, and $dA/da=1/\sinh A>0$. $\square$

### Lemma 2 (KMS relations)

For every $n$ and $\Delta\in(0,1)$:

- (a) *boundary:* $\hat H_n(\omega)=2\coth(\pi\omega)\operatorname{Im}\hat G_n(\omega)$;
- (b) *horizon–boundary:* $\hat s(\omega)=i\coth(\pi\omega)\,\hat j(\omega)$, that is $s(t)=\frac1{2\pi}\,\mathrm{PV}\!\int\coth\frac{t-t'}2\,j(t')\,dt'$ with the light-cone delta of $j$ included.

*Proof.* (b) Let $h(\zeta)=\partial_U\bigl[w_n(Ue^{-\zeta})\bigr]=e^{-\zeta}w_n'(Ue^{-\zeta})$. For $\zeta=t-i\tau$ with $0<\tau<2\pi$ the argument $Ue^{-t}e^{i\tau}$ avoids $[1,\infty)$, so $h$ is analytic on the strip $-2\pi<\operatorname{Im}\zeta<0$, and $e^{-\zeta}$ is $2\pi i$-periodic. Since $w_n(z)=O(|z|^{-\Delta}\log|z|)$ at infinity and $w_n'$ is bounded near $0$, $h$ decays exponentially as $|\operatorname{Re}\zeta|\to\infty$, uniformly in the strip. Its edge values, as tempered distributions, are the two orderings: $F_1(t)=h(t-i0)=\partial_Uw_n(a+i0)=\langle O_{-n}(t)\,\partial_U\Phi_n(U)\rangle$ and $F_2(t)=h(t-2\pi i+i0)=\partial_Uw_n(a-i0)=\langle\partial_U\Phi_n(U)\,O_{-n}(t)\rangle$. Shifting the contour gives $\hat F_2=e^{-2\pi\omega}\hat F_1$. Now $s=\tfrac12(F_1+F_2)$ and $j=\tfrac i2(F_2-F_1)$, so $\hat s/\hat j=-i(1+e^{-2\pi\omega})/(e^{-2\pi\omega}-1)=i\coth\pi\omega$. The time-domain form follows from $\int\mathrm{PV}\coth\frac t2\,e^{i\omega t}dt=2\pi i\coth\pi\omega$. (a) is the same argument with $h(\zeta)=w_n(\cosh\zeta)$: $\cosh(\tau-i\sigma)$ avoids $[1,\infty)$ for $0<\sigma<2\pi$, and $F_1=\langle O(\tau)O(0)\rangle$, $F_2=\langle O(0)O(\tau)\rangle$. Then $\hat H=\tfrac12(1+e^{-2\pi\omega})\hat F_1$, and $G(\tau)-G(-\tau)=\tfrac i2(F_1-F_2)$ has transform $2i\operatorname{Im}\hat G=\tfrac i2(1-e^{-2\pi\omega})\hat F_1$. This is the fluctuation–dissipation relation [8, 9] at $\beta=2\pi$. $\square$

### Lemma 3 (Fourier transform of the boundary kernel)

$$
\hat G_n(\omega)=C_\Delta\,\frac{\Gamma\bigl(\frac{\Delta-i(\omega+n)}2\bigr)\Gamma\bigl(\frac{\Delta-i(\omega-n)}2\bigr)}{\Gamma\bigl(1-\frac{\Delta+i(\omega+n)}2\bigr)\Gamma\bigl(1-\frac{\Delta+i(\omega-n)}2\bigr)},\qquad C_\Delta=\frac{\pi2^{\Delta-2}}{s\,\Gamma(\Delta)^2}.
$$

For $n=0$, with $\Gamma\equiv\Gamma(\frac\Delta2+\frac{i\omega}2)$,

$$
\operatorname{Re}\hat G_0=\frac{C_\Delta}{2\pi^2}|\Gamma|^4\bigl(1-c\cosh\pi\omega\bigr),\qquad \operatorname{Im}\hat G_0=\frac{C_\Delta}{2\pi^2}|\Gamma|^4\,s\sinh\pi\omega,\qquad \hat H_0=\frac{C_\Delta s}{\pi^2}|\Gamma|^4\cosh\pi\omega .
$$

$\hat G_0$ and $\hat H_0$ are bounded and continuous on $\mathbb R$ for $0<\Delta<1$, and decay like $|\omega|^{2\Delta-2}$.

*Proof.* $G_n(\tau)=\frac s{2\pi}\int_{-\tau}^{\tau}e^{-in\theta}(\cosh\tau-\cosh\theta)^{-\Delta}d\theta$. With $x_\pm=\tau\pm\theta$ we have $\cosh\tau-\cosh\theta=2\sinh\frac{x_+}2\sinh\frac{x_-}2$, $d\tau\,d\theta=\frac12dx_+dx_-$ and $\omega\tau-n\theta=\frac12[(\omega-n)x_++(\omega+n)x_-]$. So $\hat G_n=\frac s{4\pi}2^{-\Delta}I(\omega-n)I(\omega+n)$ with

$$
I(\nu)=\int_0^\infty e^{i\nu x/2}\sinh(x/2)^{-\Delta}dx=2^{\Delta}\,B\!\left(\tfrac{\Delta-i\nu}2,1-\Delta\right),
$$

by $u=e^{-x}$. Collecting the constants, $\frac s{4\pi}2^\Delta\Gamma(1-\Delta)^2=C_\Delta$, using $\Gamma(1-\Delta)=\pi/(s\Gamma(\Delta))$. For $n=0$, write $z=\frac{\Delta-i\omega}2$. The reflection formula $\Gamma(1-\bar z)=\pi/(\sin(\pi\bar z)\Gamma(\bar z))$ gives $\hat G_0=\frac{C_\Delta}{\pi^2}|\Gamma(z)|^4\sin^2(\pi\bar z)$, and $2\sin^2(\pi\bar z)=1-c\cosh\pi\omega+is\sinh\pi\omega$. $\hat H_0$ then follows from Lemma 2(a). Stirling's formula, $|\Gamma(x+iy)|^2\sim2\pi|y|^{2x-1}e^{-\pi|y|}$, gives the decay. $\square$

This is the zero-momentum case of the BTZ retarded correlator of Son and Starinets [7], with the normalization fixed. The script checks it against direct quadrature for $\Delta\in\{0.4,0.5,0.6,\tfrac23\}$ and $n\in\{0,1,3\}$, with relative error $\le2.3\times10^{-9}$.

### Lemma 4 (large-$a$ asymptotics)

For $\tfrac12\le\Delta<1$, as $a\to\infty$,

$$
P_0'(a)=-\Delta\,a^{-1-\Delta}\ln a\,\bigl(1+O(1/\ln a)\bigr),\qquad Q_0'(a)=-\frac{\pi\Delta}{s}\,a^{-1-\Delta}\bigl(1+o(1)\bigr).
$$

*Proof.* Write $(2+bx)^{-k}=b^{-k}x^{-k}(1+\varepsilon/x)^{-k}$ with $\varepsilon=2/b$. Split $(1-x)^{-\Delta}=1+r(x)$, where $0\le r(x)/x$ is integrable on $[0,1]$. Since $\int_0^1x^{k-1}(x+\varepsilon)^{-k}dx=\ln(1/\varepsilon)+O(1)$ for $k=\tfrac12,\tfrac32$, we get $I(b)=b^{-1/2}(\ln b+O(1))$ and $I'(b)=-\tfrac12\int x^{1/2}(1-x)^{-\Delta}(2+bx)^{-3/2}dx=-\tfrac12b^{-3/2}(\ln b+O(1))$. Then $P_0'=(\tfrac12-\Delta)b^{-\frac12-\Delta}I+b^{\frac12-\Delta}I'=-\Delta b^{-1-\Delta}\ln b+O(b^{-1-\Delta})$. For $Q_0$, Lemma 1(d) gives $dQ_0/dA=-\Delta\int[\cdot]^{-\Delta}\coth(A+\frac y2)dy$, and $e^{\Delta A}[2\sinh\frac y2\sinh(A+\frac y2)]^{-\Delta}$ decreases to $((e^y-1)/2)^{-\Delta}$, whose integral is $2^\Delta\Gamma(\Delta)\Gamma(1-\Delta)=2^\Delta\pi/s$. Since $\coth\to1$ uniformly, dominated convergence gives $dQ_0/dA=-\Delta2^\Delta(\pi/s)e^{-\Delta A}(1+o(1))$. Divide by $\sinh A$ and use $a=\cosh A$. $\square$

### Proof of Theorem 1

Solve the linear system on $[t_0,t_1]$: $L=M(L_0-\mu T_LR_0)$ with $M=(1-\mu^2T_LT_R)^{-1}$. Hence

$$
\partial_U\Phi_0(U)=D+\mathsf A+\mathsf B,\qquad \mathsf A=-\mu\,JML_0,\qquad \mathsf B=\mu^2\,JMT_LR_0 .
$$

$T_LT_R$ is a Volterra operator. Its kernel is bounded by $g^2\|\chi\|_\infty^2(t-s)$ with $g=\max(\sup G_L,\sup G_0)$; $\sup G_0=1/\sqrt2$ by Lemma 1(b). Its $k$-th power is therefore bounded by $(g\|\chi\|_\infty)^{2k}(t-s)^{2k-1}/(2k-1)!$, and $M=\sum_k\mu^{2k}(T_LT_R)^k$ converges for every $\mu$, as an entire function of $\mu^2$. $M$ is even in $\mu$, so $\mathsf A$ is odd and $\mathsf B$ is even. The change of $\tfrac12\langle\{\partial\Phi_0,\partial\Phi_0\}\rangle$ is $\langle\mathsf A^2\rangle+\langle\mathsf B^2\rangle+\langle\{D,\mathsf A\}\rangle+\langle\{D,\mathsf B\}\rangle+\langle\{\mathsf A,\mathsf B\}\rangle$. The third and fifth terms are odd. So

$$
E^{(0)}_{\rm even}=\langle\mathsf A^2\rangle+\langle\mathsf B^2\rangle+2\langle D\mathsf B\rangle_{\rm sym}.
$$

The first two terms are $\ge0$, because $\mathsf A,\mathsf B$ are self-adjoint (real kernels) and the state is positive. The third uses only the right reduced state:

$$
2\langle D\mathsf B\rangle_{\rm sym}=2\sum_{k\ge0}\mu^{2k+2}c_k,\qquad c_k=\int\!\!\int J(t)\,\bigl[(T_LT_R)^kT_L\bigr](t,s)\,e^{-s}S_0'(a_s)\,ds\,dt .
$$

Here $\frac12\langle\{D,R_0(s)\}\rangle=\partial_US_0(Ue^{-s})$. Post-switch, $a_t\ge Ue^{-t_1}>1$ on the support of $\chi$, so all three factors are bounded. Take $\chi\ge0$. Then $J=\chi e^{-t}K_0'(a_t)\le0$ by Lemma 1(b), the Volterra kernel is $\ge0$ because $G_L,G_0\ge0$, and $S_0'<0$ by Lemma 1(d). So $c_k\ge0$. For $\chi\le0$, $J\ge0$ and the kernel, which carries $2k+1$ factors of $\chi$, is $\le0$, so again $c_k\ge0$. For $k=0$ the integrand $J(t)G_L(t-s)\chi(s)S_0'(a_s)$ is strictly positive wherever $t>s$ and $\chi(t)\chi(s)\neq0$. That set has positive measure, so $c_0>0$. Hence $E^{(0)}_{\rm even}\ge2\mu^2c_0>0$. At order $\mu^2$, $\langle\mathsf A^2\rangle$ gives the noise and $2\mu^2c_0$ gives the return of the Setup, so $e_1=\text{noise}+\text{return}>0$. $\square$

Only the right two-point function, the signs of $J,G_L,S_0'$ and positivity of the state are used. The left state can be anything, including states entangled with the right. The proof needs $c=0$, that is $\Delta=\tfrac12$. For $\Delta\in(\tfrac12,1)$, $S_0'=(Q_0'+cP_0')/\pi$ with $cP_0'>0$, and $S_0'$ does change sign at large $a$ (Lemma 4).

### Proof of Theorem 2

Under (L$=$R), $G_L=G_0$ and $H_L=H_0$.

*Split of the return.* From $S_0=Q_0/\pi+(c/s)K_0$ we get $g=\cot(\pi\Delta)\,f+q/\pi$ with $q=\chi e^{-t}Q_0'(a_t)$. Since $2\int\!\!\int_{t>t'}f(t)G(t-t')f(t')=\int\!\!\int f(t)f(t')G(|t-t'|)=\frac1{2\pi}\int|\hat f|^22\operatorname{Re}\hat G\,d\omega$,

$$
e_1^{(0)}=\frac1{2\pi}\int|\hat f|^2\bigl[\hat H+2\cot(\pi\Delta)\operatorname{Re}\hat G\bigr]d\omega+\frac2\pi\int\!\!\int_{t>t'}f(t)G(t-t')q(t')\,dt\,dt'.
$$

*(a)* For single-sign $\chi$, $f$ and $q$ have the same sign (Lemma 1(b),(d)) and $G>0$. So the last term is strictly positive, by the argument used for $c_0$. By Lemma 3,

$$
\hat H+2\frac cs\operatorname{Re}\hat G=\frac{C_\Delta|\Gamma|^4}{\pi^2}\Bigl[s\cosh\pi\omega+\frac cs(1-c\cosh\pi\omega)\Bigr]=\frac{C_\Delta|\Gamma|^4}{\pi^2s}\bigl[c+(s^2-c^2)\cosh\pi\omega\bigr],
$$

and $s^2-c^2=-\cos2\pi\Delta$. This gives the displayed bound. For $\tfrac12\le\Delta\le\tfrac23$, $c\in[-\tfrac12,0]$ and $1-2c^2\in[\tfrac12,1]$, so the bracket is at least $c+1-2c^2=(1-c)(1+2c)\ge0$. Equality holds only at $\Delta=\tfrac23$, $\omega=0$.

*Late-time limit.* Let $\varphi=\chi e^{\Delta t}$ and $\alpha(U)=-\frac{s\Delta}{\pi}U^{-1-\Delta}\ln U$. By Lemma 4, uniformly on the support of $\chi$,

$$
f=\alpha\,\varphi\,(1+o(1)),\qquad q/\pi=\alpha\,\varphi\,O(1/\ln U).
$$

The quadratic form $h\mapsto\int|\hat h|^2[\hat H+2\cot\operatorname{Re}\hat G]$ and the causal bilinear form $\langle h,Gk\rangle$ are bounded on $L^2$, because $\hat H$ and $\hat G$ are bounded (Lemma 3). Therefore

$$
\frac{e_1^{(0)}(U)}{\alpha(U)^2}\longrightarrow\frac{C_\Delta}{2\pi^3s}\,\mathcal E_\Delta(\varphi),\qquad \mathcal E_\Delta(\varphi)=\int|\hat\varphi|^2|\Gamma|^4\bigl[c-\cos(2\pi\Delta)\cosh\pi\omega\bigr]d\omega .
$$

*(b)* For $\tfrac23<\Delta<1$ the bracket at $\omega=0$ is $(1-c)(1+2c)<0$. Let $\psi\ge0$ be a smooth bump and $\varphi_W(t)=\psi(t/W)$; the switch $\chi_W=e^{-\Delta t}\psi(t/W)$ is $\ge0$. Writing $B(\omega)=|\Gamma|^4[\dots]$, which is bounded and continuous, $\mathcal E_\Delta(\varphi_W)=W\int|\hat\psi(v)|^2B(v/W)dv$, and $\mathcal E_\Delta(\varphi_W)/W\to B(0)\int|\hat\psi|^2<0$ by dominated convergence. Fix $W$ with $\mathcal E_\Delta(\varphi_W)<0$. Then $e_1^{(0)}(U)<0$ for all large $U$.

*(c)* For $\tfrac34\le\Delta<1$, $1-2c^2\le0$, so the bracket is $\le c<0$ for every $\omega$. Then $\mathcal E_\Delta(\varphi)<0$ for every $\varphi\not\equiv0$, and the limit is negative for every switch. $\square$

### Proof of Corollary 3

In the late-time limit the $q$ term drops out. The return-to-noise ratio tends to $R_\infty=\int|\hat\varphi|^2\rho\,\hat H\big/\int|\hat\varphi|^2\hat H$, with $\rho=2\cot(\pi\Delta)\operatorname{Re}\hat G/\hat H=\frac c{s^2}(\operatorname{sech}\pi\omega-c)$. For $c<0$, $\rho$ increases strictly in $|\omega|$ from $\rho(0)=c/(1+c)$ toward $-c^2/s^2=-\cot^2\pi\Delta$. $R_\infty$ is an average of $\rho$ against the positive weight $|\hat\varphi|^2\hat H$, so it lies strictly between these values. Flat switches $\varphi_W$ concentrate the weight at $\omega=0$. Narrow switches $\varphi_\varepsilon=\psi(t/\varepsilon)$ push it to infinity: the weight on $|\omega|<\Lambda$ is $O(\varepsilon^2)$, while the total is of order $\varepsilon^{3-2\Delta}$, because $\hat H\sim|\omega|^{2\Delta-2}$. The last two statements of the Corollary follow from $c/(1+c)\ge-1\iff c\ge-\tfrac12$ and $\cot^2\pi\Delta\ge1\iff\Delta\ge\tfrac34$. $\square$

### Proof of Theorem 4

*Bilinear form.* For $U\ne U'$ the order-$\mu^2$ point-split even stress is
$e_1(U,U')=\langle f_U,Hf_{U'}\rangle+\langle f_U,Gg_{U'}\rangle+\langle f_{U'},Gg_U\rangle$.
This is the computation in the proof of Theorem 1 with the two points kept apart, and it does not use the sign of $\chi$. Each term is finite. The delta functions of $f_U$ and $f_{U'}$ sit at different times. $H$ has only a logarithmic singularity at coincident times. The light-cone singularity of $s$ is the derivative of a logarithm, a principal-value distribution, and $G*g_{U'}$ is finite away from $t=\ln U'$.

*Identity.* By Lemma 2(b), $g=\chi\mathcal Kj$, where $\mathcal K$ has symbol $i\coth\pi\omega$. Then $\chi\mathcal Kj=\mathcal K(\chi j)+[\chi,\mathcal K]j$, so

$$
\langle f_U,G\mathcal Kf_{U'}\rangle+\langle f_{U'},G\mathcal Kf_U\rangle=\frac1{2\pi}\int2\operatorname{Re}\bigl(\overline{\hat f_U}\hat f_{U'}\bigr)\,i\coth(\pi\omega)\,\hat G\,d\omega=-\frac1{2\pi}\int\overline{\hat f_U}\hat f_{U'}\,\hat H\,d\omega=-\langle f_U,Hf_{U'}\rangle .
$$

This uses Lemma 2(a), and the fact that $\operatorname{Re}(\overline{\hat f_U}\hat f_{U'})$ is even in $\omega$ while $\coth\pi\omega\operatorname{Re}\hat G$ is odd. The Fourier manipulation is justified by mollifying $j$ in $t$, which is a smearing of the horizon point in $\ln U$, and removing the mollifier at fixed $U\ne U'$. Hence

$$
e_1(U,U')=\langle f_U,G[\chi,\mathcal K]j_{U'}\rangle+\langle f_{U'},G[\chi,\mathcal K]j_U\rangle .
$$

*Limit.* The kernel $\kappa(t,t')=\frac1{2\pi}\coth\frac{t-t'}2(\chi(t)-\chi(t'))$ is smooth and bounded with bounded derivatives, because $\chi\in C_c^\infty$. And $j_{U}$ is $\delta(t-\ln U)/(\sqrt2U)$ plus a function supported in $t\le\ln U$ that is $O(e^{t/2}|t|)$ as $t\to-\infty$ and bounded near the light front, since $dK_n/da=(dK_n/dA)/\sinh A$ stays bounded as $A\to0$ by the representation in the proof of Proposition 6. So $h_U=[\chi,\mathcal K]j_U$ is a bounded continuous function of $t$, continuous in $U$ uniformly. $G_n$ is in $L^1$: by the same representation $|G_n|\le w_0/\sqrt2\le1/\sqrt2$, and $G_n(\tau)=O(\tau e^{-\tau/2})$. So $G*h_U$ is bounded and uniformly continuous. Pairing with $f_U$, which is a delta function plus an integrable function, is continuous in $U$. So both terms converge as $U'\to U$, to $2\langle f_U,G[\chi,\mathcal K]j_U\rangle$.

*The pieces diverge.* If $\chi(\ln U)\neq0$, the delta parts of $f_U$ and $f_{U'}$ contribute $\frac{\chi(\ln U)^2}{2U^2}H(\ln U-\ln U')$ to the noise. This tends to $+\infty$, because $H_n(\tau)=S_n(\cosh\tau)$ diverges logarithmically as $\tau\to0$ (Lemma 1(d) at $A=0$). The remainder of the noise is bounded. Since the sum converges, the return tends to $-\infty$. $\square$

### Proof of Theorem 5

(i) $E_{\rm even}=\langle\mathsf A^2\rangle+\langle\mathsf B^2\rangle+2\langle D\mathsf B\rangle$ at every order involves only left–left and right–right two-point functions (proof of Theorem 1, for every mode). Under (L$=$R) these are thermal. So $E_{\rm even}$ equals the full change of $\langle T_{UU}\rangle$ for the product $\rho_\beta\otimes\rho_\beta$ of two independent thermal copies, in which the odd terms vanish because they are linear in $\langle L_0\cdots R_0\cdots\rangle=0$.

(ii) $\rho_\beta\otimes\rho_\beta$ is a KMS state of $H_L+H_R$. A cyclic perturbation, here $H_0+\lambda\chi(t)V$ with $\chi$ of compact support, does work $W=\Delta\langle H_L+H_R\rangle\ge0$ on it, by passivity of KMS states [10, 11]. The free dynamics, the thermal state and $V=2\pi\sum_nO_{L,n}O_{R,-n}$ all split into independent sectors $|n|$, so $W=\sum_nW_n$ with each $W_n\ge0$.

(iii) Under (L$=$R) the exchange $L\leftrightarrow R$ commutes with $H_0$ and $V$ and preserves the state, so $\Delta\langle H_R\rangle_n=W_n/2$.

(iv) By (F) with Killing field $\xi=U\partial_U$ on the horizon (surface gravity 1), $\Delta\langle H_R\rangle_n=\int d\phi\int_0^\infty U\,\delta\langle T_{UU}\rangle_n\,dU=2\pi\int_0^\infty U\,\mathcal E_n\,dU$ for a canonically normalized field. Combining with (iii) gives the identity. $E_{\rm even}(U)$ vanishes for $U<e^{t_0}$ and is finite pointwise for $U>0$ by Theorem 4. $\square$

The minimally and conformally coupled stress tensors differ on the horizon by $\xi_c\partial_U^2\delta\langle\Phi^2\rangle$, whose $U$-weighted integral is a boundary term. It vanishes when $\delta\langle\Phi^2\rangle=0$ before the switch and decays at late $U$. So the sum rule holds for both. Pointwise signs can differ.

### Proof of Proposition 6

At $\Delta=\tfrac12$, $K_n(\cosh A)=\frac1\pi\int_0^A\cos(n\theta)(\cosh A-\cosh\theta)^{-1/2}d\theta$. Substitute $\theta=As$ and write $\cosh A-\cosh As=\tfrac12A^2(1-s^2)\,q(A,s)$ with

$$
q=\sum_{k\ge1}\frac{2A^{2k-2}}{(2k)!}\cdot\frac{1-s^{2k}}{1-s^2},\qquad \frac{1-s^{2k}}{1-s^2}=1+s^2+\dots+s^{2k-2}.
$$

So $q\ge1$ and $q$ increases in $s$. The function $w=q^{-1/2}$ decreases from $w_0=A/(2\sinh\frac A2)$ at $s=0$, where $q=2(\cosh A-1)/A^2$, to $w_A=\sqrt{A/\sinh A}$ at $s=1$, where $q=\sinh A/A$. Then

$$
K_n=\frac{\sqrt2}\pi\int_0^1\cos(nAs)\,(1-s^2)^{-1/2}\,w(s)\,ds .
$$

Replace $w$ by $w_0$ and use $\int_0^1\cos(xs)(1-s^2)^{-1/2}ds=\frac\pi2J_0(x)$ [13, §10.9]. The error is at most $\frac{\sqrt2}\pi(w_0-w_A)\frac\pi2$, which gives the first bound. The second follows by applying the first at $n=0$ and using $|J_0|\le1$. Differentiating in $A$ gives two terms. The first is $-\frac{\sqrt2}\pi n\int s\sin(nAs)(1-s^2)^{-1/2}w\,ds$; replacing $w$ by $w_0$ and using $\int_0^1s\sin(xs)(1-s^2)^{-1/2}ds=\frac\pi2J_1(x)$ costs at most $\frac{\sqrt2}\pi n(w_0-w_A)$. The second is $\frac{\sqrt2}\pi\int\cos(nAs)(1-s^2)^{-1/2}\partial_Aw\,ds$, and $|\partial_Aw|\le\frac12|\partial_Aq|\le D(A)$, since $(1-s^{2k})/(1-s^2)\le k$. $\square$

The leading form $K_n\approx K_0J_0(nA)$ is the flat-horizon limit, in which the horizon circle is effectively a line. The known uniform asymptotics of conical functions have this form; the explicit bounds are what Corollary 7 uses.

### Proof of Corollary 7

Mode 0 satisfies the hypotheses of Theorem 1. For $1\le|n|\le N$, the proof of Theorem 1 applies verbatim to each real mode: on the support of $\chi$ the footprints satisfy $\operatorname{arccosh}(Ue^{-t})\le\operatorname{arccosh}(Ue^{-t_0})\le A_N$, so $J_n$ and $S_n'$ have fixed sign there, and the time differences entering the Volterra kernels lie in $(0,w]$, where $G_n>0$. Each mode is then strictly positive, and so is the finite sum. $\square$

**Table 2 (windows, $\Delta=\tfrac12$).** In units $x=nA$.

- The $K_n'<0$ window, "cert $x_J$", is the first zero of $\frac{nw_0}{\sqrt2}J_1(nA)-\bigl[\frac{\sqrt2}\pi n(w_0-w_A)+\frac{D}{\sqrt2}\bigr]$.
- The $G_n>0$ window, "cert $x_G$", is the first zero of $w_0J_0(n\tau)-(w_0-w_\tau)$.

Both bound functions are evaluated on a grid of step $2.2\times10^{-5}$ in $A$. This is a grid evaluation, not interval arithmetic. "meas" are sign changes of the exact kernels, found by bisection.

| $n$ | cert $x_J$ | cert $x_G$ | meas $x_J$ | meas $x_S$ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1.8823 | 2.1444 | 3.5951 | 2.0179 |
| 2 | 3.2285 | 2.3097 | 3.7380 | 2.1363 |
| 4 | 3.6753 | 2.3774 | 3.8038 | 2.1805 |
| 8 | 3.7921 | 2.3978 | 3.8244 | 2.1929 |
| limit | $j_{1,1}=3.8317$ | $j_{0,1}=2.4048$ | | $y_{1,1}=2.1971$ (apparent) |

With $A_N=\min_{n\le N}\min(\text{cert }x_J,\text{meas }x_S)/n$ and $\tau_G=\min_{n\le N}\text{cert }x_G/n$, the hypotheses of Corollary 7 hold whenever $w<\min(\tau_G,\ln\cosh A_N)$:

| $N$ | $A_N$ | $\tau_G$ | widest switch $w$ |
| ---: | ---: | ---: | ---: |
| 1 | 1.882 | 2.144 | 1.212 |
| 2 | 1.068 | 1.155 | 0.487 |
| 4 | 0.545 | 0.594 | 0.142 |
| 8 | 0.274 | 0.300 | 0.037 |

## Checks and reproduction

The script `checks/btz-opening-stress-positivity/check.py` computes all kernels from their integral definitions and is independent of the closed forms it tests. It runs in about 18 s on one laptop core (Python 3, NumPy, SciPy). Run it with `python3 checks/btz-opening-stress-positivity/check.py` from this folder. It does the following.

1. It compares $\hat G_n$ (Lemma 3) and $\hat H_n=2\coth(\pi\omega)\operatorname{Im}\hat G_n$ (Lemma 2(a)) with quadrature of $G_n$ and $H_n$ for $\Delta=0.4,\tfrac12,0.6,\tfrac23$ and $n=0,1,3$. Maximum relative error $2.3\times10^{-9}$.
2. It checks Lemma 2(b), sign included, at $\Delta=\tfrac12$, $n=0$, in the region $t>\ln U$, where it reads $a_0S_0'(a_0)=\frac1{2\pi}\bigl[\frac{1+a_0}{\sqrt2(1-a_0)}+\int_1^\infty\frac{a'+a_0}{a'-a_0}K_0'(a')da'\bigr]$ with $a_0=Ue^{-t}<1$. At $a_0=0.2,0.6,0.9$ both sides agree to $10^{-9}$. The opposite sign of $i\coth$ would flip the right side.
3. At $\Delta=\tfrac12$ it checks the noise $>0$ and the return $>0$ for mode 0 at $U=2.01$–$300$ (Theorem 1). It also computes the per-mode values used in Remark R1.
4. For $\Delta=0.55,0.6,\tfrac23$ it checks that $e_1^{(0)}$ exceeds the bound of Theorem 2(a) and that the bound is $\ge0$, for bumps of width $0.3$ and $2\ln2$ at $U$ up to $10^5$; the smallest ratio $e_1/\text{bound}$ is $1.11$. It checks Theorem 2(b) at $\Delta=0.7$ with a flat switch $\chi=e^{-0.7t}\psi(t/40)$: $e_1<0$ at $\ln U=60$ and $120$, with return/noise $-1.265$ and $-1.335$ (limit $>c/(1+c)=-1.426$). It checks the asymptotic ratios of Lemma 4: the $Q_0'$ ratio is $1.0000$, and the $P_0'$ ratio is $1.07\to1.05$ between $a=10^6$ and $10^9$, consistent with the $1+O(1/\ln a)$ correction.
5. It checks the bounds of Proposition 6 against the exact $K_n$ for $n\le13$, $A\le2.5$. The worst error-to-bound ratios are $0.500$ (value) and $0.751$ (derivative). It then prints Table 2.

The bump used throughout is $\chi(t)=\exp\bigl(4-1/(x(1-x))\bigr)$ with $x=(t-t_c+w/2)/w$ on $0<x<1$; $w=2\ln2$, $t_c=0$ unless stated. Frequency integrals use closed-form $\hat G_n$, $\hat H_n$ on $\omega\le250$ with step $0.04$. Halving the step and the range changes $e_1^{(0)}$ by $1.4\times10^{-12}$ relative.

## Scope and remarks

**What is proved.** Theorems 1, 2 and 4, Corollary 3, Proposition 6, and Corollary 7 given its stated window hypotheses. The proofs are at the level of rigor of free-field linear response on a fixed background: the Wightman functions of the Hartle–Hawking state are taken from the cited literature, and Lemma 2's contour shift is for tempered boundary values. Theorem 5 is proved given hypothesis (F) and the passivity theorem. We did not verify the domain conditions needed to apply passivity to an unbounded quadratic perturbation. (F) is the usual energy balance: the coupling vanishes after $t_1$, the boundary is reflecting, and the exterior perturbation decays [12]. We did not prove it.

**Not covered.** Backreaction on the geometry, and so the actual opening. Rotating BTZ. $\Delta\ge1$. All orders for $\tfrac12<\Delta\le\tfrac23$: the proof of Theorem 1 needs $S_0'<0$, which fails at large $a$. The first-order (odd) term outside mode 0.

**Measured remarks (not theorems).** All are floating-point computations, and none is interval-certified. "Script" means reproduced by the check script above. Otherwise the result comes from larger runs (modes $n\le110$, fine $U$ grids, Neumann series to order 40) whose code is not part of this note. We report those as measured values only.

- **R1. The full angular sum is not positive.** For the $w=2\ln2$ bump at $U=11.616$, $e_1^{(0)}=+7.801\times10^{-5}$ (script), while modes $1$–$7$ are each negative: $-1.09,-2.30,-3.14,-2.98,-2.09,-1.06,-0.32$ ($\times10^{-5}$) (script). The full sum $e_1^{(0)}+2\sum_{n\ge1}e_1^{(n)}$ is $-1.7750\times10^{-4}$ with $n\le14$ (script; mode 14 is $4\times10^{-9}$), and $-1.774\times10^{-4}$ with $n\le110$. It is negative for $U\in(10.27,14.25)$. The all-order even part at this point stays negative for $\mu=0.1$, $0.236$, $1$, $3$ (values $-1.77\times10^{-6}$, $-9.85\times10^{-6}$, $-1.66\times10^{-4}$, $-2.41\times10^{-4}$). The positive higher-order coefficients turn it positive only near $\mu\approx3.2$.
- **R2. Caustics.** For bumps centred at $t_c=0$, negative pockets of the full sum sit near $U\approx e^{t_c}\cosh k\pi$, for $k=1,\dots,4$ (11.59, 267.7, 6196, $1.43\times10^5$). We read them as angular caustics: rays from angular distance $k\pi$ on the horizon circle refocus there. This reading is asserted; the locations are measured. Every width tested from $0.05$ to $2$ has a negative pocket at $k=1$, of width about $w/4$ in $\ln U$. A coarse grid misses the narrow ones. Width $3$ was positive at every grid point. The pockets lie outside the windows of Corollary 7 (footprints $A\ge2.44$ at $k=1$), so they do not contradict it.
- **R3. Single higher modes.** For each $n=1,\dots,8$ the order-$\mu^2$ even coefficient of mode $n$ alone is negative at some post-switch $U$. The kernels lose their signs: $K_n'$ at $x\approx3.6$–$3.8$, $S_n'$ at $x\approx2.02$–$2.19$ (script, Table 2), and $G_n$ near $x\approx2.4$. Theorem 1 therefore cannot be extended mode by mode.
- **R4. During the switch.** By Theorem 4, the mode-0 order-$\mu^2$ even stress for the $w=2\ln2$ bump ranges from $-0.039$ to $+0.846$ over $e^{t_0}<U<e^{t_1}$. The full sum ranges from $-0.076$ to $+1.546$ and is negative for $U\in(1.17,1.33)$. About 90% of the whole-horizon affine integral $\int E_{\rm even}\,dU$ (0.480 of about 0.52) comes from the switch window.
- **R5. Averages.** The post-switch affine integral $\int_{e^{t_1}}^\infty E_{\rm even}\,dU$ of the full sum was positive for every width tested, $0.1$ to $3$; the negative pockets carry at most 1.2% of it. The sum rule of Theorem 5 was checked on fine grids: the ratio of the horizon integral to the boundary work is the same for modes $n\le6$ to within 0.8%, and through $n\le8$ for two widths. No proof exists for the affine averaged null energy, which is what [2] uses for opening.
- **R6. Below $\Delta=\tfrac12$.** Single-sign switches give $e_1^{(0)}<0$ at some post-switch $U$ for $\Delta=0.3,0.4,0.45,0.49$. Script: at $\Delta=0.4$, $w=0.9$, $U=1.6$ and $U=2.5$, $e_1^{(0)}=-3.37\times10^{-4}$ and $-8.39\times10^{-6}$. Only these four points are known; Lemma 1(c) shows why the proof of Theorem 2(a) cannot start there. Script, consistent with Theorem 2(c): at $\Delta=0.9$, $U=40$, $e_1^{(0)}=-1.03\times10^{-6}$.
- **R7. Sign-changing switches at order $\mu^2$.** If $r(a)=S_0'(a)/K_0'(a)$ is nonincreasing on $(1,\infty)$, the second term of the split in the proof of Theorem 2 is a Schur product of the kernel $G_0(|t-s|)$ with a Brownian-type kernel $\min(h(t),h(s))$. $G_0(|t|)$ is positive definite because $\operatorname{Re}\hat G_0>0$ for $\Delta\ge\tfrac12$ (Lemma 3). Then Theorem 2(a) would hold for every real switch. The monotonicity of $r$ was checked on grids of $A\in[10^{-5},40]$ for $\Delta\in[\tfrac12,0.75]$ but is not proved.

**Novelty.** The first-order results [2, 3] and the structural facts used here are standard: free-field linear response, KMS, passivity and conical-function asymptotics. In the literature we checked, which centres on first-order traversability, we did not find a statement of the sign of the coupling-even stress at all orders, the $\Delta$ window $[\tfrac12,\tfrac23]$, or the finiteness of the during-switch even stress. This is a statement about what we checked, not a claim that the results are new.

## References

1. M. Bañados, C. Teitelboim, J. Zanelli, "The black hole in three-dimensional space-time," Phys. Rev. Lett. 69, 1849 (1992), arXiv:hep-th/9204099.
2. P. Gao, D. L. Jafferis, A. C. Wall, "Traversable wormholes via a double trace deformation," JHEP 12 (2017) 151, arXiv:1608.05687.
3. J. Maldacena, D. Stanford, Z. Yang, "Diving into traversable wormholes," Fortsch. Phys. 65, 1700034 (2017), arXiv:1704.05333.
4. G. Lifschytz, M. Ortiz, "Scalar field quantization on the (2+1)-dimensional black hole background," Phys. Rev. D 49, 1929 (1994), arXiv:gr-qc/9310008.
5. L. Hodgkinson, J. Louko, "Static, stationary and inertial Unruh–DeWitt detectors on the BTZ black hole," Phys. Rev. D 86, 064031 (2012), arXiv:1206.2055.
6. P. Breitenlohner, D. Z. Freedman, "Stability in gauged extended supergravity," Ann. Phys. 144, 249 (1982); I. R. Klebanov, E. Witten, "AdS/CFT correspondence and symmetry breaking," Nucl. Phys. B 556, 89 (1999), arXiv:hep-th/9905104.
7. D. T. Son, A. O. Starinets, "Minkowski-space correlators in AdS/CFT correspondence: recipe and applications," JHEP 09 (2002) 042, arXiv:hep-th/0205051.
8. H. B. Callen, T. A. Welton, "Irreversibility and generalized noise," Phys. Rev. 83, 34 (1951), doi:10.1103/PhysRev.83.34.
9. R. Haag, N. M. Hugenholtz, M. Winnink, "On the equilibrium states in quantum statistical mechanics," Commun. Math. Phys. 5, 215 (1967), doi:10.1007/BF01646342.
10. W. Pusz, S. L. Woronowicz, "Passive states and KMS states for general quantum systems," Commun. Math. Phys. 58, 273 (1978), doi:10.1007/BF01614224.
11. A. Lenard, "Thermodynamical proof of the Gibbs formula for elementary quantum systems," J. Stat. Phys. 19, 575 (1978), doi:10.1007/BF01011769.
12. D. Birmingham, I. Sachs, S. N. Solodukhin, "Conformal field theory interpretation of black hole quasinormal modes," Phys. Rev. Lett. 88, 151301 (2002), arXiv:hep-th/0112055.
13. F. W. J. Olver, D. W. Lozier, R. F. Boisvert, C. W. Clark (eds.), *NIST Handbook of Mathematical Functions*, Cambridge University Press (2010), §10.9.
14. E. Witten, "Anti de Sitter space and holography," Adv. Theor. Math. Phys. 2, 253 (1998), arXiv:hep-th/9802150.
