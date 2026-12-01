# Teleportation with incomplete Bell records

## Abstract

In teleportation of an $N$-level system the receiver undoes a Weyl (generalized Pauli) error whose label $x\in\mathbb Z_N^2$ is the sender's Bell outcome. We study classical records that reveal only some linear functions of $x$: a fixed readout row $w$ is read at several ticks of a clock $\gamma\in SL_2(\mathbb Z_N)$ that acts on the Bell labels. We prove that the labels left unresolved always form a cyclic group of order $D=\gcd\bigl(N,\ \beta\,U_{g_*}(\operatorname{tr}\gamma)\bigr)$, where $\beta=\det[w;\,w\gamma]$, $g_*$ is the gcd of the reading times and $U_n$ is the Lucas sequence of the trace. After any correction consistent with the record, the channel is conjugate by an explicit Clifford unitary to complete dephasing of a $D$-level factor tensored with the identity on an $N/D$-level factor, and the largest exactly recoverable code has dimension $N/D$. For the golden clock $C$, the square of the Fibonacci matrix, the Lucas numbers are $U_g(3)=F_{2g}$. At $N=109^e$, for readout rows off the golden eigenlines modulo 109, the number of dephased base-109 digits is $0$ when $27\nmid g_*$ and $\min\bigl(e,1+v_{109}(g_*/27)\bigr)$ when $27\mid g_*$. Readout rows lying on a golden eigenline modulo 109 lose at least one digit under every schedule.

## Problem

Fix $N\ge2$. In standard teleportation of an $N$-level system [BBCJPW93, Wer01], Alice makes a complete Bell measurement and obtains a uniformly random label $x\in\mathbb Z_N^2$. Bob then holds $D(x)^\dagger\rho D(x)$, where $\rho$ is the input and $D(x)$ is a Weyl operator, and he recovers $\rho$ by applying $D(x)$. Suppose instead that the classical record reaching Bob contains only the residues

$$
r_i = w\,\gamma^{t_i}\,x \bmod N,\qquad i=0,1,\dots,k,
$$

where $w\in\mathbb Z_N^2$ is a fixed row vector, $\gamma\in SL_2(\mathbb Z_N)$ is a fixed matrix (the clock), and $0=t_0<t_1<\dots<t_k$ are integer reading times (ticks). Bob applies $D(\hat x)$ for some label $\hat x$ consistent with the record. We ask:

1. which labels remain unresolved;
2. what channel the corrected system undergoes;
3. how large a quantum code survives one use exactly;
4. for the golden clock at dimensions $N=109^e$, how these answers depend on the reading times.

## Main result

Notation used in the statements is defined in the next section. Throughout, $P$ is any integer with $P\equiv\operatorname{tr}\gamma \pmod N$, $U_n=U_n(P)$ is the Lucas sequence $U_0=0$, $U_1=1$, $U_{n+1}=PU_n-U_{n-1}$, the readout row $w=(w_1,w_2)$ is primitive, $\beta=\det[w;\,w\gamma]=w_1(w\gamma)_2-w_2(w\gamma)_1$, and $g_*=\gcd(t_1,\dots,t_k)$, with $g_*=0$ when $k=0$.

> **Theorem 1 (unresolved group and corrected channel).** Put $D=\gcd\bigl(N,\ \beta\,U_{g_*}\bigr)$.
>
> **(a)** The unresolved group $K=\{x\in\mathbb Z_N^2:\ w\gamma^{t_i}x\equiv0\ \text{for } i=0,\dots,k\}$ is cyclic of order $D$. Explicitly $K=\langle (N/D)\,v\rangle$ with the primitive vector $v=(-w_2,\,w_1)^{\mathsf T}$.
>
> **(b)** For every record value and every label $\hat x$ consistent with it, the corrected channel is the Weyl twirl $\Lambda_K(\rho)=\frac1D\sum_{k\in K}D(k)\,\rho\,D(k)^\dagger$. It does not depend on the record or on $\hat x$.
>
> **(c)** There is an explicit Clifford unitary $W$ on $\mathbb C^N$ such that $\Lambda_K=\mathrm{Ad}_{W^\dagger}\circ(\Delta_D\otimes\mathrm{id}_{N/D})\circ\mathrm{Ad}_W$, where $\mathbb C^N\cong\mathbb C^D\otimes\mathbb C^{N/D}$ through $|r+Dq\rangle\mapsto|r\rangle|q\rangle$ $(0\le r<D,\ 0\le q<N/D)$ and $\Delta_D$ is complete dephasing in the basis $\{|r\rangle\}$.
>
> **(d)** The largest subspace on which $\Lambda_K$ can be inverted exactly has dimension $N/D$. The entanglement fidelity of $\Lambda_K$ is $1/D$, and its average fidelity over Haar-random pure inputs is $(N/D+1)/(N+1)$.

The golden clock is

$$
C=\begin{pmatrix}2&1\\1&1\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}^{2},\qquad \operatorname{tr}C=3 .
$$

> **Theorem 2 (golden clock and the depth law at $N=109^e$).**
>
> **(a)** $U_n(3)=F_{2n}$ for all $n\ge0$, where $F_n$ are the Fibonacci numbers. For the first-coordinate readout $w=(1,0)$ one has $\beta=1$, so $D=\gcd(N,F_{2g_*})$.
>
> **(b)** Modulo 109, $C$ has eigenvalues $12$ and $100=12^{-1}$, each of multiplicative order 54. Hence $C$ has order 54 in $SL_2(\mathbb F_{109})$ and $C^{27}\equiv-I$.
>
> **(c)** Let $N=109^e$ with $e\ge1$ and let $w$ be primitive. Define $\lambda(0)=\infty$ and, for $g\ge1$, $\lambda(g)=0$ if $27\nmid g$ and $\lambda(g)=1+v_{109}(g/27)$ if $27\mid g$. Then $v_{109}(F_{2g})=\lambda(g)$ for all $g\ge0$, and $D=109^{\ell}$ with $\ell=\min\bigl(e,\ v_{109}(\beta)+\lambda(g_*)\bigr)$. In particular, if $109\nmid\beta$, for instance $w=(1,0)$, then
>
> $$\ell(g_*)=\begin{cases} e, & g_*=0,\\ 0, & g_*\ge1,\ 27\nmid g_*,\\ \min\bigl(e,\ 1+v_{109}(g_*/27)\bigr), & g_*\ge1,\ 27\mid g_*.\end{cases}$$
>
> For $w=(1,0)$ the corrected channel dephases exactly the $\ell$ lowest base-109 digits of the computational-basis index and leaves the top $e-\ell$ digits untouched, with $W=I$ in Theorem 1(c).

> **Corollary 3 (readout rows on golden eigenlines).** $\beta\equiv0\pmod{109}$ if and only if $w$ is a left eigenvector of $C$ modulo 109, that is, $w$ is proportional modulo 109 to $(1,10)$ (eigenvalue 12) or to $(1,98)$ (eigenvalue 100). For $w=(1,10)$ one has $\beta=-109$ exactly. At $N=109^e$ this readout hides $\ell=\min(e,1+\lambda(g_*))\ge1$ digits under every schedule, so no choice of reading times recovers the lowest digit.

## Setup and notation

**Arithmetic.** $\mathbb Z_N=\mathbb Z/N\mathbb Z$. Bell labels are column vectors $x=(x_1,x_2)^{\mathsf T}\in\mathbb Z_N^2$ and readout rows are row vectors. A vector is primitive if $\gcd(w_1,w_2,N)=1$. For a prime $p$, $v_p$ is the $p$-adic valuation, with $v_p(0)=\infty$. $\gcd(N,a)$ depends only on $a \bmod N$.

**Weyl operators.** Let $\omega=e^{2\pi i/N}$ and, on $\mathbb C^N$ with basis $\{|j\rangle\}_{j\in\mathbb Z_N}$, let $X|j\rangle=|j+1\rangle$ and $Z|j\rangle=\omega^j|j\rangle$. Put $D(x)=X^{x_1}Z^{x_2}$. Then $ZX=\omega XZ$, and

$$
D(x)D(y)=\omega^{x_2y_1}D(x+y),\qquad D(a)D(x)D(a)^\dagger=\omega^{a_2x_1-a_1x_2}D(x),\qquad \operatorname{tr}D(x)=N\,\delta_{x,0}.
$$

So $D(x)^\dagger$ is a phase times $D(-x)$, and the $N^2$ operators $N^{-1/2}D(x)$ are an orthonormal basis of the $N\times N$ matrices under the Hilbert–Schmidt inner product.

**Clifford unitaries.** A unitary $W$ realizes $A\in SL_2(\mathbb Z_N)$ if $WD(x)W^\dagger$ is a phase times $D(Ax)$ for every $x$. A Clifford unitary is a unitary that maps every Weyl operator to a phase times a Weyl operator. If $W_1$ realizes $A_1$ and $W_2$ realizes $A_2$, then $W_1W_2$ realizes $A_1A_2$. We write $\mathrm{Ad}_W(\rho)=W\rho W^\dagger$.

**Teleportation.** Let $|\Phi\rangle=N^{-1/2}\sum_j|j\rangle|j\rangle$ and $|\Phi_x\rangle=(D(x)\otimes1)|\Phi\rangle$. The $|\Phi_x\rangle$ form an orthonormal basis, the Bell basis. For any vector $|\phi\rangle$ one checks on basis vectors that $(\langle\Phi|_{A'A}\otimes1_B)(|\phi\rangle_{A'}|\Phi\rangle_{AB})=N^{-1}|\phi\rangle_B$. Applying this to $D(x)^\dagger|\psi\rangle$ gives

$$
|\psi\rangle_{A'}|\Phi\rangle_{AB}=\frac1N\sum_{x\in\mathbb Z_N^2}|\Phi_x\rangle_{A'A}\otimes D(x)^\dagger|\psi\rangle_B .
$$

So a complete Bell measurement gives a uniform $x$ and leaves Bob with $D(x)^\dagger|\psi\rangle$. The same holds when $A'$ is part of a larger entangled system.

**Record model.** The record is the tuple $(r_0,\dots,r_k)$ with $r_i=w\gamma^{t_i}x$, where $x$ is uniform on $\mathbb Z_N^2$. Bob applies $D(\hat x)$ for some $\hat x$ that produces the same record. One physical realization, which the theorems do not use, is the following. The operator $D(a)\otimes\overline{D(a)}$ on Alice's two systems has every Bell state as an eigenvector: using $(1\otimes M)|\Phi\rangle=(M^{\mathsf T}\otimes1)|\Phi\rangle$ one finds $(D(a)\otimes\overline{D(a)})|\Phi_x\rangle=\omega^{a_2x_1-a_1x_2}|\Phi_x\rangle$. Measuring it therefore reveals $w\,x$ with $w=(a_2,-a_1)$. If $U$ realizes $\gamma$, then $(U\otimes\overline U)|\Phi_x\rangle$ is a phase times $|\Phi_{\gamma x}\rangle$, so measuring the same operator after $t$ applications of $U\otimes\overline U$ reveals $w\gamma^tx$. Alice finally discards her two systems. Bob's state is then the uniform mixture of $D(x)^\dagger\rho D(x)$ over the labels $x$ compatible with the record, which is the record model.

**Channels and codes.** $\Delta_D(\tau)=\sum_{r=0}^{D-1}|r\rangle\langle r|\tau|r\rangle\langle r|$ is complete dephasing. A subspace $\mathcal C$ is exactly correctable for a channel $\Lambda$ if some channel $\mathcal R$ satisfies $\mathcal R(\Lambda(\rho))=\rho$ for every $\rho$ supported on $\mathcal C$. The entanglement fidelity is $F_e(\Lambda)=\langle\Phi|(\mathrm{id}\otimes\Lambda)(|\Phi\rangle\langle\Phi|)|\Phi\rangle$.

**Fibonacci numbers.** $F_0=0$, $F_1=1$, $F_{n+1}=F_n+F_{n-1}$. With $Q=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$ one has $Q^n=\left(\begin{smallmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{smallmatrix}\right)$ for $n\ge1$, by induction.

## Proof

### Lucas sequences

**Lemma A.** Let $\gamma$ be a $2\times2$ matrix over $\mathbb Z_N$ with $\det\gamma=1$ and $\operatorname{tr}\gamma\equiv P$. Then $\gamma^n=U_n\gamma-U_{n-1}I$ for all $n\ge1$.

*Proof.* By Cayley–Hamilton, $\gamma^2=P\gamma-I$. The case $n=1$ is $U_1=1$, $U_0=0$. If $\gamma^n=U_n\gamma-U_{n-1}I$, then $\gamma^{n+1}=U_n(P\gamma-I)-U_{n-1}\gamma=U_{n+1}\gamma-U_nI$. $\square$

**Lemma B.** For integers $m,n\ge1$, $U_{m+n}=U_mU_{n+1}-U_{m-1}U_n$, and $U_n^2-U_{n+1}U_{n-1}=1$.

*Proof.* Work in $R=\mathbb Z[P][y]/(y^2-Py+1)$, which is free over $\mathbb Z[P]$ with basis $\{1,y\}$. The computation of Lemma A gives $y^n=U_ny-U_{n-1}$ for $n\ge1$. Expanding $y^my^n$ and using $y^2=Py-1$, the coefficient of $y$ is $PU_mU_n-U_mU_{n-1}-U_{m-1}U_n=U_mU_{n+1}-U_{m-1}U_n$, and it equals the coefficient $U_{m+n}$ of $y^{m+n}$. These are polynomial identities in $P$, so they hold for every integer $P$. For the second identity, the companion matrix $A=\left(\begin{smallmatrix}P&-1\\1&0\end{smallmatrix}\right)$ satisfies $A^n=\left(\begin{smallmatrix}U_{n+1}&-U_n\\U_n&-U_{n-1}\end{smallmatrix}\right)$ by induction, and $\det A^n=1$. $\square$

**Lemma C (gcd reduction).** For $M\ge1$ the set $S_M=\{n\ge0:\ M\mid U_n\}$ equals $r_M\mathbb Z_{\ge0}$ for some $r_M\ge0$. Consequently, for $t_1,\dots,t_k\ge1$ with gcd $g_*$, $\gcd(N,U_{t_1},\dots,U_{t_k})=\gcd(N,U_{g_*})$.

*Proof.* $0\in S_M$. If $m,n\in S_M$ are positive, then $M\mid U_{m+n}$ by Lemma B. If $m>n$ are in $S_M$, then $U_m=U_{(m-n)+n}\equiv U_{m-n}U_{n+1}\pmod M$. Any common divisor of $U_n$ and $U_{n+1}$ divides $U_n^2-U_{n+1}U_{n-1}=1$, so $\gcd(U_{n+1},M)=1$ and $M\mid U_{m-n}$. A set of non-negative integers containing 0 and closed under sums and positive differences is $r\mathbb Z_{\ge0}$, with $r$ its least positive element, or $\{0\}$. For the consequence, let $M\mid N$. If $r_M=0$, neither side is divisible by $M$. Otherwise, $M$ divides every $U_{t_i}$ iff $r_M$ divides every $t_i$, iff $r_M\mid g_*$, iff $M\mid U_{g_*}$. Both gcds are the largest divisor of $N$ in the same set. $\square$

### Proof of Theorem 1

**(a)** Since $w$ is primitive there are integers $a,b,c$ with $aw_1+bw_2+cN=1$. Put $f=(-b,a)$, so that $\det[w;f]=w_1a+w_2b\equiv1$. The matrix $A$ with rows $w$ and $f$ is in $SL_2(\mathbb Z_N)$, and $y=Ax$ is a bijection of $\mathbb Z_N^2$. Write $w\gamma=a'w+b'f$. Taking determinants against $w$ gives $b'=\det[w;w\gamma]=\beta$. By Lemma A, the row read at tick $t_i\ge1$ is $w\gamma^{t_i}=U_{t_i}\,w\gamma-U_{t_i-1}\,w$, and the row at $t_0=0$ is $w$. The $\mathbb Z_N$-span of all rows is therefore the span of $w$ and $U_{t_1}w\gamma,\dots,U_{t_k}w\gamma$. The ideal of $\mathbb Z_N$ generated by $U_{t_1},\dots,U_{t_k}$ is generated by $c=\gcd(N,U_{t_1},\dots,U_{t_k})$, which equals $\gcd(N,U_{g_*})$ by Lemma C (and equals $N$ when $k=0$). Hence the span is that of $w$ and $c\,w\gamma=ca'w+c\beta f$, that is, of $w$ and $c\beta f$. So

$$
K=\{x:\ wx=0,\ c\beta\, fx=0\}=\{A^{-1}(0,y_2)^{\mathsf T}:\ c\beta\,y_2\equiv0\}.
$$

The solutions of $c\beta y_2\equiv0 \pmod N$ form the cyclic subgroup of $\mathbb Z_N$ of order $\gcd(N,c\beta)$, generated by $N/\gcd(N,c\beta)$. Also $\gcd(N,\beta\gcd(N,U_{g_*}))=\gcd(N,\gcd(\beta N,\beta U_{g_*}))=\gcd(N,\beta U_{g_*})=D$, and the case $\beta\equiv0$ gives $N$ on both sides. Finally $A^{-1}=\left(\begin{smallmatrix}f_2&-w_2\\-f_1&w_1\end{smallmatrix}\right)$, so $A^{-1}(0,1)^{\mathsf T}=(-w_2,w_1)^{\mathsf T}=v$, which is primitive because $w$ is. Hence $K=\langle (N/D)v\rangle$, cyclic of order $D$. $\square$

**(b)** The record map $x\mapsto(w\gamma^{t_i}x)_i$ is a group homomorphism with kernel $K$. Under the uniform prior, the conditional law of $x$ given a record value is uniform on the fiber, which is a coset $\hat x+K$. Bob's state given $x$ is $D(x)^\dagger\rho D(x)$, and after the correction it is $D(\hat x)D(x)^\dagger\rho D(x)D(\hat x)^\dagger$. By the Weyl relations $D(\hat x)D(x)^\dagger$ is a phase times $D(\hat x-x)$, and $k=\hat x-x$ is uniform on $K$ when $x$ is uniform on $\hat x+K$. Phases cancel under conjugation, which gives $\Lambda_K$. $\square$

**Lemma D (explicit Clifford unitaries).** Let $E_{21}(t)=\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)$, $E_{12}(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ and $S=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$.

1. For $t\in\mathbb Z$, the diagonal unitary $V_t=\sum_{j=0}^{N-1}c_t^{\,j}\,\omega^{t j(j-1)/2}|j\rangle\langle j|$ with $c_t=e^{i\pi t(N-1)/N}$ realizes $E_{21}(t)$.
2. The Fourier unitary $\mathcal F|j\rangle=N^{-1/2}\sum_k\omega^{jk}|k\rangle$ realizes $S$.
3. $\mathcal F V_{-t}\mathcal F^\dagger$ realizes $E_{12}(t)$.

*Proof.* (1) $V_t$ commutes with $Z$. For $0\le j\le N-2$, $V_tXV_t^\dagger|j\rangle=c_t\,\omega^{tj}|j+1\rangle=c_tXZ^t|j\rangle$. For $j=N-1$ the coefficient is $c_t^{-(N-1)}\omega^{-t(N-1)(N-2)/2}$, and it equals the required $c_t\omega^{t(N-1)}$ because $c_t^N\omega^{tN(N-1)/2}=e^{i\pi t(N-1)}e^{i\pi t(N-1)}=1$. So $V_tXV_t^\dagger=c_tXZ^t$ and $V_tZV_t^\dagger=Z$. Then $V_tD(x)V_t^\dagger$ is a phase times $(XZ^t)^{x_1}Z^{x_2}$, which is a phase times $D(x_1,tx_1+x_2)=D(E_{21}(t)x)$. (2) $\mathcal FX=Z\mathcal F$ and $\mathcal FZ=X^{-1}\mathcal F$, so $\mathcal FD(x)\mathcal F^\dagger$ is a phase times $Z^{x_1}X^{-x_2}$, which is a phase times $D(-x_2,x_1)=D(Sx)$. (3) $SE_{21}(-t)S^{-1}=E_{12}(t)$, and products of realizing unitaries realize products. $\square$

**Lemma E.** For every primitive $v\in\mathbb Z_N^2$ there are $t,s,u\in\mathbb Z_N$ with $M=E_{12}(-u)E_{21}(s)E_{12}(t)$ satisfying $Mv=(0,1)^{\mathsf T}$.

*Proof.* For each prime $p\mid N$ choose $t_p=0$ if $p\nmid v_1$ and $t_p=1$ otherwise. In the second case $p\nmid v_2$ by primitivity, so $p\nmid v_1+t_pv_2$ in both cases. By the Chinese remainder theorem choose $t\equiv t_p$ modulo every such $p$. Then $u=v_1+tv_2$ is a unit and $E_{12}(t)v=(u,v_2)$. With $s=(1-v_2)u^{-1}$, $E_{21}(s)(u,v_2)=(u,1)$, and $E_{12}(-u)(u,1)=(0,1)$. $\square$

**(c)** Let $v$ be as in (a), take $M$ from Lemma E, and let $W$ be the product of the three unitaries of Lemma D that realizes $M$. Then $WD(j(N/D)v)W^\dagger$ is a phase times $D(j(N/D)Mv)=Z^{jN/D}$. Hence, for every $\sigma$,

$$
W\,\Lambda_K(W^\dagger\sigma W)\,W^\dagger=\frac1D\sum_{j=0}^{D-1}Z^{jN/D}\sigma Z^{-jN/D}.
$$

Since $Z^{jN/D}|r+Dq\rangle=e^{2\pi i jr/D}|r+Dq\rangle$, the average multiplies the matrix element between $|r+Dq\rangle$ and $|r'+Dq'\rangle$ by $\frac1D\sum_je^{2\pi ij(r-r')/D}=\delta_{rr'}$. This is $\Delta_D\otimes\mathrm{id}_{N/D}$ in the stated identification. $W$ is Clifford by construction. $\square$

**(d)** By (c) it suffices to treat $\Lambda'=\Delta_D\otimes\mathrm{id}_{N/D}$, whose Kraus operators are $E_r=|r\rangle\langle r|\otimes I$. The subspace $|0\rangle\otimes\mathbb C^{N/D}$ is left pointwise invariant, which gives dimension $N/D$. Conversely, by the Knill–Laflamme theorem [KL97, Thm. 3.2] a code with projector $\Pi$ is exactly correctable iff $\Pi E_r^\dagger E_s\Pi=c_{rs}\Pi$ for all $r,s$. Taking $r=s$ gives $\Pi E_r\Pi=c_{rr}\Pi$ with $\sum_rc_{rr}=1$. For an $r$ with $c_{rr}>0$, $\operatorname{rank}\Pi=\operatorname{rank}(\Pi E_r\Pi)\le\operatorname{rank}E_r=N/D$. For the fidelities, $F_e(\Lambda_K)=\frac1D\sum_{k\in K}\lvert\operatorname{tr}D(k)/N\rvert^2=\frac1D$. The average fidelity of a channel on $\mathbb C^N$ is $(NF_e+1)/(N+1)$ [HHH99, Nie02], which gives $(N/D+1)/(N+1)$. $\square$

### Proof of Theorem 2

**(a)** $C=Q^2$, so the $(1,2)$ entry of $C^n=Q^{2n}$ is $F_{2n}$. By Lemma A, $C^n=U_n(3)C-U_{n-1}(3)I$, whose $(1,2)$ entry is $U_n(3)$. For $w=(1,0)$, $wC=(2,1)$ and $\beta=1\cdot1-0\cdot2=1$.

**(b)** $x^2-3x+1\equiv(x-12)(x-100)\pmod{109}$, since $12+100=112\equiv3$ and $12\cdot100=1200=11\cdot109+1$. A direct computation shows that 12 has multiplicative order 54 modulo 109, with $12^{27}\equiv-1$, and $100=12^{-1}$ has the same order. Since $C$ is diagonalizable over $\mathbb F_{109}$ with these eigenvalues, $C^n\equiv I$ iff $54\mid n$, and $C^{27}\equiv-I$.

**Lemma F (109-adic valuations).** Write $U_n=U_n(3)=F_{2n}$. Then $109\mid U_n$ iff $27\mid n$, and $v_{109}(U_{27m})=1+v_{109}(m)$ for $m\ge1$.

*Proof.* By (b), $C^{27}=-I+109A$ for an integer matrix $A$. Its $(1,2)$ entry is $A_{12}=U_{27}/109=F_{54}/109=791{,}445{,}608\equiv96\pmod{109}$, which is nonzero. By the binomial theorem,

$$
C^{27m}=(-1)^m\sum_{j=0}^{m}\binom mj(-109)^jA^j .
$$

The $(1,2)$ entry of the left side is $U_{27m}$. The $j=0$ term has $(1,2)$ entry 0 and the $j=1$ term contributes $(-1)^{m+1}\,109\,m\,A_{12}$. For $j\ge2$, $\binom mj=\frac mj\binom{m-1}{j-1}$ gives $v_{109}\bigl(\binom mj109^j\bigr)\ge v_{109}(m)+j-v_{109}(j)\ge v_{109}(m)+2$, because $j\ge2$ and $j\ge109^{v_{109}(j)}\ge v_{109}(j)+2$ when $v_{109}(j)\ge1$. Hence $U_{27m}\equiv(-1)^{m+1}109\,mA_{12}\pmod{109^{v_{109}(m)+2}}$, and since $109\nmid A_{12}$, $v_{109}(U_{27m})=1+v_{109}(m)$. For the first claim, $S_{109}=r\mathbb Z_{\ge0}$ by Lemma C. It contains 27, so $r\in\{1,3,9,27\}$. Since $U_1=1$, $U_3=8$ and $U_9=2584=23\cdot109+77$ are not divisible by 109, $r=27$. $\square$

**(c)** By Theorem 1 and part (a), $D=\gcd(109^e,\beta F_{2g_*})=109^{\min(e,\ v_{109}(\beta)+v_{109}(F_{2g_*}))}$. Lemma F gives $v_{109}(F_{2g})=v_{109}(U_g)=\lambda(g)$ for $g\ge1$, and $F_0=0$ gives $\lambda(0)=\infty$. For $w=(1,0)$, $v=(0,1)^{\mathsf T}$ and $K=\{(0,jN/D)\}$, so $\Lambda_K$ averages $Z^{jN/D}$. This is the computation in the proof of Theorem 1(c) with $W=I$. With $N=109^e$ and $D=109^\ell$, the index $r=j \bmod 109^\ell$ consists of the $\ell$ lowest base-109 digits. $\square$

### Proof of Corollary 3

For a prime $p$ and $w\not\equiv0 \pmod p$, $\det[w;wC]\equiv0 \pmod p$ iff $wC$ is a multiple of $w$ modulo $p$, that is, iff $w$ is a left eigenvector of $C$ modulo $p$. The left eigenvectors of $C$ modulo 109 are the multiples of $(1,10)$, since $(1,10)C=(12,11)\equiv12\,(1,10)$, and of $(1,98)$, since $(1,98)C=(100,99)\equiv100\,(1,98)$. For $w=(1,10)$, $\beta=1\cdot11-10\cdot12=-109$, so $v_{109}(\beta)=1$, and Theorem 2(c) gives $\ell=\min(e,1+\lambda(g_*))\ge1$. $\square$

## Checks and worked examples

**Dimension $109^3$.** The number $\ell$ of dephased base-109 digits, from Theorem 2(c) and confirmed by computing $\gcd(109^3,\beta F_{2g})$ exactly:

| gap $g$ | $\lambda(g)$ | row $(1,0)$: $\ell$ | row $(1,10)$: $\ell$ |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 1 |
| 27 | 1 | 1 | 2 |
| 28 | 0 | 0 | 1 |
| 54 | 1 | 1 | 2 |
| $2943=27\cdot109$ | 2 | 2 | 3 |
| $320787=27\cdot109^2$ | 3 | 3 | 3 |

Gap 27 is blind for the row $(1,0)$ because $C^{27}\equiv-I$: the reading at tick 27 is minus the reading at tick 0 modulo 109. The full state returns only at tick 54. Gap 28 breaks the blindness and resolves every digit for the row $(1,0)$, while the eigenline row $(1,10)$ still loses its lowest digit.

**Several readings.** At $N=109^3$ with row $(1,0)$, ticks $\{0,2943,5886\}$ have $g_*=2943$ and leave one coherent digit. Adding tick 27 lowers $g_*$ to 27 and leaves two. Adding tick 28 as well gives $g_*=1$ and leaves all three.

**Mixed dimension $N=37\cdot109^2$, row $(1,0)$.** The prime 37 first divides a Fibonacci number at $F_{19}=4181=37\cdot113$. Exact computation of $\gcd(N,F_{2g})$ gives $D=37$ at gap 19, $D=109$ at gap 27, $D=37\cdot109$ at gap $19\cdot27=513$, and $D=109^2$ at gap $27\cdot109=2943$. In each case the dephased factor is the one whose prime divides $F_{2g}$, as the Chinese remainder theorem predicts.

**Computational checks.** The reproduction script at the end of this section runs in about a second in pure Python. It gives the following results.

1. Theorem 1(a) by brute-force enumeration of $K$: 300 of 300 random cases agree. The cases use random $\gamma\in SL_2(\mathbb Z_N)$, primitive $w$, one to four readings, and $N\in\{4,\dots,49\}$, including non-prime-power and even $N$.
2. $U_g(3)=F_{2g}$ for $g<1000$.
3. $C^{27}+I\equiv0 \pmod{109}$ with $A_{12}\equiv96$, and $C$ has order 54 modulo 109.
4. The depth law at $e=1,\dots,4$ against $\gcd(109^e,F_{2g})$ computed by fast doubling: 1848 gaps, including $27\cdot109^2$ and $27\cdot109^3$, and 0 mismatches.

Separately, the Clifford conjugation of Theorem 1(c) was checked numerically with the explicit unitaries of Lemma D. At $N=12$, $D=4$, for seven primitive $v$, the operator identity holds on random states to $2\times10^{-15}$.

### Reproduction script

Python 3, standard library only.

```python
# Checks for "Teleportation with incomplete Bell records". Pure Python 3, runs in about a second.
import math, random
random.seed(1)

def mat_mul(A, B, N):
    return [[(A[i][0]*B[0][j] + A[i][1]*B[1][j]) % N for j in range(2)] for i in range(2)]

def mat_pow(A, n, N):
    R = [[1, 0], [0, 1]]
    for _ in range(n):
        R = mat_mul(R, A, N)
    return R

def lucas_U(P, n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, P*b - a
    return a

def random_sl2(N):
    M = [[1, 0], [0, 1]]
    for _ in range(random.randint(1, 6)):
        k = random.randint(-3, 3)
        M = mat_mul(M, random.choice([[[1, k], [0, 1]], [[1, 0], [k, 1]], [[0, -1], [1, 0]]]), N)
    return M

# 1. Theorem 1(a) by brute-force enumeration of the unresolved group K.
ok = 0
for trial in range(300):
    N = random.choice([4, 6, 8, 9, 10, 12, 15, 16, 18, 20, 25, 27, 30, 36, 45, 49])
    g = random_sl2(N)
    while True:
        w = (random.randrange(N), random.randrange(N))
        if math.gcd(math.gcd(*w), N) == 1:
            break
    ticks = [0] + sorted(random.sample(range(1, 30), random.randint(0, 3)))
    rows = []
    for t in ticks:
        G = mat_pow(g, t, N)
        rows.append(((w[0]*G[0][0] + w[1]*G[1][0]) % N, (w[0]*G[0][1] + w[1]*G[1][1]) % N))
    K = [(x, y) for x in range(N) for y in range(N) if all((r[0]*x + r[1]*y) % N == 0 for r in rows)]
    gstar = 0
    for t in ticks[1:]:
        gstar = math.gcd(gstar, t)
    wg = ((w[0]*g[0][0] + w[1]*g[1][0]) % N, (w[0]*g[0][1] + w[1]*g[1][1]) % N)
    beta = w[0]*wg[1] - w[1]*wg[0]
    D = math.gcd(N, beta*lucas_U(g[0][0] + g[1][1], gstar))
    cyclic = max(N // math.gcd(N, math.gcd(x, y)) for (x, y) in K) == len(K)
    ok += (len(K) == D and cyclic)
print("Theorem 1(a), brute force:", ok, "of 300 cases agree")

# 2. Golden clock: U_g(3) = F_{2g}; C^27 = -I + 109 A with A_12 = 96 mod 109.
F = [0, 1]
for _ in range(3000):
    F.append(F[-1] + F[-2])
print("U_g(3) = F_2g for g < 1000:", all(lucas_U(3, g) == F[2*g] for g in range(1000)))
C = [[2, 1], [1, 1]]
C27 = mat_pow(C, 27, 10**30)  # exact: entries of C^27 are below 10^12
print("C^27 + I = 109 A:", all((C27[i][j] + (i == j)) % 109 == 0 for i in range(2) for j in range(2)),
      " A_12 mod 109 =", (F[54] // 109) % 109, " order of C mod 109:",
      next(n for n in range(1, 200) if mat_pow(C, n, 109) == [[1, 0], [0, 1]]))

# 3. Depth law at N = 109^e, e = 1..4, against exact gcd(109^e, F_2g) by fast doubling.
def fib_mod(n, M):
    def fd(k):
        if k == 0:
            return (0, 1)
        a, b = fd(k >> 1)
        c, d = (a*((2*b - a) % M)) % M, (a*a + b*b) % M
        return (d, (c + d) % M) if k & 1 else (c, d)
    return fd(n)[0]
def v109(x):
    v = 0
    while x % 109 == 0:
        x //= 109; v += 1
    return v
bad = total = 0
for e in range(1, 5):
    M = 109**e
    for g in list(range(1, 400)) + [27*m for m in range(1, 60)] + [27*109, 2*27*109, 27*109**2, 27*109**3]:
        ell = round(math.log(math.gcd(M, fib_mod(2*g, M)), 109))
        pred = 0 if g % 27 else min(e, 1 + v109(g // 27))
        total += 1; bad += (ell != pred)
print("depth law:", total, "gaps,", bad, "mismatches")

# 4. Worked examples.
w = (1, 10); wC = (2*w[0] + w[1], w[0] + w[1])
print("row (1,10): wC =", wC, "= 12 w mod 109:", (wC[0] - 12*w[0]) % 109 == 0 and (wC[1] - 12*w[1]) % 109 == 0,
      " beta =", w[0]*wC[1] - w[1]*wC[0])
for g in (1, 27, 28, 54, 2943, 27*109**2):
    D0 = math.gcd(109**3, fib_mod(2*g, 109**3)); D1 = math.gcd(109**3, -109*fib_mod(2*g, 109**3))
    print("N = 109^3, gap", g, ": hidden digits, row (1,0):", round(math.log(D0, 109)), " row (1,10):", round(math.log(D1, 109)))
N = 37*109**2
for g in (19, 27, 19*27, 27*109):
    print("N = 37*109^2, gap", g, ": D =", math.gcd(N, fib_mod(2*g, N)))
```

Expected output: 300 of 300 agreements, `True` twice, `A_12 mod 109 = 96`, order 54, 1848 gaps with 0 mismatches, $\beta=-109$, the table above, and $D=37,\,109,\,4033,\,11881$ for the mixed dimension.

## Scope and remarks

**Scope.** The model is ideal: perfect readings, exact Clifford updates, an exactly maximally entangled resource, and a noiseless classical record. Theorem 1 holds for every $N\ge2$, including even $N$, every clock in $SL_2(\mathbb Z_N)$ and every primitive readout row. Theorem 2(c) is specific to $p=109$ through the facts that 27 is the first index $n$ with $109\mid F_{2n}$ and that $v_{109}(F_{54})=1$.

**What is not claimed.** We do not claim optimality of the correction beyond one-use exact codes, nor do we compute capacities or behavior under noise. The record model fixes which linear functions of $x$ are read. Other measurement strategies for Alice are outside its scope.

**Relation to known results.** Several ingredients are classical or standard:

1. Teleportation with Weyl corrections [BBCJPW93, Wer01].
2. The fact that an unknown part of a Pauli frame becomes a random Pauli error after a consistent correction.
3. Strong divisibility of Lucas sequences, $\gcd(U_m,U_n)=\lvert U_{\gcd(m,n)}\rvert$ for coprime parameters [Luc78], which Lemma C reproves in the modular form needed here.
4. The $p$-adic valuations of Fibonacci numbers [Len95], of which Lemma F is the case $p=109$.
5. The quantized cat map, which realizes $C$ as a Clifford unitary [HB80].

Clifford realizations of $SL_2(\mathbb Z_N)$ are standard [App05]. Lemma D is included because the proof needs explicit unitaries for every $N$, including even $N$. We did not find the gcd–Lucas description of the unresolved group (Theorem 1(a)), the factor $\beta$, or the base-109 depth law in the literature we checked, and we did not run a systematic search.

**Why $\beta$ matters.** A row that is an eigenvector of the clock modulo $p$ reads, up to a scalar, the same functional at every tick modulo $p$, so its readings can never separate the second coordinate modulo $p$. The factor $\beta$ records this. A golden-eigenline row loses a digit no matter how the ticks are chosen, and the repair is a row off the eigenlines rather than a different schedule.

## References

- [App05] D. M. Appleby, "SIC-POVMs and the extended Clifford group," J. Math. Phys. 46, 052107 (2005). arXiv:quant-ph/0412001.
- [BBCJPW93] C. H. Bennett, G. Brassard, C. Crépeau, R. Jozsa, A. Peres, W. K. Wootters, "Teleporting an unknown quantum state via dual classical and Einstein–Podolsky–Rosen channels," Phys. Rev. Lett. 70, 1895 (1993). doi:10.1103/PhysRevLett.70.1895.
- [HB80] J. H. Hannay, M. V. Berry, "Quantization of linear maps on a torus – Fresnel diffraction by a periodic grating," Physica D 1, 267 (1980). doi:10.1016/0167-2789(80)90026-3.
- [HHH99] M. Horodecki, P. Horodecki, R. Horodecki, "General teleportation channel, singlet fraction, and quasidistillation," Phys. Rev. A 60, 1888 (1999). arXiv:quant-ph/9807091.
- [KL97] E. Knill, R. Laflamme, "Theory of quantum error-correcting codes," Phys. Rev. A 55, 900 (1997). arXiv:quant-ph/9604034.
- [Len95] T. Lengyel, "The order of the Fibonacci and Lucas numbers," Fibonacci Quart. 33, 234–239 (1995).
- [Luc78] É. Lucas, "Théorie des fonctions numériques simplement périodiques," Amer. J. Math. 1, 184–240 and 289–321 (1878).
- [Nie02] M. A. Nielsen, "A simple formula for the average gate fidelity of a quantum dynamical operation," Phys. Lett. A 303, 249 (2002). arXiv:quant-ph/0205035.
- [Wer01] R. F. Werner, "All teleportation and dense coding schemes," J. Phys. A 34, 7081 (2001). arXiv:quant-ph/0003070.
