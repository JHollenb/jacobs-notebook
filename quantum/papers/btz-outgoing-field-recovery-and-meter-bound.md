# The qubit that leaves Bob’s meter

The local BTZ collar’s low meter receipt hides an outgoing quantum channel. Keeping the archived coupling and every participating meter mode, a compact outgoing-current read recovers roughly 81% of the Bell-encoded packets. The same read supplies a bound against every meter-only decoder on this preparation. A calibrated postprocessing of outgoing-current modes then reproduces the complete archived single-oscillator Bell instrument on its calibration panel. This calculation uses the archived loaded geometry and the specified local chiral optical model. Prior clock and causal collar calculation ([source 1](#notebook-source-1))

## Read the output after the collar

Keep the original affine packet, switch, derivative aperture, and two rails. Include the Neumann meter field and its auxiliary modes exactly in the regulated Gaussian propagation. Pull back both meter rows and outgoing optical rows through the same ordered symplectic kicks. A sign error in the second-order kick would violate the cross-commutators and can move signal between the two outputs. The calculation checks the commutators of the propagated rows and uses both particle-preserving and counter-rotating terms.

Use the radar coordinates \(Z=T+R\) of the chiral model. Successive observations of one ray move toward decreasing \(R\). Place the outgoing collector at \(R=-0.0081\), beyond the collar wall at \(R=-0.008\). A ray with label \(z\) is read at \(T=z+0.0081\), after its last possible interaction with the collar. The compact windows use labels within \([0.222,0.2715]\). On both loaded maps the corresponding wall-clock readings exist within the archived \(T=x(c)\) interval. The compact modes are ideal quantum observables of the outgoing current in the specified collar model. A physical transfer to an auxiliary collector memory is a separate interaction.

For each window use real test functions made from a compact smooth envelope multiplied by sine or cosine. The smeared current has quadrature coefficients \(\sqrt{p/(2\pi)}(-\operatorname{Im}\hat f(p),\operatorname{Re}\hat f(p))\), with \(\hat f(p)=\int f(z)e^{ipz}dz\). The continuum canonical pairing is

\[
\frac{[J(f),J(g)]}{i}=\frac12\int f(z)g'(z)\,dz .
\]

Fit two linear combinations to the input quadrature transfer and the pulled-back vacuum covariance. Normalize their pairing to one, and apply a common single-mode squeeze to remove vacuum anisotropy on the pilot. An additional family trades receipt for fidelity by penalizing vacuum creation in the collected mode. Freeze the real output smears and the squeezing on the nominal panel. The finite-grid commutator normalization uses the bracket on each grid and can be checked against the continuum expression. One-click projection on the collected modes gives the success Choi block and the erasure block. The simulated four-mirror read at 109 ticks \(14,41,68,95\) verifies the logic of recovering the complex Choi coherence from phase contrasts.

On the nominal 192-affine-mode, 33-meter-mode panel the best compact receiver gives receipt \(0.80662\), conditional Bell fidelity \(0.99761\), and flagged coherent information \(0.59073\) bits. The same receiver on the held-out \(0.04\) compactness gives receipt \(0.80662\) and coherent information \(0.59080\) bits without reapplying the fit. An independent construction uses only the meter pullbacks. The output field is the symplectic complement of their rows, so Euclidean projection of the two input packet axes into this complement, followed by canonical normalization, constructs an independent outgoing mode. Its nominal receipt is \(0.81103\), coherent information is \(0.59587\) bits, and its cross-commutator with the meter is below \(3\times10^{-16}\). The compact collector and this global check access different mode pairs. Replay program ([source 2](#notebook-source-2))

## Bound any decoder restricted to the meter

With the Bell reference \(A\), complete meter \(M\), and complete outgoing field \(E\), the regulated evolution gives a pure \(AME\) state. Thus \(I(A\rangle M)=-I(A\rangle E)\). Coherent information cannot increase under an operation on the conditioning system. For the compact field decoder \(\mathcal D\) and any meter decoder \(\mathcal R\),

\[
I(A\rangle\mathcal R(M))\le -I(A\rangle\mathcal D(E)).
\]

The bound applies to the specified Bell input, including arbitrary non-Gaussian meter decoding, all meter modes, ancillas, and retained failure flags. It permits conditional entanglement and addresses one input and one use. It gives no bound on regularized capacity over other inputs and codes.

A complementary-state fidelity bound also excludes matching the archived unconditional output. Let \(\lambda_j\) be the four **subnormalized** successful Bell eigenvalues of the decoded outgoing field and \(p=\sum_j\lambda_j\). Rail parity and rail exchange make this Choi success block Bell diagonal and make the normalized erasure branch maximally mixed on the reference. The optimal unconditional meter Bell overlap equals the maximal squared fidelity of its complementary state with \((I_A/2)\otimes\sigma_E\). Passing through the compact field decoder increases that fidelity. Twirling within the flags and maximizing over the comparison state’s success weight \(q\) bounds the optimum by

\[
\max_q\left[\frac{\sqrt q}{2}\sum_j\sqrt{\lambda_j}+\sqrt{(1-q)(1-p)}\right]^2
=1-p+\frac14\left(\sum_j\sqrt{\lambda_j}\right)^2 .
\]

The compact nominal field record gives an upper bound of \(0.42972\) on the unconditional meter Bell overlap. The original single-oscillator port gives \(0.70630\) when the erasure is replaced by a maximally mixed output. Applying the same replacement and Bell test to any candidate flagged meter channel gives a lower bound \(0.27658\) on its normalized Choi trace distance from the archived port. This excludes a missing meter decoder as the explanation for the mismatch in this collar. [Conditional entropy and recovery fidelity](https://arxiv.org/abs/0807.1338) · [Complementary-channel characterization of recovery](https://arxiv.org/abs/0907.5391)

## Match the success and erasure blocks at the outgoing port

The two rails and their readouts are identical. Independent rail parity makes the success block an X matrix in the rail basis. Rail exchange makes its two pairs of diagonal entries equal and both opposing coherences real, so the Bell basis diagonalizes it. Each Pauli on the received rail permutes the four subnormalized Bell weights. Classical randomization over the compact output modes and these Paulis forms convex mixtures of the corresponding instruments, with missing weight assigned to erasure. Matching the four Bell weights also matches the erasure block. A linear program minimizes the half trace norm of the combined instrument in this family.

On the nominal calibration panel this construction matches the archived \(60.86\%\) receipt, the conditional Bell read, and the entire flagged Choi instrument to floating-point precision. The same postprocessing gives Choi distances \(1.30\times10^{-4}\) after coarsening and \(5.71\times10^{-4}\) at the held-out compactness. Replacing 33 meter modes by 65 changes the matched distance by roughly \(10^{-12}\) at fixed incident bandwidth. This is an operational match at a second, downstream port. The meter and field maintain different observable algebras.

Raising the bandwidth from 1600 to 2400 changes the 1600-calibrated Choi match by about \(0.0282\). Keep the compact modes and their squeezes fixed throughout. Fit independent Pauli mixtures on bandwidths 2400 and 4800 and replay each mixture without further adjustment. The 2400 calibration misses by \(0.00167\) at bandwidth 6400. The 4800 calibration transfers as follows.

| Affine bandwidth | Frequency nodes | Meter modes | Compactness | Choi distance to archive using the 4800 calibration |
| ---: | ---: | ---: | ---: | ---: |
| 3200 | 384 | 49 | 0.02 | \(5.25\times10^{-5}\) |
| 4800 | 576 | 57 | 0.02 | \(2.22\times10^{-16}\) |
| 6400 | 768 | 65 | 0.02 | \(6.31\times10^{-6}\) |
| 6400 | 1536 | 65 | 0.02 | \(6.41\times10^{-6}\) |
| 4800 | 576 | 57 | 0.04 | \(5.41\times10^{-4}\) |

The best compact output on the finest momentum grid receives \(82.1241\%\), with \(0.62087\) bits of flagged coherent information. The fixed postprocessed instrument on that grid has \(60.8765\%\) receipt and \(0.99972926\) conditional Bell fidelity. These data test bandwidth removal, momentum-cell refinement, detector-mode refinement and a change of compactness. They measure the approach of the matched instrument on the tested grids. Complete Choi, calibration, covariance and mirror records ([source 3](#notebook-source-3))

## Take the optical continuum on the fixed geometry

The causal Neumann collar has a jointly unbounded meter index \(n\) and incident affine momentum \(p\). Let \(k_n=n\pi/(2l)\) for the collar half-length \(l\), and write \(B_c(q)=\operatorname{sinc}^6(a s(c)q/6)\) with the archived material half-width \(a=0.045\). The mixed coefficient for \(n\ge1\), up to phases of modulus one and bounded clock factors, is

\[
\sqrt{\frac{p}{\omega_n}}\,
\frac{i^n B_c(p+k_n)+(-i)^n B_c(p-k_n)}{\sqrt2}.
\]

Here \(\omega_n\ge v_m k_n\) and the actual gate has \(s(c)\ge s_{\min}>0\). Hence \(|B_c(q)|\le C(1+|q|)^{-6}\) uniformly on the gate. The ratio \(p/k_n\le 1+|p-k_n|/k_1\) and \(p+k_n\ge|p-k_n|\) bound this coefficient by \(C'(1+|p-k_n|)^{-11/2}\). The constant mode obeys the same bound centered at \(p=0\). The supremum over \(n\) of the integral in \(p\) and the supremum over \(p\) of the sum in \(n\) are both finite. Schur’s test makes the mixed coupling a uniformly bounded operator between \(\ell^2_n\) and \(L^2(\mathbb R_+,dp)\), even with simultaneous meter and field bandwidth removal.

The real interaction-picture generator consists of this operator, its adjoint and the canonical symplectic form. Compactly supported momentum vectors and finite meter vectors give strong continuity by dominated convergence, with uniform boundedness extending it to all vectors. The same estimate holds for sampled midpoint kernels embedded as constant functions on their momentum cells. For bounded cell width, moving a sampling point within its cell only changes the Schur majorant by a uniform factor. As the maximum momentum and meter index grow and both the momentum cells and time steps shrink, these generators and their adjoints converge strongly on dense test vectors. Duhamel and the uniform integral bound then give strong convergence of forwards and backwards propagation for each fixed quadrature. The compact current rows belong to \(L^2\) because their smooth compact smears have rapidly decaying Fourier transforms. The normalized incoming packet also converges in \(L^2\). The resulting finite-mode vacuum covariance and packet transfer converge, so the full success and erasure Choi blocks of each fixed compact read converge as well. A fixed convex mixture of these instruments inherits the limit.

### Recover the continuum Fock state

The complete optical scattering also has a Fock implementer for continuous time on this loaded collar. In the complex interaction-picture generator write \(A(c)\) for the number-preserving block and \(B(c)\) for the anomalous block. The mixed creation term has phase \(\theta_{np}(c)=px(c)+\omega_n(c-\mathrm{const})\), or its conjugate according to the block. It has \(|\theta'_{np}|=ps(c)+\omega_n\ge d(1+p+k_n)\) for some \(d>0\). The two sideband factors in the aperture lie in the amplitude and carry no additional oscillatory phases in \(c\). If a kernel in \(B\) is \(b_{np}(c)e^{i\theta_{np}(c)}\), set

\[
D_{np}(c)=\frac{b_{np}(c)e^{i\theta_{np}(c)}}{i\theta'_{np}(c)} .
\]

The denominator gives a factor \((1+k_n)^{-1}\) in the localized kernel bound. Differentiating the amplitude loses at most one power of spatial decay, since \(s'\) is bounded piecewise and \(|q\,\partial_q B_c(q)|\le C(1+|q|)^{-5}\). Differentiating the phase denominator introduces \(|\theta''_{np}|/|\theta'_{np}|\le C\). Consequently \(D\) and \(D'-B\) are Hilbert–Schmidt, with square sums dominated by

\[
C\sum_n(1+k_n)^{-2}\int_0^\infty(1+|p-k_n|)^{-9}\,dp .
\]

The derivative can be taken on each smooth cell of the spline. The boundary terms at its internal knots cancel because \(D\) is continuous. The strong operator derivative \(D'\) itself contains the bounded anomalous block.

Let \(\alpha,\beta\) be the normal and anomalous blocks of the symplectic evolution and let \(U_A\) solve the number-preserving evolution. Variation of constants gives \(\beta(t)=\int_0^t U_A(t,c) B(c)\overline{\alpha(c)}\,dc\). Replace \(B=D'-(D'-B)\) and integrate the first term by parts. The endpoint terms contain \(D\). The other terms contain \(D'-B\), \(A D\), or \(D\overline{\alpha'}\), multiplied by bounded propagators. These are all integrable in Hilbert–Schmidt norm. Thus \(\beta(t)\) is Hilbert–Schmidt. Shale’s criterion supplies a Fock-space implementer of the continuous symplectic evolution, up to an overall phase. With exact time integration the same argument gives Hilbert–Schmidt convergence of the regulated \(\beta\) blocks. The kernels \(D\) and \(D'-B\) converge in Hilbert–Schmidt norm by domination, and the bounded factors converge strongly together with their adjoints. The strong observable convergence above also applies to the midpoint replay. The stronger Hilbert–Schmidt argument uses the resolved continuous time phases. [Shale’s bosonic implementability theorem](https://doi.org/10.1090/S0002-9947-1962-0137504-6)

The continuum optical output is therefore a pure global reference–meter–field state for this prescribed geometry and material collar, and the complementary-state inequalities apply to its compact field channels. The numerical values come from the reported panels. The rate below applies to exact projected continuous-time generators. A numerical enclosure of the limiting Choi distance still needs constants and the time, cell, and apparatus errors. Remaining receiver and material matching ([source 4](#notebook-source-4))

## Bound the limiting Choi error from compact rows

For a quantitative estimate use the real interaction-picture generator \(G(t)\) on the field-and-meter phase space. Put \(W=1+p\) on the affine field and \(W=1+k_n\) on the Neumann meter, with the momenta in the same fixed units as the Schur estimate. For either direction of the mixed kernel, the weight ratio for \(W^s G(t)W^{-s}\) is at most \((1+|p-k_n|)^s\). The same estimate applies to the transpose generator for backward row propagation. The bound \((1+|p-k_n|)^{-11/2+s}\) is Schur summable for \(0\le s<9/2\), including the constant meter mode. Let \(A_s=\int \max(\|W^sG(t)W^{-s}\|,\|W^sG(t)^*W^{-s}\|)\,dt\), bounded above using those Schur constants. The exact evolution of either type satisfies \(\|W^s v(t)\|\le e^{A_s}\|W^s v(0)\|\). Weighted bounded evolution on a dense core and uniqueness of the ordinary bounded evolution give this estimate on the full weighted space.

For the projection \(P_L\) keeping both field and meter frequencies below the declared cutoffs, let \(L\) be a lower bound for all omitted frequencies. The exact projected trajectory with generator \(P_LG P_L\), lifted by zero, differs from the physical row by at most

$$
\|v-v_L\|\ \le\ (1+L)^{-s}e^{A_s+A_0}\|W^s v(0)\| .
$$

Indeed the exact tail is bounded by \((1+L)^{-s}e^{A_s}\|W^s v(0)\|\) throughout the step. In the retained evolution it acts as the forcing \(P_L G(1-P_L)v\). Duhamel bounds the forced part by the same factor times \(e^{A_0}-1\). Add the tail at the endpoint to get the displayed estimate. The dual-weighted residual method used in JT gives a possible sharper estimate on the actual saved backward rows. This polynomial estimate uses an exact projected generator and exact integration in time. A cell interpolation defect and a time-step defect can be added by the same Duhamel argument on the fixed, normalized collector. JT signed residual and native control ([source 5](#notebook-source-5))

The conversion from row error to Choi error can be made explicit. For each complex displacement \(\alpha\in\mathbb C^2\) on the two collector modes, let \(z(\alpha)\) and \(\tilde z(\alpha)\) be the real-linear pulled-back displacements of the two channels, expressed in one-particle Hilbert norm. Suppose \(\|z(\alpha)-\tilde z(\alpha)\|\le d|\alpha|\) for a common input packet code. The characteristic function of an input one-photon matrix unit has the form \((\delta_{ij}-\bar z_i z_j)e^{-\|z\|^2/2}\), up to the order of the slot labels. Its derivative norm is bounded by

$$
\sup_{r\ge0}(3r+r^3)e^{-r^2/2}
\ \le\ 3e^{-1/2}+3\sqrt3 e^{-3/2}<3 .
$$

Each output success matrix unit has characteristic function bounded by \((1+|\alpha|^2)e^{-|\alpha|^2/2}\). Weyl inversion therefore bounds its unnormalized channel-entry error by

$$
3d\,\pi^{-2}\int_{\mathbb C^2}|\alpha|(1+|\alpha|^2)e^{-|\alpha|^2/2}\,d^4\alpha
=54\sqrt{2\pi}\,d.
$$

The normalized Bell input adds a factor \(1/2\) per entry in the \(4\times4\) success block. The Frobenius-to-trace conversion costs a factor at most two after summing the 16 entries. Trace preservation fixes the erasure block as the missing reference marginal, so its trace-norm difference is bounded by the trace-norm difference of the success blocks. The complete flagged Choi distance \(D=\frac12\|J-\tilde J\|_1\) obeys

$$
D\le \min(1,216\sqrt{2\pi}\,d).
$$

A fixed convex mixture uses the weighted sum of the bounds. If the approximation also changes the normalized input packet, add the trace distance of the two prepared Bell states using contractivity. This supplies a quantitative convergence modulus for the fixed-geometry optical output of the exact Galerkin approximation. It applies to the same success projector and to erasure-inclusive rates.

The frozen 4800-bandwidth calibration on the 1536-node held-out grid gives \(I_c=0.2150788772\) bits. For a reference qubit, the conditional-entropy continuity charge is \(2D+(1+D)h_2(D/(1+D))\). A total normalized Choi error below \(0.02439\) suffices to transfer positive coherent information to the optical limit for this collector. The budget receipt gives the threshold before rounding. Its last field remains empty until the weighted and numerical residuals have been enclosed. [Conditional-entropy continuity](https://arxiv.org/abs/1507.07775) · Budget calculation ([source 6](#notebook-source-6)) · Frozen-port budget ([source 7](#notebook-source-7))

## Sharp coherent-information radius from the archived Bell weights

For one successful qubit output and one orthogonal erasure flag, write the Bell-diagonal Choi probabilities as \(\lambda=(a_0,a_1,a_2,a_3,e)\), with \(p=\sum_i a_i=1-e\) and the erasure block \(eI_A/2\). The Bell-input coherent information is

$$
f(a)=2p-1+\sum_{i=0}^3 a_i\log_2(a_i/p).
$$

This is convex as a negative entropy perspective plus a linear term. The reduction still gives a guarantee if the channel perturbation breaks the Bell symmetry. Average over correlated Pauli conjugations on reference and output, acting trivially on the erasure output. This leaves the archive fixed, contracts trace distance, and can only lower coherent information by concavity of conditional entropy. It yields Bell-diagonal success and a scalar erasure block. Choi trace distance after this averaging is the total variation distance of the five probabilities. BTZ common-order Bell decomposition ([source 8](#notebook-source-8)) · [Correlated Pauli average](https://doi.org/10.1103/PhysRevApplied.20.064040)

For both archived ports in the replay, let \(\delta_*\) be the positive root at which \(f\) vanishes after moving mass \(\delta_*\) from \(a_0\) to the other three Bell weights and equalizing those three. Receipt \(p\) stays fixed. At this candidate the new smaller weights are all at least their original values. The derivatives of \(f\) at the candidate are \(g_0>0\) on the largest Bell weight, \(g_s<0\) on the other three, and 0 on erasure, with \(g_i=2+\log_2(a_i/p)\) evaluated at the candidate. For any five probabilities at total variation distance \(D\) from the archive, the gradient pairing of their change from the archive is at least \(-D(g_0-g_s)\). At the zero-rate candidate the pairing is exactly \(-\delta_*(g_0-g_s)\). The supporting hyperplane of the convex \(f\) then gives

$$
I_c\ \ge\ (g_0-g_s)(\delta_*-D).
$$

The zero-rate candidate is itself a trace-preserving flagged Pauli channel at that distance, so \(\delta_*\) is the sharp distance to nonpositive coherent information on this Bell input and output interface. The radius is \(0.0294089816\) for the frozen 4800 calibration, with supporting slope \(5.8766118\) bits per unit distance. The distinct compact field receiver on the finest grid gives \(0.1085289085\), for the positive-rate question on that different read. The latter radius does not certify a match to the archived oscillator instrument. The actual continuum Choi distance still needs its own error bound in both cases. Replay code ([source 9](#notebook-source-9)) · Bell weights and sharp radii ([source 10](#notebook-source-10))

## A direct two-observable bound for the limiting rate

Let $p$ be total receipt and let $a$ be the unnormalized overlap of the successful Choi block with the archive's chosen Bell vector $\Phi$. The observer $(p,a)$ suffices for a sharp worst-case bound on Bell-input coherent information:

$$
I_c\ge 2p-1-p\left[h_2(a/p)+(1-a/p)\log_2 3\right]
$$

for $p>0$, with value $-1$ at $p=0$. Correlated Pauli averaging preserves both reads and lowers coherent information. On the resulting Bell simplex the maximum conditional entropy at fixed $a/p$ occurs when the other three weights are equal. The flagged Pauli channel with those weights attains the bound. The coefficient test below follows by using the relative entropy between these conditional weights and the fixed reference distribution $(19/20,1/60,1/60,1/60)$. With $g_0=2+\log_2(19/20)$, $g_s=2+\log_2(1/60)$ and $\Delta=g_0-g_s$,

$$
I_c\ \ge\ -1+g_0a+g_s(p-a),\qquad
S=\Delta|\Phi\rangle\langle\Phi|+g_s I_{\rm success}.
$$

This follows directly from the entropy formula above and the nonnegativity of relative entropy. Extend $S$ by zero on the erasure block. It is the signed observable for the rate: the two contributions can be evaluated together using Weyl inversion on the same pulled-back rows. Positive coherent information on this input gives a positive achievable rate for independent channel uses. [Channel twirling and coherent information](https://arxiv.org/abs/1106.2337) · [Quantum coding theorem](https://arxiv.org/abs/quant-ph/0304127)

**Direct row estimate.** Write $M(z)=e^{-\|z\|^2/2}(I-u u^\dagger)$ on the two input rail labels, where $u$ is the two-component projection of the full pulled-back displacement $z$ onto the input code modes. Complex conjugation can transpose $M$ according to the matrix-unit convention. Along any unit real variation, the derivative of the outer product has norm at most $2\|z\|$. The derivative of the Gaussian contributes at most $(1+\|z\|^2)\|z\|e^{-\|z\|^2/2}$. Thus $\|M(z)-M(\tilde z)\|_\infty\le3\|z-\tilde z\|$ from the same scalar maximum used in the entrywise estimate. On the output, after removing the factor $e^{-r^2/2}$ for $r=|\alpha|$, the compressed Weyl operator has eigenvalues $1,1-r^2$. Contracting $S$ over that output gives a Hermitian input weight with eigenvalues $c+d_1 r^2,c+d_2 r^2$, where

$$
c=\Delta/2+2g_s,\qquad d_1=-g_s,\qquad d_2=-g_s-\Delta/2.
$$

The Bell projector produces one half of the transposed output matrix and the identity produces its trace. A different Bell convention conjugates the first term and leaves the eigenvalue estimate intact. Use trace norm for this input weight, operator norm for the row perturbation, and the normalized Bell input factor $1/2$. Weyl inversion in four real dimensions yields

$$
|\delta\langle S\rangle|\le 3d\int_0^\infty r^4 e^{-r^2/2}
             \bigl(|c+d_1r^2|+|c+d_2r^2|\bigr)\,dr
\le K d,
\quad
K=\frac{9\sqrt{2\pi}}2\sum_{j=1}^2\sqrt{(c+5d_j)^2+10d_j^2}.
$$

The last inequality uses the second moment under density proportional to $r^4e^{-r^2/2}$, for which $r^2$ has mean five and variance ten. Thus $K<252$. On the frozen 4800 calibration, $-1+\langle S\rangle>0.1715$ bits. The same positive-rate claim therefore follows from **$d<6.80\times10^{-4}$** with the common preparation and no other charges. This is over twelve times the $5.43\times10^{-5}$ row target obtained by first bounding full Choi distance. On the distinct compact field receiver the margin exceeds $0.5710$ bits and $d<2.26\times10^{-3}$ suffices under the same hypotheses. The bound applies to a frozen mixture by linearity, using its weighted row budget. For a changed input preparation of trace distance $D_{\rm prep}$, include $\Delta D_{\rm prep}$, the spectral-spread estimate of $S$, in addition to $Kd$ and other receiver errors. The actual continuum row residual has yet to be enclosed. A quantitative full Choi match still uses the full-channel budget. Consolidated numerical replay ([source 11](#notebook-source-11)) · Signed-observable replay data ([source 12](#notebook-source-12))

## Remove the field momentum mesh by compact support

Keep the coupling, clock path, collector and choice of meter and time evolution fixed. On the frozen compactness-\(0.02\) path the real field smears occupy \(I=[0.217,0.272]\), of width \(T=0.055\). Each aperture factor is the Fourier transform of a sixfold convolution of interval densities, shifted to \(x(c)\), with total halfwidth \(0.045\,s(c)\). Sidebands modulate this real smear without extending its support. The saved clock uses a cubic Hermite spline. Exact rational Bézier envelopes on its active segments verify the support containment, including the four collector windows. The same interval contains the center of the affine source packet. Support verification ([source 13](#notebook-source-13)) · Frozen loaded path ([source 14](#notebook-source-14))

For momentum mesh \(h\), sample \(p_j=(j+1/2)h\), \(j\ge0\), retaining **all** these modes temporarily. Let \(L=2\pi/h>T\). For real smears \(F,G\) supported in \(I\), the symplectic pairing on this infinite field lattice is exactly the continuum pairing. Indeed, the odd-momentum full-line extension of its integrand is \(p\overline{\widehat F(p)}\widehat G(p)\). Its Fourier transform is a derivative of the correlation of \(F,G\), supported in \(I-I\). The nonzero Poisson images at \(mL\) therefore vanish, including for half-integer sampling with factor \((-1)^m\). The identity holds for the smooth smears and the spline aperture by density in the current norm. The Heisenberg evolution of a linear meter or field read uses only these commutators and the common meter symplectic form. At every time it has the same meter coefficients and a dressed field smear still supported in \(I\). This follows either from the series of symplectic kicks or from the linear Heisenberg equations. It applies to any fixed finite meter space and to the continuous or stepped time evolution at that meter regulator. This removes the affine momentum **spacing** from the retarded dynamics.

The vacuum Gram has a separate mesh dependence. Write \(Q(F)=\int_0^\infty p|\widehat F(p)|^2\,dp/(2\pi)\) and let \(Q_h\) be its midpoint sum. Away from zero the Fourier transform of \(|p|\) yields the kernel \(-1/z^2\) in the positive-real-frequency integral. The nonzero images again carry \((-1)^m\). At a separation \(z\in I-I\), the paired image magnitudes \((mL+z)^{-2}+(mL-z)^{-2}\) decrease with \(m\). The alternating sum is bounded in absolute value by \(2/(L-T)^2\). To control any dressed smear, Parseval and \(|\widehat F(p)|^2\le T\|F\|_2^2\) show that at least half the positive-frequency \(L^2\) mass lies above \(\pi/(2T)\). Hence \(Q(F)\ge \pi\|F\|_2^2/(8T)\) and \(\|F\|_1\le\sqrt{8/\pi}\,T\sqrt{Q(F)}\). Therefore

$$
|Q_h(F)-Q(F)|\le\eta Q(F),\qquad
\eta=\frac{8T^2}{\pi^2(L-T)^2}.
$$

The same relative inequality holds for the full squared displacement, since it has the additional common meter term. The image argument can be justified first with exponential damping in \(p\), and the nonzero-image estimates permit its removal.

The affine source in one rail is \(N p^{7/2}e^{-ap}e^{ipz_0}\), with \(a=4/419\), \(z_0=0.24\) and \(N=(2a)^4/\sqrt{7!}\). A field-current overlap with this packet is proportional to the positive-frequency transform of \(p^4e^{-ap}\), namely \(24(a-iz)^{-5}\). All nonzero images in that overlap cost at most \(24N\|F\|_1(2\zeta(5))/( \sqrt{2\pi}(L-T)^5)\). Since the packet norm uses \(p^7e^{-2ap}\), its midpoint squared-norm defect is bounded by \(2\zeta(8)(2a/L)^8\). Normalize the sampled packet and add the induced change in its projection. At \(h=25/6\) the resulting two-rail packet projection difference is bounded by \(\gamma \sqrt q\), where \(q\) is the full squared continuum displacement and \(\gamma<6.075\times10^{-10}\). The two rail bounds combine in quadrature.

To convert these charges to the signed rate above, put \(u\) for the two packet components of a displacement. We have \(\|u\|\le\sqrt q\), \(\|\delta u\|\le\gamma\sqrt q\) and \(|\delta q|\le\eta q\). The difference between the two matrices \(e^{-q/2}(I-u u^\dagger)\) in operator norm is at most

$$
\sup_{q\ge0} e^{-(1-\eta)q/2}
\left[(2\gamma+\gamma^2)q+\frac{\eta}{2}(q+q^2)\right].
$$

Use the signed observable from the previous section and Weyl inversion. Here the radial weight is \(r^3e^{-r^2/2}\) because the preceding error is uniform in the output argument. Its mass is two, and its normalized mean and variance for \(r^2\) are four and eight. Thus the rate charge is at most the displayed supremum times \(2\sum_j\sqrt{(c+4d_j)^2+8d_j^2}\), with \(c,d_j\) from the signed bound. The rational replay gives **less than \(0.063\) bits**, including covariance and packet normalization, for the frozen \(h=25/6\) mesh when the meter and time evolutions are matched. It independently checks an overlapping pair of compact smears with a nonzero commutator and a changed vacuum covariance. The archive's signed finite margin exceeds \(0.1715\) bits. The mesh allowance leaves more than \(0.1085\) bits of that margin for lifting the *finite* \(6400\)-bandwidth panel to its full lattice, the meter cutoff, the time step, and the finite collector normalization. Those remaining charges require their own bounds. Exact scalar budgets and compact-current control ([source 13](#notebook-source-13)) · Replay ([source 15](#notebook-source-15))

### Bound normalization of the frozen compact collector

The continuum normalization is the canonical bracket of the two bare smears. For smears \(F(z)=b(z)u(z)\), \(G(z)=b(z)v(z)\) in window coordinates, write \(b(z)=\exp(1-1/(1-z^2))\) on \((-1,1)\). Divide \(u,v\) by their trigonometric coefficient \(\ell_1\) norms \(A_u,A_v\). The relative bracket \(\kappa/(A_u A_v)\) is the integral of \(b^2(uv'-vu')/4\) in those normalized variables. The integrand has derivative bounded by \(400\): \(|b'|\le 8/e<3\) and the maximum trigonometric frequency is \(8\pi\). The \(4096\)-cell midpoint rule on \([-1,1]\) thus has absolute error at most \(400/4096\). Using the decimal archive coefficients as exact and the sine and cosine series through 24 terms gives lower bounds \(0.2747,0.3712,0.3682\) on the three relative canonical brackets. At \(|\pi z|\le\pi\), the next Taylor term is smaller than \(10^{-35}\). Bounded trigonometric recurrences and the 55-digit exponential and sums require less than the \(10^{-15}\) numerical allowance used in the replay.

For the Fourier tail, the two internal extrema of \(b''\) on the positive half-axis are the two roots of \(6z^6+3z^4-10z^2+3=0\) there. The polynomial in \(z^2\) has one turning point on \([0,1]\) and changes sign twice. Since \(b''=(6z^4-2)e^{1-1/(1-z^2)}(1-z^2)^{-4}\), its negative and positive magnitudes are at most \(2\cdot4^4 e^{-3}\) and \(4\cdot4^4 e^{-3}\). Its endpoint values on the half interval are \(-2,0\). The resulting total variation gives \(\|b'''\|_1\le 24\cdot4^4 e^{-3}-4\). For a window of halfwidth \(w\), integrate each modulated envelope by parts three times to get \(|\widehat F(p)|\le w A_u\|b'''\|_1/(pw-8\pi)^3\) for \(pw>8\pi\), and the same for \(G\). The summand envelope \(p(pw-8\pi)^{-6}\) is decreasing, so the omitted midpoint sum above bandwidth \(P\) is bounded by the integral from \(P-h/2\). This bounds the relative bracket difference at \(P=6400\) by \(6.937\times10^{-5}\) on the three frozen ports with exact Fourier samples. Changing the canonical scale then changes the squared displacement and packet projection by the relative allowances \(\eta,\gamma\le6.937\times10^{-5}\) in the preceding signed matrix estimate. The normalization charge is **less than \(0.0076\) bits**. The sum of mesh and normalization charges leaves more than \(0.1009\) bits from the finite center for the ultraviolet, meter, time and Fourier evaluation bounds.

Separate native holdouts keep the frozen calibration and evaluate only its active modes. At fixed cell spacing the signed finite score changes by \(1.23\times10^{-10}\) when the bandwidth grows from \(6400\) to \(9600\). Increasing meter modes from \(65\) to \(97\) changes it at roundoff, and doubling the time steps from \(2048\) to \(4096\) changes it by \(1.22\times10^{-5}\). These are differences between finite models. The normalization bound concerns the bare compact smears with exact Fourier samples. Bounds on the propagated hard field and meter tails, accumulated time defect and numerical evaluation of the smears still enter the continuum result. Normalization certificate ([source 15](#notebook-source-15)) · Held-out native replay ([source 16](#notebook-source-16)) · Held-out executable ([source 17](#notebook-source-17))

### Certify a positive rate from a matched state overlap

The RST mirror calculation bounds a Bell read by comparing the real resource to a pure reference on the same paired modes. The BTZ signed rate can use the same type of state comparison, keeping its three measured alternatives. Fix the receiver and the normalized Bell preparation. Let \(r=(a_0,p_0-a_0,1-p_0)\) be the archived probabilities of the accepted Bell outcome, the other accepted outcomes, and erasure. Let \(q\) be the same three probabilities in the target state. A squared overlap \(F\) of any two matched purifications of those states satisfies

$$
F\le\left(\sum_i\sqrt{r_i q_i}\right)^2.
$$

To see this, decompose the inner product by the three orthogonal output projections and apply Cauchy–Schwarz to each term. The same inequality holds for the optimal purification overlap. This \(F\) compares two output states and is distinct from the successful Bell fraction \(a/p\). RST state-overlap construction ([source 18](#notebook-source-18))

Use the existing rate coefficients \(s=(g_0,g_s,0)\). Let \(\eta\) be any additional error in the signed rate bound charged independently of the overlap, and put \(b=1+\eta\). To exclude a nonpositive certified rate, exclude \(s\cdot q\le b\). For \(t\ge0\) with \(w_i=1+t(s_i-b)>0\), this inequality implies \(\sum_iw_i q_i\le1\). Weighted Cauchy–Schwarz gives

$$
F\le\left(\sum_i\frac{r_i}{w_i}\right)\left(\sum_iw_iq_i\right)
\le\sum_i\frac{r_i}{1+t(s_i-b)}.
$$

If the trial has \(s\cdot r>b\) and all three probabilities are positive, the minimum on the right occurs where \(\sum_i r_i(s_i-b)/w_i^2=0\). The probabilities \(q_i=(r_i/w_i^2)/\sum_j r_j/w_j^2\) attain that upper bound and obey \(s\cdot q=b\). Thus the threshold is sharp for this three-outcome information. The signed rate and the full Choi comparison have different observables. [Signed rate coefficients and archived data](#a-direct-two-observable-bound-for-the-limiting-rate)

On the frozen 4800 reference, with \(p_0=0.6087654529383827\) and \(a_0=0.6086006349152995\), \(F>0.992000\) suffices when the comparison covers all errors. With the two independent mesh and normalization charges totaling at most \(0.0706\) bits, \(F>0.997195\) suffices for the remaining state comparison. The distinct compact field receiver gives \(F>0.934373\) with zero separate charges. These are sufficient numerical targets. The corresponding fixed rational test weights \(t=0.09269778,\ 0.05521336,\ 0.16900348\) give upper bounds below the displayed cutoffs. Applying the criterion still requires the native matched state-overlap bound including whatever propagation, cutoff, and numerical errors have not been charged separately. Frozen outcome probabilities ([source 12](#notebook-source-12)) · [Separate mesh and normalization charges](#bound-normalization-of-the-frozen-compact-collector)

## Reproduce the replays

Run the outgoing-field recovery program ([source 2](#notebook-source-2)) with the archived loaded path ([source 14](#notebook-source-14)), the oscillator calibration ([source 19](#notebook-source-19)), and a fresh JSON output path. The CPU replay records the hashes of both inputs and keeps the pilot mixtures, held-out parameters, and complete flagged Choi matrices.

## 2026-12-01 certificate: the time-step row defect on the exact projected generator

Scope: the fixed archived model only, namely the frozen loaded path at compactness 0.02, the Neumann meter with 65 modes (half-length 0.008, speed 0.1), the compact current collector read at \(R=-0.0081\), the midpoint field lattice \(h=25/6\) to bandwidth 6400 (1536 nodes), coupling 1.3, switch halfwidth 0.15, the three active ports of the frozen 4800 mixer (archive indices 41, 49, 55) and the compact field receiver (window 0.246/0.023, creation penalty 0.3). The certificate compares the archived exponential-midpoint rows with the rows of the exact continuous-time flow of the same projected generator \(PGP\). It does not remove the field band or the meter cutoff. Certificate code ([source 20](#notebook-source-20)) · Results and custody ([source 21](#notebook-source-21)) · Preregistered predictions ([source 22](#notebook-source-22))

**Theorem T1 (time-step row defect; PROVED, with the floating-point model CHECKED).** Let \(\tilde R\) be the two canonical pulled-back rows of an active port after 2048 uniform steps and \(R\) the rows of the exact continuous-time projected flow from the same collector output. Then \(\|R-\tilde R\|_F\le1.70\times10^{-4}\) for every active port (port 49: \(1.699\times10^{-4}\); ports 41 and 55: \(1.48\times10^{-4}\)) and \(\le2.60\times10^{-4}\) for the compact receiver. After 4096 uniform steps the bounds are \(2.53\times10^{-5}\) (port 49), \(1.98\times10^{-5}\) (ports 41, 55) and \(4.85\times10^{-5}\) (compact receiver). Since \(\|z(\alpha)-\tilde z(\alpha)\|\le\sigma_{\max}(R-\tilde R)|\alpha|\le\|R-\tilde R\|_F|\alpha|\), these numbers are admissible values of \(d\) in the linear transfer above. The stepping used in the certificate reproduces the archived signed scores to twelve digits (0.171520542995 at 2048 steps and 0.171532701153 at 4096 steps against the held-out replay).

*Proof.* On each cell \([a_i,b_i]\) with midpoint \(c_i\) and width \(\tau\), the local error of the exact exponential step is \(L_i=\int_0^\tau\Phi(\tau,\sigma)\,(G(\sigma)-G_i)\,\tilde w(\sigma)\,d\sigma\), where \(\Phi\) is the exact propagator inside the cell and \(\tilde w(\sigma)=e^{\sigma G_i}\tilde w_{i+1}\) is a quadratic polynomial because \(G_i^3=0\) on this bilinear meter–field generator. Expanding \(\Phi(\tau,\sigma)=I+\int_\sigma^\tau G+\int\!\!\int GG\Phi\) gives \(L_i=\hat r_i+T_{2,i}+\rho_i\) with \(\|\rho_i\|\le\tfrac12a_i^2e^{a_i}\int\|r\|\), \(a_i=\int_{\rm cell}\|G\|\). The kernel is piecewise analytic in time: the clock path is a cubic Hermite spline rebuilt in exact rationals from the archive, the switch is the bump \(e^{1-1/(1-z^2)}\), and the phases are \(e^{ix(t)p}\) and \(e^{iE_nt}\). Its Taylor coefficients \(a_0,\dots,a_3\) at \(c_i\) are computed by truncated power-series arithmetic, and \(\hat r_i\) and \(T_{2,i}\) are evaluated exactly as polynomial moments of these coefficients acting on \(\tilde w\); odd moments vanish, so the leading term is \(\tfrac{\tau^3}{24}G''_i\tilde w+\tfrac{\tau^3}{12}[G_i,G'_i]\tilde w\), the exponential-midpoint (second-order Magnus) defect. The leading vectors are added to an extra row and propagated by the same stepped flow, so \(\sum_i\tilde\Phi(t_{\rm start},a_i)L_i^{\rm lead}\) is computed with its cancellations. The Taylor tails from order four are bounded entrywise by Cauchy majorants on discs of radius \(\min(R_{\rm edge},4/(ps+E_n))\), using \(|\sin y/y|\le\cosh(\operatorname{Im}y)\min(1,1/|\operatorname{Re}y|)\), \(|e^{ixp}|\le e^{p|\operatorname{Im}x|}\) and \(\operatorname{Re}\,1/(1-z^2)\ge1/(A(1+\rho))\) for the bump; the 86 knot cells carry the extra difference between the two cubic pieces (\(|\Delta x''|\le2.1\times10^{-6}\)), which contributes \(5.8\times10^{-9}\) in total. The stepped propagator norm \(\|\tilde\Phi(t_{\rm start},a_i)\|\) is bounded at 108 checkpoints by Gershgorin bounds on \(\tilde\Phi\tilde\Phi^{\sf T}\) (3202-dimensional; 14 of them by the tight similarity bound, which gives 2.685 against the floating-point 2.679) and between checkpoints by \(\prod(1+\tau\|G_j\|+\tau^2\|G_j\|^2/2)\) with \(\|G_j\|=g\,{\rm sw}(c_j)\,\sigma_{\max}(J)\) certified through a 65-dimensional Gram; the inverse product is used because a symplectic matrix and its inverse have the same norm. The exact propagator is then controlled by the discrete Gronwall inequality \(u_i\le P_i+P_i\sum_{j<i}u_jL^{\rm op}_jP_{j+1}\), where \(\sum_jL^{\rm op}_j\le0.0484\) (2048) and \(0.0120\) (4096) bounds the unweighted operator local errors by the same expansion with Frobenius norms of the coefficient majorants; this gives \(\sup\|\Phi\|\le4.06\) and \(\|\Phi-\tilde\Phi\|\le0.80\) (2048) or \(0.24\) (4096). The certified row error is the norm of the accumulated leading vector plus the propagated remainders, plus the discrepancy term \(\|\Phi-\tilde\Phi\|\sum_i\|L_i^{\rm lead}\|\), plus the floating-point slack. At 2048 steps the pieces per row are: accumulated leading vector \(2.9\times10^{-5}\) to \(5.3\times10^{-5}\) (active ports), propagated remainders \(3.1\times10^{-5}\), discrepancy \(4.4\times10^{-5}\), float slack \(1.2\times10^{-7}\); the discrepancy term, which carries no cancellation, is the largest single piece. Floating point enters only through the standard model with \(\gamma_n=nu/(1-nu)\) for inner products and an assumed libm accuracy of four units in the last place, so the floating-point part is CHECKED rather than PROVED. \(\square\)

**Corollary C1 (positive signed rate on the exact projected continuous-time generator; PROVED).** With \(K<252\) from the direct row estimate, the time-step charge is \(252\times1.699\times10^{-4}<0.0429\) bits at the archived 2048 steps and \(<0.0064\) bits at 4096 steps. The finite centers are \(0.1715205\) and \(0.1715327\) bits, so the continuous-time projected receiver (band 6400, 65 meter modes, lattice \(h=25/6\)) has \(-1+\langle S\rangle>0.128\) bits and \(>0.165\) bits respectively. The positive-rate statement for the full continuum still needs the hard-band and meter tails: after the mesh (\(<0.063\)), normalization (\(<0.0076\)) and time-step (\(<0.0429\)) charges, \(0.0581\) bits of the \(0.1715\) margin remain for them. This step is OPEN. What is measured, not bounded: the integrated forcing of the stepped rows into the omitted field band \(p\in(6400,19200]\) is at most \(1.4\times10^{-4}\) per row and into meter modes \(65\le n\le192\) at most \(2.8\times10^{-7}\); the first-order (Born) tail amplitudes, which keep the phase cancellation in time, are at most \(3.2\times10^{-6}\) (field) and \(1.6\times10^{-14}\) (meter). The a-priori route is vacuous here: the rigorous \(A_0=\int\|G\|\,dt=18.11\) (\(\sigma_{\max}(J)\) is 76.7–77.3 across the window, Schur-tight) gives \(e^{A_0}=7\times10^7\), and the energy method has \(g\kappa\approx0.73\) with a growth factor of order \(e^{2.6/(2(1-g\kappa))}\). The finite holdouts (\(1.2\times10^{-10}\) bits for 6400→9600 and roundoff for 65→97 meter modes) remain the only evidence for the tails.

**Compact field receiver (PROVED conditional on its normalization charge; OPEN otherwise).** The receiver rows have \(d\le2.60\times10^{-4}<2.26\times10^{-3}\), a linear charge below \(0.0656\) bits against its \(0.5710\)-bit margin. Its mesh charge transfers unchanged; its port-specific normalization charge was not recomputed and must stay below the remaining \(0.442\) bits, which is 58 times the matched ports' \(0.0076\).

**Knot cells (PROVED bound, MEASURED comparison).** The Hermite knots change \(x''\) by at most \(2.1\times10^{-6}\) against a typical \(x''=0.176\), so \(G'\) jumps by a relative \(1.7\times10^{-5}\) and the knot-cell term is \(5.8\times10^{-9}\) in row norm, a fraction \(5\times10^{-5}\) of the smooth-cell leading sum. Snapping the step grid to the knots gives signed scores \(0.171520541260\) (2048 cells) and \(0.171532701737\) (4096), so the 2048→4096 change is \(1.21605\times10^{-5}\) against \(1.21582\times10^{-5}\) for uniform steps. The knot cells do not dominate; the earlier assertion that they do is refuted. Knot-aligned scores ([source 23](#notebook-source-23))

**Image sum of the even vacuum-Gram alias (CHECKED).** For a real current smear \(F\) supported in an interval of length \(T<L=2\pi/h\), the alternating Poisson images of the kernel \(k(u)=-1/(\pi u^2)\) give \(Q_h(F)-Q(F)=\frac1\pi\sum_{j\ {\rm even}}(j+1)\,\eta(j+2)\,L^{-(j+2)}\iint F(z)F(z')(z-z')^j\,dz\,dz'\) with Dirichlet \(\eta\), a series whose truncation after \(j=30\) is bounded by \(\|F\|_1^2(T/L)^{32}(33/\pi L^2)/(1-T/L)^2\). On the bare template \(e^{1-1/(1-u^2)}\cos3\pi u\) at window 0.2475/0.024 the identity gives \(4.034\times10^{-8}\) against the directly computed \(Q_h-Q=4.063\times10^{-8}\) (the 0.7% difference is the direct quadrature); the paper's bound \(\eta Q\) is \(2.0\times10^{-3}\) there. For the dressed smears of the pulled-back rows at the input time, reconstructed from the 6400-band lattice samples on \(I=[0.217,0.272]\), the relative alias \(|Q_h-Q|/Q_h\) is \(1.3\times10^{-8}\) (ports 41 and 55), \(2.3\times10^{-7}\) (port 49) and at most \(1.2\times10^{-6}\) (compact receiver), against the bound \(\eta=1.1615\times10^{-3}\); \(Q_h>Q\) in every case, and the series truncation is below \(6\times10^{-18}\). Through the same signed estimate as the mesh section (\(37\times1.45\,\eta\)), the active-port mesh charge would fall from \(0.062\) to below \(1.3\times10^{-5}\) bits. This is CHECKED for the band-limited reconstruction and not PROVED for the exact smear, whose content above 6400 is not enclosed here. Image-sum data ([source 24](#notebook-source-24))

**Limiting Choi comparison (OPEN).** At 4096 steps the time-step Choi charge is \(216\sqrt{2\pi}\times2.53\times10^{-5}=0.0137\), below the sharp radius \(0.0294\) and below the row target \(5.43\times10^{-5}\). Converting the normalization allowance \(6.937\times10^{-5}\) to Choi form with the uniform Weyl weight \(\pi^{-2}\int(1+|\alpha|^2)e^{-|\alpha|^2/2}d^4\alpha=20\) and the same \(1/2\times4\times2\) flag factors gives \(80\times(4/e+1.37)\times6.937\times10^{-5}=0.0158\), and the image-sum mesh charge is \(2.5\times10^{-5}\); the sum \(0.0295\) exceeds the radius by 0.3%, with the normalization term (from the loose threefold integration-by-parts tail bound) as the obstacle, and the tails are open in any case.

**Matched-overlap route (OPEN).** For a Gaussian implementer \(U_T\) with \(T=e^X\), the vacuum variance of its generator is \(\|X+X^{\sf T}\|_F^2/16\) (checked on \((q^2+p^2)/2\mapsto0\) and \((q^2-p^2)/2\mapsto1/2\)), so a rank-four perturbation of norm \(d\) on the two collector modes has \(c_{\rm vac}\le1\); the one-photon factor and the reduction of the three-outcome overlap to this variance remain ASSERTED, and \(c\) was not computed from the archived Gram.

References. The exponential midpoint rule is the second-order Magnus integrator; its \(\tau^3\) local error with the commutator term \([G,G']\) is standard: M. Hochbruck and C. Lubich, *On Magnus integrators for time-dependent Schrödinger equations*, SIAM J. Numer. Anal. 41 (2003) 945–963, [doi:10.1137/S0036142902403875](https://doi.org/10.1137/S0036142902403875) (CITED; the certificate above derives its own a-posteriori identity and does not rely on their unbounded-operator hypotheses); S. Blanes, F. Casas, J. A. Oteo and J. Ros, *The Magnus expansion and some of its applications*, Phys. Rep. 470 (2009) 151–238, [arXiv:0810.5488](https://arxiv.org/abs/0810.5488), [doi:10.1016/j.physrep.2008.11.001](https://doi.org/10.1016/j.physrep.2008.11.001) (CITED for the Magnus series and its second-order term). Custody: mrun jobs job-7959ba086980 (2048-step residual), job-66b73b2f96c5 (2048-step propagator), job-51a1f78982b5 and job-0f21a327867b (4096 steps), job-484b6d8e4113 and job-157a18196abc (knot-aligned scores) on Beast (host pop-os, numpy 2.5.1, float64/complex128, source sha256 49e8ea51…), preregistration sha256 7c4326aa…, all in the results directory with `SHA256SUMS`.

<a id="2026-12-01-follow-up-bracket-tail-witness-normalization-overlap-route-and-what-blocks-the-tails"></a>

### 2026-12-01 follow-up: bracket tail, receiver normalization, overlap route, and what blocks the tails

**Bracket tail by \(k\)-fold integration by parts (CHECKED by interval arithmetic; the derivative polynomials are exact).** Write \(b^{(k)}=b\,P_k(z,u)\) with \(u=1/(1-z^2)\), where \(P_k\) is the exact rational polynomial generated by \(P_{k+1}=\partial_zP_k-2zu^2P_k\), \(\partial_z(z^iu^j)=iz^{i-1}u^j+2jz^{i+1}u^{j+1}\). On 4000 cells of \([0,59/60]\) the supremum of \(|P_kb|\) is enclosed in mpmath interval arithmetic at 80 bits and the end cell \([59/60,1]\) is bounded by \(\sum|c_{ij}|u_0^je^{1-u_0}\) with \(u_0=30.25\ge\deg_uP_k\). This gives \(D_k=\|b^{(k)}\|_1\le2.0037,\ 8.78,\ 104.2,\ 4050,\ 4.53\times10^5,\ 1.27\times10^8\) for \(k=1,\dots,6\) (the exact \(D_1\) is 2; the write-up used \(D_3\le302\)). With \(|\hat F(p)|\le wA_uD_k/(pw-8\pi)^k\) and the omitted midpoint sum bounded by the integral from \(P-h/2\), the relative bracket tail at 6400 is minimized at \(k=5\): \(3.57\times10^{-7}\) (port 41, \(w=0.023\)), \(1.74\times10^{-7}\) and \(1.76\times10^{-7}\) (ports 49 and 55), against the previous \(6.937\times10^{-5}\), a factor 194. The method cannot go much further at \(\xi=pw-8\pi\approx122\): each step \(k\to k+1\) multiplies the tail by \((D_{k+1}/D_k)^2/\xi^2\), and the ratios are 112, 250, 280, 500 for \(k=4,\dots,7\). The normalization charge becomes \(<3.9\times10^{-5}\) bits in the signed rate (was \(0.0076\)) and \(80\varepsilon<8.4\times10^{-5}\) in Choi form (was \(0.0158\)). The full-route budget after mesh, normalization and the 2048-step time charge is now \(0.1715-0.063-0.00004-0.0429=0.0657\) bits for the hard-band and meter tails. Code ([source 25](#notebook-source-25)) · Receipt ([source 26](#notebook-source-26))

**Compact receiver normalization (CHECKED).** The dual receiver mode (window 0.246/0.023, creation penalty 0.3) has relative canonical bracket at least \(0.0432\) by the same 4096-cell decimal computation, relative tail \(2.27\times10^{-6}\) at \(k=5\), and a signed-rate normalization charge below \(2.5\times10^{-4}\) bits against the \(0.442\) bits available. The rate bound for this receiver therefore has the same status as the matched ports: positive rate on the exact projected continuous-time generator is PROVED (\(0.5710-252\times2.60\times10^{-4}>0.50\) bits), and the full continuum waits only for the tails, with \(0.442\) bits of margin.

**Matched-overlap route (PROVED arithmetic; negative).** The archived three-outcome probabilities are \(r=(0.608601,\ 1.648\times10^{-4},\ 0.391235)\). The classical fidelity \(F=(\sum_i\sqrt{r_iq_i})^2\) is quadratic in small shifts, \(1-F\approx\sum_i\delta_i^2/(4r_i)\), but the middle outcome contributes \(1/(4r_2)\approx1517\). The shifts admitted by the linear transfer at the certified \(d\) are of order \(Kd/\Delta\) and \(Kd/|g_s|\), which exceed \(r_2\) for every \(d>3.8\times10^{-6}\); the worst admissible shift then empties the second outcome and \(F=0\). The overlap criterion \(F>0.997195\) is met only for \(d\) below about \(10^{-6}\), so the route does not relax the tolerance here, and the assessment's \(c\in[1,6]\) (ASSERTED there) fails for this read. The Gaussian part alone does satisfy \(\operatorname{Var}_{\rm vac}(Q)=\|X+X^{\sf T}\|_F^2/16\le d^2\) for a rank-four perturbation, but it is not the controlling term.

**A2 after these charges (OPEN on one input).** At 4096 steps: time-step Choi charge \(0.0137\), normalization \(8.4\times10^{-5}\), mesh in Choi form with the write-up's \(\eta=1.1615\times10^{-3}\): \(80\times1.45\,\eta=0.135\); total \(0.149\) against the sharp radius \(0.0294\), a factor 5 short, entirely on the mesh charge. With the image-sum alias of the dressed smears (\(\le2.3\times10^{-7}\) relative) the mesh charge would be \(2.5\times10^{-5}\) and the total \(0.0138\), inside the radius. The image sum is rigorous only for the exact dressed smear, whose Fourier content above 6400 is not enclosed; that content is the same quantity as the hard-band tail. So the limiting Choi comparison and the full-continuum positive rate now share exactly one missing input: a bound on the omitted-band components of the exact rows.

**Why the tails stay OPEN tonight.** The energy method has positivity, \(g\kappa=0.71\)–\(0.76<1\) with \(\kappa=2\sigma_{\max}(C_{np}/\sqrt{E_np})\), but the Schrödinger-picture coupling depends on time through the detector position, \(\partial_te^{ipx(t)}=ips\,e^{ipx}\), so the relative bound of \(\dot H\) carries a factor \(ps\) of order 400 on the \(\operatorname{sinc}^6\) band and the growth exponent \(\int g\|\dot H\|_{\rm rel}/(1-g\kappa)\) is of order \(10^2\). The Shale route puts \(\int\|A\|\,\|D\|_{\rm HS}\,dt\approx18\) in a Gronwall exponent because the passive block \(A\) is as large as the coupling. The a-priori \(e^{A_0}\) is \(7\times10^7\). The first-order (Born) tail amplitude, which keeps the non-stationary phase cancellation, is \(\le3.2\times10^{-6}\) per row, but the higher Born terms need a propagator bound on the infinite system, and none of these three routes gives one. Hodgkinson and Louko, *Static, stationary and inertial Unruh–DeWitt detectors on the BTZ black hole*, Phys. Rev. D 86 (2012) 064031, [arXiv:1206.2055](https://arxiv.org/abs/1206.2055) (CITED), treat first-order transition rates of a smoothly or sharply switched detector coupled to a conformally coupled scalar on BTZ; the well-defined sharp-switching limit is consistent with the finite forcing measured here, but the paper gives no norm bound on the coupled dynamics and does not supply this input. Custody: job-db4a366ac55e (Beast, mpmath 1.3.0 at 80 bits, 6 s), preregistration sha256 b48049b9…, source and input hashes in the receipt.

## 2026-12-01 Mellin tail bound

This section tests the hypothesis that the Doppler action is a dilation, so that it is diagonal in Mellin coordinates, unitary on \(c=\tfrac12\), and leaves a tail propagator of norm about one. Result: the dilation part behaves exactly as predicted, but the remainder is not a perturbation. At the switch peak the comoving quadratic Hamiltonian is indefinite, so the energy–duality route has no finite constant and the hard-band and meter tails stay OPEN. Measured on nested Galerkin truncations, the tails are far below every target. Preregistration sha256 `caa863f3…0054` with scores appended (6 hits, 9 misses on Part 2). In the scoring, the dimensions 13 and 110 are relabeled as the mixed control (13) and the nonsplit control (110), and the cyclic voids 17, 19, 23, 37 and 47 are the null controls. None of the integer outputs is a void. The one dense output, 36, sits beside the void 37, so it carries no evidence. Code: `btz_mellin_tail_bound.py` ([source 27](#notebook-source-27)). Receipts: `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)), with job IDs and hashes in `jobs.json`.

**Dilation frame (identity PROVED, numerics CHECKED).** Work in the detector-clock comoving frame, which removes the field phases \(e^{ix(t)p}\) and the meter phases. There \(H_S(t)=s(t)P+E+2g\,\mathrm{sw}(t)V(s(t))\) and \(\partial_tH_S=\frac{\dot s}{s}\,[sP+\lambda V_{1+D}]+g\,\mathrm{sw}'\,W\). Here \(V_D\) carries the aperture profile \(yB'(y)\), which is the dilation generator with Mellin multiplier \(-\sigma\). The Doppler factor \(ps\approx400\) that blocked the old energy method is replaced by \(d\ln s/dt\in[0.986,1.677]\), with \(\mathrm{TV}(\ln s)=0.390\). In the backward row flow the bare dilation term lowers the energy and drops out. This is the hypothesis in exact form, and it holds.

**The remainder is supercritical at the switch peak (CHECKED).** Let \(\rho(t)=g\,\mathrm{sw}(t)\,\sigma_{\max}[\operatorname{Re}K\,|\operatorname{Im}K]\) with \(K_{np}=\sqrt{s}\sqrt{h/2\pi}\,\mathrm{mask}_{np}/\sqrt{E_n}\).
- **Peak value.** At \(t=t_c\), \(\rho=1.0217\), with the same four digits at (65 modes, 6400) and (97, 12800).
- **Counterexample to positivity.** A vector $w$ supported on \(n<24\), \(p\le3200\) gives \(H_S(w)/H_0(w)=-0.02172\) in 40-digit arithmetic (`positivity_witness.py` ([source 29](#notebook-source-29))).
- **Morse index one.** The second singular value gives \(g\sigma_2=0.536\), so exactly one direction is negative.
- **Independent check (MEASURED).** This check assumes no Hamiltonian normalization. The frozen comoving generator, built directly from the certificate's own \(G\), has one real unstable pair: rate \(2.77\) at \(t_c\), \(2.30\) at \(t-t_c=-0.0125\), none at \(-0.025\) (`frozen_generator_check.py` ([source 30](#notebook-source-30))).
- **Rigorous cell bounds** (grid 129, interval switch and exact rational \(s\)). These give \(\rho\le1.0342\). Positivity cannot be certified on \(t-t_c\in[-0.030,0.024]\) (736 of 4096 cells). Before the first such cell, \(\Gamma_{\rm back}=16.8\) and \(\Gamma_{\rm fwd}=19.8\), dominated by \(g|\mathrm{sw}'|\sigma/(1-\rho)\). Job-c09bc84c9b86.

**Correction to the follow-up above.** The line "the energy method has positivity, \(g\kappa=0.71\)–\(0.76<1\)" does not hold for the certificate's generator. That \(\kappa\) pairs the meter energy \(E_n\) (a detector-clock frequency) with the field energy \(p\) (a field-time frequency). In one clock the field frequency is \(s(t)p\), and the relative coupling is \(\rho=g\kappa/(2\sqrt{s})\): \(0.731/(2\times0.3576)=1.022\) at the peak. The real frozen eigenvalue confirms this independently.

**The omitted block alone has norm of order one (CHECKED upper bounds).** For the tail-only coupling (meter \(n\ge65\) with field \(p>6400\)), \(\rho_T\le0.186\) (float value 0.063) and \(\Gamma_T=(1.15,1.59)\). So the energy-norm propagator of the omitted block is at most \(e^{0.58}=1.78\) backward and \(e^{0.80}=2.22\) forward. The "norm about one" picture is right for the tail on its own. It fails only through the retained–omitted cross-coupling, which passes through the indefinite retained dynamics.

**Resonant interlock (PROVED arithmetic).**
- Retained meter modes \(n\in[36,64]\) are rotating-wave resonant (\(s(t)p=E_n\)) with omitted field \(p\in(6400,11660]\).
- Omitted meter modes \(n\ge65\) are non-resonant with the retained field (minimum detuning 257).
- No cutoff with \(N\ge3\) meter modes avoids resonance, because \(s_{\max}/s_{\min}=1.4775>(N+1)/N\).
- Each crossing is a sweep in \(\ln p\) at the dilation rate.

**Forcing ingredients (4096 cells, job-d7db0760edf8; MEASURED unless marked).** The \(\Gamma\)-free values below are not bounds.
- **Integrated forcing.** \(\int\|F\|\le1.38\times10^{-4}\) per row.
- **Born amplitudes.** \(3.2\times10^{-6}\) for the compact receiver row and \(\le6.4\times10^{-7}\) for the active rows, all in \(p\in(6400,8000]\). The meter Born amplitude is \(1.6\times10^{-14}\).
- **Far pieces** (\(p>19200\) or \(n\ge193\)): \(2.3\times10^{-6}\), \(\Gamma\)-free.
- **Time-step contamination.** \(40.5\,d_{\sup}=5.4\times10^{-3}\) for \(d_{\sup}=1.33\times10^{-4}\), \(\Gamma\)-free. The \(H_0\)-weighted cross operator reaches \(3.6\times10^3\), so the Doppler factor returns through this term.
- **Initial collector content above 6400.**
  - Measured: \(3.05\times10^{-5}\) for the compact receiver and \(\le7.6\times10^{-6}\) for the active rows.
  - Rigorous \(k=5\) integration-by-parts bound from the interval \(D_5\) (CHECKED): \(1.25\times10^{-3}\) and \(\le5.2\times10^{-4}\).
  - The previous certificate did not propagate this content.

**Measured truncation (MEASURED, not a bound; jobs job-8f6a5a8d2b13 and job-04425ef1dd1a).** The same collector rows were stepped through the window on nested truncations (65, 6400), (97, 12800) and (129, 19200). Each cell computes one kernel and slices it, so all truncations see bit-identical couplings.
- **Retained components** change by \(\le1.24\times10^{-6}\) on the active rows and \(5.46\times10^{-6}\) on the compact receiver. Without the initial collector content the changes are \(3.2\times10^{-7}\) and \(1.64\times10^{-6}\).
- **Tail content at the window start** is \(\le7.6\times10^{-6}\) (active) and \(3.05\times10^{-5}\) (compact receiver). It is mostly the initial collector content carried through.
- **Convergence.** (97, 12800) and (129, 19200) agree to four digits, and so do 4096 and 8192 cells.
- **Row growth.** The retained rows grow to norm 1.518 inside the window, a sign of the indefinite peak.

**Status of A1, A2 and the compact receiver rate.** All three stay OPEN rigorously, so A1 and A2 were not rerun.

| Target | Needs \(d\) below | Measured full-row deviation (MEASURED) | Margin |
| --- | --- | --- | --- |
| A1 | \(2.6\times10^{-4}\) | \(\le7.7\times10^{-6}\) (active) | 34× |
| A2 | \(2.9\times10^{-5}\) | \(\le7.7\times10^{-6}\) (active) | 3.8× |
| Compact receiver | \(1.97\times10^{-3}\) | \(3.1\times10^{-5}\) | about 60× |

**Exact remaining charge.**
1. **Propagator across the indefinite window.** Find a propagator bound across \(|t-t_c|\lesssim0.025\) for the single hyperbolic direction. The complement has positivity margin \(1-g\sigma_2=0.46\), so a rank-one-corrected energy (a Krein splitting) is the natural next step. Its frozen growth is \(e^{2.77\times0.05}\approx1.15\).
2. **Keep the oscillatory cancellation.** The estimate must keep the cancellation that absolute-value bounds lose: Born \(3.2\times10^{-6}\) against \(\int\|F\|=1.4\times10^{-4}\), a factor 43. This is the Mellin–Barnes or stationary-phase step on the resonant band.
3. **Time-step contamination.** Either put the defect in the \(H_0^{1/2}\)-weighted comoving norm, or take \(d_{\sup}\) at 8192 or more steps.
4. **Initial collector content.** The integration-by-parts bound is 30 to 60 times the measured value, and a contour-shift bound should close most of that gap.

References: N. Bleistein and R. A. Handelsman, *Asymptotic Expansions of Integrals* (Holt, Rinehart and Winston 1975; Dover 1986), ch. 4 (Mellin transform method) (CITED). V. A. Yakubovich and V. M. Starzhinskii, *Linear Differential Equations with Periodic Coefficients* (Wiley 1975), Krein theory of indefinite Hamiltonian systems (CITED, not applied yet). Hochbruck and Lubich 2003 and Hodgkinson and Louko 2012 as above.

### 2026-12-01 round 2: crossing the indefinite peak

This round tried to cross the indefinite window by splitting off the single negative direction. It used the classical symplectic flow throughout. The rows already are that flow, and the quantum transfer is its metaplectic lift: the factor applied to row and displacement errors is the top symplectic singular value (Bloch–Messiah). So the obstruction below concerns dimension, not quantization. Preregistration sha256 `8f6c85fc…e475` with scores appended: 4 hits, 6 misses, 2 unscored. Receipts are in `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)); job IDs are in `jobs.json`.

**Symplectic transpose (CHECKED).** The certificate's generator satisfies \(G^{\sf T}=-JGJ^{-1}\), with \(J\) multiplication by \(-i\) on \((m,f)\) (residual \(9\times10^{-17}\)). The exact step satisfies \(S^{\sf T}=JS^{-1}J^{-1}\) (residual \(2\times10^{-19}\)). This allows block power iteration on \(U^{\sf T}U\) by running the steps backward.

**Measured propagator norms (MEASURED; jobs job-c90558308cd0 and job-62a084b248d5).** The window propagator \(U\) has these norms, with block-4 power iteration converged by iteration 5:

| Window | Plain norm | Energy norm (\(H_0\) at each end) |
| --- | --- | --- |
| Full switch window | 2.117 | 2.663 |
| Indefinite window \(t-t_c\in[-0.030,0.0245]\) | 2.763 | 3.553 |

- **Truncation.** The values are identical to four digits for (65, 6400) and (97, 12800), so the amplification lives in low modes and does not depend on the cut.
- **Step count.** 2048 and 4096 cells agree to 0.1%.
- **Singular values.** On the indefinite window the energy norm has four singular values above 1.05: 3.55, 1.43, 1.26 and 1.17.
- **Frozen estimate.** The frozen-eigenvalue estimate \(e^{2.77\times0.054}=1.16\) underestimates the transient by a factor 3. Near the two Krein collisions, where \(\rho\) crosses 1 at about \(t-t_c=-0.022\) and \(+0.020\), a nearly degenerate pair amplifies non-normally.
- **Agreement with the certificate.** These values match the certificate's stepped propagator for the base system (float sup 2.679, rigorous sup 3.876 from prop4096.json).

**Static rank-one split (CHECKED arithmetic; the verdict is negative).** Let \(v\) be the negative direction of \(I+K\) at \(t_c\).
- **Frequency content.** \(\|\Omega v\|=83\): mean frequency 72.5, spread 40.4.
- **Positivity.** The corrected energy \(u^{\sf T}(I+K+\tfrac12vv^{\sf T})u\) has margin 0.464.
- **Rotation cost.** Its derivative contains the free rotation of \(v\), \(4\gamma\,(v\cdot u)\,v^{\sf T}\Omega J(I+K)u\). This gives a norm exponent of 9.8 across the window for a fixed \(v\), or 4.8 in a frame co-rotating at the mean frequency.
- **Drift.** The negative direction also drifts with the dilation: its overlap with \(v(t_c)\) is 0.52 at \(t-t_c=-0.03\).

So a Riesz or rank-one energy split loses at least \(e^{4.8}\) where the true amplification is 3.55. The Krein collisions at the window edges make the spectral projector singular, so the hyperbolic comparison flow \(\cosh(\lambda t)I+\lambda^{-1}\sinh(\lambda t)A\) bounds only the interior. The resonant-bank gap bound (`btz-resonant-bank-receiver.md`) needs a unitary block and a spectral gap, and the indefinite block has neither.

**Phase cancellation and contamination (MEASURED quadrature).**
- **Cross operator.** The plain cross operator retained → omitted has \(A_x=\int\|(1-P)GP\|\,dt=18.2\), with a peak of 100 at \(t_c\).
- **Integration by parts.** Integrating the Duhamel forcing by parts moves \(G\) onto the partial Born amplitudes, giving \(L(1+18.2)\sup_\sigma\|\int_\sigma^{t_e}F\|\). Against \(\int\|F\|=1.38\times10^{-4}\), this helps only if the partial amplitudes stay below \(7\times10^{-6}\). The final amplitudes are \(6.4\times10^{-7}\) on the active rows and \(3.2\times10^{-6}\) on the compact receiver; the partial ones were not recorded.
- **Contamination.** The time-step contamination is \(A_x d\): \(4.6\times10^{-4}\) at 4096 steps, using the certified \(d=2.53\times10^{-5}\). This is about \(2.9\times10^{-5}\) at 16384 steps, if \(d\) keeps falling as \(\tau^2\) (ASSERTED).

**Collector content above 6400.** The measured ladder above carries it through the dynamics: it adds at most \(9\times10^{-7}\) to the active retained change and \(3.8\times10^{-6}\) to the compact receiver. Choosing the integration-by-parts order separately at each node (\(k\le10\), CHECKED) does not tighten the rigorous bound. The bound is limited by \(D_k\) growth near \(p=6400\), so a contour-shift bound on the combined smear is still needed (OPEN).

**Conditional theorem (PROVED, by Duhamel).** Let \(L=\sup_\sigma\|\Phi(t_s,\sigma)\|\) be the plain-norm sup of the exact infinite-system row propagator over the window. Then
\[d_{\rm tail}\le L\Big(\int\|F\|+A_x\sup_\sigma\|w_L^{\rm exact}(\sigma)-w_L^{\rm num}(\sigma)\|+\|e_0\|\Big).\]

**A1, A2 and the compact receiver's rate bound: all remain OPEN rigorously.**
- **A1.** Needs \(d_{\rm tail}<6.5\times10^{-4}\) at 4096 steps with the image-sum mesh. With the measured inputs this holds iff \(L\le1.07\) at 4096 steps, or \(L\le3.7\) at 16384 steps. The measured \(L\) is 2.76, so A1 would close at 16384 steps given:
  1. a rigorous \(L\le3.7\) for the infinite system (the base system's rigorous 3.876 is just above this);
  2. the certificate at 16384 steps;
  3. a rigorous collector-content bound near the measured \(7.6\times10^{-6}\), rather than the integration-by-parts \(5.2\times10^{-4}\).
- **A2.** Cannot close by any route that integrates \(|F|\). It needs the extended-Galerkin decomposition. The total is \(d_{\rm ts}(X)+\|w_X-w_{\rm base}\|+\text{far}\), where \(\|w_X-w_{\rm base}\|\) is \(7.7\times10^{-6}\) measured, against the row target \(5.43\times10^{-5}\). That needs a certified time-step defect for the (97, 12800) system and any finite rigorous \(L\) on the far block.
- **Compact receiver.** It needs \(1.97\times10^{-3}\). It would close under the same three conditions as A1.

**Exact remaining charge.** One rigorous bound on the infinite-system propagator across the peak is still missing. The interlock theorem rules out the obvious route: every Galerkin cut is resonant, so a small-gain argument across a finite cut fails. The cross-coupling across any cut is \(O(1)\) relative. The second-order loop gain is \(10^2\) to \(10^4\), an ASSERTED estimate from \(\|G\|\le100\) over a window of 0.3. The bound has to be cut-free and has to follow the two Krein collisions. One candidate is a rank-two normal form for the colliding pair, with the full-system energy on the rest. The other is a validated enclosure of the low-mode block plus an energy estimate for the high modes, with the coupling taken on the actual (small) high-mode content rather than as an operator norm.

### 2026-12-01 round 3: the 16384-step certificate, a tighter base propagator, and why a cut-free form fails

Preregistration sha256 `73d930ea…f98f5`, with scores appended (6 hits, and one magnitude miss on Q4). Job IDs, hashes and the merge script are in `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)) (`jobs.json`, `merge_round3.py` ([source 31](#notebook-source-31)), `merge_round3.json`). Everything here is the classical symplectic row flow, and its top singular value is the quantum transfer factor.

**Time-step defect at 16384 steps (PROVED by the certificate method; float model CHECKED).**
- **Method.** The existing a-posteriori certificate ran in three chunks: job-3b8fe50b8eeb, job-641581c13171 and job-f45bd4eee418. Its copy `btz_row_defect_certificate_hist.py` ([source 32](#notebook-source-32)) is unchanged except that it also logs \(\|E(a_i)\|\), the transported error accumulator, after every cell.
- **Gronwall step.** The merge bounds the stepped propagator at 16384 steps from the exact propagator by the same discrete Gronwall lemma as `analyze.py`, with the roles exchanged. The operator local errors sum to \(\sum L_{\rm op}=7.47\times10^{-4}\).
- **Certified defect.** \(d=1.67\times10^{-6}\), \(2.01\times10^{-6}\) and \(1.67\times10^{-6}\) on ports 41, 49 and 55, and \(3.44\times10^{-6}\) on the compact receiver. The float slack of \(6.7\times10^{-7}\) per row is included.
- **Sup over the window.** The sup of the numerical-minus-exact retained rows, which the Duhamel contamination term needs, is \(\le1.81\times10^{-6}\) on active rows and \(3.56\times10^{-6}\) on the compact receiver. This replaces the ASSERTED \(\tau^2\) extrapolation of round 2.

**Base-system propagator (PROVED by the certificate method).** The stepped propagator at 4096 steps (job-36895c6cd98a, job-566c829a02eb) now has 417 checkpoints. They are dense where the norm exceeds about 1.9: every 8 cells on \([1800,3300]\) and every 4 cells on \([2450,2950]\). This tightens the rigorous sup from 3.876 to 2.740, against the float value 2.680. With the Gronwall recursion over the 4096-step operator local errors (\(\sum L_{\rm op}=0.012\)) and \(e^{\tau G_{\sup}}\) between grid points, the exact continuous base-system propagator satisfies \(\sup_\sigma\|\Phi_{\rm base}(t_s,\sigma)\|\le2.870\). The Gram checkpoints are the extremal time-dependent quadratic Lyapunov form, \(P(t)=\tilde\Phi(t_s,t)^{\sf T}\tilde\Phi(t_s,t)\) with \(\gamma\equiv0\). No LMI or SDP can go below the true singular value 2.68, and the remaining 7% is interpolation between checkpoints plus the Gronwall term.

**Cut-free version (fails; the failing estimate is identified, CHECKED arithmetic).**
- **Detuned block.** At the peak, the omitted meter \(n\ge65\) against the retained field has normalized coupling 0.0000 to four digits (minimum detuning 460). That block is harmless, as expected.
- **Resonant block.** The retained meter \(n<65\) against the omitted field \(6400<p\le12800\) has \(\rho_{\rm cross}=0.150\) and minimum detuning 0.03, which is resonant.
- **What a block-diagonal form must absorb.** A form \(P={\rm diag}(P_L,P_T)\) loses the exact cancellation of the \(H_S\) cross terms. It must then absorb the derivative of the cross energy along the free flow. Its co-rotating part has norm \(\|(E_n-sp)K\|=35.2\) per unit time and its counter-rotating part \(\|(E_n+sp)K\|=285\).
- **Exponents.** Scaled by \(\int\mathrm{sw}\,dt=0.181\), these give exponents of about 6.4 and 52 (ASSERTED scaling from peak values). The budget is \(\ln(3.12/2.87)=0.08\).
- **No better cut.** The resonance closure diverges geometrically, so no cut does better. Meter \(\le64\) is resonant with field \(\le11660\), which is resonant with meter \(\le95\); the chain continues to field \(\le17297\), meter \(\le141\), and on through 209, 309, 457 (factor \(s_{\max}/s_{\min}\) per step). This is the interlock theorem.
- **The failing estimate.** It is the co-rotating cross energy of the resonant band, \(2u_L^{\sf T}J(\Omega_LK_{LT}-K_{LT}\Omega_T)u_T\). Removing it needs a normal form along the Landau–Zener crossings \(E_n=s(t)p\), not a block-diagonal Lyapunov form.

**Targets.** Per port, \(d_{\rm tail}\le L\,(\int\|F\|+A_x\sup\|E\|+\|e_0\|)\) (PROVED Duhamel, round 2). The inputs below are \(\int\|F\|\) (MEASURED quadrature), \(A_x=18.2\) (MEASURED) and \(e_0\) (MEASURED).

| Target | Needs \(d_{\rm tail}\) below | Sum of inputs | Closes if \(L\le\) | Base bound |
| --- | --- | --- | --- | --- |
| A1 (active port 41) | \(6.5\times10^{-4}\) | \(1.63\times10^{-4}+3.5\times10^{-5}+1.0\times10^{-5}=2.08\times10^{-4}\) | 3.12 | 2.870 |
| Compact receiver | \(1.97\times10^{-3}\) | \(2.95\times10^{-4}\) | 6.7 | 2.870 |

- **A1 and the compact receiver's rate bound are conditional.** Both would follow from the base bound 2.870 if the infinite system had the same constant. They also need a rigorous \(A_x\) and a rigorous \(e_0\). The integration-by-parts bound on \(e_0\) (\(7.3\times10^{-4}\) per port) alone exceeds the A1 budget, and it also exceeds the error budget for the compact receiver.
- **A2 stays OPEN.** Any \(|F|\) route gives at least \(1.6\times10^{-4}\) against \(2.9\times10^{-5}\).

**Status.** A1, A2 and the compact receiver's rate bound remain OPEN rigorously. Three rigorous inputs remain:
1. **The decisive one:** an infinite-system propagator bound of at most 3.12, which needs a crossing normal form for the resonant band.
2. A validated \(A_x\), meaning a rigorous SVD of the cross operator on a time grid plus a Lipschitz bound.
3. A contour-shift bound on the collector content above 6400, of order \(10^{-5}\).

### 2026-12-01 round 4: Landau–Zener crossings and the leakage term

Preregistration sha256 `30f0e281…7cf1`, with scores appended: 4 hits, 1 partial miss, 1 unscored. Receipts are in `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)): `lz_chain.out` and `r4-leak.json` (job-51d0fcfc6284; smoke job-664212ee5afd).

**Where the crossings cost nothing.** Split the meter–field coupling into its co-rotating (passive) and counter-rotating (active) halves.
- **Passive half.** It generates a flow in \(U(n)\subset Sp(2n,\mathbb R)\), which preserves the number norm. That norm is the plain row norm \(\sum|m|^2+\sum|f|^2\). Every Landau–Zener crossing \(E_n=s(t)p\) is therefore exactly unitary in this norm, and chaining the crossings 64 → 95 → 141 → … adds nothing to the propagator constant (standard; CITED as the passive subgroup of the symplectic group).
- **Active half.** Only this half changes the number norm. Across the cut it oscillates at \(E_n+sp\ge E_{36}+s_{\min}6400\approx1400\).

**The Landau–Zener chain (CHECKED arithmetic, `lz_chain.py`).**
- **Definitions.** Meter \(n\) crosses field mode \(p\) when \(s(t)p=E_n\). The sweep is \(\alpha=\dot s\,p\) and the co-rotating coupling is \(V=g\,\mathrm{sw}\,|Z_{np}|/2\).
- **Per-mode values.** \(\alpha\) runs from 585 to 4648, growing like \(E_n\). The per-mode exponent \(2\pi V^2/\alpha\) is at most \(8.4\times10^{-4}\).
- **Band sums.** \(\Lambda_{36}=0.10\), \(\Lambda_{50}=0.019\), \(\Lambda_{64}=3.4\times10^{-3}\), \(\Lambda_{95}=4.5\times10^{-5}\), \(\Lambda_{141}=1.4\times10^{-8}\).
- **Summability.** The chain is summable, faster than geometrically, because the resonance sits at \(p\approx0.78k_n\) on the \(\operatorname{sinc}^6\) flank. Summed over retained meters, the omitted-band part is \(\sum_{n<65}\Lambda_n^{\rm cut}=0.63\), with a single-mode maximum of 0.049 (\(n\approx42\)).
- **Meaning.** These are transfer probabilities, not growth factors: the retained meters hand at most about 5% each to the omitted band, and the hand-off is unitary.

**The cut-free Lyapunov form, and the estimate that fails (MEASURED).** Take \(V(t,w)=\|\Phi_B(t_s,t)w_B\|^2+\|w_T\|^2\), with \(\Phi_B\) the base propagator and \(T\) everything omitted.
- **The bound.** If the tail and the cross coupling are passive (counter-rotating terms averaged away), then \(V'=2\langle(\Phi_B^{\sf T}\Phi_B-I)w_B,\,C_{BT}w_T\rangle\) exactly. Since \(V\ge\|w\|^2/L_B^2\), this gives \(\|\Psi(t_s,\sigma)\|\le L_B\exp(\tfrac12L_B^2I_{\rm leak})\), where \(I_{\rm leak}=\int\|(\Phi_B^{\sf T}\Phi_B-I)C_{BT}\|\,dt\).
- **Measured value.** At 4096 steps, with the omitted field up to 19200, \(I_{\rm leak}=0.328\). The peak integrand is 2.24 at the switch peak, where \(\|C_{BT}\|=100\) and the non-normality on the meter block is 2.4–3.8.
- **Resulting bound.** \(L_\infty\le2.870\,e^{0.5\times8.24\times0.328}=11.1\).
- **What closure needs.** \(I_{\rm leak}\le0.020\) closes A1 (\(L\le3.12\)), and \(I_{\rm leak}\le0.21\) suffices for the compact receiver (\(L\le6.7\)). Neither holds with absolute values.
- **The failing estimate.** It is \(|\langle(\Phi_B^{\sf T}\Phi_B-I)w_B,C_{BT}w_T\rangle|\le\|(\Phi_B^{\sf T}\Phi_B-I)C_{BT}\|\,\|w_B\|\|w_T\|\), which discards the crossing phase. The integrand oscillates at the detuning \(E_n-s(t)p\), so integrating it by parts along each crossing should replace \(\int\|C_{BT}\|=18.2\) by Landau–Zener-scale factors \(\sqrt{\Lambda}\le0.22\).

**Status.** A1, A2 and the compact receiver's rate bound remain OPEN. The rigorous \(A_x\) and the contour-shift bound on \(e_0\) were not attempted, because the propagator step did not close. The exact remaining charge has three parts:
1. An oscillatory (crossing-by-crossing integration-by-parts) bound on the leakage integral: below 0.020 for A1, below 0.21 for the compact receiver.
2. A first-order normal form for the counter-rotating cross and tail terms. Its size is about \(\|C_{\rm act}\|/(E+sp)\approx0.04\) (ASSERTED).
3. The rigorous \(A_x\) and \(e_0\) from round 3.

The compact receiver is closest to its threshold: the absolute leakage 0.328 is 1.6 times its threshold.

### 2026-12-01 round 5: keeping the crossing phase, and a larger base

Preregistration sha256 `2f40db76…eb89`, with scores appended: 4 hits, 1 miss. Receipts are in `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)): `round5_laptop.py`/`.out`, `r5-ibp.json` (job-8b76da3b5ce1; smoke job-0a7b7928cee7), `r5-leak65-1024.json` (job-7e89eb2d2071) and `r5-leakext-1024.json` (job-a0e254fe2780; smokes job-60a9db2c3831 and job-de5cbea20c78). A first 2048-step run of the larger base, job-57b4864829aa, hit the 880 s timeout and wrote nothing; it was rerun at 1024 steps after the step calibration below. Custody is in `jobs.json` under `round5`.

**Integrating the leakage by parts does not gain (MEASURED, `r5-ibp.json`).** One integration by parts of \(\int\langle Xw_B,C_{BT}w_T\rangle\,dt\), with \(X=\Phi_B^{\sf T}\Phi_B-I\), against the cross detuning \(\delta_{np}=E_n-s(t)p\) trades the integrand for \(\big(\|\dot X C_{BT}\|+\|XC_{BT}\|\,\|C_{BT}\|\big)/\delta_{\rm eff}\). Here \(\delta_{\rm eff}\) is the \(|Z_{np}|\)-weighted detuning over the omitted band.
- **Measured ratios at the switch peak.** \(\delta_{\rm eff}=275\), but \(X C_{BT}\) changes at rate \(\|\dot XC_{BT}\|/\|XC_{BT}\|=1381\). The base factor is five times faster than the phase it is meant to ride on: \(r_X=5.02\) at the peak and 4.91 (median) across the active window. The \(w_T\) term is the smaller part, \(\|C_{BT}\|/\delta_{\rm eff}=0.364\).
- **Net effect.** The one-step remainder is 5.39 times the absolute integrand at the peak. Integrated, the estimate is 1.82, against 0.328 with absolute values.
- **Why the phase cannot be kept this way.** A passive (unitary) \(\Phi_B\) lies in \(Sp(2n)\cap O(2n)\), so \(X=0\) for it (PROVED, standard). The non-normality \(X\) is therefore made entirely of the active part of the base flow. That part rotates at the counter-rotating frequency \(E_n+sp\gtrsim1400\); the measured rate of 1381 matches this, but the identification is ASSERTED.
- **Consequence.** The base is non-perturbatively active (\(\rho=1.02\)), so no first-order frame makes \(X\) slow. The crossing phase and the base's own active phase do not separate, and the stationary points of the joint phase are sum-frequency resonances, not the Landau–Zener crossings (ASSERTED). Crossing-by-crossing stationary phase therefore does not apply to this integrand, and the rigorous non-stationary remainder (task 2) was not built.

**The realized leakage is negligible; the Lyapunov form is the loss (MEASURED, `norm2048.json`).** At 2048 steps, the window propagator norms of the 65×6400 and 97×12800 truncations agree to \(2.4\times10^{-10}\) to \(6.1\times10^{-10}\), in both the plain and energy norms and in both windows. The omitted band moves the measured top singular value by about \(10^{-9}\). The Lyapunov bound instead charges a factor \(e^{\frac12L_B^2I_{\rm leak}}=3.86\).

**Moving the cut (MEASURED, `r5-leak65-1024.json`, `r5-leakext-1024.json`).** Take the base to be 97 meters with field band 12800, and the tail to be \(p>12800\).
- **Step check.** For the 65×6400 base, 1024 steps give \(I_{\rm leak}=0.3304\), against 0.3283 at 4096 steps (0.6%).
- **Cutoff check.** Tail cutoffs of 19200, 25600 and 51200 give the same value to \(10^{-13}\). The cross coupling beyond 19200 (65 meters) or 25600 (97 meters) is negligible numerically. An analytic far-tail bound is still OPEN.
- **Larger base.** \(I_{\rm leak}=0.164\), with peak integrand 1.11 against 2.24. \(\int\|C_{BT}\|\) is unchanged at 18.14, so the gain comes entirely from a smaller \(X\) on the meters that couple to the new tail.
- **Thresholds.** With \(L_B=2.870\), the compact receiver needs \(I_{\rm leak}\le0.205\) and A1 needs \(I_{\rm leak}\le0.020\).
- **Propagator bound.** \(L_\infty\le2.870\,e^{0.5\times8.24\times0.164}=5.64\). This uses \(L_B=2.870\) from the 65-system certificate; its transfer to the 97×12800 base is ASSERTED from the \(10^{-10}\) norm agreement. With the measured larger-base norm 2.7625 instead, the bound is 5.16.
- **Compact receiver (port 30).** The tail inputs are \(1.90\times10^{-4}+7.4\times10^{-5}+3.1\times10^{-5}=2.95\times10^{-4}\), so \(d_{\rm tail}\le5.64\times2.95\times10^{-4}=1.66\times10^{-3}\), below the threshold \(1.97\times10^{-3}\). This leaves a 16% margin under the measured propagator estimate.
- **A1 and A2.** Neither closes: 0.164 is eight times the A1 threshold. On two points the leakage halves when the band doubles; extrapolating, A1 would need about a 16-fold larger band (ASSERTED).

**Status.** The compact receiver's tail bound now holds with every factor MEASURED or certified, but it is not PROVED. A1 and A2 remain OPEN. The rigorous \(A_x\) and the contour-shift \(e_0\) bound were not attempted, because the propagator step closed only at the measured level. The compact receiver's rate proof still requires the following estimates.
1. A propagator certificate for the 97×12800 base, re-running round 3's method. Measured step cost is 2.9 times that of the 65-system, so about 15 jobs of 5 minutes each.
2. A rigorous \(I_{\rm leak}\): an interval enclosure of \(X\) taken from that certificate, plus an analytic bound on \(C_{BT}\) for \(p>25600\).
3. The passive-tail step, i.e. the first-order normal form for the counter-rotating cross and tail terms (size about 0.04, ASSERTED in round 4).
4. The rigorous \(A_x\) (MEASURED 18.2) and \(e_0\): the measured value is \(3.1\times10^{-5}\), against an integration-by-parts bound of \(1.37\times10^{-3}\), which alone would exceed the margin.

<a id="2026-12-01-round-6-rigorous-e0-and-a_x-and-where-the-witness-theorem-stops"></a>

### 2026-12-01 round 6: rigorous e0 and A_x, and where the rate proof for the compact receiver stops

Preregistration sha256 `d630112c…fc5c`, with scores appended: 4 hits, 1 miss, and 1 probabilistic item. Receipts are in `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)):
- `r6-e0.json` from `btz_e0_contour.py` ([source 33](#notebook-source-33)) (job-70b19667d67f; smoke job-c84d54ff2796);
- `r6-ax.json` from `btz_ax_rigorous.py` ([source 34](#notebook-source-34)) (job-90f0b46a72ea; smoke job-9fe0d4cc0344);
- `ports_W.json` (from `e0_explore.py`);
- `e0_sanity.out`, `nf_check.out` and `active_part_check.out`.

Custody is in `jobs.json` under `round6`. The order was step 1, then 2, then 3, stopping at the first failure. Step 3 failed, so step 4 was not run.

**Step 1: e₀ by a contour shift (PROVED, interval arithmetic).**
- **The object.** The collector rows above the cut are \(f_r(p)=i\,\mathrm{car}(p)\,h_w\,e^{ipc}J_r(ph_w)\), where \(J_r(\xi)=\int_{-1}^{1}b(z)P_r(z)e^{i\xi z}dz\). Here \(b=e^{1-1/(1-z^2)}\), and \(P_r\) is the degree-8 trigonometric polynomial given by the port weights.
- **Correcting the premise.** The window \(b\) has compact support, so it is not entire. Its transform is entire in \(\xi\), but it decays only like \(e^{-\sqrt\xi}\), set by endpoint saddles at \(z=\pm1\mp e^{\mp i\pi/4}/\sqrt{2\xi}\). The shift therefore goes in the window variable \(z\), not in \(p\), and the strip width is \(1/2\).
- **The contour.** It runs along the rays \(z=\pm(1-y)+iy\), \(y\in[0,\tfrac12]\), joined by a segment at height \(\tfrac12\).
  - On the strip, \(\operatorname{Re}\frac1{1-z^2}=\tfrac12\operatorname{Re}\frac1{1-z}+\tfrac12\operatorname{Re}\frac1{1+z}\), and both halves are positive.
  - On each ray the singular half equals \(1/(4y)\) exactly, so \(|b|\le e^{1-1/(4y)-g(y)}\) there, and \(|b|\le e\) on the segment.
  - The small arcs at \(\pm1\) vanish.
- **Endpoint interference.** The two endpoint contributions are \(e^{\pm i\xi}\) times slowly varying amplitudes. Abel summation bounds their cross term over the lattice, using \(|\sum e^{2ij\delta}|\le1/\sin\delta\) with \(\delta=h\,h_w=0.096\). This adds 13% to the square (6% to the bound).
- **Far tail (\(p>40000\)).** There \(|J|\le A\,M(\xi-8\pi)\), with \(M(w)\le2\sqrt\pi e\,w^{-3/4}e^{-\sqrt w}(1+\tfrac3{8\sqrt w})+e^{1-w/2}\). This uses Gradshteyn–Ryzhik 3.471.9 and DLMF 10.40.10 (CITED, spot-CHECKED) and contributes below \(10^{-23}\) to the square.
- **Arithmetic.** Exponentials, cosines and sines are mpmath intervals at 80 bits over 1240 subintervals. Sums of nonnegative floats are inflated by the standard rounding bound.
- **Result.**
  - **Compact receiver.** \(e_0\le3.88\times10^{-5}\) (rows \(7.9\times10^{-6}\) and \(3.80\times10^{-5}\)). The measured value is \(3.11\times10^{-5}\) (ratio 1.25), and the bound is 35 times tighter than the integration-by-parts bound \(1.37\times10^{-3}\). It uses 46% of the \(8.5\times10^{-5}\) budget.
  - **A1 port 41.** \(e_0\le1.31\times10^{-5}\), against a measured \(1.03\times10^{-5}\).
  - **Pointwise check.** \(|J(\xi_0)|\le R_A+R_B+S\) holds on all four rows.

**Step 2: rigorous \(A_x\) (PROVED, under the certificate's libm assumption).**
- **Structure.** \(G\) couples meter \(n\) to field \(p\) through the unit functional \(\langle -iE_n,m_n\rangle\) and \(Z_{np}\).
  - \((1-P)GP\) maps retained meters to the omitted field and the retained field to omitted meters. Its norm is therefore the larger of two block norms.
  - The field-side factor \(ie^{ixp}\) is unitary, so \(\|(1-P)G(t)P\|=g\,\mathrm{sw}(t)\,s(t)\,\sigma(s(t))\), where \(\sigma\) depends on \(s\) alone.
- **The bound.**
  - \(s\) is bounded on each of 4096 cells from the exact rational Hermite pieces, and \(\mathrm{sw}\) by interval arithmetic.
  - \(\sigma\) is evaluated on an \(s\) grid of 3436 points (\(ds=1.5\times10^{-5}\)) with the certificate's Gram–Gershgorin bound plus entry errors.
  - Frobenius tails cover the omitted columns (field above 25600, \(8.3\times10^{-3}\)) and rows (meters from 193, \(4.6\times10^{-6}\)).
  - Between grid points, a Lipschitz constant \(2.3\times10^5\) in \(s\) comes from \(|\partial_s\operatorname{sinc}^6|\le12\min(1,1/\pi|y|)^5/s\).
- **Result.** \(A_x\le18.223\) (midpoint value 18.161), and the omitted-meter block is at most \(1.9\times10^{-3}\). The contamination is at most \(18.223\times4.04\times10^{-6}=7.36\times10^{-5}\), with \(\sup\|E\|\) certified in round 3.

**A sharper leakage inequality (PROVED).** In the round-4 Lyapunov argument, write \(a=\|\Phi_Bw_B\|\) and \(b=\|w_T\|\).
- **The step.** For the symplectic base, \(\|\Phi_B^{-1}\|=\|\Phi_B\|\le L_B\), so \(\|w_B\|\le L_Ba\). Then \(2\|XC\|\|w_B\|\|w_T\|\le L_B\|XC\|(a^2+b^2)\), which gives \(\|\Psi\|\le L_B\exp(\tfrac12L_BI_{\rm leak})\), where round 4 had \(\exp(\tfrac12L_B^2I_{\rm leak})\).
- **With the certified base.** Take the 65×6400 base (\(L_B=2.870\), round 3) and the measured \(I_{\rm leak}=0.328\). Then \(L_\infty\le4.60\). The compact receiver inputs are \(1.90\times10^{-4}+7.36\times10^{-5}+3.88\times10^{-5}=3.02\times10^{-4}\), so \(d_{\rm tail}\le1.39\times10^{-3}<1.97\times10^{-3}\), a 29% margin.
- **Step 4 is unnecessary.** The compact receiver no longer needs the 97×12800 certificate.
- **Conditions.** This still needs the passive-tail step, a rigorous \(I_{\rm leak}\) and a rigorous \(\int\|F\|\). A1 would need \(I_{\rm leak}\le0.058\) on this base.

**Step 3 fails: the tail is not passive, and a first-order normal form does not repair it (MEASURED; algebra CHECKED).**
- **Symmetric part = counter-rotating half.** The symmetric part of the meter–field generator is exactly its counter-rotating (antilinear) half, with norm \((g/2)\sigma_{\mathbb C}(Z)\). The antisymmetric part is the co-rotating half, with the same norm (`active_part_check.out`, residuals \(10^{-16}\)).
  - The round-4 identity \(V'=2\langle Xw_B,C_{BT}w_T\rangle\) therefore holds only without the symmetric part.
  - In general \(V'\) gains \(4\langle w_B,S_{BT}w_T\rangle+2\langle w_T,S_{TT}w_T\rangle\).
- **Sizes.**
  - \(\|S_{BT}\|=70.9\) at the peak, and \(\int\|S_{BT}\|=12.8\).
  - The tail's own active part (meters 65–96 with the omitted field) has \(\int\|S_{TT}\|=12.8\).
  - Without averaging, the extra exponent is \(L_B\times12.8=36.8\), while the compact receiver tolerates \(\ln(6.52/4.60)=0.35\).
- **Normal form.** The choice \(N_{np}=(g/2)Z_{np}/(E_n+sp)\) removes \(S_{BT}\) to first order, with \(\|N\|\le0.037\) (lowest active frequency 879). But the remainder \(\|N\|(\|G_{BB}\|+\|C_{BT}\|+\|G_{TT}\|)\) is 11.2 at the peak and 1.65 integrated. That is an exponent of about 4.7, 13 times the budget.
- **Why it fails.** Every meter couples with the same plain-norm strength, because \(\mathrm{nrm}_n\,\mathrm{car}(k_n)\) does not depend on \(n\). So the base, cross and tail blocks each have norm about 100 at the peak, and the coupling band \(p\approx k_n\) crosses every cut.
  - No choice of cut makes the cross coupling small: \(\int\|C_{BT}\|=18.14\) for the 97×12800 base too. Only its phase can.
  - A second-order average would need the base's own active part to be slow. Round 5 measured it rotating at 1381, comparable to the active frequencies, so higher orders also fail (ASSERTED).
- **Not attempted, per the stop rule.** The rigorous \(I_{\rm leak}\), the analytic far tail for the 97 base, and the 97×12800 certificate.

**Status.** The calculation leaves the compact receiver's continuum rate open.
- **Rigorous so far:** \(e_0\le3.88\times10^{-5}\), \(A_x\le18.22\), contamination at most \(7.36\times10^{-5}\), the sharper leakage inequality, and \(L_B=2.870\) (round 3).
- **Exact remaining charge:**
  1. A bound on the full-system propagator that holds with the counter-rotating terms present. The plain-norm Lyapunov route needs them averaged, and first-order averaging costs about \(e^{4.7}\). The energy route lost \(e^{4.8}\) in round 2.
  2. A rigorous \(I_{\rm leak}\). The 16384-step discrepancy \(\delta=0.0099\) gives \(\|\Delta X\|\le0.057\), which adds up to 1.03. A 65536-step certificate would cut this to about 0.065 (\(\tau^2\) scaling ASSERTED).
  3. A rigorous \(\int\|F\|\).

### 2026-12-01 round 7: integrating out the omitted field, and where BTZ stops

Preregistration sha256 `aa1aa52a…683b`, with scores appended: 3 hits, 1 miss. The receipt is `r7-kernel.json` in `code/results/btz-mellin-tail/` ([source 28](#notebook-source-28)), produced by `btz_memory_kernel.py` ([source 35](#notebook-source-35)) (job-886e8ae68fad; smoke job-8e1fb3c0eb69). Custody is in `jobs.json` under `round7`.

**The reduction.** Treat the omitted field \(T_1=(6400,\infty)\) as free; in the interaction picture its free phases sit inside \(Z\). Then
\[w_{T_1}(u)=w_{T_1}(t_0)+\int_{t_0}^{u}G_{T_1B}(s)\,w_B(s)\,ds,\]
and the retained equation gains the memory term \(\int K(u,s)\,w_B(s)\,ds\), with \(K(u,s)=G_{BT_1}(u)\,G_{T_1B}(s)\).
- **The kernel (PROVED from the step_exact generator).** As a map, \(K(u,s)\) sends the unit functionals \(q_m=\langle-iE_m(s),m_m\rangle\) to \(E_n(u)\,\kappa_{nm}(u,s)\), where \(\kappa_{nm}=-g^2\sum_p\operatorname{Im}\big(\overline{Z_{np}(u)}Z_{mp}(s)\big)\). Hence \(\|K(u,s)\|=\sigma_{\max}(\kappa)\).
- **The Volterra/Grönwall bound** is \(L\le L_B\exp\big(L_B\iint_{s<u}\|K\|\big)\).

**Measured size (MEASURED, 400×400 time grid, field up to 19200).**
- **Total.** \(\iint_{s<u}\|K(u,s)\|\,ds\,du=34.18\); a 40×40 grid gives 34.17. For comparison, \(\tfrac12(\int\|C_{BT}\|)^2=164.9\).
- **At equal times** \(\|K(t,t)\|=1.004\times10^4\), which is \(\|C_{BT}\|^2\) to 0.2%.
- **Memory length.** At the peak, \(\|K(u,u-\ell)\|\) is still 85% of its equal-time value at lag \(\ell=0.009\), and halves only near \(\ell=0.018\). Lags from 0.002 to 0.05 carry 27.6 of the 34.2.
- **Why the memory is long.** Each meter's coupling is the narrow \(\operatorname{sinc}^{12}\) lobe around \(p=k_n\), roughly a Gaussian with \(\sigma_p=0.159/c\approx520\). It stays coherent for \(1/(s\sigma_p)\approx0.015\), the Landau–Zener crossing time (ASSERTED estimate; it matches the measured half-decay).
- **Bound.** The Volterra exponent is \(L_B\times34.18=98\), so this route gives \(L_\infty\le2.87\,e^{98}\). The resulting error exceeds the compact receiver's tolerance.

**Why \(\|K\|\) is large although the measured leakage is \(6\times10^{-10}\).**
- **The kernel measures the exchange, not its effect.** \(\|K\|\) measures the coherent exchange between the retained meters \(n\in[36,64]\) and the omitted band at their crossings. That exchange is real (Landau–Zener transfers summing to 0.63, round 4), but its co-rotating half is antisymmetric (CHECKED, round 6), so it moves content without changing the norm.
- **What the \(6\times10^{-10}\) measures.** It is the change in the top singular value of the window propagator, and the amplified direction lives in low modes that do not reach the cut (round 2).
- **What any norm-based bound loses.** Grönwall, Volterra or Lyapunov bounds take \(\|K\|\) or \(\|C_{BT}\|\) at face value and cannot use the sign or unitarity of the passive exchange. That is the common loss in rounds 4–7.
- **The omitted modes are not all free.** Meters \(n\ge65\) couple to the omitted field with \(\|G_{TT}\|=100.2\) (round 6), so the exact tail propagator is not the free one either.
- **Stopped.** Per the plan, BTZ stops here.

**Where the BTZ tail bound stands.**
- **PROVED.**
  - The Duhamel reduction \(d_{\rm tail}\le L(\int\|F\|+A_x\sup\|E\|+\|e_0\|)\) (round 2).
  - The base propagator bound \(L_B=2.870\) (round 3) and the certified \(\sup\|E\|\) (round 3).
  - \(e_0\le3.88\times10^{-5}\) and \(A_x\le18.223\) (round 6).
  - The leakage inequality \(\|\Psi\|\le L_Be^{L_BI_{\rm leak}/2}\), which holds given a passive tail (round 6).
- **MEASURED.**
  - \(\int\|F\|=1.90\times10^{-4}\) and \(I_{\rm leak}=0.328\).
  - Truncation agreement of the propagator norm to \(6\times10^{-10}\).
  - At the measured level the compact receiver meets the error threshold: \(d_{\rm tail}\le1.39\times10^{-3}<1.97\times10^{-3}\).
- **OPEN.** A bound on the infinite-system propagator that holds with the counter-rotating terms present and does not charge the passive exchange by its size. This means a structure-preserving estimate that uses the antisymmetry of the co-rotating half, not a norm estimate. A1 and A2 remain OPEN as well.

<a id="2026-12-04-original-compact-continuum-witness"></a>

### 2026-12-04 continuum rate of the original compact receiver

The frozen compact current at port 30 gives a positive rate on the prescribed BTZ geometry after lifting both mode cutoffs and the time and field mesh. A real row defect, weighted at each insertion by the subsequent infinite-space logarithmic bound, gives a Frobenius error below $1.173\times10^{-3}$ against the original $1.97\times10^{-3}$ target. The Golden Bridge spectral integral supplies the positive bound on the omitted forcing. The continuous-time enclosure uses polynomial trial rows, exact Gauss norms, and an analytic time interpolation remainder. After the field mesh, collector normalization, and source charges, the original signed Bell functional gives a lower bound of **$0.2049$ bits per independent use** under the archived floating-point model. A1 and A2 for the calibrated active mixture retain their original thresholds. [Proof and replay](support/btz-golden-bridge-receiver-defect.md#enclose-the-continuous-port-30-witness) · [Complete rate ledger](receipts/port30-witness-budget.json)

## Rail coherence with the same click and population records

In the arithmetic gluing, two marked branches give the same curve parameter. If those branches label a qubit, reading the branch as a classical bit keeps its populations and erases its relative phase. The optical receiver admits the same controlled comparison. On the successful output of the frozen receiver, dephase the output rail in the $|0\rangle,|1\rangle$ basis and keep the erasure block. This preserves all four joint rail populations for the Bell input, so the computational-basis transition probabilities and the click rate agree. The matched control changes the retained quantum state. [Arithmetic two-branch theorem](../../math/hidden-information/109-arithmetic-monograph.md#proposition-209-the-section-parameter-has-two-109-adic-preimages)

Let $J_s$ be the subnormalized success block of the normalized Choi state, $p=\operatorname{tr}J_s$, $a=\langle\Phi^+|J_s|\Phi^+\rangle$, and $w=a-p/2$. In the rail basis put $u=(J_s)_{00,11}$ and $v=(J_s)_{01,10}$. Then

$$
w=\operatorname{Re}u-\tfrac12\bigl((J_s)_{01,01}+(J_s)_{10,10}\bigr).
$$

An experiment can read the phase directly by preparing either rail superposition $(|0\rangle\pm|1\rangle)/\sqrt 2$ with equal probability, reading $X$ on success, and guessing uniformly on erasure. Its success probability is $1/2+\operatorname{Re}(u+v)$ by the Choi identity. Positivity of $J_s$ bounds $|v|$ by half the sum of the two crossed rail populations, so this probability is at least $1/2+w$. In the replay we also evaluate the archived four-mirror contrasts at ticks $14,41,68,95$ on both Choi matrices. The native phase observable gives a nonzero contrast on the original output and zero on the dephased control. These are simulated readouts of the stored optical channels. [Four-mirror replay and matched control](receipts/port30-rail-coherence.json)

| Finite receiver and read | Receipt | Bell overlap given success | Phase-sign accuracy with erasure |
| --- | ---: | ---: | ---: |
| Port 30, coherent | 0.821241 | 0.997769 | 0.909498 |
| Port 30, dephased | 0.821241 | 0.499317 | 0.500000 |
| Frozen 4800-calibration mixture, coherent | 0.608765 | 0.999729 | 0.804274 |
| Frozen 4800-calibration mixture, dephased | 0.608765 | 0.499911 | 0.500000 |

### Distance to an entanglement-breaking channel

For every separable Choi state, its locally projected success block satisfies $a\le p/2$. The Bell observable $W=|\Phi^+\rangle\langle\Phi^+|-\Pi_s/2$, where $\Pi_s$ projects onto the full success space, has spectral range one with value zero on erasure. Thus $w>0$ is a lower bound on the normalized Choi trace distance to any entanglement-breaking channel on the same interface.

For a Bell-diagonal success block and a separable erasure block this bound is sharp when $a>p/2$. Move weight $w$ from $\Phi^+$ to $\Phi^-$. Every new Bell weight is at most $p/2$, hence the success block is separable. The erasure block and reference marginal are unchanged, so the resulting Choi state defines a trace-preserving entanglement-breaking channel. It has the same rail populations as the original, and its trace distance is $w$. This gives distances $0.408788$ for finite port 30 and $0.304218$ for the finite calibrated mixture. Full dephasing is the matched contrast in the table and sits slightly farther away. [Separability by partial transpose in two-qubit systems](https://arxiv.org/abs/quant-ph/9605038) · Choi matrices and boundary check ([source 36](#notebook-source-36))

### A continuum phase bound on the original port 30

The existing port-30 certificate bounds the two-row error by $d\le0.001172317$ on the full infinite lattice and in continuous time. The direct Weyl estimate above applies to $W$ with $\Delta=1$ and $g_s=-1/2$. After the Gaussian factor is removed, the two input-weight eigenvalues are $(r^2-1)/2$ and $-1/2$. Their absolute sum is $r^2/2+(1-r^2)_+$. The row error therefore costs at most

$$
3d\int_0^\infty r^4 e^{-r^2/2}\left(\frac{r^2}{2}+(1-r^2)_+\right)\,dr
\ \le\ \left(\frac{45\sqrt{2\pi}}4+\frac6{35}\right)d .
$$

The term $6/35$ uses $e^{-r^2/2}\le1$ on $0\le r\le1$. For a uniform error in the characteristic matrix, the corresponding $r^3$ weight has integral at most $1+\sqrt{17}$ by Cauchy–Schwarz. This factor converts the archived relative field Gram and packet errors to an error in the expectation of $W$. A relative bracket error $\varepsilon$ changes the normalization of a displacement by the inverse square root of the bracket. The relative squared-displacement and packet-projection allowances are bounded by $\varepsilon/(1-\varepsilon)$, which can be used in the same characteristic-matrix estimate. The source-cutoff allowance uses the Bell-input state distance. [Direct row estimate](#a-direct-two-observable-bound-for-the-limiting-rate) · [Mesh bounds for compact smears](#remove-the-field-momentum-mesh-by-compact-support) · [Continuous-time row and entry enclosures](support/btz-golden-bridge-receiver-defect.md#enclose-the-continuous-port-30-witness)

| Term in the Bell-expectation bound | Value |
| --- | ---: |
| Finite center, enclosed covariance and transfer | $w>0.408781$ |
| Row error charge | $<0.033260$ |
| Field mesh charge | $<0.008649$ |
| Normalization charge | $<1.50\times10^{-7}$ |
| Source cutoff charge | $<3.49\times10^{-21}$ |

The interval replay gives **$w>0.36687$** for the original compact receiver with the full field, all meter modes, and continuous time on the prescribed geometry. In particular $\operatorname{Re}u>0.36687$, and the phase-sign test succeeds with probability above **86.68%** even when erasures are guessed randomly. The same $w$ bounds the distance to entanglement-breaking channels from below. This result inherits the archived floating-point error model. The 4800-calibration mixture in the table is a finite comparison. The continuum certificate here is for port 30. [Original rate ledger](receipts/port30-witness-budget.json) · [Rail-coherence certificate](receipts/port30-rail-coherence.json)

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · [The BTZ receiver's clock and its local stress](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/btz-autonomous-clock-and-local-receiver.md)
- <a id="notebook-source-2"></a>Source 2 · `prime-spf-exploration/2027-03-18/btz-finite-energy-receipt/btz_outgoing_field_recovery.py`
- <a id="notebook-source-3"></a>Source 3 · [Archive record for btz-outgoing-field-recovery.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-78)
- <a id="notebook-source-4"></a>Source 4 · [Loaded material calibration and the joint BTZ focusing and receipt read](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/btz-loaded-material-and-joint-receipt-replay.md)
- <a id="notebook-source-5"></a>Source 5 · [Signed opening residual for the physical JT receiver · Signed residual transfer](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-signed-continuum-action.md#signed-residual-transfer)
- <a id="notebook-source-6"></a>Source 6 · [Archive record for btz_limiting_choi_budget.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-11)
- <a id="notebook-source-7"></a>Source 7 · `obsidian/artifacts/btz-limiting-choi-budget-2026-11-30.json`
- <a id="notebook-source-8"></a>Source 8 · [The two-sided BTZ portal as a joint geometry and receipt experiment · Recover the joint channel for a common clock order](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/btz-two-sided-portal-geometry-and-receipt.md#recover-the-joint-channel-for-a-common-clock-order)
- <a id="notebook-source-9"></a>Source 9 · [Archive record for btz_bell_rate_radius.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-6)
- <a id="notebook-source-10"></a>Source 10 · `obsidian/artifacts/btz-bell-rate-radius-2026-11-30.json`
- <a id="notebook-source-11"></a>Source 11 · [Archive record for golden_observer_transfer_check.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-50)
- <a id="notebook-source-12"></a>Source 12 · `obsidian/artifacts/golden-observer-transfers-2026-12-01.json`
- <a id="notebook-source-13"></a>Source 13 · [Archive record for btz_optical_mesh_bound.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-14)
- <a id="notebook-source-14"></a>Source 14 · [Archive record for btz-quantum-absorbing-ring.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-79)
- <a id="notebook-source-15"></a>Source 15 · [Archive record for btz-optical-mesh-bound.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-77)
- <a id="notebook-source-16"></a>Source 16 · [Archive record for btz-frozen-rate-refinement.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-62)
- <a id="notebook-source-17"></a>Source 17 · [Archive record for btz_frozen_rate_refinement.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-9)
- <a id="notebook-source-18"></a>Source 18 · [Gaussian Partner Modes and Mirror Recovery at the RST Cut · What the finite mirror bank can recover](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/rst-modular-mirror-recovery.md#what-the-finite-mirror-bank-can-recover)
- <a id="notebook-source-19"></a>Source 19 · [Archive record for report.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-61)
- <a id="notebook-source-20"></a>Source 20 · [Archive record for btz_row_defect_certificate.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-21)
- <a id="notebook-source-21"></a>Source 21 · [Archive record for btz-row-defect-certificate](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-80)
- <a id="notebook-source-22"></a>Source 22 · [Pre-registered predictions: BTZ row-defect certificate](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/code/results/btz-row-defect-certificate/golden-prereg-btz.md)
- <a id="notebook-source-23"></a>Source 23 · [Archive record for knot2048.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-83)
- <a id="notebook-source-24"></a>Source 24 · [Archive record for cert2048.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-82)
- <a id="notebook-source-25"></a>Source 25 · [Archive record for btz_bracket_tail_certificate.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-7)
- <a id="notebook-source-26"></a>Source 26 · [Archive record for bracket-tail.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-81)
- <a id="notebook-source-27"></a>Source 27 · [Archive record for btz_mellin_tail_bound.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-12)
- <a id="notebook-source-28"></a>Source 28 · [Archive record for btz-mellin-tail](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-63)
- <a id="notebook-source-29"></a>Source 29 · [Archive record for positivity_witness.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-75)
- <a id="notebook-source-30"></a>Source 30 · [Archive record for frozen_generator_check.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-64)
- <a id="notebook-source-31"></a>Source 31 · [Archive record for merge_round3.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-65)
- <a id="notebook-source-32"></a>Source 32 · [Archive record for btz_row_defect_certificate_hist.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-22)
- <a id="notebook-source-33"></a>Source 33 · [Archive record for btz_e0_contour.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-8)
- <a id="notebook-source-34"></a>Source 34 · [Archive record for btz_ax_rigorous.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-5)
- <a id="notebook-source-35"></a>Source 35 · [Archive record for btz_memory_kernel.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-13)
- <a id="notebook-source-36"></a>Source 36 · [Archive record for btz_rail_coherence_check.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-20)
