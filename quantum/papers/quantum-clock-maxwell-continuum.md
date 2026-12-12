---
title: "A Renormalized Quantum Clock Coupled to the Continuum Maxwell Field"
subtitle: "Vacuum calibration, dressed clock motion, and the joint Hamiltonian limit"
author: "Jake Holl with Codex"
type: research-paper
status: draft
date: 2026-11-27
tags: [hidden-information, quantum-field-theory, einstein-maxwell, continuum, renormalization, backreaction]
---

# A Renormalized Quantum Clock Coupled to the Continuum Maxwell Field

*A follow-up to [A Maxwell Clock at Finite Gain and with Reciprocal Backreaction](support/maxwell-clock-finite-gain-and-backreaction.md).*

## Abstract

We quantize the clock coordinate of the reciprocal Maxwell detector and remove the Maxwell cutoff at finite coupling. The model retains the linearized gravitational interaction on a fixed spatial torus and gives the clock a finite travel interval. Static ground-energy calibration as a function of clock position produces a cutoff-independent joint Hamiltonian. A stiffness-only subtraction leaves a divergence: the cubic vacuum coefficient already grows at least logarithmically. The proof uses an instantaneous implementable Bogoliubov transformation and retains the connection induced by its position dependence in the clock kinetic energy. The cutoff Hamiltonians converge in norm resolvent, and their joint dynamics and fixed-input detector channels converge. A finite Galerkin replay of the reciprocal evolution gives a signed clock displacement and generates clock–field entanglement.

## 1. Quantize the moving support

Use the optical units of the preceding detector, so $\hbar=c=k_0=1$. On the torus of edge $2\pi$, $D=\operatorname{diag}(\omega_i)$ is the free Maxwell frequency matrix on the two-polarization one-photon space, with $\omega_i=|n_i|\ge1$ and the zero-flux sector understood. Keep the smooth spatial aperture $w$ of the [smeared stress calculation](support/golden-bridge-continuum-gradiometer.md#7-the-quantum-maxwell-stress-and-its-pointer). Write $M^0,B^0$ for its number and pair kernels before time smearing. They are real and symmetric at the centered aperture. The canonical clock coordinate $q$ is the differential isotropic mass moment from the previous model. Its conserved support source remains $T_{\rm clk}^{00}=\Delta(\kappa qw)$, $T_{\rm clk}^{0i}=-\partial_i\partial_t(\kappa qw)$ and $T_{\rm clk}^{ij}=\delta^{ij}\partial_t^2(\kappa qw)$ at the linearized order. The resulting reciprocal coupling to Maxwell is $f(q)=\lambda q$ with $\lambda=8\pi G\kappa$. [Conserved source and metric](support/maxwell-clock-finite-gain-and-backreaction.md#2-a-conserved-stress-and-its-reciprocal-clock-equation)

Take the clock Hilbert space to be $L^2(I)$ for $I=(-a,a)$ with Dirichlet conditions at its finite travel limits. Its measured potential $V_{\rm phys}(q)$ is bounded on that interval. The simulation below uses $a=0.75$, $\lambda=0.08$, and the inertial and restoring terms from the linearized support. At a Maxwell mode cutoff $K$, denote the compressed kernels by $M_K^0,B_K^0$ and extend the free fields outside the cutoff by free spectators. The field Hamiltonian at fixed clock position is

$$
H_{F,K}(q)=d\Gamma(A_K(q))+\tfrac12(a^\dagger B_K(q)a^\dagger+a B_K(q)a),\qquad
A_K=D+f(q)M_K^0,\qquad B_K=f(q)B_K^0 .
$$

Let $e_K(q)$ be its ground energy in the reference vacuum normal ordering. The joint Hamiltonian studied here is

$$
H_K=-\frac{1}{2M_{\rm eff}}\partial_q^2+V_{\rm phys}(q)+H_{F,K}(q)-e_K(q). \tag{1}
$$

The final term calibrates the total static potential to $V_{\rm phys}$ at every clock position. It is a local potential in $q$. A finite change in this calibration would specify a different physical clock potential. The term depends on the cutoff and on the aperture. The interval and the small-gain condition below keep the lapse positive throughout the allowed travel.

## 2. The vacuum needs more than a stiffness calibration

At fixed $q$, the finite-cutoff field ground energy has a useful exact description. If $X_K$ is the small real symmetric solution of

$$
A_KX_K+X_K A_K+B_K+X_K B_K X_K=0, \tag{2}
$$

then

$$
e_K(q)=\tfrac12\operatorname{Tr}(B_KX_K).
$$

Indeed the positive symplectic block after diagonalization is similar to $A_K+B_KX_K$, and the vacuum constant of the original normal-ordered quadratic is half the change in the trace from $A_K$. Both traces are taken in the finitely many interacting modes. [Quadratic Hamiltonian diagonalization](https://arxiv.org/abs/1608.03289)

Define $\mathscr L_A X=AX+XA^{\mathsf T}$ and $X_{0,K}=\mathscr L_D^{-1}B_K^0$. Expanding (2) in $f$ at fixed cutoff gives

$$
e_K(f)=-f^2 J_K+f^3 C_{3,K}+O_K(f^4),\qquad
J_K=\tfrac12\langle B_K^0,X_{0,K}\rangle_{\rm HS},\qquad
C_{3,K}=\tfrac12\langle X_{0,K},\mathscr L_{M_K^0}X_{0,K}\rangle_{\rm HS}.
$$

The aperture is strictly positive on the torus because of its periodic Gaussian convolution. With $w_{\min}=\inf w>0$, the positive normal block obeys $M^0\ge w_{\min}D$ in form sense. Thus $C_{3,K}\ge w_{\min}J_K$. The chronological contact calculation ([source 1](#notebook-source-1)) gives logarithmic growth of $J_K$. The cubic coefficient therefore diverges as well. A quadratic counterterm cannot absorb that odd function of clock position.

The failure also holds at a fixed positive $f$ in the range used below. Substituting (2) into the exact vacuum trace gives

$$
e_K(f)=-\tfrac12 f^2\langle B_K^0,\mathscr L_{A_K}^{-1}B_K^0\rangle_{\rm HS}
+O(1).
$$

The remainder is bounded uniformly in $K$: it is the pairing of $\mathscr L_{A_K}^{-1}B_K$ with $X_KB_KX_K$, both uniformly Hilbert–Schmidt by the bounds in Section 3. For positive $f$, $\mathscr L_{A_K}\ge(1+f w_{\min})\mathscr L_D$ on the retained matrices. Consequently $e_K(f)+f^2J_K$ grows at least as $f^3w_{\min}J_K/(1+fw_{\min})-O(1)$. The static calibration in (1) subtracts the complete ground-energy function and fixes both the logarithmic stiffness shift and its higher-order position dependence.

## 3. Dressed field and clock momentum

Let $f_*=\sup_I|f(q)|$, $m=\|M^0D^{-1}\|$, and $b=\|B^0\|$. The aperture gives $A_K\ge a_0 D$ for $a_0=1-f_*\|w\|_\infty>0$. We use the sufficient conditions

$$
2f_*m<1,\qquad \theta=\frac{f_*b}{2a_0}<\frac14 .
$$

As in the [fixed-gain scattering proof](support/maxwell-clock-finite-gain-and-backreaction.md#11-removing-the-leading-pair-generator), the Maxwell cancellation when momenta add nearly to zero makes $DB^0$ bounded. Dividing by $\omega_i+\omega_j$ therefore gives $X_0\in\mathfrak S_2$, since $\sum_i\omega_i^{-4}<\infty$. On Hilbert–Schmidt matrices, $\|\mathscr L_D^{-1}\mathscr L_{M_K^0}\|\le2m$. A Neumann inverse defines $\mathscr L_{A_K}^{-1}B_K$ as a uniformly Hilbert–Schmidt seed, and the seed and its $q$ derivative converge in that norm. For bounded inputs, the semigroup formula for the Sylvester inverse gives $\|\mathscr L_{A_K}^{-1}\|\le 1/(2a_0)$, also valid on Hilbert–Schmidt matrices.

Equation (2) is the fixed point

$$
X_K=-\mathscr L_{A_K}^{-1}B_K-\mathscr L_{A_K}^{-1}(X_K B_K X_K).
$$

On the operator-norm ball $\|X_K\|\le1/2$, the map sends the ball to itself and has Lipschitz constant at most $\theta$. On the same ball the difference estimate holds in Hilbert–Schmidt norm. Iteration from zero gives a unique small symmetric $X_K$. The fixed-point derivative is obtained by inverting its linearization, whose norm is also bounded by $\theta$. Compression convergence of the seed and the Sylvester maps, followed by the fixed-point bounds, gives uniform-in-$q$ Hilbert–Schmidt convergence of $X_K$ and $\partial_q X_K$.

Put $Y_K=(1-X_K^2)^{-1/2}$. The symplectic matrix

$$
\mathcal S_K=\begin{pmatrix}Y_K&X_KY_K\\X_KY_K&Y_K\end{pmatrix}
$$

reduces the field energy to two copies of a positive one-photon form $E_K(q)$. Its positive block acts as $Y_K^{-1}(A_K+B_KX_K)Y_K$. Let $U_K(q)$ be the squeeze implementer with real positive vacuum overlap, using $\operatorname{arctanh}X_K$ as its symmetric squeeze generator. It satisfies

$$
U_K^\dagger[H_{F,K}(q)-e_K(q)]U_K=d\Gamma(E_K(q)).
$$

The one-photon energy forms satisfy $cD\le E_K\le CD$ uniformly. To check this, the doubled classical Hamiltonian before dressing has blocks $A_K$ and $B_K$ and is comparable to $D\oplus D$ by positivity and smallness. The Sylvester integral gives a uniform bound on $D^{1/2}X_K$ through the integrable bound $C t^{-1/2}e^{-a_0t/2}$ for $D^{1/2}e^{-t A_K}$. Consequently $\mathcal S_K$ and its inverse are uniformly bounded in the corresponding energy norm. The same integral gives strong convergence of $D^{1/2}X_K$ and its adjoint. In detail, $A_K$ converges in strong resolvent on the free one-mode core. At positive time the $D$ graph bound for its semigroup follows from the small relative bound for $M_K^0$. Interpolation gives strong energy-norm convergence of $e^{-tA_K}$, and the adjoint estimate follows first on the energy domain and then by density. These bounds permit dominated convergence in the Sylvester integral. The bounded positive forms $D^{-1/2}E_KD^{-1/2}$ therefore converge strongly for each $q$.

The motion of the dressing has an effect on the quantum clock. In the dressed representation the derivative is

$$
\nabla_{q,K}=\partial_q+\mathcal A_K(q),\qquad
\mathcal A_K=U_K^\dagger\partial_q U_K .
$$

This connection is part of the clock kinetic energy. Differentiating the exponential of the squeeze gives the integral of the conjugates of its differentiated quadratic generator. Hilbert–Schmidt bounds on $\operatorname{arctanh}X_K$ and its derivative give uniform bounds for $\mathcal A_K(\mathsf N+1)^{-1}$, where $\mathsf N$ is field number. Under conjugation the pair coefficients stay Hilbert–Schmidt, the one-body coefficients are bounded, and the scalar contractions are traces of Hilbert–Schmidt products. Their convergence gives strong convergence of the connection and its action on each bounded-number subspace. The implementers themselves converge strongly with their adjoints. [Implementability and the static vacuum](https://doi.org/10.1090/S0002-9947-1962-0137504-6)

## 4. The joint continuum Hamiltonian

**Theorem.** With the stated cutoff, clock interval, aperture, and vacuum calibration, the Hamiltonians (1) converge in norm resolvent to a semibounded self-adjoint operator. Their joint dynamics converge strongly at fixed time, including under a bounded drive $-F(t)q$ on finite intervals. The fixed-input trace-norm limit of the corresponding detector channels holds with a fixed reference system.

*Proof.* Work first in the dressed Hilbert space. The cutoff forms are

$$
\mathfrak h_K[\phi]=\frac{\|\nabla_{q,K}\phi\|^2}{2M_{\rm eff}}+
\int_I\langle\phi(q),d\Gamma(E_K(q))\phi(q)\rangle\,dq
+\int_I V_{\rm phys}(q)\|\phi(q)\|^2\,dq. \tag{3}
$$

The limit form uses $U,E,\mathcal A$. Its first term is defined by the weak Dirichlet derivative of $U(q)\phi(q)$ and its second by the field energy norm. These closed nonnegative forms, after shifting the bounded potential by a constant, have a dense intersection.

For the lower limit, take $\phi_K\rightharpoonup\phi$ with bounded total form. Multiplication by the cutoff squeeze converges strongly with its adjoint, so $U_K\phi_K\rightharpoonup U\phi$ and the Dirichlet kinetic energy is lower semicontinuous. For the field energy, let $H_0=d\Gamma(D)$. The forms $(1+H_0)^{-1/2}d\Gamma(E_K)(1+H_0)^{-1/2}$ are uniformly bounded and converge strongly. This follows on each fixed particle sector by inserting the one-body form estimate on each tensor leg and then by density. Coercivity bounds $(1+H_0)^{1/2}\phi_K$. The strong convergence of the positive bounded square roots yields the field-energy lower limit.

For recovery, start with dressed vectors smooth in $q$ with finitely many particles and modes. The derivative connections and all terms in (3) converge on those vectors. They form a core of the limit form. Indeed take a smooth particle-number cutoff $\vartheta(\mathsf N/L)$. Its commutator with $\mathcal A$ shifts number by two only, because the number-preserving part commutes. On the affected number shells, the discrete change of $\vartheta$ is $O(L^{-1})$ and the pair operators grow as $O(L+1)$. The commutators are uniformly bounded and tend strongly to zero. The cutoff therefore approximates a form vector in its covariant derivative and field norm. At bounded particle number the connection is bounded, so the truncated vector has an ordinary Dirichlet weak derivative. One can now truncate the modes in the free-energy norm and approximate in $q$ by smooth compactly supported functions. This proves form-core recovery without requiring the interacting vacuum to have finite *bare* field energy. The two form convergence inequalities give strong resolvent convergence.

For the norm statement, form-bounded families are uniformly compact. Their field-energy bound controls the norm outside any finite free-energy band. Project to such a band with $P_E$. The weak derivative of $P_E\phi_K$ is bounded by the covariant derivative and $\|P_E\mathcal A_K\|\,\|\phi_K\|$. The latter operator norm is uniformly bounded at fixed band by the relative number bound and the anti-Hermiticity of the connection. The interval is finite, and Rellich compactness applies to the finitely many components of $P_E\phi_K$. Taking the band large proves collective compactness of the resolvents. Together with strong convergence and self-adjointness this gives norm-resolvent convergence. Returning to the original field representation preserves the result because the dressing converges strongly with its adjoint and the limiting resolvent is compact.

The spectral theorem gives the strong fixed-time unitary limit. A bounded drive has a convergent interaction-picture Dyson expansion on finite intervals and preserves strong convergence. Approximation of density matrices by finite sums of pure states then gives fixed-input trace-norm convergence, also after tensoring by an untouched reference. [Variational convergence of closed forms](https://doi.org/10.1006/jfan.1994.1093)

## 5. Numerical calibration and reciprocal quantum evolution

The replay ([source 2](#notebook-source-2)) uses the same aperture as the fixed-clock model. The chosen travel gives $f_*=0.06$. Summed Gaussian envelopes bound $m<3.925$ and $b<4.568$. For the latter bound, the two pointwise bounds on a pair matrix element give the Schur envelope $|\ell|\,|\widehat w(\ell)|/V$ after including the two polarizations. The resulting Neumann parameter is below $0.471$ and the Riccati parameter below $0.140$.

The program computes the exact static vacuum energy of each finite-mode field from the positive frequencies of $(A_K-B_K)^{1/2}(A_K+B_K)(A_K-B_K)^{1/2}$, then compares it with the Riccati trace on the first two cutoffs. At the positive travel endpoint the residual $e_K(f_*)+f_*^2J_K$ grows across the recorded cutoffs:

| Mode cutoff | Cubic coefficient $C_{3,K}$ | Static residual after the stiffness subtraction |
| ---: | ---: | ---: |
| 1 | $3.5448\times10^{-7}$ | $7.6530\times10^{-11}$ |
| 2 | $2.5548\times10^{-5}$ | $5.5068\times10^{-9}$ |
| 3 | $2.0156\times10^{-4}$ | $4.3329\times10^{-8}$ |
| 4 | $4.0162\times10^{-4}$ | $8.6315\times10^{-8}$ |

For the joint quantum replay the clock starts in the ground state of its calibrated potential with $M_{\rm eff}=8.02334755$ and stiffness $15.60629506$. The field is a normalized superposition of vacuum and a two-photon standing wave, with relative amplitude $0.6$. The two pumps retain the opposite signed aperture phases. Hamiltonian (1) evolves both degrees of freedom, with a Dirichlet clock difference grid and a finite even photon sector in the replay. Its static calibration uses the exact finite-mode energy before the numerical photon truncation.

At time $0.75$ the signed quantum clock mean $\langle q\rangle_+-\langle q\rangle_-$ is $6.34689\times10^{-6}$ on 25 interior clock points. Increasing the photon ceiling from two to four at the first mode cutoff changes that mean by $2.2\times10^{-14}$ in absolute value in this run. At 39 clock points it becomes $6.37990\times10^{-6}$. The zero-coupling orientation control is zero to numerical precision. Energy drift stays below $2.2\times10^{-13}$. The joint evolution creates clock–field entanglement, measured by the clock's reduced linear entropy. The 39-point, four-photon run gives values $2.06\times10^{-8}$ and $2.62\times10^{-8}$ in the two arms. These small entropy values are sensitive to the field cutoff: at 64 polarized modes with ceiling two, the corresponding values are $2.02\times10^{-7}$ and $2.38\times10^{-7}$. That control leaves the signed mean close to the smaller run while exposing slower convergence of the entanglement read. The Hamiltonian limit is proved above. The finite replay gives direct checks of reciprocal motion and entanglement within its stated discretizations. [Replay receipt](../../math/hidden-information/receipts/quantum-clock-continuum.json)

## 6. What static calibration leaves in a moving clock

The subtraction in (1) fixes the energy of the frozen-clock ground state at each $q$. It leaves the ground-state projector $P_\Omega(q)=|\Omega(q)\rangle\langle\Omega(q)|$ untouched. The projector tells us how distinguishable two nearby dressed clock configurations are in the field. Its gauge-invariant quantum metric is

$$
\mathsf g_{qq}(q)=\langle\partial_q\Omega(q)|(1-P_\Omega(q))|\partial_q\Omega(q)\rangle,\qquad
|\langle\Omega(q)|\Omega(q+\epsilon)\rangle|^2
=1-\mathsf g_{qq}(q)\epsilon^2+o(\epsilon^2).
$$

The $C^1$ Hilbert–Schmidt convergence of the squeeze in Section 3 makes $\partial_q\Omega$ a well-defined Fock-space vector. Rephasing $\Omega(q)$ does not change $\mathsf g_{qq}$. Under a new clock coordinate $s$, $\mathsf g_{ss}=\mathsf g_{qq}(dq/ds)^2$. The metric measures state distinguishability along the clock's configuration space. Spacetime curvature enters through the reciprocal coupling $\lambda$ derived from the support's stress and proper-time dynamics. [Quantum-state metric](https://doi.org/10.1007/BF02193559) · [Physical clock coupling](support/maxwell-clock-finite-gain-and-backreaction.md#2-a-conserved-stress-and-its-reciprocal-clock-equation)

### 6.1 A projected kinetic term

Restricting the exact kinetic quadratic form to $\psi(q)\Omega(q)$ separates the derivative into the component along $\Omega$ and its orthogonal complement. In the optical units of this paper the resulting vacuum-band Hamiltonian is

$$
H_{\rm band}
=\frac{(-i\partial_q-\mathcal B_q)^2}{2M_{\rm eff}}
+V_{\rm phys}(q)+\frac{\mathsf g_{qq}(q)}{2M_{\rm eff}},
\qquad
\mathcal B_q=i\langle\Omega|\partial_q\Omega\rangle.
$$

The last term is the Born–Huang potential. On the real ground-state branch of this model $\mathcal B_q=0$, and $\mathsf g_{qq}$ remains. The full Hamiltonian in Section 4 keeps the transitions out of the vacuum band as well. Those transitions matter for a moving clock and for the dispersive response below. The matrix connection $\mathcal A_K$ in (3) encodes a change of field basis. The overlap and the projected kinetic energy give phase-independent ways of reading its effect.

### 6.2 The same optical transitions set the vacuum inertia

At $q=0$ the reference field is the free vacuum. Write $\Omega_{ij}=\omega_i+\omega_j$ for pair energy, and $v_{ij}=|(B^0)_{ij}|^2/2$ for the vacuum-to-pair weights with the ordered indices used in the preceding papers. First-order differentiation of the field eigenstate gives the two-particle vector

$$
\partial_q|\Omega(0)\rangle
=-\frac{\lambda}{2}\sum_{ij}
\frac{(B^0)_{ij}}{\Omega_{ij}}a_i^\dagger a_j^\dagger|0\rangle .
$$

The calibrated static value, the vacuum overlap, and the slow retarded force use the same weights with different energy denominators:

$$
\begin{aligned}
e_K''(0)&=-2\lambda^2\sum_{i,j\le K}\frac{v_{ij}}{\Omega_{ij}},\\
\mathsf g_{qq}(0)&=\lambda^2\sum_{ij}\frac{v_{ij}}{\Omega_{ij}^2},\\
\delta M(0)&=2\lambda^2\sum_{ij}\frac{v_{ij}}{\Omega_{ij}^3}.
\end{aligned} \tag{4}
$$

The cutoff notation in the first line retains both mode energies up to $K$. That line grows logarithmically in magnitude. The last two lines are convergent. This separates the static counterterm from two quantum effects that survive the continuum limit.

To obtain the inertia, drive a small harmonic clock displacement $q_\nu e^{-i\nu t}$ about $q=0$ below the pair threshold $|\nu|<2$. In the retarded force of the preceding paper, $\int_0^\infty e^{i\nu u}\sin(\Omega u)du=\Omega/(\Omega^2-\nu^2)$ with the usual positive past-time damping removed below threshold. Subtract the $\nu=0$ static force. The remaining force is $+\nu^2\delta M(\nu)q_\nu$, with

$$
\delta M(\nu)=2\lambda^2\sum_{ij}\frac{v_{ij}}{\Omega_{ij}(\Omega_{ij}^2-\nu^2)} .
$$

In the low-frequency limit the force is $-\delta M(0)\ddot q$, so it increases the effective inertia of this clock coordinate. This is a retarded linear-response coefficient about the static vacuum. With static restoring coefficient $K_{\rm eff}$ the driven susceptibility has inverse $K_{\rm eff}-\nu^2[M_{\rm eff}+\delta M(\nu)]$ at this response order. Its frequency dependence measures the strictly positive difference $\delta M(\nu)-\delta M(0)$ for $0<|\nu|<2$ even if the constant inertia has already been calibrated at zero frequency. The Born–Huang term above is a scalar energy in a projected quantum Hamiltonian. The retarded coefficient is a response of the clock to motion. [Adiabatic response and induced inertia](https://arxiv.org/abs/1309.6354) · [Subtracted Maxwell force](support/maxwell-clock-finite-gain-and-backreaction.md#3-the-moving-support-and-its-vacuum-force)

The Maxwell cancellation again controls the cutoff. Since $DB^0$ is bounded, the excluded sum $\sum v_{ij}/\Omega_{ij}^r$ is at most a constant times $\sum_{\omega_i>K}\omega_i^{-r-2}$, by symmetry and the $\ell^2$ bound on each polarized row. For $r>1$ this is $O(K^{1-r})$ in three spatial dimensions. The metric tail is $O(K^{-1})$. The adiabatic inertia tail is $O(K^{-2})$. At fixed subthreshold $\nu$, the dispersive difference in inertia has tail $O(K^{-4})$, because its integrand has two additional inverse powers of energy. Spatially uniform weighting projects out all vacuum pair terms and gives zero for both geometric effects.

### 6.3 Two independent detector reads

In a Ramsey preparation whose two tags hold the clock at nearby $q$ values with their corresponding dressed field vacua present, the modulus of the field overlap multiplies the reduced clock coherence. The leading loss of visibility is $\mathsf g_{qq}\epsilon^2/2$. A separate drive of the calibrated clock determines the frequency dependence of $\delta M$. The overlap experiment reads which configuration the field can distinguish. The driven experiment reads how the field responds to motion. Static energy measurements alone leave both effects unresolved. [Relativistic clock interferometry](https://arxiv.org/abs/1105.4531)

The geometry replay ([source 3](#notebook-source-3)) sums the three energy weights and independently computes the ground-state overlap from the exact finite Gaussian widths. At mode cutoff $2$, a symmetric position step of $0.05$ gives a metric estimate $1.8660781855\times10^{-6}$, compared with $1.8660780926\times10^{-6}$ from (4). For the reference oscillator frequency $\nu_0=\sqrt{K_{\rm eff}/M_{\rm eff}}=1.3946721$,

| Maxwell cutoff | $\mathsf g_{qq}(0)$ | $\delta M(0)$ | $\delta M(\nu_0)-\delta M(0)$ |
| ---: | ---: | ---: | ---: |
| 4 | $8.57216\times10^{-6}$ | $4.12187\times10^{-6}$ | $8.67155\times10^{-7}$ |
| 8 | $2.44865\times10^{-5}$ | $7.50590\times10^{-6}$ | $9.57539\times10^{-7}$ |
| 12 | $3.41495\times10^{-5}$ | $8.70233\times10^{-6}$ | $9.67509\times10^{-7}$ |

These are finite-cutoff estimates. The slower change of the overlap metric and the smaller change of the frequency-dependent inertia are consistent with the different tail powers. [Quantum clock geometry receipt](../../math/hidden-information/receipts/quantum-clock-geometry.json)

## 7. A canonical prediction theorem

The metric and inertia in Section 6 can be read from the same canonical geometry used to quantize the golden map. The quantity needed is the tangent of a *family* of maps with respect to the physical clock coordinate. The metric uses this tangent alone, with the reference vacuum specified. Inertia additionally uses the field's excitation energies.

**Theorem (vacuum metric and response from a canonical family).** Let a smooth, centered, positive bosonic quadratic Hamiltonian have a gapped vacuum $\Omega(q)=U(q)|0\rangle$. Write $\mathbf c=(a,a^\dagger)^{\mathsf T}$ and $U^\dagger\mathbf c U=S(q)\mathbf c$, where $S(q)$ is its symplectic diagonalizing family. At the clock position of interest choose the reference modes to diagonalize the one-particle energies $\epsilon_i$. Let $Z$ be the creation block of $S^{-1}\partial_q S$, and $\Delta_{ij}=\epsilon_i+\epsilon_j$. In units $\hbar=1$,

$$
\begin{aligned}
\mathsf g_{qq}&=\tfrac12\|Z\|_{\rm HS}^2,\\
\delta M(z)&=\sum_{ij}\frac{\Delta_{ij}|Z_{ij}|^2}{\Delta_{ij}^2-z^2},
\qquad z=\nu+i0\quad\text{for the retarded read},\\
\mathsf g_{qq}&=\frac1\pi\int_0^\infty\delta M(i\xi)\,d\xi.
\end{aligned} \tag{5}
$$

The response is defined by subtracting the static force and dividing the linear force response by $\nu^2$. The same sum rule on real positive frequency reads $\mathsf g_{qq}=\pi^{-1}\int_0^\infty\operatorname{Im}\delta M(\nu+i0)d\nu$, in the spectral-measure sense. The formulas hold for the continuum Maxwell clock here, since its squeeze is differentiable in Hilbert–Schmidt norm and the one-particle gap stays positive. The spectral formulas for fidelity susceptibility and adiabatic inertia have precedents. The result here identifies their inputs directly from the canonical family used by these detectors. [Fidelity and response](https://arxiv.org/abs/quant-ph/0701077) · [Adiabatic inertia](https://arxiv.org/abs/1309.6354)

*Proof.* Set $G=U^\dagger\partial_q U$. Differentiating the intertwining equation gives $[\mathbf c,G]=(S^{-1}\partial_q S)\mathbf c$. Its creation block is symmetric because the tangent preserves the commutator. Normal ordering gives

$$
(1-|0\rangle\langle0|)G|0\rangle
=\tfrac12\sum_{ij} Z_{ij}a_i^\dagger a_j^\dagger|0\rangle .
$$

The vacuum pair contraction gives the first formula in (5). In real normalized quadratures the same metric is

$$
\mathsf g_{qq}=\tfrac1{16}\operatorname{Tr}\big[(\Sigma^{-1}\partial_q\Sigma)^2\big],
\qquad \Sigma=\tfrac12 S_{\mathbb R}S_{\mathbb R}^{\mathsf T}.
$$

Conjugating $\Sigma^{-1}\partial_q\Sigma$ to the reference frame leaves $S_{\mathbb R}^{-1}S_{\mathbb R}'+(S_{\mathbb R}^{-1}S_{\mathbb R}')^{\mathsf T}$. Its squared real trace is eight times $\|Z\|_{\rm HS}^2$. A position-dependent rotation of the reference modes adds a number-preserving tangent and rotates the pair block and spectrum together. It leaves the predictions invariant.

Differentiating the ground-state eigenvalue equation relates each force matrix element to its vacuum tangent amplitude by a factor $-\Delta_{ij}$. After the zero-frequency restoring response is subtracted, the retarded spectral response divided by $\nu^2$ gives the second line of (5). A scalar potential added to the field Hamiltonian contributes to the instantaneous force and cancels from this subtracted response. Each weight $|Z_{ij}|^2/2$ in the resulting positive pair measure contributes $2\Delta_{ij}/(\Delta_{ij}^2+\xi^2)$ to the imaginary-frequency read. Its integral is $\pi$. Summing the nonnegative terms proves the imaginary-frequency identity. Equivalently, the positive-frequency imaginary part of $\Delta/(\Delta^2-(\nu+i0)^2)$ is $(\pi/2)\delta(\nu-\Delta)$, giving the absorption form. A uniform gap and a finite Hilbert–Schmidt tangent suffice for both integrals.

If $Z=0$, the canonical motion changes the mode frame and produces no vacuum metric or vacuum inertia. If the spectrum is scaled by $c>0$ at fixed canonical family, $\mathsf g_{qq}$ is unchanged and $\delta M(0)$ is divided by $c$. The spectral scale is therefore an independent input to the inertia prediction. At finite cutoff the static curvature has the additional identity $e''-\langle H''\rangle=-\sum_{ij}\Delta_{ij}|Z_{ij}|^2$, which follows from the same differentiated eigenvalue equation. For the linear Maxwell perturbation at $q=0$, $Z_{ij}=-\lambda (B^0)_{ij}/\Omega_{ij}$, and these formulas reproduce (4), including the energy weight that makes the static channel diverge.

### 7.1 What the golden map predicts exactly

Use the continuous logarithmic interpolation $C^s=\exp(s\log C)$ of the real golden matrix. In its canonical eigenaxes it stretches by $e^{r(s)}$ and contracts by $e^{-r(s)}$, where $r(s)=2s\ln\varphi$. With an isotropic reference vacuum this gives

$$
|\langle\Omega(s)|\Omega(s+d)\rangle|^2=\operatorname{sech}(2d\ln\varphi),
\qquad
\mathsf g_{ss}=2\ln^2\varphi .
$$

In particular, one golden step gives squared overlap $2/3$, because $\varphi^2+\varphi^{-2}=3$. If the squeezed family is assigned a reference oscillator of frequency $\omega_0$ with unchanged excitation energies, the relevant pair gap is $2\omega_0$. Then $\delta M_s(0)=2\ln^2\varphi/\omega_0$. This is a prediction for the chosen continuous parameter $s$ and supplied energy scale. The finite base-109 clock supplies the arithmetic return times of its own quantization. [Golden squeeze and finite unitary](support/golden-bridge-continuum-gradiometer.md#11-the-classical-to-quantum-bridge)

The fractional golden evolution can also be sampled on the base-109 grids. A continuous three-shear path passes through the native integer ticks and converges strongly on bounded time intervals to the real squeeze. It predicts half-tick squared overlap $2/\sqrt5$. If a prescribed clock trajectory identifies $s=s(\tau)$ in proper time, the metric along it is $\mathsf g_{\tau\tau}=2\ln^2\varphi\,(ds/d\tau)^2$. The Maxwell clock obtains its own path $U(q)$ from the tidal coupling, with its generator $\mathcal A(q)=U(q)^\dagger\partial_q U(q)$ entering the kinetic term in (3). [Fractional ticks and convergence](support/golden-bridge-continuum-gradiometer.md#64-fractional-ticks-on-the-same-grid)

### 7.2 A check away from the free Maxwell vacuum

The canonical replay ([source 4](#notebook-source-4)) also evaluates the theorem at $q=0.5$ with 64 polarized Maxwell modes. Let $A,B$ be the real number and pair blocks there, and let $W$ be the positive position width satisfying $W(A-B)W=A+B$. Differentiating this equation gives a Sylvester solve in the energy basis. It determines the creation tangent from $-W^{-1/2}W'W^{-1/2}/2$ before the passive rotation to that basis. The finite Gaussian overlap is computed independently from the two ground-state widths.

The tangent predicts $\mathsf g_{qq}=1.8568212195\times10^{-6}$. The overlap with a symmetric step of $0.05$ gives $1.8568213116\times10^{-6}$. Integration of the imaginary-frequency inertia gives the same metric as the tangent to numerical precision. The zero-frequency inertia is $1.3459672312\times10^{-6}$. Doubling all Hamiltonian energies leaves the vacuum family and metric fixed, and halves the inertia. These controls distinguish what can be predicted from geometric maps alone and what comes from the physical spectrum. The reported numbers are at the stated finite cutoff, while (5) applies to the continuum family established in Sections 3 and 4. [Canonical prediction receipt](../../math/hidden-information/receipts/canonical-clock-predictions.json)

A classical calculation on the round Poincaré quotient gives an exact reference-field contrast for a phase invisible to the original stress tensor. [What the stress tensor recovers](../../math/maxwell-return-on-the-poincare-sphere.md#3-what-the-stress-tensor-recovers)

## 8. Scope of the limit

This is a joint quantum continuum theory for the fixed-volume Maxwell field and a finite-travel quantum clock with the stated weak-gravity interaction and static calibration. It resolves the cutoff at finite coupling within that model. The conserved metric relation is the linearized clock-dependent sector. Extending the same construction to nonlinear dynamical gravity would require specifying the interacting metric degrees of freedom, constraints, and their own renormalization.

The radiative follow-up quantizes the propagating linearized metric and identifies an exact direct null for the isotropic source. Adding a calibrated trace-free quadrupole yields a one-graviton response channel with its own cutoff bound and a closed Ramsey visibility prediction from the absorption spectrum. Radiative gravitons and the calibrated clock ([source 5](#notebook-source-5))

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · [A Chronological Maxwell Gradiometer and Its Vacuum Clock · 3. The vacuum logarithm and its subtraction](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/chronological-maxwell-gradiometer.md#3-the-vacuum-logarithm-and-its-subtraction)
- <a id="notebook-source-2"></a>Source 2 · [Archive record for quantum_clock_continuum.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-32)
- <a id="notebook-source-3"></a>Source 3 · [Archive record for quantum_clock_geometry.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-33)
- <a id="notebook-source-4"></a>Source 4 · [Archive record for canonical_clock_predictions.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-23)
- <a id="notebook-source-5"></a>Source 5 · [Radiative Gravitons in the Calibrated Quantum Clock](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/clock-radiative-gravitons.md)
