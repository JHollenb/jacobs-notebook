# Cyclic-Weyl tomography in every dimension

## Abstract

For every primitive phase-space vector $u\in\mathbb Z_d^2$, the Weyl operator $D(u)$ on $\mathbb C^d$ has a non-degenerate eigenbasis, and the bases obtained this way are indexed by the $\psi(d)$ cyclic lines of $\mathbb Z_d^2$, where $\psi$ is the Dedekind function. Measuring a state in all of these bases is informationally complete in every dimension. We compute the spectrum of the frame operator of this measurement exactly and show that its condition number satisfies $\kappa(d)^2=\max_j p_j^{\,e_j-1}\,\psi(d/p_j^{e_j})$, where $d=\prod_jp_j^{e_j}$. We also show that equal weights are the unique optimal weighting. For prime $d$ the family is the standard complete set of mutually unbiased bases and $\kappa=1$. For $d=109^e$, $\kappa^2=109^{e-1}$. In mixed dimensions such as $37\cdot109^2$, the worst direction comes from the coprime factor, $\kappa^2=\psi(109^2)=11990$, rather than from the 109-tower term $109\,\psi(37)=4142$. The golden clock $C$ permutes the 110 bases at $d=109$ with two fixed bases and four orbits of length 27.

## Problem

Let $d\ge2$. For each primitive $u\in\mathbb Z_d^2$, measure an unknown state $\rho$ in the eigenbasis of the Weyl operator $D(u)$, giving that basis a positive weight. The question is how well-conditioned the linear reconstruction of $\rho$ from the outcome probabilities is. Precisely:

1. Find the spectrum of the frame operator of this measurement on traceless operators for every $d$.
2. Find its condition number $\kappa$.
3. Determine which weightings of the bases minimize $\kappa$.

## Main result

Write $d=\prod_{j=1}^sp_j^{e_j}$ with distinct primes $p_j$, put $N_j=p_j^{e_j}$, and let $\psi(n)=n\prod_{p\mid n}(1+1/p)$. Lines, frame operators and $\kappa$ are defined in the next section.

> **Theorem 1 (cyclic-Weyl frame in every dimension).**
>
> **(a)** The cyclic-Weyl bases are indexed by the lines of $\mathbb Z_d^2$, meaning the cyclic subgroups of order $d$, and there are exactly $\psi(d)$ of them.
>
> **(b)** For any positive weights $(w_\ell)$, the frame operator is diagonal in the Weyl basis: $\mathcal S_wD(x)=\bigl(\sum_{\ell\ni x}w_\ell\bigr)D(x)$.
>
> **(c)** For equal weights $w_\ell=1$, the eigenvalue on $D(x)$ is the number $n(x)$ of lines through $x$. It factorizes as $n(x)=\prod_jn_j(x \bmod N_j)$, where $n_j(0)=\psi(N_j)$ and $n_j(y)=p_j^{\,v}$ for $y\ne0$ with $v=\min(v_{p_j}(y_1),v_{p_j}(y_2))\le e_j-1$.
>
> **(d)** On traceless operators the smallest eigenvalue is $1$ and the largest is $\max_jp_j^{\,e_j-1}\psi(d/N_j)$, so
>
> $$\kappa(d)^2=\max_{1\le j\le s}\ p_j^{\,e_j-1}\,\psi\!\left(d/p_j^{e_j}\right).$$
>
> **(e)** For every positive weighting, $\kappa_w\ge\kappa(d)$, with equality if and only if all weights are equal.

> **Corollary 2 (special dimensions).**
>
> **(i)** For prime $d$, $\kappa=1$: the $d+1$ bases are a complete set of mutually unbiased bases, a tight frame.
>
> **(ii)** For $d=p^e$, $\kappa^2=p^{e-1}$. The traceless eigenvalue $p^v$ has multiplicity $p^{2(e-v)}-p^{2(e-v-1)}$ for $0\le v\le e-1$. At $d=109^e$ there are $109^e+109^{e-1}$ bases and $\kappa^2=109^{e-1}$.
>
> **(iii)** For squarefree $d$, $\kappa^2=\psi(d)/(p_{\min}+1)$, with $p_{\min}$ the least prime factor.
>
> **(iv)** For $d=6$ there are 12 bases and the traceless spectrum is $1$ (multiplicity 24), $3$ (multiplicity 8) and $4$ (multiplicity 3), so $\kappa^2=4$.
>
> **(v)** For $d=37\cdot109^2$, $\kappa^2=\max\bigl(\psi(109^2),\ 109\,\psi(37)\bigr)=\max(11990,4142)=11990$. The extreme labels vanish modulo $109^2$ and are nonzero modulo 37.

> **Proposition 3 (the golden clock permutes the bases).** Let $C=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ act on $\mathbb Z_{109}^2$. Its action on the 110 lines fixes exactly the two eigenlines $\langle(1,10)\rangle$ and $\langle(1,98)\rangle$, and the other 108 lines form four orbits of length 27. If $U_C$ is a Clifford unitary realizing $C$, then $U_C$ maps the basis of each line $\ell$ to the basis of $C\ell$. So the 110 cyclic-Weyl bases at $d=109$ are the $U_C$-orbits of six seed bases, and for equal weights the frame operator commutes with conjugation by $U_C$.

## Setup and notation

**Weyl operators.** On $\mathbb C^d$ with basis $\{|j\rangle\}_{j\in\mathbb Z_d}$, let $\omega=e^{2\pi i/d}$, $X|j\rangle=|j+1\rangle$, $Z|j\rangle=\omega^j|j\rangle$, and $D(x)=X^{x_1}Z^{x_2}$ for $x\in\mathbb Z_d^2$. Then $D(x)D(y)=\omega^{x_2y_1}D(x+y)$ and $\operatorname{tr}D(x)=d\,\delta_{x,0}$. The $d^2$ operators $d^{-1/2}D(x)$ are an orthonormal basis of the $d\times d$ matrices under $\langle A,B\rangle=\operatorname{tr}(A^\dagger B)$. The traceless operators are spanned by $\{D(x):x\ne0\}$.

**Lines.** A vector $u$ is primitive if $\gcd(u_1,u_2,d)=1$. A line is a subgroup $\ell=\langle u\rangle=\{tu:t\in\mathbb Z_d\}$ with $u$ primitive. It has $d$ elements. For a prime $p$, $v_p$ is the $p$-adic valuation and $\varphi$ is Euler's function.

**Cyclic-Weyl bases and the frame operator.** For a line $\ell=\langle u\rangle$, let $\mathcal B_\ell$ be the eigenbasis of $D(u)$; Lemma 1 shows it is well defined. For $b\in\mathcal B_\ell$, let $P_b=|b\rangle\langle b|$. For positive weights $w=(w_\ell)$, the measurement map sends an operator $A$ to the data $\bigl(\sqrt{w_\ell}\,\operatorname{tr}(P_bA)\bigr)_{\ell,\,b\in\mathcal B_\ell}$. Its frame operator is

$$
\mathcal S_w=\sum_\ell w_\ell\sum_{b\in\mathcal B_\ell}|P_b\rangle\!\rangle\langle\!\langle P_b|,\qquad \mathcal S_w(A)=\sum_\ell w_\ell\sum_{b\in\mathcal B_\ell}\operatorname{tr}(P_bA)\,P_b .
$$

The condition number $\kappa_w$ is the ratio of the largest to the smallest singular value of the measurement map restricted to traceless operators. Equivalently, $\kappa_w^2=\lambda_{\max}/\lambda_{\min}$ for $\mathcal S_w$ on that subspace, which is invariant by Theorem 1(b). The trace part is fixed by normalization, so it is excluded. We write $\kappa(d)$ for equal weights. A measurement with $\kappa=1$ is called tight. Tight measurements are optimal for linear state reconstruction in a mean-square sense [Sco06], and $\kappa$ bounds how anisotropically data noise is amplified by linear inversion.

**Clifford unitaries.** A unitary $U$ realizes $A\in SL_2(\mathbb Z_d)$ if $UD(x)U^\dagger$ is a phase times $D(Ax)$ for all $x$. Such unitaries exist for every $A$. For odd $d$ an explicit formula is in [App05]. For the golden map $C$ this is the quantized cat map [HB80].

## Proof

**Lemma 1 (the bases depend only on the line).** Let $u$ be primitive. Then $D(u)$ has $d$ distinct eigenvalues, its eigenbasis depends only on $\ell=\langle u\rangle$, and the span of its eigenprojectors is $\operatorname{span}\{D(x):x\in\ell\}$. Distinct lines give distinct bases.

*Proof.* By the Weyl relation, $D(u)^t$ is a phase times $D(tu)$. For $0<t<d$, $tu\ne0$: if $d\mid tu_1$ and $d\mid tu_2$, then $d\mid t\gcd(u_1,u_2,d)=t$. Hence $\operatorname{tr}D(u)^t=0$ for $0<t<d$, and $D(u)^d=cI$ for some phase $c$. Pick $\lambda$ with $\lambda^d=c$. The eigenvalues of $\lambda^{-1}D(u)$ are $d$-th roots of unity $\omega^n$ with multiplicities $m_n$, and $\sum_nm_n\omega^{nt}=\operatorname{tr}(\lambda^{-1}D(u))^t$ equals $d$ for $t=0$ and $0$ for $0<t<d$. Fourier inversion gives $m_n=1$ for all $n$. A matrix with simple spectrum has its eigenprojectors spanning the algebra it generates, which is $\operatorname{span}\{D(u)^t\}=\operatorname{span}\{D(tu)\}$. Another generator of $\ell$ is $su$ with $s$ a unit, and $D(su)$ is a phase times $D(u)^s$, which has the same eigenvectors. Distinct lines have distinct spans $\operatorname{span}\{D(x):x\in\ell\}$, because the $D(x)$ are linearly independent. $\square$

**Lemma 2 (pinching).** $\sum_{b\in\mathcal B_\ell}|P_b\rangle\!\rangle\langle\!\langle P_b|$ maps $D(x)$ to $D(x)$ if $x\in\ell$ and to $0$ otherwise.

*Proof.* The $P_b$, $b\in\mathcal B_\ell$, are orthonormal in the Hilbert–Schmidt inner product, so the operator is the orthogonal projection onto their span. By Lemma 1 that span is $\operatorname{span}\{D(x):x\in\ell\}$, and the $D(x)$ are mutually orthogonal. $\square$

Theorem 1(b) follows by summing Lemma 2 over lines with weights.

**Lemma 3 (number of lines).** There are $\psi(d)$ lines.

*Proof.* By the Chinese remainder theorem, $u$ is primitive modulo $d$ iff it is primitive modulo each $N_j$. Modulo $p^e$ there are $p^{2e}-p^{2e-2}$ primitive vectors, so there are $J(d)=d^2\prod_{p\mid d}(1-p^{-2})$ primitive vectors modulo $d$. An element $tu$ of $\langle u\rangle$ is primitive iff $t$ is a unit: if a prime $p\mid\gcd(t,d)$ then $tu\equiv0 \pmod p$. Two lines sharing a primitive vector coincide. Hence each line contains exactly $\varphi(d)$ primitive vectors, the lines partition the primitive vectors, and the number of lines is $J(d)/\varphi(d)=d\prod_{p\mid d}(1+1/p)=\psi(d)$. $\square$

With Lemma 1 this proves Theorem 1(a).

**Lemma 4 (Chinese remainder factorization).** $n(x)=\prod_jn_j(x \bmod N_j)$, where $n_j$ counts lines of $\mathbb Z_{N_j}^2$.

*Proof.* The map $\ell\mapsto(\ell \bmod N_j)_j$ is a bijection from lines modulo $d$ to tuples of lines modulo the $N_j$. It is surjective because primitive generators chosen modulo each $N_j$ glue to a primitive vector modulo $d$. It is injective because $\langle u\rangle=\{x:\ x \bmod N_j\in\langle u \bmod N_j\rangle\ \text{for all } j\}$: if $x\equiv t_ju$ modulo each $N_j$, choose $t\equiv t_j$ modulo each $N_j$. Under this bijection, $x\in\ell$ iff $x \bmod N_j\in\ell \bmod N_j$ for every $j$. $\square$

**Lemma 5 (local count).** Let $d=p^e$. The zero label lies on all $\psi(p^e)$ lines. A label $x\ne0$ with $v=\min(v_p(x_1),v_p(x_2))$ lies on exactly $p^v$ lines.

*Proof.* Write $x=p^vy$ with $y$ primitive modulo $p^{e-v}$. If $x=tu$ with $u$ primitive, then $v_p(t)=v$ because $u$ is primitive, so $t=p^vs$ with $s$ a unit and $y\equiv su \pmod{p^{e-v}}$. Conversely, $u\equiv s^{-1}y \pmod{p^{e-v}}$ with $s$ a unit gives $p^vsu\equiv x$. So the lines through $x$ are those generated by primitive $u$ with $u\equiv s'y \pmod{p^{e-v}}$ for some unit $s'$. There are $\varphi(p^{e-v})$ choices of $s'$ modulo $p^{e-v}$, giving distinct vectors since $y$ is primitive. Each has $p^{2v}$ lifts modulo $p^e$, all primitive. This set of $\varphi(p^{e-v})p^{2v}$ primitive vectors is closed under unit multiples, and each line in it contributes $\varphi(p^e)$ of them. The number of lines is $\varphi(p^{e-v})p^{2v}/\varphi(p^e)=p^v$. $\square$

This count is the case $k=0$ of Albouy's Eq. (26) [Alb09]. Lemmas 4 and 5 prove Theorem 1(c).

**Proof of Theorem 1(d).** Let $x\ne0$. Each local factor satisfies $n_j\ge1$, and $n_j(y)\le p_j^{e_j-1}<\psi(N_j)$ for $y\ne0$. A primitive $x$, for example $x=(1,0)$, has every local factor equal to 1, so $\lambda_{\min}=1$. For the maximum, some component $x_j$ is nonzero because $x\ne0$. Replacing any other nonzero component by $0$ raises its factor from at most $p_j^{e_j-1}$ to $\psi(N_j)$. So the maximum has exactly one nonzero component $x_k$, which should have valuation $e_k-1$. Its value is $p_k^{e_k-1}\prod_{j\ne k}\psi(N_j)=p_k^{e_k-1}\psi(d/N_k)$, using that $\psi$ is multiplicative. Maximizing over $k$ gives the claim. $\square$

**Proof of Theorem 1(e).** Let $w$ be positive weights with minimum $w_{\min}$, attained at the line $\langle u_0\rangle$. The primitive label $u_0$ lies on exactly one line by part (c), so its eigenvalue is $w_{\min}$, and $\lambda_{\min}\le w_{\min}$. Fix $k$ attaining the maximum in (d) and let $X_k$ be the set of labels that vanish modulo $N_j$ for $j\ne k$ and have valuation exactly $e_k-1$ modulo $N_k$. Each $x\in X_k$ lies on $\kappa(d)^2$ lines, so its eigenvalue is at least $\kappa(d)^2w_{\min}$. Hence $\kappa_w^2\ge\kappa(d)^2w_{\min}/w_{\min}=\kappa(d)^2$. If equality holds, then for every $x\in X_k$ every line through $x$ has weight $w_{\min}$. Every line $\langle u\rangle$ meets $X_k$, at the point $(d/p_k)\,u$: this point vanishes modulo $N_j$ for $j\ne k$, and modulo $N_k$ it equals $(N_k/p_k)(d/N_k)u$, which has valuation $e_k-1$. So all weights equal $w_{\min}$. Conversely, equal weights give $\kappa(d)$ by (d). $\square$

**Proof of Corollary 2.** (i) $e=1$ gives $\kappa^2=\psi(1)=1$. For prime $d$ any two distinct lines $\ell\ne\ell'$ meet only in $0$. By Lemma 1, each $P_b$ with $b\in\mathcal B_\ell$ expands as $P_b=d^{-1}\sum_{x\in\ell}c_xD(x)$ with $\lvert c_x\rvert=1$, and similarly for $\ell'$. Since $\operatorname{tr}(D(x)D(y))\ne0$ only when $x+y=0$, which forces $x=y=0$, we get $\operatorname{tr}(P_bP_{b'})=1/d$, so the bases are mutually unbiased. This is the standard construction of a complete set of $d+1$ mutually unbiased bases from commuting classes of Weyl operators [Iva81, WF89, BBRV02]. (ii) For $s=1$ the formula is $p^{e-1}\psi(1)$. The multiplicity of $p^v$ is the number of labels of valuation $v$, which is $p^{2(e-v)}-p^{2(e-v-1)}$. (iii) If all $e_j=1$, then $p_j^{0}\psi(d/p_j)=\psi(d)/(p_j+1)$, which is largest for the smallest $p_j$. (iv) In $\mathbb Z_6^2=\mathbb Z_2^2\times\mathbb Z_3^2$ the local factors are $n_2(0)=3$, $n_3(0)=4$, and $1$ on nonzero labels. There are $3\cdot8=24$ labels with both components nonzero (eigenvalue 1), $8$ with only the $\mathbb Z_3$ component nonzero (eigenvalue 3), and $3$ with only the $\mathbb Z_2$ component nonzero (eigenvalue 4). (v) is the formula with $\psi(109^2)=11990$ and $109\,\psi(37)=109\cdot38=4142$. $\square$

**Proof of Proposition 3.** Let $Q=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$, so $C=Q^2$ and $C^n=\left(\begin{smallmatrix}F_{2n+1}&F_{2n}\\F_{2n}&F_{2n-1}\end{smallmatrix}\right)$, with $F_n$ the Fibonacci numbers. Using $F_{2n+1}-2F_{2n}=F_{2n-1}-F_{2n}=-F_{2n-2}$ gives $C^n=F_{2n}C-F_{2n-2}I$. Modulo 109, $(1,10)C=(12,11)\equiv12\,(1,10)$ and $(1,98)C=(100,99)\equiv100\,(1,98)$. Since $C$ is symmetric these are also the right eigenvectors, and 12 and 100 are the two roots of $x^2-3x+1$ modulo 109. A line is fixed by $C^n$ iff it is spanned by an eigenvector of $C^n$. If $F_{2n}\not\equiv0 \pmod{109}$, these are the eigenvectors of $C$. If $F_{2n}\equiv0$, then $C^n$ is scalar. Direct computation shows that, for $1\le m\le54$, $109\mid F_m$ only at $m=27$ and $m=54$. Since 27 is odd, $109\nmid F_{2n}$ for $1\le n\le26$, while $109\mid F_{54}$, so $C^{27}$ is scalar. Direct computation gives $C^{27}\equiv-I$ and $C^{54}\equiv I$. Hence the stabilizer in $\langle C\rangle$ of any non-eigenline is $\langle C^{27}\rangle$, of index 27, so each such orbit has length 27, and the 108 non-eigenlines form 4 orbits. If $U_C$ realizes $C$, then $U_CD(u)U_C^\dagger$ is a phase times $D(Cu)$, so $U_C$ maps eigenvectors of $D(u)$ to eigenvectors of $D(Cu)$, that is, $U_C\mathcal B_\ell=\mathcal B_{C\ell}$. Conjugation by $U_C$ therefore permutes the terms of $\mathcal S_w$ when the weights are equal. $\square$

## Checks and worked examples

| $d$ | bases $\psi(d)$ | traceless eigenvalues | $\kappa^2$ |
| ---: | ---: | --- | ---: |
| 6 | 12 | 1 (24), 3 (8), 4 (3) | 4 |
| 10 | 18 | | 6 |
| 12 | 24 | | 8 |
| 15 | 24 | | 6 |
| 18 | 36 | | 12 |
| 20 | 36 | | 12 |
| 109 | 110 | 1 (11880) | 1 |
| $109^2$ | 11990 | 1, 109 | 109 |
| $109^e$ | $109^e+109^{e-1}$ | $109^v$, $0\le v\le e-1$ | $109^{e-1}$ |
| $37\cdot109^2$ | $38\cdot11990=455620$ | | 11990 |

**Reading the base-109 rows.** At $d=109^e$, a label whose lowest nonzero base-109 digit is in position $v$ is seen by $109^v$ bases. The labels of valuation $e-1$ are seen by $109^{e-1}$ bases each, while a primitive label is seen by exactly one, which gives the penalty $\kappa=109^{(e-1)/2}$. Changing the clock cannot remove it: for equal weights the spectrum is invariant under every Clifford relabeling of the lines. The penalty belongs to this measurement family. Over the field $\mathbb F_{109^e}$ the complete set of $109^e+1$ mutually unbiased bases is tight [WF89].

**Computational checks.** The reproduction script at the end of this section gives the following results.

1. For every $d=2,\dots,60$, counting lines through every label confirms that there are $\psi(d)$ lines, that the product formula (c) holds at every label, that the smallest traceless eigenvalue is 1, and that the largest equals the formula in (d). No dimension fails.
2. The frame operator built from numerically diagonalized $D(u)$ at $d=6,9,12$ is diagonal in the Weyl basis to $1.5\times10^{-14}$, with traceless spectra $[1,4]$, $[1,3]$ and $[1,8]$.
3. Among 200 random positive weightings at each of $d=6,12,18$, the best $\kappa_w^2$ found was $5.54$, $16.2$ and $24.4$, against the uniform values 4, 8 and 12.
4. The golden clock at $d=109$ has line orbits of sizes $\{1,1,27,27,27,27\}$, and it fixes $\langle(1,10)\rangle$ and $\langle(1,98)\rangle$.

At $d=109^2$, the same orbit computation, not included in the script, gives 2 fixed lines, 8 orbits of length 27 and 4 orbits of length $2943=27\cdot109$. This was computed, not proved here.

### Reproduction script

Python 3 with numpy. It runs in about a second.

```python
# Checks for "Cyclic-Weyl tomography in every dimension". Python 3 + numpy, a few seconds.
import math
from collections import Counter
import numpy as np

def factor(n):
    f, p = {}, 2
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    return f

def psi(n):
    r = n
    for p in factor(n):
        r = r * (p + 1) // p
    return r

def kappa2(d):
    return max(p**(e - 1) * psi(d // p**e) for p, e in factor(d).items())

def lines(d):
    seen, out = set(), []
    for a in range(d):
        for b in range(d):
            if math.gcd(math.gcd(a, b), d) == 1:
                S = frozenset(((t*a) % d, (t*b) % d) for t in range(d))
                if S not in seen:
                    seen.add(S); out.append(S)
    return out

# 1. Counting: number of lines, lines through each label, the product formula and kappa^2.
bad = []
for d in range(2, 61):
    L = lines(d); n = Counter(x for S in L for x in S)
    def local(x, p, e):
        N = p**e; y = (x[0] % N, x[1] % N)
        if y == (0, 0):
            return psi(N)
        v = 0
        while y[0] % p == 0 and y[1] % p == 0:
            y = (y[0] // p, y[1] // p); v += 1
        return p**v
    prod_ok = all(n[(a, b)] == math.prod(local((a, b), p, e) for p, e in factor(d).items())
                  for a in range(d) for b in range(d))
    tl = [n[(a, b)] for a in range(d) for b in range(d) if (a, b) != (0, 0)]
    if len(L) != psi(d) or not prod_ok or min(tl) != 1 or max(tl) != kappa2(d):
        bad.append(d)
print("d = 2..60, failures of the counting statements:", bad)
print("(d, psi(d), kappa^2):", [(d, psi(d), kappa2(d)) for d in (6, 10, 12, 15, 18, 20, 109, 109**2, 37*109**2)])

# 2. Frame operator from actual eigenbases (traceless block), d = 6, 9, 12.
for d in (6, 9, 12):
    om = np.exp(2j*np.pi/d); X = np.roll(np.eye(d), 1, axis=0); Z = np.diag(om**np.arange(d))
    Dw = lambda a, b: np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b)
    S = np.zeros((d*d, d*d), complex)
    for line in lines(d):
        a, b = next((a, b) for (a, b) in line if math.gcd(math.gcd(a, b), d) == 1)
        Q, _ = np.linalg.qr(np.linalg.eig(Dw(a, b))[1])
        for i in range(d):
            P = np.outer(Q[:, i], Q[:, i].conj()).reshape(-1); S += np.outer(P, P.conj())
    B = np.array([Dw(a, b).reshape(-1)/np.sqrt(d) for a in range(d) for b in range(d) if (a, b) != (0, 0)]).T
    M = B.conj().T @ S @ B; ev = np.linalg.eigvalsh((M + M.conj().T)/2)
    print(f"d={d}: traceless spectrum min {ev.min():.12f} max {ev.max():.12f}, off-diagonal {np.abs(M - np.diag(np.diag(M))).max():.1e}")

# 3. Random positive weights are never better than uniform (exact formula of Theorem 1(b)).
rng = np.random.default_rng(0)
for d in (6, 12, 18):
    L = lines(d); idx = {S: i for i, S in enumerate(L)}
    through = {}
    for S in L:
        for x in S:
            through.setdefault(x, []).append(idx[S])
    worst = np.inf
    for _ in range(200):
        w = rng.uniform(0.2, 1.0, len(L))
        lam = [w[through[x]].sum() for x in through if x != (0, 0)]
        worst = min(worst, max(lam)/min(lam))
    print(f"d={d}: kappa^2 uniform = {kappa2(d)}, best of 200 random weightings = {worst:.4f}")

# 4. Golden clock C = [[2,1],[1,1]] acting on the 110 lines at d = 109.
d = 109
def act(p):
    a, b = (2*p[0] + p[1]) % d, (p[0] + p[1]) % d
    return (1, b*pow(a, -1, d) % d) if a else (0, 1)
pts = [(1, b) for b in range(d)] + [(0, 1)]
seen, sizes = set(), Counter()
for p in pts:
    if p in seen:
        continue
    q, k = p, 0
    while True:
        seen.add(q); q = act(q); k += 1
        if q == p:
            break
    sizes[k] += 1
print("C on the 110 lines mod 109: orbit sizes", dict(sorted(sizes.items())), "; fixed lines (1,10), (1,98):", act((1, 10)) == (1, 10), act((1, 98)) == (1, 98))
```

Expected output: no failures, the table values, traceless spectra $[1,4]$, $[1,3]$, $[1,8]$, random weightings all above the uniform $\kappa^2$, and orbit sizes `{1: 2, 27: 4}`.

## Scope and remarks

**Scope.** The optimization in Theorem 1(e) is over weightings of this one family of bases. It does not compare with other measurement families. For prime powers, the finite-field family is tight and therefore better. For dimensions that are not prime powers, no complete set of mutually unbiased bases is known in general, and we make no claim about other families. The spectrum is exact for the ideal measurement. Statistical error, finite sampling and noise are not treated.

**Relation to known results.** The prime case is classical [Iva81, WF89, BBRV02]. For prime powers, the count of lines through a point is the case $k=0$ of [Alb09, Eq. (26)]. The prime-power spectrum, $\kappa=p^{(e-1)/2}$ and the uniqueness of uniform weights are proved in [LB, Thm. 4.9]. Shalaby and Vourdas [SV12] study the bases attached to maximal lines of $\mathbb Z_d\times\mathbb Z_d$ in general $d$ under the name weak mutually unbiased bases, and they relate them to the phase-space geometry. Chaturvedi, Ghosh, Parthasarathy and Singh [CGPS21] construct tomographic measurements from maximal abelian subsets of the Weyl basis, including tensor-product constructions in composite dimensions. We have not checked whether their results contain the spectrum of Theorem 1 in composite dimensions. We did not find the every-dimension formula for $\kappa(d)$, its Chinese-remainder form, or the uniqueness of uniform weights in composite dimensions in the sources listed here. The search was not exhaustive.

**Mixed dimensions.** A coprime factor is not free. At $d=37\cdot109^2$, the labels that vanish modulo $109^2$ and are nonzero modulo 37 are seen by $\psi(109^2)=11990$ bases each. That exceeds the 109-tower term $109\,\psi(37)=4142$, so the condition number is set by the interaction between the factors and not by the deepest digit of the prime-power factor.

## References

- [Alb09] O. Albouy, "The isotropic lines of $\mathbb Z_d^2$," J. Phys. A 42, 072001 (2009). arXiv:0809.3220.
- [App05] D. M. Appleby, "SIC-POVMs and the extended Clifford group," J. Math. Phys. 46, 052107 (2005). arXiv:quant-ph/0412001.
- [BBRV02] S. Bandyopadhyay, P. O. Boykin, V. Roychowdhury, F. Vatan, "A new proof for the existence of mutually unbiased bases," Algorithmica 34, 512 (2002). arXiv:quant-ph/0103162.
- [CGPS21] S. Chaturvedi, S. Ghosh, K. R. Parthasarathy, A. I. Singh, "Optimal quantum tomography with constrained elementary measurements arising from unitary bases," Rev. Math. Phys. (2021), doi:10.1142/S0129055X21300053. arXiv:1411.0152.
- [HB80] J. H. Hannay, M. V. Berry, "Quantization of linear maps on a torus – Fresnel diffraction by a periodic grating," Physica D 1, 267 (1980).
- [LB] linearization-boundary, GitHub repository [JHollenb/linearization-boundary](https://github.com/JHollenb/linearization-boundary/tree/tower-paper) (branch `tower-paper`), Theorem 4.9: the prime-power case.
- [Iva81] I. D. Ivanović, "Geometrical description of quantal state determination," J. Phys. A 14, 3241 (1981).
- [Sco06] A. J. Scott, "Tight informationally complete quantum measurements," J. Phys. A 39, 13507 (2006). arXiv:quant-ph/0604049.
- [SV12] M. Shalaby, A. Vourdas, "Weak mutually unbiased bases," J. Phys. A 45, 052001 (2012). arXiv:1203.0861.
- [WF89] W. K. Wootters, B. D. Fields, "Optimal state-determination by mutually unbiased measurements," Ann. Phys. 191, 363 (1989).
