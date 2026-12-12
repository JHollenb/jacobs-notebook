---
title: "A Maxwell Clock at Finite Gain and with Reciprocal Backreaction"
subtitle: "The continuum scattering gate, conserved clock stress, and a moving detector"
author: "Jake Holl with Codex"
type: research-paper
status: draft
date: 2026-11-27
tags: [hidden-information, quantum-detectors, einstein-maxwell, backreaction, gradiometry, continuum]
---

# A Maxwell Clock at Finite Gain and with Reciprocal Backreaction

*A follow-up to A Chronological Maxwell Gradiometer and Its Vacuum Clock ([source 1](#notebook-source-1)).*

## Abstract

We show that the chronologically driven free Maxwell detector has a cutoff-independent joint field–pointer gate at a fixed nonzero switched lapse after matching its full vacuum phase. The proof uses a Hilbert–Schmidt change of canonical variables to remove the leading off-diagonal generator. It is sufficient for the original aperture at gain $0.1$. We also vary the differential clock action with respect to the metric and obtain a conserved support stress and its local linearized Einstein solution. Maxwell conformal invariance relates this metric to the earlier lapse. Promoting the clock's isotropic mass moment to an oscillator gives a reciprocal effective model with shifted inertia and stiffness. Finite-cutoff evolution with a Gaussian Maxwell field recovers a signed clock displacement and changes the outgoing field. The retarded vacuum force has a continuum limit at its first quantum-feedback order after calibrating the static stiffness.

## 1. Fixed-gain electromagnetic scattering

Keep the torus, spatial aperture $w$, clock weight $\chi$, and standing-wave states of the chronological model ([source 2](#notebook-source-2)). The clock gain is now a fixed nonzero number. Write $D=\operatorname{diag}(\omega_i)$ on the two-polarization one-photon space and use the spatial stress blocks $M^0,B^0$ from that model. In this centered aperture both are real, $M^0$ is positive, and $B^0$ is symmetric. Compress the two blocks to momenta $\omega\le K$ and extend the free diagonal to all modes. For $f(t)=g\chi(t)$, the doubled canonical generator in the Schrödinger picture is

$$
L_K(t)=
\begin{pmatrix}
A_K(t)& f(t)B_K^0\\
-f(t)B_K^0&-A_K(t)^{\mathsf T}
\end{pmatrix},\qquad
A_K(t)=D+f(t)M_K^0,\qquad \dot z=-iL_K z .
$$

The incoming and outgoing coordinates have free propagation removed. This is the classical canonical map implemented by the chronological quantum gate at each finite cutoff. Directly taking the cutoff away from an instantaneous pair Hamiltonian would have to account for $B^0$ itself, which need not be Hilbert–Schmidt.

**Proposition.** Put $m=\|M^0 D^{-1}\|$. If $2\|f\|_\infty m<1$, and $f,\dot f$ are integrable with $f$ continuously differentiable and decaying at both ends, the canonical scattering maps converge strongly along with their adjoints. Their off-diagonal blocks converge in Hilbert–Schmidt norm. Giving each quantum cutoff gate a positive real vacuum overlap then gives a strong Fock-space limit. The controlled detector channel converges in trace norm on each fixed joint input, including any fixed reference.

### 1.1 Removing the leading pair generator

The Gaussian aperture gives the Schur bounds $M^0D^{-1}$, $DM^0D^{-2}$, and $[D^j,M^0]D^{-j}$ bounded for $j=1,2$. The extra Maxwell cancellation is crucial for the pair block. If $\ell=n_i+n_j$, then

$$
2\omega_i\omega_j(1+\hat n_i\cdot\hat n_j)
=|\ell|^2-(\omega_i-\omega_j)^2\le|\ell|^2.
$$

The polarization matrix has singular values $1+\hat n_i\cdot\hat n_j$ before the mode normalization. It follows that $DB^0$ is bounded by Schur summation in the reflected momentum, because the ratio of the two frequencies is bounded by $1+|\ell|$ and $\widehat w(\ell)$ decays as a Gaussian. Therefore

$$
(X_0)_{ij}=\frac{B^0_{ij}}{\omega_i+\omega_j}
\quad\text{has}\quad
\|X_0\|_{\rm HS}^2\le\|DB^0\|^2\sum_i\omega_i^{-4}<\infty .
$$

Let $\mathscr L_D X=DX+XD^{\mathsf T}$ and $\mathscr L_M X=M^0X+X(M^0)^{\mathsf T}$. On Hilbert–Schmidt matrices $\|\mathscr L_M\mathscr L_D^{-1}\|\le2m$: multiplication of the divided kernel by one of its two frequencies has norm at most one. Taking the adjoint gives the same bound for $\mathscr L_D^{-1}\mathscr L_M$. At each cutoff solve the Sylvester equation

$$
A_K X_K+X_K A_K^{\mathsf T}=-f B_K^0
$$

by the Neumann inverse of $1+f\mathscr L_D^{-1}\mathscr L_{M_K}$. This gives a symmetric real $X_K$ with $\|X_K\|_{\rm HS}\le C|f|$ and $\|\dot X_K\|_{\rm HS}\le C|\dot f|$, uniformly in the cutoff. The seed and the compressed maps in this equation converge on Hilbert–Schmidt space, hence $X_K$ and $\dot X_K$ converge there.

Set $Q_K=\left(\begin{smallmatrix}0&X_K\\X_K&0\end{smallmatrix}\right)$ and denote by $L_{0,K}$ and $L_{B,K}$ the diagonal and pair parts of $L_K$. Then $[L_{0,K},Q_K]=-L_{B,K}$. In the new coordinates $z=e^{Q_K}y$, conjugation has the exact identity

$$
e^{-Q_K}L_K e^{Q_K}
=L_{0,K}+\int_0^1 s\,e^{-sQ_K}[L_{B,K},Q_K]e^{sQ_K}\,ds.
$$

The residual generator and the derivative of the change of coordinates are Hilbert–Schmidt, bounded by $C(f^2+|\dot f|)$. They converge in the time integral of that norm. This argument applies the commutator identity at finite $K$ and uses uniform bounds for the limit.

### 1.2 Convergence of the gate and its phase

The diagonal propagators converge strongly and with their adjoints. One way to check this is to use the uniform $D^2$ graph estimate from $[D^2,M_K^0]D^{-2}$ and Grönwall. The graph-weighted norm of $M_K^0-M_{K'}^0$ from $D^2$ to one-photon space tends to zero as the smaller cutoff grows, by the same Schur bounds and the energy of the excluded modes. Duhamel then gives convergence on that domain and density extends it to all states. In the free interaction picture the time tails cost only $\int|f|$ times the graph-bound constant. Put the Hilbert–Schmidt residual of the preceding paragraph in the interaction picture of these diagonal propagators. It converges in the integrated Hilbert–Schmidt norm, since bounded strong convergence with adjoints gives Hilbert–Schmidt convergence upon multiplication by a fixed Hilbert–Schmidt operator. The integral evolution, or its convergent Dyson series in that interaction picture, now gives the off-diagonal scattering convergence. The endpoint change of coordinates tends to the identity because $f$ decays.

Write the resulting scattering blocks as $(\alpha_K,\beta_K)$ in Bogoliubov notation. Shale's condition is satisfied by the limit. A unitary implementer is fixed by choosing its vacuum overlap real and positive. Its modulus obeys

$$
|\langle0|S_K|0\rangle|
=\det(1+\beta_K^\dagger\beta_K)^{-1/4}.
$$

The determinant converges by trace-norm convergence of $\beta_K^\dagger\beta_K$. The symmetric vacuum pair matrix formed from $\beta_K$ and the inverse diagonal block converges in Hilbert–Schmidt norm. Its operator norm stays bounded below one, by the symplectic identities and the uniform norm bound on the canonical propagators. The normalized squeezed vacuum thus converges in Fock norm. Acting on the resulting vacuum vectors by the intertwined Weyl displacements proves strong convergence on a dense span of coherent states and then on all Fock states. The joint controlled unitary has an identity reference branch. Strong convergence therefore gives fixed-input trace-norm convergence of its field and pointer output by finite-rank approximation, including fixed references. The matched phase calibrates the complete vacuum overlap at each cutoff. It leaves the vacuum loss of visibility in the detector. [Shale's implementability criterion](https://doi.org/10.1090/S0002-9947-1962-0137504-6) · [Bosonic quadratic Hamiltonians](https://arxiv.org/abs/1608.03289)

### 1.3 A nonzero-gain replay

For the smoothed-cube aperture, Schur summation gives

$$
m\le \frac{2}{V}\sum_{\ell}|\widehat w(\ell)|(1+|\ell|)^{1/2}
<3.925 .
$$

The sum is evaluated on the cube $|\ell_i|\le64$ with a separable Gaussian envelope outside. The clock weight is a normalized triangle convolved with a Gaussian, so $\|\chi\|_\infty\le1/(\sqrt{2\pi}\sigma)$. At $g=0.1$ the sufficient Neumann parameter is below $0.627$. The replay ([source 3](#notebook-source-3)) integrates the original chronological Gaussian equations at this same gain without expanding in $g$:

| Mode cutoff | Calibrated signed phase | Bare vacuum phase | Vacuum pair determinant minus one |
| ---: | ---: | ---: | ---: |
| 1 | $0.00391102$ | $2.8570\times10^{-7}$ | $4.7914\times10^{-7}$ |
| 2 | $0.00389845$ | $4.8536\times10^{-6}$ | $2.8056\times10^{-6}$ |
| 3 | $0.00387987$ | $1.7307\times10^{-5}$ | $3.4220\times10^{-6}$ |
| 4 | $0.00387714$ | $3.2024\times10^{-5}$ | $3.4204\times10^{-6}$ |

The last row has 512 polarized modes. The rows check fixed-gain chronological dynamics and the effect of calibrating the whole vacuum phase. The proposition gives the continuum gate independently of whether these particular finite rows have saturated its numerical value. Fixed-gain and support receipt ([source 4](#notebook-source-4))

## 2. A conserved stress and its reciprocal clock equation

The lapse profile can be traced to the clock's differential tidal action. Work to linear order in gravity about the flat reference and put $\mathcal G=8\pi G$ in the units of the previous detector. With $\gamma=\kappa q(t) w(x)$ for isotropic moment coordinate $q$, take $S_{\rm tid}=-\int \gamma R_{00}^{(1)}[h]\,d^4x$. Varying the metric gives the differential support stress

$$
T_{\rm clk}^{00}=\Delta\gamma,\qquad
T_{\rm clk}^{0i}=-\partial_i\dot\gamma,\qquad
T_{\rm clk}^{ij}=\delta^{ij}\ddot\gamma. \tag{1}
$$

It is conserved for every history $q$. The spatial integral of the density difference is zero. It is the multipole part of a clock referenced to a shared background support. The local linearized metric of this difference is

$$
h_{\rm clk}=-\mathcal G\gamma\,\operatorname{diag}(1,1,1,1),\qquad
R_{00}^{\rm clk}=\tfrac{\mathcal G}{2}(\Delta\gamma+3\ddot\gamma). \tag{2}
$$

The identities follow by integrating by parts in the differential tidal action or substituting in the linearized Einstein tensor. Equivalently $R_{00}^{(1)}=G_{00}^{(1)}+\operatorname{tr}_\eta G^{(1)}/2$, so the clock term acts as a local shift of the linearized metric. The replay checks all sixteen Einstein components and all four conservation components for an arbitrary scalar $\gamma$. The history is matched to the reference when the differential moment vanishes. [Ricci worldline couplings and metric redefinitions](https://arxiv.org/abs/hep-th/0409156)

The spatial scale in (2) is $1-\mathcal G\gamma$ at this order. Dividing the metric by that conformal factor gives a flat spatial metric with lapse $1+\mathcal G\gamma+O(G^2)$. The four-dimensional Maxwell action is conformally invariant. Thus this conserved support produces the same effective lapse as the prescribed model at the order for which the support metric was derived. The support metric itself includes the spatial perturbation.

Give $q$ an inertial coefficient $M$ and bare mechanical stiffness $M\Omega_d^2$ before gravity and quantum stiffness calibration. Let $F(t)$ be the applied drive. Set $I_0=\int w^2d^3x$, $I_1=\int|\nabla w|^2d^3x$, and $\lambda=\mathcal G\kappa$. Vary the oscillator before solving for the metric. In addition to the drive and free restoring force it sees $-\kappa\int w R_{00}d^3x$. Inserting (2) in its own force and the Maxwell source in the other force gives

$$
\begin{aligned}
M_{\rm eff}\ddot q+K_{\rm eff}q&=F(t)-\lambda\langle\mathsf T_w\rangle,\\
M_{\rm eff}&=M+\tfrac32\mathcal G\kappa^2 I_0,\qquad
K_{\rm eff}=M\Omega_d^2-\tfrac12\mathcal G\kappa^2 I_1 .
\end{aligned} \tag{3}
$$

On the field side the Hamiltonian is $H_0+\lambda q\mathsf T_w$. Thus variation of the same mutual term gives the Maxwell force on the clock and the reciprocal lapse on the field. This is a reduced weak-gravity model of the clock-dependent interaction. The clock coordinate is classical and the Maxwell field is Gaussian conditional on its trajectory. The free Maxwell self-field and the common support background are held at their reference calibration in this model.

## 3. The moving support and its vacuum force

For a finite cutoff let $v_{ij}=\tfrac12|(B^0)_{ij}|^2$ and $\Omega_{ij}=\omega_i+\omega_j$. Static perturbation theory shifts the vacuum energy by $-\lambda^2 q^2 J_K$ to its first nonzero order, where

$$
J_K=\sum_{i,j:\,\omega_i,\omega_j\le K}\frac{v_{ij}}{\Omega_{ij}}.
$$

The total geometric stiffness in (3) is kept fixed by using $K_{\rm bare}=K_{\rm eff}+2\lambda^2 J_K$. This is the force counterpart of the vacuum phase in the earlier chronological calculation. Its leading divergence has the same coefficient per unit $\int f^2dt$.

**Proposition.** For a smooth clock history with decaying past and integrable $q''$, the retarded vacuum force on the support, through order $\lambda^2$, converges uniformly in clock time after that static calibration.

*Proof.* The vacuum commutator from the preceding paper gives the linear response $\delta\langle\mathsf T_w(t)\rangle=-2\lambda\sum v_{ij}\int_0^\infty q(t-u)\sin(\Omega_{ij}u)du$. The static stiffness subtraction removes the local force proportional to $q(t)J_K$. Two integrations by parts give

$$
F^{\rm vac,ren}_K(t)
=-2\lambda^2\sum_{i,j:\,\omega_i,\omega_j\le K}
\frac{v_{ij}}{\Omega_{ij}^2}\int_0^\infty q''(t-u)\sin(\Omega_{ij}u)\,du. \tag{4}
$$

The sum of the absolute kernel weights is $\|X_0\|_{\rm HS}^2/2$. Its omitted tail is $O(K^{-1})$, since one excluded radius exceeds $K$ and the proof of the seed bound gives a constant times $\sum_{\omega_i>K}\omega_i^{-4}$. This controls the force uniformly by $\|q''\|_1$. On a finite clock interval and with prescribed smooth history, (3) and (4) form a second-kind Volterra equation for the acceleration. The kernel is bounded and continuous by absolute summability. Iteration of the Volterra equation gives a unique finite-interval solution and continuous dependence on the cutoff kernel. The response of a fixed finite-mode coherent pump has additional Gaussian spatial tails and no vacuum contact term. This yields the continuum support response at the stated feedback order.

For the reference history in Section 3.1, the cutoff-12 evaluations of (4) give $+2.28110\times10^{-5}$ at the center of the switch and $-1.02135\times10^{-5}$ one quarter of the optical period later. The cutoff-8 values are $+1.99683\times10^{-5}$ and $-9.68931\times10^{-6}$. These are finite-cutoff force values. The slower cutoff dependence is consistent with the inverse-cutoff bound on this retarded kernel.

### 3.1 Coevolution at finite mode cutoff

The replay ([source 3](#notebook-source-3)) also integrates the full Gaussian field evolution coupled to (3) at finite cutoff. For a decomposition $a(t)=\alpha(t)+U(t)a(0)+V(t)a^\dagger(0)$ of its displaced fluctuations, the vacuum part of the instantaneous stress is the sum of the number contraction with $VV^\dagger$ and the real pair contraction with $UV^{\mathsf T}$. The clock force consumes this stress together with that of $\alpha$. The coherent amplitude and the two Bogoliubov blocks consume the updated clock coordinate in $H_0+\lambda q\mathsf T_w$. At finite cutoff we use the static counterterm and choose the drive so a matched vacuum run follows $q_{\rm ref}(t)=0.1\chi(t)/\lambda$. Both illuminated preparations use that same drive. The drive is prescribed, and its work is tracked.

At $\mathcal G=0.08$, $\kappa=1$, $M=1$, and $\Omega_d=1.4$, the conserved metric source gives $M_{\rm eff}=1.02334755$ and $K_{\rm eff}=1.88629506$. With 64 polarized modes the live results are:

| Quantity | Result |
| --- | ---: |
| Maximum vacuum clock error against its target | $3.93\times10^{-10}$ |
| Signed clock contrast $q_+(0)-q_-(0)$ | $-0.00577054$ |
| Peak absolute signed clock contrast | $0.00596795$ |
| Outgoing coherent amplitude change from the frozen clock, plus and minus | $5.83\times10^{-5}$, $5.02\times10^{-5}$ |
| Largest residual in energy minus drive work across the three preparations | $1.79\times10^{-9}$ |

The energy check uses $d[\,p^2/(2M_{\rm eff})+K_{\rm bare}q^2/2+\langle H_0+\lambda q\mathsf T_w\rangle\,]/dt=F\dot q$. The canonical commutator is also checked after each run. The 12-mode calculation gives the same signed clock orientation and a center contrast $-0.00577030$. The direct moving-clock replay and the cutoff removal for (4) answer different questions. The first checks reciprocal dynamics at finite gain and cutoff. The second justifies removing the cutoff at the specified feedback order. Replay receipt ([source 4](#notebook-source-4))

The fixed-gain theorem concerns a prescribed lapse and a joint quantum scattering gate. The moving-clock simulation supplies a reciprocal semiclassical model and its linearized metric, while (4) supplies its renormalized first vacuum-feedback order. The [quantum-clock continuum follow-up](../quantum-clock-maxwell-continuum.md) quantizes the finite-travel support, calibrates its complete static vacuum energy, and removes the cutoff in the joint Hamiltonian.

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · [A Chronological Maxwell Gradiometer and Its Vacuum Clock](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/chronological-maxwell-gradiometer.md)
- <a id="notebook-source-2"></a>Source 2 · [A Chronological Maxwell Gradiometer and Its Vacuum Clock · 1. From a tidal clock to chronological evolution](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/chronological-maxwell-gradiometer.md#1-from-a-tidal-clock-to-chronological-evolution)
- <a id="notebook-source-3"></a>Source 3 · [Archive record for maxwell_clock_backreaction.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-29)
- <a id="notebook-source-4"></a>Source 4 · [Archive record for maxwell-clock-backreaction.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-45)
