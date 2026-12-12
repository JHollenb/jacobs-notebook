# Congruence Filtrations, Ultrametric Return Fidelity, and the Quadratic Linearization Trichotomy

Jacob Hollenbeck

November 30, 2026

## Abstract

Reading an integral lattice or dynamical state modulo $p^m$ induces a congruence filtration of hidden symmetries whose structure splits by the order of the symmetry. A nontrivial symmetry of finite order can be hidden only at $(p,m)=(2,1)$, where the hidden part of a finite group is an elementary abelian $2$-group of commuting involutions; this covers the isometry groups of positive-definite lattices. A symmetry of infinite order is hidden at every precision of every prime, with one cyclic layer of order $p$ per digit past a threshold $k$. For $\mathrm{SL}_2(\mathbb Z)$ at an odd prime we assemble the whole tower into one theorem. Every infinite-order element has split, null or non-split type modulo $p$. Quantizing it in the finite Weil representation on $\mathbb C^{p^e}$ makes the negative log-fidelity between principal return states the exact $p$-adic ultrametric $d_F(j,j')=\max(0,e-k-v_p(j'-j))\ln p$, from the position state when the upper-right entry is a unit modulo $p$ and from an adapted stabilizer state otherwise. When the first-digit period is even, the half-period power of the element is $-I$ modulo every $p^m$ and its Weil lift is spatial parity. The trace sees the layer at level $m$ only through the quadratic form $\det$ at valuation $2m$, so for split and non-split elements the return test by trace detects only level $\lceil e/2\rceil$, and for every element it loses the sign of the return, which a polarization of traces recovers. A reversor pairs eigenvectors into hidden two-dimensional sectors whose relative phase is preserved by the first-level operator, erased by the hidden operator, and invisible to coarse Weyl operators. Digit entanglement is not a conjugacy invariant of the element, and the frame condition numbers of cyclic Weyl tomography are the same for every element because they come from the full group.

For quadratic-phase states, the ideal $(2\iota)$ controls the invertibility of the two-copy change of variables $T_\iota(u,v)=(u+\iota v,u-\iota v)$, and the involution decides whether ordinary or conjugate copies polarize. In odd-characteristic rings containing $\zeta_4$, two ordinary copies of a Gram phase state become an exact graph state $|a\rangle|Sa\rangle$, and the optimal measurement of a quadratic-phase family rises from order $2^{-m}$ in the number $m$ of field factors to a closed form that tends to one. In dyadic quotients the change of variables has a $2^n$-element kernel. For the invertible two-copy measurement we characterize zero conditional Fourier entropy by flat amplitudes and a compatible quadratic phase, and bound the entropy for nonuniform amplitudes and for labelled rows. The golden matrix links these finite phenomena to the real Mellin and theta transforms of $\mathbb Z[\varphi]$; at $p=109$ it is a split element of period $54$ with $k=1$. On a centered grid of spacing $\sqrt{2\pi\hbar/N}$ the phase-aligned finite golden operators converge strongly to the real metaplectic operator, a centered Gaussian is reproduced up to the Ehrenfest time $\ln N/(2\ln\varphi^2)$, and the finite maps instead have an exact revival after $h_pp^{\max(0,e-k_p)}$ steps at $N=p^e$.

## 1. Introduction

### 1.1 Congruence Filtrations and the Two Regimes

An observation is a map $q\colon X\to Y$ from a structured state space to a record. The information it loses is the kernel $K=\ker q$ for a homomorphism, or the fibers $\mathcal F_q(x)=\\{x':q(x')=q(x)\\}$ for a general map. For homomorphisms with abelian domain, a second observation $c\colon X\to Z$ recovers $K/(K\cap\ker c)\cong\operatorname{im}(c|_K)$. An ordered family of refinements produces a filtration whose successive quotients record what each refinement resolves. Section 2 applies this construction to reductions of integral lattice symmetries, Sections 3 and 4 to the quantum lift of a reduction, and Section 5 to quadratic phases that one copy cannot resolve.

### 1.2 Main Results

- **Finite against infinite order (Theorems 2.2 and 2.3, Corollary 2.4).** A finite-order integral symmetry is visible by the second binary digit and at the first digit of every odd prime. An infinite-order symmetry is hidden at every level, and past a threshold $k$ each digit reveals one further base $p$ digit of its return time. Definite lattices fall in the first case and units of indefinite forms in the second.
- **One fidelity law for every infinite-order element (Theorem 3.3, Corollary 3.4).** For every infinite-order $\gamma\in\mathrm{SL}_ 2(\mathbb Z)$ and odd $p$, the return states $U_ \gamma^{hj}|\psi_ 0\rangle$ on $\mathbb C^{p^e}$ have fidelity $p^{-(e-s)}$ with $s=\min(e,k+v_ p(j'-j))$, where $|\psi_ 0\rangle$ is the position state $|x\rangle$ when $\gamma_ {12}\not\equiv0\pmod p$ (more generally, when the layer matrix has a unit upper-right entry) and an adapted stabilizer state $U_ g|x\rangle$ otherwise. The law depends on $\gamma$ only through the first-digit period $h$ and the threshold $k$.
- **The tower theorem (Theorem 4.1).** At an odd prime the reduction of $\mathbb Z^2$ modulo $p^e$ and its quantum lift on $\mathbb C^{p^e}$ have the following structure. Finite-order symmetries are never hidden, and only $\pm I$ and reversors normalize the cyclic subgroup $\langle\gamma\rangle$. Every infinite-order symmetry has one of three reduction types, all obeying the law above. An even period makes $-I$ a power of $\gamma$ at every level. The trace sees split and non-split elements at doubled level, and every element without the sign of the return. The hidden layers carry two-dimensional sectors.
- **Arithmetic precision and branch recovery (Proposition 4.10).** At $p=109$ a section of the three-branch gluing gives a node whose thickness $m$ is first identifiable modulo $p^{m+1}$. Even the exact smoothing parameter has two possible input branches. A branch bit and $e$ digits of the marked parameter recover $e-2$ input digits for $e\ge4$.
- **The linearization trichotomy (Lemma 5.1, Theorems 5.2 and 5.3).** The ideal $(2\iota)$ and the sign $-\iota\sigma(\iota)$ decide which two-copy or displaced-difference construction linearizes a quadratic phase, and an exact entropy criterion decides when the invertible two-copy measurement is deterministic.
- **Two places of one unit (Section 6, Theorem 6.2).** The golden matrix $C=\left(\matrix{2&1\cr 1&1}\right)$ gives hyperbolic dynamics, Mellin diagonalization and Hecke theta unfolding over $\mathbb R$, and the ultrametric return structure of Corollary 3.4 at every odd prime. The two are joined by a finite-to-continuum limit: the phase-aligned finite operators converge strongly to the real one, with a logarithmic window for a Gaussian, while the finite maps have exact revivals that the real flow lacks.

### 1.3 What Is New

The group-theoretic half of Sections 2–4 is classical, and Section 7 gives sources result by result. The finite-order case is Minkowski's lemma, the infinite-order order law is the lifting-the-exponent computation behind uniform pro $p$ groups, the three reduction types are the conjugacy classes of $\mathrm{SL}_ 2(\mathbb F_ p)$, the position law is the stabilizer-overlap formula, and the optimal measurement of a cyclic family is the square-root measurement for geometrically uniform states. We did not find stated the fidelity law for every infinite-order element of $\mathrm{SL}_ 2(\mathbb Z)$, its ultrametric form, the criterion and adapted initial state that make it hold, the half-period identity $U_ \gamma^{N_ e/2}=c\\,\Pi$ for every element with even period, the hidden two-dimensional sectors, the frame condition numbers, or the assembled tower theorem. Each is a short consequence of known facts, so the contribution is the assembly with complete proofs and the computations that check them.

The two-copy construction of Section 5 is an instance of a known technique. Cancelling a quadratic phase by combining copies with coefficients whose squares sum to zero goes back to Decker, Høyer, Ivanyos and Santha, and Allcock, Doriguello, Ivanyos and Santha use a square root of $-1$ in this way to turn a qudit stabilizer state into its conjugate before Bell sampling. What Section 5 adds is the ring form, with the non-scalar $\zeta_4=X^{n/2}$ and the invertibility criterion $(2\iota)=R$, the exact coherent graph-state identity, the closed forms for the quadratic-phase family, the dyadic kernel, and the conditional-entropy characterization, whose zero-entropy class is the full-support stabilizer states of Gross subject to a compatibility condition with $\zeta_4$.

Section 6 is classical analysis at the golden unit. Its one theorem, the continuum limit (Theorem 6.2), works in the finite approximations of Weyl systems of Digernes, Varadarajan and Varadhan, and its time window is the Ehrenfest time at which coherent states begin to spread under quantized hyperbolic maps (Bonechi and De Bièvre). What it adds is the golden statement with the phase alignment, a strongly convergent interpolation, and the comparison with the exact finite revival.

### 1.4 Layout and Companion Documents

Section 2 proves the congruence dichotomy, Section 3 the fidelity law, the reduction types and the half-period identity, and Section 4 the tower theorem with the trace coordinate, the hidden two-dimensional sectors, and two phenomena that are not statements about a single element. Section 4.4 gives a related precision calculation for an arithmetic node. Section 5 proves the two-copy and displaced-difference identities and the entropy characterization, and Section 6 compares the golden map at the real and finite places and proves the finite-to-continuum limit. Section 7 places the earlier results in the literature. Appendix A maps the earlier tower results to the long-form proof note, *Golden-clock fidelity and* $\mathrm{SL}_ 2$ *generation at 109*, whose numbering this paper does not follow, and Appendix B lists the verification scripts in [verification/](verification/).

Three companion documents carry material that is not part of the proofs. [109 and the confluence primes](109-and-the-confluence-primes.md) explains why the prime 109 serves as the running example and defines the family of primes it belongs to. [Golden sampling and recovery](golden-sampling-and-recovery.md) treats sampling and recovery for the golden matrix modulo $p^e$: inversion and conditioning of the sampling kernel of Remark 6.1, Taylor and Vandermonde recovery, grouped exponential sums, tight sampling with erasures, and golden extrapolation stencils. The cyclotomic companion evaluates Theorem 5.2 at the ML-KEM, ML-DSA and Falcon parameters, replays the Gram and entropy tests, and compares the constructions of Section 5 with the class state of Anthropic's first lattice paper.

## 2. Congruence Filtrations of Symmetries

For $\Gamma\le\mathrm{GL}_n(\mathbb Z)$ and a prime $p$, let

$$
\Gamma=K_0(\Gamma)\supseteq K_1(\Gamma)\supseteq K_2(\Gamma)\supseteq\cdots,
\qquad
K_m(\Gamma)=\Gamma\cap\ker\\!\left(
\mathrm{GL}_n(\mathbb Z)\longrightarrow\mathrm{GL}_n(\mathbb Z/p^m\mathbb Z)
\right).
$$

An element of $K_ m(\Gamma)$ acts trivially on $\mathbb Z^n/p^m\mathbb Z^n$, so it is hidden from reduction modulo $p^m$. The $m\text{th}$ digit exposes the layer $K_ {m-1}(\Gamma)/K_ m(\Gamma)$. For a matrix $M\ne I$ write $v_ p(M-I)$ for the largest $k$ with $M\equiv I\pmod{p^k}$.

**Lemma 2.1 (Lifting at every prime).** Let $k\ge1$ and $M=I+p^kX$ with $X$ an integer matrix, $X\not\equiv0\pmod p$.

1. For every integer $u$, $M^u\equiv I+up^kX\pmod{p^{k+1}}$, where for $u\lt 0$ the power is taken in $\mathrm{GL}_n(\mathbb Z_p)$. In particular $M^\ell\not\equiv I\pmod{p^{k+1}}$ for every prime $\ell\ne p$.
2. If $p$ is odd, or $p=2$ and $k\ge2$, then $M^p\equiv I+p^{k+1}X\pmod{p^{k+2}}$, so $M^p\ne I$.

*Proof.* For $u\ge0$, in $M^u=\sum_i\binom ui p^{ik}X^i$ every term with $i\ge2$ is divisible by $p^{2k}$ and $2k\ge k+1$. For $u\lt 0$, $\det M\equiv1\pmod p$ makes $M$ invertible over $\mathbb Z_p$, and $(I+p^kX)(I-p^kX)=I-p^{2k}X^2$ gives $M^{-1}\equiv I-p^kX\pmod{p^{2k}}$, so the case $u\ge0$ applied to $M^{-1}$ gives the first part. For the second, the terms with $2\le i\le p-1$ carry $\binom pi p^{ik}$, divisible by $p^{2k+1}$, and the last term carries $p^{pk}$ with $pk\ge k+2$ for odd $p$. For $p=2$, $M^2=I+2^{k+1}X+2^{2k}X^2$ and $2k\ge k+2$ when $k\ge2$. $\square$

The exception $p=2$, $k=1$ is real: $-I=I+2(-I)$ squares to $I$.

**Theorem 2.2 (Finite-order symmetries are visible by the second binary digit).** Let $\gamma\in\mathrm{GL}_n(\mathbb Z)$ have finite order and $\gamma\equiv I\pmod{p^m}$ with $m\ge1$.

1. If $p$ is odd, or $p=2$ and $m\ge2$, then $\gamma=I$.
2. If $p=2$ and $m=1$, then $\gamma^2=I$.

Consequently, for every finite $\Gamma$, $K_m(\Gamma)=1$ for every odd $p$ and $m\ge1$, while at $p=2$, $K_2(\Gamma)=1$ and $K_1(\Gamma)$ is an elementary abelian $2$-group with at most $2^n$ elements.

*Proof.* Suppose $\gamma\ne I$ in the first case. A power of $\gamma$ has prime order $\ell$ and is still $\equiv I\pmod{p^m}$, so assume $\gamma$ has prime order $\ell$. Write $\gamma=I+p^kX$ with $k=v_p(\gamma-I)\ge m$. If $\ell\ne p$, Lemma 2.1(1) gives $\gamma^\ell\ne I$. If $\ell=p$, Lemma 2.1(2) applies because $k\ge2$ when $p=2$, and gives $\gamma^p\ne I$. For the second case, $\gamma=I+2X$ gives $\gamma^2=I+4(X+X^2)\equiv I\pmod 4$, so $\gamma^2=I$ by the first. A group of exponent two is abelian, and its commuting involutions are simultaneously diagonalizable over $\mathbb Q$ with eigenvalues $\pm1$, so it embeds in $\\{\pm1\\}^n$. $\square$

**Theorem 2.3 (Infinite-order symmetries are hidden at every level).** Let $\gamma\in\mathrm{GL}_ n(\mathbb Z)$ have infinite order and let $N_ m$ be its order modulo $p^m$. Set $m_ 0=1$ for odd $p$ and $m_ 0=2$ for $p=2$, let $h=N_ {m_ 0}$, and put $k=v_ p(\gamma^h-I)$, which is finite and at least $m_ 0$.

1. $N_m=h\\,p^{\max(0,m-k)}$ for every $m\ge m_0$.
2. $K_m(\langle\gamma\rangle)=\langle\gamma^{N_m}\rangle$ is infinite cyclic, so it is nontrivial at every level.
3. For $m\ge\max(k,m_ 0)$ the layer $K_ m/K_ {m+1}$ is cyclic of order $p$, and for $m_ 0\le m\lt k$ it is trivial. Each digit of precision beyond the $k\text{th}$ reveals one further base $p$ digit of the return time.

*Proof.* If $\gamma^n\equiv I\pmod{p^m}$ with $m\ge m_0$ then $h\mid n$. Write $n=ht$ and $M=\gamma^h=I+p^kX$. Iterating Lemma 2.1(2) gives $M^{p^r}=I+p^{k+r}X_r$ with $X_r\equiv X\pmod p$. For $t=p^ru$ with $p\nmid u$, Lemma 2.1(1) gives $M^t\equiv I+up^{k+r}X_r\not\equiv I\pmod{p^{k+r+1}}$. So $M^t\equiv I\pmod{p^m}$ if and only if $k+r\ge m$, and the least such $t$ is $p^{\max(0,m-k)}$. The second and third parts follow because $K_m(\langle\gamma\rangle)=\\{\gamma^n:N_m\mid n\\}$ and $K_m/K_{m+1}\cong\mathbb Z/(N_{m+1}/N_m)$. $\square$

**Corollary 2.4 (Definite against indefinite).** If $\Gamma$ preserves a positive-definite form, then $\Gamma$ is finite, because the integral isometry group is a discrete subgroup of a compact group. By Theorem 2.2 reduction modulo $p^m$ hides nothing for odd $p$, at most an elementary abelian $2$-group at precision $2$, and nothing at precision $4$. If $\Gamma$ contains an element of infinite order, which a definite form forbids, then by Theorem 2.3 reduction modulo any power of any prime hides a nontrivial cyclic group at every level. The condition separating the two cases is the order of the symmetry.

**Proposition 2.5 (Dyadic squaring and the ramified tower).** For $2\times2$ integer matrices of determinant one,

$$
(I+2X)^2\equiv I+4\bigl(X+\det(X)I\bigr)\pmod 8,
\qquad
(I+4X)^2\equiv I+8X\pmod{16}.
$$

In the ramified tower $\mathbb Z[\zeta_{2^\ell}]$, put $\varpi=1-\zeta_{2^\ell}$ and $d=v_\varpi(2)=2^{\ell-1}$, and let $\Gamma_r(\varpi^m)$ be the principal congruence subgroup of level $\varpi^m$ in $\mathrm{SL}_r$ over the completion $\mathcal O$ at $\varpi$. For $m\ge1$ the map $I+\varpi^mX\mapsto X\bmod\varpi$ identifies $\Gamma_r(\varpi^m)/\Gamma_r(\varpi^{m+1})$ with the traceless matrices over the residue field $\mathbb F_2$. For $m\gt d$ squaring induces an isomorphism

$$
\Gamma_r(\varpi^m)/\Gamma_r(\varpi^{m+1})
\xrightarrow{\ \sim\ }
\Gamma_r(\varpi^{m+d})/\Gamma_r(\varpi^{m+d+1}),
$$

while at $m=d$ the two terms of the square have equal valuation and their residues can cancel.

*Proof.* Determinant one gives $1+2\operatorname{tr}X+4\det X=1$, so $\operatorname{tr}X$ is even and Cayley–Hamilton gives $X^2\equiv\det(X)I\pmod2$. The second identity is the binomial expansion. In the tower, $\det(I+\varpi^mX)=1+\varpi^m\operatorname{tr}X+O(\varpi^{2m})$, so the layer consists of traceless residues. Every traceless residue lifts: a lift $I+\varpi^mX$ has determinant $\equiv1\pmod{\varpi^{m+1}}$, and multiplying one row by the inverse determinant changes the matrix only modulo $\varpi^{m+1}$. The map is a homomorphism because $(I+\varpi^mX)(I+\varpi^mY)=I+\varpi^m(X+Y)+\varpi^{2m}XY$. Now $(I+\varpi^mX)^2=I+2\varpi^mX+\varpi^{2m}X^2$ and $2\varpi^m=\varpi^{m+d}\cdot(2/\varpi^d)$ with $2/\varpi^d$ a unit. For $m\gt d$ the square term has valuation $2m\gt m+d$, so squaring sends the residue $X$ to the residue of $(2/\varpi^d)X$ at level $m+d$. Squaring is a homomorphism on these quotients because commutators of $\Gamma_r(\varpi^m)$ lie in $\Gamma_r(\varpi^{2m})\subseteq\Gamma_r(\varpi^{m+d+1})$. The induced map is injective and linear between spaces of the same finite dimension. $\square$

## 3. Metaplectic Return Orbits and Ultrametric Fidelity

### 3.1 The Weil Representation and the Position Law

Let $N=p^e$ for odd $p$, $\omega=e^{2\pi i/N}$, and $D(q,m)|z\rangle=\omega^{m(z+q/2)}|z+q\rangle$ on $\mathbb C^N$, with $1/2$ the inverse of $2$ modulo $N$. Write $X=D(1,0)$ and $Z=D(0,1)$. Distinct labels give distinct operators even up to phase, and an operator commuting with $X$ and $Z$ is a scalar: it is diagonal because $Z$ has distinct eigenvalues, and constant on the diagonal because it commutes with the shift $X$.

**Lemma 3.1 (Weil operators).** For every $G\in\mathrm{SL}_2(\mathbb Z/N\mathbb Z)$ there is a unitary $U_G$ with $U_GD(v)U_G^\dagger=D(Gv)$ for all $v$, unique up to a phase.

*Proof.* The chirp $\widehat L|z\rangle=\omega^{z^2/2}|z\rangle$ realizes $\Lambda=\left(\matrix{1&0\cr 1&1}\right)$, since $\widehat LD(q,m)\widehat L^\dagger=D(q,m+q)$. The negative-sign Fourier transform $\mathcal F|z\rangle=N^{-1/2}\sum_y\omega^{-zy}|y\rangle$ realizes $J=\left(\matrix{0&1\cr -1&0}\right)$. These two matrices generate $\mathrm{SL}_2(\mathbb Z)$, which maps onto $\mathrm{SL}_2(\mathbb Z/N\mathbb Z)$, and products of realizing unitaries realize products. Two realizations differ by an operator commuting with $X$ and $Z$, hence by a scalar. $\square$

For $G=\left(\matrix{a&b\cr c&d}\right)$ and $g=\gcd(b,N)$, the position law is

$$
|\langle z|U_G|x\rangle|^2=
\begin{cases}
g/N,&z\equiv ax\pmod g,\\
0,&\text{otherwise}.
\end{cases}
\tag{Lemma 3.2}
$$

We use $|x\rangle\langle x|=N^{-1}\sum_m\omega^{-mx}D(0,m)$. After covariance, $U_GD(0,m)U_G^\dagger=D(bm,dm)$, whose $z$ diagonal entry vanishes unless $bm\equiv0\pmod N$. Summing over these $g$ values of $m$ gives $g/N$ when $dz\equiv x\pmod g$ and zero otherwise. Since $ad\equiv1\pmod g$, the condition is $z\equiv ax\pmod g$.

**Composite moduli.** Lemma 3.1 and the position law hold, with the same proofs, for every odd modulus $N$ in place of $p^e$ and with $g=\gcd(b,N)$: the proofs use only that $2$ is invertible modulo $N$, that $\mathrm{SL}_ 2(\mathbb Z)\to\mathrm{SL}_ 2(\mathbb Z/N\mathbb Z)$ is onto, and that $d$ is invertible modulo $g$, which follows from $ad-bc=1$ and $g\mid b$. Taking $x=z=0$, the squared overlap between $U^s|0\rangle$ and $U^t|0\rangle$ is $|\langle0|U^{t-s}|0\rangle|^2=\gcd(N,b_ {t-s})/N$, where $U$ is a Weil operator of $\gamma$ and $b_ t$ is the upper-right entry of $\gamma^t$. For $N=pq$ with $p\ne q$ prime, a step $t$ with $\gcd(N,b_ t)=p$ gives a position distribution uniform on the $q$ multiples of $p$ in $\mathbb Z/N\mathbb Z$, so every nonzero outcome $z$ has $\gcd(N,z)=p$ and reveals the factor $p$; this happens with probability $1-1/q$. For $\gamma=C$ and $N=109\cdot653$, the step $t=54$ has $b_ {54}=F_ {108}\equiv3706\pmod N$ and $\gcd(N,3706)=109$, so the support has $653$ points. The smallest such step is $t=27$, and the steps $t\lt 200$ with this property are exactly the multiples of $27$. This gives no factoring advantage. Once such a step is known, matrix powering gives $b_ t\bmod N$ and a classical gcd of $b_ t$ with $N$ returns the same divisor, so finding the step is the hard part. The classical route is Williams's $p+1$ method, which computes $\gcd(F_ n\bmod N,N)$ for a highly composite $n$ (Williams 1982); a step exists here because the rank of apparition of $109$ in the Fibonacci numbers is $27$, which divides the $3$-smooth number $108=109-1$, exactly the situation in which classical $p\pm1$ methods succeed. The numbers are checked by [composite_position_check.py](verification/composite_position_check.py), which also tests the position law on dense Weil operators for odd composite $N$ between $9$ and $45$ (random words, and powers of the golden Weil operator at $N=15,21,33,35,39$, where the proper divisors $3,5,7,11,13$ of $N$ occur as $\gcd(b,N))$ and the overlap formula for odd composite $N$ between $15$ and $63$.

**Remark (Unitarity, carries, and QSVT for trace oracles).** An in-place read of $T(u)=u+u^{-1}$ must retain the branch when $u\ne u^{-1}$, while a compute oracle can preserve $u$; storing $(P_m,P_{m+1})$ gives an invertible recurrence step in two $n$-qubit residue registers, and comparing reversible bidirectional normalization to binary carry-lookahead requires a circuit and a cost model. For an available block encoding of a Hermitian contraction, quantum singular value transformation implements bounded Chebyshev polynomials with constant additional signal ancillas and degree-many queries; Draper's Fourier-basis addition replaces carry propagation for binary-register addition with controlled phases, leaving the costs of encoding, modular reduction where needed, and obtaining an exact modular trace as separate questions. [Trace fibers](signal-processing.md#information-retained-by-a-reversible-trace-read) · [Quantum singular value transformation](https://arxiv.org/abs/1806.01838) · [Draper addition](https://arxiv.org/abs/quant-ph/0008033)

### 3.2 The Fidelity Law

**Theorem 3.3 (Return-time fidelity for every infinite-order element).** Let $p$ be odd, $e\ge1$, $N=p^e$, and $\gamma=\left(\matrix{\gamma_ {11}&\gamma_ {12}\cr \gamma_ {21}&\gamma_ {22}}\right)\in\mathrm{SL}_ 2(\mathbb Z)$ of infinite order. Let $h$ be the order of $\gamma$ modulo $p$, $k=v_ p(\gamma^h-I)$, and $A$ the integer matrix with $\gamma^h=I+p^kA$. Write $U_ \gamma$ for the Weil operator of Lemma 3.1.

1. $A\not\equiv0\pmod p$, and if $\gamma_{12}\not\equiv0\pmod p$ then $A_{12}\not\equiv0\pmod p$.
2. If $A_{12}\not\equiv0\pmod p$, then for $x\in\mathbb Z/N\mathbb Z$ and $|\psi_j\rangle=U_\gamma^{hj}|x\rangle$,

$$
F(j,j')=|\langle\psi_j|\psi_{j'}\rangle|^2=p^{-(e-s)},\qquad s=\min\\{e,\\;k+v_p(j'-j)\\}. \tag{3.1}
$$

The state $|\psi_j\rangle$ is uniform on the $p^{e-s_j}$ sites $z\equiv x\pmod{p^{s_j}}$, $s_j=\min(e,k+v_p(j))$, so its position entropy is $(e-s_j)\ln p$.
3. Without a condition on $A_ {12}$ there is $g\in\mathrm{SL}_ 2(\mathbb Z)$ such that the states $U_ \gamma^{hj}U_ g|x\rangle$ satisfy (3.1). If $\gamma_ {12}\not\equiv0\pmod p$, $g=I$ works.

*Proof.* (1) $A\not\equiv0$ by the choice of $k$. Since $\gamma^h$ commutes with $\gamma$, so do $A$ and $A\bmod p$. From $\det(I+p^kA)=1$ we get $\operatorname{tr}A=-p^k\det A\equiv0\pmod p$. If $A_{12}\equiv0$, then $A\bmod p$ is lower triangular with diagonal $(a_0,-a_0)$. Either $a_0\not\equiv0$ and $\mathbb F_pe_2$ is the $(-a_0)$-eigenspace, or $a_0\equiv0$ and $\mathbb F_pe_2$ is the kernel. In both cases $\gamma\bmod p$ preserves $\mathbb F_pe_2$, so $\gamma_{12}\equiv0$.

(2) Iterating Lemma 2.1(2) gives $\gamma^{hp^r}=I+p^{k+r}A_r$ with $A_r\equiv A\pmod p$. For $n=p^vu\ne0$ with $p\nmid u$, Lemma 2.1(1) then gives

$$
\gamma^{hn}\equiv I+p^{k+v}uA\pmod{p^{k+v+1}}.
$$

If $k+v\lt e$, the upper-right entry of $\gamma^{hn}\bmod p^e$ has valuation $k+v$ and the upper-left entry is $\equiv1\pmod{p^{k+v}}$, so the position law gives the uniform distribution on $z\equiv x\pmod{p^{k+v}}$ and $|\langle x|U_\gamma^{hn}|x\rangle|^2=p^{k+v-e}$. If $k+v\ge e$, then $\gamma^{hn}\equiv I\pmod{p^e}$, $U_\gamma^{hn}$ is a scalar, and the fidelity is one. Since $\langle\psi_j|\psi_{j'}\rangle=\langle x|U_\gamma^{h(j'-j)}|x\rangle$, take $n=j'-j$.

(3) $A\bmod p$ is nonzero and traceless, hence not scalar for odd $p$, so some $v\in\mathbb F_ p^2$ is not an eigenvector. Choose $g\in\mathrm{SL}_ 2(\mathbb Z)$ whose second column reduces to $v$. Then $\gamma'=g^{-1}\gamma g$ has the same $h$ and $k$, its layer matrix $A'=g^{-1}Ag$ has $A'e_ 2\notin\mathbb F_ pe_ 2$, so $A'_ {12}\not\equiv0$. The unitary $U_ g^\dagger U_ \gamma U_ g$ realizes $\gamma'$, so $|\langle x|U_ g^\dagger U_ \gamma^{hn}U_ g|x\rangle|=|\langle x|U_ {\gamma'}^{hn}|x\rangle|$, and (2) for $\gamma'$ gives (3.1). $\square$

The hypothesis of part 2 is needed for the position state. At $p=3$, $e=3$, three elements with $A_{12}\equiv0$ violate (3.1) from the position state $|1\rangle$: $\left(\matrix{1&0\cr 1&1}\right)$ ($h=3$, $F=1$ for every pair; largest deviation from (3.1) $0.889$), $\left(\matrix{4&9\cr 27&61}\right)$ ($h=1$, $A\equiv\operatorname{diag}(1,2)$; largest deviation $0.333$), and $\left(\matrix{1&3\cr 1&4}\right)$ ($h=3$, $F=1/3$ where (3.1) predicts $1/9$; largest deviation $0.667$). All three obey (3.1) from $U_g|1\rangle$ with $g=\left(\matrix{1&1\cr 0&1}\right)$, to within $4\times10^{-14}$.

The depth $k$ in (3.1) is not always $1$. For $\gamma=\left(\matrix{5&2\cr 2&1}\right)$ at $p=13$, $h=14$ and $k=2$ occur without being built in, and at $e=3$ the 61 states $U_\gamma^{14j}|x\rangle$ obey (3.1) with $k=2$ to $4.2\times10^{-12}$, while the same law with $k$ forced to $1$ is off by $0.923$. For the golden matrix, $k_p\ge2$ happens exactly at Wall–Sun–Sun primes (Section 6.1). These checks are in [symmetry_survival_check.py](verification/symmetry_survival_check.py).

**Corollary 3.4 (Ultrametric fidelity and refocusing).** Under the hypotheses of Theorem 3.3(2), the distance

$$
d_F(j,j')=-\ln F(j,j')=\max(0,e-k-v_p(j'-j))\ln p
$$

descends to an ultrametric on $\mathbb Z/p^{\max(0,e-k)}\mathbb Z$. The valuation inequality for $(j_1-j_2)+(j_2-j_3)$ gives

$$
d_F(j_1,j_3)\le\max\bigl(d_F(j_1,j_2),d_F(j_2,j_3)\bigr),
$$

with equality when the two distances on the right differ. Equivalently, $F(j_1,j_3)\ge\min(F(j_1,j_2),F(j_2,j_3))$. Returns refocus to $|x\rangle$ up to phase if and only if $j\equiv0\pmod{p^{\max(0,e-k)}}$.

The balls of $d_F$ are the congruence classes of $j$ at the successive levels $0,\dots,\max(0,e-k)$, so the return classes are the leaves of the corresponding rooted $p$-ary tree. At $e\le k$, all returns refocus. At $e=k+1$, each nonzero step $j$ modulo $p$ has position entropy $\ln p$ and each distinct pair of steps modulo $p$ has fidelity $1/p$. At $e\ge k+2$, the steps $1$, $1+p$ and $2$ share the same position distribution and have fidelities $F(1,1+p)=p^{-(e-k-1)}$ and $F(1,2)=p^{-(e-k)}$. So $e=k+2$ is the first level at which position distributions and fidelities between distinct return classes decouple.

### 3.3 Reduction Types and the Half-Period Identity

**Theorem 3.5 (Three reduction types).** Let $p$ be odd, $\gamma\in\mathrm{SL}_2(\mathbb Z)$, $t=\operatorname{tr}\gamma$ and $\Delta=t^2-4$.

1. If $|t|\le1$, then $\gamma$ has order $4$, $6$ or $3$ (for $t=0,1,-1$), the same order modulo $p$, and it is never hidden. If $|t|\ge2$ and $\gamma\ne\pm I$, then $\gamma$ has infinite order.
2. For $\gamma$ of infinite order, the reduction modulo $p$ has one and only one of three types. It is *split* when $\left(\frac\Delta p\right)=1$: $\gamma$ is conjugate over $\mathbb F_p$ to $\mathrm{diag}(\lambda,\lambda^{-1})$ and $h=\operatorname{ord}\lambda$ divides $p-1$. It is *non-split* when $\left(\frac\Delta p\right)=-1$: the eigenvalues are $\lambda$ and $\lambda^{-1}=\lambda^p$ in $\mathbb F_{p^2}\setminus\mathbb F_p$ and $h$ divides $p+1$. It is *null* when $p\mid\Delta$: $\gamma\equiv\varepsilon(I+M)$ with $\varepsilon=\pm1$ and $M^2\equiv0$, and $h\in\\{1,2\\}$ if $M\equiv0$, otherwise $h=p$ for $\varepsilon=1$ and $h=2p$ for $\varepsilon=-1$.
3. For $p\ge5$ the maximal values $p-1$, $p$ (and $2p$), and $p+1$ are each attained by an infinite-order element of $\mathrm{SL}_2(\mathbb Z)$. At $p=3$ the split type is empty, while the null and non-split maxima are attained.
4. In every type, Theorems 2.3, 3.3 and 3.6 apply unchanged. The type constrains $h$, and $h$ decides whether $-I$ is a power of $\gamma$ modulo $p$. It changes neither the layer structure nor the fidelity law.

*Proof.* (1) For $t=0,1,-1$ the characteristic polynomial is $\Phi_4$, $\Phi_6$ or $\Phi_3$, and Theorem 2.2 makes reduction injective on $\langle\gamma\rangle$. For $|t|=2$, $\gamma=\pm(I+M)$ with $M^2=0$ and $\gamma^n=(\pm1)^n(I+nM)$. For $|t|\ge3$ there is a real eigenvalue of absolute value greater than one. (2) If $p\nmid\Delta$ the characteristic polynomial has two distinct roots with product one, in $\mathbb F_p$ when $\Delta$ is a square and otherwise in $\mathbb F_{p^2}$, where Frobenius swaps them, so $\lambda^{p+1}=1$. If $p\mid\Delta$ then $t\equiv2\varepsilon$, Cayley–Hamilton gives $(\gamma-\varepsilon I)^2\equiv0$, and $\gamma^n\equiv\varepsilon^n(I+nM)$ with $M=\varepsilon\gamma-I$. (3) For a primitive root $g$ modulo $p\ge5$ and an integer $t\ge3$ with $t\equiv g+g^{-1}$, the companion matrix $\left(\matrix{t&-1\cr 1&0}\right)$ has $h=p-1$. A generator $\lambda$ of the norm-one subgroup of $\mathbb F_{p^2}^\times$, of order $p+1$, and $t\equiv\lambda+\lambda^p$ give $h=p+1$. The matrices $\pm\left(\matrix{1&1\cr 0&1}\right)$ give $h=p$ and $2p$. At $p=3$, $\mathbb F_3^\times=\\{\pm1\\}$ forces $\lambda=\lambda^{-1}$. (4) Those theorems assume only infinite order, and for the position start $A_{12}\not\equiv0$. $\square$

As a check of part 2, [symmetry_survival_check.py](verification/symmetry_survival_check.py) classifies $324$ infinite-order integer matrices at each of the primes $3,5,7,11,13,29,109$. Of the $2268$ cases, $513$ are split, $735$ non-split and $1020$ null ($96$ scalar, $462+462$ with $\varepsilon=\pm1$), there are no split cases at $p=3$, and every case satisfies the constraint on $h$ for its type.

**Theorem 3.6 (The half-period identity).** Let $p$ be odd, $\gamma\in\mathrm{SL}_2(\mathbb Z)$ of infinite order, and $h$, $k$, $N_m=hp^{\max(0,m-k)}$ as above.

1. In any $G\le\mathrm{GL}_2(\mathbb Z)$ containing $\gamma$, every element of finite order other than $I$, in particular $-I$ and every reversor of finite order, acts nontrivially on $\mathbb Z^2/p\mathbb Z^2$, so every $K_m(G)$ is torsion-free.
2. $-I\in\langle\gamma\bmod p\rangle$ if and only if $h$ is even. In that case $\gamma^{N_m/2}\equiv-I\pmod{p^m}$ for every $m\ge1$. If $h$ is odd, no power of $\gamma$ is $\equiv-I$ modulo any $p^m$.
3. If $h$ is even, $K_m(\langle\gamma,-I\rangle)=\langle-\gamma^{N_m/2}\rangle$, which contains $K_m(\langle\gamma\rangle)$ with index two. Neither $-I$ nor $\gamma^{N_m/2}$ is hidden at level $m$, but their product is. The extra $\mathbb Z/2$ does not accumulate: for $m\ge k$ each further digit still reveals a layer $\mathbb Z/p$.
4. If $\rho\in\mathrm{GL}_ 2(\mathbb Z)$ satisfies $\rho\gamma\rho^{-1}=\gamma^{-1}$, conjugation by $\rho$ preserves each $K_ m(\langle\gamma\rangle)$ and acts on each layer $K_ m/K_ {m+1}\cong\mathbb Z/p$, $m\ge k$, as $-1$.
5. Let $\Pi|z\rangle=|-z\rangle$ on $\mathbb C^{p^e}$. Then $\Pi D(v)\Pi^{-1}=D(-v)$ and $\Pi$ commutes with every $U_\gamma$. If $h$ is even, $U_\gamma^{N_e/2}=c\\,\Pi$ for a phase $c$. On every state of definite parity, such as $|0\rangle$ and $(|x\rangle\pm|-x\rangle)/\sqrt2$ for $x\not\equiv0$, the origin value of the finite Wigner function, $W(0,0)=\operatorname{tr}(\rho\Pi)/p^e$, stays $\pm p^{-e}$ at all times.

*Proof.* (1) is Theorem 2.2 with $m=1$. (2) An involution of $\mathrm{SL}_ 2(\mathbb F_ p)$ is $\pm I$, since eigenvalues $1,-1$ would give determinant $-1$. So $\gamma^{h/2}\equiv-I\pmod p$ when $h$ is even, and $\gamma^n\equiv-I$ forces $h\mid2n$, $h\nmid n$. For the lift write $\gamma^{h/2}=-(I+p^{k'}Y)$ with $Y\not\equiv0$. Then $\gamma^h=I+2p^{k'}Y+p^{2k'}Y^2$, so $k'=k$ for odd $p$. Iterating Lemma 2.1(2) for $I+p^kY$ gives $\gamma^{(h/2)p^r}=(-1)^{p^r}(I+p^kY)^{p^r}\equiv-I\pmod{p^{k+r}}$, and $r=\max(0,m-k)$ gives the claim. (3) The elements of $\langle\gamma,-I\rangle$ are $\pm\gamma^n$, and $-\gamma^n\in K_ m$ if and only if $n\equiv N_ m/2\pmod{N_ m}$. Then $(-\gamma^{N_ m/2})^2=\gamma^{N_ m}$, and $K_ {m+1}=\langle(-\gamma^{N_ m/2})^p\rangle$ for $m\ge k$. (4) $\rho\gamma^n\rho^{-1}=\gamma^{-n}$. (5) $\Pi D(q,m)\Pi^{-1}|z\rangle=\omega^{-m(z-q/2)}|z-q\rangle=D(-q,-m)|z\rangle$, so $\Pi$ realizes $-I$. Each $U_ \gamma$ is a phase times a word in $\widehat L^{\pm1}$ and $\mathcal F^{\pm1}$, and $\Pi$ commutes with both. If $h$ is even, $U_ \gamma^{N_ e/2}$ and $\Pi$ realize the same element and differ by a scalar. For odd $N$ the phase-point operator at the origin is $N^{-1}\sum_ vD(v)=\Pi$, which gives $W(0,0)=\operatorname{tr}(\rho\Pi)/N$, and it is conserved because $\Pi$ commutes with $U_ \gamma$. $\square$

The identity $\gamma^{N_m/2}\equiv-I$ therefore holds at every level $m$, and only the length of the half-period $N_m/2$ changes with the level.

### 3.4 The Top-Digit Return Family and Copy Recovery

**Proposition 3.7 (The top-digit return family).** Under the hypotheses of Theorem 3.3(2), let $e\ge k+1$ and $t_e=hp^{e-k-1}$, so that $\gamma^{t_e}\equiv I+p^{e-1}A\pmod{p^e}$. The operator $U_\gamma^{t_e}$ preserves the fiber spanned by $|x+p^{e-1}a\rangle$, $a\in\mathbb F_p$, and commutes there with the Weyl shift by $p^{e-1}$. In its Fourier eigenbasis, with shift eigenvalue $\zeta^m$ and $\zeta=e^{2\pi i/p}$, covariance of $Z$ gives the eigenvalue ratios $u_{m-1}/u_m=\zeta^{A_{12}(m-1/2)+A_{22}x}$. Thus, with a common phase $c$,

$$
u_m=c\\,\zeta^{f(m)},\qquad
f(m)=-\tfrac{A_{12}}2m^2-A_{22}xm=\alpha(m-m_0)^2+f_0 ,
$$

with $\alpha=-A_{12}/2\ne0$ and $m_0=-A_{22}x/A_{12}$ in $\mathbb F_p$. Since $\langle m|x\rangle=p^{-1/2}$ for every $m$, shifting the Fourier label by $m_0$ and omitting common phases identifies the return state $U_\gamma^{jt_e}|x\rangle$ with $p^{-1/2}\sum_m\zeta^{j\alpha m^2}|m\rangle$, the scalar quadratic-phase family of Theorem 5.2 over $\mathbb F_p$.

*Proof.* Put $\delta=p^{e-1}$ and $V=U_\gamma^{t_e}$. By the proof of Theorem 3.3, $\gamma^{t_e}\equiv I+\delta A\pmod{p^e}$. Since $(I+\delta A)(0,p)^{\mathsf T}\equiv(0,p)^{\mathsf T}$, $V$ commutes with $D(0,p)$, whose eigenspace containing $|x\rangle$ is the fiber $\mathcal H_x=\mathrm{span}\\{|x+\delta a\rangle\\}$, so $V$ preserves $\mathcal H_x$. Since $e\ge2$, $\delta^2\equiv0\pmod{p^e}$, so $(I+\delta A)(\delta,0)^{\mathsf T}\equiv(\delta,0)^{\mathsf T}$ and $V$ commutes with the restriction $X_\delta$ of $D(\delta,0)$. Let $Z_x$ be the restriction of $\omega^{-x}D(0,1)$, so $Z_x|x+\delta a\rangle=\zeta^a|x+\delta a\rangle$. Covariance gives $VD(0,1)V^\dagger=D(\delta A_{12},1+\delta A_{22})$, which multiplies $|x+\delta a\rangle$ by $\omega^x\zeta^{a+A_{12}/2+A_{22}x}$ and moves it to $|x+\delta(a+A_{12})\rangle$, so $VZ_xV^\dagger=\zeta^{A_{12}/2+A_{22}x}X_\delta^{A_{12}}Z_x$ on $\mathcal H_x$. In the basis $|m\rangle=p^{-1/2}\sum_a\zeta^{-ma}|x+\delta a\rangle$ one has $X_\delta|m\rangle=\zeta^m|m\rangle$, with distinct eigenvalues, and $Z_x|m\rangle=|m-1\rangle$. So $V|m\rangle=u_m|m\rangle$, and applying the relation to $|m\rangle$ gives $u_{m-1}/u_m=\zeta^{A_{12}(m-1/2)+A_{22}x}$. Since $f(m-1)-f(m)=A_{12}(m-1/2)+A_{22}x$, the ratio $u_m/\zeta^{f(m)}$ is constant. $\square$

For equally likely members of a covariant family, the optimal measurement has a closed form.

**Theorem 3.8 (Optimal measurement of a covariant family).** Let $T$ be a finite abelian group with a unitary representation $j\mapsto V_j$, let $|\psi_j\rangle=V_j|\psi_0\rangle$ for $j\in T$ with equal priors, and let $w_\chi$ be the weight of $|\psi_0\rangle$ in the $\chi$-isotypic subspace, for $\chi$ in the character group of $T$. The optimal success probability is

$$
P_{\mathrm{opt}}=\frac1{|T|}\left(\sum_\chi\sqrt{w_\chi}\right)^2 .
$$

A cyclic family $V^j|\psi_0\rangle$ whose generator has $V^n$ scalar is the case $T=\mathbb Z/n$ after rephasing $V$ so that $V^n=I$, which changes no state up to phase.

*Proof.* The family lies in the span of the normalized isotypic components of $|\psi_0\rangle$, on which $V_j$ acts by $\chi(j)$. Averaging a POVM over $T$ makes it covariant without changing its success probability. In the normalized components, covariance fixes each diagonal element of the measurement seed at $1/|T|$, and positivity bounds each off-diagonal element by $1/|T|$ in modulus. The aligned rank-one seed attains these bounds. $\square$

**Corollary 3.9 (Quadratic-phase family).** Rephase $V=U_ \gamma^{t_ e}$ on the fiber of Proposition 3.7 so that $V^p=I$. Since $|\langle m|x\rangle|^2=1/p$ for every $m$, up to an affine relabeling the weights of the top-digit return family for one copy are the square-value distribution on $\mathbb F_ p$, and multiple copies convolve it. Let $\epsilon_ p=\left(\frac{-1}{p}\right)$. The sum of two squares has $p+\epsilon_ p(p-1)$ representations at zero and $p-\epsilon_ p$ at every other value. When $\epsilon_ p=1$, an invertible linear change of variables turns $x^2+y^2$ into the product $xy$, which gives these counts. When $\epsilon_ p=-1$, $x^2+y^2$ is the norm from $\mathbb F_ {p^2}$, which maps $\mathbb F_ {p^2}^\times$ onto $\mathbb F_ p^\times$ with fibers of size $p+1$ and vanishes only at the origin. So the two-copy weight is $\mu+(\epsilon_ p/p)(\delta_ 0-\mu)$ with $\mu$ uniform. Since $(\delta_ 0-\mu)^{\ast 2}=\delta_ 0-\mu$ and $\mu\ast (\delta_ 0-\mu)=0$, convolving gives

$$
P_1=\frac{(1+(p-1)/\sqrt2)^2}{p^2},\qquad
P_{2r}=\frac{\bigl(\sqrt{1+(p-1)(\epsilon_p/p)^r}+(p-1)\sqrt{1-(\epsilon_p/p)^r}\bigr)^2}{p^2}.
$$

In particular

$$
P_2=\frac{\bigl(\sqrt{p+\epsilon_p(p-1)}+(p-1)\sqrt{p-\epsilon_p}\bigr)^2}{p^3},
\qquad
1-P_{2r}=\frac{p-1}{4}p^{-2r}+O(p^{-3r})
$$

as $r\to\infty$ for fixed $p$. At $p=109$, $P_1=0.5038073449$ and $P_2=0.9984301922$.

## 4. The Tower Theorem

Throughout this section $p$ is odd, $N=p^e$, $U_G$ realizes $G$ as in Lemma 3.1, and for an element $\gamma$ of infinite order $h$, $k$, $A$ and $N_m=hp^{\max(0,m-k)}$ are as in Theorems 2.3 and 3.3. Write $\Gamma(p^m)$ for the principal congruence subgroup of level $p^m$ in $\mathrm{SL}_2(\mathbb Z)$.

**Theorem 4.1 (Reduction of $\mathrm{SL}_2(\mathbb Z)$ modulo powers of an odd prime).** Reduce $\mathbb Z^2$ modulo $p^e$, and consider its quantum lift on $\mathbb C^{p^e}$.

1. The symmetries of finite order, namely $-I$ and the elliptic elements of order $3$, $4$ and $6$ (among them the quarter-turn $J$, realized by the Fourier transform), are visible at the first digit and never hidden. The only ones that normalize a given cyclic subgroup $\langle\gamma\rangle$ are $\pm I$, which fix its layers, and reversors of $\gamma$, which act on them as $-1$. Elements of order $3$ and $6$ normalize no such subgroup. For the whole group the layer at each level $m\ge1$ is $\Gamma(p^m)/\Gamma(p^{m+1})\cong\mathfrak{sl}_2(\mathbb F_p)$, on which finite-order elements act by conjugation.
2. Every symmetry of infinite order has one of three types modulo $p$, split, null or non-split, and its first-digit period $h$ divides $p-1$, equals $p$ or $2p$, or divides $p+1$.
3. For each such element, past the threshold $k$ each further digit hides one more base $p$ digit of its return time. A quantum measurement from a suitable initial state distinguishes two returns with fidelity $p^{-(e-s)}$, $s=\min(e,k+v_ p(j'-j))$, for all three types.
4. When $h$ is even, $\gamma^{N_e/2}\equiv-I\pmod{p^e}$, its quantum lift is the parity $\Pi$, and together with $-I$ it gives the hidden group one extra $\mathbb Z/2$ at every level without changing the per-digit layers.
5. The trace sees the layer at level $m$ only through the quadratic form $\det$ on $\mathfrak{sl}_2(\mathbb F_p)$, at valuation $2m$. For an element $\gamma$ it sees the return $\gamma^n$ at valuation $2s_n+\eta$, with $\eta=0$ for split and non-split elements and $\eta\ge1$ for null elements with $\gamma\bmod p\ne\pm I$. So for split and non-split elements at precision $p^e$ the return test $\operatorname{tr}\gamma^n\equiv2$ detects only returns to level $\lceil e/2\rceil$, although the trace values carry more; for null elements the excess $\eta$ lowers the threshold for returns to $\lceil(e-\eta)/2\rceil$. The trace gives each return the same value as its inverse, and the Chebyshev maps $D_n=\operatorname{tr}\circ(\gamma\mapsto\gamma^n)$ move the valuation by $2v_p(n)$. For split and non-split elements the sign of the return is recovered at valuation $s_n+k$ by the polarization $\operatorname{tr}((\gamma^n-I)(\gamma^h-I))$. For every element the quantum trace $|\operatorname{tr}U_G|^2=\\#\mathrm{Fix}(G)$ separates all $e+1$ levels.
6. For a split or non-split element with $e\gt k$, a reversor $\rho$ exists modulo $p^e$. If $a$ is an eigenvector of $U_\gamma$ and $U_\rho a$ has the same first-level eigenvalue and a different hidden charge, then $a$ and $U_\rho a$ span a two-dimensional sector whose relative phase is preserved by the first-level operator, erased by the hidden operator $U_\gamma^h$, and invisible to every Weyl operator $D(p^{e-k}w)$. A split element with $h$ even has $p^{e-k}-1$ such eigenvalue pairs, and at $e=k+1$ each eigenvalue in a pair has multiplicity $(p-1)p^{k-1}/h$.

*Proof.* Part 1 is Theorem 2.2 and Theorem 3.6(1),(4), plus two facts proved here. For the layer, $I+p^mX\mapsto X\bmod p$ is a homomorphism with kernel $\Gamma(p^{m+1})$, since $(I+p^mX)(I+p^mY)=I+p^m(X+Y)+p^{2m}XY$; its image is traceless because $\det(I+p^mX)=1$, and every traceless residue occurs because $I+p^mX$ with $\operatorname{tr}X\equiv0\pmod p$ has determinant $\equiv1\pmod{p^{m+1}}$ and $\mathrm{SL}_2(\mathbb Z)\to\mathrm{SL}_2(\mathbb Z/p^{m+1})$ is onto. For the normalizers, let $\vartheta$ have finite order with $\vartheta\gamma\vartheta^{-1}=\gamma^{\pm1}$. If the sign is $+$ and $\gamma$ is hyperbolic, $\vartheta$ is diagonal in the eigenbasis of $\gamma$ with eigenvalues $\pm1$; the eigenlines of $\gamma$ are irrational and those of a rational involution with eigenvalues $1,-1$ are rational, so $\vartheta=\pm I$. If $\gamma=\pm(I+M)$ with $M\ne0$, then $\vartheta$ preserves $\ker M$ and has the form $\pm(I+cM)$, of finite order only for $c=0$. If the sign is $-$ and $\vartheta$ has order $3$ or $6$, then $\vartheta^3=\pm I$ is central while an odd power of a reversor still reverses, so $\gamma=\gamma^{-1}$, which is impossible. Part 2 is Theorem 3.5, part 3 is Theorems 2.3 and 3.3, part 4 is Theorem 3.6, part 5 is Theorem 4.3 and Proposition 4.4, and part 6 is Theorem 4.6. $\square$

The theorem describes how the structure depends on the level. The first digit carries the periods $h$. For each element, every deeper digit carries one hidden $\mathbb Z/p$ layer of its return time, of the same form at every level and governed by the same fidelity law. For the full group the layer at every level is the same $\mathfrak{sl}_2(\mathbb F_p)$. When $h$ is even, the identity $\gamma^{N_m/2}\equiv-I$ holds at every level. What changes from level to level is the integer $e-s$ in the fidelity, not the kind of structure. The theorem does not cover the entanglement between digits or the frame condition numbers of Section 4.3, and neither is a statement about a single element.

### 4.1 The Trace Coordinate and Dickson Polynomials

For an element $\gamma$ of infinite order put $t=\operatorname{tr}\gamma$, $\Delta=t^2-4$, $s_n=v_p(\gamma^n-I)$ without truncation at $e$, $Y=2\gamma-tI$, the scalar valuation $\sigma=v_p(Y)$, and the nilpotency excess $\eta=v_p(\Delta)-2\sigma$, with $\eta=\infty$ when $\Delta=0$. Write $\mathcal U_n(t)$ for the Lucas polynomials and $D_n(x)$ for the Dickson polynomials; Weyl operators always carry an argument, $D(v)$.

**Lemma 4.2 (Lucas and Dickson).** Let $\gamma\in\mathrm{SL}_ 2(\mathbb Z)$ and define $\mathcal U_ 0=0$, $\mathcal U_ 1=1$, $\mathcal U_ {n+1}=t\\,\mathcal U_ n-\mathcal U_ {n-1}$, and $D_ 0=2$, $D_ 1=x$, $D_ {n+1}=xD_ n-D_ {n-1}$. For every integer $n$:

1. $\gamma^n=\mathcal U_n(t)\\,\gamma-\mathcal U_{n-1}(t)\\,I$;
2. $\operatorname{tr}\gamma^n=D_n(t)$, and $D_m\circ D_n=D_{mn}$;
3. $2\gamma^n-D_n(t)I=\mathcal U_n(t)\\,Y$, where $Y$ is traceless with $Y^2=\Delta I$;
4. $D_n(t)^2-4=\Delta\\,\mathcal U_n(t)^2$.

*Proof.* (1) is Cayley–Hamilton, $\gamma^2=t\gamma-I$, and induction in both directions. Taking the trace gives (2), and composition follows from $\operatorname{tr}((\gamma^n)^m)=D_m(\operatorname{tr}\gamma^n)$ for any $\gamma$ of trace $x$. (3) follows by substitution, and $Y^2=4\gamma^2-4t\gamma+t^2I=\Delta I$. Squaring (3) and applying Cayley–Hamilton to $\gamma^n$ gives (4). $\square$

$D_n(x)=2T_n(x/2)$ is the normalized Chebyshev polynomial, and $D_2(x)=x^2-2$ is the angle-doubling map.

**Theorem 4.3 (The trace coordinate).**

1. *The trace near* $\pm I$. For $\varepsilon=\pm1$, $m\ge1$ and $M=\varepsilon(I+p^mX)\in\mathrm{SL}_ 2(\mathbb Z_ p)$, $\operatorname{tr}M-2\varepsilon=-\varepsilon p^{2m}\det X$. So $v_ p(\operatorname{tr}M-2\varepsilon)\ge2m$, with equality if and only if $X\bmod p$ is not nilpotent. The trace sees a layer element $X\bmod p\in\mathfrak{sl}_ 2(\mathbb F_ p)$ only through $\det$, and $X$ and $-X$ give the same value.
2. *The angle-doubling map.* For $x\in\mathbb Z$ put $g_x=\left(\matrix{x&-1\cr 1&0}\right)$, so $D_2(x)=\operatorname{tr}g_x^2$. If $x=p^eu$ with $e\ge1$ and $u$ a unit, then $g_x\equiv J^{-1}\pmod{p^e}$ and $g_x$ has infinite order with $h=4$ and $k=e$. The identity $D_2(x)-D_2(0)=p^{2e}u^2$ is part 1 with $\varepsilon=-1$, $m=e$ and $X=-ug_x$. Knowing the output to $K$ digits determines the input to only $\lceil K/2\rceil$ digits.
3. *Level formula.* $\eta\ge0$, and $\eta=0$ if and only if $Y/p^\sigma\bmod p$ is not nilpotent. For every $n$ with $s_n\ge1$, $v_p(\operatorname{tr}\gamma^n-2)=2s_n+\eta$. If $p\nmid\Delta$ then $\sigma=\eta=0$, and with $\gamma^n=I+p^{s_n}X_n$ the leading digit $(\operatorname{tr}\gamma^n-2)/p^{2s_n}\equiv-\det X_n$ has Legendre symbol $\left(\frac\Delta p\right)$. Null elements with $\gamma\bmod p\ne\pm I$ have $\sigma=0$ and $\eta\ge1$, and unipotent elements have $\eta=\infty$.
4. *The trace test.* If $p\nmid\Delta$, then $\\{n\ge1:\operatorname{tr}\gamma^n\equiv2\pmod{p^e}\\}=\\{n\ge1:N_{\lceil e/2\rceil}\mid n\\}$. The layers $K_m$ with $\max(k,\lceil e/2\rceil)\le m\lt e$ all pass this test. For $s\ge k$, the $p-1$ returns $\gamma^{N_su}$, $1\le u\le p-1$, are distinct modulo $p^{s+1}$, but they have $(p-1)/2$ distinct traces modulo $p^{2s+1}$, because $u$ and $-u$ give the same trace.
5. *Chebyshev maps shift the level.* If $s_n\ge1$ and $m\ge1$, then $v_p(D_m(\operatorname{tr}\gamma^n)-2)=2(s_n+v_p(m))+\eta$. So $D_m$ with $p\nmid m$, and every iterate $D_2^{\\,r}=D_{2^r}$, leaves the level unchanged, while $D_p$ raises it by one.
6. *The signed difference is a polarization.* Let $n=hp^vu$ with $p\nmid u$, so $s_n=k+v$. Then

$$
B(n):=\operatorname{tr}\gamma^{n+h}-\operatorname{tr}\gamma^n-\operatorname{tr}\gamma^h+2=\operatorname{tr}\bigl((\gamma^n-I)(\gamma^h-I)\bigr)\equiv p^{s_n+k}\\,u\\,\operatorname{tr}(A^2)\pmod{p^{s_n+k+1}},
$$

and $B(-n)\equiv-B(n)\pmod{p^{s_n+k+1}}$. If $p\nmid\Delta$, then $\operatorname{tr}(A^2)\equiv-2\det A$ is a unit, so the unsigned trace defect sits at valuation $2s_n$ while $B$ sits at valuation $s_n+k$ and carries $u$ with its sign.

*Proof.* (1) $1=\det(I+p^mX)=1+p^m\operatorname{tr}X+p^{2m}\det X$ gives $\operatorname{tr}M-2\varepsilon=\varepsilon p^m\operatorname{tr}X=-\varepsilon p^{2m}\det X$. A traceless $2\times2$ matrix modulo $p$ is nilpotent if and only if its determinant vanishes. (2) $g_x-J^{-1}=\mathrm{diag}(x,0)$, and $g_x^4-I=x(x^2g_x-2g_x-xI)$ with the bracket $\equiv-2J^{-1}$ modulo $p$, so $h=4$ and $k=e$. The identity is part 1 with $M=g_x^2=-(I-p^eug_x)$, and $D_2(x)\equiv D_2(0)\pmod{p^K}$ if and only if $v_p(x)\ge\lceil K/2\rceil$. (3) $Y^2=\Delta I$ gives $v_p(\Delta)\ge2\sigma$, with equality if and only if $(Y/p^\sigma)^2\not\equiv0$. By Lemma 4.2(3), $2(\gamma^n-I)=(D_n-2)I+\mathcal U_nY$. The residue $\bar Y=Y/p^\sigma\bmod p$ is traceless and nonzero, hence not scalar, so $v_p(aI+bY)=\min(v_p(a),v_p(b)+\sigma)$ and $s_n=\min(v_p(D_n-2),\tau)$ with $\tau=v_p(\mathcal U_n)+\sigma$. If $s_n\ge1$ then $D_n+2$ is a unit, and Lemma 4.2(4) gives $v_p(D_n-2)=2\tau+\eta\ge\tau$, so $s_n=\tau$ and $v_p(D_n-2)=2s_n+\eta$. If $p\nmid\Delta$, then $X_n\equiv\beta\bar Y$ with $\beta\in\mathbb F_p^\times$ because $X_n$ commutes with the regular semisimple $\gamma$, and $-\det X_n\equiv\beta^2\Delta$. For a null element with $\gamma\bmod p\ne\pm I$, $\gamma\equiv\varepsilon(I+M)$ with $M\not\equiv0$ gives $t\equiv2\varepsilon$ and $Y\equiv2\varepsilon M\not\equiv0\pmod p$, so $\sigma=0$, and $p\mid\Delta$ gives $\eta=v_p(\Delta)\ge1$; a unipotent element has $\Delta=0$. (4) If $p\nmid\Delta$ and $\operatorname{tr}\gamma^n\equiv2\pmod p$, then the semisimple $\gamma^n\bmod p$ is $I$, so $s_n\ge1$, and by part 3 the congruence modulo $p^e$ holds if and only if $s_n\ge\lceil e/2\rceil$. For the returns, Lemma 2.1 gives $\gamma^{N_su}\equiv I+p^suX\pmod{p^{s+1}}$ with a fixed $X\not\equiv0$, and the leading trace digit is $-u^2\det X$. (5) $D_m(\operatorname{tr}\gamma^n)=\operatorname{tr}\gamma^{nm}$ and $s_{nm}=s_n+v_p(m)$ by Lemma 2.1. (6) $\operatorname{tr}((P-I)(Q-I))=\operatorname{tr}PQ-\operatorname{tr}P-\operatorname{tr}Q+2$, $\gamma^{\pm n}-I\equiv\pm p^{s_n}uA\pmod{p^{s_n+1}}$ by the proof of Theorem 3.3, and $\gamma^h-I=p^kA$. Since $\operatorname{tr}A\equiv0$, $\operatorname{tr}(A^2)\equiv-2\det A$, which is a unit when $A$ is not nilpotent modulo $p$, as part 3 shows for $p\nmid\Delta$. $\square$

The trace map $\mathrm{SL}_2\to\mathbb A^1$ is the quotient by conjugation. On the layer $\Gamma(p^m)/\Gamma(p^{m+1})\cong\mathfrak{sl}_2(\mathbb F_p)$ of Theorem 4.1(1) it restricts to the quadratic form $\det$, shifted to valuation $2m$, and it loses three things. Valuations are doubled, so for split and non-split elements the return test by trace detects only level $\lceil e/2\rceil$. The sign of the return is lost, because a reversor conjugates $\gamma^n$ to $\gamma^{-n}$ and the trace is a class function. Nilpotent layer elements are detected late or never. The trace values carry more than the return test: for $C$ at $109^2$, $\operatorname{tr}C=3$ but $\operatorname{tr}C^{55}\equiv7088$, so $n\mapsto\operatorname{tr}C^n\bmod109^2$ is not periodic with period $N_1=54$, and the polarization of part 6, built from traces, separates deeper levels. Near $\pm2$ the $p$-adic dynamics of $D_2$ never creates or destroys a hidden digit, since $D_2(\pm2+y)-2=\pm4y+y^2$ has the valuation of $y$.

**Proposition 4.4 (The quantum trace distinguishes all levels).** For $G\in\mathrm{SL}_2(\mathbb Z/p^e)$, $|\operatorname{tr}U_G|^2=\\#\\{w\in(\mathbb Z/p^e)^2:Gw=w\\}$. If $G=I+p^sX$ with $s\lt e$ and $X\not\equiv0\pmod p$, then

$$
|\operatorname{tr}U_G|^2=p^{\min(e+s,\\;2s+v_p(\det X))}=p^{\min(e+s,\\;v_p(\operatorname{tr}G-2))},
$$

and $|\operatorname{tr}U_G|^2=p^{2e}$ if $s\ge e$. In the second form $G$ is lifted to $\mathrm{SL}_2(\mathbb Z_p)$, and the value does not depend on the lift. For $G=\gamma^n$ with $\gamma$ of infinite order and $s=\min(e,s_n)$, the value is strictly increasing in $s$. For a split or non-split $\gamma$ it is $p^{2s}$ for $0\le s\le e$, so the quantum trace on $\mathbb C^{p^e}$ separates all $e+1$ levels, whereas the classical trace modulo $p^e$ equals $2$ for every $s\ge\lceil e/2\rceil$. For a null $\gamma$ with excess $\eta$ it is $p^{\min(e+s,2s+\eta)}$ for $1\le s\lt e$ and at most $p^{\min(e,\eta)}$ at $s=0$.

*Proof.* $\mathrm{Ad}_{U_G}$ permutes the Hilbert–Schmidt orthogonal basis $\\{D(w)\\}$ by $D(w)\mapsto D(Gw)$, so its trace is the number of fixed labels. As a superoperator $\mathrm{Ad}_U=U\otimes\bar U$, whose trace is $|\operatorname{tr}U|^2$. Next, $Gw=w$ if and only if $Xw\equiv0\pmod{p^{e-s}}$. $X$ is primitive with Smith form $\mathrm{diag}(1,p^{v_p(\det X)})$, so the solutions number $p^{2s}p^{\min(v_p(\det X),e-s)}$. The second form is Theorem 4.3(1), and both forms equal $p^{2s+\min(e-s,v_p(\det X))}$ with $\det X$ determined modulo $p^{e-s}$. For $G=\gamma^n$, $1\le s\lt e$ gives $v_p(\operatorname{tr}\gamma^n-2)=2s+\eta$ by Theorem 4.3(3), which is $2s$ when $p\nmid\Delta$. At $s=0$ the matrix $G-I$ is nonzero modulo $p$ with $\det(G-I)=2-\operatorname{tr}G$, so the same count gives $p^{\min(e,v_p(\operatorname{tr}G-2))}$. For split and non-split $\gamma$ the matrix $G-I$ is then invertible modulo $p$, giving $1$. For a null $\gamma$ either $\operatorname{tr}G\equiv-2$, giving $1$, or $G\equiv I+nM$ with $p\nmid n$, and Lemma 4.2(4) with $\mathcal U_n(t)\equiv\pm n$ a unit gives valuation $\eta$. $\square$

### 4.2 Hidden Two-Dimensional Sectors

**Lemma 4.5 (Hidden layers commute with coarse Weyl operators).** Let $1\le m\le e$ and $G\in\mathrm{SL}_2(\mathbb Z)$. Then $U_G$ commutes with every $D(p^{e-m}w)$, $w\in(\mathbb Z/p^e)^2$, if and only if $G\equiv I\pmod{p^m}$.

*Proof.* $U_GD(p^{e-m}w)U_G^\dagger=D(p^{e-m}Gw)$, which equals $D(p^{e-m}w)$ if and only if $p^{e-m}(G-I)w\equiv0\pmod{p^e}$. $\square$

Let $\gamma$ be an element of infinite order with $p\nmid\Delta$, so $\gcd(h,p)=1$, and let $e\gt k$. Rephase $U=U_\gamma$ so that $U^{N_e}=I$, and put $U_{\mathrm{vis}}=U^{p^{e-k}}$, of order $h$, and $U_{\mathrm{hid}}=U^h$, of order $p^{e-k}$, which realizes $\gamma^h\in K_k$. An eigenvalue $\mu$ of $U$ is determined by its *first-level value* $\mu^{p^{e-k}}$ and its *hidden charge* $\mu^h$. For a unitary $V$ of finite order $|V|$ write $P_V(+X)=|V|^{-1}\sum_t|\langle+|V^t|+\rangle|^2$, the probability of finding $|+\rangle$ again after $V$ acts for a uniformly random time.

**Theorem 4.6 (Hidden two-dimensional sectors).** With $\gamma$, $e\gt k$ and $U$ as above:

1. *Reversors exist modulo* $p^e$. There is $\rho\in\mathrm{SL}_ 2(\mathbb Z)$ with $\rho\gamma\rho^{-1}\equiv\gamma^{-1}$ and $\rho^2\equiv-I\pmod{p^e}$. For a null element with $\gamma\bmod p\ne\pm I$ such a $\rho$ exists if and only if $p\equiv1\pmod4$.
2. $U_\rho UU_\rho^{-1}=c\\,U^{-1}$ with $c^{N_e}=1$, so $U_\rho$ maps the eigenspace $E_\mu$ onto $E_{c/\mu}$ and inverts the hidden charge up to the fixed phase $c^h$.
3. Let $a\in E_\mu$ be a unit vector and $b=U_\rho a$. Suppose $\mu$ and $c/\mu$ have the same first-level value and different hidden charges, and put $|\pm\rangle=(a\pm b)/\sqrt2$. Then $P_{U_{\mathrm{vis}}}(+X)=1$; $P_{U_{\mathrm{hid}}}(+X)=P_U(+X)=\tfrac12$; $\langle+|Z|+\rangle=\langle-|Z|-\rangle$ for every $Z$ in the span of the $D(p^{e-k}w)$; and if $h$ is even, $U_\rho b\in\mathbb Ca$, so $U_\rho$ acts on $\mathrm{span}\\{a,b\\}$ as a bit flip up to phases.
4. *Count for split elements.* If $\gamma$ is split, every $N_ e\text{th}$ root of unity is an eigenvalue of $U$, and the unordered pairs $\\{\mu,c/\mu\\}$ satisfying part 3 number $p^{e-k}-1$ if $h$ is even and $(p^{e-k}-1)/2$ if $h$ is odd. At $e=k+1$ each eigenvalue in such a pair has multiplicity $(p-1)p^{k-1}/h$, so each pair carries that many orthogonal two-dimensional sectors.

*Proof.* (1) Since $\gamma\bmod p$ is not scalar, $\gamma$ is conjugate over $\mathrm{GL}_ 2(\mathbb Z_ p)$ to its companion matrix $\gamma_ t=\left(\matrix{t&-1\cr 1&0}\right)$. With $S=\left(\matrix{0&1\cr 1&0}\right)$, which reverses $\gamma_ t$, every reversor is $S$ times an element $bI+a\gamma_ t$ of the centralizer, namely $\rho_ 0=\left(\matrix{a&b\cr ta+b&-a}\right)$, which is traceless with $\det\rho_ 0=-(a^2+tab+b^2)$, so $\rho_ 0^2=-\det(\rho_ 0)I$. The binary form $a^2+tab+b^2$ has discriminant $\Delta$. When $p\nmid\Delta$ it is nondegenerate modulo $p$ and represents $-1$, and Hensel's lemma lifts the solution because the gradient $(2a+tb,ta+2b)$ vanishes modulo $p$ only at $0$. When $p\mid\Delta$ the form is $(a+tb/2)^2$ modulo $p$, which represents $-1$ if and only if $p\equiv1\pmod4$, and a solution lifts because $t^2\equiv4$ makes the gradient $(2a+tb)(1,t/2)$, which vanishes modulo $p$ only where the form does. Conjugating back preserves trace and determinant, and $\mathrm{SL}_ 2(\mathbb Z)\to\mathrm{SL}_ 2(\mathbb Z/p^e)$ is onto. (2) $U_ \rho UU_ \rho^{-1}$ realizes $\gamma^{-1}$, so it is $cU^{-1}$, and raising to the power $N_ e$ gives $c^{N_ e}=1$. (3) $U_ {\mathrm{vis}}$ has the same eigenvalue on $a$ and $b$. If $U_ {\mathrm{hid}}$ has eigenvalues $\theta_ a\ne\theta_ b$, then $|\langle+|U_ {\mathrm{hid}}^t|+\rangle|^2=\tfrac12+\tfrac12\mathrm{Re}(\theta_ a/\theta_ b)^t$, which averages to $\tfrac12$ over a period, and the same holds for $U$. By Lemma 4.5 with $m=k$, $D(p^{e-k}w)$ commutes with $U_ {\mathrm{hid}}$, so $\langle a|D(p^{e-k}w)|b\rangle=(\theta_ b/\theta_ a)\langle a|D(p^{e-k}w)|b\rangle=0$, and the cross terms vanish. If $h$ is even, $U_ \rho^2$ is a phase times $\Pi$, which is a phase times $U^{N_ e/2}$ by Theorem 3.6(5), so $U_ \rho^2$ is scalar on $E_ \mu$. (4) A split $\gamma$ is conjugate in $\mathrm{SL}_ 2(\mathbb Z/p^e)$ to $\mathrm{diag}(\lambda,\lambda^{-1})$ by some $g$, with $\lambda$ of order $N_ e$. The dilation $P_ \lambda|x\rangle=|\lambda x\rangle$ realizes this matrix with no phase, $\mathcal F$ realizes $J$, and $\mathcal FP_ a\mathcal F^{-1}=P_ {a^{-1}}$. So $U'=U_ gP_ \lambda U_ g^{-1}$ realizes $\gamma$ with $U'^{N_ e}=I$, and $U_ g\mathcal FU_ g^{-1}$ reverses it with $c=1$. Other reversors differ by elements of the centralizer, whose realizations commute with $U'$, and rephasing $U$ by $\xi$ multiplies $c$ by $\xi^2$ without changing the pairs. On a character $|\chi\rangle$, $P_ \lambda$ has eigenvalue $\chi(\lambda)^{-1}$, and restriction of characters to $\langle\lambda\rangle$ is onto, so every $N_ e\text{th}$ root of unity occurs. With $c=1$ the first-level value $\nu$ is fixed by inversion if and only if $\nu^2=1$, which gives $\nu=\pm1$ for even $h$ and $\nu=1$ for odd $h$. The hidden charge is fixed only at $1$ because $p^{e-k}$ is odd, so each fixed first-level value carries $p^{e-k}-1$ nontrivial charges in $(p^{e-k}-1)/2$ inverse pairs. For the multiplicity at $e=k+1$, $P_ \lambda$ permutes the position basis by $x\mapsto\lambda x$, and an orbit of length $L$ carries every $L\text{th}$ root of unity once. Rephasing changes neither the eigenspaces nor the pairs, so count for $U'$. There an eigenvalue in a pair has nontrivial charge, hence order divisible by $p$, so it comes only from orbits of units, which have length $N_ e$; orbits of non-units have length dividing $h$. There are $\varphi(p^e)/N_ e=(p-1)p^{k-1}/h$ orbits of units. $\square$

These sectors are hidden at precision $p^k$ in the sense of part 3. At $e=k+1$ they are sectors of digit $k+1$. For the diagonal torus generated by a primitive root modulo $p^2$ ($h=p-1$, $k=1$) the pairs are the $p-1$ planes $\\{\chi,\bar\chi\\}$ of characters with $r\bmod(p-1)\in\\{0,\tfrac{p-1}2\\}$ and nonzero charge, each of multiplicity one, so there are $108$ sectors at $p=109$. For the golden matrix at $109^2$, $h=54$, so there are $108$ pairs of multiplicity two, that is $216$ two-dimensional sectors. For non-split elements parts 1–3 hold on every plane, but some eigenvalues can be absent, so the split count is only an upper bound.

### 4.3 Two Phenomena Beyond the Cyclic Subgroup

Two phenomena of the $p^e$ tower lie outside Theorem 4.1: the entanglement between base $p$ digits of eigenvectors of $U_ \gamma$, and the frame condition numbers of cyclic Weyl tomography. The first depends on how $\gamma$ sits relative to the digit factorization, and the second is a property of the full group.

**Proposition 4.7 (The Schmidt-entropy profile of a character).** Let $\chi$ be a Dirichlet character modulo $p^e$ of conductor $p^f$, and $|\chi\rangle=\varphi(p^e)^{-1/2}\sum_x\chi(x)|x\rangle$. Write $x=x_0+p^my$ with $x_0\in\mathbb Z/p^m$ the low digits. Across the cut $\mathbb C^{p^e}=\mathbb C^{p^m}\otimes\mathbb C^{p^{e-m}}$ the Schmidt spectrum of $|\chi\rangle$ is flat, and its entropy is $S_m=\log_2\varphi(p^{\min(m,f-m)})$ for $1\le m\lt f$ and $S_m=0$ for $m\ge f$.

*Proof.* Rows are indexed by units $x_0$ modulo $p^m$, and $\psi(x_0,y)=\chi(x_0)\chi(1+p^mx_0^{-1}y)$. If $m\ge f$ the second factor is $1$. If $m\lt f\le2m$, then $t\mapsto\chi(1+p^mt)$ is a primitive additive character of $\mathbb Z/p^{f-m}$, so row $x_0$ is a multiple of the additive character of frequency $x_0^{-1}\bmod p^{f-m}$; rows in different classes are orthogonal and rows in the same class proportional, giving $\varphi(p^{f-m})$ equal classes. If $2m\lt f$, two distinct rows with $d=x_0'-x_0$, $j=v_p(d)\lt m$, have inner product $\sum_{x\equiv x_0}\bar\chi(1+d/x)$, a sum of $\bar\chi$ over a coset of $1+p^{m+j}\mathbb Z_p$ when $1+d/x_0$ is a unit and zero otherwise. It vanishes because $m+j\lt f$. So the $\varphi(p^m)$ rows are orthogonal and of equal norm. $\square$

For the diagonal torus, the conductor is a layer quantity: $p^f$ is the least level at which the hidden part $\\{P_a:a\equiv1\pmod{p^f}\\}$ acts trivially on $|\chi\rangle$. So for that representative, digit entanglement is a function of the layer level of the eigenvector. At $e=2$ the charged characters have $S_1=\log_2(p-1)$ and the uncharged ones $S_1=0$. The next proposition shows that this link holds for the diagonal representative only.

**Proposition 4.8 (Digit entanglement is not a conjugacy invariant).** At $N=p^2$ with the cut between the two base $p$ digits:

1. The chirp $\widehat L$ realizes $\Lambda=\left(\matrix{1&0\cr 1&1}\right)$, so $\widehat LP_a\widehat L^{-1}$ realizes the conjugate element $\Lambda\\,\mathrm{diag}(a,a^{-1})\Lambda^{-1}$. Write $\chi(1+py)=\zeta^{j'y}$ with $j'$ a unit multiple of the charge. The eigenvector $\widehat L|\chi\rangle$ has Schmidt rank $p-1$ if $j'=0$, $(p-1)/2$ if $j'$ is a non-square and $(p+1)/2$ if $j'$ is a nonzero square, with Schmidt weights the fiber sizes of $x_0\mapsto x_0+j'x_0^{-1}$ on $\mathbb F_p^\times$.
2. The hidden dilation $P_{1+p}$ has a product eigenbasis $|x_0\rangle\otimes|f_\kappa\rangle$, with $f_\kappa$ a Fourier mode of the high digit.
3. For $k=1$ the states $U_\gamma^{\pm h}|x\rangle$ of Theorem 3.3, whose mutual fidelity is $p^{-1}$, are product states.
4. Conjugate elements can have one-dimensional eigenspaces whose eigenvectors carry different digit entanglement.

Consequently digit entanglement is not determined by any conjugation-invariant datum of $\gamma$, including $h$, $k$, $N_m$, $\Delta$, the type, the fidelity law, the half-period identity, the trace data and the sector structure of Theorem 4.6.

*Proof.* (1) $\psi(x_0+py)$ is a phase in $x_0$ times $\zeta^{y(x_0+j'x_0^{-1})}$, since $(x_0+py)^2/2\equiv x_0^2/2+px_0y\pmod{p^2}$. Rows with equal frequency are proportional and rows with distinct frequencies orthogonal. For $j'\ne0$ the fiber of $s$ has $1+\left(\frac{s^2-4j'}p\right)$ elements, and counting the $s$ with nonempty fiber gives the ranks. (2) $(1+p)(x_0+py)=x_0+p(y+x_0)$ shifts the high digit by an amount set by the low digit. (3) By the position law, $U_\gamma^{\pm h}|x\rangle$ is supported on $x+p\mathbb Z$, which fixes the low digit, and the fidelity is (3.1) with $v_p(2)=0$. (4) is the computed example below. Each listed datum is invariant under $\gamma\mapsto g\gamma g^{-1}$, and the sector structure is carried along by $U_g$. $\square$

For the matrix $\left(\matrix{4&-1\cr 1&0}\right)$ at $109^2$, which generates a conjugate of the diagonal torus, the eigenvectors $U_g|\chi\rangle$ with nonzero charge, whose eigenspaces are one-dimensional, have digit entropy $5.312$ or $5.333$ bits and Schmidt rank $54$, while for the diagonal torus they have $\log_2108=6.755$ bits and rank $108$ (Appendix B).

For primitive $u\in(\mathbb Z/p^e)^2$, the line $\ell_u=\\{tu\\}$ carries the cyclic group $\\{D(tu)\\}$ of order $p^e$, and $D(u)$ has an orthonormal eigenbasis $\mathcal B_\ell$. The lines are the $p^e+p^{e-1}$ points of $\mathbb P^1(\mathbb Z/p^e)$. For weights $w_\ell\gt 0$ the frame operator on operators is $\mathfrak F=\sum_\ell w_\ell\sum_{b\in\mathcal B_\ell}|P_b\rangle\\!\rangle\langle\\!\langle P_b|$ with $P_b=|b\rangle\langle b|$, and $\kappa$ is the ratio of the largest to the smallest singular value of the measurement map on traceless operators.

**Theorem 4.9 (Frame condition numbers of the cyclic Weyl family).**

1. $\mathfrak F$ is diagonal in the Weyl basis, with eigenvalue $\sum_{\ell\ni w}w_\ell$ on $D(w)$.
2. A label $w\ne0$ of valuation $v$ lies on $p^v$ primitive lines. They form one orbit of the hidden part $\langle\nu^{p^{e-v}}\rangle$ of a transvection $\nu$ ($h=p$, $k=1$), and they are the fiber of reduction to $\mathbb P^1(\mathbb Z/p^{e-v})$, filtered by the layers $\Gamma(p^j)/\Gamma(p^{j+1})\cong\mathfrak{sl}_2(\mathbb F_p)$, each acting transitively on a fiber of size $p$.
3. With uniform weights the spectrum of $\mathfrak F$ on traceless operators is $p^v$ with multiplicity $p^{2(e-v)}-p^{2(e-v-1)}$ for $0\le v\le e-1$, so $\kappa=p^{(e-1)/2}$.
4. For any positive weights $\kappa\ge p^{(e-1)/2}$, with equality only for uniform weights.
5. With uniform weights $\mathrm{Ad}_{U_G}$ commutes with $\mathfrak F$ for every $G\in\mathrm{SL}_2(\mathbb Z/p^e)$, so $\kappa$ and the whole spectrum are the same for every $\gamma$.
6. What $\gamma$ changes is the number of $\langle\gamma\rangle$-orbits on lines. For split $\gamma$ with $p\nmid\Delta$ it is $2+\sum_{m=1}^{e}c_m+\sum_{m=1}^{e-1}c_m$ with $c_m=\gcd(2,h)(p-1)p^{\min(m,k)-1}/h$, and for non-split $\gamma$ it is $\gcd(2,h)(p+1)p^{\min(e,k)-1}/h$. The frame spectrum $p^0,\dots,p^{e-1}$ has $e-1$ successive ratios $p$, while the hidden return time has $\max(0,e-k)$ digits; for $e\ge2$ these coincide if and only if $k=1$.

*Proof.* (1) $\sum_ b|P_ b\rangle\\!\rangle\langle\\!\langle P_ b|$ is the orthogonal projection onto the operators diagonal in $\mathcal B_ \ell$, which is $\mathrm{span}\\{D(tu)\\}$, and the $D(w)$ are orthogonal. (2) Write $w=p^vu_ 0$. A primitive line contains $w$ if and only if it reduces to $\ell_ {u_ 0}$ modulo $p^{e-v}$, and that fiber has $p^v$ points. With $y$ such that $\det(u_ 0,y)$ is a unit and $\phi$ with $\phi(u_ 0)=1$, $\phi(y)=0$, the transvection $\nu=I+y\phi$ gives $\nu^{np^{e-v}}u_ 0=u_ 0+np^{e-v}y$, which are $p^v$ distinct lines through $w$. For the layers, $I+p^jX$ sends $u$ to $u+p^jXu$, and $Xu$ covers $\mathbb F_ p^2/\mathbb F_ pu$ as $X$ ranges over $\mathfrak{sl}_ 2(\mathbb F_ p)$, so each layer acts transitively on the $p$ lifts of a line from $\mathbb Z/p^j$ to $\mathbb Z/p^{j+1}$. (3) Count labels of each valuation. (4) A label of valuation $0$ lies on one line, so $\lambda_ {\min}\le\min_ \ell w_ \ell$. Over each point of $\mathbb P^1(\mathbb F_ p)$ lie $p^{e-1}$ lines, all through the labels of valuation $e-1$ above it, whose eigenvalue is at least $p^{e-1}\min_ \ell w_ \ell$, with equality only if every weight in the fiber is minimal. (5) $U_ G$ maps $\mathcal B_ \ell$ to $\mathcal B_ {G\ell}$, and $\mathrm{SL}_ 2(\mathbb Z/p^e)$ is transitive on primitive vectors and preserves valuation. (6) A split $\gamma$ acts in the chart $(1,y)$ by $y\mapsto\lambda^{-2}y$, and a slope of valuation $j$ is a unit modulo $p^{e-j}$, on which $\lambda^2$ has order $N_ m/\gcd(2,h)$ with $m=e-j$; the chart $(x,1)$ with $p\mid x$ contributes $m=1,\dots,e-1$, and the two eigenlines are fixed. For non-split $\gamma$, if $\gamma^n=aI+bY$ fixes a line modulo $p^e$ with $b\not\equiv0\pmod{p^e}$, then $Y$ would have an eigenline modulo $p$, which a non-square $\Delta$ forbids; so $\gamma^n\equiv\pm I$, and $\langle\gamma\rangle/(\langle\gamma\rangle\cap\\{\pm I\\})$ acts freely. $\square$

So the frame condition numbers are not a statement about any single element. They come from the full-group layers acting on directions, one factor $p$ per layer, and they depend on the measurement family: the finite-field mutually unbiased bases on the same space, whose phase space $\mathbb F_{p^e}^2$ has no congruence filtration, form a tight frame with $\kappa=1$. For $C$ at 109 the numbers agree with the return-time tower ($\kappa^2=109^{e-1}=N_e/N_1$) only because $k=1$.

### 4.4 Arithmetic precision and a hidden branch label

At $p=109$, the golden, cyclotomic, and ramified equations

$$
f(X)=X^2+X-1,\qquad g(X)=X^{36}-X^{18}+1,\qquad h(X)=(X-10)^2-p
$$

share the residue $10$. Write $P=fgh$ and set $A=P(n)$ for a section $n\in10+p\mathbb Z_p$. The associated genus-two curve has affine equation $y^2=(x^2-A)(x-1)(x-2)(x-3)(x-6)$ when $A\ne0$. The fixed quartic has square unit value $36$ at $x=0$, so dividing by its local square root gives the node equation $uv=A$ up to a unit.

**Proposition 4.10 (Exact precision and a companion branch read).** If $m=v_p(A)$ is finite, the local curve modulo $p^e$ determines exactly $\min(e,m)$ as the length of the relative singular subscheme. The thickness $m$ is first identifiable at $e=m+1$. For each $A\in p^4\mathbb Z_p$, the equation $P(n)=A$ has one solution in each of $9057+p^2\mathbb Z_p$ and $8512+p^2\mathbb Z_p$, which are all its solutions in $10+p\mathbb Z_p$. At any $e\ge4$, the marked parameter modulo $p^e$ and the bit that tests $f(n)\equiv0\bmod p^2$ determine $n\bmod p^{e-2}$.

*Proof.* Over $S=\mathbb Z/p^e\mathbb Z$, the relative differentials in the node chart have generators $du,dv$ and relation $v\,du+u\,dv=0$. Their first Fitting ideal is $(u,v)$, so the relative singular locus has ring $S/(A)$ and length $\min(e,m)$. All parameters with valuation at least $e$ give $uv=0$ at this precision, which proves sharpness. [Singular loci of nodal families](https://stacks.math.columbia.edu/tag/0C58)

The simple lifts of $10$ on the golden and cyclotomic branches are $9057$ and $8512$ modulo $p^2$. Outside these discs in $10+p\mathbb Z_p$, all three factors of $P(n)$ have valuation one. For either representative $a$, substitute $n=a+p^2t$ and divide the resulting polynomial by $p^4$. The constant term is integral since $v_p(P(a))\ge4$. The linear term is integral since $v_p(P'(a))\ge2$. The quadratic term vanishes modulo $p$ because $P\bmod p$ has a root of multiplicity at least four at $10$. Each term of degree at least three already carries an extra factor of $p$ after division. Direct modular evaluation gives

$$
\frac{P(9057+p^2t)}{p^4}\equiv51+54t,\qquad
\frac{P(8512+p^2t)}{p^4}\equiv87+55t\pmod p .
$$

The slopes are units. On either disc the rescaled polynomial is a bijective isometry of $\mathbb Z_p$, by simple-root lifting and its unit divided difference. This proves the two-preimage claim and gives the unique labeled inverse for $t\bmod p^{e-4}$. Substituting $n=a+p^2t$ gives the asserted precision. The bit distinguishes the two discs because only the first makes $f(n)\equiv0\bmod p^2$. $\square$

At full precision the two input branches give the same parameter and the same curve. The congruence tower recovers the depth of the node, and a marked branch read resolves the ambiguity in the input.

## 5. The Quadratic Linearization Trichotomy

### 5.1 The Polarization Map

**Lemma 5.1 (Universal Polarization Jacobian).** Let $R$ be a commutative ring with involution $\sigma$, let $r\ge1$, and let $B$ on $R^r$ be Hermitian, with the convention that it is $\sigma$-linear in its first argument and linear in its second. This includes symmetric bilinear forms when $\sigma=\mathrm{id}$. Write $Q(u)=B(u,u)$ and define

$$
T_\iota(u,v)=(a,b)=(u+\iota v,u-\iota v),\qquad \epsilon=-\iota\sigma(\iota).
$$

1. The identity

   $$B(a,b)=Q(u)+\epsilon Q(v)+\sigma(\iota)B(v,u)-\iota B(u,v)$$

   holds over $R$. The last two terms cancel for symmetric $B$ and trivial $\sigma$. For Hermitian $B$, their sum has the form $\sigma(z)-z$ and vanishes after an additive trace $\tau$ with $\tau\circ\sigma=\tau$, in particular for a phase evaluated through that trace.
2. The scalar block $\left(\matrix{1&\iota\cr 1&-\iota}\right)$ has determinant $-2\iota$. On $R^r\times R^r$ the determinant is $(-2\iota)^r$, and the map is invertible if and only if $(2\iota)=R$.
3. This map polarizes an ordinary pair of quadratic phases or norms when one can choose $\iota$ with $(2\iota)=R$ and $\iota\sigma(\iota)=-1$. For a conjugate pair one can take $\iota=1$ and $\epsilon=-1$, with invertibility controlled by $(2)$, because conjugation reverses the phase on the second copy. A displaced difference with offset $\delta$ instead gives

   $$B_ \delta(x)=Q(x+\delta)-Q(x)-Q(\delta)=B(x,\delta)+\sigma(B(x,\delta)).$$

   For a scalar square and trivial $\sigma$, this is multiplication by $2\delta$ and its image ideal is $(2\delta)$. For a general form, the recovery condition depends on the pairing with the chosen offsets.

*Proof.* Expanding $B(u+\iota v,u-\iota v)$ gives the first identity. For the second, subtracting and adding the output coordinates yields $a-b=2\iota v$ and $a+b=2u$. A bijection forces multiplication by $2\iota$ to be surjective on each coordinate, hence $2\iota$ is a unit. Conversely a unit $2\iota$ gives the inverse $u=(a+b)/2$ and $v=(a-b)/(2\iota)$. Substituting $\epsilon=\pm1$ and expanding $Q(x+\delta)$ proves the remaining identities. $\square$

**Theorem 5.2 (Quadratic Linearization Trichotomy).** The polarization of quadratic phases and norms has the following regimes.

- **I. Odd characteristic with $\zeta_4$.** Let $R_q=\mathbb Z_q[X]/(X^n+1)$ with $q$ odd and $n=2^\ell\ge2$, and put $\zeta_4=X^{n/2}$; the same assertions apply over an odd finite field containing a square root $\zeta_4$ of $-1$. The map $T_{\zeta_4}$ polarizes ordinary copies. For $c\in R_q^\times$ the *scalar quadratic-phase family* is the family $|\psi_j\rangle=|R_q|^{-1/2}\sum_{y\in R_q}\chi(jcy^2)|y\rangle$, $j\in R_q$, with equal priors, the ring analogue of the top-digit return family of Proposition 3.7, and $P_r(R_q)$ is the optimal probability of identifying $j$ from $r$ copies. When $R_q\cong\prod_{s=1}^m\mathbb F_Q$,

  $$P_ 1(R_ q)=\left[\frac{(1+(Q-1)/\sqrt2)^2}{Q^2}\right]^m,\qquad P_ {2r}(R_ q)= \left[\frac{\bigl(\sqrt{1+(Q-1)Q^{-r}}+(Q-1)\sqrt{1-Q^{-r}}\bigr)^2}{Q^2}\right]^m.$$

  For a symmetric matrix $S$ of size $r$, the flat phase state $|\Psi_S\rangle=|R_q|^{-r/2}\sum_u\chi(u^{\mathsf T}Su)|u\rangle$ has uniform single-copy Fourier probabilities when $S$ is invertible. Two ordinary copies give the exact graph state

  $$(I\otimes\mathcal F_ {R_ q^r}^\dagger)\\,T_ {\zeta_ 4}|\Psi_ S\rangle^{\otimes2} =|R_ q|^{-r/2}\sum_ {a\in R_ q^r}|a\rangle|Sa\rangle .$$

  Measurements determine $S$, including its kernel, once the sampled inputs span $R_q^r$.
- **II. Formally real rings and Hermitian forms.** With trivial involution, $\iota^2=-1$ has no solution in $\mathbb R$ or $\mathcal O_N=\mathbb Z[\zeta_{4N}+\zeta_{4N}^{-1}]$. Conjugate pairs give the Wigner amplitude for continuous chirps and an exact graph state for finite Hermitian Gram phases when $2$ is a unit and the trace pairing is perfect. Displaced differences give shearing interferometry over $\mathbb R$, signed recovery over $\mathbb Z_p$ under the hypotheses in Section 5.3, and two-offset quadrature for a quadratic extension.
- **III. Dyadic and real-amplitude boundaries.** Over $R_{2^e}=\mathbb Z_{2^e}[X]/(X^n+1)$ with $e\ge2$ and $n=2^\ell\ge2$, the kernel of $T_{\zeta_4}$ is

  $$\ker T_ {\zeta_ 4}=\\{(-\zeta_ 4 v,v):v\in 2^{e-1}R_ {2^e}\\}$$

  on one coordinate, with order $2^n$. Even when the circuit exists over an odd modulus, a nonuniform real-amplitude row or a sparse labelled row has positive conditional Fourier entropy, as quantified by Theorem 5.3.

*Proof of the regime split.* In Regime I, $(2\zeta_4)=R_q$ and $\zeta_4^2=-1$, so Lemma 5.1 gives the ordinary-copy transformation. In Regime II, formal reality obstructs the required square root for the symmetric ordinary-copy transformation. With $\iota=1$ the Jacobian is a unit whenever $2$ is a unit, and the sign is appropriate for a conjugate copy. Over the real subfield tower the displaced pairing supplies the two components directly, as shown in Section 5.3. In Regime III, $\zeta_4$ remains a unit but $(2\zeta_4)=(2)\subsetneq R_{2^e}$. The two output coordinates vanish if and only if $u=-\zeta_4 v$ and $2v=0$. Since $R_{2^e}$ is free of rank $n$ over $\mathbb Z_{2^e}$, there are $2^n$ such values of $v$. The entropy statement is Theorem 5.3. $\square$

The failure in Regime III is the non-invertibility of $2$, not the absence of $\zeta_4$, which is a unit of $R_{2^e}$. This is the same prime that Theorem 2.2 singles out for finite-order symmetries.

**Remark (Phase-doubling and dyadic toggling).** A quadratic refinement with phases in $\mathbb Z/(2d)\mathbb Z$ can retain the bit lost when a doubled value is reduced modulo an even $d$. The map $T_{\zeta_4}$ on the original labels still has the kernel in Theorem 5.2. For an explicit lift of the record, choose representatives of the two inputs and form $a,b=u\pm\zeta_4v$ modulo $2d$. Then $a+b$ and $a-b$ belong to the even subgroup, where halving is well defined into $\mathbb Z/d\mathbb Z$. This recovers $u$ and $\zeta_4v$ modulo $d$. The same calculation applies coefficientwise in the free cyclotomic module. [Even-dimensional phase conventions](https://arxiv.org/abs/1712.08628)

At $d=109^e$ the Chinese remainder theorem splits $\mathbb Z/(2d)\mathbb Z$ as $\mathbb Z/2\mathbb Z\times\mathbb Z/d\mathbb Z$. A doubled phase label $Q(u)$ gives the binary factor $(-1)^{Q(u)\bmod2}$ and the odd factor $\exp(2\pi i\, (2^{-1}Q(u)\bmod d)/d)$. For a nonsingular binary quadratic form the Arf invariant governs the sign of its Gauss sum. The displayed bit is the quadratic value on one input. For the varying modulus $d_t=W_t(109)$, $W_{-1}=0$, $W_0=1$ and $W_{t+1}=109W_t-W_{t-1}$ give the repeating parity row $1,1,0$. Thus the obstruction to halving occurs exactly at $t\equiv2\pmod3$. The usual even-modulus quadratic phase can require the doubled denominator, as $x\mapsto\exp(2\pi i x^2/(2d_t))$ already shows at $x=1$. [Exact parity, phase, and lifted-record checks](verification/phase_doubling_check.py)

### 5.2 Odd-Modulus Recovery

For the cyclotomic ring, use $\chi(z)=\exp(2\pi i\\,\operatorname{Tr}_ {R_ q/\mathbb Z_ q}(z)/q)$. The trace pairing is perfect because $X^n+1$ is separable modulo each prime dividing the odd modulus $q$. For the field case use a nontrivial additive character. With $G=R_ q^r$ and $M=|G|$, the convention is $\mathcal F_ G|y\rangle=M^{-1/2}\sum_ {b\in G}\chi(y^{\mathsf T}b)|b\rangle$, so the measured transform $\mathcal F_ G^\dagger$ uses the conjugate character. Over each field factor of size $Q$, the product $ab$ takes the value zero on $2Q-1$ pairs and every nonzero value on $Q-1$ pairs. The weight of $|\psi_ 0\rangle$ on the character $j\mapsto\chi(jz)$ is the probability that $cy^2=z$ for uniform $y$. The counts in Corollary 3.9 hold over any odd finite field with $\epsilon$ the quadratic character of $-1$, which is $1$ here because $\zeta_ 4\in\mathbb F_ Q$, so Corollary 3.9 with $p$ replaced by $Q$ gives each factor. Theorem 3.8 applied to the additive group of $R_ q$, whose characters are products over the factors, multiplies the optimal probabilities across the $m$ factors. At large $Q$, $P_ 1(R_ q)=2^{-m}(1+O(Q^{-1}))^m$, while $P_ {2r}(R_ q)\to1$.

For single-copy Gram phases with invertible $S$, completing the square shifts $u$ by $\tfrac12 S^{-1}y$ and leaves a Fourier modulus independent of $y$, so every probability is $|R_q|^{-r}$. On two copies, Lemma 5.1 with $B(a,b)=a^{\mathsf T}Sb$ gives $u^{\mathsf T}Su+v^{\mathsf T}Sv=a^{\mathsf T}Sb$, so

$$
T_{\zeta_4}|\Psi_S\rangle^{\otimes2}
=|R_q|^{-r}\sum_{a,b}\chi(a^{\mathsf T}Sb)|a\rangle|b\rangle .
$$

In the inverse Fourier transform of the second register, character orthogonality leaves just the term $y=Sa$, proving the graph formula. If the graph is prepared afresh for each shot over $R_q=\prod_{\ell=1}^s\mathbb F_{Q_\ell}$, then $t\ge r$ shots determine an arbitrary symmetric $S$ with probability $\prod_{\ell=1}^s\prod_{j=0}^{r-1}(1-Q_\ell^{\\,j-t})$, the probability that $t$ uniform vectors span each factor (Salmond, Grant, Grivell and Chan 2016, Lemma 1). Each measured first coordinate is uniform in $R_q^r$, so in factor $\ell$ the $t$ inputs form the rows of a uniform $t\times r$ matrix; after $j$ independent columns, $Q_\ell^j$ of the $Q_\ell^t$ possible next columns fail to extend their span, and the CRT factors are independent. A spanning set fixes $S$ and hence its kernel. Conversely, if the inputs miss a span in one factor, choose a nonzero $w$ orthogonal to that span in that factor; the nonzero symmetric update $ww^{\mathsf T}$ annihilates every sampled input there, and setting it to zero in the other factors gives a second matrix with the same record. So reconstruction with certainty is conditional on spanning. Each graph shot uses two phase-state preparations.

At the example field $\mathbb F_{109}$ the scalar quadratic-phase family has $P_1=0.5038073449$, $P_2=0.9984301922$ and $P_4=1-1.9042\times10^{-7}$. Over $\mathbb F_7$, where $-1$ is a non-square, $u^2+v^2$ is still surjective and Corollary 3.9 gives $P_2=(1+12\sqrt2)^2/343=0.941519$ with $\epsilon_7=-1$. So near-deterministic discrimination and the existence of a linear factorization are separate properties. The evaluation of Theorem 5.2 at the ML-KEM, ML-DSA and Falcon-512 rings, where $P_2$ is $0.9999980183$, $0.9999947589$ and $0.9928773198$ against single-copy values of order $10^{-39}$, $10^{-78}$ and $10^{-155}$, and the full-state Gram replays, are in the cyclotomic companion.

### 5.3 Conjugate Pairs and Displaced Quadrature

For a finite Hermitian matrix $S=S^\dagger$, take $\iota=1$ and use a $\sigma$-invariant additive character $\chi$ with a perfect pairing $(y,b)\mapsto\chi(y^\dagger b)$. Lemma 5.1 sends the difference of the two quadratic phases to $\chi(a^\dagger Sb)=\chi((Sa)^\dagger b)$. The inverse Fourier transform again gives the graph state, now from $|\Psi_S\rangle\otimes|\Psi_S^\ast \rangle$. The conjugate partner is an additional preparation resource, because complex conjugation is antiunitary.

For the real Gaussian chirp $\psi_{A,B}(x)=g_\sigma(x)e^{i(Ax^2/2-Bx)/\hbar}$, with $g_\sigma$ a normalized centered Gaussian amplitude of position variance $\sigma^2$, two ordinary copies under the orthogonal rotation $u=(x+y)/\sqrt2$, $v=(x-y)/\sqrt2$ have a separable phase in $u$ and $v$. The Fourier measurement of $v$ has mean zero and variance $\hbar^2/(4\sigma^2)+A^2\sigma^2$, a record that loses the sign of $A$ and all of $B$. A conjugate second copy replaces the phase by $(Au-\sqrt2B)v/\hbar$. The partial Fourier transform is then the Wigner amplitude $\sqrt{\pi\hbar}\\,W_\psi(u/\sqrt2,p_v/\sqrt2)$, whose conditional momentum mean is $Au-\sqrt2B$ and variance is $\hbar^2/(4\sigma^2)$. For a generalized position input, the flat chirp of the kernel in Section 6.2, the conditional momentum has delta support on the affine line $p_v=Au-\sqrt2B$; normalized Gaussian preparations have the finite variance above. The displaced product $J_\delta(x)=\psi_{A,B}(x+\delta)\overline{\psi_{A,B}(x)}$ has spatial frequency peak at $A\delta/\hbar$ and phase $(A\delta^2/2-B\delta)/\hbar$ modulo $2\pi$. One calibrated offset leaves $B$ modulo $2\pi\hbar/|\delta|$, and two incommensurate offsets make the exact record injective on $(A,B)$. Alternatively, the means of $\widehat P\pm\kappa\widehat X$ are both $-B$ and their variance difference is $4A\kappa\sigma^2$.

**A conjugate-pair sign test.** For the even theta Fourier kernel of the completed zeta function, the same midpoint and difference change of variables expresses the diagonal of its Bézoutian as a weighted projection of the Wigner distribution. The spatial integral operator has one negative direction per distinct conjugate pair of nonreal zeros. This application distinguishes pointwise kernel positivity from positivity of the quadratic form tested by a conjugate pair. [Derivation and finite-section controls](../riemann-mirror.md#conjugate-pair-projection-and-the-negative-index)

For an even series $F(R)=C_0+C_2R^2+C_4R^4+\cdots$ with integral coefficients, $C_2$ a unit and $p$ odd, set $R=p^e u$ and $\delta=p^s b$ with $e,s\ge1$ and $b$ a unit. Its displaced difference $B_\delta(R)=F(R+\delta)-F(R)-F(\delta)+F(0)$ satisfies

$$
p^{-e-s} B_\delta(p^e u)=2C_2bu+p^{2\min(e,s)}E(u).
$$

Each mixed monomial beyond the quadratic term has at least two additional factors of $R$ or $\delta$, so $E$ is a convergent integral power series on $\mathbb Z_p$ whose difference quotient is integral. The normalized difference therefore preserves every $p$-adic distance because $2C_2b$ is a unit, and it is bijective on each finite quotient and hence on $\mathbb Z_p$.

**Remark (Discrete-time DSP realization).** At sampling rate $2\gamma$, a tone in the second Nyquist zone $\gamma<k<2\gamma$ folds to the positive-frequency bin $2\gamma-k$ with phase conjugation, the operation $u\mapsto u^{-1}$ on a unit phasor. The second-kind sequence $W_t(\gamma)$ has the two-pole transfer function $(1-\gamma z^{-1}+z^{-2})^{-1}$, with the Goertzel coefficient $\gamma=2\cos\omega$ in the oscillator regime. Its Cassini identity $W_t^2-W_{t-1}W_{t+1}=1$ holds in exact arithmetic, including integers for an integer coefficient. A fixed-point realization has additional rounding and overflow dynamics. The quadratic part of $B_\delta(R)$ extracts $2C_2R\delta$, the same reference cross term as balanced homodyne, where the difference of the two reference outputs is $4C_2R\delta$. In the displaced $p$-adic read, normalization by $p^{e+s}$ recovers the signed input through the unit linear term above. [Two-pole recurrence and balanced homodyne](signal-processing.md)

Theorem 4.3(6) is the analogue inside the group. There $F(R)=\operatorname{tr}\gamma^{hR}$ is even in $R$, the trace is the quadratic form $-\det$ on the layer, at valuation $2s_n$, and the displaced difference is its polarization against the first-return layer $A$, at valuation $s_n+k$. The unsigned trace loses the sign of the return and the displaced difference restores it, as here.

For the maximal real quadratic subfield step, let $E_ N$ and $E_ {N/2}$ be the fraction fields of $\mathcal O_ N$ and $\mathcal O_ {N/2}$, and let $\tau$ be the relative involution. For nonzero $\delta$ and $\tau(\theta_ 1)=-\theta_ 1$, $\theta_ 1^2=2+\theta_ 2$, the displaced norm map is $\operatorname{Tr}_ {E_ N/E_ {N/2}}(x\tau(\delta))$. Its integral kernel is $\mathcal O_ N\cap \delta E_ {N/2}\theta_ 1$. Writing $x\tau(\delta)=a+\theta_ 1 b$ over $E_ {N/2}$, the offsets $\delta,\theta_ 1 \delta$ give $2a$ and $-2(2+\theta_ 2)b$ and so determine $x$. In the relative cyclotomic field step $K_ \ell/K_ {\ell-1}$ the same calculation uses the trace-zero element $X$ in place of $\theta_ 1$.

### 5.4 The Conditional Entropy Boundary

**Theorem 5.3 (Sharp Entropy Characterization of the Linearization Boundary).** Let $R_q$ be a finite commutative ring of odd characteristic $q$ with $\zeta_4^2=-1$. Set $G=(R_q^r,+)$, $M=|G|$, and $J u=\zeta_4 u$. The Fourier transform uses the additive characters of $G$, indexed by $y\in G$ when the Fourier pairing is perfect. For a normalized pure state $|\Psi\rangle=\sum_{u\in G}\Psi(u)|u\rangle$, let $(\mathsf A,\mathsf Y)$ be the measurement outcomes after $(I\otimes\mathcal F^\dagger)T_{\zeta_4}$ acts on two ordinary copies. For $\Pr(\mathsf A=a)\gt 0$ put

$$
c_a(b)=
\frac{\Psi\\!\left(\tfrac{a+b}{2}\right)\Psi\\!\left(\tfrac{a-b}{2\zeta_4}\right)}
     {\sqrt{\Pr(\mathsf A=a)}}.
$$

1. **Zero-entropy criterion.** The conditional Shannon entropy $H_1(\mathsf Y\mid\mathsf A)$ is zero if and only if every active row is a Fourier character up to a constant phase and normalization:

   $$c_ a(b)=M^{-1/2}e^{i\phi_ a}\chi_ {y_ a}(b).$$

   This holds if and only if $|\Psi(u)|=M^{-1/2}$ for all $u$, and up to a constant phase the phase function is

   $$f(u)=\lambda(u)\\,\beta(u,u/2),\qquad \beta(Jg,Jg')=\beta(g,g')^{-1}\quad(g,g'\in G),$$

   where $\lambda$ is an additive character and $\beta$ is a symmetric bicharacter, meaning it is an additive character in each argument. For cyclotomic $R_q$, the phases are quadratic polynomials modulo $q$ in $\mathbb Z_q$ coordinates, with polarization satisfying the displayed compatibility. In particular, the phases $\chi(u^{\mathsf T}Su)$ of Theorem 5.2 and their products with any additive character meet the criterion.
2. **Quantitative amplitude and label bounds.** With entropies in bits, every active row satisfies

   $$H_ 1(\mathsf Y\mid\mathsf A=a)\ge H_ 2(\mathsf Y\mid\mathsf A=a)\ge H_ \infty(\mathsf Y\mid\mathsf A=a) \ge \log_ 2 M-2\log_ 2\\|c_ a\\|_ 1.$$

   If each copy carries an orthogonal label, write $w_a(t_1,t_2)$ for the conditional probability of the two labels and $c_{a,t_1,t_2}$ for the normalized row in that label pair. Tracing out the labels gives

   $$H_ 1(\mathsf Y\mid\mathsf A=a)\ge \sum_ {t_ 1,t_ 2}w_ a(t_ 1,t_ 2)\log_ 2 \left(\frac{M}{|\operatorname{supp}(c_ {a,t_ 1,t_ 2})|}\right),$$

   where the sum ranges over label pairs of positive weight. In particular, any positively weighted sparse row forces positive entropy. The exact zero-entropy condition for labelled states is that all active rows for each $a$ Fourier-transform to the same point mass.

*Proof.* The average $H_1(\mathsf Y\mid\mathsf A)$ vanishes if and only if each active conditional distribution is a point mass. Inverting the unitary Fourier transform gives the character criterion. A single active row of constant nonzero modulus already forces full support of $\Psi$, because $b\mapsto(a+b)/2$ runs over $G$. Write $\ell(u)=\ln|\Psi(u)|$. Holding $a=u+Jv$ fixed while $b$ changes by $2g$ takes $(u,v)$ to $(u+g,v+Jg)$. Constant row modulus gives

$$
\ell(u+g)-\ell(u)+\ell(v+Jg)-\ell(v)=0
\qquad(u,v,g\in G).
$$

For fixed $g$, the first difference is independent of $u$. Summing over $u$ makes it zero. Thus the modulus is constant, and normalization gives $M^{-1/2}$.

For the phase, normalize $f(0)=1$ and write $\partial_g f(u)=f(u+g)/f(u)$. The character criterion makes each second multiplicative difference in $b$ equal to $1$. In $(u,v)$ coordinates this says

$$
\partial_g\partial_{g'} f(u)\\,\partial_{Jg}\partial_{Jg'}f(v)=1
\qquad(u,v,g,g'\in G).
$$

Since $u$ and $v$ are independent, the first factor is independent of $u$ and defines $\beta(g,g')$, and the identity gives the compatibility condition. The difference operators commute, and the identity $\partial_{g+g''} f(u)=\partial_g f(u+g'')\partial_{g''} f(u)$ makes $\beta$ multiplicative in both arguments. The function $u\mapsto\beta(u,u/2)$ has second difference $\beta(g,g')$. Dividing $f$ by it gives a function with trivial second differences and value $1$ at zero, hence the character $\lambda$. Conversely, the compatibility makes every row's second differences trivial, and dividing a row by its value at zero makes it an additive character. In coordinates for the cyclotomic ring, a bicharacter has the form $e^{2\pi i g^{\mathsf T}Bg'/q}$ for a symmetric $\mathbb Z_q$-matrix $B$, so the phase has an ordinary quadratic exponent. For $R_q$-bilinear Gram polarizations, compatibility follows from $J^2=-I$. A general quadratic exponent can fail this condition: over $\mathbb F_5\times\mathbb F_5$ with $\zeta_4=(2,-2)$, the cross term $u_1u_2$ is preserved by $J$, so its polarization is preserved instead of inverted.

For the quantitative bound, each Fourier probability is at most $M^{-1}\\|c_ a\\|_ 1^2$ by the triangle inequality in the Fourier sum. This bounds the min-entropy, and Rényi monotonicity gives the other inequalities. For the collision entropy, write $p_ a(y)=|\widehat c_ a(y)|^2$ and $C_ a(d)=\sum_ bc_ a(b+d)\overline{c_ a(b)}$; the unitary Fourier transform of $C_ a$ is $\sqrt M\\,p_ a$, so $\sum_ yp_ a(y)^2=M^{-1}\sum_ d|C_ a(d)|^2$ by Plancherel. By Cauchy–Schwarz a normalized row $c$ has $\\|c\\|_ 1^2\le|\operatorname{supp}(c)|$, and $\\|c\\|_ 1^2\lt M$ whenever its modulus is nonuniform on $G$. Tracing out orthogonal labels mixes the normalized row distributions with posterior weights $w_ t=w_ a(t_ 1,t_ 2)$, where $t$ ranges over label pairs. With $S_ t=|\operatorname{supp}(c_ {a,t})|$, Shannon concavity and the bound on the largest probability in a mixture give

$$
\begin{aligned}
H_1(p_a)&\ge\sum_tw_tH_1(|\widehat c_{a,t}|^2)
\ge\sum_tw_t\bigl(\log_2M-2\log_2\\|c_{a,t}\\|_1\bigr)
\ge\sum_tw_t\log_2(M/S_t),\\
H_\infty(p_a)&\ge-\log_2\\!\left(M^{-1}\sum_tw_t\\|c_{a,t}\\|_1^2\right).
\end{aligned}
$$

A mixture is a point mass if and only if each positive-weight component is that same point mass. $\square$

For nonnegative unlabelled amplitudes, the only zero-entropy input is the uniform state. For a norm-labelled model, the lower bound applies whenever an active label restricts the row support. The theorem concerns the specified invertible two-copy Fourier measurement at an odd modulus. A real-amplitude state given at dyadic precision falls under Regime III instead, and applying this measurement to it requires an explicit conversion to the odd-modulus phase model, which this paper does not supply. The comparison with the class state of Anthropic's first lattice paper, where this question arises, is in the cyclotomic companion.

**Remark 5.4 (Graph mass and nonlinear deterministic outcomes).** Let $w_a=\Pr(\mathsf A=a)$ and $p_a(y)=\Pr(\mathsf Y=y\mid\mathsf A=a)$. For a proposed linear map $S$ the outcome lies on its graph with probability

$$
P_{\mathrm{graph}}(S)=\sum_a w_ap_a(Sa)\le\sum_a w_a\max_yp_a(y),
$$

where the upper bound allows a separate predicted value in every row. The graph mass is one if and only if every active row is concentrated at $Sa$. Zero conditional entropy alone does not force a linear graph: for a general joint state whose rows are supported at $y=a^2$ with $a$ uniform in $\mathbb F_5$, the entropy is zero, but a line $a\mapsto sa$ meets the parabola only at $a=0$ and $a=s$, so the best linear graph has mass $2/5$. For two identical copies in Theorem 5.3 the structure is tighter. With $u=(a+b)/2$ and $v=-J(a-b)/2$, the zero-entropy phase $f(u)=\lambda(u)\beta(u,u/2)$ gives the row phase

$$
f(u)f(v)=\lambda\bigl((I-J)a/2\bigr)\\,\lambda\bigl((I+J)b/2\bigr)\\,\beta(a,b/2),
$$

so the Fourier label is an affine additive function of $a$. Over $\mathbb F_5$ with $J=2$, multiplying a Gram phase by $\chi(u)$ shifts the graph to $y=Sa+4$. The additive part need not be linear over the coefficient ring: in $\mathbb F_{25}$ with $J=2$ and $\chi$ the trace character to $\mathbb F_5$, the phase $f(u)=\chi(u^6)$ gives $y=a^5$, since the trace pairing makes Frobenius self-adjoint and the row phase is $\chi(a^5b)$. That graph is linear over $\mathbb F_5$ and not over $\mathbb F_{25}$. The homogeneous $R_q$-linear Gram graph of Theorem 5.2 has zero intercept and an $R_q$-linear label map, and once the graph law is known the spanning probability of Section 5.2 gives the chance that sampled inputs determine it.

## 6. The Golden Map at Real and Finite Places

### 6.1 The Golden Return Orbit

Let $\varphi=(1+\sqrt5)/2$ and $C=\left(\matrix{2&1\cr 1&1}\right)$. In the basis $(\varphi,1)$, $C$ is multiplication by $\varphi^2$ on $\mathbb Z[\varphi]$. It has trace $3$ and $\Delta=5$, so by Theorem 3.5 it is split at $p$ when $p\equiv\pm1\pmod5$, non-split when $p\equiv\pm2\pmod5$, and null at $p=5$. For each odd $p$ put $h_ p=\operatorname{ord}_ p(C)$ and $k_ p=v_ p(C^{h_ p}-I)$. The upper-right entry of $C$ is $1$, so Theorem 3.3 applies at every odd prime from the position state. Since $C^n=\left(\matrix{F_ {2n+1}&F_ {2n}\cr F_ {2n}&F_ {2n-1}}\right)$ in Fibonacci numbers, $p^{k_ p}A_ {12}=F_ {2h_ p}$, and $A_ {12}$ is a unit by Theorem 3.3(1), so $k_ p=v_ p(F_ {2h_ p})$. At primes that are not Wall–Sun–Sun primes $k_ p=1$ (Wall 1960; Sun and Sun 1992), and at a Wall–Sun–Sun prime, if one exists, the law shifts by $k_ p-1$ digits instead of failing. If $p\ne5$ and a root of $X^2-X-1$ is a primitive root modulo $p$, then $h_ p=(p-1)/2$, which is even if and only if $p\equiv1\pmod4$.

At $p=109$ the eigenvalues of $C$ are $12$ and $100=12^{-1}$ modulo $109$. Direct modular powering gives $12^{27}\equiv-1$ and $12^{18}\equiv45$, so the order is $54$. Also $(C^{54}-I)/109$ reduces modulo $109$ to $A=\left(\matrix{13&26\cr 26&96}\right)$. So $h_{109}=54$ and $k_{109}=1$, giving period $54\cdot109^{e-1}$ at precision $109^e$. The half-period satisfies $C^{27\cdot109^{e-1}}\equiv-I\pmod{109^e}$, whose Weil lift is spatial parity up to phase (Theorem 3.6). At $109^2$ the golden matrix has $108$ hidden eigenvalue pairs of multiplicity two, so $216$ hidden two-dimensional sectors (Theorem 4.6). The leading trace digit of $C^{54}$ is $82=-\det A$, with Legendre symbol $\left(\frac5{109}\right)=1$ (Theorem 4.3(3)). Beyond the tower, the two golden reductions of the binary icosahedral group generate $\mathrm{SL}_2(\mathbb Z/109^e\mathbb Z)$ at every $e\ge1$ (proof note, Theorem 5.9). Why 109 is the running example, and which other primes have the same data shape, is the subject of [109 and the confluence primes](109-and-the-confluence-primes.md).

### 6.2 Real Metaplectic Flow and Mellin Diagonalization

Set $s_0=2\ln\varphi$ and write

$$
C^t=\cosh(s_0t)I+\frac{\sinh(s_0t)}{\sqrt5}(2C-3I)
=\begin{pmatrix}a_t&b_t\\\\c_t&d_t\end{pmatrix},\qquad
b_t=\frac{2}{\sqrt5}\sinh(s_0t).
$$

In canonical eigencoordinates the lift is the squeeze $S_t=e^{-is_0t\widehat D/\hbar}$ with $\widehat D=(\widehat X\widehat P+\widehat P\widehat X)/2$. In the Heisenberg convention $S_t^\dagger\widehat X S_t=e^{s_0t}\widehat X$ and $S_t^\dagger\widehat P S_t=e^{-s_0t}\widehat P$. On either half-axis the Mellin transform and its inverse are

$$
\mathcal Mf(s)=\int_0^\infty f(x)x^s\\,\frac{dx}{x},\qquad
f(x)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\mathcal Mf(s)x^{-s}\\,ds
$$

on a line of convergence and under Fourier inversion, for example for smooth compactly supported inputs. Restricted to $s=1/2+i\omega$ the transform is unitary with spectral measure $d\omega/(2\pi)$ and diagonalizes $(S_t\psi)(x)=e^{-s_0t/2}\psi(e^{-s_0t}x)$ with multiplier $e^{i\omega s_0t}$. Log-stride sampling $x_j=x_0\varphi^{2gj}$ aliases Mellin frequencies separated by $\pi/(g\ln\varphi)$. A second comb shifted in $\ln x$ distinguishes a specified pair of aliases when it gives them different phases.

Conjugating back to position coordinates gives the Fresnel branch of the linear canonical transform for $t\ne0$,

$$
(U(t)\psi)(x)=
\frac{e^{-i\pi\operatorname{sgn}(b_t)/4}}{\sqrt{2\pi\hbar|b_t|}}
\int_{\mathbb R}
e^{i(d_t x^2-2xy+a_t y^2)/(2\hbar b_t)}\psi(y)\\,dy ,
$$

and $U(0)=I$. The formal position kernel for an input $\delta_{x_0}$ is the chirp of Section 5.3 with $A=d_t/b_t$ and $B=x_0/b_t$. Its flat squared modulus is a kernel intensity for a generalized state; for normalized localized inputs the envelope can carry position information. The finite Weil operator $U_C$ and this kernel quantize the same canonical map in their respective models.

**Remark 6.1 (Golden sampling kernel).** For the real golden sampling kernel $K_{ij}=\rho^{|t_i-t_j|}$ with $\rho=\varphi^{-1}$ and gaps $t_i-t_{i-1}\ge g\gt 0$, the adjacent-difference inverse and geometric row-sum bounds give

$$
\frac{1-r_\ast}{1+r_\ast}\le\lambda_{\min}(K)\le\lambda_{\max}(K)\le
\frac{1+r_\ast}{1-r_\ast},\qquad r_\ast =\rho^g .
$$

Here the row sums of both $K$ and the absolute tridiagonal inverse are bounded by $(1+r_ \ast)/(1-r_ \ast)$. For positive integer gaps this gives $\kappa_ 2(K)\le\varphi^6$. [Theorem 3.4 of the golden sampling note](golden-sampling-and-recovery.md) proves and sharpens this bound, showing that the uniform schedule is extremal. Golden-transform conditioning

### 6.3 Phase-Aligned Continuum Limit

Fix $\hbar\gt 0$. For odd $N$ use the finite Fourier transform $\mathcal F_N$ with kernel $N^{-1/2}e^{-2\pi imj/N}$ and the modular lens

$$
(\widehat L_N)_{jj}=e^{2\pi i(2^{-1}\bmod N)j^2/N}.
$$

Then $U_N=\mathcal F_N^\dagger\widehat L_N^{-1}\mathcal F_N\widehat L_N$ implements $C$ in the convention of Section 3. Set

$$
\Delta_N=\sqrt{2\pi\hbar/N},\qquad
q_j=\Delta_N(j-N/2),\quad p_m=\Delta_N(m-N/2),\qquad
L_N=N\Delta_N .
$$

The spacing decreases while the centered box grows, with $\hbar$ fixed. Let $I_N$ embed a vector as its cellwise constant amplitude divided by $\sqrt{\Delta_N}$ on the cells centered at $q_j$ and as zero outside them; its adjoint takes the scaled cell averages. Put $A_N=\operatorname{diag}((-1)^j)$ and $(F_{c,N})_{mj}=N^{-1/2}e^{-ip_mq_j/\hbar}$, and write $M_N(u)$ for multiplication by the sampled chirp $e^{iuq_j^2/(2\hbar)}$ or $e^{iup_m^2/(2\hbar)}$ in the relevant coordinate.

**Theorem 6.2 (Continuum convergence and finite revivals).** With $\widetilde U_N=A_NU_NA_N$, the following hold.

1. For each fixed integer $t$, $I_N\widetilde U_N^tI_N^\dagger$ converges strongly to $U(t)$ as odd $N$ tends to infinity. On a fixed Schwartz input the aligned sampled evolution has error $O_{f,t,M}(N^{-M})$ for every $M$, and the reconstructed $L^2$ error is $O_{f,t}(N^{-1/2})$.
2. There is a continuous unitary interpolation $W_N(s)$ through all the integer steps for which $I_NW_N(s)I_N^\dagger f\to U(s)f$ uniformly on compact real-time intervals for every $f\in L^2(\mathbb R)$.
3. Let $\lambda=\varphi^2$ and take the centered minimum-uncertainty Gaussian with position and momentum variances $\hbar/2$. Define $t_ \ast (N)=\ln N/(2\ln\lambda)$. For each $0\lt \eta\lt 1$, the sampled error at integer times $0\le t\le(1-\eta)t_ \ast (N)$ is bounded by a polynomial in $N$ times $e^{-cN^\eta}$ for some $c\gt 0$, and the reconstructed error is $O(N^{-\eta/2})$ over this window. For $t\ge(1+\eta)t_ \ast (N)$ the continuum state's position mass inside the box tends to zero as $N\to\infty$. Along $N=p^e$ the exact finite revival time is $h_ pp^{\max(0,e-k_ p)}$, while $U(t)$ has no nonzero projective period.

*Proof.* Expanding the centered phase gives $F_{c,N}=e^{-i\pi N/2}A_N\mathcal F_NA_N$. Since $2^{-1}\equiv(N+1)/2\pmod N$ and $(-1)^{j^2}=(-1)^j$, expanding the centered square also gives $\widehat L_N=e^{-i\pi N/4}M_N(1)$. The scalar phases cancel in the four factors, giving the exact equality

$$
\widetilde U_N=F_{c,N}^\dagger M_N(-1)F_{c,N}M_N(1).
$$

The real-line product of these same four operators, with the $\hbar$-normalized Fourier transform $\mathcal F_\hbar$, implements $C$, and its integral kernel is the Fresnel kernel of Section 6.2 at $t=1$. For example, multiplying the two Fourier kernels with the intervening momentum chirp gives the free-propagation kernel $e^{-i\pi/4}(2\pi\hbar)^{-1/2}e^{i(x-y)^2/(2\hbar)}$, and the position chirp supplies the extra $e^{iy^2/(2\hbar)}$.

For a Schwartz function let $(S_ Nf)_ j=\sqrt{\Delta_ N}f(q_ j)$. Each chirp commutes with sampling in its own coordinate. For a Fourier factor, extend the finite sum to the whole half-integer lattice and apply Poisson summation. The difference between the extended quadrature and $\mathcal F_ \hbar f(p_ m)$ is a sum of translated Fourier values at $p_ m+\ell L_ N$, $\ell\ne0$, with factors $(-1)^\ell$. On the retained grid $|p_ m+\ell L_ N|\ge(|\ell|-1/2)L_ N$, and the omitted position samples satisfy the corresponding Schwartz tail bound. These two bounds, with arbitrarily many powers of decay and the factor $\sqrt{\Delta_ N}$, give

$$
\\|F_{c,N}S_Nf-S_N\mathcal F_\hbar f\\|_{\ell^2}=O_{f,M}(N^{-M}).
$$

The adjoint Fourier step obeys the same estimate by the corresponding Poisson calculation. Chirps and Fourier transforms preserve the Schwartz class, and telescoping the finitely many unitary factors proves the fixed-step sampled estimate, including negative steps. On a fixed Schwartz input, replacing center samples by cell averages and reconstructing the continuum output each cost $O(\Delta_N)$ by the first-derivative bound and the Schwartz tail. Since $I_NWI_N^\dagger$ is a contraction for each finite unitary $W$, density gives the strong limit for all $L^2$ inputs. Each reconstructed finite operator has a nontrivial kernel, so its operator-norm distance from $U(t)$ is at least one, and the convergence is strong but not in norm.

For a fractional part $r\in[0,1]$ put

$$
b=b_r,\qquad x=\frac{\sqrt5\tanh(s_0r/2)-1}{2},
\qquad z=\frac{\sqrt5\tanh(s_0r/2)+1}{2}.
$$

The product of a lower shear of coefficient $x$, an upper shear of coefficient $b$ and a lower shear of coefficient $z$ equals $C^r$; for $r\gt 0$ this follows from $x=(d_r-1)/b$ and $z=(a_r-1)/b$, with continuity at zero. Its finite implementation is

$$
V_N(r)=M_N(x)F_{c,N}^\dagger M_N(-b)F_{c,N}M_N(z),
$$

with endpoints $V_N(0)=I$ and $V_N(1)=\widetilde U_N$. For $s=k+r$ with $k=\lfloor s\rfloor$ put $W_N(s)=\widetilde U_N^kV_N(r)$. The corresponding real product is the metaplectic path from the identity. Uniformly bounded chirp strengths give uniform Schwartz seminorm bounds for the intermediate states when $s$ ranges over a compact interval, so the Poisson and cell estimates are uniform there, and the density argument applies again. The interpolation need only pass through the integer steps; its limiting composition law follows from convergence and the continuum group law.

For the Gaussian, the covariance at step $t$ is $(\hbar/2)C^t(C^t)^{\mathsf T}$. Intermediate Fourier and chirp factors transform it by fixed canonical matrices. In every such frame the two marginal widths and their reciprocals are bounded by constants times $\lambda^t$, and the position width at integer step $t$ is bounded below by a positive constant times $\lambda^t$. Gaussian tails bound both the position truncation and the translated Fourier terms by polynomial factors times $e^{-cN/\lambda^{2t}}$, and telescoping over $O(\ln N)$ factors gives the sampled bound before $(1-\eta)t_ \ast$. For reconstruction, the position derivative norm is bounded by a constant times $\lambda^t$ through the momentum variance, giving cell error $O(\Delta_ N\lambda^t)=O(N^{-\eta/2})$ in this window. Beyond $(1+\eta)t_ \ast$ the ratio of box width to continuum position width is $O(N^{-\eta/2})$, so the mass inside the box vanishes, and the outside mass alone forces the error of any reconstruction supported in the box to have limit inferior at least one. The finite revival follows from Corollary 3.4 and the scalar lift of the identity. A nonzero $t$ changes the unstable eigenvalue to $\lambda^t\ne1$, so covariance excludes a scalar real-line propagator. $\square$

The window $t_ \ast (N)=\ln N/(2\ln\lambda)$ is the Ehrenfest time $|\ln\hbar_ {\mathrm{eff}}|/(2\gamma)$ with $\hbar_ {\mathrm{eff}}\propto1/N$ and Lyapunov exponent $\gamma=\ln\lambda=s_ 0$, the time at which Bonechi and De Bièvre find coherent states begin to equidistribute under quantized hyperbolic toral automorphisms. At $N=109^e$ the window has order $e$, $t_ \ast =e\ln109/(4\ln\varphi)$, while the exact finite revival time is $54\cdot109^{e-1}$. Both statements concern the same golden map and describe different time scales for the indicated preparation. The script `continuum_limit_check.py` checks the exact factorization, the covariance, the Gaussian error at integer and fractional times for $N$ from $51$ to $1601$, and the loss of agreement beyond $t_ \ast$. It also runs three controls at the same preparation. Without the carrier $A_ N$ the one-step error at $N=109$ is $1.414\approx\sqrt2$, and on the uncentered grid it is $1.068$, against $1.2\times10^{-8}$ when aligned, so the alignment is what produces convergence. The one-step errors at $N=101,107,109,113$ are $4.3\times10^{-8}$, $1.7\times10^{-8}$, $1.2\times10^{-8}$ and $6.4\times10^{-9}$, so nothing depends on $N=109$. After $h_ {109}=54$ steps the finite state at $N=109$ returns to the start up to phase (distance $1.7\times10^{-13}$), while the continuum overlap at the same time is $\operatorname{sech}(54\ln\varphi^2)=5.4\times10^{-23}$.

### 6.4 Golden Theta Unfolding

Let $K=\mathbb Q(\sqrt5)$, with $\bar\alpha$ the other embedding of $\alpha\in K$, and define

$$
\Theta(r,u)=\sum_{\alpha\in\mathcal O_K}
e^{-\pi r(e^u\alpha^2+e^{-u}\bar\alpha^2)},\qquad r\gt 0.
$$

Multiplication by $\varphi$ permutes the lattice and makes $\Theta$ periodic in $u$ with period $s_0$. The Minkowski bound $\sqrt5/2\lt 2$ gives class number one. The unit group is generated by $\varphi$ and $-1$: no unit has first embedding strictly between $1$ and $\varphi$, since its integral trace would lie strictly between $2$ and $\sqrt5$ for norm $1$ or strictly between $0$ and $1$ for norm $-1$, and dividing any positive unit by a suitable power of $\varphi$ reduces it to this interval or its left endpoint. Choose a generator for each nonzero ideal and unfold its full unit orbit over the $u$-axis; the ideal sum is absolutely convergent for $\operatorname{Re}s\gt 1$. The two signs of each generator cancel the factor of two from the logarithmic Jacobian for $(re^u,re^{-u})$. The two resulting gamma integrals give

$$
\int_0^\infty r^s\frac{dr}{r}\int_0^{s_0}\bigl(\Theta(r,u)-1\bigr)\\,du
=\pi^{-s}\Gamma(s/2)^2\zeta_{\mathbb Q(\sqrt5)}(s)
\qquad(\operatorname{Re}s\gt 1).
$$

**Remark 6.3 (Archimedean and $p$-adic readings).** The same matrix $C$ has the following two place-by-place readings.

| Place | State space and transform | Dynamics of $C$ | Observable structure |
|---|---|---|---|
| **Archimedean** $(\mathbb R)$ | $L^2(\mathbb R_+)$ in Mellin coordinates and the theta series of $\mathcal O_K=\mathbb Z[\varphi]$ | Hyperbolic stretching with exponent $s_0=2\ln\varphi$, giving a chaotic automorphism on the torus | Continuous Fresnel chirp and a theta average unfolding to $\pi^{-s}\Gamma(s/2)^2\zeta_{\mathbb Q(\sqrt5)}(s)$ |
| **Non-Archimedean** $(\mathbb Q_p,\ p\text{ odd})$ | Finite Weil representation on $\mathbb C^{p^e}$ | Graded congruence tower with exact refocusing after $h_p p^{\max(0,e-k_p)}$ steps | The ultrametric of Corollary 3.4, the half-period identity of Theorem 3.6 and the tower of Theorem 4.1 |

At a finite place the logarithm of the state-space dimension is $\ln(p^e)=e\ln p=-\ln|p^e|_p$. Each additional resolved congruence digit contributes one $\ln p$ to the corresponding fidelity distance. Over $\mathbb R$, $s_0$ sets the logarithmic stretching per step and the period of the squared-embedding theta profile. These are place-specific readings of the same unit action.

The angular integral keeps the zeroth Fourier coefficient in $u$. A cosine-weighted measurement accesses a nonconstant angular coefficient, because exchanging the embeddings sends $\Theta(r,u)$ to $\Theta(r,-u)$, so the theta profile is even in $u$. The finite return orbit comes from reducing multiplication by the squared unit $\varphi^2$ on the integral coefficient lattice.

## 7. Literature

A literature check on 2026-11-30 read the sources marked in the table and the references. "Known" means a source states the result or an equivalent one; "known in substance" means the same mathematics in a different setting; "partial" means the ingredients are known and the paper adds the stated part; "not found" means not found in what was read.

| Result | Status | Source | What this paper adds |
|---|---|---|---|
| Theorem 2.2 | known | Minkowski 1887; Serre 2007, Lemma 1 | none |
| Theorem 2.3 | known | uniform pro $p$ congruence subgroups (Dixon, du Sautoy, Mann and Segal 1999, Theorems 4.5 and 5.2, Lemma 4.10); for split and non-split elements of $\mathrm{SL}_ 2(\mathbb Z)$, Chandra 2026, Lemma 4.3; for the golden matrix, Wall 1960 | one statement for every element, including the null type and $p=2$ |
| Proposition 2.5 | known in substance | the $p$-th power map on unit filtrations at and above the critical level $e/(p-1)$ (Fesenko and Vostokov 2002, Ch. I, (5.7)) | the matrix form for determinant-one layers |
| Lemma 3.1 | known | Weil 1964; Hannay and Berry 1980; Kurlberg and Rudnick 2000 | none |
| Lemma 3.2 (position law) | known | the stabilizer-overlap formula (Gross 2006, Theorem 6 and Lemma 9; Kueng and Gross 2015, Lemma 2); the upper bound of Kim and Koirala 2023, Proposition 8; Hannay and Berry 1980, §2(iii), give the row spacing and squared moduli for their quantizable torus maps | none |
| Composite moduli paragraph of Section 3.1 | known in substance | the position law (Lemma 3.2) for odd $N$; $\gcd(F_n\bmod N,N)$ is the Lucas-sequence $p+1$ method (Williams 1982) | the identification of the support of the Weil position distribution with the gcd of the upper-right entry |
| Theorem 3.3, Corollary 3.4 | **not found** | the refocusing statement is known in substance: the quantum period equals the classical one for odd $N$ (Hannay and Berry 1980, as used by Koirala 2026; Faure, Nonnenmacher and De Bièvre 2003, Lemma 4) | the fidelity law for every infinite-order element, the criterion and adapted initial state, the ultrametric, and the level $e=k+2$ at which positions and fidelities decouple |
| Theorem 3.5 | known | conjugacy classes of $\mathrm{SL}_2(\mathbb F_p)$ (Dornhoff 1971, Theorem 38.1) | none |
| Theorem 3.6 | partial | parity realizes $-I$ (Mezzadri 2002) and commutes with the Weil representation over finite rings (Cliff, McNeilly and Szechtman 2000, §3); $W(0,0)$ conservation is Clifford covariance (Gross 2006); for Fibonacci numbers the half-period structure is Vinson 1963 | $U_\gamma^{N_e/2}=c\\,\Pi$ for every element with even $h$ at every level |
| Proposition 3.7 | partial | the explicit Weil formulas over $\mathbb Z/p^k$ (Kurlberg and Rudnick 2000, (4.6)–(4.8)) | the eigenvalue ratios for a general element |
| Theorem 3.8 | known | the square-root measurement for geometrically uniform states (Ban, Kurokawa, Momose and Hirota 1997; Eldar and Forney 2001) | none |
| Corollary 3.9 | not found | the counts of $x^2+y^2$ are classical (Ireland and Rosen 1990) | the closed forms |
| Lemma 4.2 | known | Lucas and Dickson identities (Lidl, Mullen and Turnwald 1993) | none |
| Theorem 4.3 | not found | part 1 is the expansion of $\det(I+p^mX)$, and the trace is the conjugation quotient | the level formula, the trace test, the level shift of Chebyshev maps, and the signed polarization |
| Proposition 4.4 | known over finite fields; partial over $\mathbb Z/p^e$ | the modulus of the Weil character (Howe 1973, as stated in Thomas 2008, Theorem 1A and Remark 1.2) | the ring $\mathbb Z/p^e$ and the level formula |
| Theorem 4.6 | partial for part 1; not found otherwise | reversing symmetry groups of cat maps (Baake 1999) | Hensel lifting of reversors modulo $p^e$, the null-type criterion, the hidden two-dimensional sectors and their count |
| Propositions 4.7, 4.8 | not found | desymmetrization by Hecke operators (Kurlberg and Rudnick 2000) and parity sectors (Lakshminarayan and Balazs 1993) are related | the digit entanglement and its non-invariance |
| Theorem 4.9 | part 2 known; the rest not found | a point of valuation $t$ lies on $p^t$ lines (Albouy 2009, (26)); the redundancy of line families over $\mathbb Z_d$ (Shalaby and Vourdas 2012); the finite-field mutually unbiased bases are a tight frame (Wootters and Fields 1989) | the frame spectrum, the optimal $\kappa=p^{(e-1)/2}$, and the orbit counts |
| Lemma 5.1 | partial | combining copies to cancel a quadratic term (Decker, Høyer, Ivanyos and Santha 2014) | the Hermitian version and the invertibility criterion $(2\iota)=R$ |
| Theorem 5.2, Regime I | known in substance | Allcock, Doriguello, Ivanyos and Santha 2024, Theorem 41, and 2025, Theorem 41 and Corollary 44 (a matrix $R$ with $R^{\mathsf T}R=-I$ conjugates stabilizer states; one copy suffices when $-1$ is a square); Bell sampling (Montanaro 2017; Gross, Nezami and Walter 2021); in characteristic two, Rötteler 2009 | the cyclotomic-ring form with $\zeta_4=X^{n/2}$, the coherent graph-state identity, and the closed forms |
| Theorem 5.2, Regime II | known | the Wigner function (Wigner 1932); lateral shearing interferometry (Bates 1947) | the $p$-adic displaced difference and the maximal real quadrature |
| Theorem 5.2, Regime III | not found | consistent with the known even-dimension obstruction, which Gross, Nezami and Walter and Allcock et al. handle with phases modulo $2d$ | the explicit kernel |
| Spanning probability in Section 5.2 | known | Salmond, Grant, Grivell and Chan 2016, Lemma 1 | none |
| Theorem 5.3 | partial | the zero-entropy class consists of full-support stabilizer states (Gross 2006, Lemma 18), whose characteristic distribution is uniform on a Lagrangian (Allcock et al. 2024, Theorem 40) | the converse for this circuit, the compatibility condition with $\zeta_4$, and the entropy bounds |
| Section 6.1 period law | known | Wall 1960; Chandra 2026, Remark 4.7 | none |
| Section 6.2 | known | the linear canonical transform (Collins 1970; Moshinsky and Quesne 1971) and the Mellin transform | the golden parameters |
| Remark 6.1 | known for uniform gaps; partial otherwise | Kac, Murdock and Szegő 1953, §3.1(b), (3.3)–(3.9), with (1.11) | irregular gaps |
| Theorem 6.2 | known in substance | finite approximations of Weyl systems on the grid of spacing $\sqrt{2\pi\hbar/N}$ converge to the Schrödinger representation (Digernes, Varadarajan and Varadhan 1994); the window $t_ \ast$ is the Ehrenfest time at which coherent states begin to equidistribute under quantized hyperbolic toral automorphisms (Bonechi and De Bièvre 2000), and wave-packet and observable propagation stay accurate up to Ehrenfest times (Hagedorn and Joye 2000; Bouzouina and Robert 2002) | the golden statement with the phase alignment $A_ N$, the strongly convergent interpolation, the Gaussian window bounds, and the comparison with the exact finite revival |
| Section 6.4 | known | Hecke 1917, restated in Yamamoto 2008, (1.0.2) | none |

The congruence filtration of Section 2 therefore rests on Minkowski's theorem, the uniformity of congruence subgroups, and the behaviour of $p$-th powers on unit filtrations of local fields. The quantized cat map and its finite Weil representation go back to Hannay and Berry and were studied at prime powers by Kurlberg and Rudnick, Kelmer, and Olofsson, where the questions are equidistribution and sup norms of Hecke eigenfunctions rather than return-time fidelities. Section 5 is an instance of the copy-combining technique of Decker, Høyer, Ivanyos and Santha and of Allcock, Doriguello, Ivanyos and Santha. The NIST moduli 3329, 8380417 and 12289 are all $1$ modulo $4$, so a scalar square root of $-1$ already exists there and their Corollary 44 applies directly; the ring form with $\zeta_4=X^{n/2}$ matters when $q\equiv3\pmod4$ and $n\ge2$. Section 6 is classical analysis evaluated at the golden unit, and Theorem 6.2 sits inside the finite-approximation and Ehrenfest-time literature. For Theorem 6.2 the check read only the abstracts and secondary descriptions of Digernes, Varadarajan and Varadhan 1994, Bonechi and De Bièvre 2000, Hagedorn and Joye 2000, and Bouzouina and Robert 2002, so a closer statement of the golden case may exist.

The verdict "not found" for Theorem 3.3 is conditional. The check could not read Hannay and Berry 1980, Knabe 1990, Keating 1991, Percival and Vivaldi 1987, Cliff, McNeilly and Szechtman 2000, Keating and Mezzadri 2000, or Olofsson 2009, which treats Hecke eigenfunctions modulo prime powers and is the most likely place for prior statements about prime-power return structure. Theorem 3.3 follows in a few lines from Lemma 3.2 and Lemma 2.1, so it may be folklore.

## Appendix A. Concordance with the Proof Note and the Earlier Draft

The long-form proof note states the golden case first and the general results in its §6, so its numbering differs. The earlier draft of this paper is commit `c2b9822`.

| This paper | Proof note | Earlier draft | Verification |
|---|---|---|---|
| Lemma 2.1 | Lemma 6.1 | §2 | `symmetry_survival_check.py` |
| Theorem 2.2 | Theorem 6.2 | §2 | `symmetry_survival_check.py` |
| Theorem 2.3 | Theorem 6.3 (Corollary 2.4 for $C$) | §2 | `symmetry_survival_check.py` |
| Corollary 2.4 | Corollary 6.6 | §2 | |
| Proposition 2.5 | not in the note | §2 | cyclotomic companion |
| Lemma 3.1 | Theorem 6.4(i), Lemma 1.3 | §3.1 | `symmetry_survival_check.py` |
| Position law (Lemma 3.2) | Lemma 3.1 | §3.1 | `golden_clock_fidelity_check.py` |
| §3 composite-moduli paragraph | not in the note; it comes from §3.5 of the Gaussian research draft (`gaussian-and-golden-observer-geometry109.md`) | not present | `composite_position_check.py` |
| Theorem 3.3 | Theorem 6.4, Corollary 6.5 (Theorem 3.2 for $C$) | §3.2 | `symmetry_survival_check.py` |
| Corollary 3.4 | Corollary 3.3 (decoupling); the ultrametric is not in the note | Corollary 3.7 | `golden_clock_fidelity_check.py`, `symmetry_survival_check.py`; Lean `ultrametric_log_fidelity` in `cyclotomic/lean/` |
| Theorem 3.5 | Theorem 6.8 | not present | `symmetry_survival_check.py` |
| Theorem 3.6 | Theorem 6.7 | not present | `symmetry_survival_check.py` |
| Proposition 3.7 | Lemma 4.1, Proposition 4.2, Theorem 4.3 (golden case) | §3.3 | `golden_clock_fidelity_check.py` |
| Theorem 3.8 | Theorem 4.5 | §3.3 | `golden_clock_fidelity_check.py` |
| Corollary 3.9 | Corollary 4.6 | Corollary 3.11 | `golden_clock_fidelity_check.py` |
| Theorem 4.1 | Theorem 6.9 | not present | `symmetry_survival_check.py`, `tower_extensions_check.py` |
| Lemma 4.2 | Lemma 6.10 | not present | `tower_extensions_check.py` |
| Theorem 4.3 | Theorem 6.11 | not present | `tower_extensions_check.py` |
| Proposition 4.4 | Proposition 6.12 | not present | `tower_extensions_check.py` |
| Lemma 4.5 | Lemma 6.13 | not present | `tower_extensions_check.py` |
| Theorem 4.6 | Theorem 6.14 | not present | `tower_extensions_check.py` |
| Proposition 4.7 | Proposition 6.15 | not present | `tower_extensions_check.py` |
| Proposition 4.8 | Proposition 6.16 | not present | `tower_extensions_check.py` |
| Theorem 4.9 | Theorem 6.17 | not present | `tower_extensions_check.py` |
| Lemma 5.1 | not in the note | Lemma 4.1 | cyclotomic companion |
| Theorem 5.2 | not in the note | Theorem 4.2 | cyclotomic companion |
| Theorem 5.3 | not in the note | Theorem 4.4 | cyclotomic companion |
| Remark 5.4 | not in the note | not present | |
| §6.1 generation statement | Theorem 5.9 | §5.1 | `golden_clock_fidelity_check.py` |
| Remark 6.1 | not in the note (quantum-information note, golden-transform conditioning) | §3.3 | |
| §6.2 | not in the note | §5.2 | |
| Theorem 6.2 | not in the note | not present | `continuum_limit_check.py` |
| §6.4 | not in the note | §5.3 | |
| Remark 6.3 | not in the note | Remark 5.2 | |

The `standalone-papers` branch carries a shorter version of this paper, numbered consecutively since commit `34491a4`. Its Propositions 2.1 and 2.2 are Theorems 2.2 and 2.3 here; its Lemma 3.1, Theorem 3.2 and Corollary 3.3 are Lemma 3.2, Theorem 3.3 and Corollary 3.4; its Proposition 3.4 states Theorems 3.5 and 3.6 together; its Proposition 3.5 is the cyclic case of Theorem 3.8; its Corollary 3.6 is Corollary 3.9; its Lemma 4.1 and Theorems 4.2 and 4.4 are Lemma 5.1 and Theorems 5.2 and 5.3; its Proposition 4.3 is the spanning probability of Section 5.2; its Remark 4.5 is Remark 5.4; its Theorem 5.1, the continuum limit, is Theorem 6.2; and its Remark 5.2 is Remark 6.3. It has a short prior-work subsection and a reference list drawn from Section 7, and it does not contain the tower theorem of Section 4, Proposition 2.5, Remark 6.1 or the literature table.

## Appendix B. Verification

The scripts in [verification/](verification/) check Sections 2–4, 6.1 and 6.3 numerically and in exact arithmetic. They need only `numpy` and `sympy` and are run from `verification/`; `tower_extensions_check.py` imports `symmetry_survival_check.py`. The runtimes are from one sequential run on 2026-11-30 on an Apple M3 Pro laptop with Python 3.10.14, numpy 2.1.1 and sympy 1.14.0, and every script reported that all checks passed.

| Script | What it checks | Runtime |
|---|---|---|
| [symmetry_survival_check.py](verification/symmetry_survival_check.py) | Theorem 2.2 on automorphism groups of definite lattices; Theorem 2.3 on integer matrices; Corollary 2.4 for the golden form; Lemma 3.1 covariance; Theorem 3.3 against dense covariant unitaries for split, null and non-split elements, including the cases $A_{12}\equiv0$ and their adapted initial state; Theorems 3.5 and 3.6, with $U^{N_e/2}=c\\,\Pi$ and the conserved $W(0,0)$; Theorem 4.1(1) | 59.3 s |
| [golden_clock_fidelity_check.py](verification/golden_clock_fidelity_check.py) | the position law; Corollary 3.4 at $109$ and $109^2$; the eigenvalues $12,100$, order $54$ and layer matrix $A$ of $C$ at 109 (Section 6.1); Proposition 3.7, Theorem 3.8 and Corollary 3.9 at 109; the generation statement of Section 6.1 and its analogues at 29, 41, 61, 89, 101 | 40.6 s |
| [tower_extensions_check.py](verification/tower_extensions_check.py) | Lemma 4.2, Theorem 4.3 (including the polarization of part 6), Proposition 4.4, Lemma 4.5, Theorem 4.6 (two-dimensional sectors and the multiplicity $(p-1)p^{k-1}/h$ on dense operators), Propositions 4.7 and 4.8 (Schmidt spectra at $109^2$), and Theorem 4.9 (frame spectra and orbit counts) | 34.6 s |
| [continuum_limit_check.py](verification/continuum_limit_check.py) | Theorem 6.2: the exact factorization $\widetilde U_ N=F_ {c,N}^\dagger M_ N(-1)F_ {c,N}M_ N(1)$, Weyl covariance of $U_ N$, $V_ N(0)=I$ and $V_ N(1)=\widetilde U_ N$, and the Gaussian error against the Fresnel kernel with no fitted phase, at integer times $1\text{–}5$ and fractional times $0.5,1.5,2.25$ for odd $N$ from $51$ to $1601$; the error falls below $10^{-11}$ at $N=1601$ for $t\le2$ and stays above $0.5$ at $t=5\gt t_ \ast$; controls: no carrier or uncentered grid (error $\gt 1$), grids $N=101,107,109,113$, and the exact return after $54$ steps at $N=109$ against the continuum overlap $5.4\times10^{-23}$ | 2.4 s |
| [composite_position_check.py](verification/composite_position_check.py) | the composite-moduli paragraph of Section 3.1: Weyl covariance and the position law on dense Weil operators for odd composite $N$ from 9 to 45 (random words), the full position law for powers of the golden Weil operator at $N=15,21,33,35,39$ (so that the proper divisors $3,5,7,11,13$ occur as $\gcd(b,N))$, the overlap formula $\gcd(N,b_ {t-s})/N$ for the golden matrix at $N$ from 15 to 63, and the arithmetic at $N=109\cdot653$ | under 1 s |
| [golden_sampling_check.py](verification/golden_sampling_check.py) | the results of the [golden sampling note](golden-sampling-and-recovery.md), including its bound for the sampling kernel of Remark 6.1 (Theorem 3.4), in exact and double-precision arithmetic (41 checks); it imports the solver [golden_bridge_solver.py](verification/golden_bridge_solver.py) | 30 s |
| [gaussian_shell_check.py](verification/gaussian_shell_check.py) | Section 8 of the [109 note](109-and-the-confluence-primes.md): Gaussian shells by brute force, the rank formulas for sampling along one and two lines, the Jacobi-sum identities and the point counts, at $p=5,13,29,109$ | under 1 s |

In addition, [confluence_clock_data.py](verification/confluence_clock_data.py), the script of the confluence note, checks the golden trace data quoted in Sections 4.1 and 6.1 ($\operatorname{tr}C^{55}\equiv7088\pmod{109^2}$ and the leading trace digit $82$ of $C^{54}$) and the data $h_p$, $k_p$ and the parity of $h_p$ at the first confluence primes, in 0.4 s.

Section 5 and Proposition 2.5 are checked by the experiments of the cyclotomic companion in [the upstream cyclotomic companion](https://github.com/JHollenb/linearization-boundary/tree/master/cyclotomic) (`run_all.py`, JSON output in `cyclotomic/receipts/`), and six of their algebraic components are formalized in [its Lean formalization](https://github.com/JHollenb/linearization-boundary/tree/master/cyclotomic/lean). Those files come from the `master` branch, with the manuscript and README taken from the `standalone-papers` branch (commit `71026e8`), whose versions are newer; the experiments were not re-run for this version. The numerical values quoted in Sections 3.4 and 5.2 ($P_1$, $P_2$, $P_4$ at 109 and $P_2$ at 7) are evaluations of the closed forms of Corollary 3.9.

The [signal-processing checks](verification/signal_processing_check.py) and [phase-doubling checks](verification/phase_doubling_check.py) use only the Python standard library. They replay the norm-one transform, the mixed-read precision, the time-varying and spectral counterexamples, and the parity and lifted dyadic record.

## References

- O. Albouy, "The isotropic lines of $\mathbb Z_d^2$", *J. Phys. A* 42 (2009) 072001, arXiv:0809.3220.
- J. Allcock, J. F. Doriguello, G. Ivanyos, M. Santha, "Beyond Bell sampling: stabilizer state learning and quantum pseudorandomness lower bounds on qudits", arXiv:2405.06357 (2024), Theorems 40–41.
- J. Allcock, J. F. Doriguello, G. Ivanyos, M. Santha, "Reconquering Bell sampling on qudits: stabilizer learning and testing, quantum pseudorandomness bounds, and more", arXiv:2510.06848 (2025), Theorem 41 and Corollary 44.
- Anthropic, formal-math repository, lattices paper 01, *Quasi-polynomial quantum algorithms*.
- M. Baake, "Reversing symmetry groups of cat maps", arXiv:math/9911061 (1999).
- M. Ban, K. Kurokawa, R. Momose, O. Hirota, "Optimum measurements for discrimination among symmetric quantum states and parameter estimation", *Int. J. Theor. Phys.* 36 (1997) 1269–1288.
- W. J. Bates, "A wavefront shearing interferometer", *Proc. Phys. Soc.* 59 (1947) 940–950.
- F. Bonechi, S. De Bièvre, "Exponential mixing and $|\ln\hbar|$ time scales in quantized hyperbolic maps on the torus", *Comm. Math. Phys.* 211 (2000) 659–686, arXiv:chao-dyn/9910014.
- A. Bouzouina, D. Robert, "Uniform semiclassical estimates for the propagation of quantum observables", *Duke Math. J.* 111 (2002) 223–252.
- A. Chandra, "Arithmetic landscape functions of a discrete cat map", 2026, Lemma 4.3 and Remark 4.7. [arXiv:2607.24857v2](https://arxiv.org/abs/2607.24857v2)
- G. Cliff, D. McNeilly, F. Szechtman, "Weil representations of symplectic groups over rings", *J. London Math. Soc.* (2) 62 (2000) 423–436.
- S. A. Collins, "Lens-system diffraction integral written in terms of matrix optics", *J. Opt. Soc. Am.* 60 (1970) 1168–1177.
- T. Decker, P. Høyer, G. Ivanyos, M. Santha, "Polynomial time quantum algorithms for certain bivariate hidden polynomial problems", *Quantum Inf. Comput.* 14 (2014) 790–806, arXiv:1305.1543.
- T. Digernes, V. S. Varadarajan, S. R. S. Varadhan, "Finite approximations to quantum systems", *Rev. Math. Phys.* 6 (1994) 621–648.
- J. D. Dixon, M. P. F. du Sautoy, A. Mann, D. Segal, *Analytic Pro* $p$ *Groups*, 2nd ed., Cambridge University Press, 1999.
- L. Dornhoff, *Group Representation Theory, Part A*, Marcel Dekker, 1971, Theorem 38.1.
- Y. C. Eldar, G. D. Forney, "On quantum detection and the square-root measurement", *IEEE Trans. Inf. Theory* 47 (2001) 858–872.
- F. Faure, S. Nonnenmacher, S. De Bièvre, "Scarred eigenstates for quantum cat maps of minimal periods", *Comm. Math. Phys.* 239 (2003) 449–492.
- I. B. Fesenko, S. V. Vostokov, *Local Fields and Their Extensions*, 2nd ed., American Mathematical Society, 2002, Ch. I, (5.7).
- D. Gross, "Hudson's theorem for finite-dimensional quantum systems", *J. Math. Phys.* 47 (2006) 122107, arXiv:quant-ph/0602001.
- D. Gross, S. Nezami, M. Walter, "Schur–Weyl duality for the Clifford group with applications: property testing, a robust Hudson theorem, and de Finetti representations", *Comm. Math. Phys.* 385 (2021) 1325–1393.
- G. A. Hagedorn, A. Joye, "Exponentially accurate semiclassical dynamics: propagation, localization, Ehrenfest times, scattering, and more general states", *Ann. Henri Poincaré* 1 (2000) 837–883, arXiv:math-ph/9911036.
- J. H. Hannay, M. V. Berry, "Quantization of linear maps on a torus — Fresnel diffraction by a periodic grating", *Physica D* 1 (1980) 267–290.
- E. Hecke, "Über die Kroneckersche Grenzformel für reelle quadratische Körper und die Klassenzahl relativ-Abelscher Körper", 1917, in *Mathematische Werke*, 198–207.
- R. Howe, "On the character of Weil's representation", *Trans. Amer. Math. Soc.* 177 (1973) 287–298.
- K. Ireland, M. Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Springer, 1990.
- M. Kac, W. L. Murdock, G. Szegő, "On the eigen-values of certain Hermitian forms", *J. Rational Mech. Anal.* 2 (1953) 767–800.
- J. P. Keating, "The cat maps: quantum mechanics and classical motion", *Nonlinearity* 4 (1991) 309–341.
- J. P. Keating, F. Mezzadri, "Pseudo-symmetries of Anosov maps and spectral statistics", *Nonlinearity* 13 (2000) 747–775.
- D. Kelmer, "On matrix elements for the quantized cat map modulo prime powers", *Ann. Henri Poincaré* 9 (2008) 1479–1501, arXiv:0802.3237.
- E. Kim, R. Koirala, "Bounds on eigenfunctions of quantum cat maps", *Phys. Scr.* 98 (2023) 115123, Proposition 8.
- S. Knabe, "On the quantisation of Arnold's cat", *J. Phys. A* 23 (1990) 2013–2025.
- R. Koirala, "Equidistribution of eigenfunctions of quantum cat maps", arXiv:2605.06569 (2026).
- R. Kueng, D. Gross, "Qubit stabilizer states are complex projective 3-designs", arXiv:1510.02767 (2015), Lemma 2.
- P. Kurlberg, Z. Rudnick, "Hecke theory and equidistribution for the quantization of linear maps of the torus", *Duke Math. J.* 103 (2000) 47–77.
- A. Lakshminarayan, N. L. Balazs, "On the quantum cat and sawtooth maps — return to generic behaviour", arXiv:chao-dyn/9307005 (1993).
- R. Lidl, G. L. Mullen, G. Turnwald, *Dickson Polynomials*, Longman, 1993.
- F. Mezzadri, "On the multiplicativity of quantum cat maps", arXiv:math-ph/0110028 (2002).
- H. Minkowski, "Zur Theorie der positiven quadratischen Formen", *J. reine angew. Math.* 101 (1887) 196–202.
- A. Montanaro, "Learning stabilizer states by Bell sampling", arXiv:1707.04012 (2017).
- M. Moshinsky, C. Quesne, "Linear canonical transformations and their unitary representations", *J. Math. Phys.* 12 (1971) 1772–1780.
- R. Olofsson, "Hecke eigenfunctions of quantized cat maps modulo prime powers", *Ann. Henri Poincaré* 10 (2009).
- I. Percival, F. Vivaldi, "Arithmetical properties of strongly chaotic motions", *Physica D* 25 (1987) 105–130.
- M. Rötteler, "Quantum algorithms to solve the hidden shift problem for quadratics and for functions of large Gowers norm", in *MFCS 2009*, LNCS 5734, 663–674.
- D. Salmond, A. Grant, I. Grivell, T. Chan, "On the rank of random matrices over finite fields", arXiv:1404.3250 (2014; v2 2016), Lemma 1.
- J.-P. Serre, *Abelian* $\ell$*-adic Representations and Elliptic Curves*, Benjamin, 1968, IV-23, Lemma 3.
- J.-P. Serre, "Bounds for the orders of the finite subgroups of $G(k)$", in *Group Representation Theory*, EPFL Press, 2007, 405–450, Lemma 1; arXiv:1011.0346.
- M. Shalaby, A. Vourdas, "Weak mutually unbiased bases", *J. Phys. A* 45 (2012) 052001.
- Z.-H. Sun, Z.-W. Sun, "Fibonacci numbers and Fermat's last theorem", *Acta Arith.* 60 (1992) 371–388.
- T. Thomas, "The character of the Weil representation", *J. London Math. Soc.* 77 (2008) 221–239, Theorem 1A and Remark 1.2.
- J. Vinson, "The relation of the period modulo $m$ to the rank of apparition of $m$ in the Fibonacci sequence", *Fibonacci Quart.* 1 (1963) 37–45.
- D. D. Wall, "Fibonacci series modulo $m$", *Amer. Math. Monthly* 67 (1960) 525–532.
- A. Weil, "Sur certains groupes d'opérateurs unitaires", *Acta Math.* 111 (1964) 143–211.
- E. P. Wigner, "On the quantum correction for thermodynamic equilibrium", *Phys. Rev.* 40 (1932) 749–759.
- H. C. Williams, "A $p+1$ method of factoring", *Math. Comp.* 39 (1982) 225–234, doi:10.1090/S0025-5718-1982-0658227-7.
- W. K. Wootters, B. D. Fields, "Optimal state-determination by mutually unbiased measurements", *Ann. Physics* 191 (1989) 363–381.
- S. Yamamoto, "Hecke's integral formula for relative quadratic extensions of algebraic number fields", *Nagoya Math. J.* 189 (2008) 139–154, arXiv:math/0602618.
