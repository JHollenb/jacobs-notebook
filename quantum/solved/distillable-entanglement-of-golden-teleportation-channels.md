# Distillable entanglement of golden teleportation channels

## Abstract

When a qudit is teleported with an incomplete record of the Bell outcome, the receiver's corrected channel is a uniform twirl over the unresolved Weyl errors. We consider every such twirl over a cyclic group of $D$ Weyl operators in dimension $N$, and the golden teleportation channels in which the first Bell coordinate is read at ticks $0$ and $g$ of the golden clock $C$. We show that the Choi state of each channel is, up to local unitaries, a flagged maximally entangled state $\frac1D\sum_r|rr\rangle\langle rr|\otimes\Phi_{N/D}$. Its distillable entanglement, entanglement cost and logarithmic negativity all equal $\log_2(N/D)$, and one copy yields the distillable entanglement with zero error. For the golden channels at $N=109^e$ this gives $E_D=(e-\ell(g))\log_2109$, where $\ell(g)=0$ if $27\nmid g$ and $\ell(g)=\min(e,1+v_{109}(g/27))$ if $27\mid g$. Every member of the family is either separable or distillable. In particular the family contains no bound-entangled state, with or without a positive partial transpose. The argument is elementary, and we record it to settle the question for this family.

## Problem

Fix $N\ge2$ and let $D(x)$, $x\in\mathbb Z_N^2$, be the Weyl operators on $\mathbb C^N$. For a subgroup $K\le\mathbb Z_N^2$ define the Weyl twirl

$$
\Lambda_K(\rho)=\frac1{\lvert K\rvert}\sum_{k\in K}D(k)\,\rho\,D(k)^\dagger .
$$

The family $\mathfrak F$ studied here consists of the twirls $\Lambda_K$ with $K$ cyclic, of any order $D\mid N$, together with their Choi states $\rho_K=(\mathrm{id}\otimes\Lambda_K)(|\Phi_N\rangle\langle\Phi_N|)$. The golden teleportation channels are the members that arise as follows.

1. A qudit of dimension $N$ is teleported through $|\Phi_N\rangle$.
2. Alice's Bell label $x=(x_1,x_2)$ is read only through its first coordinate, at tick 0 and again at tick $g\ge1$, after $g$ applications of the golden Clifford update. The update acts on the labels by the golden matrix

$$
C=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
$$

3. Bob corrects with any label consistent with the two readings.

We ask for the distillable entanglement of every $\rho_K$, for its value on the golden channels at $N=109^e$, and whether the family contains bound-entangled states, either PPT-entangled or NPT bound-entangled.

## Main result

> **Theorem 1 (the cyclic Weyl-twirl family).** Let $K\le\mathbb Z_N^2$ be cyclic of order $D$. Then:
>
> **(a)** $K=\langle (N/D)v\rangle$ for some primitive $v\in\mathbb Z_N^2$. There are unitaries $V_A,V_B$ on $\mathbb C^N$ with $(V_A\otimes V_B)\rho_K(V_A\otimes V_B)^\dagger=\sigma_{N,D}$, where, under $\mathbb C^N\cong\mathbb C^D\otimes\mathbb C^{N/D}$ via $|r+Dq\rangle\mapsto|r\rangle|q\rangle$ on each side,
>
> $$\sigma_{N,D}=\frac1D\sum_{r=0}^{D-1}|rr\rangle\langle rr|\otimes\Phi_{N/D}.$$
>
> **(b)** $E_D(\rho_K)=E_C(\rho_K)=E_N(\rho_K)=\log_2(N/D)$. A single copy is converted to the maximally entangled state $\Phi_{N/D}$ with probability one by local measurements, with no communication.
>
> **(c)** The following are equivalent: $\rho_K$ is entangled; $\rho_K$ is NPT; $\rho_K$ is distillable; $D<N$. When $D=N$, $\rho_K=\frac1N\sum_r|rr\rangle\langle rr|$ up to local unitaries, which is separable.
>
> **(d)** Consequently no member of $\mathfrak F$ is bound entangled: none is PPT-entangled, and none is NPT bound-entangled.

> **Theorem 2 (golden teleportation channels).** In the golden teleportation protocol with readings at ticks $0$ and $g\ge1$, the corrected channel is $\Lambda_K$ with $K=\{(0,y):F_{2g}\,y\equiv0 \pmod N\}$, a cyclic group of order $\gcd(N,F_{2g})$, where $F_n$ are the Fibonacci numbers. For $N=109^e$, $\lvert K\rvert=109^{\ell(g)}$ with
>
> $$\ell(g)=\begin{cases}0,&27\nmid g,\\ \min\bigl(e,\ 1+v_{109}(g/27)\bigr),&27\mid g,\end{cases}$$
>
> and therefore
>
> $$E_D=E_C=E_N=\bigl(e-\ell(g)\bigr)\log_2109\ \text{ ebits}.$$

## Setup and notation

**Weyl operators.** On $\mathbb C^N$ with basis $\{|j\rangle\}_{j\in\mathbb Z_N}$, let $\omega=e^{2\pi i/N}$, $X|j\rangle=|j+1\rangle$, $Z|j\rangle=\omega^j|j\rangle$, $D(x)=X^{x_1}Z^{x_2}$. Then $D(x)D(y)=\omega^{x_2y_1}D(x+y)$ and $\operatorname{tr}D(x)=N\delta_{x,0}$. A vector $v\in\mathbb Z_N^2$ is primitive if $\gcd(v_1,v_2,N)=1$.

**States.** $|\Phi_m\rangle=m^{-1/2}\sum_{j=0}^{m-1}|j\rangle|j\rangle$, and $\Phi_m$ also denotes its projector. The flip operator on $\mathbb C^m\otimes\mathbb C^m$ is $\mathbb F|ij\rangle=|ji\rangle$. The partial transpose $\Gamma$ is taken on the second party. A state is PPT if $\rho^\Gamma\ge0$ and NPT otherwise. PPT states are undistillable [HHH98]. A state is bound entangled if it is entangled and $E_D=0$. Whether NPT bound-entangled states exist is open [DSSTT00, DCLB00].

**Entanglement measures.**

1. $E_D$ is the distillable entanglement, the optimal asymptotic rate of ebits obtainable by LOCC with vanishing error [BDSW96].
2. $E_C$ is the entanglement cost [HHT01].
3. $E_F$ is the entanglement of formation [BDSW96].
4. $E_N(\rho)=\log_2\lVert\rho^\Gamma\rVert_1$ is the logarithmic negativity [VW02].

The facts used are:

- $E_D\le E_N$ [VW02].
- $E_D\le E_C\le E_F$ [BDSW96, HHT01].
- $E_F(\rho)\le\sum_ip_iS(\operatorname{tr}_B\psi_i)$ for every pure-state decomposition $\rho=\sum_ip_i\psi_i$, by definition.
- $\lVert\rho^\Gamma\rVert_1$ is invariant under local unitaries, because $\bigl((A\otimes B)\rho(A\otimes B)^\dagger\bigr)^\Gamma=(A\otimes\overline B)\rho^\Gamma(A\otimes\overline B)^\dagger$.

**Teleportation.** With $|\Phi_x\rangle=(D(x)\otimes1)|\Phi_N\rangle$, one has $|\psi\rangle_{A'}|\Phi_N\rangle_{AB}=\frac1N\sum_x|\Phi_x\rangle_{A'A}\otimes D(x)^\dagger|\psi\rangle_B$ [BBCJPW93, Wer01]. So Bell outcome $x$ is uniform and leaves Bob with $D(x)^\dagger\rho D(x)$.

**Golden protocol.** Let $Q=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$, so $C=Q^2$ and $C^n=\left(\begin{smallmatrix}F_{2n+1}&F_{2n}\\F_{2n}&F_{2n-1}\end{smallmatrix}\right)$. The reading at tick $t$ returns the first coordinate of $C^tx$ modulo $N$. One way to realize this is to measure the Bell observable $D(a)\otimes\overline{D(a)}$, of which every $|\Phi_x\rangle$ is an eigenvector, and to apply between readings $U\otimes\overline U$, where $U$ is a Clifford unitary realizing $C$ on Weyl labels. The theorems use only the record model: the first coordinates of $x$ and of $C^gx$.

## Proof

**Lemma 1 (cyclic subgroups).** Every cyclic $K\le\mathbb Z_N^2$ of order $D$ equals $\langle(N/D)v\rangle$ for some primitive $v$.

*Proof.* Let $k$ generate $K$. Its order is $N/\gcd(k_1,k_2,N)$, so $\gcd(k_1,k_2,N)=N/D$ and $k=(N/D)v'$ with $\gcd(v'_1,v'_2,D)=1$. For each prime $p\mid N$ with $p\nmid D$, choose $z_p\in\mathbb Z_p^2$ with $v'+Dz_p\equiv(1,0) \pmod p$, which is possible because $D$ is invertible modulo $p$. By the Chinese remainder theorem pick $z$ with $z\equiv z_p$ modulo each such $p$, and put $v=v'+Dz$. Then $v$ is nonzero modulo every prime dividing $N$: for $p\mid D$ because $v\equiv v' \pmod p$ and $\gcd(v'_1,v'_2,D)=1$, and for $p\nmid D$ by construction. So $v$ is primitive, and $(N/D)v=k+Nz\equiv k$. $\square$

**Lemma 2 (diagonalization).** For primitive $v$, $D(v)$ has $N$ distinct eigenvalues $\lambda\omega^n$, $n\in\mathbb Z_N$, with eigenvectors $|e_n\rangle$. For $K=\langle(N/D)v\rangle$, $\Lambda_K$ multiplies $|e_n\rangle\langle e_{n'}|$ by $1$ if $n\equiv n' \pmod D$ and by $0$ otherwise.

*Proof.* $D(v)^t$ is a phase times $D(tv)$, and $tv\ne0$ for $0<t<N$ because $v$ is primitive, so $\operatorname{tr}D(v)^t=0$ for $0<t<N$, while $D(v)^N=cI$ with $\lvert c\rvert=1$. With $\lambda^N=c$, the eigenvalue multiplicities $m_n$ of $\lambda^{-1}D(v)$ at $\omega^n$ satisfy $\sum_nm_n\omega^{nt}=N\delta_{t,0}$ for $0\le t<N$, so $m_n=1$ by Fourier inversion. The element $j(N/D)v$ of $K$ has $D(j(N/D)v)$ equal to a phase times $D(v)^{jN/D}$, which acts on $|e_n\rangle$ as a $j$-dependent phase times $e^{2\pi ijn/D}$. The $j$-dependent phase cancels in $D(k)\,\cdot\,D(k)^\dagger$, and $\frac1D\sum_{j=0}^{D-1}e^{2\pi ij(n-n')/D}=[n\equiv n' \bmod D]$. $\square$

**Proof of Theorem 1.** (a) Lemma 1 provides $v$. Let $V$ be the unitary $|e_n\rangle\mapsto|n\rangle$, and write $n=r+Dq$ with $0\le r<D$ and $0\le q<N/D$. By Lemma 2, $\Lambda_K(X)=V^\dagger\,\Delta'(VXV^\dagger)\,V$ with $\Delta'=\Delta_D\otimes\mathrm{id}_{N/D}$, where $\Delta_D$ is complete dephasing of the $r$ register. Write $\sigma=(\mathrm{id}\otimes\Delta')(\Phi_N)$. Since $(1\otimes V)|\Phi_N\rangle=(V^{\mathsf T}\otimes1)|\Phi_N\rangle$, and $\mathrm{id}\otimes\Delta'$ commutes with conjugation by $V^{\mathsf T}\otimes1$, we get $\rho_K=(V^{\mathsf T}\otimes V^\dagger)\,\sigma\,(V^{\mathsf T}\otimes V^\dagger)^\dagger$. So $V_A=\overline V$ and $V_B=V$ give $(V_A\otimes V_B)\rho_K(V_A\otimes V_B)^\dagger=\sigma$. In the split $j=r+Dq$, $|\Phi_N\rangle=|\Phi_D\rangle\otimes|\Phi_{N/D}\rangle$, and $(\mathrm{id}\otimes\Delta_D)(\Phi_D)=\frac1D\sum_r|rr\rangle\langle rr|$. Hence $\sigma=\sigma_{N,D}$.

(b) Put $m=N/D$. *Lower bound.* Each party measures its $D$-level register in the computational basis. Both obtain the same $r$, and the post-measurement state is $\Phi_m$ with certainty. From $n$ copies, $\Phi_m^{\otimes n}$ is maximally entangled of Schmidt rank $m^n$ and can be converted exactly by LOCC into $\lfloor n\log_2m\rfloor$ ebits [Nie99], so $E_D\ge\log_2m$. *Upper bound.* $\sigma_{N,D}^\Gamma=\frac1D\sum_r|rr\rangle\langle rr|\otimes\Phi_m^\Gamma$, and $\Phi_m^\Gamma=\mathbb F/m$. The blocks have orthogonal supports and $\mathbb F$ has eigenvalues $\pm1$, so $\lVert\mathbb F\rVert_1=m^2$. Hence $\lVert\sigma^\Gamma\rVert_1=\frac1D\cdot D\cdot m^2/m=m$ and $E_N=\log_2m$. By local-unitary invariance the same holds for $\rho_K$, and $E_D\le E_N$ gives $E_D=\log_2m$. *Cost.* The decomposition of $\sigma_{N,D}$ into the pure states $|rr\rangle\otimes|\Phi_m\rangle$ with weights $1/D$ gives $E_F\le\log_2m$, so $\log_2m=E_D\le E_C\le E_F\le\log_2m$.

(c) If $D=N$, then $m=1$ and $\sigma=\frac1N\sum_r|rr\rangle\langle rr|$ is separable, hence PPT. If $D<N$, then $\lVert\sigma^\Gamma\rVert_1=m>1=\operatorname{tr}\sigma^\Gamma$, so $\sigma^\Gamma$ has a negative eigenvalue (NPT), and $E_D=\log_2m>0$ (distillable, hence entangled). Local unitaries preserve all four properties.

(d) By (c), every entangled member is distillable. $\square$

**Lemma 3 (Fibonacci facts at 109).** (i) $109\mid F_n$ iff $27\mid n$. (ii) $v_{109}(F_{54m})=1+v_{109}(m)$ for $m\ge1$.

*Proof.* (i) By strong divisibility $\gcd(F_a,F_b)=F_{\gcd(a,b)}$ [Luc78], if $109\mid F_n$ then $109\mid F_{\gcd(n,27)}$, because $109\mid F_{27}=196418=2\cdot17\cdot53\cdot109$. Since $F_1=1$, $F_3=2$ and $F_9=34$ are not divisible by 109, $\gcd(n,27)=27$. Conversely $F_{27}\mid F_n$ when $27\mid n$. (ii) $C^{27}=Q^{54}$ has $(1,2)$ entry $F_{54}\equiv0$, and by direct computation $C^{27}=-I+109A$ with $A$ an integer matrix whose $(1,2)$ entry $A_{12}=F_{54}/109=791{,}445{,}608$ satisfies $A_{12}\equiv96\not\equiv0 \pmod{109}$. The $(1,2)$ entry of $C^{27m}=(-1)^m\sum_j\binom mj(-109A)^j$ is $F_{54m}$. The $j=1$ term contributes $(-1)^{m+1}109\,mA_{12}$, of valuation exactly $1+v_{109}(m)$. Each term with $j\ge2$ has valuation at least $v_{109}(m)-v_{109}(j)+j\ge v_{109}(m)+2$, because $\binom mj=\frac mj\binom{m-1}{j-1}$. $\square$

This is the case $p=109$ of the general formula for $p$-adic valuations of Fibonacci numbers [Len95].

**Proof of Theorem 2.** The reading at tick 0 gives $x_1$. The reading at tick $g$ gives $F_{2g+1}x_1+F_{2g}x_2$, hence, given $x_1$, the value $F_{2g}x_2 \bmod N$. The record map $x\mapsto(x_1,F_{2g+1}x_1+F_{2g}x_2)$ is a homomorphism with kernel $K=\{(0,y):F_{2g}y\equiv0\}$, which is cyclic of order $\gcd(N,F_{2g})$, generated by $(0,N/\gcd(N,F_{2g}))$. Given the record, $x$ is uniform on a coset $\hat x+K$, and after the correction $D(\hat x)$ Bob's state is $D(\hat x)D(x)^\dagger\rho D(x)D(\hat x)^\dagger$. Here $D(\hat x)D(x)^\dagger$ is a phase times $D(\hat x-x)$, and $\hat x-x$ is uniform on $K$, so the channel is $\Lambda_K$. For $N=109^e$, Lemma 3 gives $v_{109}(F_{2g})=0$ if $27\nmid g$ and $1+v_{109}(g/27)$ if $27\mid g$, since $2g=54\,(g/27)$. Hence $\gcd(109^e,F_{2g})=109^{\ell(g)}$. Theorem 1(b) with $N/D=109^{e-\ell(g)}$ gives the entanglement values. $\square$

## Checks and worked examples

**Golden values at $N=109^3$.** Here $\log_2109=6.76818$.

| gap $g$ | $\ell(g)$ | $E_D=E_C=E_N$ (ebits) | Choi state |
| ---: | ---: | ---: | --- |
| 1 | 0 | $3\log_2109=20.3046$ | maximally entangled |
| 27 | 1 | $2\log_2109=13.5364$ | flagged $\Phi_{109^2}$ |
| 28 | 0 | $20.3046$ | maximally entangled |
| 54 | 1 | $13.5364$ | flagged $\Phi_{109^2}$ |
| $27\cdot109=2943$ | 2 | $\log_2109=6.7682$ | flagged $\Phi_{109}$ |
| $27\cdot109^2=320787$ | 3 | 0 | separable |

Each surviving base-109 digit carries exactly $\log_2109$ ebits, and the gap decides how many low digits are dephased. Gap 27 is the first blind gap because $C^{27}\equiv-I \pmod{109}$: the second reading is minus the first. The next digit is lost only when $g$ acquires a further factor of 109.

**Computational checks.** The reproduction script at the end of this section builds $\rho_K$ directly from the Weyl operators, not from the closed form, and computes $\lVert\rho_K^\Gamma\rVert_1$. For $(N,D,v)=(4,2,(1,1))$, $(6,3,(1,2))$, $(8,4,(3,2))$, $(9,3,(2,1))$, $(9,9,(1,0))$, $(12,4,(2,3))$, $(12,6,(5,1))$ and $(12,12,(1,1))$, it gives $N/D=2,2,2,3,1,3,2,1$ to $10^{-12}$. The minimum eigenvalue of $\rho^\Gamma$ is negative exactly when $D<N$, and it is $\le10^{-16}$ in absolute value when $D=N$. The script also confirms by modular fast doubling that $109\mid F_m$ for $1\le m\le54$ only at $m=27,54$, that $F_{54}/109\equiv96 \pmod{109}$, and the table above for $e=1,2,3$.

### Reproduction script

Python 3 with numpy. It runs in well under a second.

```python
# Checks for "Distillable entanglement of golden teleportation channels". Python 3 + numpy, about a second.
import math
import numpy as np

def choi_of_twirl(N, D, v):
    """Choi state (id x Lambda_K)(Phi) for K = <(N/D) v>, built directly from the Weyl operators."""
    om = np.exp(2j*np.pi/N); X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(om**np.arange(N))
    phi = np.eye(N).reshape(-1)/np.sqrt(N); rho = np.zeros((N*N, N*N), complex)
    for j in range(D):
        k = ((j*(N//D)*v[0]) % N, (j*(N//D)*v[1]) % N)
        Dk = np.kron(np.eye(N), np.linalg.matrix_power(X, k[0]) @ np.linalg.matrix_power(Z, k[1]))
        u = Dk @ phi; rho += np.outer(u, u.conj())/D
    return rho

def pt_norm(rho, N):
    rG = rho.reshape(N, N, N, N).transpose(0, 3, 2, 1).reshape(N*N, N*N)   # transpose Bob's factor
    ev = np.linalg.eigvalsh(rG)
    return np.abs(ev).sum(), ev.min()

for N, D, v in [(4, 2, (1, 1)), (6, 3, (1, 2)), (8, 4, (3, 2)), (9, 3, (2, 1)), (9, 9, (1, 0)), (12, 4, (2, 3)), (12, 6, (5, 1)), (12, 12, (1, 1))]:
    n1, mn = pt_norm(choi_of_twirl(N, D, v), N)
    print(f"N={N:2d} D={D:2d} v={v}: ||rho^Gamma||_1 = {n1:.12f}  (N/D = {N//D}),  min eigenvalue of rho^Gamma = {mn:+.3e}")

# Golden two-reading schedule at N = 109^e: D = gcd(109^e, F_2g) and E_D = (e - l) log2 109.
def fib_mod(n, M):                       # F_n mod M by fast doubling
    def fd(k):
        if k == 0:
            return (0, 1)
        a, b = fd(k >> 1)
        c, d = (a*((2*b - a) % M)) % M, (a*a + b*b) % M
        return (d, (c + d) % M) if k & 1 else (c, d)
    return fd(n)[0]
print("109 | F_m for 1 <= m <= 54 only at m =", [m for m in range(1, 55) if fib_mod(m, 109) == 0],
      "; F_54/109 mod 109 =", (fib_mod(54, 109**2) // 109) % 109)
for e in (1, 2, 3):
    row = []
    for g in (1, 27, 28, 54, 27*109, 27*109**2):
        D = math.gcd(109**e, fib_mod(2*g, 109**e)); ell = round(math.log(D, 109))
        row.append((g, ell, round((e - ell)*math.log2(109), 4)))
    print(f"e={e}: (gap, l, E_D in ebits) =", row)
```

## Scope and remarks

**Scope.** The family is the cyclic Weyl twirls in every dimension $N\ge2$. Twirls over non-cyclic subgroups of $\mathbb Z_N^2$, which occur for other readout patterns when $N$ is not prime, are not treated. Their Choi states need not have the flagged form. Theorem 2 concerns the two-reading golden schedule with the first-coordinate readout. Schedules with more readings and other readout rows also give cyclic unresolved groups in many cases, but we do not prove that here.

**What the result is and is not.** The statement is elementary once the flagged form is established. It is recorded to settle the question of bound entanglement for this family, not as a new distillability result. It gives no evidence on the open question of NPT bound entanglement [DSSTT00, DCLB00], because every NPT member of the family is distillable with a single copy. The channels themselves are entanglement breaking exactly when $D=N$.

**Base-109 reading.** For the golden channels the entanglement is quantized in units of $\log_2109$, one unit per coherent high digit of the 109-adic register. The depth $\ell(g)$ is governed by the order 54 of $C$ modulo 109 through $C^{27}\equiv-I$ and by the single factor of 109 in $F_{54}$.

## References

- [BBCJPW93] C. H. Bennett, G. Brassard, C. Crépeau, R. Jozsa, A. Peres, W. K. Wootters, "Teleporting an unknown quantum state via dual classical and Einstein–Podolsky–Rosen channels," Phys. Rev. Lett. 70, 1895 (1993). doi:10.1103/PhysRevLett.70.1895.
- [BDSW96] C. H. Bennett, D. P. DiVincenzo, J. A. Smolin, W. K. Wootters, "Mixed-state entanglement and quantum error correction," Phys. Rev. A 54, 3824 (1996). arXiv:quant-ph/9604024.
- [DCLB00] W. Dür, J. I. Cirac, M. Lewenstein, D. Bruß, "Distillability and partial transposition in bipartite systems," Phys. Rev. A 61, 062313 (2000). arXiv:quant-ph/9910022.
- [DSSTT00] D. P. DiVincenzo, P. W. Shor, J. A. Smolin, B. M. Terhal, A. V. Thapliyal, "Evidence for bound entangled states with negative partial transpose," Phys. Rev. A 61, 062312 (2000). arXiv:quant-ph/9910026.
- [HHH98] M. Horodecki, P. Horodecki, R. Horodecki, "Mixed-state entanglement and distillation: is there a 'bound' entanglement in nature?" Phys. Rev. Lett. 80, 5239 (1998). arXiv:quant-ph/9801069.
- [HHT01] P. M. Hayden, M. Horodecki, B. M. Terhal, "The asymptotic entanglement cost of preparing a quantum state," J. Phys. A 34, 6891 (2001). arXiv:quant-ph/0008134.
- [Len95] T. Lengyel, "The order of the Fibonacci and Lucas numbers," Fibonacci Quart. 33, 234–239 (1995).
- [Luc78] É. Lucas, "Théorie des fonctions numériques simplement périodiques," Amer. J. Math. 1, 184–240 and 289–321 (1878).
- [Nie99] M. A. Nielsen, "Conditions for a class of entanglement transformations," Phys. Rev. Lett. 83, 436 (1999). arXiv:quant-ph/9811053.
- [VW02] G. Vidal, R. F. Werner, "Computable measure of entanglement," Phys. Rev. A 65, 032314 (2002). arXiv:quant-ph/0102117.
- [Wer01] R. F. Werner, "All teleportation and dense coding schemes," J. Phys. A 34, 7081 (2001). arXiv:quant-ph/0003070.
