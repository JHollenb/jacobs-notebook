# Replica purity ratio and Petz recovery for a diary in the evaporating RST black hole

## Abstract

We study a qubit "diary" thrown into the evaporating Russo–Susskind–Thorlacius (RST) black hole, and the channel $\mathcal N$ from the diary to the collected radiation. The diagnostic is the reference-free replica purity ratio $\rho_2=\mathbb E_{\rm Haar}\operatorname{Tr}\mathcal N(\psi)^2/\operatorname{Tr}\mathcal N(I/2)^2$ of [the qubit-channel note](replica-purity-ratio-for-qubit-channels.md). We prove six exact statements.

1. **Theorem R.** If the two-copy overlap is a sum over replica geometries (identity class, and swap class with a branch point), and the four stated hypotheses hold, then $\rho_2=1+1/(1+2w)$. Here $w=W_d/W_{\rm in}$ is the ratio of two geometric weights, and placement of the branch point relative to the diary decides which weight a geometry contributes to.
2. **Corollary H.** For every qubit channel, the Rényi-2 conditional entropy is $H_2(A|R)=-\ln(3\rho_2/2-1)$. It is negative exactly when $\rho_2>4/3$. In the two-weight form it equals $\ln((2-\pi_2)/(1+\pi_2))$, where $\pi_2$ is the swap-class weight fraction with the diary inside.
3. **Theorem M.** If every marked two-copy moment is a fixed multiple $c_P$ of the unmarked one, then the Petz fidelity is exactly $(1+\sum_Pc_P)/4=(3\rho_2-2)/4$.
4. **Theorem S.** A sharp lower bound on each Petz transfer from the moments of two, four and six copies.
5. **Proposition P.** Quadratic stress observables of the in-vacuum have an exactly metaplectic law. Sharp smeared placements have divergent variance.
6. **Theorem F.** A conditional fidelity bound. Its rigorous input is an exact extension of Flanagan's quantum inequality to the non-smooth kernel of the generalized entropy.

All of these are exact statements under explicit hypotheses. We also report, with numbers, what they give at the archived configuration of [the loss-theorem note](semiclassical-information-loss-in-evaporating-rst.md). At $N=240$, the diary's own minimum stress puts it outside the island at $n=1$ (by 31.5 nats) and at $n=2$. There $\rho_2=1$, and under the island rule $F_{\rm Petz}\approx1/4$. The earlier value $\rho_2\ge1.96$ belonged to a probe diary that carries no stress, and an earlier quantum-inequality placement claim is withdrawn. In the scheme-model calculation the favorable configuration needs $N\ge420$ (diary inside the $n=1$ island) and $N\ge983$ ($\rho_2\ge1.96$).

## Problem

[The loss-theorem note](semiclassical-information-loss-in-evaporating-rst.md) proves that the semiclassical RST diary channel into the collected outgoing-current algebra is a replacement channel, and states that this does not test the island prescription. The island prescription [AEMM19, HSS20] and its replica derivation [PSSY19, AHMST19] predict that information thrown in early enough is recoverable from the radiation after the Page time. We ask three questions.

- What does the $n=2$ replica sum predict for $\rho_2$, in a form whose hypotheses are visible?
- When do two-copy and higher-copy data certify the Petz recovery fidelity, which is the natural decoder in this setting?
- What do these exact statements give at the archived configuration once the diary's own stress is included?

## Main result

Throughout, $\mathcal N$ is a channel from a qubit $A$ to a system $R$. Put $\bar R=\mathcal N(I/2)$, $T=\operatorname{Tr}\bar R^2$, and $B_P=\mathcal N(P)$ for $P\in\{\sigma_x,\sigma_y,\sigma_z\}$. Let $J=(\mathrm{id}\otimes\mathcal N)(|\Phi\rangle\langle\Phi|)$ be the Choi state.

**Theorem R (two weights and one placement).** Assume hypotheses S1–S4 of the Setup. For diary states $\rho,\sigma$,

$$\operatorname{Tr}\mathcal N(\rho)\mathcal N(\sigma)=(W_d+W_{\rm out})\operatorname{Tr}\rho\operatorname{Tr}\sigma+W_{\rm in}\operatorname{Tr}(\rho\sigma)+Z_{\rm mid}[\rho,\sigma].$$

The weights $W_d,W_{\rm in},W_{\rm out}\ge0$ do not depend on $\rho,\sigma$. Here $W_d$ is the identity class. $W_{\rm in}$ and $W_{\rm out}$ are the swap geometries whose branch point lies above, respectively below, the whole diary interval $K$ in advanced time. $Z_{\rm mid}$ collects branch points inside $K$. If $Z_{\rm mid}=W_{\rm out}=0$, then

$$\rho_2=\frac{W_d+W_{\rm in}}{W_d+W_{\rm in}/2}=1+\frac1{1+2w},\qquad w=\frac{W_d}{W_{\rm in}}.$$

**Corollary R.1.**
- (a) If every contributing branch point lies below $K$ ($W_{\rm in}=Z_{\rm mid}=0$), then $\rho_2=1$ exactly, whichever class dominates. So $\rho_2$ steps away from 1 when the island first contains the diary, not at the Page time.
- (b) When $Z_{\rm mid}=W_{\rm out}=0$, $\rho_2>4/3$ if and only if $W_{\rm in}>W_d$. The $n=2$ Page point $W_d=W_{\rm in}$ is exactly the entanglement-breaking ceiling $4/3$ of [qubit note, Thm 1(6)].
- (c) For the complementary channel, $\rho_2(\mathcal N^c)=2\rho_2/(3\rho_2-2)$ for every qubit channel. In the form of Theorem R, this is the exchange $W_d\leftrightarrow W_{\rm in}$.

**Corollary H (Rényi-2 conditional entropy).** For every qubit channel,

$$H_2(A|R)_J:=S_2(J)-S_2(\bar R)=-\ln\Bigl(\frac{3\rho_2}2-1\Bigr)\in[-\ln2,\ln2],$$

with $S_2=-\ln\operatorname{Tr}(\cdot)^2$. So $H_2(A|R)<0$ if and only if $\rho_2>4/3$. Under Theorem R, with $\pi_2=W_{\rm in}/(W_d+W_{\rm in})$, one has $\rho_2=2/(2-\pi_2)$ and $H_2(A|R)=\ln\frac{2-\pi_2}{1+\pi_2}$.

For the next two results, let $\bar R$ have eigenvalues $\lambda_i$ with eigenvectors $|i\rangle$. Write

$$M_P(a,b)=\operatorname{Tr}(B_P\bar R^aB_P\bar R^b),\qquad t_P=\tfrac14\operatorname{Tr}\bigl(B_P\bar R^{-1/2}B_P\bar R^{-1/2}\bigr),$$

with inverses taken on the support of $\bar R$. The Petz recovery map for $\mathcal N$ with reference state $I/2$ is $\mathcal R(Y)=\tfrac12\mathcal N^\dagger(\bar R^{-1/2}Y\bar R^{-1/2})$. It is a near-optimal decoder [BK02]. Its entanglement fidelity is $F_{\rm Petz}=\langle\Phi|(\mathrm{id}\otimes\mathcal R\circ\mathcal N)(|\Phi\rangle\langle\Phi|)|\Phi\rangle$. Lemma 2 shows $F_{\rm Petz}=(1+\sum_Pt_P)/4$.

**Theorem M (marked-ratio certificate).** Suppose that for each $P$ there is a constant $c_P$ with $M_P(a,b)=4c_P\operatorname{Tr}\bar R^{a+b+2}$ for all integers $a,b\ge0$. Then $t_P=c_P$, $F_{\rm Petz}=(1+\sum_Pc_P)/4$, and $F_{\rm Petz}=(3\rho_2-2)/4$.

The hypothesis is strictly weaker than flatness of the spectrum of $\bar R$. For example, $\rho\mapsto U(\rho\otimes\omega)U^\dagger$ with a non-flat $\omega$ satisfies it with $c_P=1$ (Checks, B).

**Theorem S (sharp six-copy bound).** Fix $P$ with $m_0=M_P(0,0)>0$. Let $m_1=M_P(1,1)$ and $m_2=M_P(2,2)$, and put $\mu=m_1/m_0$ and $\nu=m_2/m_0$. Let $b$ satisfy $b\ge\lambda_{\max}(\bar R)^2$; both $b=1$ and $b=(\operatorname{Tr}\bar R^6)^{1/3}$ are admissible. If $\nu>\mu^2$, put $x=(b\mu-\nu)/(b-\mu)$ and $q=(\mu-x)/(b-x)$. Then

$$t_P\ \ge\ \frac{m_0}4\Bigl(\frac{1-q}{\sqrt x}+\frac q{\sqrt b}\Bigr)\ \ge\ \frac{m_0}4\,\mu^{-1/2},$$

and if $\nu=\mu^2$ then $t_P=\tfrac{m_0}4\mu^{-1/2}$. The right-hand bound is the four-copy (Jensen) bound. Given $(m_0,m_1,m_2)$ and the support bound $b$, the first bound is the best possible: it is attained by every measure carried on the two points $\{x,b\}$.

**Proposition P (metaplectic law; Balian–Brezin [BB69]).** Let $a_1,\dots,a_n$ be bosonic annihilators. Let $A$ be Hermitian and $\mathbf B$ complex symmetric, and set $Q=a^\dagger Aa+\tfrac12(a^\dagger\mathbf Ba^\dagger+a\bar{\mathbf B}a)$. Put $\mathbf H=\begin{pmatrix}A&\mathbf B\\\bar{\mathbf B}&\bar A\end{pmatrix}$, $\eta=\operatorname{diag}(I,-I)$, $\mathcal T(s)=\exp(s\eta\mathbf H)$, and let $\mathcal T_{22}$ be its lower-right block. For complex $s$ near $0$, with the branch continuous from $s=0$,

$$\langle0|e^{sQ}|0\rangle=e^{-\frac s2\operatorname{Tr}A}\det\mathcal T_{22}(s)^{-1/2},\qquad\operatorname{Var}_0(Q)=\tfrac12\operatorname{Tr}(\mathbf B\mathbf B^\dagger).$$

For a chiral free boson with $\langle j(a)j(b)\rangle=-1/(2\pi(a-b-i0)^2)$, the smeared stress $\int h(a)\tfrac12{:}j^2{:}(a)\,da$ is of this form. Its kernels are $A_{kk'}=\sqrt{kk'}\hat h(k-k')/2\pi$ and $\mathbf B_{kk'}=\sqrt{kk'}\hat h(k+k')/2\pi$ on $k,k'>0$. Its vacuum variance is

$$\kappa_2=\frac{J[h]}{8\pi^2},\qquad J[h]=\frac16\int_0^\infty\omega^3|\hat h(\omega)|^2\,d\omega .$$

In particular, if $h$ has a jump smoothed over width $\ell$, then $J[h]\to\infty$ as $\ell\to0$. A sharply placed quadratic stress observable has no law, and any placement probability must be stated at a resolution.

**Lemma Q (Flanagan's bound for the entropy kernel).** Let $k(s)=\theta(-s)+(e^{-s}+s)\theta(s)$, $v_2<v_1$, $d=v_1-v_2$, and $f_B(a)=k(a-v_2)-k(a-v_1)$. Explicitly,

$$f_B(a)=\begin{cases}0&a\le v_2,\\ e^{-(a-v_2)}+(a-v_2)-1&v_2<a<v_1,\\ d-e^{-(a-v_2)}(e^d-1)&a\ge v_1.\end{cases}$$

For one chiral free boson, every state to which Flanagan's inequality applies with $\langle T\rangle$ locally integrable and $\int|\langle T\rangle|<\infty$ satisfies

$$\int f_B(a)\langle T(a)\rangle\,da\ \ge\ -\frac1{48\pi}\int\frac{f_B'^2}{f_B}\,da=-\frac{B(d)}{12\pi},\qquad B(d)=\frac14\int\frac{f_B'^2}{f_B}.$$

$B(d)$ is finite even though $f_B$ is not an admissible smearing function as it stands. For $N$ bosons in the normalization $\tau=(12\pi/N)\sum T$, the bound reads $\int f_B\langle\tau\rangle\ge-B(d)$.

**Theorem F (conditional fidelity bound).** Let $v_Q$ be the quantum extremal surface of the code state, and $v_2$ range over candidates below the diary ($v_2<\inf K$). Assume H1–H4 of the Setup. Put

$$\Delta(N)=\min_{v_2<\inf K}\Bigl[\tfrac N6\,m(v_Q-v_2)-2\pi(v_Q-v_2)E_{\rm inj}\Bigr]-c_x,\qquad m(d)=\operatorname{gap}(d)-B(d).$$

If $\Delta(N)>0$, then

$$1-F_{\rm Petz}\ \le\ \tfrac38\bigl(e^{-\Delta(N)}+e^{-\Delta_H(N)}\bigr)+\frac{a_1}N .$$

Here $\Delta_H$ is the excess of the Hawking (no-island) saddle and $a_1$ is the stress-fluctuation coefficient of H4. With the scheme-C entropy functional, $\operatorname{gap}(d)=\tfrac34(d-1+e^{-d})$, and $m(d)>0$ if and only if $d>d_c=1.5657$ (numerical, Checks E).

## Setup and notation

**RST geometry.** We use the RST model [RST92] and the Hartman–Shaghoulian–Strominger (HSS) conventions with $\lambda=1$, as in [the loss-theorem note](semiclassical-information-loss-in-evaporating-rst.md): Kruskal coordinates $x^\pm$, incoming affine coordinate $v=\ln x^+$, collapse shell $M=P=8$, observer cut $u_0=17.4876820725$, and diary interval $K=[15.8,16.2]$ in $v$. The **archived configuration** means these values with $N=240$.

**Diary.** The diary is the one-occupation code in a two-oscillator type-I factor $\mathcal N_d$, generated by incoming spectator currents smeared in $K$. The two code states have equal mean stress ("stress matched"). The prepared state is $\rho_D\otimes\omega'$ on $\mathcal N_d\otimes\mathcal N_d'$, with $\omega'$ the vacuum restricted to the commutant.

**Replica hypotheses for Theorem R.**
- **S1 (replica sum).** The regulated two-copy overlap is a sum over replica geometries of two classes. In the identity class each copy's gravitational region closes on itself. In the swap class one dynamical branch point $b$ is integrated over, and the island $I_b$ behind it is glued cyclically together with the radiation $R$. This is the replica framework of [PSSY19, AHMST19]; at the branch point the $n$-fold cover is smooth, equivalently a cosmic brane of tension $(1-1/n)/4G$ [Dong16]. For global RST it is an assumption.
- **S2 (product diary).** The state is $\rho_D\otimes\omega'$, and its stress compression to the code is scalar.
- **S3 (incoming locality).** On every contributing geometry, $\mathcal N_d$ is contained in the algebra of $R\cup I_b$ when $K$ lies below $v_b$, and in its commutant when $K$ lies above $v_b$.
- **S4 (common weights).** The geometric and gravitational weight of each geometry is the same for every pair of diary inputs.

S4 is a model condition. The scalar one-point stress makes the mean source common, but it does not control second-order marked responses. These do not vanish: the matrix element $\langle V_{\rm o}\Omega|a\,b|V_{\rm e}\Omega\rangle=\sqrt2\lambda/(1-\lambda^2)=0.247$ at the minimum-energy diary is nonzero, where $b$ is the partner mode. So S4 holds only to first order in the diary stress. This is the $a_1/N$ term of Theorem F.

**Hypotheses for Theorem F.**
- **H1 (island-rule residual; assumed).** In the code subspace, if every below-diary candidate has generalized-entropy excess at least $\Delta$ over the QES, as an operator and in every code state, then $1-t_P\le\tfrac12e^{-\Delta}$ for each $P$. This is the form of the PSSY resummation [PSSY19, Eq. 3.43] with $d_A=2$. Its transfer to RST is S1 at $n=1$.
- **H2 (generalized-entropy kernel).** For a candidate at $v_2$ and the QES at $v_Q=v_1$, the operator difference of generalized entropies is $\Delta\hat G=\frac N6\operatorname{gap}(v_1-v_2)+\int f_B\,\tau$. Here the kernel $f_B=k_A+k_{\rm mod}$ combines the RST area response $k_A(s)=\theta(-s)+e^{-s}\theta(s)$ and the null modular Hamiltonian $2\pi\int_{a>v}(a-v)T$ of the incoming half line [CTT17, Eq. 1.5; Wall11, Eq. 29]. The kinks of $k_A$ and of the modular kernel cancel. The remainder $e^{-s}-1+s\ge0$ is the non-stationarity of the background, and it is what Lemma Q bounds. The baseline $\operatorname{gap}$ is computed from the HSS scheme-C functional, not derived here.
- **H3 (state-level transfer).** Monotonicity of relative entropy converts the operator bound into an $S_{\rm gen}$ bound in every code state, at the cost $2\pi(v_Q-v_2)E_{\rm inj}$. Here $E_{\rm inj}$ is the physical affine energy above the background, and $c_x$ is the shift from re-maximizing over $x^-$ ($c_x=0$ for code-state expectation values).
- **H4 (Hawking competitor and fluctuations).** The no-island saddle has excess $\Delta_H(N)$ ($\approx1.102N$ in the scheme model), and diary-stress fluctuations contribute at most $a_1/N$ to $1-F_{\rm Petz}$.

## Proofs

### Lemma 1 (Pauli and Choi forms)

$\mathbb E_{\rm Haar}\operatorname{Tr}\mathcal N(\psi)^2=T+\tfrac1{12}\sum_P\operatorname{Tr}B_P^2$ and $\operatorname{Tr}J^2=\tfrac12T+\tfrac18\sum_P\operatorname{Tr}B_P^2$. Hence $\rho_2=1+\sum_P\operatorname{Tr}B_P^2/(12T)=\tfrac23(1+\operatorname{Tr}J^2/T)$. These are [qubit note, Thm 1, items 1 and 5]. ∎

### Lemma 2 (Petz fidelity)

From $|\Phi\rangle\langle\Phi|=\tfrac14\sum_QQ^{\mathsf T}\otimes Q$ over $Q\in\{I,\sigma_x,\sigma_y,\sigma_z\}$, we get $F_{\rm Petz}=\tfrac18\sum_Q\operatorname{Tr}\bigl(Q\,\mathcal R(\mathcal N(Q))\bigr)$. By the definition of the adjoint,

$$\operatorname{Tr}\bigl(Q\,\mathcal R(\mathcal N(Q))\bigr)=\tfrac12\operatorname{Tr}\bigl(\mathcal N(Q)\bar R^{-1/2}\mathcal N(Q)\bar R^{-1/2}\bigr)=2t_Q .$$

For $Q=I$, $\mathcal N(I)=2\bar R$ and $t_I=\operatorname{Tr}\bar R=1$. Hence $F_{\rm Petz}=\tfrac14\sum_Qt_Q=(1+\sum_Pt_P)/4$. ∎

### Proof of Theorem R

Fix one replica geometry. By S1, its contribution is a geometric weight times a matter factor, namely the two-copy overlap of the glued regions in the prepared state. By S3, $\mathcal N_d$ is a type-I tensor factor of the cyclically glued algebra when $K$ lies below $v_b$, and of the copy-wise glued algebra when $K$ lies above $v_b$. A type-I factor splits every algebra that contains it. On the product state $\rho\otimes\omega'$ (S2), the cyclic gluing restricted to the factor is the swap. So the matter factor is $\operatorname{Tr}(\rho\sigma)\,Z'$ in the first case and $\operatorname{Tr}\rho\operatorname{Tr}\sigma\,Z''$ in the second, with $Z',Z''$ depending only on $\omega'$ and the geometry. In the identity class there is no branch point, the diary lies in the commutant of the collected algebra, and the factor is $\operatorname{Tr}\rho\operatorname{Tr}\sigma$ [loss-theorem note, Thm A]. By S4, the geometric weights do not depend on $\rho,\sigma$.

Summing over geometries gives the displayed decomposition. Unnormalized swap contractions give the identity at orthogonal inputs as well, without dividing by a vanishing overlap. With $Z_{\rm mid}=W_{\rm out}=0$, the Haar average gives $\mathbb E\operatorname{Tr}\psi^2=1$ in the numerator, and the input $I/2$ gives $\operatorname{Tr}(I/2)^2=1/2$ in the denominator. ∎

*Proof of Corollary R.1.* (a) If $W_{\rm in}=Z_{\rm mid}=0$, the overlap is $(W_d+W_{\rm out})\operatorname{Tr}\rho\operatorname{Tr}\sigma$, which is the same for $\psi$ and for $I/2$. (b) $1+1/(1+2w)>4/3$ if and only if $w<1$. (c) By the Schmidt decomposition, pure-input purities of $\mathcal N$ and $\mathcal N^c$ agree. Applied to the purification of $|\Phi\rangle$ on $ARE$, it also exchanges the mixed-input purity with the Choi purity: $\operatorname{Tr}\mathcal N^c(I/2)^2=\operatorname{Tr}J^2$ and $\operatorname{Tr}J_{\mathcal N^c}^2=T$. With $p=\mathbb E\operatorname{Tr}\mathcal N(\psi)^2$ and $\operatorname{Tr}J^2=T(3\rho_2/2-1)$ (Lemma 1), $\rho_2(\mathcal N^c)=p/\operatorname{Tr}J^2=\rho_2/(3\rho_2/2-1)$. In two-weight form, $2\rho_2/(3\rho_2-2)=(w+1)/(w/2+1)$, which is Theorem R with $w\to1/w$. ∎

*Proof of Corollary H.* By Lemma 1, $\operatorname{Tr}J^2/T=3\rho_2/2-1$, and $H_2=-\ln\operatorname{Tr}J^2+\ln T$. Since $\rho_2\in[1,2]$ [qubit note, Thm 1], the argument lies in $[1/2,2]$. With $w=(1-\pi_2)/\pi_2$, $1+1/(1+2w)=2/(2-\pi_2)$, and then $3\rho_2/2-1=(1+\pi_2)/(2-\pi_2)$. ∎

### Proof of Theorem M

Let $\nu_P$ be the measure on $[0,1]^2$ that puts mass $|\langle i|B_P|j\rangle|^2$ at $(\lambda_i,\lambda_j)$. Then $M_P(a,b)=\int x^ay^b\,d\nu_P$. The right-hand side $4c_P\sum_k\lambda_k^{a+b+2}$ is the $(a,b)$ moment of $\nu'_P=4c_P\sum_k\lambda_k^2\delta_{(\lambda_k,\lambda_k)}$. Both are finite positive measures on $[0,1]^2$, and a measure on a compact square is determined by its moments (polynomials are dense in continuous functions). So $\nu_P=\nu'_P$. In particular $\nu_P$ gives no mass to points with $\lambda_i\lambda_j=0$, and

$$t_P=\tfrac14\int(xy)^{-1/2}d\nu_P=\tfrac14\cdot4c_P\sum_k\lambda_k^2\lambda_k^{-1}=c_P\operatorname{Tr}\bar R=c_P .$$

Lemma 2 gives $F_{\rm Petz}=(1+\sum c_P)/4$. Since $\operatorname{Tr}B_P^2=M_P(0,0)=4c_PT$, Lemma 1 gives $\rho_2=1+\sum_Pc_P/3$, hence $F_{\rm Petz}=(3\rho_2-2)/4$. ∎

*Remark (replica reading).* Suppose S1–S3 hold for $n$ copies, with Pauli marks on copies $1$ and $a+2$. The diary factor of a geometry labeled by $g\in S_n$, relative to the unmarked factor, is then $4$ if the diary is inside and both marks lie in one cycle of $g$, and $0$ otherwise ($\operatorname{Tr}P=0$). So $c_P(a,b)$ is the replica-measure probability of that event. Theorem M applies exactly when this probability does not depend on $(a,b)$. If $\bar R=\bar R'\otimes\tau_O$ with an observer factor $\tau_O$ independent of the diary, then every $c_P(a,b)$, $t_P$ and $\rho_2$ is unchanged. Observer-twist terms therefore cancel from the ratios even though they dominate the unnormalized moments.

### Proof of Theorem S

Let $\nu_P$ be as above, and push it forward under $z=xy$ to a measure $\pi$ on $[0,b]$. Here $xy\le\lambda_{\max}^2\le b$, and $(\operatorname{Tr}\bar R^6)^{1/3}\ge\lambda_{\max}^2$. Then $\pi$ has mass $m_0$, mean $\mu$, second moment $\nu$, and $t_P=\tfrac{m_0}4\mathbb E_\pi f$ with $f(z)=z^{-1/2}$ ($t_P=+\infty$ if $\pi\{0\}>0$, and then there is nothing to prove).

If $\nu=\mu^2$, $\pi$ is a point mass at $\mu$. Otherwise $\mu^2<\nu\le b\mu$, so $0\le x<\mu<b$ and $q\in(0,1)$. Let $p$ be the quadratic Hermite interpolant of $f$ with $p(x)=f(x)$, $p'(x)=f'(x)$ and $p(b)=f(b)$ (if $x=0$ the bound is $+\infty$, consistent with $\mathbb E f=\infty$). By the Hermite remainder formula, for $z\in(0,b]$,

$$f(z)-p(z)=\frac{f'''(\xi)}6(z-x)^2(z-b),\qquad f'''(\xi)=-\tfrac{15}8\xi^{-7/2}<0 .$$

Since $(z-x)^2(z-b)\le0$, this gives $f\ge p$ on $(0,b]$. The two-point measure $(1-q)\delta_x+q\delta_b$ has mean $\mu$ and second moment $\nu$, by direct substitution of $x,q$. Because $p$ is quadratic, $\mathbb E_\pi p=(1-q)p(x)+qp(b)=(1-q)f(x)+qf(b)$, which proves the first inequality. Equality holds for $\pi$ carried by $\{x,b\}$. That measure has the given moments and support in $[0,b]$, so no bound using only $(m_0,\mu,\nu,b)$ can be larger. The second inequality is Jensen's inequality for the convex $f$ applied to the two-point measure. ∎

### Proof of Proposition P

The formula is the vacuum expectation of a one-parameter metaplectic (Bogoliubov) group element, computed by Balian and Brezin [BB69] for quadratic boson operators. We do not rederive it. We checked it against brute-force Fock-space exponentiation on two modes (Checks D). The variance follows by expanding to second order in $s$. $\langle0|Q|0\rangle=0$, and $\langle0|Q^2|0\rangle=\tfrac14\langle0|a\bar{\mathbf B}a\,a^\dagger\mathbf Ba^\dagger|0\rangle=\tfrac12\operatorname{Tr}\mathbf B\mathbf B^\dagger$ by Wick's theorem, using $\mathbf B=\mathbf B^{\mathsf T}$.

For the chiral stress, the kernels follow by inserting the mode expansion of $j$ with $[a_k,a_{k'}^\dagger]=\delta(k-k')$. Their normalization is fixed by the variance, which we compute directly and which agrees with $\tfrac12\operatorname{Tr}\mathbf B\mathbf B^\dagger=\frac1{8\pi^2}\int_0^\infty|\hat h(\omega)|^2\int_0^\omega k(\omega-k)\,dk\,d\omega=J[h]/8\pi^2$. Directly, $\langle{:}T{:}(a){:}T{:}(b)\rangle=2\cdot\tfrac14\langle jj\rangle^2=1/(8\pi^2(a-b-i0)^4)$, and $(\Delta-i0)^{-4}=\tfrac16\int_0^\infty\omega^3e^{-i\omega\Delta}d\omega$, so $\operatorname{Var}\int hT=J[h]/8\pi^2$ with $\hat h(\omega)=\int he^{-i\omega a}da$. If $h$ has a jump of size $c$ smoothed over width $\ell$, then $|\hat h(\omega)|\approx|c|/\omega$ up to $\omega\sim1/\ell$, so $J\gtrsim\tfrac16c^2\int^{1/\ell}\omega\,d\omega\sim c^2/(12\ell^2)$, which diverges. ∎

### Proof of Lemma Q

Flanagan [Fla97, Eqs. 1.1 and 1.8] proves $\int\rho\langle T\rangle\ge-\frac1{48\pi}\int\rho'^2/\rho$ for one chiral half, for smooth $\rho$ that are strictly positive on an open interval (possibly half-infinite) and zero outside it. The bound is homogeneous of degree one in $\rho$. Writing $\rho=g^2$, the right side is $-\frac1{12\pi}\int g'^2$.

Put $g=\sqrt{f_B}$ and take $v_2=0$. Near $0^+$, $f_B=a^2/2+O(a^3)$, so $g'(0^+)=1/\sqrt2$. On $(0,\infty)$, $f_B$ is $C^1$ and positive, and for large $a$, $f_B'=e^{-a}(e^d-1)$ while $f_B\to d$. So $g$ is Lipschitz, and $g'\in L^2$ with $\int g'^2=\tfrac14\int f_B'^2/f_B=B(d)<\infty$. The function $f_B$ itself is not admissible: its second derivative jumps at $v_2$ and $v_1$, and it does not vanish at infinity.

Let $\eta_h\ge0$ be a smooth mollifier supported in $(0,h)$. Let $\phi_L$ be smooth, equal to $1$ on $(-\infty,v_1+L]$, positive on $(-\infty,v_1+2L)$, zero after, with $|\phi_L'|\le2/L$. Put $g_{h,L}=(g*\eta_h)\phi_L$. Since $g>0$ exactly on $(0,\infty)$ and $\eta_h$ is supported in $(0,h)$, $g*\eta_h$ is smooth, positive exactly on $(0,\infty)$, and zero on $(-\infty,0]$. So $f_{h,L}=g_{h,L}^2$ is admissible. Moreover $\lVert(g*\eta_h)'-g'\rVert_2\to0$, $\lVert(g*\eta_h)\phi_L'\rVert_2^2\le d\cdot4/L^2\cdot L\to0$, and $\lVert(g*\eta_h)'(1-\phi_L)\rVert_2\to0$. Hence $\int g_{h,L}'^2\to B(d)$ as $h\to0$, then $L\to\infty$.

Also $0\le f_{h,L}\le d$ (since $0\le g\le\sqrt d$), and $f_{h,L}\to f_B$ pointwise. For a state with $\int|\langle T\rangle|<\infty$, dominated convergence gives $\int f_{h,L}\langle T\rangle\to\int f_B\langle T\rangle$. Taking limits in Flanagan's inequality for $f_{h,L}$ gives the claim with no error term. Summing over $N$ species and multiplying by $12\pi/N$ gives the $\tau$ form. ∎

### Proof of Theorem F

By H2 and Lemma Q (with $N$ species), $\Delta\hat G(v_2)\ge\frac N6\bigl(\operatorname{gap}(d)-B(d)\bigr)=\frac N6m(d)$ in every state of the stated class, for each candidate separately, with $d=v_Q-v_2$. By H3, every code state has generalized-entropy excess at least $\Delta(N)$ over the QES against every below-diary candidate. H1 gives $t_P\ge1-\tfrac12e^{-\Delta(N)}$ for each of the three $P$. Lemma 2 then gives $1-F_{\rm Petz}=\tfrac14\sum_P(1-t_P)\le\tfrac38e^{-\Delta(N)}$. The Hawking competitor and the fluctuation term enter additively by H4. ∎

The content of Theorem F is the reduction. The new rigorous piece is Lemma Q, and the sign of $m$ is numerical.

## What the theorems give at the archived configuration

All numbers in this section are **measured** in the HSS scheme-C model (scheme A where stated). They are not theorems. They are numerical evaluations of the entropy functionals that Theorems R and F take as input.

**The diary's own stress.** Let the diary oscillator be $(q,p)=(j(F),j(G))$ with $F,G$ supported in $K$ and $s=\tfrac12\int FG'$. Each of the two code states adds a mean stress

$$S_D=\frac{F'^2\gamma_{GG}+G'^2\gamma_{FF}-2F'G'\gamma_{FG}}{2s^2}\ \ge0,$$

where $\gamma$ is the symmetrized vacuum covariance of $(q,p)$. The total affine energy is $E_D=\tfrac12\operatorname{tr}(K'\operatorname{adj}\gamma)/s^2$ with $K'_{ij}=\int F_i'F_j'$, and $E_D\propto1/|K|$. Minimizing over all pairs in $K=[15.8,16.2]$ (sine bases of size 8, 16 and 24) gives $E_D\ge17.30$, which is $2.715$ corpus units at $N=240$, about a third of the collapse shell $M=8$. This step is the formula plus a numerical minimum.

**Placement at $N=240$.** Adding this stress to the background puts the code state's $n=1$ QES at $v=14.63$, below the diary. It wins over the best candidate above $K$ by $31.5$ nats. At $n=2$, the swap class whose island contains the diary loses to the Hawking class by $36.4$ nats, and the swap class with branch point at $14.23$ (below $K$) beats the Hawking class by $20.8$ nats. So $p_{\rm in}=0$ and $W_{\rm in}=Z_{\rm mid}=0$, and **Corollary R.1(a) gives $\rho_2=1$**. Under H1 applied to the complementary channel, $t_P\le\tfrac12e^{-31.5}$ and $F_{\rm Petz}\le\tfrac14+\tfrac38e^{-31.5}$, that is, $F_{\rm Petz}\approx\tfrac14$. A retuned design that keeps the total energy fixed (shell $8-M_D$) gives the same placements.

**Thresholds (Brent roots, minimum-energy diary).**

| Quantity | Scheme C | Scheme A |
| --- | ---: | ---: |
| $n=1$ QES contains the diary | $N\ge420$ | $N\ge420$ |
| $n=2$ swap class above the diary | $N\ge910$ | $N\ge604$ |
| $\rho_2\ge1.96$ at $u_0$ | $N\ge983$ | $N\ge646$ |

For $420<N<910$ (scheme C), the $n=1$ QES contains the diary but no $n=2$ branch point does, so $\rho_2\approx1$ while the $n=1$ island rule predicts recovery. The cause is the conical defect: in scheme C, the $n=2$ branch point sits at $u_0-\ln2=16.79$, against $u_0-\ln\tfrac43=17.20$ at $n=1$. In this window two-copy data cannot certify the $n=1$ placement.

**Withdrawn or corrected statements.**
- The value $\rho_2\in[1.960,1.9998]$ at $N=240$ (island ahead by at least 72 nats) was computed for a probe diary whose stress never entered the background. It does not describe the physical diary. With the stress included, the island still dominates by 129 nats in the retuned design, but it no longer contains the diary.
- An earlier quantum-inequality placement ("$P_1=1$ at the operator level", 5.96-nat margin) used a kernel that dropped $\theta(-s)$. It reported $B=0.12679$, whereas the correct constant is $B(1)=0.46272$ (Lemma Q, Checks E), so the claim is withdrawn. At the archived cut $v_Q-16.2=1.0<d_c=1.5657$, so $m<0$ and Theorem F gives nothing even for a probe diary. The band $v\in(15.634,16.2)$ is reachable by explicit coherent states (for example, a QES at 15.75 for a coherent pulse of corpus energy 1.2), so the failure is real and not a weakness of the bound.
- For the probe diary, Theorem F would need a cut at least $0.566$ later ($u\ge18.0534$), with $E_{\rm inj}=0$. For the physical diary, $2\pi(v_Q-v_2)E_{\rm inj}$ exceeds 100 nats at every margin in Checks E.

## Checks

| Check | Result | Status |
| --- | --- | --- |
| A. Theorem S on amplitude damping $\gamma=0.7$, cap $b=(\operatorname{Tr}\bar R^6)^{1/3}$ | four-copy $0.47847473$, six-copy $0.50415421$, exact $F_{\rm Petz}=0.50415966$ | float check |
| B. Theorem M on $\rho\mapsto U(\rho\otimes\omega)U^\dagger$, random $U$, random diagonal $\omega$ on 4 levels | $\max_{P,a,b\le3}\lvert c_P(a,b)-1\rvert=2.2\times10^{-16}$, $F_{\rm Petz}=1$, spectrum of $\bar R$ not flat | float check |
| C. Corollary H and R.1(c) on 200 random Stinespring channels (output dim 2–4, environment 1–4) | max error $6.7\times10^{-16}$; the two-weight forms agree | float check |
| D. Proposition P on two modes, Fock cutoff 50, five real and imaginary $s$ | max $\lvert$Fock $-$ formula$\rvert=5.1\times10^{-15}$; variance equals $\tfrac12\operatorname{Tr}\mathbf B\mathbf B^\dagger$ | float check |
| E. $B(d)$ and $m(d)$ by adaptive quadrature | table below; zero $d_c=1.5657$ | numerical, used for the sign of $m$ |

| $d$ | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\operatorname{gap}(d)$ | 0.0799 | 0.2759 | 0.5424 | 0.8515 | 1.5373 |
| $B(d)$ | 0.30842 | 0.46272 | 0.56923 | 0.64947 | 0.76517 |
| $m(d)$ | −0.2285 | −0.1868 | −0.0269 | +0.2020 | +0.7722 |

The value $B(1)=0.46272$ also agrees with the limit of the admissible approximants of Lemma Q, which have $B_{h,L}=0.46272+1.64/L-0.04h$ (fit over $h\in[0.003,0.1]$, $L\in[10,100]$).

**Reproduction.** `checks/replica-purity-ratio-and-petz-recovery-in-rst/checks.py` reproduces A–E in about 30 s with NumPy and SciPy. Run it as `python3 -I checks.py`. The archived-configuration numbers (placements, thresholds, $E_D$) come from the scheme-C and scheme-A functionals, which are not included. They take a few seconds each, but they depend on a larger code base, and they are reported here as measured values.

## Scope and remarks

- **What is exact.** Lemma 2, Corollary H, Corollary R.1(c), Theorem M and Theorem S are exact theorems about qubit channels and hold for any channel. Theorem R is exact given S1–S4, Theorem F given H1–H4, and Lemma Q unconditionally.
- **Where the physics sits.** It sits in the hypotheses. S1 (a global RST replica sum) and H1 (an RST island-rule residual) are assumptions. S4 holds only to first order in the diary's stress, which is the source of $a_1\ne0$. $\operatorname{gap}(d)$ is a property of the HSS scheme-C functional, not derived here. The factor for branch points that straddle the diary ($Z_{\rm mid}$) is not computed. Theorem R only brackets it.
- **What the numbers say.** At the archived $N=240$, the exact theorems give replacement ($\rho_2=1$) and, under the island rule, $F_{\rm Petz}\approx1/4$. This agrees with [the loss-theorem note](semiclassical-information-loss-in-evaporating-rst.md) on its algebra. The configuration is not a test of island recovery, because the diary is too heavy. Recovery-side predictions need $N\ge420$ ($n=1$) or $N\ge983$ ($\rho_2\ge1.96$, scheme C), or a wider diary interval. The dependence of the thresholds on $|K|$ was not computed.
- **Limits of $\rho_2$.** By [qubit note, Prop. 4], a value of $\rho_2$ strictly between the endpoints does not fix the decoding fidelity. Theorem M and Theorem S add exactly the extra data (marked ratios, or the four- and six-copy moments) that do fix or bound it.
- **Novelty.** The replica framework is [PSSY19, AHMST19]; Proposition P is [BB69]; the inequality behind Lemma Q is [Fla97]; and the kernel inputs are [CTT17, Wall11]. We did not find in the literature the two-weight form of $\rho_2$ for RST, the marked-ratio certificate, the six-copy Gauss–Radau bound on the Petz transfer, or the extension of Flanagan's bound to the generalized-entropy kernel.

## References

- [AEMM19] A. Almheiri, N. Engelhardt, D. Marolf, H. Maxfield, "The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole," JHEP 12 (2019) 063, arXiv:1905.08762.
- [AHMST19] A. Almheiri, T. Hartman, J. Maldacena, E. Shaghoulian, A. Tajdini, "Replica wormholes and the entropy of Hawking radiation," JHEP 05 (2020) 013, arXiv:1911.12333.
- [BB69] R. Balian, E. Brezin, "Nonunitary Bogoliubov transformations and extension of Wick's theorem," Nuovo Cimento B 64 (1969) 37–55.
- [BK02] H. Barnum, E. Knill, "Reversing quantum dynamics with near-optimal quantum and classical fidelity," J. Math. Phys. 43 (2002) 2097, arXiv:quant-ph/0004088. (Petz map as a near-optimal decoder.)
- [CTT17] H. Casini, E. Testé, G. Torroba, "Modular Hamiltonians on the null plane and the Markov property of the vacuum state," J. Phys. A 50 (2017) 364001, arXiv:1703.10656.
- [Dong16] X. Dong, "The gravity dual of Rényi entropy," Nat. Commun. 7 (2016) 12472, arXiv:1601.06788.
- [Fla97] É. É. Flanagan, "Quantum inequalities in two-dimensional Minkowski spacetime," Phys. Rev. D 56 (1997) 4922, arXiv:gr-qc/9706006.
- [HSS20] T. Hartman, E. Shaghoulian, A. Strominger, "Islands in asymptotically flat 2D gravity," JHEP 07 (2020) 022, arXiv:2004.13857.
- [PSSY19] G. Penington, S. H. Shenker, D. Stanford, Z. Yang, "Replica wormholes and the black hole interior," JHEP 03 (2022) 205, arXiv:1911.11977.
- [RST92] J. G. Russo, L. Susskind, L. Thorlacius, "End point of Hawking radiation," Phys. Rev. D 46 (1992) 3444, arXiv:hep-th/9206070.
- [Wall11] A. C. Wall, "A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices," Phys. Rev. D 85 (2012) 104049, arXiv:1105.3445.
