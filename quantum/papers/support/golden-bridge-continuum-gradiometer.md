---
title: "The Golden Bridge, Base 109, and a Continuum Gradiometer"
subtitle: "Classical and quantum transfer maps with a finite Einstein–Maxwell read"
author: "Jake Holl with Codex"
type: research-paper
status: draft
date: 2026-11-27
tags: [hidden-information, golden-ratio, base-109, einstein-maxwell, gradiometry, quantum-information]
---

# The Golden Bridge, Base 109, and a Continuum Gradiometer

*A companion to [A Mathematics of Hidden Information](../../../math/hidden-information/mathematics-of-hidden-information.md) and [Gaussian and Golden Observer Geometry at 109](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md)*

## Abstract

We define the golden bridge as an intertwining relation between an area-preserving classical update and a quantum unitary acting on phase-space displacement operators. Base 109 gives this construction a congruence filtration and the projective clock period $54\cdot109^{e-1}$ at depth $e$. We distinguish the canonical map, the golden readout inverse, and the physical observables to which either can be applied. We then couple a Gaussian-shell electromagnetic preparation to gravity. Opposite signs of an unreferenced field give identical Maxwell stress. With a prescribed reference wave the signs produce equal total energies and a signed local energy-density contrast. An ideal finite continuum gradiometer retains $16/\pi^3\approx51.6025\%$ of the point signal at the stated aperture. At fixed physical geometry, numerical meshes with 107, 109, and 113 samples follow the same midpoint convergence law. Separately, we construct a fixed-$\hbar$ strong limit of the finite golden unitaries on an expanding phase-space box. Odd-ring phase centering gives the real-line metaplectic map and explains why finite revivals occur outside its Gaussian approximation window. For the corresponding free Maxwell preparations on a fixed spatial torus, extra smearing gives cutoff convergence of a quadratic stress observable and its ideal controlled-qubit channel. The coherent mean follows the classical aperture transfer, while the variance includes both vacuum pair creation and a preparation-dependent one-particle contribution.

## 1. Observer, bridge, and precision

An observer $M$ assigns a record $M(x)$ to a prepared state $x$. The fiber $M^{-1}(M(x))$ contains all preparations that the record identifies. For a linear observer, hidden differences form $\ker M$. A companion observer $B$ resolves the quotient

$$
\frac{\ker M}{\ker M\cap\ker B}
\cong\operatorname{im}(B|_{\ker M}).
$$

For a nonlinear read one can exhibit an indistinguishable pair directly. The examples below distinguish a local field, an energy density, an aperture-integrated proper volume, and a quantum amplitude or probability. Each has its own fibers. The source equations, the maps to instrument records, and the metric on those records specify different parts of a prediction. [Observer definitions](../../../math/hidden-information/mathematics-of-hidden-information.md#3-hidden-recovered-and-residual-functors)

### 1.1 The classical-to-quantum bridge

Let $\varphi=(1+\sqrt5)/2$. The squared Fibonacci update factors into a unit lens kick and unit propagation:

$$
C=\begin{pmatrix}2&1\\1&1\end{pmatrix}
=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
\operatorname{spec}_{\mathbb R}(C)=\{\varphi^2,\varphi^{-2}\}.
$$

Its determinant is one, so it preserves the canonical area form. The continuum quantum squeeze follows by exponentiating the generator $\hat D=(\hat X\hat P+\hat P\hat X)/2$. For $r=2\ln\varphi$ and $U_r=e^{-ir\hat D/\hbar}$, the Heisenberg gains are

$$
U_r^\dagger\hat X U_r=e^r\hat X,\qquad
U_r^\dagger\hat P U_r=e^{-r}\hat P,\qquad
[e^r\hat X,e^{-r}\hat P]=i\hbar .
$$

For a finite realization, put $p=109$, $R_e=\mathbb Z/p^e\mathbb Z$, $N=p^e$, and $\omega=e^{2\pi i/N}$. The displacement operator on $\ell^2(R_e)$ is $D(q,m)|x\rangle=\omega^{m(x+q/2)}|x+q\rangle$. Its commutation phase with $D(q',m')$ is $\omega^{mq'-m'q}$. The canonical matrix preserves the bilinear exponent. Write $\widehat L|x\rangle=\omega^{x^2/2}|x\rangle$ for the lens and $\mathcal F$ for the negative-phase discrete Fourier transform. Then

$$
U_e=\mathcal F^\dagger\widehat L^{-1}\mathcal F\widehat L,\qquad
U_eD(v)U_e^\dagger=D(Cv). \tag{1}
$$

The conjugation equality is the bridge. It matches the action on displacement algebra and retains the interference phases of the quantum construction. Its real ray dynamics and continuous squeeze also have a canonical relationship. The $p$-adic completion of the labels defines a compatible arithmetic tower. A real continuum limit of a family of observables requires a separate choice of embeddings, operators, and convergence norm. [Torus quantization](https://doi.org/10.1016/0167-2789(80)90026-3) · [Finite Weyl construction](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#3-the-golden-map-and-its-quantum-return-times)

The golden **readout inverse** uses a different map. For clock positions $t_i$ and $\rho=\varphi^{-1}$, an example has kernel $K_{ij}=\rho^{|t_i-t_j|}$. An adjacent-difference operator diagonalizes it by congruence, with pivots $1-\rho^{2(t_i-t_{i-1})}$ after the initial unit pivot. A phase or time offset can repair a singular modular read by changing those pivots. This is an inverse for measured amplitudes. The measurement record and its noise determine what can be recovered. Golden inversion and conditioning ([source 1](#notebook-source-1))

### 1.2 The arithmetic clock

At 109, $33^2\equiv-1$ and $21^2\equiv5$. The Gaussian factors $3\pm10i$ and the golden eigenvalues consequently have split evaluations in the base field. The golden roots of $X^2-3X+1$ are $12,100$ modulo 109. The lift $\lambda$ of 12 satisfies $\lambda^{54}=1+55p\bmod p^2$, and the first-digit order is 54. Expanding powers of this principal unit gives $v_p(\lambda^{54j}-1)=1+v_p(j)$ for nonzero integral $j$. It follows that $C$ at depth $e$ and $U_e$ up to scalar phase both have period $54p^{e-1}$.

| Quantity | Role in the models |
| --- | --- |
| $p^{-1}$ | One refinement factor. It is also the probability per site for uniform spread over one unresolved digit. |
| $p=109$ | First register size, Gaussian norm $3^2+10^2$, and the prime of the filtration. |
| $p^2$ | The first modulus to see the tangent to the 54-step return. As a squared norm it is a distinct Maxwell shell with twelve modes. |
| $p^n$ | A repeated scale. The exponent can count refinements, unresolved digits, or a shell index depending on the observable. |
| $p^e$ | Cardinality at integer precision $e$. The real size diverges as $e$ grows, while $\lvert p^e\rvert_p=p^{-e}$ tends to zero. With Euler's number as exponent, $p^{\mathrm e}=\exp(\mathrm e\ln p)$ is a finite real number. |
| $\ln p$ | The real logarithm of one refinement factor, equal to the entropy in nats of a uniform digit. The analytic $\log_p$ of a principal unit is a separate map. |

The reduction tower has inverse limit $\mathbb Z_p$. The fields $\mathbb F_{p^e}$ agree in cardinality and have different scalar arithmetic for $e>1$. In the finite quantum model $p^{2e}$ counts the independent operators on an $N$-dimensional Hilbert space. For position-state returns separated by $54j$ steps, the squared overlap is $p^{-(e-s)}$ with $s=\min(e,1+v_p(j))$. For the specified opposite returns, the position records coincide and have entropy $(e-s)\ln p$, although the full states are pure. [Return-time fidelity and arithmetic controls](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#33-an-overlap-law-for-any-two-principal-return-times)

## 2. What transfers among the physical models

**Light, radio, and magnetism.** The electric and magnetic fields are components of the Maxwell two-form. A Fourier mode of squared spatial wave number $k^2$ has wave frequency $ck$. A coherent radio frame aliases labels at integer multiples of its sampling rate, and a second phase frame inverts the two-tone alias. In the optical shell a magnetic point probe adds derivative rows, and a pickup loop adds an integral over an oriented surface. A magnetic Aharonov–Bohm loop adds a different observable, a phase accumulated along its path. On the calibrated flux grid this is a power map on a cyclic group, with the same winding fibers as the golden principal-unit group. [Maxwell](https://doi.org/10.1098/rstl.1865.0008) · [Magnetic flux and winding](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#23-magnetic-point-measurements-and-flux-recovery) · [Radio inverse](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#two-radio-frames)

**Space, time, and gravity.** Null cones fix causal propagation, proper time labels the detector, and stress gravitates through Einstein's equation. Near the Schwarzschild photon sphere, a fractional impact-parameter offset $p^{-d}$ gives a strong-deflection increment approaching $\ln p$ in angle and $3\sqrt3(GM/c^3)\ln p$ in elapsed time per depth. In the arithmetic BTZ model one additional tree edge instead multiplies the single-winding weight by $p^{-\Delta}$ at scaling dimension $\Delta$. Both examples take a logarithm of a multiplicative scale. Their prefactors and observables come from different geometries. [Strong-deflection law](https://arxiv.org/abs/gr-qc/0208075) · [Arithmetic BTZ](https://arxiv.org/abs/1605.07639) · Logarithmic comparisons ([source 2](#notebook-source-2))

**Thermodynamics and entropy.** Poynting's energy balance couples electromagnetic work to matter through $\mathbf J\cdot\mathbf E$. In an Ohmic medium this can supply heat. On the square tile the Maxwell and heat equations also share spatial Laplacian modes. A standing wave oscillates at $ck$ while a heat mode decays at rate $\kappa k^2$, so a spatial sampling null can persist under both dynamics. For one oscillator the Gibbs ratio is $q=\exp[-h\nu/(k_BT)]$. Choosing $h\nu/(k_BT)=2\ln\varphi$ gives $q=\varphi^{-2}$. The resulting golden number distribution, the Shannon entropy of a position read, and the black-hole horizon entropy refer to three different measurements. [Thermal phase and digit results](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#thermal-digits-and-coherent-pairs) · [Black-hole entropy](https://doi.org/10.1103/PhysRevD.13.191)

**Instability and folding.** The real cat map stretches one axis while preserving oriented area. Its compact torus dynamics mix phase-space positions, and its finite quantum reduction has explicitly computable returns. In the Chebyshev example $x^2-2$ doubles a real angle while its finite-precision response at zero sends a perturbation of valuation $s$ to valuation $2s$. The lost sign can be recovered with a displaced read. The preserved area, the real Lyapunov growth, and the residue collision are separate observables of the respective models. [Quadratic folds and shifted recovery](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#4-quadratic-folds-displaced-reads-and-missing-dimensions)

## 3. A shared electromagnetic and gravity preparation

Consider the norm-$p^2$ wavevectors $k_1=(-91,60)$ and $k_2=(-60,-91)$ on a square of side $L$. They are orthogonal and both have length $p$. Let $\ell=L/p$ be the physical wavelength, $k=2\pi/\ell$, $\Omega=ck$, and $P=2\pi/\Omega$. Use dimensionless coordinates $(s,X,Y,Z)=(\Omega t,kx,ky,kz)$ with $x,y$ measured along $k_1,k_2$. The signed standing-wave profile $f=\cos X-\cos Y$ gives the known point-probe null. The two preparations $+f$ and $-f$ have identical Maxwell stress $T_{\mu\nu}[-F]=T_{\mu\nu}[F]$ because the stress tensor is quadratic in the field. Both signs can therefore share one metric in source-free Einstein–Maxwell theory. [The optical and magnetic null](../../../math/hidden-information/support/gaussian-and-golden-observer-geometry109.md#23-magnetic-point-measurements-and-flux-recovery) · [Electromagnetic stress symmetry](https://doi.org/10.1103/PhysRevD.13.1592)

Set a common mode reference $g=\cos X+\cos Y$. The two fields with profiles $g+f=2\cos X$ and $g-f=2\cos Y$ are two orthogonal standing waves of equal total energy over the tile. Treat the calibrated real amplitude $E_0$ as the same in both arms. For the first preparation in a local flat background,

$$
\mathbf E_+=2E_0\cos X\cos s\,\hat{\mathbf z},\qquad
\mathbf B_+=-\frac{2E_0}{c}\sin X\sin s\,\hat{\mathbf y}.
$$

A quarter-turn in the $xy$ plane gives the second preparation. Write $u_0=\epsilon_0E_0^2$. The local energy densities differ by

$$
u_+-u_-=u_0\cos(2s)\,[\cos(2X)-\cos(2Y)]. \tag{2}
$$

At $x=\ell/4,y=0$ the instantaneous contrast at $t=0$ is $-2u_0$. At $t=P/4$ it is $+2u_0$. A full cycle average of this energy read is zero. The common reference has changed the preparation and supplies the quadratic cross term. The next step is to propagate that term to an observable of a finite gravitational detector.

### 3.1 The first-order continuum metric

Use signature $(-+++)$ and a dimensionless weak-field parameter $\varepsilon=8\pi G u_0/(c^4 k^2)$. Work in a finite local patch of the standing wave. The $X$-directed preparation has $T_{00}/u_0=T_{XX}/u_0=1+\cos(2X)\cos(2s)$, $T_{0X}/u_0=-\sin(2X)\sin(2s)$, and $T_{YY}/u_0=-T_{ZZ}/u_0=\cos(2X)+\cos(2s)$ in the background orthonormal convention. All other components vanish. The trace is zero.

A synchronous metric solving the first-order equation is

$$
\begin{aligned}
k^2\,d\mathfrak s^2&=-ds^2+dX^2+(1+\varepsilon H_Y)dY^2+(1+\varepsilon H_Z)dZ^2,\\
H_Y+H_Z&=S=-X^2-s^2+\tfrac12\cos(2X)\cos(2s),\\
H_Y-H_Z&=D=\cos(2X)-\cos(2s).
\end{aligned} \tag{3}
$$

For example, $R_{00}/\varepsilon=-\tfrac12S_{ss}$, $R_{0X}/\varepsilon=-\tfrac12S_{sX}$ and $R_{XX}/\varepsilon=-\tfrac12S_{XX}$ at first order. The two remaining diagonal components are $(\partial_s^2-\partial_X^2)H_Y/2$ and $(\partial_s^2-\partial_X^2)H_Z/2$ in the same normalization. These give the stated stress tensor. The flat Maxwell field is conserved at the order required to source this linearized metric. Its curvature-induced field correction enters the Einstein source at the next order in $\varepsilon$. The quadratic terms in $X,s$ account for the mean source locally. The physical patch, its duration, and the aperture are kept finite in the expansion. The second metric is obtained by rotating the first. The replay checks all 16 linearized Ricci components against the independently assembled Maxwell stress. Field equation replay ([source 3](#notebook-source-3))

## 4. A finite proper-volume detector

In (3), positions with constant $(X,Y,Z)$ are geodesics since $g_{00}$ is constant and $g_{0i}=0$. Use an ideal cloud of neutral test masses with those labels, synchronized in proper time. At zeroth order its labels fill a cube of half-width $A$ centered at $(x_0,y_0,0)=(\ell/4,0,0)$. The physical calibration holds this center and width fixed as the numerical mesh changes. Inside a small-coupling patch the geodesic congruence is regular over the read. Its volume at measured proper time $\tau$ is the integral of the induced proper spatial volume element over the same comoving labels. Clock synchronization and volume ranging are taken as ideal detector inputs. Geodesic gradiometer calibration ([source 4](#notebook-source-4))

Define the read from three measured volumes, with clock lag $\delta$ and reference volume $V_*=(2A)^3$,

$$
\mathcal R_\delta[V](\tau)=
-\,\frac{V(\tau+\delta)-2V(\tau)+V(\tau-\delta)}{V_*\delta^2}. \tag{4}
$$

An arbitrary affine part of the volume trajectory cancels. The output has units of inverse time squared. Its pointwise differential limit follows from Raychaudhuri's equation. For the hypersurface-orthogonal congruence, the volume acceleration is the spatial average of $\frac23\theta^2-\sigma_{ab}\sigma^{ab}-c^2R_{\hat0\hat0}$, with $\theta$ and $\sigma$ the local expansion and shear per unit proper time. The first two terms enter at second order about the comoving flat cloud. Thus at first order the instantaneous volume read is the proper-volume average of $c^2R_{\hat0\hat0}$. Equation (3) supplies an independent way to construct the records themselves by using $dV=\sqrt{\det g_{\rm spatial}}\,d^3x$. [Raychaudhuri equation](https://doi.org/10.1103/PhysRev.98.1123)

**Proposition.** In this continuum detector at first order, the normalized contrast of the two prepared volume records is

$$
\boxed{
\frac{\mathcal R_\delta[V_+](\tau)-\mathcal R_\delta[V_-](\tau)}{8\pi G u_0/c^2}
=-2\cos(2\Omega\tau)\operatorname{sinc}(2kA)\operatorname{sinc}^{2}(\Omega\delta)
},\qquad \operatorname{sinc}(x)=\frac{\sin x}{x}. \tag{5}
$$

*Derivation.* The first variation of the proper-volume element in (3) is $\varepsilon S/2$. Its second proper-time derivative yields $-8\pi G u_+/c^2$ locally, with the analogous rotated expression for the other preparation. The cube integral applied to either cosine of spatial wave number $2k$ supplies $\operatorname{sinc}(2kA)$. Their center values have difference $-2$. The centered second difference on a cosine at angular frequency $2\Omega$ contributes $\operatorname{sinc}^2(\Omega\delta)$ relative to its second derivative. The common time-quadratic contribution produces the same mean focusing in both preparations and cancels in the contrast.

For $A=\ell/8$ and $\delta=P/8$, the product of the two attenuation factors is $16/\pi^3=0.5160245509\ldots$. The sign reverses at $\tau=P/4$. A spatial half-width $\ell/4$ averages over a complete spatial period of the contrast, and lag $P/2$ aliases the oscillation at the sampled times. Each yields an exact contrast null at first order, despite nonzero mean focusing. Centering the read at the clock quadrature $\tau=P/8$ is a third null. If each volume reading has bounded fractional error $\eta$ relative to $V_*$, the worst-case error on the difference between the two three-sample reads is $8\eta/\delta^2$. This detector bound is distinct from the numerical accuracy in the replay.

## 5. Replay and a fixed-physics test of 109

The replay ([source 3](#notebook-source-3)) builds both induced-volume records at $\tau-\delta,\tau,\tau+\delta$ from (3), then applies (4) before comparing with (5). It reports the records, controls, and symbolic checks in an archived result file ([source 5](#notebook-source-5)). At the nominal aperture and clock phase the predicted continuum contrast is $-32/\pi^3=-1.032049101862\ldots$ in the normalization of (5). The physical wavelength, amplitude, orientation, clock settings, and apertures are identical throughout the grid sweep. The only change is the number $n$ of midpoint evaluations along a varying spatial axis.

| Axis samples $n$ | Contrast from the volume read | Absolute difference from continuum |
| ---: | ---: | ---: |
| 17 | $-1.033519123684$ | $1.4700\times10^{-3}$ |
| 101 | $-1.032090708093$ | $4.1606\times10^{-5}$ |
| 107 | $-1.032086172685$ | $3.7071\times10^{-5}$ |
| 109 | $-1.032084824736$ | $3.5723\times10^{-5}$ |
| 113 | $-1.032082340389$ | $3.3239\times10^{-5}$ |
| 257 | $-1.032055527623$ | $6.4258\times10^{-6}$ |
| 1025 | $-1.032049505825$ | $4.0396\times10^{-7}$ |

For a centered uniform midpoint grid, a geometric sum gives the spatial transfer exactly as $\sin(2kA)/[n\sin(2kA/n)]$ in place of $\operatorname{sinc}(2kA)$. Its ratio to the continuum transfer is $1/\operatorname{sinc}(2kA/n)=1+O(n^{-2})$, with a continuous interpretation at a common zero. The volume replay agrees with this discrete prediction within $2\times10^{-13}$ in all displayed cases. At 109 samples, the quarter-period control gives $+1.032084824736$, and the spatial, lag, and clock-phase nulls have absolute contrast below $2\times10^{-15}$. These controls distinguish a weak source from a detector that averages out a real local source. The grid comparison shows ordinary quadrature convergence at fixed physical geometry. Arithmetic rank and revival statements elsewhere in the paper instead concern discrete instrument designs with genuinely different congruence structure.

An independent check integrated the linearized congruence volume equation from the squared electric and magnetic fields, using 40-node Gauss–Legendre quadrature along the propagation axis and a DOP853 evolution in clock phase. Applying the three-volume difference to the evolved trajectories reproduced the continuum value, its sign reversal, and both aperture nulls within $3\times10^{-12}$ in the normalization of (5). The same check at $(kA,\Omega\delta,\Omega\tau)=(0.73,0.61,0.31)$ gave $-0.9772691686954$, away from the calibrated fractions of the wavelength and period.

The receipt also evaluates the exact determinant of the truncated metric at $\varepsilon=10^{-2},10^{-3},10^{-4},10^{-5}$. The corresponding residuals from its first variation are approximately $-1.05\times10^{-2}$, $-1.03\times10^{-3}$, $-1.03\times10^{-4}$, and $-1.03\times10^{-5}$ in normalized units. This is a check on extracting the linear read from proper volumes at finite numerical amplitude. The second-order metric would contribute at the same order as those normalized residuals.

The scope is a finite-volume, synchronized, ideal test-mass detector in local classical Einstein–Maxwell perturbation theory. The computation establishes a first-order proper-volume signal. A nonlinear continuation needs Maxwell propagation on the perturbed metric and the second-order detector response. An operational implementation would also supply a clock and ranging protocol, and a quantum detector would require an explicit treatment of state fluctuations, detector coupling, and its output channel. The volume calculation gives a continuum target against which those extensions can be measured.

## 6. The real-line continuum limit

Equation (1) gives an exact finite quantum evolution. To compare it with propagation on $\mathbb R$, fix $\hbar$ in canonically normalized position and momentum coordinates. For any odd $N$ take

$$
\Delta_N=\sqrt{2\pi\hbar/N},\quad q_j=\Delta_N(j-N/2),\quad
p_m=\Delta_N(m-N/2),\qquad j,m=0,\ldots,N-1 .
$$

The cell size shrinks as $N^{-1/2}$ in each coordinate. The box side $L_N=N\Delta_N=\sqrt{2\pi\hbar N}$ grows as $N^{1/2}$. The centers are at half-integer lattice offsets because $N$ is odd. This is decompactification at fixed quantum scale. It also applies along the subsequence $N=109^e$.

### 6.1 An exact phase alignment

The modular lens has diagonal entries $e^{2\pi i(2^{-1}\bmod N)j^2/N}=(-1)^j e^{i\pi j^2/N}$. Let $A_N=\operatorname{diag}((-1)^j)$ be the carrier and put $M_N^+=\operatorname{diag}(e^{iq_j^2/(2\hbar)})$, $M_N^-=(M_N^+)^\dagger$. The centered Fourier matrix is

$$
(F_{c,N})_{mj}=N^{-1/2}e^{-ip_mq_j/\hbar},\qquad
F_{c,N}=e^{-i\pi N/2} A_N\mathcal F_N A_N .
$$

Expanding the centered square also gives $\widehat L=e^{-i\pi N/4}M_N^+$. The scalar phases cancel in the lens-propagation product, so the exact alignment in the native register is

$$
A_NU_N A_N=F_{c,N}^{\dagger}M_N^-F_{c,N}M_N^+. \tag{6}
$$

Thus the physical input is sampled about index $N/2$ and given the carrier $(-1)^j$. The carrier centers its momentum around the same index. The real-line counterpart is $U_\infty=F_\hbar^\dagger M^- F_\hbar M^+$, where $F_\hbar$ has kernel $(2\pi\hbar)^{-1/2}e^{-ipq/\hbar}$ and $M^\pm$ multiply by $e^{\pm iq^2/(2\hbar)}$ in their respective variables. This is the metaplectic lens and propagation for the same $C$. [Torus quantization and Fresnel realization](https://doi.org/10.1016/0167-2789(80)90026-3)

### 6.2 Convergence and its time window

**Proposition.** Let $I_N:\mathbb C^N\to L^2(\mathbb R)$ put each amplitude over its centered cell as a constant divided by $\sqrt{\Delta_N}$ and set it to zero outside the box. For each fixed integer $t$,

$$
I_N A_N U_N^t A_N I_N^\dagger
\xrightarrow[N\to\infty,\ N\ {\rm odd}]{\text{strongly}}U_\infty^t. \tag{7}
$$

For a fixed Schwartz input, the sampled complex amplitudes agree faster than any inverse power of $N$ at fixed $t$ in exact arithmetic. Piecewise-constant reconstruction has $L^2$ error $O(N^{-1/2})$ on such an input.

*Proof.* For $f$ in the Schwartz class, let $(S_Nf)_j=\sqrt{\Delta_N}f(q_j)$. The two chirps commute exactly with sampling in their own coordinate. For the Fourier step extend the quadrature to the entire half-integer lattice. Poisson summation writes it as the continuum Fourier value plus translates $F_\hbar f(p+rL_N)$ with factors $(-1)^r$ for nonzero integers $r$. On the retained momentum box, these translated arguments have magnitude at least of order $L_N$. Schwartz decay bounds them by arbitrary inverse powers of $N$. Truncating the position samples to the $N$ retained cells also costs arbitrary inverse powers. Thus $\|F_{c,N}S_N f-S_N F_\hbar f\|_{\ell^2}=O_{f,M}(N^{-M})$ for each $M$, and the inverse transform satisfies the same estimate. Unitarity and the invariance of the Schwartz class under the chirps and Fourier transforms give the fixed-tick claim by composition. The cell-average input $I_N^\dagger f$ differs from $S_N f$ by $O(\Delta_N)$ in norm, and the cell reconstruction has the corresponding first-order error on a fixed smooth output. Both reconstructed finite operators and $U_\infty^t$ are uniformly bounded, so density extends convergence to every $L^2$ input.

The result controls probabilities for any fixed bounded quantum measurement effect on the reconstructed state. Operator-norm convergence would require controlling packets arbitrarily far outside the box at every $N$. For each finite $N$ the reconstruction has a kernel, so the norm distance from the unitary is at least one.

The sampled model also controls fixed-degree polynomial observables on Schwartz states. In the centered frame define $Q_N=\operatorname{diag}(q_j)$ and $P_N=F_{c,N}^\dagger\operatorname{diag}(p_m)F_{c,N}$. Multiplication by position intertwines exactly with sampling, and the Fourier estimate gives $P_NS_Nf-S_N(-i\hbar\partial_q)f=O_{f,M}(N^{-M})$ for every $M$. Both finite operators have norm $O(\sqrt N)$, so each additional factor in a fixed word costs only a polynomial power of $N$, which the Fourier estimate absorbs. The same argument absorbs the fixed-time evolution error. Riemann sums converge for the resulting inner products. This gives convergence of finite-mode position and momentum moments using the specified finite operators. The derivative of a piecewise-constant reconstruction would define a different read.

For a centered minimum-uncertainty Gaussian, the real-line covariance is $(\hbar/2)C^t(C^t)^{\mathsf T}$, so position and momentum widths grow on the scale $\lambda^t$, where $\lambda=\varphi^2$. The box grows on the scale $\sqrt N$. Define

$$
t_*(N)=\frac{\ln N}{2\ln\lambda}=\frac{\ln N}{4\ln\varphi}.
$$

For any fixed $0<\eta<1$ and $0\le t\le(1-\eta)t_*(N)$, the Gaussian truncation and alias errors in the sampled evolution are bounded by a polynomial in $N$ times $e^{-cN^\eta}$ for some $c>0$. To see this, the covariance of the Gaussian at any intermediate lens or Fourier step is obtained from $C^t$ by a fixed canonical matrix. Both marginal widths are at most a constant times $\lambda^t$, and their inverses are bounded by the same growth scale. The Gaussian tails in the position and momentum boxes and their translates then contribute $e^{-cN/\lambda^{2t}}$, with only polynomial normalization factors. The number of steps is $O(\ln N)$. Reconstruction additionally costs $O(N^{-\eta/2})$ from the first derivative, since $\Delta_N\lambda^t=O(N^{-\eta/2})$. For $t\ge(1+\eta)t_*(N)$ the continuum probability inside the position box tends to zero, because its width grows at least as $N^{(1+\eta)/2}$. This gives a lower bound tending to one on the $L^2$ error of any state reconstructed in that box. The transition scale depends on the packet and box convention through constant factors.

At $N=109^e$ the predicted logarithmic scale is $e\ln109/(4\ln\varphi)$, approximately $2.44e$ steps for the centered packet. The finite revival period $54\cdot109^{e-1}$ lives on a different time scale. Every nonzero power of the real canonical map stretches its unstable axis, so the real-line evolution has no nonzero projective period. A finite recurrence can coexist with convergence at fixed physical time.

### 6.3 Replay with phase and grid controls

The continuum replay ([source 6](#notebook-source-6)) uses the native modular lens and the exact Gaussian real-line Fourier transform. It compares the complex vectors, including their relative phases. With $\hbar=1$, the following errors refer to the sampled continuum vector and the carrier-aligned finite vector:

| Grid | Before the packet reaches the boundary | Near and beyond the boundary scale |
| ---: | --- | --- |
| $109$ | Step 1 error $1.20\times10^{-8}$ | Step 3 error $0.475$ |
| $109^2$ | Step 3 error $1.72\times10^{-14}$ | Step 5 error $0.255$ |
| $109^3$ | Step 5 error $6.09\times10^{-13}$ | Step 8 error $0.532$ |

The carrier identity agrees to $7.4\times10^{-16}$ across the tested grids. Omitting the carrier gives a one-step error near $\sqrt2$ on the same centered Gaussian. The 101, 107, and 113 controls give one-step errors $4.30\times10^{-8}$, $1.65\times10^{-8}$, and $6.35\times10^{-9}$ for the same physical packet, consistent with the expanding-box law. At $109^2$, an off-center superposition of two chirped Gaussians agrees after three steps to $9.07\times10^{-14}$ in complex norm. At $N=109$ the native 54-step return agrees with its starting state up to phase to $6.31\times10^{-15}$. The real-line vacuum return fidelity at the same tick is $\operatorname{sech}(54\ln\lambda)=5.37\times10^{-23}$. Replay receipt ([source 7](#notebook-source-7))

At $109^2$ and step three, the finite quadratic read gives $(\langle Q^2\rangle,\langle P^2\rangle,\langle(QP+PQ)/2\rangle)=(116.5,44.5,72)$ to the reported precision. These are the entries of the continuum covariance $\tfrac12 C^3(C^3)^{\mathsf T}$ at $\hbar=1$.

The continuum statement in (7) concerns a single quantum canonical pair. The [canonical clock theorem](../quantum-clock-maxwell-continuum.md#7-a-canonical-prediction-theorem) uses the tangent of this real golden map to predict its vacuum overlap and, with a specified pair gap, its induced inertia. The field stress observable below requires its own mode sums, smearing, and detector-channel convergence argument.

### 6.4 Fractional ticks on the same grid

Set $\gamma=2\ln\varphi$ and $B=(2C-3I)/\sqrt5$. Since $B^2=I$, the real logarithm of the golden matrix gives

$$
C(s)=\exp(s\log C)=\cosh(\gamma s)I+\sinh(\gamma s)B,\qquad
C(1/2)=\frac{C+I}{\sqrt5}.
$$

The real-line metaplectic lift $U(s)$ starts at the identity and obeys $U(s+t)=U(s)U(t)$. In the canonical eigenaxes its generator is $\gamma(\hat X\hat P+\hat P\hat X)/2$. The squeezed vacuum has squared overlap $\operatorname{sech}(\gamma s)$ with the initial vacuum, giving $2/\sqrt5$ at a half tick and $2/3$ at a full tick. [Canonical paths and their quantization](https://arxiv.org/abs/1501.03137) · [Golden overlap and inertia](../quantum-clock-maxwell-continuum.md#71-what-the-golden-map-predicts-exactly)

For a fractional tick $r\in[0,1]$, write $C(r)=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ and use

$$
C(r)=
\begin{pmatrix}1&0\\x&1\end{pmatrix}
\begin{pmatrix}1&b\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\z&1\end{pmatrix},\qquad
x=\frac{\sqrt5\tanh(\gamma r/2)-1}{2},\quad
z=\frac{\sqrt5\tanh(\gamma r/2)+1}{2},\quad
b=\frac{2\sinh(\gamma r)}{\sqrt5}.
$$

For $r>0$, $x=(d-1)/b$ and $z=(a-1)/b$. Multiplication gives the target matrix by $ad-bc=1$. The hyperbolic expressions extend to $r=0$, where the outer lenses cancel. Write $M_N(u)$ for multiplication by $\exp(iu q_j^2/(2\hbar))$ in position or $\exp(iu p_m^2/(2\hbar))$ in momentum, according to its place in the product. On the grids of Section 6 use the centered Fourier matrix $F_{c,N}$ to implement

$$
V_N(r)=M_N(x)F_{c,N}^{\dagger}M_N(-b)F_{c,N}M_N(z).
$$

At $r=0$ this is the identity. At $r=1$, $x=0$ and $b=z=1$, so $V_N(1)=\widetilde U_N$, where $\widetilde U_N=A_NU_NA_N$ is the centered native tick in (6). For real $s$, let $k=\lfloor s\rfloor$ and $r=s-k$. Then $W_N(s)=\widetilde U_N^kV_N(r)$ is a continuous family of unitaries through every integer tick, including negative ones, and $W_N(k)=\widetilde U_N^k$.

**Proposition.** For every $f\in L^2(\mathbb R)$ and finite $T$,

$$
\lim_{\substack{N\to\infty\\N\ {\rm odd}}}
\sup_{|s|\le T}\|I_N W_N(s) I_N^\dagger f-U(s)f\|_2=0.
$$

For a fixed Schwartz input, the cell reconstruction error is $O_{f,T}(N^{-1/2})$. To prove this, replace the Fourier matrices and sampled phases in $V_N(r)$ with their real-line counterparts. Their product is the continuous metaplectic lift of $C(r)$ starting at the identity. All chirp strengths range over compact intervals. Each chirp and Fourier transform maps the input into a bounded family in Schwartz seminorms, uniformly in $r$. The Poisson-summation estimate of Section 6.2 therefore applies uniformly to the sampled amplitudes for the fractional part. The integer part involves finitely many forward or adjoint operations for $|s|\le T$, each covered by that same estimate. The cell input and reconstruction cost $O_{f,T}(N^{-1/2})$. Unitarity and density give the stated result for all $L^2$ inputs. In particular the finite composition defect tends to zero strongly on fixed states. At finite $N$ the path passes exactly through the native ticks and fractional composition can have a measurable defect.

The fractional replay ([source 6](#notebook-source-6)) drives the same off-center two-packet state as Section 6.3 and compares its complex amplitudes with a direct Gaussian evaluation of the real-line kernel. It includes backward evolution, two-sided approaches to integer joins, and an overlap read from the initial vacuum. At $\hbar=1$, the error between two half ticks and a native full tick is $1.74\times10^{-6}$ at $109$ and $8.96\times10^{-16}$ at $109^2$. The interpolated endpoint agrees with the native tick within $8.0\times10^{-16}$ across the tested grids. The $113$ control gives a two-half-tick error of $1.12\times10^{-6}$ at the same physical scales. The vacuum gives $0.894427190999916$ at the half tick on both base-109 grids, consistent with $2/\sqrt5$. Fractional replay receipt ([source 8](#notebook-source-8))

## 7. The quantum Maxwell stress and its pointer

### 7.1 A field and a clock with fixed physical scales

Quantize the two referenced standing waves from Section 3 in the continuum free Maxwell field on a flat cubic torus of edge one electromagnetic wavelength. The axes are those of $k_1,k_2,\hat z$. Set $\hbar=c=k_0=1$, where $k_0$ is the physical standing wave number. The dimensionless torus has volume $V=(2\pi)^3$, mode vectors $n\in\mathbb Z^3\setminus\{0\}$, energies $\omega_n=|n|$, and two transverse polarizations. We take the sector with zero constant flux. The energy-density unit is $\hbar c k_0^4$. The limit removes a frequency cutoff at fixed torus, state calibration, and detector geometry.

We use the first-order proper-volume response from Section 4 as a calibration for an ideal stress read. The centered second volume difference is the local focusing average with triangular clock kernel $h_\delta(t)=(\delta-|t|)_+/\delta^2$. Keep the cube of half-width $A=\pi/4$ and lag $\delta=\pi/4$. Convolve the normalized cube weight with a periodized Gaussian of width $\beta=1/8$ and the triangular time weight with a real Gaussian of width $\sigma=1/2$. The first smooths the aperture edges. The second adds clock averaging and suppresses large pair energies. In coordinates centered on the detector and with the clock centered at zero,

$$
\widehat w(k)=e^{-\beta^2|k|^2/2}\prod_{j=1}^3\operatorname{sinc}(Ak_j),
\qquad
\widehat\chi(\xi)=e^{-\sigma^2\xi^2/2}\operatorname{sinc}^2(\delta\xi/2).
$$

The real-time Gaussian is an idealized averaging weight defined on the full line. The observable is the normal-ordered energy density smeared in space and time,

$$
\mathsf T=\int w(x)\chi(t)\,\tfrac12:\!(\mathbf E^2+\mathbf B^2)\!:(t,x)\,d^3x\,dt .
$$

Normal ordering fixes the calibration relative to this torus vacuum. Its fluctuations remain. Restoring units, multiplying by $8\pi G/c^2$ converts the energy-density read to the linear Ricci-focusing calibration of Section 4. The pointer defined below measures the completed smeared observable by a specified controlled gate. A chronological local matter–gravity interaction would require its own generator and switching calculation. [Spacetime-smeared stress fluctuations](https://arxiv.org/abs/1909.07295)

### 7.2 Mean, variance, and explicit cutoff tails

Use polarized mode index $i=(n_i,\lambda_i)$ and real unit polarization $\mathbf e_i$. Let

$$
b_i=\sqrt{\frac{\omega_i}{2V}}\bigl(\mathbf e_i,\hat n_i\times\mathbf e_i\bigr).
$$

In the six-vector $(\mathbf E,\mathbf B)$ expansion, the positive-frequency coefficient of $a_i$ is $b_i e^{i(n_i\cdot x-\omega_i t)}$. Expanding the normal-ordered square gives

$$
\mathsf T=d\Gamma(M)+\tfrac12(a^\dagger B a^\dagger+a\bar B a),
\quad
\begin{cases}
M_{ij}=(b_i\cdot b_j)\widehat w(n_i-n_j)\widehat\chi(\omega_i-\omega_j),\\
B_{ij}=(b_i\cdot b_j)\widehat w(n_i+n_j)\widehat\chi(\omega_i+\omega_j).
\end{cases} \tag{8}
$$

The centered filters are even. $M$ is the number-preserving block and $B$ is the symmetric pair block. For a coherent state with displacement $\alpha$, conjugate the read by the displacement so that the input is the vacuum. The resulting linear coefficient is $d=M\alpha+B\bar\alpha$ and the scalar term is $\mu=\operatorname{Re}(\alpha^\dagger d)$. The centered operator acting on vacuum has a one-particle part from $d$ and a two-particle part from $B/2$. They are orthogonal, hence

$$
\langle\mathsf T\rangle_\alpha=\mu,\qquad
\operatorname{Var}_\alpha(\mathsf T)=\underbrace{\tfrac12\|B\|_{\rm HS}^2}_{\text{vacuum}}
+\underbrace{\|d\|^2}_{\text{coherent addition}}. \tag{9}
$$

In the $+$ preparation, excite the two modes $\pm\hat x$ polarized along $\hat z$ with amplitudes $\pm i\sqrt{\bar n/2}$. In the $-$ preparation, excite $\pm\hat y$ with amplitudes $\sqrt{\bar n/2}$ each. The phases express the quarter-wavelength displacement of the detector center along the first axis. Both states have mean photon number $\bar n$. Their classical density scale in these units is $u_0=\bar n/V$. Equation (9) reproduces the standing-wave means exactly for every cutoff $K\ge1$:

$$
\mu_\pm=u_0(1\mp r),\qquad
r=\frac{16}{\pi^3}e^{-2(\beta^2+\sigma^2)}.
$$

The extra Gaussian filters act at twice the wave number and twice the frequency. At $\bar n=16$ this gives $r=0.3033551841$, means $0.04493572854$ and $0.08407040920$, and signed contrast $-0.03913468066$. A quarter-period clock shift exchanges the means. A quadrature clock gives equal means. For the unreferenced coherent pair $\alpha,-\alpha$, photon-number parity conjugates one state to the other and commutes with the full quadratic operator. Every spectral read of $\mathsf T$, including the pointer below, has the same statistics for that pair.

Let $P_K$ project onto $\omega\le K$ and compress both blocks in (8) to that subspace. Since the prepared modes are retained, $\mu_K=\mu$ and the finite linear term is $P_K d$. Both variance terms in (9) approach their limits monotonically. Their missing squared norms are also the squared state-vector error $\|(\mathsf T-\mathsf T_K)|\alpha\rangle\|^2$.

Here are explicit tail bounds. Define $S_a(K,s)=\sum_{\omega_n>K}\omega_n e^{-a(\omega_n-s)^2}$ with the sum over momentum vectors before polarization. Let $S_a^{\rm all}(0)=\sum_{n\ne0}\omega_n e^{-a\omega_n^2}$. Summing the squared polarization factor in the pair term gives $2(1+\hat n\cdot\hat m)^2$. Indeed the two momenta and transverse bases can be placed in one plane with a shared orthogonal axis, making the two diagonal polarization factors equal to $1+\hat n\cdot\hat m$ and the off-diagonal factors zero. Since $\omega_n+\omega_m\ge2$ and one excluded radius exceeds $K$, the missing pair variance obeys

$$
\tfrac12\|B-B_K\|_{\rm HS}^2
\le \frac{2e^{-2\sigma^2 K}}{V^2} S_{\sigma^2}(K,0)S_{\sigma^2}^{\rm all}(0).
$$

For the linear term, each occupied pump mode has unit frequency. Off the cutoff, $\lvert n\pm n_j\rvert\ge\omega_n-1$ and both sum- and difference-frequency filters are bounded by the Gaussian at $\omega_n-1$ times their sinc bound. Thus, for either of the two preparations,

$$
\|(1-P_K)d\|^2\le
\frac{16\bar n}{V^2}
\min\left(1,\left[\frac{2}{\delta(K-1)}\right]^4\right)
S_{\sigma^2+\beta^2}(K,1).
$$

At $K=1$ the minimum factor is read as one. For integer $K$ these sums can be bounded by shells $j\le\omega<j+1$, using at most $(2j+3)^3$ vectors, radial weight at most $j+1$, and the Gaussian at $j$. The all-mode sum starts at shell one. Beyond shell 40 the decreasing ratios of this envelope give a geometric bound on the remainder. At $K=12$ the omitted vacuum variance is at most $4.95\times10^{-15}$ and the omitted coherent contribution is at most $3.38\times10^{-14}$ for each preparation. The combined bound is $3.87\times10^{-14}$, separate from floating-point summation error.

### 7.3 A quantum detector channel with a cutoff limit

Use a qubit initialized to $|+\rangle$ and apply

$$
\mathcal U_K(g)=|0\rangle\langle0|\otimes I+
|1\rangle\langle1|\otimes e^{-ig\mathsf T_K}.
$$

The output qubit has $\langle X\rangle+i\langle Y\rangle=\langle e^{-ig\mathsf T_K}\rangle_\alpha$. At zero gain the derivative of its phase is $-\mu_K$ and $-\partial_g^2\ln|\langle e^{-ig\mathsf T_K}\rangle|$ is the variance. The action is on the field and pointer jointly, so convergence of the controlled unitaries also controls the retained field and any fixed reference. Each finite field branch is a quadratic quantum evolution and induces a canonical transformation of the retained mode quadratures. This is the same commutator-preserving structure as the one-pair bridge. Here the canonical generator comes from the smeared Maxwell stress blocks in (8), and the pair tail controls the cost of adding field modes. [Bosonic quadratic Hamiltonians](https://arxiv.org/abs/1608.03289)

**Proposition.** For the stated filters the operator (8) is essentially self-adjoint on finite-particle finite-mode vectors. The controlled unitaries converge strongly at each fixed $g$ as $K\to\infty$. Their output states converge in trace norm for each fixed joint input, including a reference. For inputs in the domain of $W^3$, where $W=1+d\Gamma(\omega)$, the vector error at fixed $g$ is $O_g(K^{-1})\|W^3\psi\|$.

*Proof.* Write $D=\operatorname{diag}(\omega_i)$. Schur summation in momentum differences gives bounded $MD^{-1}$ and $DMD^{-2}$. In each case the Gaussian in $n_i-n_j$ absorbs polynomial frequency ratios, since $D\ge1$ and $|\omega_i-\omega_j|\le|n_i-n_j|$. Also $0\le M\le C D$ as forms, either by the weighted mode integral or by Schur on $D^{-1/2}MD^{-1/2}$. On an $n$-particle sector the norm of $\sum_j M_j\psi_n$ is bounded by a constant times $\|d\Gamma(D)\psi_n\|$. The squared norm's diagonal terms use $MD^{-1}$ and its cross terms use the form bound on the two independent tensor legs. The pair terms are bounded by a constant times $(1+\mathsf N)$ in graph norm, using the Hilbert–Schmidt norm of $B$ and its standard $\sqrt{(n+1)(n+2)}$ creation factor. Here $\mathsf N$ is the particle number. The commutator form with $W$ is bounded by $CW$: the one-body block gains the factor $\omega_i-\omega_j$ and the pair block gains $\omega_i+\omega_j$. The former is controlled by the spatial Gaussian and the latter is still Hilbert–Schmidt. The Nelson commutator theorem now applies on the finite-mode finite-particle core for $W$. The same estimates hold for compressed blocks. The operators converge on that core by one-body column convergence and the Hilbert–Schmidt pair tail, giving strong resolvent convergence and strong convergence of the exponentials. Unitary conjugation then converges in trace norm on each fixed input by approximation by finite sums of pure states.

For the stated rate, $M-M_K=M(1-P_K)+(1-P_K)MP_K$ gives $\|(M-M_K)D^{-2}\|=O(K^{-1})$ from the two Schur bounds. Summing over particles costs at most $\sqrt n\|d\Gamma(D)^2\psi_n\|$ on the $n$-particle sector by Cauchy–Schwarz. Hence $\|(\mathsf T-\mathsf T_K)W^{-3}\|=O(K^{-1})$, including the faster pair tail. The commutators $[W^3,\mathsf T_K]W^{-3}$ are uniformly bounded. For a one-mode replacement with momentum difference $\ell$, the ratio of cubed total energies differs from one by at most $3|\ell|(1+|\ell|)^2/W_{\rm in}$. Multiplying by the kernel of $M_K$ and summing over particle slots works because $\sum_j\omega_j/W_{\rm in}\le1$. The corresponding row estimate uses $\omega_{\rm in}/\omega_{\rm out}$ and $W_{\rm out}/W_{\rm in}$, each bounded by $1+|\ell|$. The Gaussian controls both sums. For pair creation and annihilation the analogous bound uses the Hilbert–Schmidt norm of $(1+\omega_i+\omega_j)^3B_{ij}$ and the particle-number factor divided by $W_{\rm in}$. Grönwall applied first with a finite total-energy projection and then with that projection removed yields $\|W^3 e^{-ig\mathsf T_K}\psi\|\le e^{C|g|}\|W^3\psi\|$ uniformly in $K$. The Duhamel formula gives the rate. For the controlled operation the unaffected qubit branch is the identity. This argument controls specified energy-regular states and their pointers.

### 7.4 Numerical fluctuation and pointer results

The Maxwell pointer replay ([source 9](#notebook-source-9)) evaluates the variance sums through 14,304 polarized modes and evolves the cutoff qubit characteristic function separately. For the latter, after displacement to the vacuum, the Bargmann state is $\exp(\zeta+l^{\mathsf T}z+z^{\mathsf T}Zz/2)$ under the quadratic generator. The direct evolution is

$$
\begin{aligned}
i Z' &= B+MZ+ZM^{\mathsf T}+Z\bar B Z,\\
i l' &= d+Ml+Z\bar B l+Z\bar d,\\
i \zeta' &= \mu+\tfrac12\operatorname{tr}(\bar B Z)+\tfrac12 l^{\mathsf T}\bar B l+\bar d^{\mathsf T}l .
\end{aligned}
$$

The initial data vanish and the qubit reads $e^\zeta$. This integrates a finite-strength pointer response rather than substituting its first two moments. The implementation checks the vacuum pair sum against the explicitly polarized matrix norm and the pointer integrator against the exact one-mode coherent number and vacuum squeeze characteristic functions.

| Cutoff $K$ | Vacuum variance | Total $\operatorname{Var}_+$ | Total $\operatorname{Var}_-$ |
| ---: | ---: | ---: | ---: |
| 1 | $0.00002398329$ | $0.00019298025$ | $0.00083416972$ |
| 3 | $0.00017584936$ | $0.00394374609$ | $0.00710807654$ |
| 6 | $0.00017650215$ | $0.00448795734$ | $0.00767882953$ |
| 12 | $0.00017650215$ | $0.00448799263$ | $0.00767886510$ |

At the largest cutoff, the signed mean contrast divided by the rms fluctuation of two independent stress reads has magnitude $0.35479$. This is the stress signal-to-noise ratio before adding pointer projection noise. The actual qubit integrates the finite-strength response as well. At gain $g=1$, $\langle Y\rangle_+-\langle Y\rangle_-$ is $0.03872917949$ at $K=4$. Its first-order sign is opposite that of the stress contrast because the controlled gate is $e^{-ig\mathsf T_K}$. At $g=0.1$, $-2g^{-2}\ln|\langle e^{-ig\mathsf T_K}\rangle|$ gives $0.00445537$ and $0.00764716$, compared with the direct $K=4$ stress variances $0.00445563$ and $0.00764759$. The strong limit and the energy-regular rate are continuum statements, while these finite-gain numbers refer to the stated cutoff integrations. Full Maxwell pointer receipt ([source 10](#notebook-source-10))

The operator, its fluctuations, and its controlled read have a continuum ultraviolet limit on the fixed spatial torus. This extends the single-pair result of Section 6 to a specific quadratic quantum field observable. The chronological follow-up ([source 11](#notebook-source-11)) uses a differential tidal clock to fix a time-dependent coupling, then removes the vacuum contact phase and gives a joint continuum expansion through second order.

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · [Hidden Information in Quantum Transmission and Geometry · The golden-ratio transform in a quantum readout](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/quantum-information-and-geometry.md#the-golden-ratio-transform-in-a-quantum-readout)
- <a id="notebook-source-2"></a>Source 2 · [ln 109 and Logarithmic Geometry](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/ln109-and-logarithmic-geometry.md)
- <a id="notebook-source-3"></a>Source 3 · [Archive record for standing_wave_volume_gradiometer.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-84)
- <a id="notebook-source-4"></a>Source 4 · [Einstein–Maxwell detector calibration and finite-source quantum stress · A free-fall gradiometer on an exact Einstein–Maxwell solution](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/electrovac-detector-and-finite-source-variance.md#a-free-fall-gradiometer-on-an-exact-einsteinmaxwell-solution)
- <a id="notebook-source-5"></a>Source 5 · [Archive record for standing-wave-volume-gradiometer.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-48)
- <a id="notebook-source-6"></a>Source 6 · [Archive record for continuum_golden.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-24)
- <a id="notebook-source-7"></a>Source 7 · [Archive record for continuum-golden.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-41)
- <a id="notebook-source-8"></a>Source 8 · [Archive record for continuum-golden-fractional.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-40)
- <a id="notebook-source-9"></a>Source 9 · [Archive record for quantum_maxwell_focus.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-34)
- <a id="notebook-source-10"></a>Source 10 · [Archive record for quantum-maxwell-focus.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-47)
- <a id="notebook-source-11"></a>Source 11 · [A Chronological Maxwell Gradiometer and Its Vacuum Clock](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/chronological-maxwell-gradiometer.md)
