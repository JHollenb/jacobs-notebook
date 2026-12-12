---
title: "Gaussian and Golden Observer Geometry at 109"
subtitle: "Precision, recovery, and the logarithmic scales of waves, gravity, and quantum dynamics"
author: "Jake Holl with Codex"
type: research-paper
status: draft
date: 2026-11-27
tags: [hidden-information, base-109, gaussian-integers, golden-ratio, quantum-information, gravity, magnetism]
---

# Gaussian and Golden Observer Geometry at 109

*A mathematical-physics study of Gaussian, modular, and p-adic observation geometry.*

## Abstract

We study how refinement changes what a measurement can distinguish. The Gaussian integer $J=3+10i$, with $J\bar J=109$, determines the Frobenius polynomial of a curve from Schwarzschild radial stability, the invisible branches of a Maxwell sampling array, and the overlap of two optical masks. Magnetic point measurements raise the array's rank, and a pickup loop recovers its last blind mode at two digits. The golden matrix $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ gives real canonical squeezing and a finite Weyl unitary with projective period $54\cdot109^{e-1}$. We derive its return-time fidelity law and identify the winding aliases shared by its principal-unit subgroup and magnetic interference on a chosen flux grid. The precision filtration also explains a quadratic loss of sign in the Chebyshev map and an even Einstein radius read, where a shifted measurement recovers orientation. Finally, refinement by a factor of 109 gives comparable logarithmic scales in Schwarzschild ray delays, arithmetic BTZ propagation, and finite quantum overlap. We give the operators, model assumptions, and comparison checks behind these connections.

## 1. Observers and precision

Let $p=109$, $R_e=\mathbb Z/p^e\mathbb Z$, and $v_p(p)=1$. A specimen is a state $x$ in a specified model. An observer $M$ produces a record $M(x)$. The hidden states over a record are its fiber:

$$
\mathcal F_M(x)=\{x'\mid M(x')=M(x)\}.
$$

For a linear observer the hidden differences form $\ker M$. An independent read $B$ leaves the smaller ambiguity $\ker M\cap\ker B$. For a nonlinear observer one can look for a symmetry $\sigma$ of a fiber, then ask for a $B$ with $B(\sigma x)\ne B(x)$. Refining $M$ and adding $B$ are distinct operations. A symmetry can persist at every precision of $M$ and disappear in one additional read. Here we use this distinction to determine the precision and companion measurements of the modular and wave models. The general diagrammatic formulation is developed in [A Mathematics of Hidden Information](../mathematics-of-hidden-information.md).

The finite-grid clock appendix ([source 1](#notebook-source-1)) relates the modular construction to the real metaplectic flow. The standalone physics collection ([source 2](#notebook-source-2)) gives the independent detector, receiver, and EFT calculations with their physical calibrations.

Reduction modulo $p^e$ identifies integers whose difference has valuation at least $e$. Thus a difference of valuation $s$ first becomes visible modulo $p^{s+1}$. The exponent $e$ is an integer depth. In the complex quantum model $\mathcal H_e=\ell^2(R_e)$, it also indexes a register with $p^e$ basis states and $p^{2e}$ linearly independent operators. The arithmetic of the labels has carries. For $e>1$, the field $\mathbb F_{p^e}$ has the same cardinality and a different characteristic and Frobenius action.

The group structures that recur in the original 109 catalogue come from three subgroups of determinant-one matrices. At depth one, diagonal split units have order $p-1=108$, upper shears form an additive group of order $p=109$, and norm-one units of $\mathbb F_{p^2}$ have order $p+1=110$. At depth $e$ their analogues have orders $(p-1)p^{e-1}$, $p^e$, and $(p+1)p^{e-1}$. In the last case use the norm in the unramified quadratic extension, reduced modulo $p^e$. Each additional digit contributes a one-dimensional kernel in these towers. The split principal-unit direction $1+p\mathbb Z_p$ has logarithm $p\mathbb Z_p$, the local Iwasawa direction used here. [Arithmetic companion](../109-arithmetic-monograph.md) · 109 dimension results ([source 3](#notebook-source-3))

We use two different transfers. The Gaussian transfer follows a norm and its two conjugate prime factors. The golden transfer follows a canonical map, its reciprocal eigenvalues, and its Weyl action. The precision filtration gives the common way to predict when their observations can distinguish two states.

## 2. A Gaussian correspondence from radial stability to wave measurement

### 2.1 The circular-orbit curve

Use units $G=c=M=1$. For a Schwarzschild timelike circular orbit the radial equation and effective potential are

$$
\dot r^{\,2}=\mathcal E^2-V_L(r),\qquad V_L(r)=\left(1-\frac2r\right)\left(1+\frac{L^2}{r^2}\right).
$$

At a circular radius $r>3$, $V_L'=0$ gives $L^2=r^2/(r-3)$. Holding $L$ fixed in the linearization gives $\delta\ddot r=K_\tau\,\delta r$, where

$$
K_\tau=-\tfrac12V_L''(r)=\frac{6-r}{r^3(r-3)}.
$$

The square-root equation for $K_\tau$, multiplied by the square of $r^2(r-3)$, gives $y^2=r(r-3)(6-r)$. With $x=3-r$, the completed algebraic curve is

$$
E\colon y^2=x^3-9x.
$$

This reduction uses proper time. The slopes for Killing time and azimuth are $(6-r)/r^4$ and $(6-r)/r$, respectively. These share the real stability boundary at $r=6$ and yield different finite-field square-class questions. The point counts below apply to the completed proper-time curve, which includes points outside the physical orbit domain. [Schwarzschild replay](../receipts/schwarzschild.json)

**Proposition 1 (trace and optical overlap).** For a prime $p\equiv1\bmod4$, take a quartic character $\chi$ of $\mathbb F_p^\times$ and the quadratic character $\eta=\chi^2$, extended by zero. Define

$$
J=\sum_{u\in\mathbb F_p}\chi(u)\chi(1-u),\qquad a_p=p+1-\#E(\mathbb F_p).
$$

Then $J\bar J=p$ and $a_p=-2\eta(6)\operatorname{Re}J$. Two normalized coherent masks defined by $u(a)=\chi(a)/\sqrt{p-1}$ and $v(a)=\overline{\chi(1-a)}/\sqrt{p-1}$ have overlap $\langle v,u\rangle=J/(p-1)$.

*Proof.* Point enumeration gives $a_p=-\sum_x\eta(x^3-9x)$. The change $x=3z$ contributes $\eta(3)$. In the resulting sum over $z$, write $w=z^2$ and use $\eta(z)=\chi(w)$ on the nonzero square fibers. Their combined contribution is $\sum_w(\chi(w)+\bar\chi(w))\eta(1-w)$, since $\eta(-1)=1$. For $J(\chi,\eta)=\sum_w\chi(w)\eta(1-w)$, write the second factor as the count of square roots minus one. The term with minus one vanishes on summation. Setting $1-w=t^2$ and then $t=1-2z$ gives

$$
J(\chi,\eta)=\sum_t\chi(1-t^2)=\chi(4)J=\eta(2)J.
$$

This proves the trace formula. The Gauss-sum identity $J=G(\chi)^2/G(\eta)$, with $|G|=\sqrt p$ for each nontrivial character, gives its norm. The optical overlap follows by taking the complex inner product of the masks. [Frobenius trace reference](https://doi.org/10.33039/ami.2022.11.003)

Choose $\chi(11)=i$ at 109. The quartic character and its conjugate are the original Fourier depths 27 and 81. Direct summation gives $J=3+10i$ and $\eta(6)=-1$, so

$$
\#E(\mathbb F_{109})=104,\qquad X^2-6X+109=(X-J)(X-\bar J).
$$

The evaluation $i\mapsto33$ sends $J$ to 6 and $\bar J$ to zero modulo 109. The unit root $\alpha$ lifts with residues $6,1968,869281$ at depths one through three. The order of 6 is 108 modulo 109, and $\alpha^{108}\equiv1+56p\bmod p^2$. The binomial lift consequently gives order $108p^{e-1}$ in $R_e^\times$. The corresponding quadratic *field* count follows from Frobenius as $p^2+1-(6^2-2p)=12064$. Both the lift and the finite-field count were checked independently. [Frobenius and unit-root checks](../receipts/schwarzschild.json)

A balanced optical receiver reads

$$
P_\pm(\theta)=\tfrac14\|v\pm e^{i\theta}u\|^2,\qquad
P_+(\theta)-P_-(\theta)=\frac{\operatorname{Re}(e^{i\theta}J)}{p-1}.
$$

The setting $\theta=0$ measures the real coordinate used in the trace. The setting $\theta=\pi/2$ measures the negative imaginary coordinate. For classical coherent fields the port values are normalized powers, and for a single photon they are detection probabilities. At the comparison prime 269, the Jacobi sum $-13-10i$ predicted $\#E=244$, the surviving signed real-coordinate bin $-26\equiv243$, and optimal port difference $\sqrt{269}/268=0.0611985801\ldots$ at $\theta=2.485897\ldots$ radians. Point enumeration, an independent Fourier read, and the simulated combiner reproduced the three predictions. [Comparison-prime predictions and checks](../receipts/synthesis-predictions.json)

### 2.2 Gaussian shells and their invisible subspaces

On a square torus with physical side $L$, let $q$ denote unit-square coordinates. A harmonic $e^{2\pi i k\cdot q}$ with $k=(m,n)$ has Laplacian eigenvalue $-(2\pi/L)^2(m^2+n^2)$. All harmonics on a prescribed shell share a Maxwell frequency $\nu=(c/L)\sqrt{m^2+n^2}$ and a heat decay rate $\kappa(2\pi/L)^2(m^2+n^2)$ for thermal diffusivity $\kappa$. The spatial sampling problem is the same on either fixed shell. [Maxwell's field equations](https://doi.org/10.1098/rstl.1865.0008) · [Fourier's heat theory](https://digitalcollections.hkust.edu.hk/Detail/objects/b458351)

**Proposition 2 (one-line and two-line ranks).** Let $J\bar J=p$ be a split Gaussian prime pair, with $p$ odd. The shell $m^2+n^2=p^k$ consists of the $4(k+1)$ modes

$$
m+in = uJ^a\bar J^{k-a},\qquad 0\le a\le k,\qquad u\in\{1,-1,i,-i\}.
$$

Choose the Hensel lift $i_e$ so that evaluation at $i=-i_e$ sends $J$ to a multiple of $p$. At 109 one can take $i_e\equiv33\bmod p$. The array $q_j=j(1,-i_e)/p^e$ maps each mode to DFT bin $m-i_en$. A single array, and then the pair of conjugate arrays, have coherent amplitude nullities

$$
\dim\ker M_e=\max\{4\max(k-e+1,0)-1,0\},\quad
\dim\ker (M_e,M_e^\ast)=\max\{4\max(k-2e+1,0)-1,0\},
$$

where $M_e^\ast$ denotes the conjugate array.

*Proof.* Unique factorization in $\mathbb Z[i]$ gives the shell. In the chosen evaluation into $\mathbb Z_p$, $\bar J$ is a unit and $J$ has valuation one. Exponent $a$ gives bin valuation $a$. At $a<e$ all four unit rotations occupy distinct bins, and distinct $a$ give distinct valuations. All remaining modes are read through their sum at DC. The conjugate array exchanges $a$ and $k-a$. Outside the shared DC class every mode is individually visible on at least one array. The shared DC class consists of exponents $e\le a\le k-e$ and still contributes its sum. These observations give both formulas. Shell replays and inert-prime control ([source 4](#notebook-source-4))

For the twelve modes at $k=2$, the one-line ranks are $5,9,12$ and the two-line ranks are $9,12,12$ at depths $1,2,3$. The first array takes two refinements to resolve every mode. The conjugate array saves one. At the inert prime 107 the norm-107 shell is empty, and the norm-$107^2$ shell has only the four axial modes.

An explicit mode contrast uses $k_1=(-91,60)$ from $J^2$ and $k_2=(-60,-91)$ from $iJ^2$:

$$
f(q)=\cos(2\pi k_1\cdot q)-\cos(2\pi k_2\cdot q),\qquad
\Omega=\frac{2\pi cp}{L}.
$$

The source-free standing wave

$$
\mathbf E=E_0f\hat{\mathbf z}\cos(\Omega t),\qquad
\mathbf B=-\frac{E_0}{\Omega}\nabla_{\mathrm{phys}}\times(f\hat{\mathbf z})\sin(\Omega t)
$$

has positive total field energy. Both $f$ and its gradient vanish on the original sampled positions through depth two, so both field probes read zero at every time. At $q_*=k_1/(2p^2)$ the two dot products are $1/2$ and $0$, and the electric antinode gives $-2E_0$. The same shape gives $T=T_0+\epsilon e^{-\kappa(2\pi p/L)^2t}f$ in the heat equation. For $T>0$ the probe temperature and flux match the uniform background, while the periodic specimen has positive instantaneous entropy production $\int k_{\rm th}|\nabla T|^2/T^2\,dV$.

A projected weak-lens perturbation $\psi=\epsilon f$ gives zero deflection and convergence at those same sites, but its shear is nonzero. In unit-square coordinates the trace-free Hessian is

$$
\frac{\operatorname{Hess}\psi}{4\pi^2\epsilon}=
\begin{pmatrix}-4681&10920\\10920&4681\end{pmatrix},
$$

with eigenvalues $\pm p^2$. The lens example prescribes a potential whose small surface-density contrast can sit on a positive background. It predicts derivative-dependent visibility. A separate coherent two-mode receiver predicts a controllable dark-to-bright transition: a photon in the antisymmetric port mode has symmetric-port probability $\sin^2(\theta/2)$ after a relative phase $\theta$. This is a unitary redistribution of a prepared optical excitation. [Weak-lensing observables](https://arxiv.org/abs/astro-ph/0504478) · Light-shell models ([source 5](#notebook-source-5))

![Gaussian Maxwell shell. The original sampled line is blind at two depths, and a conjugate line increases the coherent rank.](../figures/109-light-shell-visibility.png)

### 2.3 Magnetic point measurements and flux recovery

Magnetic flux is an oriented surface observable. Writing the electromagnetic two-form locally as $F=dA$, the equation $dF=0$ gives the zero total magnetic flux through a volume boundary and Faraday's law for a fixed oriented surface $S$:

$$
\Phi_B(S)=\int_S\mathbf B\cdot d\mathbf S,\qquad
\int_{\partial V}\mathbf B\cdot d\mathbf S=0,\qquad
\oint_{\partial S}\mathbf E\cdot d\boldsymbol\ell=-\frac{d\Phi_B(S)}{dt}.
$$

For the transverse standing-wave polarization in Section 2.2, use the electric peak and magnetic quarter-period peak as separate coherent reads. In a bin containing amplitudes $a_{mn}$, the electric row and the two magnetic rows, after factoring out their common dimensional and phase constants, are

$$
\sum a_{mn},\qquad -\sum n\,a_{mn},\qquad \sum m\,a_{mn}.
$$

The weights $m,n$ are the integer wavevector coordinates. Reduction modulo $p^e$ only determines the bin. Each nonzero bin resolves one mode with either electric or magnetic measurements, since at least one magnetic weight is nonzero for every wavevector. Let $D$ be the number of modes in the unresolved DC class. Every nonempty DC class contains a full rotation orbit, so the two magnetic rows are linearly independent. On each orbit both magnetic rows sum to zero, and the electric row, with all weights one, adds a third independent direction. The respective nullities for electric, magnetic, and joint field measurements are therefore

$$
\max(D-1,0),\qquad \max(D-2,0),\qquad \max(D-3,0).
$$

For one array, $D=4\max(k-e+1,0)$. For the conjugate pair, first resolve every mode visible away from DC in either array. Both arrays' residual rows then act on the shared class of size $D=4\max(k-2e+1,0)$ with the same weights. The conjugate-pair ranks $9,12,12$ quoted for Proposition 2 count the electric (amplitude-sum) rows alone, while the last column of the table counts the joint electric and magnetic rows. They agree at depths two and three and differ at depth one, where the magnetic rows add two to the electric rank $9$ and give $11$. Exact elimination on the twelve-mode $p^2$ shell gives the following ranks at 109, also reproduced at the split comparison prime 101.

| Depth | One line, electric | One line, magnetic | One line, both | Conjugate pair, both |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 5 | 6 | 7 | 11 |
| 2 | 9 | 10 | 11 | 12 |
| 3 | 12 | 12 | 12 | 12 |

At depth two on one line, the contrast $f$ from Section 2.2 spans the remaining one-dimensional kernel. A single flux read suffices to recover its amplitude. Let $q_0=0$, $q_*=k_1/(2p^2)$, and let $S$ be a vertical rectangle of physical height $\ell$ with horizontal base from $q_0$ to $q_*$ and oriented normal $\hat{\mathbf z}\times\hat{\mathbf t}$, where $\hat{\mathbf t}$ points along that base. The standing wave has $\mathbf B=(E_0/\Omega)\hat{\mathbf z}\times\nabla_{\rm phys} f\sin(\Omega t)$. Both endpoint magnetic probes read zero. Its normal component along the base is proportional to the tangential derivative of $f$, giving

$$
\begin{aligned}
\Phi_B(t)
&=\frac{E_0\ell}{\Omega}\sin(\Omega t)\,[f(q_*)-f(q_0)]
=-\frac{2E_0\ell}{\Omega}\sin(\Omega t),\\
\mathcal E(t)&=2E_0\ell\cos(\Omega t).
\end{aligned}
$$

Reversing the surface orientation reverses both signs. With the same start and base length, the direction $(k_1+k_2)/|k_1+k_2|$ is a null control. The two cosines agree along the entire segment. Quadrature in the ideal pickup model gives peak flux $\Omega\Phi_B/(E_0\ell)=-2$ for the original orientation and zero for the diagonal control to numerical error below $10^{-14}$. Magnetic pickup and oriented control ([source 6](#notebook-source-6))

### 2.4 Energy and magnetic helicity

On a periodic box with zero mean magnetic field, magnetic helicity $H_{\rm m}=\int\mathbf A\cdot\mathbf B\,dV$ is gauge invariant. Integration by parts with $\mathbf B=\nabla\times\mathbf A$ and Faraday's law gives $dH_{\rm m}/dt=-2\int\mathbf E\cdot\mathbf B\,dV$. In ideal conducting-fluid evolution $\mathbf E=-\mathbf v\times\mathbf B$, so helicity is conserved. It measures signed aspects of field topology and is a scalar observable on the field. [Woltjer on force-free fields](https://doi.org/10.1073/pnas.44.6.489) · [Moffatt on linkage and helicity](https://doi.org/10.1017/S0022112069000991)

For a permitted wavenumber $k>0$, the periodic fields $\mathbf B_\pm=B_0(\cos kz,\mp\sin kz,0)$ satisfy $\nabla\times\mathbf B_\pm=\pm k\mathbf B_\pm$. In magnetostatics their supporting currents are parallel or antiparallel to the field, so the magnetic force density vanishes. The two fields have identical energy density pointwise, but the potentials $\mathbf A_\pm=\pm\mathbf B_\pm/k$ give $H_{\rm m}=\pm B_0^2V/k$. More generally, if $k_{\min}$ is the smallest allowed nonzero wavenumber, the inverse of curl on transverse zero-mean Fourier modes has norm $1/k_{\min}$. Cauchy–Schwarz yields the sharp bound

$$
|H_{\rm m}|\le \frac{\|\mathbf B\|_{L^2}^2}{k_{\min}}=\frac{2\mu_0}{k_{\min}}E_{\rm mag}.
$$

A single helical mode at $k_{\min}$ attains either signed endpoint. A separate Fourier check at the 109th harmonic reproduced the opposite helicities at equal energy.

## 3. The golden map and its quantum return times

### 3.1 One canonical map across three realizations

The Fibonacci update has eigenvalues $\varphi$ and $-\varphi^{-1}$, where $\varphi=(1+\sqrt5)/2$. Squaring it gives

$$
C=\begin{pmatrix}2&1\\1&1\end{pmatrix}=
\begin{pmatrix}1&1\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
\lambda_\pm=\varphi^{\pm2},\qquad \det C=1.
$$

The two factors are unit paraxial propagation and a unit lens kick. On the real torus, $C$ is a hyperbolic automorphism with expansion exponent $2\ln\varphi$ per step. In continuous quantum phase space, use canonical coordinates $(\hat X,\hat P)$ along its eigendirections. With $\hat D=(\hat X\hat P+\hat P\hat X)/2$ and $s_0=2\ln\varphi$, the unitary $e^{-is_0\hat D/\hbar}$ gives the same reciprocal Heisenberg gains:

$$
\hat X\longmapsto\varphi^2\hat X,\qquad
\hat P\longmapsto\varphi^{-2}\hat P.
$$

Their product preserves $[\hat X,\hat P]=i\hbar$. In the finite model let $N=p^e$ and $\omega=e^{2\pi i/N}$. The Weyl and lens operators are

$$
D(q,m)|x\rangle=\omega^{m(x+q/2)}|x+q\rangle,\qquad
\widehat L|x\rangle=\omega^{x^2/2}|x\rangle .
$$

All phase labels are in $R_e$. With the negative-phase Fourier transform $\mathcal F$, put $U=\mathcal F^\dagger\widehat L^{-1}\mathcal F\widehat L$. Conjugating a displacement by the lens sends $(q,m)$ to $(q,m+q)$. Fourier conjugation then implements the other shear in the propagation factor. Hence

$$
U D(v)U^\dagger=D(Cv).
$$

This specifies an exact lift of the discrete canonical action to a unitary on complex amplitudes. Appendix A gives the real-line integral kernel, its phase recovery formulas, and the Mellin and theta observers for the same golden unit. [Continuous golden transforms and what their observers recover](#appendix-a-continuous-golden-transforms-and-what-their-observers-recover)

### 3.2 The congruence ladder

The characteristic polynomial $X^2-3X+1$ has roots 12 and 100 modulo 109. Since $12\equiv11^2$ and $100\equiv99^2\bmod109$, these are the squares of the roots 11 and 99 of $X^2-X-1$ used in our other documents, as expected from $C=Q^2$ with $Q=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$. They lift uniquely and are reciprocal. If $\lambda$ lifts 12, then $\lambda^{27}\equiv-1\bmod p$, $\lambda^{18}\not\equiv1\bmod p$, and $\lambda^{54}\equiv1+55p\bmod p^2$. The first two power tests and $\lambda^{54}\equiv1\bmod p$ give order 54. In the eigenbasis the first lifted return has coefficients $55$ and $-55$ at place $p^1$. In the original basis this is

$$
C^{54}\equiv I+pA\pmod{p^2},\qquad
A=13(2C-3I)=\begin{pmatrix}13&26\\26&-13\end{pmatrix}\pmod p.
$$

Indeed $2C-3I$ has eigenvalues $\pm21$ modulo $p$ and $13\cdot21\equiv55$. For nonzero integer $m$, set $s=1+v_p(m)$ and $u=m/p^{s-1}$. The binomial expansion, including the inverse for $m<0$, gives

$$
C^{54m}\equiv I+p^s uA\pmod{p^{s+1}}. \tag{1}
$$

The binomial argument above is only a sketch of (1). The full proof, including the valuation of the upper-right entry used in Theorem 3, is in the companion note Golden clock fidelity and SL(2) generation ([source 7](#notebook-source-7)).

It follows that the order at depth $e$ is $54p^{e-1}$. This is also the projective order of $U$. A scalar Weyl lift acts trivially on all displacements, and a unitary fixing all displacements is scalar since it commutes with both shift and clock. The half period is parity up to phase: its square is the identity and each of its distinct eigenvalue branches is $-1$ in $R_e$. The first forward and inverse returns both look like the identity at depth one. At depth two, their first differing coefficients are $A$ and $-A$. Power, parity and phase checks ([source 8](#notebook-source-8))

### 3.3 An overlap law for any two principal return times

**Theorem 3 (return-time fidelity).** Let $|\psi_j\rangle=U^{54j}|x\rangle$ for a position eigenstate $|x\rangle$. For $j\ne j'$, put $s=\min\{e,1+v_p(j'-j)\}$. Then

$$
F(j,j')=|\langle\psi_j|\psi_{j'}\rangle|^2=p^{-(e-s)}. \tag{2}
$$

For an individual time $j\ne0$, its position probabilities are uniform on the $p^{e-s_j}$ positions $z\equiv x\bmod p^{s_j}$, where $s_j=\min\{e,1+v_p(j)\}$. At $s_j=e$ this means the original position state. The difference in time digits, rather than either time individually, controls the overlap.

*Proof.* The projector onto $x$ is $P_x=N^{-1}\sum_m\omega^{-mx}D(0,m)$. Let $G=C^{54j}=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$. The transported displacement in the sum is $D(bm,dm)$. Its diagonal matrix element at $z$ is zero unless $bm=0$ in $R_e$, and equals $\omega^{dmz}$ otherwise. Thus

$$
\langle z|U^{54j}P_xU^{-54j}|z\rangle
=\frac1N\sum_{m:\,bm=0}\omega^{m(dz-x)}.
$$

If $s_j<e$, (1) gives $v_p(b)=s_j$ and $d\equiv1\bmod p^{s_j}$ (the upper-right entry of $A$ is 26, a unit modulo 109; see the companion note ([source 7](#notebook-source-7)) for the full proof of (1)). The sum is $p^{s_j}/N$ when $z\equiv x\bmod p^{s_j}$ and zero otherwise. If $s_j=e$, covariance gives the position distribution of $P_x$ directly. For (2), cancel the common unitary and apply the position formula at $z=x$ for time $j'-j$.

In particular, take $j=p^{s-1}$ and $j'=-p^{s-1}$ with $1\le s<e$. Both states give the same position record, and their squared overlap is $p^{-(e-s)}$ because 2 is a unit. The entropy of the position record, in nats, is

$$
H_{\rm pos}=(e-s)\ln p=-\ln F.
$$

Both states remain pure. The entropy on the left belongs to their measured positions. The fidelity on the right determines the optimal equal-prior coherent discrimination probability $(1+\sqrt{1-F})/2$. One unresolved digit gives $99.7701\%$, and two give $99.9979\%$. At three digits the two opposite returns after 54 and 5886 steps give the two cases, respectively $s=1$ and $s=2$. These special cases were checked by the finite Weyl solver through a register of $109^3=1{,}295{,}029$ amplitudes. Theorem 3 also predicts pairs of times outside that forward/inverse test. [Two-digit checks](../receipts/synthesis-predictions.json) · Three-digit checks ([source 8](#notebook-source-8))

For example, at $e=3$ the steps $54$ and $54(1+109)$ both have $s_j=1$. Their position distributions coincide on $109^2$ sites. Their relative time has valuation one in units of 54, so their fidelity is $1/109$. The steps $54$ and $108$ give the same position distributions but have fidelity $1/109^2$. Thus identical measured entropy can coexist with two distinct fidelities for the same register and the same initial position. The equality $H_{\rm pos}=-\ln F$ concerns specified forward/inverse pairs and other pairs with equal individual and relative valuations.

At two digits and initial position 1, the relative phase can also be written explicitly. Let $\zeta=e^{2\pi i/p}$. Up to global phase, the two states have amplitudes

$$
\psi_\pm(1+pj)=p^{-1/2}\zeta^{\,\pm j^2/52-j/2},\qquad j\in\mathbb F_p.
$$

The clock eigenvalue equation for the transported $D(0,1)$ advances $j$ by $\pm26$ and gives the quadratic coefficient $\pm1/52$ and the shared linear term $-1/2$. Removing that linear term leaves conjugate phase profiles. This locates the sign that the position probabilities erase. The optical-kernel replay reproduced both phase vectors to within $5\times10^{-16}$ in vector norm. Fourier rotation conjugates $U$ to $U^{-1}$ and squares to parity. The antiunitary $\widehat L^{-1}K$, with $K$ complex conjugation, also conjugates $U$ to $U^{-1}$ and squares to the identity. These distinct reversors illustrate why an inverse clock, spatial parity, and a change of phase sign require specified operators. Signed chirps and reversal checks ([source 9](#notebook-source-9))

![Golden return at two digits. Equal positions conceal a change in coherent phase.](../figures/109-two-digit-quantum-revival.png)

### 3.4 Optimal recovery of the top-digit clock

Let $p=109$, $e\ge2$, $d=p^{e-1}$, and $t_e=54p^{e-2}$. The clock states are $|\psi_j\rangle=U^{jt_e}|x\rangle$ for a known position $x$ and a uniformly chosen $j\in\mathbb F_p$. Copies in the measurement below are independently prepared with the same $j$. The last-digit position fiber is spanned by $|x+da\rangle$ for $a\in\mathbb F_p$. The return and fidelity laws in §3.3 give the common uniform record for every nonzero $j$ and squared overlap $1/p$ for every distinct pair of ticks. The phase spectrum on this fiber gives the optimal receiver for all $p$ ticks at once.

**The phase spectrum.** Put $\zeta=\exp(2\pi i/p)$ and set $V=U^{t_e}$. On the fiber define the high-digit shift $X=D(d,0)$ and the clock $Z=\omega^{-x}D(0,1)$. The fiber is fixed by $V$ because $C^{t_e}$ fixes the label $(0,p)$ and hence $V$ commutes with $D(0,p)$. The matrix $C^{t_e}=I+dA$ modulo $p^e$ also fixes $(d,0)$, so $VX=XV$. Weyl covariance for $(0,1)$ gives

$$
VZV^\dagger=\zeta^{13-13x}X^{26} Z.
$$

In the Fourier basis $|k\rangle=p^{-1/2}\sum_a\zeta^{-ka}|x+da\rangle$, the operators satisfy $X|k\rangle=\zeta^k|k\rangle$ and $Z|k\rangle=|k-1\rangle$. If $u_k$ is the eigenvalue of $V$ on $|k\rangle$, the conjugation relation gives $u_{k-1}/u_k=\zeta^{26k-13-13x}$. Thus, up to a common scalar, $u_k=\zeta^{-13k^2+13xk}$. Completing the square and absorbing a common phase leaves the phase labels $q(k)=-13(k-x/2)^2$. The known input has weight $1/p$ on each momentum. The clock therefore has one singleton phase, 54 double phases, and 54 absent phases. The span of the orbit of the input has dimension 55 by character orthogonality.

**Optimal coherent read.** For $n$ copies, let $w_\ell$ be the probability that the $n$ phase labels sum to $\ell\bmod p$ for independent uniform momenta. On the span of the orbit, the states have the form $\sum_\ell\sqrt{w_\ell}\,\zeta^{j\ell}|v_\ell\rangle$, where $|v_\ell\rangle$ is the normalized component of the initial tensor power in phase $\ell$. The Fourier family

$$
|\mu_j\rangle=\frac1{\sqrt p}\sum_{\ell:w_\ell>0}\zeta^{j\ell}|v_\ell\rangle
$$

gives a measurement with effects $|\mu_j\rangle\langle\mu_j|$ that sum to the identity on that span. Its success probability is $P_n=p^{-1}(\sum_\ell\sqrt{w_\ell})^2$. To see optimality directly, average any measurement over cyclic translations of the clock. This preserves its success rate and gives a covariant measurement with seed effect $E_0$. Completeness fixes every diagonal entry of $E_0$ at $1/p$ on the span. Positivity bounds every matrix element by $1/p$, which gives the same upper bound on success. This is the square-root measurement for the uniform cyclic ensemble. [Eldar and Forney on geometrically uniform states](https://arxiv.org/abs/quant-ph/0005132)

For two copies, the phase count reduces to $u^2+v^2$. Since $33^2=-1\bmod p$, the invertible change $(u,v)\mapsto(u+33v,u-33v)$ turns the sum into a product. There are $2p-1$ pairs with zero product and $p-1$ for each nonzero product. The phase multiplier $-13$ permutes the nonzero labels. Thus

$$
P_1=\frac{\bigl(1+(p-1)/\sqrt2\bigr)^2}{p^2},\qquad
P_2=\frac{\bigl(\sqrt{2p-1}+(p-1)\sqrt{p-1}\bigr)^2}{p^3}.
$$

The two-copy ensemble has dimension $p$ and constant off-diagonal inner product $1/p$ in the phase convention after completing the square. The full phase support comes from the same splitting of $-1$ that gives the two Gaussian directions in §2. For $2r$ copies the phase weights are the $r$-fold convolution of the two-copy distribution. If $u$ is the uniform distribution on $\mathbb F_p$, the latter is $u+p^{-1}(\delta_0-u)$, with $u*(\delta_0-u)=0$ and $(\delta_0-u)^{*2}=\delta_0-u$. This gives the exact even-copy law

$$
P_{2r}=
\frac{\bigl(\sqrt{1+(p-1)p^{-r}}+(p-1)\sqrt{1-p^{-r}}\bigr)^2}{p^2}.
$$

At fixed $p$, the coherent error is $(p-1)p^{-2r}/4+O(p^{-3r})$ as $r$ grows. For 109, four copies already reduce the error to about $1.90\times10^{-7}$. Exact integer convolution of the phase counts also verifies the weights at four, six, and eight copies.

For comparison, all nonzero ticks give the same position distribution on any number $n$ of copies. The best position-only success rate is $(2p^n-1)/p^{n+1}$, because the all-origin outcome favors $j=0$ and every other outcome has equal likelihood for each nonzero tick. Explicitly, with prior $1/p$, the all-origin outcome contributes $1/p$ (the $j=0$ state puts probability one there, against $p^{-n}$ for a nonzero tick), and each of the other $p^n-1$ outcomes has probability $p^{-n}$ under every nonzero tick and zero under $j=0$, so the best guess succeeds with probability $p^{-1}p^{-n}$ on it. The total is $p^{-1}+(p^n-1)p^{-n-1}=(2p^n-1)/p^{n+1}$. As $n$ grows this rate tends to $2/p$, while the coherent read tends to one. If the preparation is known to be a nonzero tick, position-only success is exactly $1/(p-1)$ for every $n$.

**Finite replay.** The powered metaplectic propagator was evaluated for four nonzero ticks at depth two starting from $x=1$, and for three nonzero ticks at depth three starting from $x=137$. The predicted phase vectors agreed up to global phase with a maximum vector residual below $6\times10^{-16}$, and the probability outside the predicted digit fiber stayed below $1.1\times10^{-31}$. The reduced receiver replay enumerates the one- and two-copy phase counts and runs the Fourier measurement on all 109 hypotheses. It gives $P_1=0.5038073449$ and $P_2=0.9984301922$. These are measurements in the finite unitary model with a known input and ideal joint phase read. Reproduce the clock receiver ([source 10](#notebook-source-10))

### 3.5 A composite position read measures a CRT fiber

The same position-projector argument works over any odd modulus $N$. Start at $|0\rangle$, let $b=(C^t)_{12}=F_{2t}$, and put $g=\gcd(N,b)$. Weyl covariance transports each original clock label $(0,m)$ into $(bm,dm)$, where $d=(C^t)_{22}$. Its position diagonal contributes only when $bm=0$. These $m$ form the subgroup of multiples of $N/g$. The determinant identity makes $d$ invertible modulo $g$, since $b\equiv0\bmod g$. Summing the remaining characters therefore gives

$$
\Pr(X=z)=\begin{cases}
g/N & g\mid z,\\
0 & g\nmid z.
\end{cases}
$$

The support has $N/g$ positions, and the squared overlap with $|0\rangle$ is $g/N$. If $N=pq$ for distinct primes and $g=p$, each nonzero position output gives $\gcd(N,z)=p$. The success probability at that tick is $1-1/q$. For a composite modulus the criterion measures a partial return of a position line. A full transfer return requires all entries of $C^t-I$ to vanish. Parity fixes the origin as well.

| Modulus | Tick | $b\bmod N$ | Support size | Proper factor from nonzero positions |
| ---: | ---: | ---: | ---: | ---: |
| $109\cdot653$ | 54 | 3,706 | 653 | 109 |
| $109\cdot53$ | 27 | 0 | 1 | — |
| $109\cdot53$ | 54 | 0 | 1 | — |

The powered metaplectic replay gives a maximum per-position probability error of $4.2\times10^{-18}$ for the proper-factor case and $2.3\times10^{-16}$ for the controls. At tick 27 the equal-clock control is parity, and at tick 54 it is the identity. Those controls give an explicit ambiguity of the origin-position observer. With a supplied tick, classical matrix powering and the gcd of $b$ recover the same divisor directly. Finding an asymmetric tick is the acquisition problem, and the fixed golden smooth-exponent search is a Lucas–Williams method. Composite finite replay ([source 10](#notebook-source-10)) · [CRT witnesses and acquisition](../109-arithmetic-monograph.md#proposition-45-witness-acquisition-barrier)

The all-depth phase receiver in §3.4 addresses a different output. In the finite clock it can be benchmarked on known preparations with matched position distributions and different phases. To transfer this test to Bob's JT aperture, prepare a matched phase pair through the native source and compare the complete detector states. Trace distance measures the accessible phase distinction, while transmission of an unknown input calls for a reference-entanglement test. Identical detector states have identical tensor powers, so the two-copy advantage requires a phase distinction in the collected output. The existing JT companion phase resolves an internal-degree alias in probabilities and supplies a calibration check for the proposed phase-pair experiment. JT pair phase audit ([source 11](#notebook-source-11))

#### Compare two returns on a composite grid

Let $U$ be the finite metaplectic lift of a determinant-one clock on an odd grid of size $N$ and put $|\psi_t\rangle=U^t|0\rangle$. Unitarity gives
\[
|\langle\psi_s\mid\psi_t\rangle|^2
=|\langle 0\mid U^{t-s}0\rangle|^2
=\frac{\gcd(N,b_{t-s})}{N}.
\]
The last equality is the position law of §3.5. The two individual position distributions depend only on the separate GCDs of `b_s` and `b_t`. They are identical whenever those GCDs agree.

A norm-one row `a+b√D` acts by the matrix with rows `(a,b)` and `(Db,a)`. Inverting the first row and composing it with the second gives the relative coefficient `a_s b_t − b_s a_t`. For the golden map this matrix is conjugate to the original Fibonacci transfer by a change of basis preserving the position line, with the upper-right coefficient scaled by the unit 2. Therefore the GCD agrees with the one obtained from the original Fibonacci transfer. The comparison costs modular multiplications and one GCD after the powers have been computed.

At `N=403`, ticks 1 and 8 both give uniform position distributions on all 403 sites. Their relative tick 7 gives GCD 13 and squared overlap `1/31`. Direct evaluation of both 403-site coherent amplitudes gives the same fidelity. At `N=7,301,377,320,767`, the automatic search compares a smooth multiple of the lower reciprocal anchor to the raw upper anchor. Each individual GCD is 1. The relative GCD is 73,013 and the squared overlap is `1/100,001,059`. With adaptive blocks disabled, the preceding search returned no factor on this input. This comparison acquires a useful relative tick from ticks the classical search already generates. A measured overlap would require coherent access to the two preparations.

### 3.6 Recovering a factor sum from a shared return

A common scalar tick can leave both CRT components in the same position
fiber and with the same sign. The divisibility of the local group orders
still gives an arithmetic read. Let $N=pq$ and let $h$ be the first
scalar tick of the chosen norm-one clock on both prime components. For
its discriminant $D$, write $\epsilon_p=(D/p)$ and $\epsilon_q=(D/q)$. Then $2h$
divides both $p-\epsilon_p$ and $q-\epsilon_q$. For
$S=\epsilon_q p+\epsilon_p q$ and $e=\epsilon_p \epsilon_q$, their product gives
$$
N+e-S=(p-\epsilon_p)(q-\epsilon_q),
\qquad S \equiv N+e \pmod{4h^2}.
$$
When $e=1$, $|S|=p+q$ and $\lceil2\sqrt N\rceil$ is its geometric
lower edge. Take the first congruent magnitude above or at that edge
for each admissible sign. When $e=-1$, take the congruent signed
difference nearest zero. An integer square-root check on
$S^2-4eN$ and a product check on the recovered roots certify a split.
The scalar sign can sharpen the residue when it fixes parity in the
shifted group sizes. [Derivation and parity cases](../109-arithmetic-monograph.md#49-geometric-lifts-of-a-shared-tick)

For $N=5{,}134{,}523{,}431$, the golden map reaches $+I$ on both prime
components at their first scalar tick, $h=255$. The geometric edge is
143312, and the first positive sum in the residue class modulo 260100
is 149432. The square-root check gives 42330 and the factors 53551 and
95881. On the same input the Gaussian norm-one clock has first scalar
periods 940 and 26776. A coefficient GCD at tick 940 exposes 95881.
Thus the golden clock supplies a shared period for a congruence lift,
while the Gaussian clock separates the two local returns directly.
[Clock finder reproduction](../checks/README.md)

## 4. Quadratic folds, displaced reads, and missing dimensions

**Proposition 4 (quadratic loss and signed recovery).** Let $F(R)=C_0+C_2R^2+C_4R^4+\cdots$ converge at $R\in p\mathbb Z_p$, with integral coefficients and $C_2$ a unit. For $R=p^e u$, with $e\ge1$ and $u$ a unit,

$$
v_p(F(R)-F(0))=2e,\qquad F(R)=F(-R).
$$

For a known displacement $h=p^s b$ with $s\ge1$ and $b$ a unit, define the baseline-subtracted read

$$
B_h(R)=F(R+h)-F(R)-F(h)+F(0).
$$

Then

$$
p^{-e-s}B_h(p^e u)=2C_2bu+p^{2\min(e,s)}E(u), \tag{3}
$$

where $E$ is an integral convergent power series on $\mathbb Z_p$. The normalized signed read is an isometry and has an inverse there.

*Proof.* The leading quadratic term of the unshifted read has valuation $2e$, and all higher terms have strictly larger valuation. The quadratic term in the shifted read is $2C_2Rh$. Every higher monomial contains at least one factor each of $R$ and $h$, with at least two factors left over. This gives (3). Write $N(u)=2C_2bu+p^{2m}E(u)$ with $m=\min(e,s)\ge1$. Since $E$ has integral coefficients, $u^n-v^n$ is divisible by $u-v$ for every $n$, so $E(u)-E(v)=(u-v)E_1(u,v)$ with $E_1$ integral. Then $N(u)-N(v)=(u-v)\bigl(2C_2b+p^{2m}E_1\bigr)$, and the bracket is a unit because $p$ is odd, $C_2$ and $b$ are units, and $m\ge1$. Hence $v_p(N(u)-N(v))=v_p(u-v)$ and $N$ is an isometry of $\mathbb Z_p$. An isometry is injective, so it permutes each finite quotient $\mathbb Z/p^k$. Its image is therefore dense, and it is closed because $\mathbb Z_p$ is compact, so $N$ is onto and its inverse is an isometry. Digitwise, the residue of $u$ is $(2C_2b)^{-1}$ times the residue of $N(u)$, and each further digit is fixed by the same unit pivot.

The normalized Chebyshev map $D_2(x)=x^2-2$ doubles angles on $x=2\cos\theta$. For the natural real invariant measure the Lyapunov exponent is $\ln2$. Its finite-precision fold at zero is the separate equality $D_2(p^e u)-D_2(0)=p^{2e}u^2$. At output depth $k$ the fiber of $D_2(0)$ contains $p^{\lfloor k/2\rfloor}$ points. Once the first iteration identifies $u,-u$, all later deterministic iterations also identify them. For unit $u$ and odd $p$, the difference from the reference orbit $0,-2,2,2,\ldots$ retains valuation $2e$ after the first step, since the sum factor in $D_2(x)-D_2(y)=(x-y)(x+y)$ remains a unit.

The even bulk radius observable in the archived harmonic-chart Einstein calculation has $C_2\equiv79$ and $84\bmod109$ in the two helicity channels ($++++$ and $--++$). These leading coefficients are taken from the Einstein bulk calculation and are not rederived here. The Euler-criterion check that $79^{54}\equiv-1$ and $84^{54}\equiv1$, with the coefficient list, is in the quadratic radius fold section ([source 12](#notebook-source-12)) and in 109 dimensions ([source 3](#notebook-source-3)). With $e=3$, the unshifted read changes first at the seventh digit. An offset with $s=1$ moves the signed response to the fifth digit. The archived radius terms through degree 20 recover four digits of the signed normalized input in both channels. Extending the exact recovery statement to an analytic Einstein observable requires the coefficient hypotheses of Proposition 4 or the corresponding analytic bounds. Einstein bulk construction ([source 13](#notebook-source-13)) · Quadratic fold and signed-radius replays ([source 14](#notebook-source-14))

An analogous rank loss occurs without a sign fold. For five coefficients of a polynomial in $z=R^2$, sample at $z_j=q^{dj}$ for $j=0,\ldots,4$ with $q=\varphi^{-2}$ reduced modulo 109. The node count is $\min(5,L)$ for $L=54/\gcd(54,d)$, and the Vandermonde rank is the same. Hence uniform strides can give one-digit ranks $1,2,3,5$. At stride 54 the five Smith pivot valuations are $0,1,2,3,4$, so rank four appears as a precision layer. The nonuniform ticks $0,1,2,3,54$ give pivots $0,0,0,0,1$, recovering four combinations at the first digit and the fifth at the second. Here a missing dimension is a restriction imposed by the sampling schedule. In the four-dimensional product-Laplacian example, the reciprocal golden gains yield an infinite norm-109 ladder because the two planar eigenvalues have constant product. The usual Euclidean Laplacian uses their sum. In a Euclidean band $\|k\|\le\Lambda$ the ladder admits only $2\ln\Lambda/\ln\varphi+O(1)$ integer indices before unit multiplicity. Dimension and bandwidth derivations ([source 3](#notebook-source-3))

## 5. Thermal, radio, and chaotic observers

### Thermal digits and coherent pairs

For a Gibbs oscillator, $q=\exp[-h\nu/(k_BT)]$ and $P(n)=(1-q)q^n$. For $n=d+p j$ with $0\le d<p$,

$$
P(d,j)=\frac{(1-q)q^d}{1-q^p}\,(1-q^p)(q^p)^j.
$$

The low digit and the high block are independent. An observer retaining only the low digit loses the entropy of a new geometric law of ratio $q^p$. At the golden setting $h\nu/(k_BT)=2\ln\varphi$, the probability of a nonzero high block at 109 is $q^{109}=\varphi^{-218}=\exp(-218\ln\varphi)=2.76\times10^{-46}$ to three significant figures (direct evaluation gives $2.7586\times10^{-46}$). At the hotter setting $q^{109}=1/2$, the high block has entropy $\ln4$ nats. The arithmetic version asks when the divisor $1-q^n$ is a unit in the split golden embedding. It is a unit for $n=109$, because $q$ is a lift of 12 or 100, which has order 54 modulo 109, so $q^n\equiv1\bmod109$ only for $54\mid n$ and $109\not\equiv0\bmod54$ (in fact $q^{109}\equiv q\not\equiv1$). Also $v_{109}(1-q^{54})=1$ by the congruence for $\lambda^{54}$ in §3.2. That is a denominator-precision prediction for the same frozen algebraic gain $q=\varphi^{-2}$.

To see what counting loses even at infinite precision, prepare the two-mode squeezed states

$$
|\Psi_\pm\rangle=\sqrt{1-q}\sum_{n\ge0}(\pm\sqrt q)^n|n,n\rangle .
$$

Their joint number records and marginal Gibbs states are identical. The joint quadrature $X_A X_B$, with $X=(a+a^\dagger)/\sqrt2$, has expectations $\pm\sqrt q/(1-q)=\pm1$ at the golden setting. Their state overlap is $(1-q)/(1+q)=1/\sqrt5$, so joint coherent discrimination succeeds with probability $1/2+1/\sqrt5$ at equal priors. Number counting alone gives $1/2$. This is a second type of phase-blind observer, on oscillators whose energies remain the same across the two preparations. [Thermal and phase replays](../receipts/waves-and-heat.json) · [Quantum discrimination check](../receipts/synthesis-predictions.json)

### Two radio frames

Two coherent tones with normalized frequencies $k$ and $k+p$ alias at sample times $j/p$. After demodulation, a second frame at offset $s/p^2$ measures amplitudes $A,B$ with matrix

$$
\binom{y_0}{y_s}=\begin{pmatrix}1&1\\1&\eta\end{pmatrix}\binom{A}{B},
\qquad \eta=e^{2\pi i s/p},\qquad B=\frac{y_s-y_0}{\eta-1}.
$$

The two squared singular values are $2\pm|1+\eta|$. Thus $s=54$ or $55$ is optimal on the 109 grid, giving condition number $1.0145$ to four decimal places. The one-step offset gives $69.39$. An additional coherent read is valuable here because its phase makes the hidden difference large relative to measurement error. [Radio reconstruction and controls](../receipts/waves-and-heat.json)

### Split and nonsplit recurrences

For the Lorenz parameters $(\sigma,\rho,\beta)=(10,28,8/3)$, the $x,y$ linear block at the origin has eigenvalues $(-11\pm\sqrt{1201})/2$. Reducing modulo 109 gives $1201\equiv2$, a nonsquare. Removing the half trace and applying the unit midpoint rule gives a determinant-one transfer in the nonsplit norm-one group, with order $110p^{e-1}$ in the archived calculation. The golden transfer lies in the split group and has order $54p^{e-1}$. The real nonlinear Lorenz integration retained the trace and gave finite-time variational rates approximately $(0.913,-0.008,-14.572)$ at the $t=240$ checkpoint of one trajectory. These vary along the orbit, for example $(0.929,-0.048,-14.548)$ at $t=40$, and the receipt lists the checkpoints at $t=40,80,140,240$ under `lorenz_replay.nonlinear_timeseries_checkpoints` in [waves-and-heat.json](../receipts/waves-and-heat.json). The finite return belongs to the specified linear, recentered midpoint transfer. The real rate belongs to perturbations on the nonlinear flow. [Lorenz's original equations](https://cdanfort.w3.uvm.edu/research/lorenz-1963.pdf) · [Linear and nonlinear replays](../receipts/waves-and-heat.json)

## 6. What the logarithm transfers between models

For a positive real scale, $\ln(p^e)=e\ln p$. For a $p$-adic norm, $|p^e|_p=p^{-e}$, so $-\ln|p^e|_p=e\ln p$ as well. Both use the real logarithm and $\ln109=4.691347882229\ldots$. The analytic $p$-adic logarithm acts on principal units, with $\log_p(1+w)=\sum_{n\ge1}(-1)^{n+1}w^n/n$ for $w\in p\mathbb Z_p$. The usual extension that kills the uniformizer has $\log_p p=0$. Euler's number enters the real exponential or the complex phase. The precision depth $e$ in this paper counts refinements. [Conrad on $p$-adic exponential and logarithm](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf)

### 6.1 A Schwarzschild ray delay

Let $M$ be the mass in geometric units and $b$ the null impact parameter. With $u=M/r$, a Schwarzschild ray obeys

$$
\left(\frac{du}{d\phi}\right)^2=(M/b)^2-u^2+2u^3,\qquad b_c=3\sqrt3 M.
$$

The maximum of $u^2-2u^3$ occurs at $u=1/3$, the unstable photon orbit. On the escaping side write $\epsilon=b/b_c-1>0$. Locally the radial polynomial is quadratic in the displacement from $u=1/3$, plus a turning-point offset of order $\epsilon$. The turning displacement is of order $\sqrt\epsilon$. Integrating its reciprocal-square-root radial speed on the inward and outward legs yields the logarithmic divergence. For the round trip measured at a fixed matching radius outside the orbit,

$$
\Phi(\epsilon)=-\frac{\Omega_c}{\lambda_t}\ln\epsilon+B_\Phi+o(1),\qquad
T(\epsilon)=-\frac{1}{\lambda_t}\ln\epsilon+B_T+o(1).
$$

Here $\lambda_t$ is the coordinate-time instability exponent and $\Omega_c$ the orbital angular frequency. In Schwarzschild both are $1/(3\sqrt3 M)$. Taking $\epsilon=p^{-e}$ predicts increments $\ln p$ in angle and $3\sqrt3 M\ln p$ in Killing time. At $p=109$ the depth-five to depth-six integration at $r=30M$ gave $4.6913478818$ radians and $24.3769586619 M$. The $10M$ matching radius changed the constants and preserved the limiting increments. The $Q/M=0.9$ Reissner–Nordström control had an angle increment of $5.6392093$ radians. Multiplying by its $\lambda_t/\Omega_c=0.1926075662/0.2315228818$ returned $\ln109$ (in the `charged_control` block of logarithmic-geometry.json ([source 15](#notebook-source-15)), the predicted increment $5.639209314663$ times this ratio is $4.691347882229=\ln109$ to the digits shown, and the last tabulated increment times the ratio is $4.6913478817$). Thus the refinement selects the real logarithm and the orbit selects its prefactor. [Strong-deflection law](https://arxiv.org/abs/gr-qc/0208075) · [Photon-orbit exponent](https://doi.org/10.1103/PhysRevD.79.064016) · Ray integrals and controls ([source 15](#notebook-source-15))

In azimuth the linearized orbit equation is $\delta u''=\delta u$. Over an azimuth step $2\ln\varphi$, its canonical transfer has gains $\varphi^{\pm2}$ and is symplectically conjugate to the real map $C$. This fixes a specific calibration of the real golden step to the photon orbit. Quantizing that linear transfer as in Section 3 gives the corresponding squeeze on one canonical pair. The exact conjugacy concerns the linearization about the circular null orbit.

The horizon has a second, independently normalized logarithm. In Schwarzschild, $r_*=r+2M\ln(r/(2M)-1)$ and the outgoing Kruskal coordinate is $U_K=-\exp[-(t-r_*)/(4M)]$. Reducing $|U_K|$ by $p$ adds exactly $4M\ln p$ to the retarded time. This coefficient comes from horizon surface gravity. The Schwarzschild electromagnetic radial potential $(1-2M/r)\ell(\ell+1)/r^2$, by contrast, has its barrier at the photon sphere. Capture, horizon redshift, and the finite sampling null of Section 2 are three observables with distinct geometry and boundary conditions. [Kruskal extension](https://doi.org/10.1103/PhysRev.119.1743) · Black-hole wave and ray model ([source 5](#notebook-source-5))

### 6.2 An exact winding weight

In the arithmetic BTZ model a hyperbolic quotient of the $(p+1)$-valent Bruhat–Tits tree identifies an axis by a translation. For Tate parameter $q_T=p^e$, the axis translation is $e$ edges and the real logarithmic scale is $-\ln|q_T|_p=e\ln p$. Take a scalar with decaying step factor $a=p^{-\Delta}$ and $\Delta>1/2$. Its homogeneous equation off the axis has diagonal $a^{-1}+pa$, from one neighbor toward the axis and $p$ farther away. Each axis site has $p-1$ outgoing branches. Substituting the decaying solution subtracts $(p-1)a$ from the diagonal and leaves the loop operator $(a+a^{-1})I-S-S^{-1}$, where $S$ is the cyclic shift. Summing covering-line images of $a^{|d|}/(a^{-1}-a)$ gives its Green function

$$
G_e(d)=\frac{a^d+a^{e-d}}{(a^{-1}-a)(1-a^e)},\qquad 0\le d<e.
$$

The winding factor $a^e=p^{-\Delta e}$ is exact. At $\Delta=1$ it has the same numerical value as the fidelity $p^{-(e_q-s)}$ in (2) only when the loop length $e$ is set to $e_q-s$, the number of unresolved quantum digits, where $e_q$ is the register depth of §3 and $1\le s<e_q$ (the exponent in (2) is $e_q-s$, not $e_q$, so the two coincide only under this identification of lengths). This is an analogy between two exponentials of $\ln p$, not an identity of the two models. The comparison is between a winding weight and a squared overlap. In one the exponent counts tree edges and in the other it counts the support growth of a transported position state. [Scalar propagation on the tree](https://arxiv.org/abs/1605.01061) · [Arithmetic BTZ quotient](https://arxiv.org/abs/1605.07639) · Exact loop inversions ([source 15](#notebook-source-15))

### 6.3 A signed curvature boost as a golden clock

For a loop in the radial-time plane of Schwarzschild, the orthonormal boost connection gives a signed rapidity $\eta=\oint M r^{-2}dt$ in the chosen orientation. On real null coordinates the holonomy is diagonal with entries $\exp(\eta),\exp(-\eta)$. Reversing the oriented loop changes $\eta$ to $-\eta$. Choose the prescribed rational loop so that its dimensionless rapidity lies in $p\mathbb Z_p$. Put $g=\exp_p(\eta)$ and let $\lambda$ be the lifted golden root from Section 3. Then

$$
k=\frac{\log_p g}{\log_p(\lambda^{54})}\in\mathbb Z_p,\qquad
g=(\lambda^{54})^k.
$$

The denominator divided by $p$ is a unit. The additive logarithm turns the multiplicative comparison into a linear one. At the first nontrivial digit the quotient is $9/55\equiv18\bmod109$. Reversing the loop gives $-k$, whose first residue is 91. At depth $e$, using $k\bmod p^{e-1}$, the two eigenvalues of the encoded boost match those of $C^{54k}$. The conjugacy is implemented by the eigenvector matrix of $C$ for the ordered pair $(\lambda,\lambda^{-1})$, which exists over $R_e$ because $\lambda-\lambda^{-1}$ is a unit ($12\not\equiv100\bmod109$), rescaled by a diagonal unit to have determinant one. This conjugator maps $\mathrm{diag}(g,g^{-1})$ to $C^{54k}$ for the ordering in which $e^{\eta}\leftrightarrow\lambda^{54k}$, and the opposite ordering gives $k\to-k$. It is unique only up to the diagonal torus, so the Weyl lift is defined up to phase and up to that choice. This is an exact matching of the eigenvalues of the encoded oriented holonomy under that stated choice. The real boost was used to define the rational rapidity entering that encoding. The logarithm replay agrees with the multiplicative solver through six digits and extends the numerical clock check through eight. Signed loop construction ([source 9](#notebook-source-9)) · Eight-digit logarithm replay ([source 15](#notebook-source-15))

![Logarithmic scale comparisons for photon-orbit delays, tree winding, and finite quantum overlap.](../figures/109-logarithmic-geometry.png)

### 6.4 Magnetic holonomy and golden winding aliases

In the magnetic Aharonov–Bohm geometry, two coherent paths form a loop $\gamma$ in a field-free region that surrounds a confined, static flux $\Phi$. On an annular cross section one may write the connection as $A=(\Phi/2\pi)d\theta$. Its local curvature vanishes there, while a path of signed winding $w$ has gauge-invariant holonomy

$$
W(\gamma)=\exp\!\left(\frac{iQ}{\hbar}\oint_\gamma A\right)
=\exp\!\left(\frac{iQw\Phi}{\hbar}\right)
$$

for charge $Q$. An ideal toroidal magnet illustrates the distinction between local field and loop data. A prescribed azimuthal magnetization $\mathbf M=M_0\hat{\boldsymbol\phi}$ in the torus is divergence-free and tangent to its boundary. In the absence of free currents, the decaying auxiliary field $\mathbf H$ has zero divergence and curl throughout space, so $\mathbf B=\mu_0\mathbf M$ in the torus and $\mathbf B=0$ outside. A linked loop sees the flux $\mu_0M_0 A_\perp$ through the torus cross section of area $A_\perp$. Reversing the magnetization keeps the exterior field readings fixed and conjugates the loop phase. Aharonov and Bohm derived the phase observable, and Tonomura and colleagues measured the effect using a shielded toroidal magnet. [Aharonov–Bohm phase](https://doi.org/10.1103/PhysRev.115.485) · [Shielded-flux experiment](https://doi.org/10.1103/PhysRevLett.56.792)

Choose a flux grid $Q\Phi/h=n/N$ with Planck constant $h$, $N=p^e$, and $n\in R_e$. The phase observer sends $n$ to $\omega_N^{wn}$, where $\omega_N=e^{2\pi i/N}$. Equality of two readings is the congruence $w(n-n')=0\bmod N$. The fiber has size $\gcd(w,N)$, so a unit winding distinguishes all labels as phases. At equal priors, for balanced pure path states with calibrated relative phase difference $\Delta\theta$, the squared overlap is $\cos^2(\Delta\theta/2)$. The optimal single-shot success probability is $(1+|\sin(\Delta\theta/2)|)/2$. The two-digit labels $0$ and $109$ illustrate how sensitivity depends on the chosen winding.

| Winding $w$ | Exact phase fiber size | Relative phase modulo $2\pi$ | Optimal discrimination |
| ---: | ---: | ---: | ---: |
| 1 | 1 | $2\pi/109$ | $51.4409\%$ |
| 54 | 1 | $108\pi/109$ | $99.9948\%$ |
| 109 | 109 | $0$ | $50\%$ |

The golden lift gives an exact correspondent to this winding map. With the lifted eigenvalue $\lambda$ from Section 3, $z=\lambda^{54}\bmod p^{e+1}$ has order $N$, because $\lambda^{54}-1$ has valuation one. The isomorphism

$$
\omega_N^n\longmapsto z^n,\qquad \omega_N^{wn}\longmapsto z^{wn}
$$

intertwines the $w$th-power maps. It preserves winding aliases and takes orientation reversal to inversion. In the encoded Schwarzschild boost of Section 6.3, traversing the loop $w$ times sends $g=z^k$ to $z^{wk}$ at the same precision. The magnetic interference phase and the finite boost thus implement the same exponent read on these cyclic groups. In the physical models the phase acts on a charged particle's path amplitudes and the boost acts on a local spacetime frame. The flux grid is a calibration choice. Winding and phase checks ([source 6](#notebook-source-6))

## 7. What distinguishes 109

The ray logarithm works for any positive refinement factor. The quadratic fold works at every odd prime satisfying its coefficient hypotheses. The Gaussian shell requires $p\equiv1\bmod4$. The finite golden transfer requires a separate test of the two roots of $X^2-3X+1$ and their orders. At 109 these tests hold together. The Gaussian branch has a maximal-order unit root, the golden branch has first order 54 and a nondegenerate lift, and the Lorenz midpoint control occupies the nonsplit order-110 branch. The formulas specify which parts of the correspondence to expect at a new prime.

Two further tests quantify this arithmetic selectivity.

**Projective light cone.** In coordinates with $c=1$, the Lorentz quadratic form factors as a determinant:

$$
t^2-x^2-y^2-z^2=
\det\begin{pmatrix}t+z&x+iy\\x-iy&t-z\end{pmatrix}.
$$

In $R_e$ the lifted root of $-1$ makes this a linear isomorphism with all two-by-two matrices. A primitive determinant-zero matrix has a unit entry, so it is a column times a row, unique up to the appropriate unit rescalings. Projective null directions are therefore parametrized by two independent copies of $\mathbb P^1(R_e)$. Since each has $(p+1)p^{e-1}$ points, the null direction count is $(p+1)^2p^{2e-2}$. At 109 this gives 12,100 at depth one. At the inert comparison prime 107 the quadratic form instead has $107^2+1$ projective null directions over the first field. The observable is the null geometry after reduction. [Independent chart counts](../receipts/schwarzschild.json)

**Two-loop graviton angular addresses.** In the conventions of the archived all-plus hard remainder, the normalized imaginary angular polynomial is $H(x)=1-6x(1-x)$, with $x=-t/s$. To ask when an integer representative $a$ gives a perfect square $H(a)=b^2$, put $y=2a-1$. Then

$$
3y^2-2b^2=1,\qquad H(45)=109^2.
$$

The positive sequence generated from $(y,b)=(1,1)$ by $(y,b)\mapsto(5y+4b,6y+5b)$ gives $b=1,11,109,1079,\ldots$. In the Pell analysis, 109 is the first prime solution supporting both Gaussian splitting and nontrivial cube roots of unity. The derivative $H'(45)=534$ is a unit modulo 109, so this angular address lifts uniquely to a root of $H$ in the tower. The physical scattering variable lies in $[0,1]$. The integer 45 is a residue address and the physical zeros are $x=(1\pm1/\sqrt3)/2$. [Two-loop amplitude](https://arxiv.org/abs/2002.12374v2) · Angular derivation and Pell controls ([source 3](#notebook-source-3))

## 8. Predictions, verification, and scope

| Specimen and observer | Predicted measurement | Evidence |
| --- | --- | --- |
| Proper-time curve and coherent masks at 269 | 244 points, DFT bin 243, optimal power contrast $0.0611985801$ | [Point count, FFT, and combiner](../receipts/synthesis-predictions.json) |
| Gaussian shell of squared norm $109^2$ | Ranks $5,9,12$ on one line and $9,12,12$ on two, as depth increases | Shell enumerations and sampled fields ([source 4](#notebook-source-4)) |
| Magnetic point and pickup-loop reads on one line | At two digits, the electric and magnetic point rows have joint rank 11. One signed flux raises it to 12 | Section 2.3 and the rotated-loop control |
| Three-digit golden return at fixed initial position | Identical position records can give relative fidelities $109^{-2}$, $109^{-1}$, or $1$, depending on time separation | Theorem 3 and finite Weyl replay |
| Even Einstein radius response at $e=3$ | A displacement $109b$ moves the first signed response to digit five, instead of the unsigned response at digit seven | Two archived helicity checks ([source 14](#notebook-source-14)) |
| Escaping Schwarzschild rays at successive depths | Angle and time increments approach $\ln109$ and $3\sqrt3 M\ln109$ | Quadrature and geometry controls ([source 15](#notebook-source-15)) |
| Oriented Schwarzschild loop in the finite canonical encoding | Golden address $18$ modulo 109, and $-18$ for reversal | Lifted boost and inverse ([source 15](#notebook-source-15)) |
| Magnetic phase and golden winding | At $w=1,54,109$, each measurement family has phase fiber sizes $1,1,109$ on $109^2$ labels | Section 6.4 and independent enumeration of both cyclic groups |

The existing reproduction guide ([source 16](#notebook-source-16)) gives the entry points for the finite solver, direct wave samples, modular counts, thermal checks, and real ray integration. The seven scripts listed there for the numerical replays were run for this paper and reproduced their archived JSON bytes. To check the general return-time prediction beyond the archived forward/inverse pairs, we reused the exact powered-matrix decomposition and complex propagator in negative_geometry.py ([source 17](#notebook-source-17)). At depth three we propagated $|137\rangle$ at ticks $54j$ for $j=1,2,110,11882$. Their position probabilities agreed to absolute tolerance $2\times10^{-14}$. Relative to $j=1$, the other three states gave squared overlaps of $8.416799932665601\times10^{-5}$, $0.009174311926605498$, and $1.0000000000000009$, the last differing from one by floating-point roundoff. The proof applies to all integer pairs of principal return times and all initial position states in the specified registers.

For the magnetic checks, the exact bin lists from light_shells.py ([source 18](#notebook-source-18)) give the block supports for the rows $1,-n,m$ in Section 2.3. Elimination over the rationals confirms the coherent ranks because the rows have integer entries. The loop quadrature uses $L=c=\ell=E_0=1$ and $\Omega t=\pi/2$, with the second base of equal length rotated into the diagonal. For the helicity check, $L=B_0=1$, $k=2\pi\cdot109$, and 256 periodic samples in $z$ suffice to compute curl and inverse curl by FFT. They give $H_{\rm m}/V=\pm0.00146013709259$ and $\|\mathbf B\|_{L^2}^2/V=1$. For the phase fibers, the golden solver ([source 19](#notebook-source-19)) supplies the lifted golden root and the congruence multiplicity, which are checked by enumerating $wn\bmod p^e$ and $z^{wn}\bmod p^{e+1}$ on the same labels.

These experiments concern modeled fields, sampled signals, and finite quantum dynamics. An optical null establishes what a probe can miss. The lensing calculation specifies a gravitational read of a prescribed density contrast. The black-hole ray result concerns unstable null orbits, and the tree result concerns an arithmetic quotient. The Weyl model quantizes the stated canonical transfer. A physical claim that gravity selects 109, or that a dark-sector excitation converts into a photon, would require a physical coupling or observable with its own prediction. In the present results, $109^2$ marks a shell, a modulus, or a squared response, according to the equation. Increasing $e$ recovers precisely those distinctions still present in the chosen observable. A symmetry that persists at all depths requires an independent measurement.

The common result is a method for predicting hidden information before running the observer. The preserved structure fixes the possible collisions. Its valuation locates the first residual digit. A carefully chosen conjugate, displaced, or phase-sensitive read can resolve a collision earlier or distinguish states in the same fiber at every depth.

## Appendix A. Continuous golden transforms and what their observers recover

### A.1 Logarithmic sampling and Mellin inversion

Put $s_0=2\ln\varphi$. The positive one-parameter flow interpolates the **squared** Fibonacci step. The unsquared step has a negative eigenvalue and reverses orientation. On the expanding scalar coordinate $x>0$, define $T_t f(x)=f(e^{s_0t}x)$. For a smooth compactly supported $f$ on $(0,\infty)$, the Mellin transform and its inverse are

$$
\begin{aligned}
\mathcal M f(s)
&=\int_0^\infty f(x)x^s\,\frac{dx}{x}
 =s_0\int_{\mathbb R} f(e^{s_0\tau})e^{s_0s\tau}\,d\tau,\\
f(x)&=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\mathcal M f(s)x^{-s}\,ds .
\end{aligned}
$$

Any real $c$ works for this class. In $\tau$ the forward integral is a bilateral Laplace transform with exponent $+s_0s\tau$. More generally use a line of convergence with Fourier inversion for $e^{cy}f(e^y)$. A change of variable gives $\mathcal M(T_t f)(s)=e^{-s_0ts}\mathcal M f(s)$, and integration by parts gives $\mathcal M(x\partial_x f)(s)=-s\mathcal M f(s)$. On the contracting coordinate the gain is inverted and the multiplier becomes $e^{s_0ts}$. These formulas are the usual dilation characters in golden log coordinates. [NIST DLMF, Mellin transform and inversion](https://dlmf.nist.gov/1.14#iv)

For a log stride $g>0$, put $\ell=gs_0$, $x_n=x_0e^{n\ell}$ and $G_c(y)=(x_0e^y)^c f(x_0 e^y)$. With $\widehat G_c(\omega)=\int_{\mathbb R}G_c(y)e^{i\omega y}\,dy$, Poisson summation gives

$$
\ell\sum_{n\in\mathbb Z}G_c(n\ell)e^{i\omega n\ell}
=\sum_{k\in\mathbb Z}\widehat G_c(\omega+2\pi k/\ell),\qquad
\widehat G_c(\omega)=x_0^{-i\omega}\mathcal M f(c+i\omega).
$$

The alias spacing in $\operatorname{Im}s$ is $2\pi/\ell=\pi/(g\ln\varphi)$. Within one class the uniform record keeps the sum. For example, the two modes $e^{-i\omega y}$ and $e^{-i(\omega+2\pi m/\ell)y}$ agree on the original comb. After dividing out the known common carrier, a second comb shifted by $\eta$ gives the rows $(1,1)$ and $(1,e^{-2\pi i m\eta/\ell})$. It resolves those two amplitudes exactly when $m\eta/\ell\notin\mathbb Z$. Larger alias classes require enough independent reads or a restriction on the spectrum. This is the real-frequency instance of the character collision in the [finite golden-stride theorem](../mathematics-of-hidden-information.md#golden-stride-spectral-recovery-theorem). The finite collision condition uses orders in the residue ring. [Shannon's sampling paper](https://doi.org/10.1109/JRPROC.1949.232969)

### A.2 The real metaplectic kernel and phase recovery

In the original canonical coordinates of §3.1 the real power is

$$
C^t=\cosh(s_0t)I+\frac{\sinh(s_0t)}{\sqrt5}(2C-3I)
=\begin{pmatrix}a_t&b_t\\c_t&d_t\end{pmatrix},
$$

using $(2C-3I)^2=5I$. Here $b_t=(2/\sqrt5)\sinh(s_0t)$, so $b_t=0$ only at $t=0$. In oriented canonical eigencoordinates the unitary is $S_t=e^{-is_0t\hat D/\hbar}$ and acts on wavefunctions as $(S_t\psi)(q)=e^{-s_0t/2}\psi(e^{-s_0t}q)$. On each half-axis apply the Mellin transform to $\psi(\pm q)$ for $q>0$. The unitary $L^2$ normalization uses $c=1/2$ and Fourier measure $d\omega/(2\pi)$, since $\psi(\pm q)\mapsto e^{y/2}\psi(\pm e^y)$ is the change to ordinary Fourier coordinates. In this representation the squeeze multiplies by $e^{i\omega s_0t}$. Conjugating the squeeze by the metaplectic change of basis gives the lift $U(t)$ in the original coordinates.

For $t\ne0$, the resulting linear canonical transform is

$$
(U(t)\psi)(x)=
\frac{e^{-i\pi\,\operatorname{sgn}(b_t)/4}}{\sqrt{2\pi\hbar |b_t|}}
\int_{\mathbb R}
\exp\!\left[\frac{i}{2\hbar b_t}(d_t x^2-2xy+a_t y^2)\right]\psi(y)\,dy .
$$

The formula is a chirp multiplication, a scaled Fourier transform, and a second chirp multiplication. It holds first on Schwartz inputs and extends unitarily to $L^2$. The displayed phase is the Fresnel branch connected to $U(0)=I$ on this flow. The finite $U$ of §3.1 implements the same integer canonical step on the finite Weyl labels. When $b$ is a unit modulo $N$, its matrix kernel has the corresponding form $\gamma N^{-1/2}\omega^{(d x^2-2xy+a y^2)/(2b)}$ with $|\gamma|=1$, by the same chirp and scaled Fourier factorization. The principal returns generally have nonunit $b$, and their support is given by the congruence calculation in §3.3. The real-line comparison uses the phase-aligned centered grid and a fixed time window. The finite period grows with depth, while $C^t$ has a nontrivial expanding gain for every $t\ne0$. [Collins's diffraction kernel](https://opg.optica.org/josa/abstract.cfm?uri=josa-60-9-1168) · [Hannay and Berry's torus quantization](https://doi.org/10.1016/0167-2789(80)90026-3) · [Grid alignment and fixed-time convergence](../../../quantum/papers/support/golden-bridge-continuum-gradiometer.md#6-the-real-line-continuum-limit)

For the formal position input $\delta_{x_0}$, the output is the kernel at $y=x_0$. Its phase, up to an $x$-independent constant, is $(A x^2/2-Bx)/\hbar$, with $A=d_t/b_t$ and $B=x_0/b_t$. Its squared modulus is the constant $(2\pi\hbar|b_t|)^{-1}$. This is a kernel intensity for a generalized position state. A minimum-uncertainty input Gaussian of position variance $\epsilon^2$ centered at $x_0$ with zero mean momentum and zero position–momentum covariance has output position mean $a_t x_0$ and variance $a_t^2\epsilon^2+b_t^2\hbar^2/(4\epsilon^2)$. Position data can therefore carry information about the preparation and the map for physical localized inputs.

For a controlled equal-position test, take the normalized states

$$
\psi_{A,B}(x)=g_\sigma(x)e^{i(Ax^2/2-Bx)/\hbar},\qquad
g_\sigma(x)=(2\pi\sigma^2)^{-1/4}e^{-x^2/(4\sigma^2)}
$$

with the same $\sigma>0$ for all $(A,B)$. This family holds the envelope fixed while varying the phase coefficients of the kernel. Every pair gives the same position distribution. The target is the pair $(A,B)$. For a calibrated $C^t$, $x_0=b_t B$. If $t$ is to be inferred within this flow, $A=(\sqrt5\coth(s_0t)-1)/2$ determines the nonzero real $t$, and hence $b_t$.

**Conjugate pair.** Prepare $\psi_{A,B}(x)\overline{\psi_{A,B}(y)}$. With $u=(x+y)/\sqrt2$ and $v=(x-y)/\sqrt2$, the product is

$$
g_\sigma(u)g_\sigma(v)\exp[i(Au-\sqrt2 B)v/\hbar].
$$

Fourier transforming the $v$ register with kernel $(2\pi\hbar)^{-1/2}e^{-ip_vv/\hbar}$ gives, for the formal chirp, the affine support $p_v=Au-\sqrt2 B$. Using the inverse Fourier convention reverses the sign of $p_v$. Two distinct $u$ values determine the line by $A=(p_{v,2}-p_{v,1})/(u_2-u_1)$ and $B=(Au_1-p_{v,1})/\sqrt2$. For the normalized Gaussian the conditional momentum has this affine mean and variance $\hbar^2/(4\sigma^2)$. The joint distribution identifies both coefficients, with statistical error from a finite sample.

For a general pure wavefunction, this rotation and partial Fourier transform of the conjugate pair produce the amplitude $\sqrt{\pi\hbar}\,W_\psi(u/\sqrt2,p_v/\sqrt2)$, where $W_\psi(q,p)=(\pi\hbar)^{-1}\int\psi(q+\xi)\overline{\psi(q-\xi)}e^{-2ip\xi/\hbar}\,d\xi$. This follows by setting $v=\sqrt2\,\xi$. The measured law is the squared amplitude. The Gaussian conditional line is an instance of this Wigner transform identity. [Hannay and Berry, equation (52)](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry095.pdf#page=15)

The conjugate is a preparation resource. Complex conjugation is antiunitary, so a universal deterministic physical operation on an unknown input cannot produce this partner. As a control, two ordinary copies under the same rotation retain the phase $A(u^2+v^2)/2-\sqrt2 B u$ in units of $\hbar$. Their conditional momentum has zero mean and variance $\hbar^2/(4\sigma^2)+A^2\sigma^2$. This read hides the sign of $A$ and all of $B$. The real rotation preserves the positive sum of squares. At 109 the finite receiver in §3.4 uses two ordinary copies and splits the sum using $33^2=-1$ in $\mathbb F_{109}$. It measures a different ensemble with a different recovery cost.

**Displaced read.** A single-copy interferometer with shear $h\ne0$ measures the complex cross term

$$
J_h(x)=\psi_{A,B}(x+h)\overline{\psi_{A,B}(x)}
=g_\sigma(x+h)g_\sigma(x)e^{i(Ahx+Ah^2/2-Bh)/\hbar}.
$$

For the intensity convention $I_\theta(x)=|\psi(x)+e^{i\theta}\psi(x+h)|^2$, the differences $I_0-I_\pi$ and $I_{-\pi/2}-I_{\pi/2}$ give $4\operatorname{Re}J_h$ and $4\operatorname{Im}J_h$. The exact records refer to the distributions obtained by repeated preparations. The spatial Fourier transform with negative sign has its magnitude peak at $k_*=Ah/\hbar$ for the Gaussian envelope, with width set by $\sigma$. For the formal chirp it is a delta peak. The argument at the peak is $(Ah^2/2-Bh)/\hbar$ modulo $2\pi$. One shear identifies $A$ and gives $B$ modulo $2\pi\hbar/|h|$. A prior interval narrower than that period or two shears with irrational ratio suffices for ideal exact identification. The phase unwrapping with two shears requires its own noise analysis. The subtraction of two quadratic phases is the continuum counterpart of the signed mixed term in Proposition 4. [Lateral shearing and phase measurement](https://doi.org/10.1364/oe.14.009699)

A pair of rotated quadrature settings gives another exact read of this Gaussian family. For any known $\kappa\ne0$ use $P+\kappa X$ and $P-\kappa X$ with their calibrated scale. Each mean is $-B$. Their variances are $\hbar^2/(4\sigma^2)+(A\pm\kappa)^2\sigma^2$, so their difference gives $4A\kappa\sigma^2$. These are parameter recovery statements for the specified preparations and measurement distributions.

#### A finite-error bound for two golden shears

The integrated complex overlap of the displaced read is

$$
V_h=\int_{\mathbb R}J_h(x)\,dx
=\exp\!\left[-\frac{h^2}{8\sigma^2}
             -\frac{A^2h^2\sigma^2}{2\hbar^2}\right]e^{-iBh/\hbar}.
$$

To see this, translate the integration variable to $x+h/2$. The product envelope becomes a centered Gaussian times $e^{-h^2/(8\sigma^2)}$. Its Fourier characteristic supplies the second exponential. Thus the chirp coefficient $A$ affects visibility and drops out of the phase used for $B$. A bound on $|A|$ gives a lower amplitude $v_h$ for this record. A calibrated complex read with absolute error $\nu_h<v_h$ gives phase error at most $\arcsin(\nu_h/v_h)$, by the tangent to the error disk.

Use shear lengths $h>0$ and $\varphi h$, with wrapped phase errors bounded by $\epsilon_1,\epsilon_2$ radians. Let $P=2\pi\hbar/h$, and restrict $B$ to an interval of width $W$. If two values of $B$ fit the two records, their difference is $P(m+u)$ for an integer $m$ and $|u|\le\epsilon_1/\pi$. The second record gives $\|m\varphi\|_{\mathbb Z}\le(\varphi\epsilon_1+\epsilon_2)/\pi$. For $m\ne0$, choose the nearest integer $k$ to $m\varphi$. The product $(k-m\varphi)(k+m/\varphi)=k^2-km-m^2$ is a nonzero integer, and the second factor has magnitude at most $\sqrt5|m|+1/2$. Hence

$$
\|m\varphi\|_{\mathbb Z}\ge\frac{1}{\sqrt5\,|m|+1/2}.
$$

Set $M=\lfloor W/P+\epsilon_1/\pi\rfloor$. If $M=0$, the first record already confines the fit to one branch. For $M\ge1$, the condition $\varphi\epsilon_1+\epsilon_2<\pi/(\sqrt5 M+1/2)$ implies $m=0$. All feasible values then have diameter at most $2\hbar\epsilon_1/h$. The midpoint of their smallest enclosing interval has error at most $\hbar\epsilon_1/h$. For a prior spanning 20 first-shear periods, $0.02$ radians per shear satisfies the criterion. The bound concerns a calibrated interferometer on this Gaussian family. Without a finite prior there is no uniform positive tolerance for complete phase unwrapping, since Fibonacci denominators make $\|m\varphi\|_{\mathbb Z}$ arbitrarily small. [Exact recovery and noise sets](../mathematics-of-hidden-information.md#81-a-sharp-minimax-recovery-radius) · Quadrature and noisy-alias replay ([source 20](#notebook-source-20))

### A.3 The golden lattice and the angular average

For a Euclidean lattice $L$ of rank $d$, use $\Theta_L(r)=\sum_{v\in L}e^{-\pi r\|v\|^2}$. The radial Mellin integral of $\Theta_L-1$ is $\pi^{-s}\Gamma(s)\sum_{v\ne0}\|v\|^{-2s}$ for $\operatorname{Re}s>d/2$. This is the Epstein zeta read in the squared-norm convention. For the golden number field an additional coordinate retains the ratio of the two embedding scales.

Take $K=\mathbb Q(\sqrt5)$ and $\mathcal O_K=\mathbb Z[\varphi]$, with $\alpha\mapsto(\alpha,\bar\alpha)$ the two real embeddings and $\bar\varphi=-\varphi^{-1}$. Write

$$
\Theta(r,u)=
\sum_{\alpha\in\mathcal O_K}
\exp[-\pi r(e^u\alpha^2+e^{-u}\bar\alpha^2)],\qquad r>0 .
$$

Here $r=\sqrt{t_1t_2}$ and $u=\tfrac12\ln(t_1/t_2)$ for the two theta scales $(t_1,t_2)=(re^u,re^{-u})$. Multiplication by $\varphi$ permutes the lattice, taking the squared embeddings to $(\varphi^2\alpha^2,\varphi^{-2}\bar\alpha^2)$. Hence $\Theta(r,u+s_0)=\Theta(r,u)$, with $s_0=2\ln\varphi$ twice the regulator. The norm-one unit $\varphi^2$ induces the shift $2s_0$.

For $\operatorname{Re}s>1$, the unnormalized angular integral and radial Mellin transform give

$$
\int_0^\infty r^s\frac{dr}{r}\int_0^{s_0}(\Theta(r,u)-1)\,du
=\pi^{-s}\Gamma(s/2)^2\,\zeta_K(s).
$$

Indeed $\mathcal O_K^\times=\{\pm\varphi^n:n\in\mathbb Z\}$. The Minkowski class bound $\sqrt5/2<2$ makes every ideal principal. Choose one generator $\alpha$ of each nonzero ideal. Its two signs contribute a factor of two, and summing its $\varphi^n$ translates unfolds the $u$ interval to the real line. The change to $t_1,t_2$ has $dt_1\,dt_2/(t_1t_2)=2\,dr\,du/r$, canceling the factor of two. The two gamma integrals give $\pi^{-s}\Gamma(s/2)^2|\alpha\bar\alpha|^{-s}$, and $|\alpha\bar\alpha|$ is the ideal norm. Absolute convergence follows from the ideal series in this half-plane. The usual discriminant factor $5^{s/2}$ is absent from the displayed integral and can be included to complete the zeta function. The angular integral keeps the zeroth Fourier mode in $u$. On periodic theta profiles it annihilates all nonconstant angular modes, so it retains norm counts with multiplicity and discards how the profile varies with embedding ratio. [Hecke's zeta integral](https://geodesic.mathdoc.fr/item/NGWGMP_1917__1917_58974/) · [Zagier's real-quadratic unfolding](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01343950/KroneckerLimit.pdf)

An angular read weighted by $e^{-2\pi i k u/s_0}$ recovers the $k$th Fourier coefficient at each $r$ after division by $s_0$. For this lattice, conjugation exchanges the two embeddings and makes $\Theta(r,u)$ even in $u$, so real cosine reads suffice.

On the coefficient lattice in the ordered integral basis $(\varphi,1)$, multiplication by $\varphi$ is the Fibonacci matrix and multiplication by $\varphi^2$ is $C$. Reducing this **algebraic unit action** modulo $109^e$ gives the period $54\cdot109^{e-1}$ from §3.2. The unsquared unit has twice that order, since the order of its square is even. The period of the real theta profile comes from reindexing the full unit orbit. Its angular coordinate is already periodic before averaging and supplies no measurement of the finite return time.

### A.4 Relation to the recovery theorem

The continuum examples make the choice of observer explicit. The log comb identifies Mellin frequencies modulo its alias spacing. The position marginal puts all the matched Gaussian chirps in the same fiber, and the theta average keeps one angular mode. For the linear comb and angular read the recovered differences are precisely the image of the companion map restricted to the primary kernel, as in Proposition 3.2 of [A Mathematics of Hidden Information](../mathematics-of-hidden-information.md#proposition-32-universal-recovery-formula). On smooth density kernels the position diagonal and the sheared off-diagonal are also linear reads. Estimating $(A,B)$ on the prepared family uses the induced statistical records. Recovery of an unknown quantum state requires an instrument and a retained-state or reference test.

The abstract observer theorem already applies to these continuous examples. The finite order, fidelity law $F=p^{-(e-s)}$, and $\mathrm{SL}_2(R_e)$ generation result follow from their local arithmetic hypotheses. Mellin inversion, metaplectic propagation, shearing interferometry and Hecke unfolding are established constructions, and the metaplectic and theta machinery already meet in the Weil representation. The results here specify what each chosen observer loses, the resource needed to recover the target, and the arithmetic conditions for the finite clock. [Weil's unitary representation and theta series](https://doi.org/10.1007/BF02391012) · Finite fidelity and generation proofs ([source 7](#notebook-source-7))

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · [Clock numerical appendix](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/finite-region-quantum-observables/clock-numerical-appendix.md)
- <a id="notebook-source-2"></a>Source 2 · [Finite-Region Quantum Observables](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/finite-region-quantum-observables/README.md)
- <a id="notebook-source-3"></a>Source 3 · [109 Dimensions and Quadratic Recovery](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/109-dimensions-and-quadratic-recovery.md)
- <a id="notebook-source-4"></a>Source 4 · [Archive record for light-shells.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-43)
- <a id="notebook-source-5"></a>Source 5 · [109 Light Shells and Dark Reads](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/109-light-shells-and-dark-reads.md)
- <a id="notebook-source-6"></a>Source 6 · `obsidian/timestamps/2026/11/27/214244-what-zero-means-in-the-109-tower.md`
- <a id="notebook-source-7"></a>Source 7 · [Golden-clock fidelity and SL_2 generation at 109](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md)
- <a id="notebook-source-8"></a>Source 8 · [Archive record for negative-geometry.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-46)
- <a id="notebook-source-9"></a>Source 9 · [Negative Symmetries and Quantum Predictions at 109](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/109-negative-symmetries-and-quantum-predictions.md)
- <a id="notebook-source-10"></a>Source 10 · [Archive record for golden_return_clock.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-27)
- <a id="notebook-source-11"></a>Source 11 · [Causality and Entanglement in the Complete JT Receiver · Resolve the first support pair in base 109](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-causal-receiver-convergence.md#resolve-the-first-support-pair-in-base-109)
- <a id="notebook-source-12"></a>Source 12 · [Einstein tree amplitude and nonlinear two-cap matching · The quadratic radius fold and the Chebyshev critical point](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/einstein-tree-and-two-cap-matching.md#the-quadratic-radius-fold-and-the-chebyshev-critical-point)
- <a id="notebook-source-13"></a>Source 13 · [Einstein tree amplitude and nonlinear two-cap matching](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/einstein-tree-and-two-cap-matching.md)
- <a id="notebook-source-14"></a>Source 14 · [Archive record for dimensions-and-quadratic-fold.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-42)
- <a id="notebook-source-15"></a>Source 15 · [Archive record for logarithmic-geometry.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-44)
- <a id="notebook-source-16"></a>Source 16 · [Reproducing 109 and the Geometry of Hidden Information](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/code/geometry-109/README.md)
- <a id="notebook-source-17"></a>Source 17 · [Archive record for negative_geometry.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-30)
- <a id="notebook-source-18"></a>Source 18 · [Archive record for light_shells.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-28)
- <a id="notebook-source-19"></a>Source 19 · [Archive record for golden_bridge_solver.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-26)
- <a id="notebook-source-20"></a>Source 20 · [Archive record for golden_observer_transfer_check.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-50)
