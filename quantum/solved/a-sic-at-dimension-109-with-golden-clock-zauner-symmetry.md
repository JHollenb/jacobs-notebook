# A SIC at dimension 109 with golden-clock Zauner symmetry

## Abstract

Scott published a numerical Weyl–Heisenberg SIC fiducial in dimension 109, orbit 109a, with Zauner symmetry, given to 150 digits [Sco17]. We certify this vector with ball arithmetic at 640 bits: all $109^2-1$ nontrivial overlaps $\lvert\langle\psi|D_p|\psi\rangle\rvert^2$ equal $1/110$ within $2.24\times10^{-151}$, and the vector is an eigenvector of Scott's Zauner unitary with residual at most $2.81\times10^{-150}$. We then move it into the frame of the golden clock $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$, which has order 54 modulo 109. The matrix $G=\left(\begin{smallmatrix}55&32\\3&85\end{smallmatrix}\right)$ conjugates Zauner's matrix $F_z$ to $C^{18}$ modulo 109, by exact integer arithmetic, and the corresponding Weil unitaries satisfy $V_G\mathcal ZV_G^\dagger=V_{C^{18}}$ exactly. Hence the moved fiducial $V_G\psi$ is, with the same residual, an eigenvector of the Clifford lift of $C^{18}$ with eigenvalue 1, and it lies within $1.7\times10^{-150}$ of that lift's 37-dimensional eigenspace, whose dimension and eigenvalue we determine exactly by a Gauss sum. An exhaustive computer search over all $3.08\times10^{10}$ elements of the projective extended Clifford group, in double precision, finds that exactly three elements nearly fix the fiducial: $\{I,F_z,F_z^2\}$, which in the golden frame are $\{C^0,C^{18},C^{36}\}$. There is no anti-unitary symmetry. The certified statements concern an approximate SIC. We do not prove that an exact SIC exists near it.

## Problem

A SIC (symmetric informationally complete POVM) in $\mathbb C^d$ is a set of $d^2$ unit vectors with pairwise overlaps $\lvert\langle\psi_i|\psi_j\rangle\rvert^2=1/(d+1)$ [RBSC04, FHS17]. In the Weyl–Heisenberg construction the vectors are $D_p\psi$, $p\in\mathbb Z_d^2$, for one fiducial $\psi$, and the SIC condition becomes $\lvert\langle\psi|D_p|\psi\rangle\rvert^2=1/(d+1)$ for all $p\ne0$. Zauner conjectured that a fiducial can always be found among the eigenvectors of an order-3 Clifford unitary [Zau11]. Scott's table lists, for $91\le d\le121$, at least one orbit with stabilizer of order at least 3 containing Zauner's $F_z$, and the source files give one fiducial per dimension to 150 digits [Sco17].

At $d=109$ the golden matrix $C$ has order 54, and $C^{18}$ has order 3 and trace $-1$, the same trace as $F_z$. We ask:

1. Is Scott's 109a vector a certified approximate SIC, and how accurately?
2. Can it be moved into the golden frame, so that the Clifford lift of $C^{18}$ fixes it? Which eigenspace does it lie in?
3. What is its full stabilizer in the extended Clifford group?

## Main result

Notation is fixed in the next section. Throughout, $d=109$, $\omega=e^{2\pi i/109}$, $\tau=-e^{i\pi/109}=\omega^{55}$, and $\zeta=e^{2\pi i/3}$.

> **Theorem 1 (exact algebra).**
>
> **(a)** In $SL_2(\mathbb F_{109})$, $C$ has order 54 and $C^{27}=-I$. The matrix $C^{18}=\begin{pmatrix}38&77\\77&70\end{pmatrix}$ has order 3 and trace $-1$.
>
> **(b)** With $F_z=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}$ and $G=\begin{pmatrix}55&32\\3&85\end{pmatrix}$, $\det G\equiv1$ and $GF_zG^{-1}\equiv C^{18} \pmod{109}$.
>
> **(c)** Let $V_F$ be the Weil unitaries defined below and $\mathcal Z=-V_{F_z}$ Scott's normalized Zauner unitary at $d=109$. Then $V_G\,\mathcal Z\,V_G^\dagger=V_{C^{18}}$ exactly. Moreover $V_{C^{18}}^3=I$, and $V_{C^{18}}$ has eigenvalues $1,\zeta,\zeta^2$ with multiplicities $37,36,36$. The same holds for $\mathcal Z$.

> **Theorem 2 (interval-certified numerics).** Let $\psi$ be the normalization of the vector in Scott's file `sicfiducial.109.a.150.txt` [Sco17], with the decimal entries taken as exact rationals. Then:
>
> **(a)** $\max_{p\ne0}\bigl\lvert\,\lvert\langle\psi|D_p|\psi\rangle\rvert^2-\tfrac1{110}\bigr\rvert\le2.24\times10^{-151}$;
>
> **(b)** $\lVert\mathcal Z\psi-\psi\rVert\le2.81\times10^{-150}$.

> **Corollary 3 (the golden frame).** Let $\psi_{\rm gold}=V_G\psi$. Then $\lvert\langle\psi_{\rm gold}|D_p|\psi_{\rm gold}\rangle\rvert=\lvert\langle\psi|D_{G^{-1}p}|\psi\rangle\rvert$ for every $p$, so the bound of Theorem 2(a) holds for $\psi_{\rm gold}$. Also $\lVert V_{C^{18}}\psi_{\rm gold}-\psi_{\rm gold}\rVert\le2.81\times10^{-150}$, and the distance from $\psi_{\rm gold}$ to the 37-dimensional eigenvalue-1 eigenspace of $V_{C^{18}}$ is at most $2.81\times10^{-150}/\sqrt3<1.7\times10^{-150}$.

> **Theorem 4 (stabilizer; computer-assisted, double precision).** The projective extended Clifford group $\mathrm{PEC}(109)$ has $2\cdot109^2\cdot\lvert SL_2(\mathbb F_{109})\rvert=30{,}769{,}889{,}040$ elements. Exactly three of them satisfy $\lvert\langle\psi|g\psi\rangle\rvert^2>1-3.3\times10^{-9}$, namely $[I|0]$, $[F_z|0]$ and $[F_z^2|0]$. For these three, $\lvert\langle\psi|g\psi\rangle\rvert^2\ge1-10^{-298}$. No anti-unitary element comes within $3.4\times10^{-9}$ of fixing $\psi$. In the golden frame the three elements are $[C^0|0]$, $[C^{18}|0]$ and $[C^{36}|0]$. Consequently the golden Clifford $V_C$ moves $\psi_{\rm gold}$ through exactly 18 distinct rays.

The exact parts are Theorem 1, the reduction from Theorem 2 to Corollary 3, and the search method in Theorem 4. Theorem 2 is a rigorous interval computation. The floating-point part of Theorem 4 is a double-precision computation whose rounding errors, of order $10^{-16}$ in each overlap, sit about seven orders of magnitude below the stated margin, but they have not been propagated rigorously.

## Setup and notation

**Weyl operators (Scott's convention [Sco17, App. A]).** On $\mathbb C^{109}$ with basis $\{|j\rangle\}_{j\in\mathbb Z_{109}}$, let $X|j\rangle=|j+1\rangle$ and $Z|j\rangle=\omega^j|j\rangle$. For $p=(p_1,p_2)\in\mathbb Z_{109}^2$ put $D_p=\tau^{p_1p_2}X^{p_1}Z^{p_2}$, with $\tau=-e^{i\pi/109}=e^{i\pi\cdot110/109}=\omega^{55}$. Since 109 is odd, $\tau^{109}=1$ and $\tau^2=\omega$. With the symplectic form $\langle p,q\rangle=p_2q_1-p_1q_2$, one has $D_pD_q=\tau^{\langle p,q\rangle}D_{p+q}$ and $D_p^\dagger=D_{-p}$, and $\operatorname{tr}D_p=109\,\delta_{p,0}$. The $D_p/\sqrt{109}$ are an orthonormal basis of the $109\times109$ matrices. For a unit vector $\psi$, write $c_\psi(p)=\langle\psi|D_p|\psi\rangle$.

**Weil unitaries.** For $F=\left(\begin{smallmatrix}\alpha&\beta\\\gamma&\delta\end{smallmatrix}\right)\in SL_2(\mathbb F_{109})$ with $\beta\ne0$, define [App05; Sco17, Eq. (A24)]

$$
\langle j|V_F|k\rangle=\frac1{\sqrt{109}}\,\tau^{\beta^{-1}(\alpha k^2-2jk+\delta j^2)} .
$$

We say that $V$ realizes $F$ exactly if $VD_pV^\dagger=D_{Fp}$ for all $p$. With $\tau=\omega^{55}$ the explicit matrices used below are

$$
\langle j|V_G|k\rangle=\frac{\omega^{23k^2+17jk+95j^2}}{\sqrt{109}},\qquad
\langle j|V_{C^{18}}|k\rangle=\frac{\omega^{105k^2+92jk+50j^2}}{\sqrt{109}},\qquad
\langle j|V_C|k\rangle=\frac{\omega^{k^2-jk+55j^2}}{\sqrt{109}},
$$

and Scott's Zauner unitary [Sco17, Eq. (A10)] with $e^{i\xi}=e^{i\pi(d-1)/12}=e^{9\pi i}=-1$ is

$$
\langle j|\mathcal Z|k\rangle=-\frac{\tau^{2jk+j^2}}{\sqrt{109}}=-\frac{\omega^{jk+55j^2}}{\sqrt{109}}=-\langle j|V_{F_z}|k\rangle .
$$

**Extended Clifford group.** It is the group of unitary and anti-unitary operators that normalize $\{e^{i\theta}D_p\}$. Modulo phases, and for odd $d$, its elements are exactly $[F|a]$ with $F\in ESL_2(\mathbb F_d)=\{F:\det F=\pm1\}$ and $a\in\mathbb Z_d^2$ [App05, Thms. 1–2; Sco17, Eqs. (A27), (A35)]. The unitary elements ($\det F=1$) act as $D_aV_F$, and conjugation gives $D_q\mapsto\omega^{\langle a,Fq\rangle}D_{Fq}$. The anti-unitary elements ($\det F=-1$) are compositions with complex conjugation $\hat J$ in the standard basis, which satisfies $\hat JD_p\hat J^\dagger=D_{(p_1,-p_2)}$. In all cases $gD_qg^\dagger$ is a $109$-th root of unity times $D_{Fq}$. Following [Sco17, Eq. (2)], the stabilizer of a ray is $\{[g]:\lvert\langle\psi|g\psi\rangle\rvert=1\}$. For the numerical vector we report near-stabilizers with explicit margins.

**Ball arithmetic.** Arb [Joh17] represents each real number as a midpoint–radius ball and propagates rounding rigorously, so every printed upper bound is a true upper bound for the exact quantity. We use it through python-flint.

## Proof

**Lemma 1 (Weil unitaries realize $F$ exactly).** For $\beta\ne0$, $V_F$ is unitary and $V_FD_pV_F^\dagger=D_{Fp}$ for every $p$.

*Proof.* Unitarity: $\sum_k\langle j|V_F|k\rangle\overline{\langle j'|V_F|k\rangle}=\frac1{109}\tau^{\beta^{-1}\delta(j^2-j'^2)}\sum_k\omega^{-\beta^{-1}(j-j')k}=\delta_{jj'}$. For $p=e_2$: $\langle j|V_FZ|k\rangle=\langle j|V_F|k\rangle\tau^{2k}$, while $\langle j|D_{(\beta,\delta)}V_F|k\rangle=\tau^{\beta\delta+2\delta(j-\beta)}\langle j-\beta|V_F|k\rangle$. The ratio $\langle j-\beta|V_F|k\rangle/\langle j|V_F|k\rangle=\tau^{2k-2\delta j+\delta\beta}$, so the right side equals $\tau^{2k}\langle j|V_F|k\rangle$. For $p=e_1$: $\langle j|V_FX|k\rangle=\langle j|V_F|k+1\rangle=\tau^{\beta^{-1}(2\alpha k+\alpha-2j)}\langle j|V_F|k\rangle$, while $\langle j|D_{(\alpha,\gamma)}V_F|k\rangle=\tau^{\alpha\gamma+2\gamma(j-\alpha)}\tau^{\beta^{-1}(2\alpha k+\delta\alpha^2-2\alpha\delta j)}\langle j|V_F|k\rangle$. Using $\beta^{-1}\alpha\delta=\beta^{-1}+\gamma$, the second exponent becomes $\beta^{-1}(2\alpha k+\alpha-2j)$. So $V_FD_{e_i}V_F^\dagger=D_{Fe_i}$. If the identity holds for $p$ and $q$, then $V_FD_{p+q}V_F^\dagger=\tau^{-\langle p,q\rangle}D_{Fp}D_{Fq}=\tau^{\langle Fp,Fq\rangle-\langle p,q\rangle}D_{F(p+q)}=D_{F(p+q)}$, because $\det F=1$. $\square$

**Lemma 2 (uniqueness).** If $U$ and $U'$ both realize $F$ exactly, then $U'=cU$ with $\lvert c\rvert=1$. If $U_1$ realizes $F_1$ and $U_2$ realizes $F_2$ exactly, then $U_1U_2$ realizes $F_1F_2$ exactly.

*Proof.* $U^\dagger U'$ commutes with every $D_p$, and the $D_p$ span all matrices, so it is a scalar. The second claim is immediate. $\square$

**Proof of Theorem 1.** (a) Exact integer arithmetic modulo 109. $C^{18}=\left(\begin{smallmatrix}F_{37}&F_{36}\\F_{36}&F_{35}\end{smallmatrix}\right)$ with $F_{35}=9227465\equiv70$, $F_{36}=14930352\equiv77$ and $F_{37}=24157817\equiv38$. Its trace is $108\equiv-1$, so $(C^{18})^2+C^{18}+I=0$ by Cayley–Hamilton and $(C^{18})^3=I$. Direct computation gives $C^{27}\equiv-I$, hence $C^{54}=I$. Since $C^{18}\ne I$ and $C^{27}\ne I$, the order is 54. (b) $\det G=55\cdot85-32\cdot3=4579=42\cdot109+1$. Both $GF_z$ and $C^{18}G$ reduce to $\left(\begin{smallmatrix}32&22\\85&21\end{smallmatrix}\right)$ modulo 109. For example $GF_z=\left(\begin{smallmatrix}32&-87\\85&-88\end{smallmatrix}\right)$ and $C^{18}G=\left(\begin{smallmatrix}2321&7761\\4445&8414\end{smallmatrix}\right)$.

(c) By Lemma 1, $V_{C^{18}}^3$ realizes $(C^{18})^3=I$, so it is a scalar by Lemma 2. Its eigenvalues are therefore $\mu,\mu\zeta,\mu\zeta^2$ with multiplicities $m_0+m_1+m_2=109$. The trace is a Gauss sum. The diagonal entries are $109^{-1/2}\tau^{\beta^{-1}(\alpha+\delta-2)j^2}=109^{-1/2}\omega^{55\beta^{-1}(t-2)j^2}$ with $t=\operatorname{tr}F$. For $C^{18}$, $\beta=77$, $\beta^{-1}=17$ and $t-2=-3$, so the exponent is $55\cdot17\cdot(-3)j^2\equiv29j^2$. For an odd prime $p\equiv1 \pmod 4$, $\sum_{j}\omega^{aj^2}=\left(\frac ap\right)\sqrt p$ [IR90, Ch. 6]. By Euler's criterion $29^{54}\equiv1 \pmod{109}$, so $\left(\frac{29}{109}\right)=1$ and $\operatorname{tr}V_{C^{18}}=1$. Then $1=\lvert\mu(m_0+m_1\zeta+m_2\zeta^2)\rvert^2=\frac12[(m_0-m_1)^2+(m_1-m_2)^2+(m_2-m_0)^2]$. So two multiplicities are equal and the third differs from them by 1. With sum $109=3\cdot36+1$ they are $37,36,36$. If $m_k=37$, then $\operatorname{tr}V_{C^{18}}=\mu\zeta^k(37-36)=\mu\zeta^k$, which must equal 1. So the 37-fold eigenvalue is exactly 1, the other two are $\zeta$ and $\zeta^2$, and $V_{C^{18}}^3=I$. The same argument applies to $\mathcal Z=-V_{F_z}$. For $F_z$, $\beta^{-1}=-1$ and $t-2=-3$, so the exponent is $55\cdot3\,j^2\equiv56j^2$. Since $56^{54}\equiv-1$, $\operatorname{tr}V_{F_z}=-1$ and $\operatorname{tr}\mathcal Z=1$. Hence $\mathcal Z$ has eigenvalue 1 with multiplicity 37, in agreement with [Sco17, Eq. (A11)]. Finally, by Lemmas 1 and 2, $V_G\mathcal ZV_G^\dagger=-V_GV_{F_z}V_G^\dagger$ realizes $GF_zG^{-1}=C^{18}$ exactly, so it equals $c\,V_{C^{18}}$ for a phase $c$. Conjugation preserves eigenvalue multiplicities. The left side has eigenvalue 1 with multiplicity 37, and $cV_{C^{18}}$ has its 37-fold eigenvalue at $c$, so $c=1$. $\square$

**Proof of Theorem 2 (certification algorithm).** All arithmetic uses Arb balls at 640 bits of working precision [Joh17].

1. Each decimal entry of the file is converted to a ball containing it exactly, and the vector is normalized in ball arithmetic.
2. The overlaps $c_\psi(p_1,p_2)=\tau^{p_1p_2}\sum_k\overline{\psi_{k+p_1}}\,\psi_k\,\omega^{p_2k}$ are computed for all $p$ as one ball matrix product $W\!A$. Here $A_{k,p_1}=\overline{\psi_{k+p_1}}\psi_k$ and $W_{p_2,k}=\omega^{p_2k}$, with $\omega^j$ computed as balls.
3. For each $p\ne0$, the upper end of the ball $\bigl\lvert\,\lvert c_\psi(p)\rvert^2-1/110\bigr\rvert$ is taken, and the maximum over all $p$ is $2.24\times10^{-151}$.
4. The vector $\mathcal Z\psi-\psi$ is computed in ball arithmetic, and the square root of the upper end of its squared norm is $2.81\times10^{-150}$.

The computation takes about one second. Because Arb balls are guaranteed to contain the exact values, the printed numbers are rigorous upper bounds for the exact normalized decimal vector. $\square$

**Proof of Corollary 3.** By Lemma 1, $V_G^\dagger D_pV_G=D_{G^{-1}p}$, so $c_{\psi_{\rm gold}}(p)=c_\psi(G^{-1}p)$, and $p\mapsto G^{-1}p$ permutes the nonzero labels. By Theorem 1(c), $V_{C^{18}}\psi_{\rm gold}-\psi_{\rm gold}=V_G(\mathcal Z\psi-\psi)$, which has the same norm. Write $\psi_{\rm gold}=\psi_1+\psi_\perp$ with $\psi_1$ in the eigenvalue-1 eigenspace. Since $V_{C^{18}}$ is unitary with other eigenvalues $\zeta,\zeta^2$, $\lVert(V_{C^{18}}-I)\psi_{\rm gold}\rVert=\lVert(V_{C^{18}}-I)\psi_\perp\rVert\ge\lvert\zeta-1\rvert\,\lVert\psi_\perp\rVert=\sqrt3\,\lVert\psi_\perp\rVert$. $\square$

**Proof of Theorem 4.** *Reduction.* For a unit vector $\psi$ and any $g$ in the extended Clifford group, let $\Pi=|\psi\rangle\langle\psi|$. By the orthonormality of $D_p/\sqrt{109}$,

$$
1-\lvert\langle\psi|g\psi\rangle\rvert^2=\tfrac12\lVert\Pi-g\Pi g^\dagger\rVert_{\rm HS}^2=\frac1{2\cdot109}\sum_r\bigl\lvert c_\psi(r)-\operatorname{tr}(D_r\,g\Pi g^\dagger)\bigr\rvert^2 .
$$

For $g=[F|a]$, $g^\dagger D_{Fq}g$ is a $109$-th root of unity times $D_q$. So $\operatorname{tr}(D_{Fq}\,g\Pi g^\dagger)$ equals a root of unity times $c_\psi(q)$ in the unitary case, and times $\overline{c_\psi(q)}$ in the anti-unitary case. Define $m_q(x)=\min_k\lvert c_\psi(x)-\omega^kc_\psi(q)\rvert$, with $\overline{c_\psi(q)}$ in the anti-unitary case. Restricting the sum to $r=Fq$ for $q$ in a fixed test set $T$ gives, for every $a$,

$$
1-\lvert\langle\psi|[F|a]\psi\rangle\rvert^2\ \ge\ \frac1{218}\sum_{q\in T}m_q(Fq)^2 .
$$

*Search.* With $T=\{(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(1,3),(3,1)\}$, the right side is evaluated for every $F\in ESL_2(\mathbb F_{109})$. The enumeration runs over all first columns $Fe_1\ne0$ and, for each, all 109 second columns with $\det F=\pm1$, which gives $1{,}294{,}920$ matrices of each determinant. The overlaps are taken in double precision from the 150-digit vector. The bound is below $10^{-20}$ exactly for $F\in\{I,F_z,F_z^2\}$ with $\det F=1$. For every other $F$, unitary or anti-unitary, it is at least $3.33\times10^{-9}$ in the published frame; the anti-unitary minimum is $3.43\times10^{-9}$.

*The three surviving $F$.* For $F\in\{I,F_z,F_z^2\}$ and $a\ne0$, $\lvert\langle\psi|D_aV_F\psi\rangle\rvert\le\lvert\langle\psi|D_a\psi\rangle\rvert+\lVert V_F\psi-\lambda\psi\rVert\approx110^{-1/2}$ for the appropriate phase $\lambda$, which is far from 1. For $a=0$, Theorem 2(b) gives $\lVert\mathcal Z\psi-\psi\rVert\le\varepsilon=2.81\times10^{-150}$ and $\lVert\mathcal Z^2\psi-\psi\rVert\le2\varepsilon$. For unit vectors $\lvert\langle\psi|\phi\rangle\rvert\ge1-\frac12\lVert\psi-\phi\rVert^2$, so $\lvert\langle\psi|g\psi\rangle\rvert^2\ge1-4\varepsilon^2>1-10^{-298}$. The same search applied to $\psi_{\rm gold}$ returns exactly $C^0,C^{18},C^{36}$ (margin $4.5\times10^{-9}$, anti-unitary margin $3.1\times10^{-9}$), as Theorem 1(b) predicts. *Golden orbit.* By Lemma 2, $V_{C^n}$ is a phase times $V_C^n$, and $[C^n|0]$ for $0\le n<54$ are 54 distinct elements of $\mathrm{PEC}(109)$. Only $n\in\{0,18,36\}$ nearly fix $\psi_{\rm gold}$, so the orbit consists of $54/3=18$ rays, and any two of them have fidelity at most $1-3.3\times10^{-9}$. $\square$

## Checks and reproduction recipe

**Obtaining the input.** Download the source archive of arXiv:1703.03993 (`https://arxiv.org/e-print/1703.03993`, a gzipped tar file) and extract `solutions/sicfiducial.109.a.150.txt`. Its SHA-256 is `f97ee5e696541c8105884585b0bf8924ad7fe28c26109963f9cd0ae6f1cac7c5`. Line $j$, for $j=0,\dots,108$, holds $\langle j|\psi\rangle$ in the form `+.ddd…e-1+.ddd…e-2i`, with real and imaginary parts given to 150 significant digits.

**The golden-frame vector.** Compute $\psi_{\rm gold}=V_G\psi$ with $\langle j|V_G|k\rangle=\omega^{23k^2+17jk+95j^2}/\sqrt{109}$. In any precision, the checks are that $\lVert V_{C^{18}}\psi_{\rm gold}-\psi_{\rm gold}\rVert$ is at the working accuracy, with $\langle j|V_{C^{18}}|k\rangle=\omega^{105k^2+92jk+50j^2}/\sqrt{109}$, and that the overlaps of $\psi_{\rm gold}$ are those of $\psi$ permuted by $G$.

**Running the checks.** Script A requires `pip install python-flint`; version 0.9.0 was used. Script B uses only numpy.

```
python sic109_certify.py  sicfiducial.109.a.150.txt 640
python sic109_structure.py sicfiducial.109.a.150.txt
```

Output of script A, which takes under one second:

```
max_{p != 0} | |<psi|D_p|psi>|^2 - 1/110 |  <= 2.24e-151
|| Z psi - psi ||  <= 2.81e-150   at 640 bits
```

Output of script B, which takes about 5 seconds:

```
order of C: 54  C^27 = (108, 0, 0, 108)  C^18 = (38, 77, 77, 70)
det G = 1: True ; G Fz G^-1 == C^18: True ; G Fz^2 G^-1 == C^36: True
V_F realizes F exactly for F = C, C^18, G, Fz: [True, True, True, True]
tr V_C^18 = Legendre(29|109) = 1
tr V_Fz = Legendre(56|109) = -1
|V_G Z V_G^+ - V_C18| = 2.0e-16 ; |V_C18^3 - I| = 7.0e-16
double precision: max | |c|^2 - 1/110 | = 2.8e-17 ; |Z psi - psi| = 2.9e-16 ; |V_C18 psi_gold - psi_gold| = 5.7e-16
published frame, unitary: near-symmetries F = [(0, 108, 1, 108), (1, 0, 0, 1), (108, 1, 108, 0)]; every other F: 1 - |<psi|g psi>|^2 >= 3.33e-09
published frame, anti-unitary: near-symmetries F = []; every other F: 1 - |<psi|g psi>|^2 >= 3.43e-09
golden frame, unitary: near-symmetries F = [(1, 0, 0, 1), (38, 77, 77, 70), (70, 32, 32, 38)]  = C^[0, 18, 36]; every other F: 1 - |<psi|g psi>|^2 >= 4.53e-09
golden frame, anti-unitary: near-symmetries F = []; every other F: 1 - |<psi|g psi>|^2 >= 3.08e-09
golden orbit: fidelity 1 at n = [18, 36] ; largest other = 0.1817 at n = [6, 12, 24, 30, 42, 48] ; parity n = 27: 0.00133
```

In script B, matrices are printed as $(a,b,c,e)$ for $\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)$, and $(0,108,1,108)=F_z$, $(108,1,108,0)=F_z^2$. The realization check compares exponents of $\tau$ modulo 109 entry by entry, so it is exact. The golden-orbit fidelities $\lvert\langle\psi_{\rm gold}|V_{C^n}\psi_{\rm gold}\rangle\rvert^2$ are double-precision values. They equal 1 at $n=18,36$, are at most $0.1817$ elsewhere (at $n\equiv\pm6 \pmod{18}$), and equal $0.00133$ for the parity $n=27$.

### Script A: interval certification (python-flint)

```python
# Interval certification of Scott's d = 109 fiducial (orbit 109a). Needs python-flint (Arb ball arithmetic).
# usage: python sic109_certify.py sicfiducial.109.a.150.txt [precision_bits=640]
import re, sys
from flint import arb, acb, acb_mat, ctx
ctx.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 640
d = 109; H = (d + 1) // 2                                  # tau = -exp(i pi/d) = omega^H
W = [acb(arb(2*j)/d).exp_pi_i() for j in range(d)]        # omega^j, omega = exp(2 pi i/d)
psi = []
for line in open(sys.argv[1]):
    s = line.strip()
    if s:
        m = re.fullmatch(r'([+-])(\.\d+e[+-]?\d+)([+-])(\.\d+e[+-]?\d+)i', s)
        psi.append(acb(arb(m.group(1) + '0' + m.group(2)), arb(m.group(3) + '0' + m.group(4))))
assert len(psi) == d
nrm = sum(((z*z.conjugate()).real for z in psi), arb(0)).sqrt()
psi = [z/nrm for z in psi]
# c(p1,p2) = <psi|D_p|psi> = tau^{p1 p2} sum_k conj(psi[k+p1]) psi[k] omega^{p2 k}
A = acb_mat(d, d); Wm = acb_mat(d, d)
for p in range(d):
    for k in range(d):
        A[k, p] = psi[(k + p) % d].conjugate()*psi[k]
        Wm[p, k] = W[(p*k) % d]
Cm = Wm*A                                                  # Cm[p2, p1]
worst = arb(0)
for p1 in range(d):
    for p2 in range(d):
        if p1 or p2:
            z = W[(H*p1*p2) % d]*Cm[p2, p1]
            worst = max(worst, arb(abs((z*z.conjugate()).real - arb(1)/(d + 1)).upper()))
print("max_{p != 0} | |<psi|D_p|psi>|^2 - 1/110 |  <=", worst.str(3, radius=False))
# Scott's Zauner unitary at d = 109: <j|Z|k> = e^{i xi} tau^{2jk + j^2}/sqrt(d), xi = pi(d-1)/12 = 9 pi
sq = arb(d).sqrt(); Z = acb_mat(d, d); v = acb_mat(d, 1)
for j in range(d):
    v[j, 0] = psi[j]
    for k in range(d):
        Z[j, k] = -W[(H*(2*j*k + j*j)) % d]/sq
r = Z*v - v
res2 = sum(((r[j, 0]*r[j, 0].conjugate()).real for j in range(d)), arb(0))
print("|| Z psi - psi ||  <=", arb(res2.abs_upper()).sqrt().upper().str(3, radius=False), "  at", ctx.prec, "bits")
```

### Script B: exact algebra and stabilizer search (numpy)

```python
# Exact algebra and double-precision stabiliser search for the d = 109 fiducial 109a. Python 3 + numpy, a few seconds.
# usage: python sic109_structure.py sicfiducial.109.a.150.txt
import re, sys
import numpy as np
d = 109; H = 55                                            # 2H = 1 mod d, tau = omega^H

def mul(A, B):
    return ((A[0]*B[0] + A[1]*B[2]) % d, (A[0]*B[1] + A[1]*B[3]) % d, (A[2]*B[0] + A[3]*B[2]) % d, (A[2]*B[1] + A[3]*B[3]) % d)
def mpow(A, n):
    R = (1, 0, 0, 1)
    for _ in range(n):
        R = mul(R, A)
    return R
C, Fz, G = (2, 1, 1, 1), (0, d - 1, 1, d - 1), (55, 32, 3, 85)  # matrices as (a, b, c, e) = [[a, b], [c, e]]
C18, C36 = mpow(C, 18), mpow(C, 36)
Ginv = (G[3], (-G[1]) % d, (-G[2]) % d, G[0])
print("order of C:", next(n for n in range(1, 200) if mpow(C, n) == (1, 0, 0, 1)), " C^27 =", mpow(C, 27), " C^18 =", C18)
print("det G = 1:", (G[0]*G[3] - G[1]*G[2]) % d == 1, "; G Fz G^-1 == C^18:", mul(mul(G, Fz), Ginv) == C18,
      "; G Fz^2 G^-1 == C^36:", mul(mul(G, mul(Fz, Fz)), Ginv) == C36)

# Weil unitary V_F (Appleby; Scott eq. A24): <j|V_F|k> = tau^{b^-1 (a k^2 - 2 j k + e j^2)} / sqrt(d), b invertible.
def tau_exp(F, j, k):
    a, b, c, e = F
    return (pow(b, -1, d)*(a*k*k - 2*j*k + e*j*j)) % d
def realizes_exactly(F):                                   # V_F D_p = D_{Fp} V_F for p = e1, e2, as tau exponents mod d
    a, b, c, e = F
    for p in ((1, 0), (0, 1)):
        q = ((a*p[0] + b*p[1]) % d, (c*p[0] + e*p[1]) % d)
        for j in range(d):
            for k in range(d):
                lhs = tau_exp(F, j, (k + p[0]) % d) + p[0]*p[1] + 2*p[1]*k
                rhs = q[0]*q[1] + 2*q[1]*(j - q[0]) + tau_exp(F, (j - q[0]) % d, k)
                if (lhs - rhs) % d:
                    return False
    return True
print("V_F realizes F exactly for F = C, C^18, G, Fz:", [realizes_exactly(F) for F in (C, C18, G, Fz)])
for name, F in (("C^18", C18), ("Fz", Fz)):
    coef = (H*pow(F[1], -1, d)*(F[0] + F[3] - 2)) % d     # tr V_F = d^{-1/2} sum_j omega^{coef j^2} = (coef|109)
    print(f"tr V_{name} = Legendre({coef}|109) =", 1 if pow(coef, (d - 1)//2, d) == 1 else -1)

w = np.exp(2j*np.pi*np.arange(d)/d)
def V(F):
    j = np.arange(d)[:, None]; k = np.arange(d)[None, :]
    return w[(H*np.array([[tau_exp(F, jj, kk) for kk in range(d)] for jj in range(d)])) % d]/np.sqrt(d)
VC18, VG = V(C18), V(G)
jj, kk = np.arange(d)[:, None], np.arange(d)[None, :]
Z = -w[(H*(2*jj*kk + jj*jj)) % d]/np.sqrt(d)               # Scott's Zauner unitary, e^{i xi} = -1
print("|V_G Z V_G^+ - V_C18| =", f"{np.abs(VG @ Z @ VG.conj().T - VC18).max():.1e}",
      "; |V_C18^3 - I| =", f"{np.abs(np.linalg.matrix_power(VC18, 3) - np.eye(d)).max():.1e}")

# The fiducial, rounded to double precision.
vals = []
for line in open(sys.argv[1]):
    m = re.fullmatch(r'([+-])(\.\d+e[+-]?\d+)([+-])(\.\d+e[+-]?\d+)i', line.strip())
    if m:
        vals.append(complex(float(m.group(1) + '0' + m.group(2)), float(m.group(3) + '0' + m.group(4))))
psi = np.array(vals); psi /= np.linalg.norm(psi)
def overlaps(v):                                           # c[p1, p2] = <v|D_p|v>, D_p = tau^{p1 p2} X^{p1} Z^{p2}
    A = np.array([np.conj(np.roll(v, -p1))*v for p1 in range(d)])
    c = A @ w[(np.arange(d)[:, None]*np.arange(d)[None, :]) % d]
    return w[(H*np.arange(d)[:, None]*np.arange(d)[None, :]) % d]*c
c = overlaps(psi); off = np.ones((d, d), bool); off[0, 0] = False
psi_gold = VG @ psi
print("double precision: max | |c|^2 - 1/110 | =", f"{np.abs(np.abs(c[off])**2 - 1/110).max():.1e}",
      "; |Z psi - psi| =", f"{np.linalg.norm(Z @ psi - psi):.1e}", "; |V_C18 psi_gold - psi_gold| =", f"{np.linalg.norm(VC18 @ psi_gold - psi_gold):.1e}")

# Stabiliser search over all of ESL2(F_109). For [F|a] with F e_q -> F q, 1 - |<psi|g psi>|^2 >= (1/2d) sum_q m_q(Fq)^2,
# where m_q(x) = min_k |c(x) - omega^k c(q)| (unitary) or with conj(c(q)) (anti-unitary).
TEST = [(1, 0), (0, 1), (1, 1), (1, d - 1), (2, 1), (1, 2), (1, 3), (3, 1)]
vecs = np.array([(a, b) for a in range(d) for b in range(d)])
def search(c):
    out = {}
    for kind, base, want in (("unitary", c, 1), ("anti-unitary", np.conj(c), d - 1)):
        m = {}
        for q in TEST:
            t = base[q]; k = np.round(np.angle(c/t)*d/(2*np.pi)).astype(int) % d
            m[q] = np.abs(c - w[k]*t)
        found, gap = [], np.inf
        for v1 in vecs[1:]:
            v2 = vecs[(v1[0]*vecs[:, 1] - v1[1]*vecs[:, 0]) % d == want]
            tot = sum(m[q][(v1[0]*q[0] + v2[:, 0]*q[1]) % d, (v1[1]*q[0] + v2[:, 1]*q[1]) % d]**2 for q in TEST)
            found += [(int(v1[0]), int(x[0]), int(v1[1]), int(x[1])) for x in v2[tot < 1e-20]]
            if np.any(tot >= 1e-20):
                gap = min(gap, tot[tot >= 1e-20].min())
        out[kind] = (found, gap/(2*d))
    return out
for frame, cc in (("published frame", c), ("golden frame", overlaps(psi_gold))):
    for kind, (found, bound) in search(cc).items():
        pw = [n for F in found for n in range(54) if mpow(C, n) == F]
        print(f"{frame}, {kind}: near-symmetries F = {found}{'  = C^' + str(pw) if frame == 'golden frame' and found else ''};"
              f" every other F: 1 - |<psi|g psi>|^2 >= {bound:.2e}")

# Golden orbit: fidelity of psi_gold with V_{C^n} psi_gold.
fid = {}
for n in range(1, 54):
    F = mpow(C, n)
    U = np.eye(d)[(-np.arange(d)) % d] if F == (d - 1, 0, 0, d - 1) else V(F)   # C^27 = -I acts as parity
    fid[n] = abs(np.vdot(psi_gold, U @ psi_gold))**2
print("golden orbit: fidelity 1 at n =", [n for n in fid if fid[n] > 1 - 1e-9], "; largest other =", f"{max(f for f in fid.values() if f < 0.99):.4f}",
      "at n =", [n for n in fid if 0.18 < fid[n] < 0.99], "; parity n = 27:", f"{fid[27]:.5f}")
```

## Scope and remarks

**What is proved, certified and computed.**

- *Proved exactly:* Theorem 1, the transfer from Theorem 2 to Corollary 3, the reduction inequality in Theorem 4, and the bound for the three surviving elements.
- *Certified with interval arithmetic:* the two inequalities of Theorem 2.
- *Computed in double precision without rigorous error propagation:* the margins $3.3\times10^{-9}$ in Theorem 4 and the orbit fidelities.

**What is not claimed.** We do not prove that an exact SIC exists near $\psi$. That would need either an existence certificate for the polynomial system, for example a Krawczyk or Newton–Kantorovich argument, or an exact algebraic fiducial. By the conjectural framework of Appleby, Flammia and Kopp, such a fiducial would be Galois conjugate to a ghost SIC over an extension of $\mathbb Q(\sqrt\Delta)$ with $\Delta=(d+1)(d-3)=11660=2^2\cdot2915$, so over an extension of $\mathbb Q(\sqrt{2915})$ [AFK25]. We do not claim that the stabilizer of a putative nearby exact SIC equals the near-stabilizer found here.

**The golden frame is a change of coordinates.** Because 3 divides $109-1$, every element of order 3 and trace $-1$ in $SL_2(\mathbb F_{109})$ is diagonalizable with eigenvalues the two primitive cube roots of unity, and any two such elements are conjugate in $SL_2(\mathbb F_{109})$. So the existence of some $G$ with $GF_zG^{-1}=C^{18}$ is automatic. Theorem 1(b) exhibits one, and any $G$ composed on the right with an element of the centralizer of $F_z$ also works. The content of the golden-frame statement is therefore that the golden clock's own power $C^{18}$ is a Zauner symmetry of the moved fiducial, with exact control of the eigenspace and the phase. The golden map enters as a frame. Its field $\mathbb Q(\sqrt5)$ is not the field attached to the SIC at $d=109$, whose discriminant has squarefree part $2915=5\cdot11\cdot53$. The Fibonacci–Lucas SICs of Grassl and Scott [GS17], which carry extra Fibonacci symmetry, occur at $d=L_{2k}+1\in\{4,8,19,48,124,323,844,\dots\}$, and 109 is not of that form.

**Relation to known results.** The 109a fiducial and its Zauner symmetry are Scott's [Sco17], whose table records $\lvert S\rvert\ge3$ and $S\ni F_z$ for $91\le d\le121$. The present stabilizer of order exactly 3, with no anti-unitary element, is consistent with that entry and sharper. We did not find it stated in [Sco17], in the earlier computer study [SG10] (which covers $d\le50$), or in [AFK25]. The Weil formula is Appleby's [App05]. The quantized golden cat map is classical [HB80].

## References

- [AFK25] M. Appleby, S. T. Flammia, G. S. Kopp, "A constructive approach to Zauner's conjecture via the Stark conjectures," arXiv:2501.03970 (2025).
- [App05] D. M. Appleby, "SIC-POVMs and the extended Clifford group," J. Math. Phys. 46, 052107 (2005). arXiv:quant-ph/0412001.
- [FHS17] C. A. Fuchs, M. C. Hoang, B. C. Stacey, "The SIC question: history and state of play," Axioms 6, 21 (2017). arXiv:1703.07901.
- [GS17] M. Grassl, A. J. Scott, "Fibonacci–Lucas SIC-POVMs," J. Math. Phys. 58, 122201 (2017). arXiv:1707.02944.
- [HB80] J. H. Hannay, M. V. Berry, "Quantization of linear maps on a torus – Fresnel diffraction by a periodic grating," Physica D 1, 267 (1980).
- [IR90] K. Ireland, M. Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Graduate Texts in Mathematics 84, Springer (1990), Chapter 6.
- [Joh17] F. Johansson, "Arb: efficient arbitrary-precision midpoint-radius interval arithmetic," IEEE Trans. Comput. 66, 1281 (2017). arXiv:1611.02831.
- [RBSC04] J. M. Renes, R. Blume-Kohout, A. J. Scott, C. M. Caves, "Symmetric informationally complete quantum measurements," J. Math. Phys. 45, 2171 (2004). arXiv:quant-ph/0310075.
- [Sco17] A. J. Scott, "SICs: Extending the list of solutions," arXiv:1703.03993 (2017). Fiducials in the source archive.
- [SG10] A. J. Scott, M. Grassl, "Symmetric informationally complete positive-operator-valued measures: a new computer study," J. Math. Phys. 51, 042203 (2010). arXiv:0910.5784.
- [Zau11] G. Zauner, "Quantum designs: foundations of a noncommutative design theory," Int. J. Quantum Inf. 9, 445 (2011). English translation of the 1999 doctoral thesis.
