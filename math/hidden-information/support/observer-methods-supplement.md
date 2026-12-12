---
title: "Observer Methods and Verification Supplement"
type: technical-supplement
status: draft
date: 2026-11-28
tags: [observability, exact-recovery, verification, matroids]
---

# Observer Methods and Verification Supplement

This supplement preserves the longer derivations and finite specimens accompanying [A Mathematics of Hidden Information](../mathematics-of-hidden-information.md). The [ABJM recovery proofs](abjm-recovery-proofs.md) continue the spectral inversion in the compact contour models. The low-dimensional receiver manuscript ([source 1](#notebook-source-1)) gives the continuum channel tests.

## Finite algebraic and quantum-instrument specimens

### 6.1 CRT repair modulo 35

Take $X=\mathbb Z/35\mathbb Z$ with observers

$$
q_5(x)=x\bmod5,
\qquad
q_7(x)=x\bmod7.
$$

The first observer has a seven-element hidden subgroup. The second is
injective on that subgroup, and

$$
(q_5,q_7):\mathbb Z/35\mathbb Z
\xrightarrow{\sim}
\mathbb Z/5\mathbb Z\oplus\mathbb Z/7\mathbb Z.
$$

Thus $q_7$ has recovered capacity $\log_2 7$ bits relative to $q_5$, or length
one if composition length is used. This is the simplest parallel repair law.

### 6.2 A characteristic-five Taylor ladder

Let

$$
X=\mathbb F_5[t]/(t^5),
\qquad
q(f)=f\bmod t^2.
$$

Then $K_q=(t^2)$ has basis $t^2,t^3,t^4$. Let $c_j$ read the coefficient of
$t^j$ for $j=2,3,4$. The residual dimensions are

$$
3\longrightarrow2\longrightarrow1\longrightarrow0,
$$

and every visibility layer has dimension one. This is the exact filtered
ladder without any special prime-selection condition.

### 6.3 Phase repairs amplitude over $\mathbb F_{17}$

The element $\zeta=2\in\mathbb F_{17}$ has order eight. Consider the two
Fourier modes

$$
x_n=a\zeta^n+b\zeta^{5n}.
$$

On even samples, $\zeta^{5n}=\zeta^n$, so the observer sees only $a+b$. On odd
samples, $\zeta^{5n}=-\zeta^n$, so a phase-shifted consumer sees $a-b$.
Together they recover

$$
a=\frac{(a+b)+(a-b)}2,
\qquad
b=\frac{(a+b)-(a-b)}2.
$$

The original observer has a one-dimensional kernel and the shifted consumer
is an exact repair. This is the algebraic core of phase-sensitive recovery.

### 6.4 The extension that dimensions miss

Compare

$$
0\to C_2\to C_4\to C_2\to0
$$

with

$$
0\to C_2\to C_2\oplus C_2\to C_2\to0.
$$

Both have the same kernel and quotient. The second splits. The first does not:
each lift of the nonzero quotient element has order four, so no homomorphic
section exists. They are the two classes in
$\operatorname{Ext}^1(C_2,C_2)\cong C_2$. Atomic counts alone cannot
distinguish them.

### 6.5 Recovery is not left exact

Take the standard nonsplit sequence

$$
0\longrightarrow C_2\xrightarrow{i}C_4\xrightarrow{p}C_2
\longrightarrow0,
\qquad i(1)=2,\quad p(x)=x\bmod2,
$$

as both the carrier row and consumer-output row of a short exact sequence of
observer diagrams. Set every coarse observer $q$ to zero. On the middle
diagram let $c:C_4\to C_4$ be multiplication by two; the induced endpoint
consumers are both zero because $ci=0$ and $pc=0$.

Since $q=0$, the recovery functor is simply $R=\operatorname{im}c$. The three
recovery objects are therefore

$$
R'=0\longrightarrow R=C_2\longrightarrow R''=0,
$$

which is not exact in the middle. In Proposition 3.5,
$H''=I_K=C_2$ and $I_H=0$, so

$$
\mathfrak M_R\cong C_2,
\qquad
\mathfrak T_R=0.
$$

This is the smallest finite witness that Section 2 is doing real work: a
pointwise short exact sequence of diagrams need not remain exact after
recovery.

A complementary vector-space diagram realizes the terminal defect. Over
$\mathbb F_2$, use the carrier row

$$
0\longrightarrow\mathbb F_2
\xrightarrow{a\mapsto(a,0)}\mathbb F_2^2
\xrightarrow{(a,b)\mapsto b}\mathbb F_2\longrightarrow0.
$$

For the coarse-output row take the three explicit objects
$Y'=\mathbb F_2$, $Y=\mathbb F_2$, and $Y''=0$, arranged as

$$
0\longrightarrow Y'=\mathbb F_2\xrightarrow{1}
Y=\mathbb F_2\longrightarrow Y''=0\longrightarrow0,
$$

with $q'=0$, $q(a,b)=b$, and $q''=0$. For the consumer-output row take
$Z'=0$, $Z=\mathbb F_2$, and $Z''=\mathbb F_2$, arranged as

$$
0\longrightarrow Z'=0\longrightarrow Z=\mathbb F_2
\xrightarrow{1}Z''=\mathbb F_2\longrightarrow0,
$$

with $c'=0$, $c(a,b)=b$, and $c''=1$. Both squares commute. The recovery
sequence is

$$
R'=0\longrightarrow R=0\longrightarrow R''=\mathbb F_2,
$$

so $\mathfrak M_R=0$ and $\mathfrak T_R\cong\mathbb F_2$. The two examples
therefore witness the two defects independently.

### 6.6 Matroid rank and coefficient-precision observers

Caiolo, Ferroni, and Hoster asked whether the dual Chow polynomial of every
matroid is real-rooted [11]. Davis's counterexample [12] uses a rank-five
truncation of projective geometry over $\mathbb F_q$ with $q^4$ free points.
There are $m=q^{16}$ candidate blocks. Each is the projective point set of
a four-dimensional graph subspace together with one free point. The
blocks are rank-five flats before truncation and intersect pairwise in
rank at most three. Coalescing a subset of the blocks preserves every
independent set of size at most four. It removes precisely the original
five-element bases contained in a selected block. These are the intersection,
uniqueness, closure and independence properties proved in Davis's
[construction and matroid verification](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/caiolo-ferroni-hoster/PROOF.md#construction-and-matroid-verification).

Write $z\in\{0,1\}^m$ for the block selection and $b=\sigma(z)=\sum_j z_j$
for the number selected. The feasible states sit in the additive carrier
$X=\mathbb Z^m$. The target is a binary function on the feasible states
which records whether the dual Chow polynomial is real-rooted. An
observation determines the target exactly when the target is constant on
each observation fiber within the feasible states.

**Rank readout.** Let $r_z(A)$ be the rank of a set $A$ after selecting
$z$, and let $r_0$ be the original rank function. The capped rank
$\min(4,r_z(A))$ is independent of $z$ for every $A$. For a full rank
query, the centered response $r_0(A)-r_z(A)$ is either identically zero
or a single coordinate $z_j$.

Indeed, a set of original rank at most four keeps its rank. If $A$ has
original rank five, choose an original independent four-set $I\subseteq A$.
If the rank drops, then every element of $A$ outside the original closure
of $I$ extends $I$ to a basis that was removed. All these extensions must
belong to the same selected block, since at most one candidate contains
$I$. That block contains the original closure of $I$ because it was a
flat before truncation. Hence the rank drops exactly when $A$ is contained
in a selected block. Conversely, querying any original basis inside a
given candidate reads that candidate's bit. These centered rank responses
extend to linear consumers on $X$. This uses exactly the uniqueness of the
block containing an independent four-set and the closure calculation in the
cited construction; it does not assume a representation of the coalesced
matroid.

**The threshold.** Every selected block gives the same correction to the
rank-four flag counts. Let $A_{d,t}(S)$ count flags of ranks $S$ in the
product of the subspace lattice of $\mathbb F_q^d$ and a Boolean lattice
on $t$ free points. The baseline flag count is $A_{8,q^4}(S)$. For
$S=T\cup\{4\}$ with $T\subseteq\{1,2,3\}$, the per-block change is

$$
A_{4,1}(T)-A_{4,0}(T)-{4\brack 3}_q A_{3,1}(T).
$$

All lower flag counts are constant. Taking the flag $h$-transform and
using the gamma formula in [11, Theorem 4.9] gives

$$
H_b^*(x)=g_0(b)(1+x)^4+g_1(b)x(1+x)^2+g_2(b)x^2.
$$

The $g_i$ are affine in $b$ and the discriminant
$D_q(b)=g_1(b)^2-4g_0(b)g_2(b)$ is quadratic in $b$. The endpoint
$D_q(0)>0$ can be certified from the flag recurrence in [12].
For the degree bound, flags ending at rank four with geometric
dimension $i$ contribute degree at most
$i(8-i)+4(4-i)+i(i-1)/2\le22$ in $q$. Every lower flag extends to a
full rank-four flag, so every baseline flag polynomial has degree at
most 22 and $D_q(0)$ has degree at most 44. Its 45 initial forward
differences at $q=2$ are nonnegative, with a positive zeroth term.
Newton expansion in $\binom{q-2}{j}$ gives positivity for integer $q\ge2$.
The bundled verifier checks this finite certificate. The other endpoint
$D_q(m)<0$ for every prime power $q\ge17$ by [12]. The quadratic thus
has one sign change on the interval $[0,m]$.

Here $g_0>0$ is the absolute top Möbius invariant. The same forward
difference test with 23 values certifies $g_2(0)>0$. At full coalescence
$D_q(m)<0$ implies $g_2(m)>0$, and affine interpolation gives $g_2>0$
throughout the interval. Gamma positivity gives $g_1\ge0$.
Substituting $u=x/(1+x)^2$ reduces the real-root test to the discriminant
of $g_0+g_1u+g_2u^2$. Each negative real $u$ gives two negative real
values of $x$ and $H_b^*(-1)=g_2>0$. Thus the quartic is real-rooted
when $b<k_q$ and has no real roots when $b\ge k_q$, where $k_q$ is
the first integer with $D_q(k_q)<0$. At $q=109$ the exact check gives

$$
k_{109}=380139205461476571302800626463294.
$$

**Query complexity.** Suppose the algorithm knows the baseline and
candidate blocks and learns $z$ through rank or independence queries.
The rank-response calculation reduces the problem to deciding
$\sigma(z)\ge k_q$ in the classical bit-query model [13]. A deterministic
adversary can answer the first $k_q-1$ distinct bit queries with $1$ and
the next $m-k_q$ with $0$. Both decisions remain possible until the last
bit is read. Reading every bit by basis queries also suffices, so the
deterministic worst-case query count is exactly $m$.

For randomized error at most $\varepsilon<1/2$, fix a selection of
weight $k_q$. Each of its $k_q$ selected blocks can be removed to
change the answer. Couple the two runs for such a pair by using the same
random choices. They can give different answers only if the run queries
the changed bit. Correctness requires this with probability at least
$1-2\varepsilon$. Summing gives the expected query lower bound
$(1-2\varepsilon)k_q$ on the original selection. Starting at weight
$k_q-1$ and adding a block gives the other bound
$(1-2\varepsilon)(m-k_q+1)$. Hence the worst case is at least

$$
(1-2\varepsilon)\max\{k_q,m-k_q+1\}
\ge (1-2\varepsilon)(m+1)/2.
$$

Thus the worst-case expected query cost for any fixed
$\varepsilon<1/2$ has order $m$, without requiring an estimate of where the
threshold lies. At $q=109$ and
$\varepsilon=1/3$, the bound is $k_{109}/3\approx1.27\times10^{32}$.
The ground set has
$n=1+q+\cdots+q^7+q^4=\Theta(q^7)$ elements, so on this family the cost is
$\Theta(n^{16/7})$. This is a rank-only oracle bound. The coefficient readout
below supplies different input and is not an algorithmic speedup in that
oracle model.

**Modular readout and the residual kernel.** Write $H_b^*=H_0^*+bP_q$,
where $P_q$ is the per-block correction. The flag recurrence above gives
the per-block gamma differences

$$
\left(
-q^6,
-q^2(3q^4+5q^3+7q^2+5q+2),
-2q(q+1)^2(q^2+1)
\right).
$$

Now let $q\ge17$ be any odd prime. Every coefficient of $P_q$ is divisible by
$q$. Moreover the displayed gamma differences give

$$
[x^2]P_q/q\equiv-2(q+1)^2(q^2+1)\equiv-2\pmod q,
$$

which is a unit. The centered coefficient readout
$c_\ell(z)=\sigma(z)P_q\bmod q^\ell$ is therefore an additive observer, with

$$
\ker c_\ell=\sigma^{-1}\!\left(q^{\ell-1}\mathbb Z\right)
\qquad(\ell\ge1).
$$

At $\ell=17$, this readout recovers $b$ modulo $q^{16}$ by dividing the
centered $x^2$ coefficient by $q$ and multiplying by its unit inverse.
Within $0\le b\le q^{16}$, the only ambiguous count pair is $0$ and
$q^{16}$. The common residue fiber contains both target values and the
capped rank is constant there. A single full rank query distinguishes
the all-zero and all-one selections, giving an exact worst case of one
query with that side information. At $\ell=18$, the residue determines
$b$ throughout the feasible interval and the target requires zero rank
queries. The residual kernel of the modular observer still contains
$\ker\sigma$. The readout recovers the decision and assigns the same
output to every selection with a given count. The exponents 17 and 18 come
from the range size $m=q^{16}$, not from a special property of 109. The number
109 enters this subsection only through the explicit computed threshold
$k_{109}$ above.
Companion exposition ([source 2](#notebook-source-2))

### 6.7 Quantum instruments and the golden Fourier qubit

In finite-dimensional quantum mechanics a state is a positive trace-one
operator. A finite instrument is a family of completely positive,
trace-nonincreasing maps $\mathcal I_y$ whose sum is trace preserving [17]. It
defines the following observers on the real vector space of Hermitian input
operators.

$$
q(A)=\bigl(\operatorname{Tr}\mathcal I_y(A)\bigr)_y,
\qquad
\mathcal N(A)=\sum_y |y\rangle\langle y|\otimes\mathcal I_y(A).
$$

The first observer sees only the classical outcome probabilities. The second
keeps the classical label and the unnormalized conditional quantum state for
each outcome. Since $q$ factors through $\mathcal N$ by tracing each block,
$\ker\mathcal N\subseteq\ker q$. The subquotient $\ker q/\ker\mathcal N$
consists of the linear directions invisible to the record that remain
accessible in the retained output. These kernels are computed in real vector
spaces. Complete positivity and normalization select the physical instruments
and decoders. For incompatible observables, parallel outcome maps describe
separate settings on identically prepared states.

Exact recovery of an unknown quantum state requires a channel $\mathcal D$
with $\mathcal D\mathcal N\mathcal E=\operatorname{id}$ on the logical system,
where $\mathcal E$ is the encoding. Equivalently, the composite restores a
maximally entangled state of the logical system and a reference, since the
result on that state determines the composite channel. The usual exact
quantum-error-correction condition says that the complementary channel of
$\mathcal N\mathcal E$ is constant on logical density operators [18]. State
identification from a set of readouts and physical recovery of a logical
state therefore require separate tests.

#### Proposition 6.7 (equal outcome laws on the golden Fourier qubit)

In golden coordinates on $\mathbb C^{109}$, let $P_a|x\rangle=|ax\rangle$,
$V=-P_{11}$ and $U=V^2=P_{12}$. The spectral instrument of $U$ with
Lüders updates and the spectral instrument of $V$ reporting only the squared
eigenphase have identical classical outcome laws on every input. There is a
two-dimensional $U=-1$ code on which the former preserves every quantum
state and the latter completely dephases the logical $Z$ basis. One calibrated
Fourier readout distinguishes their outputs on a known input.

**Proof.** The golden root 11 generates $\mathbb F_{109}^{\times}$. Let
$\chi(11)=i$ define the quartic character and let $|\chi\rangle$ denote its
normalized amplitude vector, extended by zero at the field label zero. Its
conjugate gives an orthogonal vector $|\bar\chi\rangle$. The eigenvalues of $V$
on these vectors are $+i$ and $-i$, respectively, so $U$ is $-I$ on their span
$C$. If $Q_\nu$ are the spectral projectors of $V$, then the projectors of $U$
are $P_\lambda=\sum_{\nu^2=\lambda}Q_\nu$. The two unnormalized updates for an
outcome $\lambda$ are

$$
\mathcal I^{\rm L}_\lambda(A)=P_\lambda A P_\lambda,
\qquad
\mathcal I^{\rm V}_\lambda(A)=\sum_{\nu^2=\lambda}Q_\nu A Q_\nu.
$$

Both traces are $\operatorname{Tr}(P_\lambda A)$. On $C$ the only possible
label is $-1$. The first update acts as the identity. The second keeps the
two diagonal entries in the character basis and sets the off-diagonal entries
to zero. Thus on $\operatorname{Herm}(C)$, $\ker q$ has real dimension three.
The Lüders instrument retains all three directions, and the finer instrument
with the sign forgotten retains only the diagonal traceless direction.

The calibrated additive Fourier operator $F_{13}$ has kernel
$e^{2\pi i(13xy)/109}/\sqrt{109}$ in golden coordinates. The Gauss-sum
identity sends each nontrivial character to its conjugate times a unit
complex phase [19]. On $C$, $F_{13}^{2}=-I$, since parity acts on the quartic
character by $\chi(-1)=-1$. Hence $X_L=-iF_{13}|_C$ and $Z_L=-iV|_C$ are
anticommuting Hermitian involutions. Prepare a $+1$ eigenstate of $X_L$ and
read $X_L$ after either instrument. The probability of $+1$ is one after
the Lüders instrument and one half after the finer instrument, because the
dephased state is $I_C/2$. $\square$

The classical label identifies a code subspace, the instrument determines
which coherences survive, and the Fourier readout detects the difference.
Restoring entanglement with a reference gives the corresponding recovery
test. The 109 matrices and matched split-prime controls are finite checks in
the stated gate model. The companion applications give the monitored-circuit
record cost and a time-sampling bound for Floquet topology.
Fourier construction and evidence ([source 3](#notebook-source-3)) ·
Quantum and Floquet applications ([source 4](#notebook-source-4))

An ideal golden squeeze gives distinct joint states with identical local
density operators. At dimension $109^e$, each primitive cyclic Weyl line is
necessary for tomography within that measurement family, and the golden gate
sweeps them from exactly $8e-2$ starting directions.
What Base 109 Reveals About Quantum Coherence ([source 5](#notebook-source-5))

#### The golden-ratio transform and its inverse

Let $t_0<\cdots<t_{n-1}$ be integer sample positions, let $\varphi=(1+\sqrt5)/2$, and put $\rho=\varphi^{-1}$. The ratio is between two contributions from the **same** unit pulse, one step apart in the direction away from its center. That pulse contributes $1,\rho,\rho^2,\ldots$ at distances $0,1,2,\ldots$. The measured amplitudes are sums of these contributions. The forward transform is

$$
y_i=\sum_{j=0}^{n-1}\rho^{|t_i-t_j|}x_j,
\qquad K_{ij}=\rho^{|t_i-t_j|}.
$$

**Theorem (Golden-transform inversion and kernel).** Let $R$ be a commutative ring with identity, $\rho\in R$, and $t_0<\cdots<t_{n-1}$ be integer sample positions. For $i\ge1$ set $r_i=\rho^{t_i-t_{i-1}}$ and $d_i=1-r_i^2$. Define $D$ by $(Dy)_0=y_0$ and $(Dy)_i=y_i-r_i y_{i-1}$. Then

$$
DKD^{\mathsf T}=\Lambda=\operatorname{diag}(1,d_1,\ldots,d_{n-1}),
\qquad
\ker K=D^{\mathsf T}\bigl(\{0\}\oplus\textstyle\bigoplus_{i=1}^{n-1}
  \operatorname{Ann}_R(d_i)\bigr),
$$

where $\operatorname{Ann}_R(d)=\{a\in R:da=0\}$. In particular, $K$ is invertible exactly when every $d_i$ is a unit. In that case the inverse is $K^{-1}=D^{\mathsf T}\Lambda^{-1}D$.

**Proof.** For $j<i$ the geometric weight law gives $K_{ij}=r_iK_{i-1,j}$, so $DK$ is upper triangular. Its first diagonal entry is 1, and for $i\ge1$ its diagonal entry is $1-r_iK_{i-1,i}=d_i$. Since $D^{\mathsf T}$ is upper triangular with unit diagonal, $DKD^{\mathsf T}$ has the same diagonal and is upper triangular. It is also symmetric because $K$ is symmetric. This gives the diagonal form. Both $D$ and $D^{\mathsf T}$ are invertible over $R$. Writing $x=D^{\mathsf T}z$ gives $Kx=0$ exactly when $\Lambda z=0$, and inverting the diagonal form gives the stated inverse. $\square$

**Corollary (Exact blind gaps modulo 109).** In either golden branch over $\mathbb F_{109}$, a gap $g_i=t_i-t_{i-1}$ contributes one independent hidden direction exactly when $54\mid g_i$. For every such gap the kernel has the corresponding basis vector $e_i-r_i e_{i-1}$, where $e_i$ is the $i$th coordinate vector. Thus the nullity of an arbitrary schedule is the number of adjacent gaps divisible by 54.

**Proof.** Evaluating $\varphi$ at 11 and 99 gives $\rho=10$ and $98$, respectively. In both branches $\rho^{54}=-1$ and $\rho^{36}\ne1$. The order divides $108=2^2\cdot3^3$, so these two checks force order 108. Consequently $d_i=0$ exactly when $108\mid2g_i$. Over the field a zero diagonal entry contributes one coordinate to $\ker\Lambda$, which becomes $D^{\mathsf T}e_i=e_i-r_i e_{i-1}$ in the input coordinates. $\square$

For two pulses of amplitudes $a,b$ separated by $g$ steps, $y_0=a+\rho^g b$ and $y_1=\rho^g a+b$. Over the reals every positive gap gives $1-\rho^{2g}>0$. The two amplitudes are

$$
a=\frac{y_0-\rho^g y_1}{1-\rho^{2g}},
\qquad
b=\frac{y_1-\rho^g y_0}{1-\rho^{2g}}.
$$

At unit spacing $1-\rho^2=\rho$. For $(a,b)=(3,2)$ the exact readings $(3+2\rho,2+3\rho)$ invert to $(\varphi y_0-y_1,\varphi y_1-y_0)=(3,2)$. On a unit-spaced grid $K$ is the Kac–Murdock–Szegő matrix at $\rho=\varphi^{-1}$. The golden choice gives the simple interior inverse $x_i=\sqrt5\,y_i-y_{i-1}-y_{i+1}$. [Classical matrix family](https://doi.org/10.1512/iumj.1953.2.52034)

At gap $54$ modulo 109 the readings are $(a-b,b-a)$ and the kernel is the common-amplitude direction $(c,c)$. In particular $(3,2)$ and $(4,3)$ both give $(1,108)$. Gap analysis and supplemental samples ([source 6](#notebook-source-6))

The Python implementation uses one forward and one backward sweep for the transform, and the two bidiagonal differences for its inverse. It has no external dependencies. The real branch uses floating point. For integer inputs, either modular branch is exact.

```python
from math import sqrt


def _weights(n, gaps, root):
    gap_count = max(0, n - 1)
    gaps = [1] * gap_count if gaps is None else list(gaps)
    if len(gaps) != gap_count or any(
        not isinstance(g, int) or g < 1 for g in gaps
    ):
        raise ValueError("Supply one positive integer gap between adjacent samples.")

    if root is None:
        rho = (sqrt(5) - 1) / 2
        return [rho**g for g in gaps], lambda value: value

    if root not in (11, 99):
        raise ValueError("The golden root modulo 109 must be 11 or 99.")
    return [pow(root - 1, g, 109) for g in gaps], lambda value: value % 109


def golden_transform(x, gaps=None, *, root=None):
    """Mix each sample with every other sample using geometric weights."""
    x = list(x)
    weights, reduce = _weights(len(x), gaps, root)
    y = [reduce(value) for value in x]

    # Add contributions from samples to the left.
    for i, weight in enumerate(weights, start=1):
        y[i] = reduce(x[i] + weight * y[i - 1])

    # Add contributions from samples to the right.
    right = 0
    for i in range(len(weights) - 1, -1, -1):
        right = reduce(weights[i] * (x[i + 1] + right))
        y[i] = reduce(y[i] + right)
    return y


def golden_inverse(y, gaps=None, *, root=None):
    """Recover the original samples from the mixed readings."""
    y = list(y)
    weights, reduce = _weights(len(y), gaps, root)
    z = [reduce(value) for value in y]

    for i, weight in enumerate(weights, start=1):
        numerator = y[i] - weight * y[i - 1]
        pivot = 1 - weight**2
        if root is None:
            z[i] = numerator / pivot
        else:
            if pivot % 109 == 0:
                raise ValueError(f"Gap {i} makes the transform singular modulo 109.")
            z[i] = reduce(numerator * pow(pivot, -1, 109))

    x = z.copy()
    for i, weight in enumerate(weights):
        x[i] = reduce(z[i] - weight * z[i + 1])
    return x
```

```python
y = golden_transform([3, 2])
print(y)                  # [4.23606797749979, 3.8541019662496847]
print(golden_inverse(y))  # [3.0, 1.9999999999999996]

for root in (11, 99):
    y = golden_transform([3, 2], root=root)
    assert golden_inverse(y, root=root) == [3, 2]
    assert golden_transform([3, 2], gaps=[54], root=root) == [1, 108]
    assert golden_transform([4, 3], gaps=[54], root=root) == [1, 108]
```

The JT aperture uses the three-sample version as a calibration. The bridge mixes three complex pulse responses before a phase read, and its inverse demixes the recovered coefficients. The native detector is then evaluated as a quantum channel using a reference-entangled input. Aperture calibration and complete detector read ([source 7](#notebook-source-7)) · Original exact ring implementation ([source 8](#notebook-source-8))

The quantum companion uses the same inverse to prove a sharp real condition bound and to optimize where a blind modular gap is repaired. It also proves the cyclic Weyl tomography spectrum, exact erasure bounds on the shared phase clock, and the base-109 digit factorization of the golden squeeze. Real bounds and gap repair ([source 9](#notebook-source-9)) · Weyl conditioning ([source 10](#notebook-source-10)) · Shared clock ([source 11](#notebook-source-11)) · Squeeze digit and phase discrimination ([source 12](#notebook-source-12))

#### Golden-stride spectral recovery theorem

Let $r=11$ be the golden root of order 108 in $\mathbb F_{109}^{\times}$.
Fix a finite set $K$ of distinct exponent labels modulo 108. An observer
reads the spectral signal

$$
y(n)=\sum_{k\in K} a_k r^{nk},\qquad a_k\in\mathbb F_{109}.
$$

For a stride $d\geq 1$, put $L=108/\gcd(108,d)$ and let $s$ be the number
of classes of $K$ modulo $L$. Then the $m$ readings $y(0),y(d),\ldots,
y((m-1)d)$ have rank $\min(m,s)$. For $m\geq s$ the readings determine
exactly the sums of the coefficients within the classes modulo $L$.
Their kernel consists of all perturbations with zero sum in each class.
In particular, a uniform stride recovers every coefficient exactly when
$m\geq |K|$ and the exponent labels are distinct modulo $L$.

**Proof.** The order of $r$ gives $r^{dk}=r^{d\ell}$ exactly when
$k\equiv\ell\pmod L$. Collecting equal columns leaves a Vandermonde matrix
in the distinct multipliers $r^{dk}$. Its first $\min(m,s)$ rows and
the same number of distinct columns give an invertible square minor. For
$m\geq s$, the class sums therefore parameterize the entire observed
quotient. For precision $109^e$, let $r_e$ be the golden root lifted from
$11$. Any recovery schedule whose matrix has full column rank modulo 109
still recovers all coefficients modulo $109^e$, since its full-rank minor
has unit determinant. This lift applies to the full-rank schedules. A
collision at the first digit can split at higher precision. $\square$

**The two-anchor force spectrum.** For $K=\{5,7,9\}$ the stride-six
multipliers are roots in the published fold after multiplying by $-6$.
For odd $k$, the identity $-r^6=16=6^{12}$ gives
$-6r^{6k}=6\cdot16^k$ in $\mathbb F_{109}$, so the selected slots of
$T^9+8$ are $5,7,0$. At stride 18 the three rescaled roots are
$52,51,6$, the full cubic fold, and three readings suffice. At stride
27 the raw phases are $76,33,76$, so the kernel after two or more readings
is $\operatorname{span}(1,0,-1)$. If $(a,b,c)=(a_5,a_7,a_9)$, the
readings at 0 and 27 give $b=(76y(0)-y(27))/43$ and $x=a+c=y(0)-b$.
One additional reading at step 18 gives
$a=(y(18)-46b+x)/65$ and $c=x-a$. At stride 54 only $a+b+c$ survives.
After adding $k=11$, stride 18 aliases it with $k=5$, while four
stride-six readings recover all four amplitudes. Both repair schedules
lift because their matrices have full rank modulo 109.

In the physical application the unknowns are coefficients of a force spectral
covariance. On the real golden ladder, removing the common $\omega^7$ factor
gives the leading multipliers $\varphi^{-2},1,\varphi^2$ and a first new
multiplier $\varphi^4$. The finite-field theorem controls the modular
coefficient observer. The real-frequency transfer is checked separately
on the retuned reference-AdS support. Recovery of a logical quantum state
still uses the channel criterion above.
Force derivation and independent frequency checks ([source 13](#notebook-source-13)) ·
Exact base-109 witness ([source 14](#notebook-source-14))

#### Golden-delay recovery theorem for positive matrix spectra

Fix a first-digit label $a$ modulo 109. The spectral slots in that label
have energies $E_a+b\Delta$ for known distinct nonnegative integers
$b\in B$, with $s=|B|$, $E_a\geq0$ and $\Delta>0$. Each slot carries
an unknown positive semidefinite Hermitian matrix $A_b$. At Euclidean
delay $\tau$, the resolved first-digit record is

$$
F_a(\tau)=\sum_{b\in B} e^{-\tau(E_a+b\Delta)}A_b .
$$

For example, a complex 109-phase observer resolves this record by an
ordinary length-109 Fourier inverse. Set $\rho=\varphi^{-1}$ and choose
$h=d\log\varphi/\Delta$ for an integer $d\geq1$. After removing the
known first-slot factor, its uniform-delay readings are

$$
Y_n=e^{nhE_a}F_a(nh)=\sum_{b\in B}x_b^n A_b,
\qquad x_b=\rho^{db}.
$$

**Theorem.** Over the reals, $s$ consecutive readings starting at $n=0$
recover every matrix, and $s$ is the minimum for arbitrary positive
matrix weights on these slots. More precisely, if $1\leq m<s$, there
are two positive spectra on the allowed slots that agree at
$n=0,\ldots,m-1$ and differ at $n=m$. They have the same total
matrix mass and give identical coarse first-digit phase records at
every one of the first $m$ delays. The distinguishing next moment
is a nonzero positive rank-one matrix in this construction.

For normalized algebraic records, the bucket inverse works through
every precision $109^e$ in both Hensel lifts of the golden polynomial
if and only if the labels in $B$ are distinct modulo
$108/\gcd(108,d)$. This is a statement about the bucket system
after the first digit has been resolved.

**Proof.** The real nodes $x_b$ are distinct. Write the Lagrange basis
polynomial for node $b$ as

$$
\ell_b(x)=\prod_{c\ne b}\frac{x-x_c}{x_b-x_c}
         =\sum_{n=0}^{s-1}c_{bn}x^n .
$$

Substitution gives $A_b=\sum_n c_{bn}Y_n$ entry by entry, thereby
recovering both the real and imaginary parts of the off-diagonal
entries. For sharpness, choose any $m+1$ of the allowed nodes, indexed
by $J$, and define

$$
w_b=\frac{1}{\prod_{c\in J,\ c\ne b}(x_b-x_c)},\qquad b\in J.
$$

The leading coefficient of the Lagrange interpolant gives
$\sum_{b\in J}w_bx_b^n=0$ for $n<m$ and $1$ for $n=m$.
Choose a nonzero vector $v$ and assign the two spectra the weights
$\max(w_b,0)vv^\dagger$ and $\max(-w_b,0)vv^\dagger$, respectively.
Their difference has zero first $m$ moments and next moment
$vv^\dagger$. Since the atoms all carry the same first-digit phase,
that observer only sees their summed matrix at a given delay.
Any other labels can carry identical spectra in the two cases.
One can also add the same positive definite baseline to both spectra
if every slot is required to have a strictly positive weight.

Modulo 109, the two values of $\rho$ are $10$ and $98$, both of
order 108. Thus the bucket nodes coincide precisely for labels
congruent modulo $108/\gcd(108,d)$. If they are distinct, each factor
of the Vandermonde determinant is a unit, and remains a unit at
every lifted precision. If two columns coincide modulo 109, their
difference multiplied by $109^{e-1}$ gives a nonzero kernel direction
modulo $109^e$ for the uniform-delay system. $\square$

**Error in the original delay readings.** If every resolved
$F_a(nh)$ has operator-norm error at most $\eta$, then

$$
\|\widehat A_b-A_b\|
\leq \eta\sum_{n=0}^{s-1}|c_{bn}|e^{nhE_a}
=\eta\prod_{c\ne b}
\frac{e^{hE_a}+x_c}{|x_b-x_c|}.
$$

The equality uses the alternating coefficient signs of
$\ell_b$ for positive roots. In the archived interacting ABJM bank,
each of the 109 labels has four slots. Four real golden delays
recover the known-grid Gram and predict held-out complex propagators.
A five-slot positive witness agrees on those same four moments and
separates on the fifth. The proof concerns spectral data for the
specified observer. The unprotected compact-state measure and the
finite-rank detector matching require independent physical input.
Proof applied to the ABJM contour ([source 15](#notebook-source-15)) ·
Real inverse and exact positive witness ([source 16](#notebook-source-16))

### 6.8 Conditional entanglement recovery from a larger output

Let $\mathcal N_B$ be a channel from a logical qubit to a receiver's full
system $B$. A local detector is an instrument on $B$. Write
$\mathcal M_s$ for its unnormalized success branch. The composition obeys
$\ker\mathcal N_B\subseteq\ker(\mathcal M_s\mathcal N_B)$ on Hermitian
operators. This describes loss of linear distinctions. Entanglement recovery
has a further constraint from complete positivity. A separable Choi operator
of the success branch rules out reference entanglement after any further
local operation on that output, even for a success map that is linearly
injective.

An alternative observer can act directly on $B$. Let $J_{RB}$ be the
Choi state of $\mathcal N_B$, with a two-dimensional reference $R$. Suppose
$J_{RB}^{T_R}$ has a vector $\eta$ of negative expectation. The right
Schmidt span of $\eta$ has dimension at most two. It has dimension exactly
two because for any product vector $a\otimes b$, the partial-transpose
expectation is the expectation of $J_{RB}$ on $\bar a\otimes b$ and is
nonnegative. Let $W$ be an isometry from a qubit onto that span. The filter
with success operator $W^\dagger$ gives the unnormalized Choi operator

$$
J_W=(I_R\otimes W^\dagger)J_{RB}(I_R\otimes W).
$$

The expectation of $J_W^{T_R}$ on
$(I_R\otimes W^\dagger)\eta$ equals the original negative expectation.
This gives a physical right-only readout that retains entanglement on
receipt. When $J_{RB}$ commutes with right fermion parity, the negative
vector and its right Schmidt span can be chosen inside a single parity
sector. The flag records failure on the orthogonal complement. The
construction certifies conditional entanglement. Perfect logical recovery
uses the stronger channel identity in §6.7.

In the finite two-sided Sachdev–Ye–Kitaev experiment with 12 Majoranas per
side, the full receiver's Choi state had a negative partial-transpose
eigenvalue in 29 of 36 support-only pulse settings, and the fixed local
success branch was separable throughout the sweep. We calibrated a separate
filter on one nominal run per disorder instance. With the filter and basis correction frozen,
the recovered branch was entangled on all 24 nearby pulse settings in the
replay. Bell fidelity conditioned on receipt was 0.616–0.704 and receipt
averaged over logical inputs was 2.21–2.67%. The flagged filter has zero
unassisted capacity across independent uses. The pulse-off and frozen-side
controls identify which dynamics are required for the transfer in this
model. The golden Fourier example in §6.7 supplies the complementary
phase test used on a separate BTZ receiver record.
Entanglement and controls ([source 17](#notebook-source-17)) ·
Where the entanglement went ([source 18](#notebook-source-18))

The finite-aperture follow-up gives an explicit factorization test for a
geometric observable. A pulse diagonal in a quantum size observable leaves
its instantaneous probabilities unchanged. The aperture Choi operator also
depends on cross-sector amplitudes. Dephasing the size sectors at the pulse
preserves their probabilities and, at the same coupling, gives a separable
output for the tested receiver. The coherent sector panel predicts the
native channel at new launch times. This identifies a target that fails to
factor through instantaneous size probabilities and a richer observer
through which it does factor in this finite model.
Quantum size and finite-aperture reconstruction ([source 19](#notebook-source-19))

The Lorentzian strip gives a second geometric observation kernel. Null
timing fixes the optical interval. One massive boundary probe sees the
effective potential $V+m^2F$, where $F$ is the conformal factor and $V$
is a common nuisance potential. The change $(\delta F,-m^2\delta F)$ is
invisible to that probe. For finite irreducible Jacobi generators, boundary
spectral moments determine the effective potential in the fixed stencil.
Two masses then recover \(F\) and \(V\) pointwise. A third mass tests the
result through the finite-aperture right response.
Exact inverse and held-out receiver ([source 20](#notebook-source-20))

A finite two-mass pole observer has a larger kernel than those full
spectral moments. Near a reflection-symmetric AdS₂ strip, one massless
probe leaves the conformal factor free. For a fixed nonzero second mass,
the first $k$ eigenvalue derivatives are independent integrated
observations against squared ground and excited modes. Their kernel
contains smooth even perturbations that change the curvature at the
center. The implicit function theorem produces a local level set that
preserves all $k$ observed poles, keeps curvature negative for small
perturbations, and changes the center curvature. A finite-aperture
detector distinguishes constructed members of that level set through
boundary spectral weights.
Finite-pole kernel and detector ([source 21](#notebook-source-21))

Boundary calibration has an affine inverse observer. For a probe with
$D_g^{-1}=K-gS$, two distinct settings identify the local inverse $K$
and bath $S$ after an independent port calibration. The same two complex
causal records give a Volterra equation for the response at any third
setting on their observed time prefix. A common complex port factor
survives as an ambiguity of the inferred bath even when predictions at
the same port agree. A separate phase reference distinguishes the two
local-delay records in the replay.
Affine boundary inverse and causal forecast ([source 22](#notebook-source-22))

### 6.9 Stabilizer entropy and a discrete area law

For a stabilizer state on qudits over $\mathbb F_p$ and a region $A$, let
$q_A$ be the restriction of the stabilizer group to the complement of $A$.
Then $S(A)/\log p=|A|-\dim\ker q_A$, which is the classical formula of
Fattal et al. (2004) [20]. It matched dense density matrices on 444
bipartitions with maximum error $1.8\times10^{-15}$ (measured). By
Proposition 3.6, $R^1K=\operatorname{coker}q_A$ is the hidden space of the
complementary observer, and purity $S(A)=S(\bar A)$ is the Euler
characteristic identity of the two-term complex (exact; 2,322 of 2,322
regions).

On a two-layer network of 13 perfect tensors from the $[6,3,4]$
Reed--Solomon code over $\mathbb F_{109}$ with 42 boundary qudits, the
kernel count equals the minimal cut on 1,722 of 1,722 contiguous regions
(measured). On the pentagon code it equals the cut on 600 of 600 regions
with the bulk left open and on 500 of 600 with the bulk fixed to a product
state, every miss being exactly one unit below the cut. Bulk reconstruction
matches the min-cut prediction on 6,600 of 6,600 pairs.

The limits are as follows. This reproduces Pastawski, Yoshida, Harlow and
Preskill (2015) [21] and adds no new mechanism. The area comes from the
network: a random stabilizer state on 25 qudits gives a volume law and
matches the network cut on 31.7% of regions. Results are identical at
$p=107$ and $p=113$, so nothing here depends on 109. For a free-fermion
chain the entropy is 0.22 to 1.0 of the kernel count, so the identity is
special to flat entanglement spectra and does not derive the entropy--area
dictionary used by the all-ball argument.
Findings ([source 23](#notebook-source-23)) ·
Results ([source 24](#notebook-source-24))

## Applications of delayed observation

### 7.1 Cyclic dimension gaps and the first visible power

In characteristic 109 write a cycle length as $N=109^eM$ with $109\nmid M$, and factor $X^M-1=\prod_i f_i$ into distinct irreducibles of degrees $d_i$. The shift module is the product of $\mathbb F_{109}[X]/(f_i^{109^e})$. Its invariant dimensions are exactly $\sum_i j_i d_i$, where $0\leq j_i\leq 109^e$. Indeed, the invariant subspaces are ideals, and in each factor the ideals are the powers of $f_i$. Thus the dimension gaps are specified by the factor degrees and the multiplicity of each root. At $N=109$ in characteristic 109 there is one Jordan block and every dimension occurs. At the same length over $\mathbb F_{11}$ the allowable dimensions are $0,1,108,109$. Dimension catalogue ([source 25](#notebook-source-25))

A generator and an observer can also cancel successive powers of a perturbation. For the 109-jet cycle Laplacian, the linear term at phases $\pm1$ vanishes and the nilpotent part is $t^2$ times a unit, with chains of lengths 55 and 54. In the JT example the analogous order is determined by support-sector orthogonality under the detector trace. The first high-primary amplitudes are linear in the opening drive, and their first contribution to Bob's Choi matrix is at quadratic order. The golden-stride theorem above predicts collisions among the exponent labels once an observer is specified. In the two-anchor force example it predicts that stride 27 merges 5 and 9 and that step 18 separates them. Jordan replay ([source 26](#notebook-source-26)) · JT detector expansion ([source 27](#notebook-source-27)) · Blog ([source 28](#notebook-source-28))

A matched JT comparison identifies another step in the visibility filtration. Hold the vacuum couplings fixed and vary only the occupied block of the opening generator. The prepared state has no occupied support. The generators agree on the first state coefficient, and their second-order difference lies entirely in occupied support. Bob's trace removes its interference with the vacuum. The first surviving Choi coefficient is cubic and comes from two-support re-scattering through both an occupied term and a vacuum return. Restricting the variation to high four-support edges postpones the first effect to quartic order. Both predictions hold in the native signed-drive tests. For candidate powers 3 through 7, the base-109 observer at stride 27 merges 3 with 7, at stride 54 retains only parity sums, and at stride 18 resolves all five. Derivation and replay ([source 29](#notebook-source-29))

### 7.2 Finite realization with a separate quadratic observer

In a Hermitian waveguide realization, the observable source Gram and action forms are $G=X^\dagger X$ and $K=X^\dagger HX$. The invariant reachable span admits an exact realization on the positive support of $G$. A detector applied to a quadratic state record has separate forms $R^{ab}$ whose cross entries require phase-sensitive measurements. A golden mix $X\mapsto XL^\dagger$ acts by congruence on all the forms, and the induced coefficient map $L^{-\dagger}$ preserves the dynamics and quadratic output. In the base-109 example, tags $a_j=j+109(j^2\bmod109)$ make the off-diagonal differences injective for $j=0,\ldots,r-1$ and $r\le55$. A one-digit read with the individual diagonals leaves $(r-1)(r-2)$ real cross directions hidden. The exact inverse on the two-digit phase record recovers the forms that the ordinary solver needs. Proof and native JT replay ([source 30](#notebook-source-30))

### 7.3 When a delayed observer preserves unstable dimension

Let $f$ be a $C^1$ dynamical map and $H$ a fixed delayed observer. For example, $H(z)=(h(z),h(fz),\ldots,h(f^{k-1}z))$ uses $k$ consecutive readings. Along a trajectory starting at $x$, put $J_T=Df^T(x)$ and $B_T=DH(f^T x)$ in the chosen tangent metrics. The **unstable dimension** of the trajectory is the number of positive limits $\lambda_i(x)=\lim_{T\to\infty}T^{-1}\log\sigma_i(J_T)$, counted with multiplicity, when the limits exist.

**Proposition (Preservation by a uniformly conditioned delayed observer).** Suppose that $0<m\le M<\infty$ and that $m\lVert v\rVert\le\lVert B_Tv\rVert\le M\lVert v\rVert$ for every tangent vector at $f^T x$ and every $T$. Then the delayed endpoint record $H\circ f^T$ has the same Lyapunov exponents as the original trajectory and preserves its unstable dimension. For each nonzero singular value the finite-time rate error is at most $\max(|\log m|,|\log M|)/T$.

**Proof.** The chain rule gives $D(H\circ f^T)(x)=B_TJ_T$. The bounds on $B_T$ imply the quadratic-form inequalities

$$
m^2J_T^*J_T\preceq J_T^*B_T^*B_TJ_T\preceq M^2J_T^*J_T.
$$

The min-max principle gives $m\sigma_i(J_T)\le\sigma_i(B_TJ_T)\le M\sigma_i(J_T)$ in sorted order. Zero singular values coincide at each $T$. For the remaining values, take logarithms and divide by $T$. The error bound tends to zero, including when the common limiting exponent is $-\infty$. $\square$

The same proof allows time-dependent $m_T,M_T$ when their logarithmic distortion is $o(T)$. Pointwise full rank alone gives a different conclusion. For $f(x,y)=(2x,y/2)$ and $H(x,y)=(y^2x,y)$ on the orbit from $(0,1)$, the two matrices are $J_T=\operatorname{diag}(2^T,2^{-T})$ and $B_T=\operatorname{diag}(2^{-2T},1)$. Each $B_T$ is invertible, yet $B_TJ_T=2^{-T}I$. The observer records zero positive rates while the true trajectory has one.

**Exact observer and obstruction.** On the cat map $A=\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$, the two-tick first-coordinate observer has derivative $\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$. Its singular values are $\varphi$ and $\varphi^{-1}$, so the rate error is at most $\log\varphi/T$. A momentum kick applied after $A$ leaves this two-tick observer unchanged. For two independent cats $A\times A$, reading only the first copy produces the same entire record as a single cat starting at that copy's state. The two systems have unstable dimensions two and one. Adding the first-coordinate reading of the second copy at both ticks gives two conditioned blocks and recovers both growing directions.

**Independent checks.** The cat has exponents $\pm2\log\varphi$. For the archived smooth kicks the positive cone expands by at least $2-120\epsilon>1$ and the derivative has determinant one, giving one positive direction wherever the exponents exist. Chebyshev on $[-2,2]$ gives $\log 2$ almost everywhere under its invariant arcsine measure, by differentiating the angle-doubling formula and applying Borel–Cantelli to the sine factor. The shear control has positive top stretch over every finite window but both asymptotic rates are zero. The replay retains QR growth, direct perturbations of the delayed record, and independent asymptotic sign bounds. The modular fibers describe another observer. At cat gap 27 they have size 109 modulo 109, whereas a tick-28 read gives a singleton. For Chebyshev modulo $109^2$, the 109 multiples of 109 all reach $-2$ after one step. A digit read before that step separates the entire fiber. Proof details and replay command ([source 31](#notebook-source-31)) · Replay data ([source 32](#notebook-source-32))

**Relativistic observer test.** For circular Schwarzschild geodesics the areal-radius delay reads a two-dimensional radial tangent state. On the circular orbit, changing from proper or normalized affine time to Killing time or azimuth rescales the radial generator by the positive clock factor on the orbit. The photon sphere at $3M$ and the timelike orbit at $4M$ each have one radial unstable direction. The $6M$ marginal and $8M$ stable controls each have zero. At $8M$, sampling once per revolution kills the radial-velocity column of the observer derivative because the epicycle advances by half a cycle. Sampling after half a revolution restores full rank. The nonlinear geodesic replay resolves a cubic separation of the previously aliased signed velocities in the full-orbit read, compared with the linear separation in the half-orbit read. Derivation and replay ([source 33](#notebook-source-33)) · [Orbital stability and clock conventions](https://arxiv.org/abs/0812.1806)

## Supplementary realization and masking directions

### 8.1 Structured classification beyond the subspace boundary

Proposition 5.2 completely classifies commuting split observers, while
Theorem 5.5 shows that arbitrary kernel families are already wild from
five observers onward. The classification problem is therefore not to ignore
the classical boundary, but to find additional hypotheses---commuting
actions, filtrations, exactness, sparsity, symmetry, or restricted quiver
shapes---that return a wild observer problem to finite or tame type.

### 8.2 A realization theorem

Given proposed kernel intersections, layer capacities and extension classes,
when do they arise from an observer diagram? Even for vector spaces, subspace
arrangements impose inequalities. Over modules, Ext compatibility adds new
obstructions. A realization theorem would turn the vocabulary into a design
tool.

### 8.3 Metric and noisy observers

The current paper is exact and abelian. Approximate observers require a metric,
enrichment, probability law, or normed category. The sharp question is not
whether a kernel is zero, but how recovery conditioning and noise amplification
compose. This should be developed without replacing exact hidden objects by a
single thresholded score. The companion [benchmark
specification](../mathematics-of-hidden-information.md#notebook-source-3) gives one exact product law for independently
leaked additive shares, but not a general metric theory. Its first controlled
implementation is now measured in the companion [benchmark
report](../mathematics-of-hidden-information.md#notebook-source-2): exact population blindness below interaction
depth four, $0.999866$ cross-fitted CE-gain bits at depth four, and independent
binary-leak bias following the predicted $2^{-k}$ curve through $k=8$. This is
a successful bounded prediction, not yet a general noisy-observer theory. The
same run exhaustively verifies a nonlinear masked AND: all 15 declared
order-one views and all 561 order-at-most-two views have zero conditional total
variation across input secrets, while the native consumer remains exact.
In a two-gate composition, fresh randomness retains zero variation across all
2,016 order-at-most-two views. Reusing the first gate's masks in the second
leaves the native truth table exact but creates maximum conditional variation
$0.25$. This realizes, in a finite nonlinear system, the distinction between
consumer correctness and observer-relative hiddenness. Exhausting all eight
partial-reuse patterns shows that only the all-fresh pattern is private for
this circuit: any nonempty reuse set produces a bounded-view leak.

A follow-up exact panel prevents overgeneralizing that last sentence. For two
four-gate order-one circuits, it enumerates all 15 set partitions of the gate
masks. A chain has four private partitions and a fork--join circuit has three,
so global fresh-per-gate randomness is not necessary for these observer
classes. For a single reused pair, privacy agrees in both examples with
nonadjacency in the local parent--child/co-parent interaction graph. The rule
is not pairwise compositional: the chain pattern `ABAB` consists of two
individually safe nonlocal identifications but has maximum conditional total
variation $1/16$. This is finite evidence for a higher-order compatibility
defect in randomness-sharing graphs, not yet its general classification.

This phenomenon lies inside an established composable-masking literature.
Barthe et al.'s strong non-interference was introduced precisely because
ordinary probing security of local gadgets need not compose [14]. Cassiers and
Standaert's probe-isolating non-interference gives a different sufficient
condition under which gadget composition is secure and treats the circuit as a
computation graph [15]. Our `ABAB` enumeration therefore does not by itself
establish a new general masking theorem. It is an exact small witness that
pairwise-safe mask identifications do not supply the stronger global hypotheses
used by SNI or PINI, and a complete classification for the two declared DAGs.
Priority for that particular finite partition phenomenon remains open pending
a closer comparison with randomness-sharing and composable-gadget results.

## Archived cross-domain examples

The radial experiment supplies a continuum specimen with a causal observation kernel. Alterations beyond half the left reflection record time are invisible to that record. Inside this interval two mass responses separate the conformal factor from a common potential, and an angular contrast recovers the circular radius in the BTZ test. Equal mean affine focusing still leaves a distinct quantum recoil direction. Ordered finite stress windows expose information absent from the symmetrized covariance. Continuum inverse, quantum stress and held-out receiver ([source 34](#notebook-source-34))

The coupled SYK follow-up tests when a higher-point measurement refines the observer's kernel. In the Gaussian bath the composite record factors through the complete fundamental record, even when different occupation vectors yield new resolved lines. In exact finite-size dynamics the right-only six-point cumulant independently distinguishes preparations under the active link. The quantum JT follow-up compares the ordered weak causal response with the full detector channel. Refining the field and geometry cutoffs suppresses the weak source-off signal, while the tested finite-strength receivers still erase reference entanglement. Multiparticle probes, connected observables, and JT causality ([source 35](#notebook-source-35))

## Conditions for real and arithmetic inverse reads

The relevant spectral minima and maxima have a different role in the
address inverse. For the real golden mix $G_{ij}=\rho^{|i-j|}$ with
$\rho=\varphi^{-1}$, zero-extend a finite input and integrate its Fourier
power against
$(1-\rho^2)/(1-2\rho\cos t+\rho^2)$. Its extrema at $\pi$ and zero
give $\varphi^{-3}I\preceq G\preceq\varphi^3 I$, uniformly in the size
of the bank. For two unit quadrature rows separated by $g$ ticks of a
109-clock, the squared singular values are $1\pm|\cos(2\pi g/109)|$.
The maximum of the smaller one occurs at $g=\pm27\bmod109$.
Ticks 8 and 35 realize it, with condition number 1.01452. The real
condition bound and the exact digit rank apply to their respective
metrics. The JT bound still requires independent enclosures of the
omitted physical actions.
The real phase gap $27$ in the 109-point quadrature clock and the
finite cat gap $27$ are distinct operations. At the latter gap the
order-54 modular cat is $-I$, so two first-coordinate reads miss the
other coordinate. The next cat tick restores that coordinate.

The real singular-value extremum has a digit analogue with the same
max–min formula. For $A$ over $\mathbb Z_{109}$, write its Smith
diagonal as $109^{s_1},\ldots,109^{s_d}$ in nondecreasing valuation
order, padding by $s_j=\infty$ for zero directions. Use the 109-adic
sup norm on both spaces. With the subspaces $L$ taken over
$\mathbb Q_{109}$,

$$
\max_{\dim L=j}\;\min_{\substack{v\in L\\\|v\|_{109}=1}}\|Av\|_{109}
=109^{-s_j}.
$$

Unimodular row and column operations preserve the sup norms. On the
Smith diagonal the first $j$ coordinates attain the lower guarantee.
Every $j$-dimensional subspace intersects the last $d-j+1$ coordinates
nontrivially, giving a unit vector with output norm at most
$109^{-s_j}$. At read precision $e$ the $j$th direction exposes
$\max(e-s_j,0)$ digits. For the cat's two first-coordinate readings
at gap 27, the pivots are $1,F_{54}$, with
$F_{54}\equiv10464=96\cdot109\bmod109^2$. The second coordinate loses
one digit at every precision. At gap 28, $F_{56}$ is a unit and both
coordinates retain every read digit. This gives an exact extremal
description of the same alias and repair checked by the cat solver.
Cat fibers and precision checks ([source 36](#notebook-source-36))

## 9. Executable finite verification

The bundled standard-library program checks:

- the parallel and sequential kernel laws over $\mathbb F_5$;
- all eight atoms of three conjugated commuting idempotents;
- failure of the atomic construction for a noncommuting pair;
- a nonzero three-subspace distributivity defect;
- CRT repair modulo 35;
- the characteristic-five visibility ladder;
- even/odd phase recovery over $\mathbb F_{17}$;
- split versus nonsplit $C_2$ extensions;
- independent middle- and terminal-defect examples for recovery; and
- the three-state Kalman observability filtration;
- mod-$p$ retraction probes on split and nonsplit extensions;
- CE blindness below the full interaction order; and
- the independent-leak character-product law; and
- every randomness-equality partition of two four-gate order-one circuit DAGs.

Run

```bash
cd code
python3 run_all.py --out-dir results
```

The controlled masking experiment is reproduced separately:

```bash
python3 masking_transfer.py --out-dir results/masking-transfer-v1
python3 randomness_graphs.py --out-dir results/randomness-graphs-v1
```

The checks are finite verifications of the examples, classical propositions, and
benchmark mechanics. The second command adds cross-fitted probes, intervention
arms, a nonlinear masked-AND gate, native-consumer checks and the noisy sample
curve. It also checks two-gate stochastic composition with fresh and reused
randomness. The third command is standard-library exact enumeration of larger
randomness-sharing graphs. None replaces the symbolic proofs, and the masking
run remains a controlled finite/statistical organism rather than a
pretrained-model result.

From the same code directory, `python3 matroid_followup.py` checks the
baseline forward-difference certificate, the two discriminant signs on
either side of the threshold at 109, and the general modular block-count
identity at $q=17,19,109$. The threshold is specific to the computed 109
instance; the modular checks exercise the odd-prime theorem. The verifier
uses exact integer arithmetic and the flag recurrence in Section 6.6.

## References

[1] R. E. Kalman. [*On the General Theory of Control
Systems*](https://www.control.utoronto.ca/~broucke/ece557f/kalman.pdf).
Proceedings of the First IFAC Congress, 1960.

[2] R. E. Kalman. [*Mathematical Description of Linear Dynamical
Systems*](https://doi.org/10.1137/0301010). Journal of the Society for
Industrial and Applied Mathematics, Series A: Control, 1(2), 1963.

[3] S. Mac Lane. *Categories for the Working Mathematician*. Second edition,
Springer, 1998.

[4] C. A. Weibel. *An Introduction to Homological Algebra*. Cambridge
University Press, 1994.

[5] F. Chazal, W. Crawley-Boevey, and V. de Silva. [*The Observable Structure
of Persistence Modules*](https://doi.org/10.4310/HHA.2016.v18.n2.a14).
Homology, Homotopy and Applications 18(2), 2016.

[6] W. Crawley-Boevey. [*Decomposition of Pointwise Finite-Dimensional
Persistence Modules*](https://arxiv.org/abs/1210.0819). Journal of Algebra
and Its Applications 14(5), 2015.

[7] P. Gabriel. [*Unzerlegbare Darstellungen
I*](https://doi.org/10.1007/BF01298413). Manuscripta Mathematica 6,
71--103, 1972.

[8] I. M. Gel'fand and V. A. Ponomarev. *Problems of Linear Algebra and
Classification of Quadruples of Subspaces in a Finite-Dimensional Vector
Space*. In *Hilbert Space Operators and Operator Algebras*, Colloquia
Mathematica Societatis János Bolyai 5, 163--237, North-Holland, 1972.

[9] G. W. Schwarz and D. L. Wehlau. [*Invariants of Four
Subspaces*](https://doi.org/10.5802/aif.1634). Annales de l'Institut Fourier
48(3), 667--697, 1998.

[10] J. Hollenbeck. *109 and a Mathematics of Hidden Information: Filtered
Visibility, CRT Observability, and Arithmetic Localization*. Draft, 2026.

[11] G. Caiolo, L. Ferroni, and E. Hoster. [*Dual Chow Polynomials of
Matroids and Posets*](https://arxiv.org/abs/2605.28474). arXiv:2605.28474, 2026.

[12] C. Davis. [*Counterexample to the Caiolo–Ferroni–Hoster
Conjecture*](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/caiolo-ferroni-hoster/PROOF.md).
Solved Conjectures, 2026.

[13] H. Buhrman and R. de Wolf. [*Complexity Measures and Decision Tree
Complexity: A Survey*](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf).
Theoretical Computer Science 288(1), 21–43, 2002.

[14] G. Barthe, S. Belaïd, F. Dupressoir, P.-A. Fouque, B. Grégoire,
P.-Y. Strub, and R. Zucchini. [*Strong Non-Interference and Type-Directed
Higher-Order Masking*](https://doi.org/10.1145/2976749.2978427). Proceedings of
the 2016 ACM SIGSAC Conference on Computer and Communications Security,
116–129, 2016. [Long version](https://eprint.iacr.org/2015/506.pdf).

[15] G. Cassiers and F.-X. Standaert. [*Trivially and Efficiently Composing
Masked Gadgets With Probe Isolating
Non-Interference*](https://doi.org/10.1109/TIFS.2020.2971153). IEEE
Transactions on Information Forensics and Security 15, 2542–2555, 2020.

[16] J. Hollenbeck. [*Controlled Recovery and the Observer Rank
Ladder*](../mathematics-of-hidden-information.md#notebook-source-5).
Experiment report and sealed prediction ledger, 2026.

[17] E. B. Davies and J. T. Lewis. [*An Operational Approach to Quantum
Probability*](https://doi.org/10.1007/BF01647093). Communications in
Mathematical Physics 17, 239--260, 1970.

[18] E. Knill and R. Laflamme. [*Theory of Quantum Error-Correcting
Codes*](https://doi.org/10.1103/PhysRevA.55.900). Physical Review A 55,
900--911, 1997.

[19] S. Gurevich, R. Hadani, and R. Howe. [*Quadratic Reciprocity and the
Sign of the Gauss Sum via the Finite Weil
Representation*](https://arxiv.org/abs/0808.2447). International Mathematics
Research Notices 2010(19), 3729--3745, 2010.

[20] H. Fattal, T. S. Cubitt, Y. Yamamoto, S. Bravyi, and I. L. Chuang.
*Entanglement in the Stabilizer Formalism*. arXiv:quant-ph/0406168, 2004.

[21] F. Pastawski, B. Yoshida, D. Harlow, and J. Preskill. *Holographic
Quantum Error-Correcting Codes: Toy Models for the Bulk/Boundary
Correspondence*. Journal of High Energy Physics 2015(6), 149, 2015.

## Source references

The research links open public papers or catalog entries for archived code and numerical results. Other paths record the original workspace locations.

- <a id="notebook-source-1"></a>Source 1 · [Continuum Receivers, Regulator Defects, and Capacity Bounds in Low-Dimensional Gravity](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/finite-region-quantum-observables/low-dimensional-gravity-receivers.md)
- <a id="notebook-source-2"></a>Source 2 · [How many questions does it take to see a matroid’s roots?](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/matroid-oracle-blog.md)
- <a id="notebook-source-3"></a>Source 3 · `prime-spf-exploration/2026-11-25/golden-cat-scarring/FOURIER.md`
- <a id="notebook-source-4"></a>Source 4 · [Hidden Information in Physical and Computational Systems · 5.7 The minimum classical record for quantum recovery](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/applications.md#57-the-minimum-classical-record-for-quantum-recovery)
- <a id="notebook-source-5"></a>Source 5 · `obsidian/timestamps/2026/11/25/211153-what-base-109-reveals-about-quantum-coherence.md`
- <a id="notebook-source-6"></a>Source 6 · `obsidian/timestamps/2026/11/23/0128-which-measurements-repair-a-sampling-gap.md`
- <a id="notebook-source-7"></a>Source 7 · [Causality and Entanglement in the Complete JT Receiver · Calibrate Bob's aperture through the golden bridge](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-causal-receiver-convergence.md#calibrate-bobs-aperture-through-the-golden-bridge)
- <a id="notebook-source-8"></a>Source 8 · `prime-spf-exploration/2026-11-22/mills-mask/golden_bridge_solver.py`
- <a id="notebook-source-9"></a>Source 9 · [Hidden Information in Quantum Transmission and Geometry · Sharp real bounds and the best place to repair a gap](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/quantum-information-and-geometry.md#sharp-real-bounds-and-the-best-place-to-repair-a-gap)
- <a id="notebook-source-10"></a>Source 10 · [Hidden Information in Quantum Transmission and Geometry · Exact noise gains for cyclic Weyl tomography](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/quantum-information-and-geometry.md#exact-noise-gains-for-cyclic-weyl-tomography)
- <a id="notebook-source-11"></a>Source 11 · [Hidden Information in Quantum Transmission and Geometry · Stable recovery on the 108-phase clock](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/quantum-information-and-geometry.md#stable-recovery-on-the-108-phase-clock)
- <a id="notebook-source-12"></a>Source 12 · [Hidden Information in Quantum Transmission and Geometry · How much squeeze phase is in one base-109 digit?](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/quantum-information-and-geometry.md#how-much-squeeze-phase-is-in-one-base-109-digit)
- <a id="notebook-source-13"></a>Source 13 · [Two-anchor force dispersion, golden depth, and retuned recoil · The force powers are slots in the 109 root family](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/ads4-two-anchor-dispersion-and-recoil.md#the-force-powers-are-slots-in-the-109-root-family)
- <a id="notebook-source-14"></a>Source 14 · [Archive record for abjm-retuned-golden-roots.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-59)
- <a id="notebook-source-15"></a>Source 15 · [Finite-rank ABJM cubic contour and the golden moment inverse · Replace the complex companion phase with a real golden delay](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/abjm-finite-rank-golden-contour-inverse.md#replace-the-complex-companion-phase-with-a-real-golden-delay)
- <a id="notebook-source-16"></a>Source 16 · [Archive record for abjm-finite-rank-golden-moments.json](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/notebook-references.md#archive-53)
- <a id="notebook-source-17"></a>Source 17 · [Local Quantum Detection and Payload Backreaction in BTZ · Recover entanglement with a larger right-side observer](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/btz-local-detector-and-quantum-backreaction.md#recover-entanglement-with-a-larger-right-side-observer)
- <a id="notebook-source-18"></a>Source 18 · `obsidian/timestamps/2026/11/25/134305-where-the-entanglement-went.md`
- <a id="notebook-source-19"></a>Source 19 · [Causal Geometry and Quantum Receiver Reconstruction · The quantum size coordinate and the phases that predict recovery](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/causal-geometry-and-receiver-reconstruction.md#the-quantum-size-coordinate-and-the-phases-that-predict-recovery)
- <a id="notebook-source-20"></a>Source 20 · [Lorentzian Metric from Boundary Spectroscopy · A second mass resolves the conformal ambiguity](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/lorentzian-metric-from-boundary-spectroscopy.md#a-second-mass-resolves-the-conformal-ambiguity)
- <a id="notebook-source-21"></a>Source 21 · [Mass Probes and Lorentzian Conformal Recovery · Equal poles and different geometry](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/mass-probes-and-lorentzian-conformal-recovery.md#equal-poles-and-different-geometry)
- <a id="notebook-source-22"></a>Source 22 · [Boundary Calibration and the Bulk Clock](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/boundary-calibration-and-bulk-clock.md)
- <a id="notebook-source-23"></a>Source 23 · `prime-spf-exploration/2026-11-26/entropy-kernel-test/ENTROPY-KERNEL-FINDINGS.md`
- <a id="notebook-source-24"></a>Source 24 · `prime-spf-exploration/2026-11-26/entropy-kernel-test/results.json`
- <a id="notebook-source-25"></a>Source 25 · `obsidian/timestamps/2026/11/23/1656-whats-special-about-109.md#cyclic-codes-of-length-109`
- <a id="notebook-source-26"></a>Source 26 · `obsidian/timestamps/2026/11/25/014501-where-fourier-hides-information.md#the-laplacian-merges-directions-and-can-move-two-rungs-at-once`
- <a id="notebook-source-27"></a>Source 27 · [Causality and Entanglement in the Complete JT Receiver · Retain the high-primary feedback at the detector](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-causal-receiver-convergence.md#retain-the-high-primary-feedback-at-the-detector)
- <a id="notebook-source-28"></a>Source 28 · `obsidian/timestamps/2026/11/25/215731-how-base-109-predicts-what-an-observer-misses.md`
- <a id="notebook-source-29"></a>Source 29 · [JT continuum cutoffs and golden calibration · The first visible order of occupied-primary scattering](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-continuum-convergence-and-golden-calibration.md#the-first-visible-order-of-occupied-primary-scattering)
- <a id="notebook-source-30"></a>Source 30 · [Finite-rank realization of the JT opening and Bob's readout](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/jt-golden-finite-rank-realization.md)
- <a id="notebook-source-31"></a>Source 31 · `prime-spf-exploration/2026-11-26/chaos-and-mirror/README.md`
- <a id="notebook-source-32"></a>Source 32 · `prime-spf-exploration/2026-11-26/chaos-and-mirror/chaos-replay.json`
- <a id="notebook-source-33"></a>Source 33 · `prime-spf-exploration/2026-11-26/chaos-and-mirror/README.md#schwarzschild-geodesics-and-the-observers-clock`
- <a id="notebook-source-34"></a>Source 34 · [Radial Recovery and Quantum Focusing](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/radial-recovery-and-quantum-focusing.md)
- <a id="notebook-source-35"></a>Source 35 · [Multiparticle Probes and Causal Quantum JT Receivers](https://github.com/JHollenb/research/blob/830bb86f85198ba4dbaa2208689af06efa8cb6a3/papers/mathematics-of-hidden-information/multiparticle-probes-and-jt-causality.md)
- <a id="notebook-source-36"></a>Source 36 · `prime-spf-exploration/2026-11-26/chaos-and-mirror/README.md#exact-inversion`
