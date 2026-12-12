# A return-fidelity law for $\mathrm{SL}_2(\mathbb Z)$ in the Weil representation modulo $p^e$

## Abstract

Let $p$ be an odd prime, $N=p^e$, and let $\gamma\in\mathrm{SL}_2(\mathbb Z)$ have infinite order. Let $h$ be the order of $\gamma$ modulo $p$ and $k=v_p(\gamma^h-I)$, so that $\gamma^h=I+p^kA$ with $A\not\equiv0\pmod p$. Let $U_\gamma$ be the unitary on $\mathbb C^N$ that implements $\gamma$ on the Weyl operators (the Weil representation of $\mathrm{SL}_2(\mathbb Z/N)$, unique up to a phase). We prove that if $A_{12}\not\equiv0\pmod p$, then the returns $\psi_j=U_\gamma^{hj}|x\rangle$ of any position state satisfy
$$
|\langle\psi_j|\psi_{j'}\rangle|^2=p^{-(e-s)},\qquad s=\min\{e,\;k+v_p(j'-j)\},
$$
and that $A_{12}\not\equiv0\pmod p$ holds automatically when the upper-right entry of $\gamma$ is a unit modulo $p$. Without that hypothesis the law can fail for position states, but it holds for the start state $U_g|x\rangle$ for a suitable $g\in\mathrm{SL}_2(\mathbb Z)$. Along the way we record three classical facts in the form used: the order of $\gamma$ modulo $p^m$ is $hp^{\max(0,m-k)}$; when $h$ is even the half-period is $-I$ at every level and its lift is the parity operator; and the reductions of infinite-order elements fall into three types (split, non-split, null) with periods dividing $p-1$, dividing $p+1$, or equal to $1,2,p,2p$. For the cat map $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ at $p=109$ this gives $h=54$, $k=1$, $C^{27\cdot109^{e-1}}\equiv-I\pmod{109^e}$, and the fidelity law with $k=1$ at every depth $e$.

## Problem

The quantized cat map and its relatives are unitary lifts of hyperbolic (or parabolic, or elliptic) elements of $\mathrm{SL}_2(\mathbb Z)$ acting on $\mathbb C^N$. Modulo $N=p^e$, a matrix $\gamma$ of infinite order returns to the identity only after $hp^{e-k}$ steps, but it already returns modulo $p$ after $h$ steps. The question is how close the state $U_\gamma^{h j}|x\rangle$ is to $U_\gamma^{hj'}|x\rangle$: how much of the "hidden" return, invisible modulo $p$ but visible modulo $p^e$, is seen by the overlap of two quantum states. We give an exact closed formula, identify the hypothesis on the start state under which it holds, and show that the hypothesis is needed.

## Main result

**Notation.** $p$ is an odd prime, $e\ge1$, $N=p^e$, $R=\mathbb Z/N$, $\omega=e^{2\pi i/N}$, and $2^{-1}$ is taken in $R$. On $\mathbb C^N$ with basis $|z\rangle$, $z\in R$, the Weyl operators are
$$
D(q,m)|z\rangle=\omega^{m(z+q/2)}|z+q\rangle,\qquad (q,m)^{\mathsf T}\in R^2 .
$$
For $G\in\mathrm{SL}_2(R)$ a unitary $U_G$ *implements* $G$ if $U_GD(v)U_G^\dagger=D(Gv)$ for all $v\in R^2$. For an integer matrix $M\ne I$, $v_p(M-I)$ is the largest $k$ with $M\equiv I\pmod{p^k}$, and $v_p(0)=\infty$.

**Standing hypotheses (H).** $\gamma=\left(\begin{smallmatrix}\alpha&\beta\\ \gamma_{21}&\delta\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbb Z)$ has infinite order; $h\ge1$ is its order modulo $p$; $k=v_p(\gamma^h-I)$ (finite, since $\gamma^h\ne I$, and $\ge1$); $A$ is the integer matrix with $\gamma^h=I+p^kA$; and $N_m=h\,p^{\max(0,m-k)}$ for $m\ge1$.

**Theorem 1 (orders and digits; classical).** Under (H):

1. For $m=p^vu\neq0$ with $p\nmid u$, $\gamma^{hm}\equiv I+p^{k+v}u\,A\pmod{p^{k+v+1}}$.
2. The order of $\gamma$ modulo $p^m$ is $N_m$, for every $m\ge1$.

**Theorem 2 (the sign).** Under (H):

1. $-I\in\langle\gamma\bmod p\rangle$ if and only if $h$ is even. In that case $\gamma^{N_m/2}\equiv-I\pmod{p^m}$ for every $m\ge1$. If $h$ is odd, no power of $\gamma$ is $\equiv-I$ modulo any $p^m$.
2. Let $\Pi|z\rangle=|-z\rangle$. Then $\Pi$ implements $-I$ and commutes with every $U_\gamma$. If $h$ is even, $U_\gamma^{N_e/2}=c\,\Pi$ for a phase $c$.

**Theorem 3 (return fidelity).** Assume (H). There is a unitary $U_\gamma$ implementing $\gamma\bmod N$, unique up to a phase.

1. *(Criterion.)* $A\not\equiv0\pmod p$, and if $\beta\not\equiv0\pmod p$ then $A_{12}\not\equiv0\pmod p$.
2. *(Position start; hypothesis $A_{12}\not\equiv0\pmod p$.)* Suppose $A_{12}\not\equiv0\pmod p$. For $x\in R$ put $\psi_j=U_\gamma^{hj}|x\rangle$, $j\in\mathbb Z$. Then for all $j\ne j'$
$$
F(j,j'):=|\langle\psi_j|\psi_{j'}\rangle|^2=p^{-(e-s)},\qquad s=\min\{e,\;k+v_p(j'-j)\}.\tag{1}
$$
Moreover the position distribution of $\psi_j$ is uniform on the $p^{e-s_j}$ residues $z\equiv x\pmod{p^{s_j}}$, $s_j=\min\{e,k+v_p(j)\}$.
3. *(Adapted start; no hypothesis on $A_{12}$.)* There is $g\in\mathrm{SL}_2(\mathbb Z)$ such that the states $U_\gamma^{hj}U_g|x\rangle$ satisfy (1) for every $x\in R$. If $\beta\not\equiv0\pmod p$, $g=I$ works.

The hypothesis $A_{12}\not\equiv0\pmod p$ in part 2 cannot be dropped: see Example 7.

**Corollary 4 (the cat map).** Let $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ and $h_p$ its order modulo $p$. The upper-right entry of $C$ is $1$, so by Theorem 3.1 the hypothesis $A_{12}\not\equiv0\pmod p$ holds at every odd prime, and (1) holds from every position state with $k=k_p=v_p(F_{2h_p})$, where $F_n$ is the $n$-th Fibonacci number. For $p\ne5$, $k_p=v_p(F_{p-(5/p)})$, which is $1$ unless $p$ is a Wall–Sun–Sun prime; none is known. At $p=109$: $h=54$, $k=1$, the order modulo $109^e$ is $54\cdot109^{e-1}$, $C^{27\cdot109^{e-1}}\equiv-I\pmod{109^e}$, $U_C^{27\cdot109^{e-1}}=c\,\Pi$, and $F(j,j')=109^{-(e-s)}$ with $s=\min\{e,1+v_{109}(j'-j)\}$.

**Theorem 5 (three types; classical).** Assume (H) and put $t=\mathrm{tr}\,\gamma$, $\Delta=t^2-4$.

- *Split*, $\left(\frac\Delta p\right)=1$: $\gamma\bmod p$ is diagonalizable over $\mathbb F_p$ with eigenvalues $\lambda^{\pm1}$, and $h=\mathrm{ord}(\lambda)$ divides $p-1$.
- *Non-split*, $\left(\frac\Delta p\right)=-1$: the eigenvalues are $\lambda,\lambda^p=\lambda^{-1}\in\mathbb F_{p^2}\setminus\mathbb F_p$, and $h$ divides $p+1$.
- *Null*, $p\mid\Delta$: $\gamma\equiv\varepsilon(I+\nu)\pmod p$ with $\varepsilon=\pm1$ and $\nu^2\equiv0$; $h\in\{1,2\}$ if $\nu\equiv0$, and otherwise $h=p$ for $\varepsilon=1$ and $h=2p$ for $\varepsilon=-1$.

For $p\ge5$ each maximal value $p-1$, $p$, $2p$, $p+1$ is attained by an infinite-order element; for $p=3$ the split type does not occur. In every type Theorems 1–3 apply unchanged: the type constrains $h$, and hence whether there is a sign ($h$ even), but not the per-digit structure or the law (1).

**Proposition 6 (finite order is never hidden at odd $p$; Minkowski).** If $\delta\in\mathrm{GL}_n(\mathbb Z)$ has finite order and $\delta\equiv I\pmod p$ for an odd prime $p$, then $\delta=I$. In particular $-I$ and the elliptic elements of $\mathrm{SL}_2(\mathbb Z)$ (orders 3, 4, 6) act nontrivially modulo every odd $p$, in contrast with the infinite-order elements of Theorem 1, which have a nontrivial power $\equiv I\pmod{p^m}$ for every $m$.

## Setup and notation

Elementary facts about the Weyl operators, for odd $N$:

- **(W1)** $\langle z|D(q,m)|z\rangle=0$ if $q\ne0$, and $=\omega^{mz}$ if $q=0$.
- **(W2)** $|x\rangle\langle x|=N^{-1}\sum_{m\in R}\omega^{-mx}D(0,m)$.
- **(W3)** An operator commuting with $X=D(1,0)$ and $Z=D(0,1)$ is a scalar.
- **(W4)** If $D(v)=c\,D(w)$ for a scalar $c$, then $v=w$.
- **(W5)** $D(v)^n=D(nv)$ for $n\in\mathbb Z$.

*Proofs.* (W1): $D(q,m)$ maps $|z\rangle$ to a multiple of $|z+q\rangle$. (W2): both sides are diagonal with entry $N^{-1}\sum_m\omega^{m(z-x)}=\delta_{zx}$. (W3): $Z$ has the $N$ distinct eigenvalues $\omega^z$, so a commuting operator is diagonal, and commuting with $X$ makes the diagonal constant. (W4): compare which basis vector $|z\rangle$ is sent to, then compare phases. (W5): $D(q,m)^n|z\rangle=\omega^{m\sum_{i=0}^{n-1}(z+iq+q/2)}|z+nq\rangle=\omega^{nm(z+nq/2)}|z+nq\rangle$ for $n\ge0$, and $D(v)D(-v)=I$ by direct substitution, which gives $n<0$. ∎

**Lemma A (lifting).** Let $p$ be odd, $k\ge1$, and $M=I+p^kX$ with $X$ an integer matrix.

1. $M^p\equiv I+p^{k+1}X\pmod{p^{k+2}}$.
2. $M^u\equiv I+up^kX\pmod{p^{k+1}}$ for every integer $u\ge0$, and for every $u\in\mathbb Z$ if $M\in\mathrm{SL}_2(\mathbb Z)$.

*Proof.* (1) $M^p=\sum_i\binom pi p^{ik}X^i$; the terms $i=0,1$ give $I+p^{k+1}X$; for $2\le i\le p-1$, $p\mid\binom pi$ and $1+ik\ge k+2$; for $i=p$, $pk\ge3k\ge k+2$. (2) Terms with $i\ge2$ are divisible by $p^{2k}$. If $\det M=1$, then $p^k\mathrm{tr}X=-p^{2k}\det X$, and Cayley–Hamilton gives $M^{-1}=(\mathrm{tr}M)I-M\equiv I-p^kX\pmod{p^{k+1}}$; apply the case $u\ge0$ to $M^{-1}$. ∎

The case $p=2$, $k=1$ fails: $-I=I+2(-I)$ has $(-I)^2=I$.

**Lemma B (existence and uniqueness of $U_G$).** Let $\widehat L|z\rangle=\omega^{z^2/2}|z\rangle$ and $\mathcal F|z\rangle=N^{-1/2}\sum_k\omega^{-kz}|k\rangle$. Then $\widehat L$ implements $\Lambda=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$ and $\mathcal F$ implements $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Every $G\in\mathrm{SL}_2(\mathbb Z)$ is implemented by a product of $\widehat L^{\pm1}$ and $\mathcal F^{\pm1}$, and two implementations of $G\bmod N$ differ by a phase.

*Proof.* $\widehat LD(q,m)\widehat L^{-1}|z\rangle=\omega^{-z^2/2+m(z+q/2)+(z+q)^2/2}|z+q\rangle=\omega^{(m+q)(z+q/2)}|z+q\rangle$, so $\widehat L$ implements $\Lambda$. A direct computation gives $\mathcal FX\mathcal F^\dagger=Z^{-1}$ and $\mathcal FZ\mathcal F^\dagger=X$, so $\mathcal FD(q,m)\mathcal F^\dagger=\omega^{qm/2}Z^{-q}X^m=D(m,-q)=D(J(q,m)^{\mathsf T})$. Products of implementing unitaries implement products. $J^{-1}$ and $J^{-1}\Lambda^{-1}J=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ generate $\mathrm{SL}_2(\mathbb Z)$ [Se73, Ch. VII, Thm. 2], so $J$ and $\Lambda$ do. If $U,U'$ implement the same $G$, then $U^\dagger U'$ commutes with $X$ and $Z$ and is a scalar by (W3). ∎

**Lemma C (position law).** Let $G=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\mathrm{SL}_2(R)$, $U_G$ implement $G$, and $g=\gcd(b,N)$. For $x,z\in R$,
$$
|\langle z|U_G|x\rangle|^2=\begin{cases}g/N,&z\equiv ax\pmod g,\\0,&\text{otherwise.}\end{cases}
$$

*Proof.* By (W2) and covariance, $U_G|x\rangle\langle x|U_G^\dagger=N^{-1}\sum_m\omega^{-mx}D(bm,dm)$. By (W1) the diagonal entry at $z$ of $D(bm,dm)$ is $0$ unless $bm\equiv0\pmod N$, and then it is $\omega^{dmz}$. Those $m$ are $m=(N/g)\ell$, $0\le\ell<g$, so $|\langle z|U_G|x\rangle|^2=N^{-1}\sum_{\ell<g}e^{2\pi i\ell(dz-x)/g}$, which is $g/N$ if $dz\equiv x\pmod g$ and $0$ otherwise. Since $g\mid b$, $ad\equiv1\pmod g$, so $dz\equiv x\iff z\equiv ax\pmod g$. ∎

## Proof

### Theorem 1

(1) By induction on $r\ge0$, $\gamma^{hp^r}=I+p^{k+r}B_r$ with $B_r\equiv A\pmod p$: $B_0=A$, and Lemma A(1) with exponent $k+r$ gives $B_{r+1}\equiv B_r$. Then for $m=p^vu$, Lemma A(2) applied to $\gamma^{hp^v}\in\mathrm{SL}_2(\mathbb Z)$ gives $\gamma^{hm}\equiv I+up^{k+v}B_v\equiv I+p^{k+v}uA\pmod{p^{k+v+1}}$.

(2) If $\gamma^n\equiv I\pmod{p^m}$ then $\gamma^n\equiv I\pmod p$, so $n=hm'$. For $m'=p^vu\ne0$, part (1) and $A\not\equiv0$ show $\gamma^{hm'}\equiv I\pmod{p^m}$ if and only if $k+v\ge m$. The least positive such $m'$ is $p^{\max(0,m-k)}$. ∎

### Theorem 2

(1) If $g\in\mathrm{SL}_2(\mathbb F_p)$ has $g^2=I$ and $g\neq\pm I$, its eigenvalues are $1$ and $-1$ and $\det g=-1$, a contradiction. So if $h$ is even, $\gamma^{h/2}\equiv-I\pmod p$ (it is $\not\equiv I$ and squares to $I$). Conversely, if $\gamma^n\equiv-I$ then $h\mid2n$ and $h\nmid n$, so $h$ is even. For the lift, write $\gamma^{h/2}=-(I+p^{k'}Y)$ with $Y\not\equiv0\pmod p$ ($k'$ is finite because $\gamma$ has infinite order). Then $\gamma^h=I+2p^{k'}Y+p^{2k'}Y^2$, and since $2Y\not\equiv0\pmod p$, $k'=k$. Iterating Lemma A(1), $(I+p^kY)^{p^r}\equiv I\pmod{p^{k+r}}$, so $\gamma^{(h/2)p^r}=(-1)^{p^r}(I+p^kY)^{p^r}\equiv-I\pmod{p^{k+r}}$. Taking $r=\max(0,m-k)$ gives $\gamma^{N_m/2}\equiv-I\pmod{p^m}$. If $h$ is odd, no power of $\gamma$ is $-I$ modulo $p$.

(2) $\Pi D(q,m)\Pi^{-1}|z\rangle=\Pi D(q,m)\Pi|z\rangle=\Pi D(q,m)|-z\rangle=\omega^{m(-z+q/2)}|z-q\rangle=D(-q,-m)|z\rangle$, so $\Pi$ implements $-I$. $\Pi$ commutes with $\widehat L$ (as $(-z)^2=z^2$) and with $\mathcal F$ (as $\mathcal F|-z\rangle=\Pi\mathcal F|z\rangle$), hence, by Lemma B, with every $U_\gamma$ up to the phase ambiguity, which does not affect commutation. If $h$ is even, part (1) gives $\gamma^{N_e/2}\equiv-I\pmod{p^e}$, so $U_\gamma^{N_e/2}$ and $\Pi$ implement the same element and differ by a phase (Lemma B). ∎

### Theorem 3

Existence and uniqueness of $U_\gamma$ is Lemma B.

(1) $A\not\equiv0$ by the definition of $k$. From $\det(I+p^kA)=1$, $\mathrm{tr}A=-p^k\det A\equiv0\pmod p$. Since $\gamma^h$ commutes with $\gamma$, so does $A$. Suppose $A_{12}\equiv0\pmod p$. Then $\bar A=A\bmod p=\left(\begin{smallmatrix}a_0&0\\c_0&-a_0\end{smallmatrix}\right)\ne0$. If $a_0\ne0$, $\bar Ae_2=-a_0e_2$, and the $(-a_0)$-eigenspace is the line $\mathbb F_pe_2$ (the eigenvalues $\pm a_0$ are distinct as $p$ is odd). If $a_0=0$, then $c_0\ne0$ and $\ker\bar A=\mathbb F_pe_2$. In both cases $\gamma\bmod p$, which commutes with $\bar A$, preserves $\mathbb F_pe_2$, so $\gamma e_2=(\beta,\delta)^{\mathsf T}$ has $\beta\equiv0\pmod p$.

(2) Since $U_\gamma$ is unitary, $\langle\psi_j|\psi_{j'}\rangle=\langle x|U_\gamma^{h(j'-j)}|x\rangle$, so it suffices to compute $|\langle z|U_\gamma^{hm}|x\rangle|^2$ for $m\ne0$; $U_\gamma^{hm}$ implements $\gamma^{hm}\bmod N$. Write $m=p^vu$ with $p\nmid u$. If $k+v\ge e$, then $\gamma^{hm}\equiv I\pmod{p^e}$ by Theorem 1(1), so $U_\gamma^{hm}$ is a scalar (W3), the position distribution is concentrated at $x$, and the fidelity is $1=p^{-(e-e)}$. If $k+v<e$, Theorem 1(1) gives, for $\gamma^{hm}=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, $a\equiv1\pmod{p^{k+v}}$ and $b\equiv p^{k+v}uA_{12}\pmod{p^{k+v+1}}$. Since $u$ and $A_{12}$ are units modulo $p$, $v_p(b)=k+v<e$, so $\gcd(b,N)=p^{k+v}$. Lemma C gives probability $p^{k+v}/p^e$ on each $z\equiv ax\equiv x\pmod{p^{k+v}}$ and zero elsewhere. This is the position statement, and taking $z=x$ and $m=j'-j$ gives (1).

(3) $\bar A$ is nonzero with trace zero, so it is not a scalar matrix ($cI$ with $2c=0$ forces $c=0$). Hence some $w\in\mathbb F_p^2$ is not an eigenvector of $\bar A$. Since $\mathrm{SL}_2(\mathbb Z)\to\mathrm{SL}_2(\mathbb F_p)$ is onto, there is $g\in\mathrm{SL}_2(\mathbb Z)$ whose second column reduces to $w$. Then $\gamma'=g^{-1}\gamma g$ has the same $h$ and $k$, and $\gamma'^h=I+p^kA'$ with $A'=g^{-1}Ag$. As $A'e_2=g^{-1}\bar Aw\notin\mathbb F_p\,g^{-1}w=\mathbb F_pe_2$, $A'_{12}\not\equiv0$. The unitary $U_g^\dagger U_\gamma U_g$ implements $\gamma'$, so it is $U_{\gamma'}$ up to a phase, and $|\langle x|U_g^\dagger U_\gamma^{hm}U_g|x\rangle|=|\langle x|U_{\gamma'}^{hm}|x\rangle|$. Part (2) for $\gamma'$ gives (1) for the states $U_\gamma^{hj}U_g|x\rangle$. If $\beta\not\equiv0$, part (1) gives $A_{12}\not\equiv0$, so $g=I$ works. ∎

### Corollary 4

The upper-right entry of $C$ is $1$, so Theorem 3(1) gives $A_{12}\not\equiv0\pmod p$. By induction, $C^t=\left(\begin{smallmatrix}F_{2t+1}&F_{2t}\\F_{2t}&F_{2t-1}\end{smallmatrix}\right)$, so $p^kA_{12}=F_{2h_p}$ and $k_p=v_p(F_{2h_p})$. For $p\ne5$, let $\alpha(p)$ be the least $n\ge1$ with $p\mid F_n$. Then $\alpha(p)\mid2h_p$ (since $C^{h_p}\equiv I$ forces $F_{2h_p}\equiv0$), $\alpha(p)\mid p-\left(\frac5p\right)$, and $p\nmid 2h_p$ because $h_p\mid p\pm1$ (Theorem 5, as $p\nmid\Delta=5$). The classical valuation law $v_p(F_n)=v_p(F_{\alpha(p)})+v_p(n/\alpha(p))$ for $\alpha(p)\mid n$ [Le95] then gives $v_p(F_{2h_p})=v_p(F_{\alpha(p)})=v_p(F_{p-(5/p)})$. By definition, $p$ is a Wall–Sun–Sun prime when this valuation exceeds $1$ [Wa60; SS92]. At $p=109$ the values $h=54$, $k=1$ are a finite computation (Checks); the remaining statements are Theorems 1–3 with these values, using $h/2=27$. ∎

### Theorem 5

If $p\nmid\Delta$, the characteristic polynomial $x^2-tx+1$ has two distinct roots with product $1$. They lie in $\mathbb F_p$ when $\Delta$ is a square, and otherwise in $\mathbb F_{p^2}$, where Frobenius swaps them, so $\lambda^p=\lambda^{-1}$ and $\lambda^{p+1}=1$. In both cases $\gamma\bmod p$ is diagonalizable over $\overline{\mathbb F}_p$ and its order is the order of $\lambda$. If $p\mid\Delta$, then $(t-2)(t+2)\equiv0$, so $t\equiv2\varepsilon$ for a unique $\varepsilon=\pm1$, and Cayley–Hamilton gives $(\gamma-\varepsilon I)^2\equiv0$. With $\nu=\varepsilon\gamma-I$, $\gamma^n\equiv\varepsilon^n(I+n\nu)$, which gives the stated $h$.

*Maximal values for $p\ge5$.* Split: take a primitive root $g$ modulo $p$ ($g\ne g^{-1}$ since $p\ge5$) and an integer $t\ge3$ with $t\equiv g+g^{-1}\pmod p$; the companion matrix $\left(\begin{smallmatrix}t&-1\\1&0\end{smallmatrix}\right)$ has eigenvalues $g^{\pm1}$ modulo $p$, so $h=p-1$, and infinite order because $|t|\ge3$ gives a real eigenvalue of modulus $>1$. Non-split: the norm-one subgroup of $\mathbb F_{p^2}^\times$ is cyclic of order $p+1$; a generator $\lambda$ is not in $\mathbb F_p$ (the norm-one elements of $\mathbb F_p^\times$ are $\pm1$), and the companion matrix with $t\ge3$, $t\equiv\lambda+\lambda^p$, has $h=p+1$. Null: $\pm\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ give $h=p$ and $2p$. At $p=3$, $\mathbb F_3^\times=\{\pm1\}$, so a split $\lambda$ would equal $\lambda^{-1}$, forcing $p\mid\Delta$.

Theorems 1–3 use only (H), so they apply in every type. ∎

### Proposition 6

If $\delta\ne I$, replace it by a power of prime order $\ell$ that is still $\ne I$ and $\equiv I\pmod p$. Write $\delta=I+p^kX$ with $k\ge1$ and $X\not\equiv0\pmod p$. If $\ell\ne p$, $\delta^\ell\equiv I+\ell p^kX\not\equiv I\pmod{p^{k+1}}$ (Lemma A(2), which holds for $n\times n$ matrices with $u\ge0$). If $\ell=p$, Lemma A(1) (whose proof does not use $n=2$) gives $\delta^p\not\equiv I\pmod{p^{k+2}}$. Either way $\delta^\ell\ne I$, a contradiction. ∎

### Example 7 (the hypothesis $A_{12}\not\equiv0$ is needed)

Take $p=3$, $e=3$, $x=1$.

- $\gamma=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$: $h=3$, $k=1$, $\bar A=\left(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\right)$. $U_\gamma=\widehat L$ up to a phase is diagonal, so $F(j,j')=1$ for all $j,j'$, whereas (1) predicts $3^{-2}$ when $3\nmid j'-j$.
- $\gamma=\left(\begin{smallmatrix}4&9\\27&61\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}1&3\\1&4\end{smallmatrix}\right)$ also have $A_{12}\equiv0\pmod3$, and the position-state fidelities deviate from (1) by up to $1/3$ and $2/3$ respectively (computed; Checks).

In all three cases the start state $U_g|1\rangle$ with $g=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ satisfies (1) (Theorem 3(3); computed to $10^{-12}$).

## Checks

The script [checks/return-fidelity-for-sl2-clocks-modulo-prime-powers/check.py](checks/return-fidelity-for-sl2-clocks-modulo-prime-powers/check.py) runs in about 2 s (Python 3.10, numpy 2.1, exact integers for congruences):

```
cd math/checks/return-fidelity-for-sl2-clocks-modulo-prime-powers && python3 check.py
```

It checks: the order law of Theorem 1 by brute force for $C$ at $p=3,5,7,11,13$ and for four other matrices, $m\le3$; $C^{27\cdot109^{e-1}}\equiv-I$ and order $54\cdot109^{e-1}$ modulo $109^e$ for $e\le5$ (exact); $h_{109}=54$, $k_{109}=1$; $A_{12}\not\equiv0$ and $k_p=v_p(F_{2h_p})=1$ for $C$ at $p\in\{3,7,11,13,29,41,61,109\}$. It builds $U_\gamma$ independently of Lemma B (as $U_\gamma|z\rangle=D(z\alpha,z\gamma_{21})\phi_0$ with $\phi_0$ the fixed vector of $D(\beta,\delta)$), checks unitarity and covariance to $3\times10^{-13}$, and compares all pairwise fidelities of 31 returns with (1) for split, non-split and null clocks, including $\left(\begin{smallmatrix}82&9\\9&1\end{smallmatrix}\right)$ at $3^5$ with $k=2$: maximal deviation $2.4\times10^{-12}$. It checks Example 7, $U_C^{N_e/2}=c\,\Pi$ at $7^3$, and the type constraints of Theorem 5 on random matrices of $\mathrm{SL}_2(\mathbb Z)$ at seven primes (no violations). It prints `ALL CHECKS PASSED`.

## Scope and remarks

**What is not covered.** Only odd $p$. Only returns at multiples of $h$; the overlaps at times not divisible by $h$ are not given by (1). Elements of determinant $-1$ (for instance $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$) reverse the commutation phase of the Weyl operators and are implemented by antiunitaries; they are not covered. Composite $N$ is not treated.

**On the start-state hypothesis.** Part 2 of Theorem 3 requires $A_{12}\not\equiv0\pmod p$, a condition on $\gamma$ in the chosen basis; Example 7 shows it is necessary for position states. It holds whenever $\beta\not\equiv0\pmod p$, in particular for $C$ at every odd prime and for companion matrices. For other $\gamma$ the law holds from a suitably rotated start state (part 3), not from every state.

**Literature status.** Theorem 1 is the standard lifting-the-exponent computation; for congruence subgroups it is in [DDMS99, Thms. 4.5, 5.2, Lemma 4.10], for the cat map it is the lifting of Pisano periods [Wa60] and is studied in [DF92], and a period-lifting formula for a discrete cat map at odd $p\ne5$ is in [Ch26] (we read only its abstract; an earlier reading reported that its Lemma 4.3 covers elements with $p\nmid\Delta$). Proposition 6 is Minkowski's theorem [Mi1887], as stated in [Se07, Lemma 1]. Theorem 5 restates the conjugacy classes of $\mathrm{SL}_2(\mathbb F_p)$ [Do71, Thm. 38.1]. The realization of $-I$ by parity is standard [Gr06, Thm. 6; Me02]. Lemma C is the stabilizer-overlap formula [Gr06; KG15, Lemma 2], equivalently the modulus of the Hannay–Berry propagator [HB80]. Theorem 3 (the closed law (1) for every infinite-order element, the criterion in part 1, and the adapted start state in part 3) and Corollary 4 were not found in the sources we read. The closest work we found is Kelmer's study of matrix elements of the quantized cat map modulo prime powers [Ke08], Kurlberg–Rudnick's Hecke theory for the quantized cat map [KR00], and the bounds on entries of propagator powers in [KK23, Prop. 8]. We did not read Olofsson's work on Hecke eigenfunctions of quantized cat maps [Ol09], or [HB80], [DF92] in full, or the Weil-representation literature in general. Theorem 3 is a short consequence of Lemma C and Theorem 1, so it may well be folklore. We do not claim it is new.

## References

- [Ch26] A. Chandra, *Arithmetic landscape functions of a discrete cat map*, 2026. [arXiv:2607.24857v2](https://arxiv.org/abs/2607.24857v2)
- [DDMS99] J. D. Dixon, M. P. F. du Sautoy, A. Mann, D. Segal, *Analytic Pro-$p$ Groups*, 2nd ed., Cambridge University Press, 1999.
- [DF92] F. J. Dyson, H. Falk, *Period of a discrete cat mapping*, Amer. Math. Monthly 99 (1992) 603–614.
- [Do71] L. Dornhoff, *Group Representation Theory, Part A*, Marcel Dekker, 1971, Theorem 38.1.
- [Gr06] D. Gross, *Hudson's theorem for finite-dimensional quantum systems*, J. Math. Phys. 47 (2006) 122107.
- [HB80] J. H. Hannay, M. V. Berry, *Quantization of linear maps on a torus — Fresnel diffraction by a periodic grating*, Physica D 1 (1980) 267–290.
- [Ke08] D. Kelmer, *On matrix elements for the quantized cat map modulo prime powers*, Ann. Henri Poincaré 9 (2008) 1479–1501, arXiv:0802.3237.
- [KG15] R. Kueng, D. Gross, *Qubit stabilizer states are complex projective 3-designs*, arXiv:1510.02767 (2015).
- [KK23] E. Kim, R. Koirala, *Bounds on eigenfunctions of quantum cat maps*, Physica Scripta 98 (2023) 115123.
- [KR00] P. Kurlberg, Z. Rudnick, *Hecke theory and equidistribution for the quantization of linear maps of the torus*, Duke Math. J. 103 (2000) 47–77.
- [Le95] T. Lengyel, *The order of the Fibonacci and Lucas numbers*, Fibonacci Quart. 33 (1995) 234–239.
- [Me02] F. Mezzadri, *On the multiplicativity of quantum cat maps*, arXiv:math-ph/0110028 (2002).
- [Mi1887] H. Minkowski, *Zur Theorie der positiven quadratischen Formen*, J. reine angew. Math. 101 (1887) 196–202.
- [Ol09] R. Olofsson, *Large supremum norms and small Shannon entropy for Hecke eigenfunctions of quantized cat maps*, Commun. Math. Phys. (2009), arXiv:0711.4509. Not read.
- [Se07] J.-P. Serre, *Bounds for the orders of the finite subgroups of $G(k)$*, in *Group Representation Theory*, EPFL Press, 2007, 405–450, Lemma 1; arXiv:1011.0346.
- [Se73] J.-P. Serre, *A Course in Arithmetic*, Graduate Texts in Mathematics 7, Springer, 1973.
- [SS92] Z.-H. Sun, Z.-W. Sun, *Fibonacci numbers and Fermat's last theorem*, Acta Arith. 60 (1992) 371–388.
- [Wa60] D. D. Wall, *Fibonacci series modulo $m$*, Amer. Math. Monthly 67 (1960) 525–532.
