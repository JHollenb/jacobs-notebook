---
title: "ABJM Contour, Spectral, and Detector Recovery Proofs"
type: technical-supplement
status: draft
date: 2026-11-28
tags: [abjm, conformal-ward-identities, spectral-recovery, quantum-detectors]
---

# ABJM Contour, Spectral, and Detector Recovery Proofs

This domain supplement collects the ABJM results previously embedded in the methodology manuscript. It keeps the hypotheses of the separated contours, finite apertures, and regulated port comparisons. The rank-two calculation ([source 1](#notebook-source-1)) supplies the compact source definitions and numerical checks. The radar probe dictionary ([source 2](#notebook-source-2)), spin-four spectral calculation ([source 3](#notebook-source-3)), and spin-six and long-family results ([source 4](#notebook-source-4)) give the other native realizations. The [methodology companion](observer-methods-supplement.md#golden-delay-recovery-theorem-for-positive-matrix-spectra) supplies the common exponential moment inverse.

## Contour and spectral proofs

#### Separated cubic contour recovery theorem

Let a regulated vacuum preparation and a vacuum-subtracted Hermitian
read $W$ have the expansion

$$
|\Psi\rangle=|\Omega\rangle+\epsilon u|\chi\rangle
 +\epsilon^2u^2|\zeta\rangle+\epsilon^3u^3|\omega\rangle+O(\epsilon^4),
\qquad u=e^{i\theta},\qquad \langle\Omega|\chi\rangle=0 .
$$

Fix a separated Euclidean contour for the operator products. Write
$w=\langle\Omega|W|\chi\rangle$, $d=\langle\Omega|\zeta\rangle$ and
$n=\|\chi\|^2$. The cubic contribution to the normalized mean is

$$
[\epsilon^3]\langle W\rangle=
2\operatorname{Re}(uB_1+u^3B_3),\qquad
B_1=\langle\chi|W|\zeta\rangle-nw-d\bar w,\quad
B_3=\langle\Omega|W|\omega\rangle-dw .
$$

Insert a common middle spectral projection in the ordered
four-insertion terms. At fixed outer source data, the projected
histories are pair vectors in a common Hilbert space. Known
orthogonal intermediate sectors may be removed at the level of
this Gram matrix. In each cell, let $p$ be the remaining squared
norm of the left history $u_{\rm L}$, $R$ the remaining Gram matrix
of the right histories $v_i$, and $y_i=\langle v_i,u_{\rm L}\rangle$.
The admissible residual cross records obey exactly

$$
y\in\operatorname{ran}R,\qquad y^\dagger R^+y\le p.
$$

Consequently a real source-phase functional
$2\operatorname{Re}\sum_j z_j^\dagger y_j$ of the unmeasured
histories, where $j$ runs over a finite set of cells and $z_j$
includes the known propagation and phase weights, lies in the
closed interval with center zero and radius

$$
2\sum_j\sqrt{p_j\,z_j^\dagger R_j z_j}.
$$

This is sharp among positive Gram completions in independent cells.
For measurable finite-norm histories the same expression with an
integral is a bound. The resolved contribution and the normalization
terms set the center of the interval for the full separated read.

**Proof.** Expanding the norm to order $\epsilon^2$ gives
$1+\epsilon^2(n+u^2d+\bar u^2\bar d)$. Multiplying its reciprocal by
the numerator gives the two displayed coefficients. The separate
middle projection turns each raw four-insertion term into a Gram
entry before connected subtractions. Positivity of
$\left(\begin{smallmatrix}p&y^\dagger\\y&R\end{smallmatrix}\right)$
requires $y$ to annihilate $\ker R$. On the range of $R$, its Schur
complement is $p-y^\dagger R^+y$. The two conditions are also sufficient
by completing the square. Cauchy–Schwarz bounds
$|\operatorname{Re} z^\dagger y|$ by $\sqrt{p z^\dagger Rz}$.
For $z^\dagger Rz>0$, the endpoints are attained by taking $y$
proportional to $\pm Rz$ with the indicated magnitude. A zero
quadratic form gives a zero interval. The choices can be made
separately on the finite collection of cells. $\square$

If some cross entries are known, first project the relevant
histories off their observed span. For a common trusted span
with Gram $G$, the estimated cross entry is
$\langle u,P_Gv\rangle$ and the remaining disk radius is
$\|(1-P_G)u\|\,\|(1-P_G)v\|$. The Gram pseudoinverse computes the
projection without choosing a basis for the physical subspace.
The radius concerns the residual **before** connected subtraction.

**Subtract a family with a bounded coefficient.** Let
$\left(\begin{smallmatrix}p_0&y_0^\dagger\\y_0&R_0\end{smallmatrix}\right)$
be the inclusive block after subtracting the other known orthogonal
families. Suppose a further orthogonal family contributes $qK$, with
$q\geq q_-\geq0$ and
$K=\left(\begin{smallmatrix}a&k^\dagger\\k&S\end{smallmatrix}\right)\succeq0$
in the same port normalization. Then the block after subtracting $q_-K$
is positive. For the target $2\operatorname{Re}(z^\dagger y_0)$,
the remaining interval has center and radius

$$
m_-=2q_-\,\operatorname{Re}(z^\dagger k),\qquad
r_-=2\sqrt{(p_0-q_-a)\,z^\dagger(R_0-q_-S)z}.
$$

The subtracted block is the sum of the other families and
$(q-q_-)K$, both positive. Applying the Schur bound to it proves the
interval. Its radius is at most the original
$2\sqrt{p_0\,z^\dagger R_0z}$ because both factors under the square root
decrease and stay nonnegative. If $q_-$ is admissible and the other
families are constrained only by positivity, the interval is sharp
among these Gram completions. Contributions already subtracted from the
block and known normalization terms add to its center when reconstructing
the full separated read.

**Golden implementation.** When a binned cut has known energy
slots, the golden-delay theorem recovers the full binned Gram
from independent Euclidean delay records, after the first digit
is resolved. Retaining all three energy indices gives the tensor
product inverse on the corresponding grid. A specified contour
functional can be read by applying the transpose inverse to its
kernel. A target weight row in the span of the measured rows
gives exact recovery from the linear records. This condition is
also necessary for uniform recovery on the positive matrix cone,
since an interior point admits small kernel perturbations of either
sign. The Schur interval uses the independent inclusive norms to
bound the read for a particular record, including records on the
boundary of the cone.

For the compact rank-two ABJM contour the free factor, interacting
stress family and interacting protected scalar family now share the
same positive Euclidean separations. The $SO(8)$-singlet component of
the protected $[0040]$ multiplet is generated by a dimension-six scalar.
On a common timelike spectral slice it gives a Gram outer product with
an exact two-stress coefficient squared of $256/675$ in free stress
units. Subtracting this outer product and the stress projection leaves
the complementary positive Gram to which the theorem applies. The
same-branch protected logarithm has a four-gap golden projector that
kills the identity pole and the constant. The remaining spectral
entries, finite source variations and dressed receiver terms require
their own input. Protected scalar projection lemma ([source 5](#notebook-source-5)) ·
Golden gap projector ([source 6](#notebook-source-6))

The dimension-six spin-four case exhibits an additional observer
kernel. Three interacting semishort supermultiplets supply the same
separated spin-four stress tensor kernel. Their exact transfer row on
the scalar-bootstrap squared coefficients is
$(245/1188,8575/164736,49/13824)$, with residue $(57,55,72)$.
Angular and spectral refinement of this conformal family recover its
aggregate weight. Separating the three supermultiplet weights
requires a supermultiplet-sensitive record. [Semishort transfer lemma
and physical contour](#abjm-spin-four-source)

At the same conformal dimension, the semishort spin-two coupling
also has a shared two-stress kernel. Its total-rank coefficient row is
$(35/1144,4/33)$ on the $(A,2)_1$ and $(A,+)_0$
bottom OPE weights. The other spin-two candidates and the semishort
scalar give exact nulls. On a fixed determinant-one shear path the
change of cubic mean from the source variables is separately
determined by lower-point stress amplitudes. [Spin-two transfer and
the normalized source-path calculation](#abjm-matched-metric-source)

**Spin-six input on the centered loaded rest cut.** At zero middle
spatial momentum and real Euclidean delay, the dimension-eight
spin-six semishorts contribute $q_6K_6$ to the $|m|=3$ Gram of the two
original compact sources and three depth apertures. Here $K_6$ is the full
generalized-free projected Gram in free stress units. In the same
normalization, the published numerical bootstrap intervals give
$q_6\in[1.48285,1.60748]$. For the raw inclusive Gram $G_{\rm inc}$ and
the sum $G_{\rm known}$ of the other resolved physical sectors at the
same read, orthogonality gives

$$
G_{\rm inc}-G_{\rm known}\succeq q_{6,-}K_6,\qquad q_{6,-}=1.48285.
$$

The computed $K_6$ supplies the block $K$ in the interval above once the
inclusive diagonal blocks are supplied on the same centered rest read.
For the full fixed-filter contour, the separate six-ordering spin-six
calculation uses all 13 helicities. Its connected addition is
$(2q_6-32/9)$ times the one-Wick unit kernel, since the interacting Wick
piece is already present in the pair baseline. On the fine numerical
panel at depth 0.95 and time zero it shifts the compact-source read by
$(3.26\pm1.31)\times10^{-7}$ per unit source at load $0.003$, with the
uncertainty quoted as the scramble standard error. The central estimate
moves under refinement. The remaining inclusive contour, metric
variations and dressed detector require their own inputs.
Spin-six transfer and normalization ([source 7](#notebook-source-7)) ·
All six orderings and detector controls ([source 8](#notebook-source-8))

#### Same-branch retarded singlet theorem for ABJM

Let $\chi$ be the dimension-six singlet of $S_4$ in the interacting rank-two theory. Use a vacuum-to-family matrix element with a positive Euclidean gap between the scalar probe pair and the stress string. The separated retarded commutator of the dimension-three probe annihilates the entire $\chi$ family in this matrix element. The dimension-four probe gives a surface term supported on $x_{12}^2=0$. To see this, the two Wightman orders differ through $(x_{12}^2)^{-(\Delta-3)}$ in the conformal three-point function with $\chi$. This factor is one for $\Delta=3$ and has a delta discontinuity for $\Delta=4$. Projections onto descendants follow by translating and smearing the third insertion. This applies to both original compact sources with two or three stress insertions on the state side. Theorem and proof on the matched contour ([source 9](#notebook-source-9))

The protected line calculation separately fixes the mixed bottom-component coefficients for $S_pS_pS_2^m$ with $p=4,6$ and $m=2,3$. For the dimension-four boundary channel, an extra weight proportional to $x_{12}^2$ removes the singlet delta while preserving a derivative of the vacuum delta. The two-template calibration matrix is a unit modulo 109 and the injected solve lifts through $109^4$. The separated three-point Ward transfer gives normalized vertex magnitudes $8/(35\sqrt3)$ and $68/(175\sqrt3)$ for the dimension-three and dimension-four probes. The compact comparison needs the signed regulated endpoint projection, the mixed bra–ket response, and the remaining source-side and local matching terms. Line data and boundary calibration ([source 10](#notebook-source-10)) · Normalized descendant vertex ([source 11](#notebook-source-11))

The dimension-two pseudoscalar gives a polynomial relative factor $x_{12}^2$. Its commutator has the same separated same-branch singlet null, including in the quadratic moving-clock term. This makes the dimension-two and dimension-three probes a candidate pair with both this exact protected null and first-order independence from the internal radius in the two-derivative model. Dimension-two corollary ([source 12](#notebook-source-12)) · Radius calibration ([source 13](#notebook-source-13))

#### Crossed Ward recovery theorem for ABJM radar probes

Let $O_\Delta$ be a unit-normalized Hermitian scalar probe in the interacting rank-two theory, with $\Delta=2$ or $3$, and let $P_\Delta$ project onto the conformal family generated by that primary. Let $|A\rangle$ and $|B\rangle$ be histories made by one stress insertion each, with Euclidean source support separated from the probe endpoints. Write $v_i^A=e^{-\eta H}O_i|A\rangle$ for a separated probe leg at endpoint $i$ with a fixed positive cut regulator $\eta$, and define $v_i^B$ in the same way. Use endpoint test functions for which these vectors have finite norm. Then the separated Ward kernel $\langle O_\Delta O_\Delta T\rangle$ and the scalar two-point normalization determine the complex matrix elements

$$
K_{ij}^{AB}=\langle v_i^A,P_\Delta v_j^B\rangle.
$$

In particular they determine the full single-family contribution $i(K_{10}^{AA}-K_{01}^{AA})$ to the mixed quadratic retarded response. Taking $A$ to be the linear shear history and $B$ to be the quadratic metric-path history with one spatial stress-trace insertion gives the cubic contribution $2\operatorname{Re}i(K_{10}^{AB}-K_{01}^{AB})$.

**Proof.** The overlaps with $|s_{b,\mathbf y}\rangle=O_\Delta(-ib,\mathbf y)|\Omega\rangle$, for all spatial centers and $b$ in any open positive interval, follow from the separated three-point function. The regulator shifts the packet's Euclidean time in this overlap. The scalar two-point function gives the norm and all packet inner products. In the translation spectral representation of the family, each overlap is a spatial Fourier transform and an energy Laplace transform of the projected vector. Fourier uniqueness and analyticity and uniqueness of the Laplace transform imply that a vector in the family with all overlaps zero vanishes. The packets therefore span the family after taking the closure. For a finite packet set with Gram matrix $G$, the same construction gives $a_i^\dagger G^{-1}b_j$ on its span, where $a_i$ and $b_j$ are the packet-overlap vectors. Increasing the span through a dense collection gives $K_{ij}^{AB}$ for the regulated legs. $\square$ Ward kernel and projection ([source 14](#notebook-source-14))

**Base-109 corollary.** For two packets at the same spatial center with time ratio $r$, the normalized Gram determinant is $1-g^{2\Delta}$, where $g=4r/(1+r)^2$. At $r=\varphi$, $1+g^2=145-64\sqrt5$ has norm $5\cdot109$. On the lifted $\varphi=11\bmod109$ branch the dimension-two determinant has valuation one, and the first digit retains only the difference of the two normalized coefficients. At $r=\varphi^2$, $g=4/5$ on both branches. The determinant residues are 85 for $\Delta=2$ and 94 for $\Delta=3$. The shared solver recovers injected coefficients through $109^4$. Arithmetic proof and exact replay ([source 15](#notebook-source-15))

The original numerical check evaluates two packets at separated boundary endpoints on both compact sources. A radial realization now supplies the exact all-level inverse. In ball coherent coordinates the Gram kernel is $(1-2\bar z\cdot w+\bar z^2w^2)^{-\Delta}$. The spin-$\ell$ Gram at level $n$ is the Legendre component of its degree-$n$ Gegenbauer coefficient. Dividing the projected Ward amplitudes by these positive Gram factors and contracting across the cut gives the full single-family response and its time derivative. A positive Euclidean cut regulator puts the known overlaps in a Cauchy domain whose radius exceeds one, so the omitted norm has an explicit geometric bound. The real replay resolves complete descendant levels including spatial modes. The first nonintegral exact Gram pivot at 109 is the top spin at level 54. Other crossed families, the ordered two-stress overlap, and the relational bulk endpoint calibration enter the full Ricci result. Two-packet data ([source 16](#notebook-source-16)) · Radial inverse, bounds, and CPU replay ([source 17](#notebook-source-17))

#### Common-endpoint stress-family subtraction

For unit-normalized scalar probes of dimensions $2,3,4$, let $R_\Delta=i[O_\Delta(x_1),O_\Delta(x_2)]$ and $u=x_{12}^2$. In a separated scalar-pair OPE the unit identity column is $u^{-\Delta}$ and the stress column is $\Delta u^{-\Delta}$ times a common block by the Ward identity. Hence $2u(R_3-R_3^{\rm vac})-3(R_2-R_2^{\rm vac})$ and $u^2R_4-2uR_3+R_2$ remove the identity and the full stress family after applying the polynomial weights and before taking a common endpoint smear. The statement holds on both orderings of the local OPE and in mixed bra–ket states within that domain. On strictly timelike boundaries the rescaled stress block equals the corresponding modular-ball energy times the fixed Ward coefficient. Independent first-order integrals on both original compact sources verify the normalization. The crossed two-packet contribution gives a finite residual, and local contact terms and relational endpoint matching retain their own physical inputs. Proof and replay ([source 18](#notebook-source-18))

At a fixed positive Euclidean cut gap $g$, multiply each ordered overlap by $w_\Delta=(-1)^\Delta(2g+it)^{2\Delta}/\Delta$ before taking its imaginary part. For the crossed cubic metric-path term, the ordered overlap is $K_{10}^{SE}+\overline{K_{01}^{SE}}$, with $S$ the shear leg and $E$ the spatial-trace leg. The two orders add in the real part and subtract in the imaginary part. The complex weighted level-12 result on the two compact sources is negative at both tested boundary settings at $g=0.85$. At these settings the imaginary-channel contribution alone is positive. The Cauchy bound gives convergence at positive gap and is larger than the finite-level signal. Cubic Ward replay and tail bounds ([source 19](#notebook-source-19))

For the complementary cubic metric-path read, put $u_i^A=(I-P_\Delta)v_i^A$ and $\theta=w_\Delta/|w_\Delta|$. Let $W_\pm=\|u_1^S\pm i\theta u_0^E\|^2+\|u_1^E\pm i\theta u_0^S\|^2$. The complement in the weighted retarded response is exactly $|w_\Delta|(W_+-W_-)/2$, by the complex polarization identity. Orthogonality gives these norms by subtracting the resolved projections from the inclusive $OOTT$ record. The ordered two-stress ket needs an additional $OOTT$ overlap in the resolved family and an inclusive $OOTTT$ record. Phase protocol and error propagation ([source 20](#notebook-source-20))

#### Three-probe stress and protected-singlet subtraction

In interacting rank-two ABJM, the unit-normalized dimension-two pseudoscalar has separated $OO\chi$ coefficient $4/(35\sqrt3)$ after fixing the phase of the protected dimension-six singlet $\chi$. The signed coefficients for dimensions two, three, and four are proportional to $(5,10,17)$. For common separated endpoints and a positive cut gap, normalize each ordered probe pair by $u^\Delta$, where $u$ is its shared squared complex separation. In the common local OPE the identity, stress, and $\chi$ coefficients are then proportional to the columns $(1,1,1)$, $(2,3,4)$, and $(5,10,17)$. The unique stress and singlet null direction up to scale is $(11,-14,5)$. The ordered identity is real and self-adjoint after combining the records, so it drops out of the retarded difference. Common normalized block kernels for each family follow from equal scalar dimensions within each probe pair. The triplet matrix has determinant 2, and the golden solver recovers both injected quadratures through $109^8$. The two-probe subtraction retains a nonzero $\chi$ template at positive gap. Signed transfer, proof and controls ([source 21](#notebook-source-21))

The separated disconnected partitions at orders two and three are products of the identity or $OOT$ template with pure stress correlators. Those columns cancel in either stress-subtracted read. Where the normalized separated observable uses matched endpoints, its moving-clock cubic coefficient reduces to $F_3+a_1F'_2$ since the vacuum and linear coefficients vanish as functions of endpoint time. The third probe requires its own matched curvature gain to use the singlet subtraction in the physical comparison. Connected contour and clock scope ([source 21](#notebook-source-21))

#### Short-gap recovery theorem for the cubic ABJM identity term

Use a smooth, compact, spatially radial shear source $J_s(\mathbf x)$ in the rank-two ABJM vacuum, with the fixed linear detector aperture separated from the source in Euclidean time. Let $F(\delta)=\Delta B_3(\delta)$ be the identity-pair contribution to the difference between the normalized minimum-gap ket and the pointwise connected contour in the third harmonic. The ket enforces the same hard minimum gap $\delta$ between adjacent insertions. Then

$$
F(\delta)=A_{-2}\delta^{-2}+A_0+A_1\delta+O(\delta^2).
$$

Let $w(s)=\langle W S_s\rangle$ be the one-source aperture read and $C_0(s),C_2(s)$ the coefficients of $u^{-4},u^{-2}$ in the same-branch stress pair at midpoint $s$ and separation $u$. These coefficients are fixed by the total stress two-point normalization and the source profile. The pole and finite part in the hard-gap prescription are

$$
A_{-2}=-\frac98\int C_0w\,ds,\qquad
A_0=-(3+\log 2)\int C_2w\,ds
-\left(\frac{11}{16}+\frac{\log 2}{24}\right)\int C_0w''\,ds.
$$

With $\varphi=(1+\sqrt5)/2$, three consecutive gap readings give

$$
-\varphi^2F(\delta)+2\varphi^2F(\delta/\varphi)-\varphi F(\delta/\varphi^2)
=A_0+O(\delta^2).
$$

**Proof.** The normalization difference integrates the same-branch stress pair over $u\ge\delta$ and the unused insertion over the union of the two radius-$\delta$ time windows around that pair, with an overall minus sign. The exact angularly averaged stress kernel is $C_Tu^4/[2(u^2+r^2)^5]$. Its radial moments and the even midpoint Taylor expansion give $G(s+u/2,s-u/2)=C_0(s)u^{-4}+C_2(s)u^{-2}+O(1)$. Rescaling $u$ by $\delta$ in the window integral gives the three moments $9/8$, $3+\log 2$, and $11/8+(\log 2)/12$ used above. To control the remainder, add the two windows and subtract their intersection, which is supported on $\delta\le u\le2\delta$. In the sum, subtracting the two singular terms of the pair integral leaves a bounded integrand at zero. Its integral gives the linear term in $\delta$, with $O(\delta^2)$ error from the discarded lower interval and the higher window moments. The golden shift multiplies the pole, constant, and linear terms by $a=\varphi^2$, $1$, and $b=\varphi^{-1}$. The shift polynomial $(S-a)(S-b)/[(1-a)(1-b)]$ evaluates to $(0,1,0)$ on these three multipliers, which proves the recovery formula. $\square$ Full moment and remainder derivation ([source 22](#notebook-source-22))

**Base-109 corollary.** On the two evaluations of $\varphi$ at $11$ and $99$, the multipliers are $(12,1,10)$ and $(100,1,98)$. Each adjacent-read matrix is invertible. At stride 54 the multipliers reduce to $(1,1,-1)$ on both branches, so shifting amplitude between the pole and the constant leaves the one-digit readings invariant. The stride-54 determinant has 109-adic valuation one on each algebraic lift. A second digit therefore recovers the distinction at one-digit precision. This arithmetic statement applies to the three-mode sampling matrix. The real assay has the asymptotic error in the theorem. Across the two compact sources and five apertures, the finest triplet recovered the independently computed $A_0$ to $0.0119$–$0.0191\%$ relative. Modular solver and stride-54 alias ([source 23](#notebook-source-23)) · Ten replay rows ([source 24](#notebook-source-24))

#### Golden finite-aperture recovery theorem

At fixed positive middle energy $E$, let $M(u)$ be the two-shear weight-four ring Gram after averaging over the direction of the middle momentum, with $u=|\mathbf k|^2/E^2$. The normalized circular aperture of radius $R$ in $|\mathbf k|/E$ reads $D(R)=R^{-2}\int_0^{R^2}M(u)\,du$. Suppose $M$ has three continuous derivatives on $[0,R^2]$ with $\|M^{(3)}\|\le L$ in the chosen matrix norm. For $\varphi=(1+\sqrt5)/2$, let $\widetilde D_i$ be the readings at $R\varphi^{-i}$, each with error at most $\eta$ in the same norm. Then $\widehat M_0=\sum_{i=0}^2 w_i\widetilde D_i$ obeys

$$
(w_0,w_1,w_2)=\left(1-\frac{2}{\sqrt5},-1,1+\frac{2}{\sqrt5}\right),
\qquad
\|\widehat M_0-M(0)\|
\le \frac{LR^6}{24}\sum_{i=0}^2 |w_i|\varphi^{-6i}+3\eta.
$$

**Proof.** Taylor expansion before disk averaging gives $D(R)=M(0)+M'(0)R^2/2+M''(0)R^4/6+\mathcal R(R)$, with $\|\mathcal R(R)\|\le LR^6/24$. The polynomial with coefficients $w_i$ is $(x-t)(x-t^2)/[(1-t)(1-t^2)]$, where $t=\varphi^{-2}$. Its value is one on the constant mode and zero on the $R^2$ and $R^4$ modes. Applying the remainder bound at each radius and using $\sum_i|w_i|=3$ gives the stated error. $\square$

**Angular selection.** For a smooth timelike form factor near rest, a monomial in $k_x\pm ik_y$ needs degree at least $|4-m|$ to connect the two-shear weight $+4$ to middle helicity $m$. Reflection gives the corresponding rule for weight $-4$. The spin-two Gram therefore starts at order $R^4$ and its leading term is removed by the stencil. The scalar Gram starts at order $R^8$. Spin four can contribute at order one. Angular derivation and original compact ports ([source 25](#notebook-source-25))

**Base-109 corollary.** The scale rates $(1,t,t^2)$ reduce to $(1,100,81)$ and $(1,12,35)$ on the two golden roots, so adjacent readings distinguish all three terms at every lifted precision. Stride 27 gives $(1,-1,1)$ on both roots. At one digit the constant and quartic terms admit a common redistribution that leaves every stride-27 read fixed. On either algebraic lift $r$, the Vandermonde at stride 27 has rates $(1,a,a^2)$ with $a=r^{-54}$. Its determinant has valuation one because $a-1$ and $a^2-a$ are units and $v_{109}(a^2-1)=v_{109}(r^{108}-1)=1$. One additional digit then recovers the distinction at the original precision. The numerical ABJM replay uses the ordinary real aperture reads. At $E=8$ the broadest tested disk displaced the known spin-four Gram by 44.33% relative to direct rest, and the golden triplet gave 0.0994% error on the same grid. Extending the norm bound to the full inclusive Gram requires its own derivative bound. Run data and both modular lifts ([source 26](#notebook-source-26))

#### Sharp endpoint recovery for the golden radar contrast

Write the regular raw radar contrast as $C(u)=u f(u)$ with squared radius $u=s^2$. The Ricci target for the matched local wavefront observer is $C'(0)=f(0)$. From $p$ distinct positive nodes $u_i$, with raw contrast errors bounded by $b_i$ and $|f^{(p)}|\le L_p$, the exact minimax absolute error over that scalar class is

$$
\frac{L_p}{p!}\prod_i u_i+\sum_i \frac{b_i}{u_i}|w_i|,
\qquad w_i=\prod_{j\ne i}\frac{u_j}{u_j-u_i}.
$$

The estimator is the Lagrange extrapolation of $C(u_i)/u_i$. The lower bound comes from opposite polynomials that agree on one noisy record and attain opposite endpoints. Golden radii $u_i=U\varphi^{-2j_i}$ trade a derivative remainder proportional to $U^p$ against noise amplification proportional to $1/U$. Ticks distinct modulo 54 give an invertible Taylor sampling matrix on both base-109 branches when $U$ is a unit at 109. The exact solver recovers the selected model through $109^4$ and predicts a withheld tick. The retarded cylinder replay verifies the real transfer with separately bounded finite-spacing and spectral errors. Proof, reference bounds, and finite-rank requirements ([source 27](#notebook-source-27))

#### Exchange-odd delay recovery theorem

Fix total middle energy $E$ and any symmetric weights common to the two constituent assignments. Suppose the surviving form factor changes sign under exchange, as in the loaded ABJM spin-four and spin-six rest reads of angular weight three. On the half domain $E_1<E_2$ let $\Delta=E_2-E_1$ and let $d\nu(\Delta)$ be the reduced spectral measure, after removing a common phase and integrating the remaining labels. Allow a signed or complex measure of finite total variation on $[0,E]$. An opposite delay on the two legs at fixed mean $a$ gives, after dividing by the common factor $2e^{-aE}$,

$$
D(\tau)=\int \sinh(\tau\Delta)\,d\nu(\Delta).
$$

For Euclidean insertions take $a>|\operatorname{Re}\tau|$ when both delays must remain positive. Imaginary $\tau$ gives the sine read. A physical signed cross read holds one pair as a phase reference and applies the opposite delay to the other. Reversing both pairs leaves the corresponding intensity unchanged.

**Known-slot inverse.** If $\Delta_b=b\Delta_0$ for $s$ distinct known positive integers $b$, then $s$ consecutive nonzero golden readings at $\tau=nh$, $n=1,\ldots,s$, where $h\Delta_0=\log\varphi$, recover the $s$ weights exactly. The count is necessary for arbitrary weights, including strictly positive weights on those slots. At equal delays the entire odd part is zero. If $r_e$ is an algebraic lift of either golden root to precision $109^e$, the inverse has unit determinant exactly when $b\not\equiv0,54\pmod{108}$ and no two labels are congruent up to sign modulo 108.

To prove the inverse, set $v_b=\varphi^b$ and $X_b=v_b+v_b^{-1}$. The entry $v_b^n-v_b^{-n}$ factors as $(v_b-v_b^{-1})P_{n-1}(X_b)$, where $P_0=1$, $P_1=X$, and $P_j=XP_{j-1}-P_{j-2}$. These are monic polynomials through degree $s-1$. The determinant is the product of the odd singleton factors and the Vandermonde in $X_b$. Distinct positive gaps make all factors nonzero over the reals. Over $\mathbb F_{109}$ each root has order 108. The odd factors vanish precisely on its two self-inverse powers, and $v+v^{-1}=w+w^{-1}$ holds precisely when $v=w$ or $v=w^{-1}$. Fewer readings give a null direction, and adding a small multiple to a strictly positive weight vector proves necessity on that cone. Golden clock and order calculation ([source 28](#notebook-source-28))

**The $53=26+27$ split.** On the cyclic 108-step clock use known positive gap labels $1,\ldots,53$. Its real sine read is the type-I discrete sine transform with condition number one. For either lifted cyclic root $\omega=r_e^{109^{e-1}}$, let $S_{nb}=\omega^{nb}-\omega^{-nb}$ for $1\le n,b\le53$. Then $S^2=-108I\pmod{109^e}$, so the unnormalized transform is its own inverse modulo 109. Indeed summing products over the full cycle gives $-216\delta_{ab}$. Ticks 0 and 54 are zero, and the products at ticks $n$ and $108-n$ are equal. The first half yields the identity. Because $\omega^{54}=-1$, column $54-b$ equals $(-1)^{n+1}$ times column $b$. The 26 even rows recover exactly the 26 differences $w_b-w_{54-b}$, $1\le b\le26$, with gap 27 absent. The 27 odd rows recover the 26 sums and the weight of gap 27. The row ranks follow from the full inverse and the independent column identities. Label 54 always vanishes on this cyclic odd clock at any lift. [Type-I sine transform](https://www.fftw.org/fftw3_doc/1d-Real_002dodd-DFTs-_0028DSTs_0029.html)

**One-digit repair for the algebraic even clock.** Use the actual algebraic golden branch $r$ in $\mathbb Z_{109}$ and take 53 even ticks $n=2,4,\ldots,106$ on the same gap labels. The matrix has 26 unit invariant factors and 27 of valuation one. Thus one extra digit suffices and is necessary in the worst case to recover all weights at the original precision. This concerns the algebraic branch and its two-sided delay, whose phase is not exactly cyclic at higher precision.

The two roots modulo $109^2$ are $9058,2824$. The residues $(r^{54}+1)/109$ are $27,82$, respectively, so $v_{109}(r^{108}-1)=1$ in both branches. In the determinant proof take $v_b=r^{2b}$. Only the singleton factor at $b=27$ is divisible by 109, with valuation one. There are exactly 26 nonunit Vandermonde differences, one for each pair $b,54-b$. For $v=r^{2b}$ and $A=r^{108}$, their difference is $(A-1)(v/A-v^{-1})$, with the second factor a unit. Hence the determinant has valuation 27. Reduction gives rank 26, so each nonunit factor has valuation one. Constructively, replace each aliased partner column by the sum of the two columns divided by 109, and divide the central gap-27 column by 109. The resulting design has unit determinant. The divided stride-one pivot for gap 54 itself is $\big(r^{54}-r^{-54}\big)/109\equiv54,55$ on the two branches. [Local invariant factors](https://math.mit.edu/classes/18.785/2021fa/LectureNotes6.pdf) · Both algebraic and cyclic solver replays ([source 29](#notebook-source-29))

**Signed continuum inverse.** The derivatives $D^{(2j+1)}(0)$ are the ordinary moments of the pushforward of $\Delta\,d\nu$ by $\Delta\mapsto\Delta^2$. Finite total variation and compact support justify differentiation under the integral and extend equality on polynomials to equality on all continuous functions. Pulling the measure back and dividing by $\Delta$ on intervals bounded away from zero recovers $\nu$ on $(0,E]$. A zero-gap atom is invisible to every exchange-odd read.

For disjoint bins $I_b\subset[0,E]$ with representatives $\Delta_b\in I_b$ and masses $w_b=\nu(I_b)$, let $U=\bigcup_b I_b$ and $\delta_b=\sup_{\Delta\in I_b}|\Delta-\Delta_b|$. The approximation error is bounded by

$$
\left|D(\tau)-\sum_b w_b\sinh(\tau\Delta_b)\right|
\leq |\tau|\cosh(|\operatorname{Re}\tau|E)
\sum_b \delta_b|\nu|(I_b)
+\int_{[0,E]\setminus U}|\sinh(\tau\Delta)|\,d|\nu|(\Delta).
$$

This follows from the derivative bound on $\sinh(\tau\Delta)$ along the real gap interval. Here $|\nu|$ is total variation, so cancellation within a bin cannot obscure its possible displacement error. The finite sine inverse uses known slots. Binning and native-kernel replay ([source 30](#notebook-source-30))

The loaded spin-four rest kernel gives a positive measure on the low-energy half domain after removing the common phase. It yields a strict relative-delay sign for real $\tau\ne0$ when the reference overlap is nonzero, and an analogous sine sign for $0<t<\pi/E$. The loaded spin-six amplitude changes sign and has a Mellin null at order $7/4$. Its recovery uses the signed continuum argument above. At real Euclidean delay the outer products of port amplitudes give positive Gram contributions in both cases. Spin-four continuum ([source 31](#notebook-source-31)) · Signed spin-six continuum ([source 32](#notebook-source-32))

#### Continuous spectrum of the exchange-odd ABJM block

Use the centered, loaded dimension-six spin-four semishort family at zero total spatial momentum. Let $0<E<10$ be the middle energy below the existing regulator cutoff, $d=(E_2-E_1)/E\in(0,1)$, $x=(1-d)/2$, and $y=(1+d)/2$. Let $r$ be the constituent spatial momentum divided by $E$ and set $p=xy$, $u=x^2+y^2$, $s=r^2$. The exchange-odd projection yields the polynomial

$$
P=3s^3+(20p-4u)s^2+(8p^2-24pu)s+32p^3.
$$

After removing the phase $-i$ from the $m=+3$ amplitude, the reduced spectral density per unit $d$ is

$$
\frac{d\nu_E}{dd}=C E\,r_H(E)\,d\int_0^x
\frac{r^3P\,w(Er)}{\sqrt{(x^2-r^2)(y^2-r^2)}}\,dr,
\qquad
C=\frac{(\pi C_f/24)^2}{512\pi\sqrt{\pi/(36\cdot9!)}} .
$$

Here $r_H$ is the regulator on the total energy and $w$ is the force window. For a specific port with net first-leg weight $g_i(\omega,k)$, including $r_H(\omega)$, insert the factor $g_i(Ex,Er)-g_i(Ey,Er)$ inside the radial integral. For both original compact source ports this factor is strictly positive on the open integration domain. In particular their weight-three gap measures have full interval support and no gap atoms. The proof uses the positive radial polynomial, the exact force window, and the separated Euclidean times of the two signed pulses. Every nonzero polynomial in the golden gap coordinate has strictly positive squared norm in either measure. A finite set of gap slots can approximate them with the binning bounds of the recovery theorem. Derivation and source sign bounds ([source 31](#notebook-source-31))

At low energy, divide the unweighted density by $C E r_H(E)w(0)$. The limiting spectrum is the function

$$
F_0(d)=\frac{d(d^8-80d^6+84d^4+112d^2-7)}{512}\log d
+\frac{d(d^2-1)(83d^6+563d^4-1309d^2+3)}{6144} .
$$

Its moments for real $n>-2$ are

$$
M_n=\int_0^1 d^n F_0(d)\,dd
=\frac{96(n^3+19n^2+107n+167)}{[(n+2)(n+4)(n+6)(n+8)(n+10)]^2} .
$$

To obtain $F_0$, replace $w(Er)$ by $w(0)$, set $t=\sqrt{x^2-r^2}$, and use the radial moments $J_j=\int_0^x t^{2j}/\sqrt{t^2+d}\,dt$. Integration by parts gives $J_0=-\tfrac12\log d$ and $2jJ_j=x^{2j-1}y-(2j-1)dJ_{j-1}$. Integrating monomials and their logarithms gives $M_n$. The endpoint orders of the unweighted density at fixed energy are $d\log(1/d)$ and $(1-d)^6$, with coefficients $7w(E/2)/512$ and $2w(0)/15$ after removing $CEr_H(E)$. The original source differences add one power of $d$ at the lower endpoint. Exact polynomial and moment verification ([source 33](#notebook-source-33))

**Base-109 consequences.** The first nonintegral 109-adic moments among $M_0,M_1,\ldots$ occur at $n=99,101,103,105,107$, where the five quadratic denominator factors first meet 109. All five have valuation $-2$ and the reduced values of $109^2 M_n$ are $76,24,62,10,13$. For every port the leading low-energy density has the same shape $dF_0(d)$ after dividing by its amplitude power. The original source amplitudes start at $E^2$ and the time-zero Weyl aperture amplitudes start at $E^3$. With the shared real factor removed, the source coefficients are $640/200$ and $123/200$. They reduce to $25$ and $-25$ modulo 109. Their sum equals $109(7/200)$ exactly. It loses one digit with divided residue 42. Their leading diagonal Gram coefficients agree at the first digit and the divided difference has residue 29. The continuum calculation and the modular identities refer to the specified port normalizations and the known spin-four family. ABJM low-energy coefficient calculation ([source 31](#notebook-source-31))

#### Spin-six semishort transfer and its continuous spectrum

In the isolated interacting factor of rank-two ABJM, the singlet conformal family \((\Delta,J)=(8,6)\) receives semishort contributions from \((A,2)_3,(A,+)_4,(A,2)_5\). Their separated stress-pair kernels coincide. In full generalized-free Gram units using the free stress normalization, their aggregate weight is

$$
q_6=\frac{735}{13312}\lambda^2_{(A,2)_3}
+\frac{18865}{557056}\lambda^2_{(A,+)_4}
+\frac{40425}{9961472}\lambda^2_{(A,2)_5}.
$$

The coefficient row reduces to \((107,86,52)\) modulo 109. The stress-only observer has rank one on these three weights. To compute the row, project \((P_L^2-\frac{12}{5}P_LP_R+P_R^2)(T\otimes T)\) in the generalized-free stress multiplet. Its orthogonal components in the two long and three semishort multiplets have fractions \(10/143,72/143,70/187,140/2717,3/4199\), in increasing order of superprimary spin. They sum to one. The charge-projected semishort fractions transfer using the scalar OPE normalization and the fixed-dimension, unique superconformal three-point structure. The two long numbers are generalized-free reference fractions.

In the centered shear–force rest cut at \(|m|=3\), strip the common phase and stress normalization, and take the constant-force limit as in the spin-four theorem. The spin-six shape is an exchange-odd signed density \(F_6\) on \(0<d=(E_2-E_1)/E<1\). Its Mellin moments for \(n>-2\) are

$$
\int_0^1 d^n F_6(d)\,dd=
\frac{96(4n-7)(n^4+20n^3+104n^2+76n-75)}
{[(n+2)(n+4)(n+6)(n+8)(n+10)(n+12)]^2}.
$$

The Mellin read at \(n=7/4\) is blind to this signed amplitude. The extra pole pair shifts the first nonintegral 109-adic moment to \(n=97\). The first six divided residues \(109^2M_n\bmod 109\), at orders \(97,99,\ldots,107\), are \(10,7,2,79,87,62\). The physical five-port integral with the original regulators agrees with direct tensor integration within \(2.8\times10^{-8}\) relative across four energies. The normalized rest cross entry for the compact pulse at depth \(0.95\) and Euclidean delay \(0.15\) is \([-1.253,-1.155]\times10^{-7}\) using the published graphical OPE intervals. Projection proof, exact gap density, real golden replay and normalization ([source 4](#notebook-source-4)) · [Numerical bootstrap inputs](https://arxiv.org/pdf/1412.0334#page=36)

The same exact contraction gives the constant-force weight-three shapes for spins eight and ten. The last Mellin pole is at \(n=-14\) and \(-16\), respectively, giving first nonintegral orders \(95\) and \(93\). The odd-delay amplitude starts at cubic order for spin eight and quintic order for spin ten. At spin ten, order 95 has valuation \(-1\) because its numerator cancels one factor of 109. Its divided residue is \(109\widetilde M_{95}^{(10)}\equiv93\) in the stated harmonic normalization. The higher-spin shape calculation is per unit of the common conformal kernel. Exact higher-spin Mellin laws and normalization ([source 34](#notebook-source-34))

#### The 109 reflection of the maximal-spin ABJM Mellin tower

For the exchange-odd, constant-force weight-three shape of the common leading-twist spin-\(J\) kernel, use the harmonic with leading monomial \(t^{J-3}(X+iY)^3\). At each even spin \(4\leq J\leq104\), the first nonnegative Mellin order with a nonintegral 109-adic moment is

$$
n_{\rm first}(J)=49+|J-54|.
$$

Its valuation is \(-2\). Below and at spin 54, the highest Laurent logarithmic term produces the first collision \(n=103-J\). Above spin 54, the leading harmonic and Gegenbauer derivative factors each acquire a factor of 109. The first surviving logarithmic term comes from the inverse-gap jet at order \(2(J-54)\). Earlier odd moments are zero because the corresponding local derivative product has conformal dimension below \(J+2\). Earlier even orders avoid the modular denominator. The first order therefore reflects under \(J\mapsto108-J\), and a fixed-normalization residue separates all 25 mirror pairs at that order. For spins 22 and 86, the first order is 81 and the direct divided residues are 60 and 102. Proof, normalization, direct contractions and mirror residues ([source 35](#notebook-source-35))

#### ABJM two-read Mellin mirror recovery theorem

Let \(p\in\{109,113\}\) and let \(J<J'=p-1-J\) be even spins in \([4,104]\). Use the normalized exchange-odd, constant-force weight-three Mellin kernels \(\widetilde M_J,\widetilde M_{J'}\) from the preceding theorem. Set \(n_0=p-J-6\), \(T_K(n)=p^2\widetilde M_K(n)\bmod p^2\), and

$$
V=
\begin{pmatrix}
T_J(n_0)&T_{J'}(n_0)\\
T_J(n_0+2)&T_{J'}(n_0+2)
\end{pmatrix}.
$$

1. The full simple and double pole vectors of the two kernels are proportional by a unit modulo \(p\). An unknown unit amplitude makes their one-digit pole records indistinguishable.
2. Both first-row entries of \(V\) are units and \(v_p(\det V)=1\) in the sense that \(\det V\) is a nonzero multiple of \(p\) modulo \(p^2\). For a single kernel of unknown unit amplitude, the ratio of the second read to the first identifies its spin within the specified pair modulo \(p^2\). The two ratios agree modulo \(p\).
3. For a mixture supported on this pair with weights in \(\mathbb Z/p^2\mathbb Z\), the two reads recover both weights modulo \(p\). The matrix is equivalent over \(\mathbb Z/p^2\mathbb Z\) to \(\operatorname{diag}(1,p)\), so the weights have exactly \(p\) lifts for every attainable two-digit record.

**Proof.** Write \(A_{K,s},B_{K,s}\) for the simple and double coefficients at shift \(s\), so the partial fractions are \(A_{K,s}/(n+s)+B_{K,s}/(n+s)^2\). At the two stated orders just one shift can satisfy \(p\mid n+s\), and that shift satisfies \(n+s=p\). Thus the entries of \(V\) are \(B_{K,s}+pA_{K,s}\bmod p^2\) at \(s=J+6,J+4\). The direct finite certificate verifies proportionality modulo \(p\), the unit first entries and the nonzero divided determinant \((\det V)/p\bmod p\) for all 25 pairs at 109 and 24 at 113. Dividing the determinant by the product of the first-row entries gives the difference of the two read ratios. For mixtures, eliminate the first column using its unit first entry. The remaining pivot is \(p\) times a unit, which determines the second weight modulo \(p\). The first row then determines the first weight modulo \(p\). This also gives the claimed diagonal form and lift count. Finite proof certificate and complete residue table ([source 36](#notebook-source-36))

For \(J=22,J'=86\), the reads are at 81 and 83 and the divided determinant is \(32\bmod109\). The theorem concerns the stated kernels and arithmetic readouts. The compact ABJM program also has an independent signed finite-depth linear holdout, a dimension-eight spin-six semishort result in all six loaded orderings, and a two-derivative scalar wavefront calibration. The Quantum Map tracks the complementary interacting and same-endpoint matching inputs. Compact ABJM results and status ([source 37](#notebook-source-37))

#### Golden radial recovery below the spin-six semishort dimension

Project the stress-multiplet port states onto the spin-six singlet conformal primaries. The only long origins in \(7<\Delta<8\) are the bottom of a spin-six long multiplet and the spin-six primary at level four of a spin-two long multiplet. Four aligned supercharges carry \(\wedge^4\mathbf8_v\) and cannot make a singlet from a spin-four long bottom. Eight aligned charges carry the singlet \(\wedge^8\mathbf8_v\). The projection onto the kernel of the lowering supercharges separates the spin-six long bottom from the spin-six top of spin two.

Let \(v\) be the port map after the spin-six singlet conformal-primary projection, \(B=\varphi^{-D}\), \(b_*=\varphi^{-8}\), and \(G_n=v^\dagger B^nv\). The sequence
\(H_n=G_{n+2}-2b_*G_{n+1}+b_*^2G_n\)
gives the moments of \((b-b_*)^2\mu(db)\), where \(\mu\) is the positive matrix measure of \(B\) seen by the ports. The complete sequence determines \(\mu\) away from \(b=b_*\), by polynomial density and division by \((b-b_*)^2\). Any exactly coincident long weight at dimension eight is also killed by this filter. Applying the same sequence separately to the lowering-supercharge kernel and its orthogonal complement recovers the two visible long measures in the open window.

For a finite certificate, let \(\widehat g_n\) be the measured value of \(z^\dagger G_nz\) for a port vector \(z\), with absolute error at most \(\eta\) on each of the four reads \(n=0,1,2,3\). Define

$$
\widehat c=\widehat g_3-3b_*\widehat g_2+3b_*^2\widehat g_1-b_*^3\widehat g_0 .
$$

The unfiltered weight of \(z\) below dimension eight is at least

$$
\frac{\max\{0,\widehat c-\eta(1+b_*)^3\}}
{(\varphi^{-7}-b_*)^3}.
$$

The exact contrast integrates \((b-b_*)^3\). For \(b\leq b_*\) the integrand is nonpositive, and for \(b_*<b\leq\varphi^{-7}\) it is bounded by the denominator. The read-error factor is the sum of the four absolute stencil weights. A positive lower bound certifies visible long weight in the isolated interacting channel below dimension eight. For near-coincident dimensions, the squared subtraction suppresses the signal quadratically, setting the cost of division in the full inverse.

In the integer control the roots \(11,99\) distinguish a unit dimension shift at one digit. A shift of 108 loses two digits in the filtered Gram. The shared solver recovered an injected three-digit weight from five filtered digits on both branches. Published numerical spin-two long-gap data imply a candidate component in \(7<\Delta<7.5\) in the stress-multiplet bottom-scalar OPE. The actual interacting dimensions and loaded shear–force overlaps require radial records or equivalent bootstrap data and the corresponding two-stress form factors. Two-family window, finite-error proof and integer controls ([source 38](#notebook-source-38))

**Conserved long vertices at a supplied dimension.** In the parity-even infinity frame the Bose-symmetric spin-six two-stress polynomial space has dimension nine after the three-dimensional Gram relations. External stress conservation has rank seven throughout \(7<\Delta<8\), leaving two conformal structures before the superconformal component relations. The dimension-eight double-stress polynomial fails conservation in the open long window. Two explicit separated polarization evaluations distinguish the two structures throughout the window. Their exact rational control at \(\Delta=29/4\) lifts through \(109^4\). Ward proof, separated polarization reads and limitations ([source 39](#notebook-source-39))

**Two-rate test.** Rescale the filtered scalar radial moments by \(b_*^{-n}\) so the spectral variable is \(x=\varphi^{8-\Delta}\). If the visible support consists of two distinct atoms with positive masses \(a_1,a_2\), the Hankel minor \(h_0h_2-h_1^2=a_1a_2(x_1-x_2)^2\) is positive. Four filtered reads determine the recurrence with roots \(x_1,x_2\). The independent fifth read gives the positive norm \(\int(x-x_1)^2(x-x_2)^2\,d\mu(x)\), whose vanishing certifies exact two-atom support in the filtered record. An additional projection onto the lowering-supercharge kernel distinguishes the two possible long origins. Read count, support witness and exact control ([source 40](#notebook-source-40))

The fifth read is necessary for this support test. Two equal masses at \(c\pm a\) and three masses \(1/8,3/4,1/8\) at \(c-2a,c,c+2a\) give equal filtered moments through degree three. The fifth-read witness for the three-atom alternative is \(3a^4\). In the normalized raw moments \(g_n=b_*^{-n}z^\dagger G_nz\), use the coefficients of \((x-1)^2(x-x_1)^2(x-x_2)^2\) as the seven read weights. For positive rates their absolute sum is \(4(1+x_1)^2(1+x_2)^2\). An independent support-size certificate uses the \(3\times3\) matrix of filtered moments. If its measured smallest eigenvalue exceeds \(12\eta\) for error at most \(\eta\) in each normalized raw read, the actual matrix has rank three. The archived generalized-free dimension-eight shell yields a zero record under the squared filter. Positive ambiguity, error gain and archive replay ([source 41](#notebook-source-41))

## Compact AdS detector matching

#### A matched detector read for the compact AdS curvature test

At one fixed depth, use the two compact source preparations and the two
original read times. Let $y$ be the four load-induced Weyl changes divided
by their respective unloaded reads. Let $c$ be the archived classical
response shape in these units. The four columns of $N$ are the relative
changes induced by a gain, a second proper-time derivative, and the two
local detector operators $P(X),XP(X)$, with $X=-D_\tau^2/\Omega^2$.
The real polynomial $P$ vanishes at zero and has double zeros at the real
on-shell point, at the calibrated complex pole in $X$, and at its conjugate.
The model allows the four unknown coefficients $\theta$ to differ by depth.
In the sampled response matrices, the base-109 lift certifies rank four
on the digit-rounded designs at all three depths. In $y=N\theta+\alpha c$,
varying $\theta$ by $-N^{-1}c\,\delta\alpha$ leaves the full compact record fixed.

For a matched calibration at frequency $\omega$, write $z=h^\mathsf{T}\theta+
\alpha z_c$, where $h=(1,-\omega^2,P(x),xP(x))^\mathsf{T}$ and
$x=(\omega/\Omega)^2$. The response $z_c$ of the target physics in this
arm must be independently fixed. Solving $N^\mathsf{T}w=h$ gives

$$
w^\mathsf{T}y-z=\alpha(w^\mathsf{T}c-z_c).
$$

The augmented design identifies $\alpha$ exactly when the last factor
is nonzero. For depth 0.65 and $\omega/\Omega=1/2$, the detector-only fit
to the classical central values predicts $-9206$ ppm in the added read.
The sampled classical refinement box gives $[-12986,-5450]$ ppm. With
$z_c=0$ and exact transfer rows, the error charge is
$\eta_z+\sum_i |w_i|\eta_i$. A single perturbation with each absolute
error below 64.6 ppm preserves the nonzero sign across that box.
Transfer uncertainty adds
$|(w^\mathsf{T}N-h^\mathsf{T})\theta|$. The physical comparison requires
the interacting contour and the same dressed detector in both arms.
Detector ambiguity, one-read inverse, and archive ([source 42](#notebook-source-42))

Adding $X^2P(X)$ gives a fifth freely varying detector coefficient at
each depth. The same four compact reads plus the half-resonance read
then give a square, invertible design on the sampled matrices. The
base-109 leading determinants are $1,38,64$ at depths $0.40,0.65,0.95$.
Setting the target physics amplitude to zero, the five detector terms
match the compact classical reads and a zero half-resonance shift.
Direct Weyl integration of the combined response at orders 56 and 80
reproduces the compact reads within $7.30\times10^{-4}$ ppm.
With the first five reads fixed, the second sideband at $\omega/\Omega=2/3$
has a detector-only sampled span of $[-202046,-83678]$ ppm at depth $0.65$
and $[2137,4363]$ ppm at $0.95$. In the five-term model with isolated
calibration arms, the corresponding single-perturbation error budgets are
63.5 and 39.6 ppm. The depth-$0.40$ span contains zero. These are
predictions of the effective detector model evaluated on the archived
classical comparators. The finite-rank physical calibration coefficients
and the full interacting load response are separate required inputs.
Off-resonance holdouts ([source 43](#notebook-source-43))

### Minimax separation on the archived detector design

For the distinct decision problem in the compact AdS calculation, let
$N$ contain the free detector responses and let $\mathcal C=[m-r,m+r]$
be the box of target response shapes, including its known calibration-arm
responses. At unit target amplitude, the best separation from the
detector-only reads obeys

$$
D=\min_{c\in\mathcal C,\ \theta}\|c-N\theta\|_\infty
=\max_{\substack{N^\mathsf{T}w=0\\\|w\|_1\le1}}
\left(m^\mathsf{T}w-r^\mathsf{T}|w|\right).
$$

The dual units follow by quotienting the read norm by the range of $N$.
Equivalently, the distance is the smallest $D$ for which the translates
of the read cube meet the target box. A supporting separating functional
is zero on $\operatorname{ran}N$ and its support on the unit cube is
$\|w\|_1$. Minimizing its action over the target box chooses the signed
endpoint in each coordinate, giving the stated objective. If each
hypothesis carries its own unknown error of size $\eta$ per reading,
their possible records are disjoint exactly when $D>2\eta$.
The factor of two comes from the difference of their two error cubes.

Each orthant makes the objective linear. A nonzero maximizing vertex of
the orthant slice of $\ker N^\mathsf{T}\cap\{\|w\|_1\le1\}$ is a
support-minimal dependence of the detector rows. Indeed, on its support,
an extra kernel direction can be chosen tangent to the $\ell_1$ sphere,
which would express the vertex as the midpoint of two points in that
orthant. For independent detector columns, enumerate the signed
cofactors of $(k+1)$ rows with $k=\operatorname{rank}N$, normalize by
their $\ell_1$ norm, and check both signs. A smaller circuit can be
extended to $k+1$ rows by adding independent rows with zero
coefficients. This produces an exact optimizer on a rational design.

With the depth-$0.65$ archived box, the four-term half-resonance design
has $D=64.63$ ppm. The fifth nuisance term makes that same design have
$D=0$. Adding the two-thirds-resonance reading gives $D=63.52$ ppm.
Using all three archived sidebands $1/2,2/3,5/4$ gives $D=138.65$ ppm.
When both hypotheses carry bounded read errors of the same maximum
size, their strict threshold $D/2$ is approximately 69.33 ppm.
The three-sideband distances at depths
$0.40$ and $0.95$ are $5.44$ and $135.60$ ppm. These extrema are exact
for the archived decimal design and the sampled refinement box.
Exact contrast search ([source 44](#notebook-source-44)) · All archived panels ([source 45](#notebook-source-45))

Finite sidebands cannot constrain an unlimited polynomial detector
family under the following explicit condition. On a compact frequency
interval let the compact readings be $\int f_i(x)q(x)\,dx$ for
integrable densities $f_i$. Let the allowed corrections include
$V(x)p(x)$ for every polynomial $p$, where $V$ has all the prescribed
calibration zeros and is nonzero almost everywhere. If the compact
densities are linearly independent almost everywhere, these corrections
span every compact read direction. If a vector of weights annihilates
them, its weighted density times $V$ integrates to zero against every
polynomial. Density of polynomials in continuous functions on the
interval makes this signed measure zero. Independence then makes all
the weights zero. In the finite archive, the four choices
$p=1,x,x^2,x^3$ with $V=P(x)(x-1/4)(x-4/9)(x-25/16)$ already give
full numerical rank on each sampled compact block. They match the
classical center to within $9.3\times10^{-5}$ ppm on a separate
quadrature and vanish at all three calibration frequencies by
construction. A bound on the physical detector family or a further
constraint on its transfer is therefore an input to a physical certificate.
Polynomial control rows ([source 45](#notebook-source-45))

### Positive spectral bounds for the regulated Ward bath

In the regulated AdS odd Ward bath, the first three adjacent golden
off-pole readings give a divided difference $D$ of a positive omitted
spectral measure. The fourth gives its moment $M$ under the reciprocal
coordinate $z=(t-h)^{-1}$. For spectral support $t\ge T$, the point value
and the endpoint chord of $z/(1-(x-h)z)$ give the sharp extrema for the
next divided difference conditional on these two moments. The extrema
swap at $x=h$. At depth $0.40$, momentum $5$ and $\omega=2.8$, this
yields a signed odd-vertex interval $[-0.001778179,-0.001671085]$,
verified by independent interval integration. The golden four-node
Vandermonde has no digit loss at stride one modulo 109. At stride 54
its invariant-factor valuations $(0,1,2,3)$ quantify the exact loss.
The same inverse recovers the injected coefficients on both branches
with three additional digits. The interval concerns the positive
spectral bath contribution. Independent local detector matching and
the interacting compact stress response remain part of the full
four-dimensional test.
Positive-spectrum theorem and verification ([source 46](#notebook-source-46))

### Calibration sign and read-error propagation

For the positive AdS sub-response, the sign below the omitted spectral
edge follows from the readout nodes. When $D>0$ and $0<x<T$ is off the
interpolation nodes, $F(x)=\int (t-x)^{-1}d\nu(t)>0$. The signed
odd-vertex remainder therefore has the sign of $x\prod_j(x-x_j)$.
An isolated calibration that measures a different sign would
exclude this positive omitted-spectrum explanation for that
residual. The conclusion depends on the specified Ward subtraction,
the matched transfer, and the gap $T-x$. In the certified depth-0.40
case at $\omega=2.8$, the holdout shrinks the width of the one-sided
interval from about $0.003671$ to $0.0001071$, about a factor of 34.
Positive Ward bath and validation frequencies ([source 47](#notebook-source-47))

Bounded read errors can be propagated without fitting a particular
spectrum. Suppose $D\le D_+$ and $M_-\le M\le M_+$, with $D>0$ and
$M_-\ge0$. Use $J(D,M)=M/(1-(x-h)M/D)$ and
$Q(M)=M(T-h)/(T-x)$. For $h<x<T$, a conservative enclosure of $F(x)$
is $[J(D_+,M_-),Q(M_+)]$. For $x<h$, it is
$[Q(M_-),J(D_+,M_+)]$. Indeed, $J$ increases in $M$ and its derivative
in $D$ has the sign of $h-x$. Multiply the resulting interval by
$x\prod_j(x-x_j)$, reversing endpoints where the factor is negative.
The 109-adic loss counts specify how many input digits an exact
calibration solve needs. Real read noise, interpolation of the
calibration polynomial, and uncertainty in the detector transfer
enter the physical interval in their respective units.

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="abjm-spin-four-source"></a>Spin-four transfer lemma and physical contour. [The dimension-six spin-four semishort cut of rank-two ABJM · Semishort spin-four transfer lemma](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-semishort-spin4.md#semishort-spin-four-transfer-lemma)
- <a id="abjm-matched-metric-source"></a>Spin-two transfer and source path. [Match the rank-two compact ABJM metric preparation](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-matched-metric-path.md)

- <a id="notebook-source-1"></a>Source 1 · [Rank-two ABJM on a matched cubic contour](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md)
- <a id="notebook-source-2"></a>Source 2 · [The protected probe dictionary for the rank-two ABJM radar experiment](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-probe-dictionary.md)
- <a id="notebook-source-3"></a>Source 3 · [The dimension-six spin-four semishort cut of rank-two ABJM](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-semishort-spin4.md)
- <a id="notebook-source-4"></a>Source 4 · [The spin-six semishort spectrum and the first long-family window in rank-two ABJM](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-spin6-and-long-spectrum.md)
- <a id="notebook-source-5"></a>Source 5 · [Rank-two ABJM on a matched cubic contour · Protected scalar projection lemma](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#protected-scalar-projection-lemma)
- <a id="notebook-source-6"></a>Source 6 · [Rank-two ABJM on a matched cubic contour · Subtract the protected logarithm before receiver matching](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#subtract-the-protected-logarithm-before-receiver-matching)
- <a id="notebook-source-7"></a>Source 7 · [The spin-six semishort spectrum and the first long-family window in rank-two ABJM · Transfer the three spin-six semishorts](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-spin6-and-long-spectrum.md#transfer-the-three-spin-six-semishorts)
- <a id="notebook-source-8"></a>Source 8 · [Separated four-point contributions in the repaired ABJM load · Carry spin six through all six loaded orderings](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-loaded-four-point-cuts.md#carry-spin-six-through-all-six-loaded-orderings)
- <a id="notebook-source-9"></a>Source 9 · [Rank-two ABJM on a matched cubic contour · Same-branch retarded singlet theorem](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#same-branch-retarded-singlet-theorem)
- <a id="notebook-source-10"></a>Source 10 · [Rank-two ABJM on a matched cubic contour · Protected mixed line data and a companion read](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#protected-mixed-line-data-and-a-companion-read)
- <a id="notebook-source-11"></a>Source 11 · [Mixed protected responses for the rank-two ABJM radar probes · Normalize the physical pseudoscalar vertex](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-mixed-protected.md#normalize-the-physical-pseudoscalar-vertex)
- <a id="notebook-source-12"></a>Source 12 · [Rank-two ABJM on a matched cubic contour · Dimension-two corollary](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#dimension-two-corollary)
- <a id="notebook-source-13"></a>Source 13 · [A radar-timed Ricci read from two scalar wavefronts · Calibrate a varying internal sphere radius](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/ads4-abjm-null-radar-ricci.md#calibrate-a-varying-internal-sphere-radius)
- <a id="notebook-source-14"></a>Source 14 · [The protected probe dictionary for the rank-two ABJM radar experiment · Evaluate a crossed Ward contribution on the original sources](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-probe-dictionary.md#evaluate-a-crossed-ward-contribution-on-the-original-sources)
- <a id="notebook-source-15"></a>Source 15 · [The protected probe dictionary for the rank-two ABJM radar experiment · Resolve the golden packet alias](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-probe-dictionary.md#resolve-the-golden-packet-alias)
- <a id="notebook-source-16"></a>Source 16 · [Archive record for abjm-radar-crossed-ward.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-58)
- <a id="notebook-source-17"></a>Source 17 · [Recover the crossed ABJM probe family by radial descendant level](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-radial-ward.md)
- <a id="notebook-source-18"></a>Source 18 · [Match the retarded stress block of the rank-two ABJM radar probes](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-stress-block.md)
- <a id="notebook-source-19"></a>Source 19 · [Crossed Ward projection of the cubic ABJM radar response](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-cubic-ward.md)
- <a id="notebook-source-20"></a>Source 20 · [Crossed Ward projection of the cubic ABJM radar response · Two inclusive phase measurements recover the complementary cubic term](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-cubic-ward.md#two-inclusive-phase-measurements-recover-the-complementary-cubic-term)
- <a id="notebook-source-21"></a>Source 21 · [Mixed protected responses for the rank-two ABJM radar probes · Subtract the protected singlet at a positive cut gap](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-radar-mixed-protected.md#subtract-the-protected-singlet-at-a-positive-cut-gap)
- <a id="notebook-source-22"></a>Source 22 · [Rank-two ABJM on a matched cubic contour · Remove the identity normalization at a shrinking gap](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#remove-the-identity-normalization-at-a-shrinking-gap)
- <a id="notebook-source-23"></a>Source 23 · [Rank-two ABJM on a matched cubic contour · Golden gap inverse and the 54-step alias](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-cubic-theorem.md#golden-gap-inverse-and-the-54-step-alias)
- <a id="notebook-source-24"></a>Source 24 · [Archive record for report.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-52)
- <a id="notebook-source-25"></a>Source 25 · [The dimension-six spin-four semishort cut of rank-two ABJM · Recover the weight-four rest read from finite momentum apertures](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-semishort-spin4.md#recover-the-weight-four-rest-read-from-finite-momentum-apertures)
- <a id="notebook-source-26"></a>Source 26 · [Archive record for report.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-60)
- <a id="notebook-source-27"></a>Source 27 · [The golden prime behind 81 and the Fourier repair of the radar read · Bound Ricci recovery from finite radar readings](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/ads4-golden-radar-fourier-completion.md#bound-ricci-recovery-from-finite-radar-readings)
- <a id="notebook-source-28"></a>Source 28 · `obsidian/timestamps/2026/11/23/1656-whats-special-about-109-math-edition.md#the-golden-clocks`
- <a id="notebook-source-29"></a>Source 29 · [Archive record for abjm-odd-gap-clock.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-56)
- <a id="notebook-source-30"></a>Source 30 · [The dimension-six spin-four semishort cut of rank-two ABJM · Recover the exchange-odd energy gaps](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-semishort-spin4.md#recover-the-exchange-odd-energy-gaps)
- <a id="notebook-source-31"></a>Source 31 · [The dimension-six spin-four semishort cut of rank-two ABJM · Derive the continuous weight-three spectrum](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-semishort-spin4.md#derive-the-continuous-weight-three-spectrum)
- <a id="notebook-source-32"></a>Source 32 · [The spin-six semishort spectrum and the first long-family window in rank-two ABJM · Resolve the continuous spin-six gap](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-spin6-and-long-spectrum.md#resolve-the-continuous-spin-six-gap)
- <a id="notebook-source-33"></a>Source 33 · [Archive record for abjm-continuous-odd-spectrum.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-51)
- <a id="notebook-source-34"></a>Source 34 · [The spin-six semishort spectrum and the first long-family window in rank-two ABJM · Extend the gap laws to spins eight and ten](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-spin6-and-long-spectrum.md#extend-the-gap-laws-to-spins-eight-and-ten)
- <a id="notebook-source-35"></a>Source 35 · [Spin mirrors and detector read counts from 109 · Prove the turn at spin 54](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-109-dimensional-forecast.md#prove-the-turn-at-spin-54)
- <a id="notebook-source-36"></a>Source 36 · [Spin mirrors and detector read counts from 109 · Finite certificate for the two-read theorem](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-109-dimensional-forecast.md#finite-certificate-for-the-two-read-theorem)
- <a id="notebook-source-37"></a>Source 37 · `obsidian/indexes/quantum-map.md#what-the-higher-abjm-spectra-close`
- <a id="notebook-source-38"></a>Source 38 · [The spin-six semishort spectrum and the first long-family window in rank-two ABJM · Separate the first long families by radial evolution](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-spin6-and-long-spectrum.md#separate-the-first-long-families-by-radial-evolution)
- <a id="notebook-source-39"></a>Source 39 · [The spin-six semishort spectrum and the first long-family window in rank-two ABJM · Resolve the conserved two-stress structures across the long window](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-spin6-and-long-spectrum.md#resolve-the-conserved-two-stress-structures-across-the-long-window)
- <a id="notebook-source-40"></a>Source 40 · [Spin mirrors and detector read counts from 109 · The next long-family reads](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-109-dimensional-forecast.md#the-next-long-family-reads)
- <a id="notebook-source-41"></a>Source 41 · [Spin mirrors and detector read counts from 109 · Test what the fifth radial read adds](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-109-dimensional-forecast.md#test-what-the-fifth-radial-read-adds)
- <a id="notebook-source-42"></a>Source 42 · [A base-109 solve on the original compact Weyl comparison · A single additional read tests the compact Weyl contrast](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-original-compact-one-shot.md#a-single-additional-read-tests-the-compact-weyl-contrast)
- <a id="notebook-source-43"></a>Source 43 · [Archive record for report.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-57)
- <a id="notebook-source-44"></a>Source 44 · [Archive record for abjm_minimax_observer.py](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-4)
- <a id="notebook-source-45"></a>Source 45 · [Archive record for abjm-minimax-observer.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-55)
- <a id="notebook-source-46"></a>Source 46 · [A stable regulated ABJM resonance and its stationary lapse response · Sharp positive-spectrum bounds from golden off-pole reads](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-stable-pole-and-lapse.md#sharp-positive-spectrum-bounds-from-golden-off-pole-reads)
- <a id="notebook-source-47"></a>Source 47 · [Archive record for abjm-golden-dispersion-bound.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-54)
