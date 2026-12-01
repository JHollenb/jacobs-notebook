# The replica purity ratio of a qubit channel

## Abstract

For a channel $\mathcal N$ that takes a qubit to states of an arbitrary separable Hilbert space, we study the ratio $\rho_2=\mathbb E_\psi\operatorname{Tr}\mathcal N(\psi)^2/\operatorname{Tr}\mathcal N(I/2)^2$, where the average runs over pure input states. Equivalently, $\rho_2$ is the two-copy output overlap when both copies receive the same random pure input, divided by the same overlap when the two inputs are drawn independently. It needs no reference system. We prove that $1\le\rho_2\le2$, that $\rho_2=2$ exactly when the channel is exactly recoverable, that $\rho_2=1$ exactly when the channel is a replacement channel, and that $\rho_2\le4/3$ for every entanglement-breaking channel, with equality for projective measure-and-prepare channels whose prepared states have orthogonal supports. All of these hold for general averaging measures with barycenter $I/2$, with rank conditions that we state. The Pauli form $\mathbb E\operatorname{Tr}\mathcal N(\psi)^2=\operatorname{Tr}\bar R^2+\tfrac1{12}\sum_i\operatorname{Tr}\mathcal N(\sigma_i)^2$, with $\bar R=\mathcal N(I/2)$, makes all statements elementary. We also show that intermediate values, and even values arbitrarily close to either endpoint, do not determine the decoding fidelity, and we give explicit families, including a multimode thermal example with Bell infidelity $6.5\times10^{-23}$ and $\rho_2=1.209<4/3$.

## Problem

In semiclassical black-hole evaporation, a qubit "diary" thrown into the black hole defines a quantum channel $\mathcal N$ from the diary to the radiation. Whether information escapes is the question of whether $\mathcal N$ can be inverted. The replica method computes Rényi-2 quantities of the radiation, $\operatorname{Tr}\rho_R^2$, as a gravitational path integral on two copies of the geometry, and replica wormholes are the saddles that change the answer after the Page time [Penington 2019; Almheiri, Engelhardt, Marolf, Maxfield 2019; Almheiri, Hartman, Maldacena, Shaghoulian, Tajdini 2019; Penington, Shenker, Stanford, Yang 2019].

The usual diagnostics of recovery, such as the reference–radiation mutual information or the purity of the Choi state, need a reference system that is maximally entangled with the diary and is kept outside the black hole. A two-replica gravitational calculation is more naturally phrased with a prepared diary state and two copies of the radiation. We ask which single scalar built only from two-copy radiation purities of prepared diary states decides exact recovery and exact loss, and what it fails to decide.

## Main result

Let $\mathcal N$ be a channel (completely positive, trace-preserving linear map) from $2\times2$ matrices to trace-class operators on a separable Hilbert space $\mathcal K$. Write pure input states as $\rho_{\mathbf n}=\tfrac12(I+\mathbf n\cdot\boldsymbol\sigma)$ with $\mathbf n$ a unit vector. Put $\bar R=\mathcal N(I/2)$, $T=\operatorname{Tr}\bar R^2$, $B_i=\mathcal N(\sigma_i)$ and $G_{ij}=\operatorname{Tr}(B_iB_j)$ for $i,j\in\{x,y,z\}$. Let $\mu$ be a probability measure on the unit sphere with barycenter zero, $\int\mathbf n\,d\mu=0$, and second-moment matrix $S=\int\mathbf n\mathbf n^{\mathsf T}d\mu$, so that $\operatorname{Tr}S=1$. Define

$$
\rho_2^\mu=\frac{\int\operatorname{Tr}\mathcal N(\rho_{\mathbf n})^2\,d\mu(\mathbf n)}{\operatorname{Tr}\mathcal N(I/2)^2},
$$

and write $\rho_2$ for the uniform (Haar) measure, for which $S=I/3$.

**Theorem 1.**

1. **Pauli form.** $\int\operatorname{Tr}\mathcal N(\rho_{\mathbf n})^2d\mu=T+\tfrac14\operatorname{Tr}(SG)$. For the Haar measure, $\mathbb E\operatorname{Tr}\mathcal N(\psi)^2=\operatorname{Tr}\bar R^2+\tfrac1{12}\sum_i\operatorname{Tr}\mathcal N(\sigma_i)^2$.
2. **Bounds.** $1\le\rho_2^\mu\le2$ for every measure with barycenter zero.
3. **Upper endpoint.** $\rho_2^\mu=2$ if and only if $\mathcal N(\rho_{\mathbf n})$ and $\mathcal N(\rho_{-\mathbf n})$ have orthogonal supports for every unit $\mathbf n$ in the range of $S$. If $\operatorname{rank}S\ge2$, then $\rho_2^\mu=2$ if and only if $\mathcal N$ is exactly recoverable, that is, there is a channel $\mathcal R$ with $\mathcal R\circ\mathcal N=\mathrm{id}$.
4. **Lower endpoint.** $\rho_2^\mu=1$ if and only if $\mathcal N(\mathbf n\cdot\boldsymbol\sigma)=0$ for every $\mathbf n$ in the range of $S$. If $\operatorname{rank}S=3$, in particular for the Haar measure, then $\rho_2^\mu=1$ if and only if $\mathcal N$ is a replacement channel, $\mathcal N(\rho)=\operatorname{Tr}(\rho)\,\bar R$.
5. **Choi form.** With $J=(\mathrm{id}\otimes\mathcal N)(|\Phi\rangle\langle\Phi|)$ the Choi state, $\rho_2=\tfrac23\bigl(1+\operatorname{Tr}J^2/\operatorname{Tr}\bar R^2\bigr)$.
6. **Entanglement-breaking ceiling.** If $\mathcal N$ is entanglement breaking, then $\rho_2^\mu\le1+\lambda_{\max}(S)$. In particular $\rho_2\le4/3$ for the Haar measure, and $\rho_2^{\rm eq}\le3/2$ for three or more equally spaced equatorial states. Every channel that measures along an eigenvector of $S$ with largest eigenvalue and prepares states with orthogonal supports attains the bound.

**Corollary 2 (replica form).** With $\psi,\psi'$ independent Haar-random pure inputs,

$$
\rho_2=\frac{\mathbb E_\psi\operatorname{Tr}[\mathcal N(\psi)\mathcal N(\psi)]}{\mathbb E_{\psi,\psi'}\operatorname{Tr}[\mathcal N(\psi)\mathcal N(\psi')]},\qquad \ln\rho_2=S_2\bigl(\mathcal N(I/2)\bigr)+\ln\mathbb E_\psi\operatorname{Tr}\mathcal N(\psi)^2\in[0,\ln2],
$$

where $S_2(\sigma)=-\ln\operatorname{Tr}\sigma^2$. The numerator is the two-copy swap expectation of the output when both copies receive the same pure input, and the denominator is the same swap when the copies receive independent inputs. Neither needs a reference system.

**Corollary 3 (phase-separated overlaps).** Let $\theta_k=\theta_0+2\pi k/K$ with $K\ge3$ and $\rho_\theta=\tfrac12(I+\cos\theta\,\sigma_x+\sin\theta\,\sigma_y)$. Then for every phase separation $\varphi$,

$$
\frac{\tfrac1K\sum_k\operatorname{Tr}[\mathcal N(\rho_{\theta_k})\mathcal N(\rho_{\theta_k+\varphi})]}{\tfrac1K\sum_k\operatorname{Tr}\mathcal N(\rho_{\theta_k})^2}=\frac{1+(\rho_2^{\rm eq}-1)\cos\varphi}{\rho_2^{\rm eq}},
$$

where $\rho_2^{\rm eq}$ is $\rho_2^\mu$ for the uniform measure on the $K$ phases. At $\varphi=\pi$ the ratio is $(2-\rho_2^{\rm eq})/\rho_2^{\rm eq}$, which vanishes exactly for exactly recoverable channels, is at least $1/3$ for entanglement-breaking channels and equals $1$ for replacement channels.

**Proposition 4 (what $\rho_2$ does not decide).** Let $F(\mathcal N)=\sup_{\mathcal R}\langle\Phi|(\mathrm{id}\otimes\mathcal R\circ\mathcal N)(|\Phi\rangle\langle\Phi|)|\Phi\rangle$ be the optimal Bell fidelity over decoding channels $\mathcal R$. For every $\varepsilon>0$ there are channels with $\rho_2<1+\varepsilon$ and $F>1-\varepsilon$, and channels with $\rho_2>2-\varepsilon$ and $F<1/4+\varepsilon$. There are also channels with $\rho_2=6/5<4/3$ and $F>0.99$. So a value of $\rho_2$ that is not exactly 1 or 2 fixes neither the fidelity nor, below $4/3$, the presence of entanglement transmission.

## Setup and notation

- $\sigma_x,\sigma_y,\sigma_z$ are the Pauli matrices, $\boldsymbol\sigma=(\sigma_x,\sigma_y,\sigma_z)$, and $\mathbf n\cdot\boldsymbol\sigma=\sum_in_i\sigma_i$.
- $\mathcal K$ is a separable Hilbert space and $\mathcal T(\mathcal K)$ its trace-class operators. A channel $\mathcal N:M_2(\mathbb C)\to\mathcal T(\mathcal K)$ is linear, completely positive and trace preserving. It has a Stinespring isometry $V:\mathbb C^2\to\mathcal K\otimes\mathcal E$ with $\mathcal N(\rho)=\operatorname{Tr}_{\mathcal E}V\rho V^\dagger$, and a countable Kraus family $K_k:\mathbb C^2\to\mathcal K$ with $\sum_kK_k^\dagger K_k=I$.
- $\bar R=\mathcal N(I/2)$ is the mean output and $T=\operatorname{Tr}\bar R^2>0$ its purity. $B_i=\mathcal N(\sigma_i)$ are self-adjoint trace-class operators, so $G_{ij}=\operatorname{Tr}(B_iB_j)$ is a real symmetric positive semidefinite $3\times3$ matrix, and $m_i=G_{ii}=\operatorname{Tr}B_i^2$. For a vector $\mathbf n$, $B_{\mathbf n}=\mathcal N(\mathbf n\cdot\boldsymbol\sigma)=\sum_in_iB_i$ and $\mathbf n^{\mathsf T}G\mathbf n=\operatorname{Tr}B_{\mathbf n}^2$.
- The contrast along a unit axis is $d_{\mathbf n}=\tfrac12\|\mathcal N(\rho_{\mathbf n})-\mathcal N(\rho_{-\mathbf n})\|_1\in[0,1]$.
- A measure $\mu$ on the unit sphere $S^2$ is **admissible** if $\int\mathbf n\,d\mu=0$, so that its mean input state is $I/2$. Examples with $S=I/3$ are the Haar measure and the uniform measure on the six Pauli eigenstates. The uniform measure on $K\ge3$ equally spaced equatorial phases has $S=\operatorname{diag}(\tfrac12,\tfrac12,0)$, because $\sum_ke^{2i\theta_k}=0$. Its ratio is written $\rho_2^{\rm eq}$.
- $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$ is the Bell state of a reference qubit $A$ and the input, and $J=(\mathrm{id}_A\otimes\mathcal N)(|\Phi\rangle\langle\Phi|)$.
- A **replacement channel** has $\mathcal N(\rho)=\operatorname{Tr}(\rho)\,\tau$ for a fixed state $\tau$. Every decoder then gives Bell fidelity $\langle\Phi|I/2\otimes\mathcal R(\tau)|\Phi\rangle=1/4$.
- An **entanglement-breaking** channel is one for which $(\mathrm{id}\otimes\mathcal N)(\omega)$ is separable for every input state $\omega$. Equivalently, its Choi state is separable, $J=\sum_ip_i\alpha_i\otimes\beta_i$ with states $\alpha_i,\beta_i$ and $p_i\ge0$ [Horodecki, Shor, Ruskai 2003].

## Proof

**Lemma 1 (expansion).** For every admissible $\mu$, $\int\operatorname{Tr}\mathcal N(\rho_{\mathbf n})^2d\mu=T+\tfrac14\operatorname{Tr}(SG)$.

*Proof.* By linearity $\mathcal N(\rho_{\mathbf n})=\bar R+\tfrac12B_{\mathbf n}$. Hence $\operatorname{Tr}\mathcal N(\rho_{\mathbf n})^2=T+\sum_in_i\operatorname{Tr}(\bar RB_i)+\tfrac14\mathbf n^{\mathsf T}G\mathbf n$. The linear term integrates to zero because $\int\mathbf n\,d\mu=0$, and $\int\mathbf n^{\mathsf T}G\mathbf n\,d\mu=\operatorname{Tr}(SG)$. $\square$

This proves item 1 of Theorem 1, since $S=I/3$ for the Haar measure gives $\tfrac14\operatorname{Tr}(G)/3=\tfrac1{12}\sum_im_i$.

**Lemma 2 (antipodal pair).** For every unit $\mathbf n$, $\mathbf n^{\mathsf T}G\mathbf n\le4T$, with equality if and only if $\mathcal N(\rho_{\mathbf n})\mathcal N(\rho_{-\mathbf n})=0$, which is equivalent to $d_{\mathbf n}=1$.

*Proof.* Put $A=\mathcal N(\rho_{\mathbf n})$ and $B=\mathcal N(\rho_{-\mathbf n})$. Then $A+B=\mathcal N(I)=2\bar R$ and $A-B=B_{\mathbf n}$, so

$$
\mathbf n^{\mathsf T}G\mathbf n=\operatorname{Tr}(A-B)^2=\operatorname{Tr}(A+B)^2-4\operatorname{Tr}(AB)=4T-4\operatorname{Tr}(AB).
$$

For positive trace-class $A,B$ we have $\operatorname{Tr}(AB)=\|A^{1/2}B^{1/2}\|_2^2\ge0$, with equality if and only if $A^{1/2}B^{1/2}=0$, that is $AB=0$. Two density operators satisfy $AB=0$ exactly when their supports are orthogonal, which is exactly when $\tfrac12\|A-B\|_1=1$. $\square$

**Lemma 3 (two axes suffice for recovery).** If $d_{\mathbf n}=d_{\mathbf m}=1$ for two non-parallel unit vectors $\mathbf n,\mathbf m$, then $\mathcal N$ is exactly recoverable. Conversely, an exactly recoverable channel has $d_{\mathbf n}=1$ for every unit $\mathbf n$.

*Proof.* Let $V:\mathbb C^2\to\mathcal K\otimes\mathcal E$ be a Stinespring isometry and let $\psi_\pm$ be the eigenvectors of $\mathbf n\cdot\boldsymbol\sigma$ with eigenvalues $\pm1$. Put $A=\mathcal N(\rho_{\mathbf n})$, $B=\mathcal N(\rho_{-\mathbf n})$, let $\Pi$ be the support projection of $A$ and let $H=2\Pi-I$, a self-adjoint unitary. Since $AB=0$ by Lemma 2, $B\Pi=0$, so $\operatorname{Tr}(AH)=1$ and $\operatorname{Tr}(BH)=-1$. Now $\operatorname{Tr}(AH)=\langle V\psi_+,(H\otimes I)V\psi_+\rangle=1$, where $V\psi_+$ is a unit vector and $H\otimes I$ has norm one. Equality in the Cauchy–Schwarz inequality forces $(H\otimes I)V\psi_+=V\psi_+$, and in the same way $(H\otimes I)V\psi_-=-V\psi_-$. Hence

$$
(H\otimes I)V=V(\mathbf n\cdot\boldsymbol\sigma).
$$

For every bounded operator $O$ on $\mathcal E$, the operator $C=V^\dagger(I\otimes O)V$ on $\mathbb C^2$ then commutes with $\mathbf n\cdot\boldsymbol\sigma$:

$$
C(\mathbf n\cdot\boldsymbol\sigma)=V^\dagger(I\otimes O)(H\otimes I)V=V^\dagger(H\otimes I)(I\otimes O)V=(\mathbf n\cdot\boldsymbol\sigma)C,
$$

where the last step uses $V^\dagger(H\otimes I)=\bigl((H\otimes I)V\bigr)^\dagger=(\mathbf n\cdot\boldsymbol\sigma)V^\dagger$. The same holds for $\mathbf m$. Since $(\mathbf n\cdot\boldsymbol\sigma)(\mathbf m\cdot\boldsymbol\sigma)=(\mathbf n\cdot\mathbf m)I+i(\mathbf n\times\mathbf m)\cdot\boldsymbol\sigma$ with $\mathbf n\times\mathbf m\ne0$, the two operators generate $M_2(\mathbb C)$, so $C=c(O)I$ is a scalar.

Choose an orthonormal basis $(e_k)$ of $\mathcal E$ and write $V\psi=\sum_kK_k\psi\otimes e_k$. Taking $O=|e_k\rangle\langle e_l|$ gives $K_k^\dagger K_l=c_{kl}I$. The matrix $c$ is positive semidefinite with $\sum_kc_{kk}=1$. Diagonalize it, $c=UDU^\dagger$ with $U$ unitary and $D=\operatorname{diag}(d_j)$, and put $F_j=\sum_kU_{kj}K_k$. The sum converges in norm because $\sum_k|U_{kj}|\|K_k\|\le(\sum_k|U_{kj}|^2)^{1/2}(\sum_kc_{kk})^{1/2}=1$. Then $F_j^\dagger F_i=d_j\delta_{ij}I$ and $\sum_jF_j\rho F_j^\dagger=\mathcal N(\rho)$. For $d_j>0$ write $F_j=\sqrt{d_j}W_j$ with isometries $W_j$ whose ranges are mutually orthogonal. Let $\Pi_0=I-\sum_jW_jW_j^\dagger$ and fix any state $\tau$ on $\mathbb C^2$. The map

$$
\mathcal R(X)=\sum_jW_j^\dagger XW_j+\operatorname{Tr}(\Pi_0X)\,\tau
$$

is completely positive and trace preserving, and $\mathcal R(\mathcal N(\rho))=\sum_jd_j\rho=\rho$. This is the Knill–Laflamme construction [Knill, Laflamme 1997].

Conversely, if $\mathcal R\circ\mathcal N=\mathrm{id}$, then $2=\|\mathbf n\cdot\boldsymbol\sigma\|_1=\|\mathcal R(B_{\mathbf n})\|_1\le\|B_{\mathbf n}\|_1\le2$, because positive trace-preserving maps contract the trace norm of self-adjoint operators. So $d_{\mathbf n}=1$. $\square$

**Proof of items 2 to 4.** By Lemma 1, $\rho_2^\mu=1+\operatorname{Tr}(SG)/(4T)$. Since $S,G\ge0$, $\operatorname{Tr}(SG)=\operatorname{Tr}(S^{1/2}GS^{1/2})\ge0$, so $\rho_2^\mu\ge1$. Lemma 2 gives $G\le4T\,I$ as quadratic forms, so $\operatorname{Tr}(S(4TI-G))\ge0$ and $\operatorname{Tr}(SG)\le4T\operatorname{Tr}S=4T$, so $\rho_2^\mu\le2$.

Equality $\rho_2^\mu=2$ means $\operatorname{Tr}(S^{1/2}(4TI-G)S^{1/2})=0$. Since $4TI-G\ge0$, this holds if and only if $(4TI-G)$ vanishes on the range of $S$, that is $\mathbf n^{\mathsf T}G\mathbf n=4T$ for every unit $\mathbf n$ in that range. By Lemma 2 this is $d_{\mathbf n}=1$ on the range. If $\operatorname{rank}S\ge2$, the range contains two non-parallel unit vectors and Lemma 3 gives exact recovery. Conversely, exact recovery gives $d_{\mathbf n}=1$ for all $\mathbf n$, so $G=4TI$ and $\rho_2^\mu=2$.

Equality $\rho_2^\mu=1$ means $\operatorname{Tr}(S^{1/2}GS^{1/2})=0$, that is $G$ vanishes on the range of $S$, that is $\operatorname{Tr}B_{\mathbf n}^2=0$ and so $B_{\mathbf n}=0$ for $\mathbf n$ in the range. If $S$ has full rank, all three $B_i$ vanish and $\mathcal N(\rho)=\operatorname{Tr}(\rho)\bar R$. The converse is immediate. $\square$

The rank conditions are needed. The classical $z$ record $\mathcal N_z(\rho)=\langle0|\rho|0\rangle|0\rangle\langle0|+\langle1|\rho|1\rangle|1\rangle\langle1|$ has $G=\operatorname{diag}(0,0,2)$ and $T=1/2$. On the measure supported on $\pm\hat z$ it gives $\rho_2^\mu=2$, yet it is entanglement breaking. On the equatorial measure it gives $\rho_2^{\rm eq}=1$, yet it is not a replacement channel.

**Proof of item 5.** One checks $|\Phi\rangle\langle\Phi|=\tfrac14\sum_{P\in\{I,\sigma_x,\sigma_y,\sigma_z\}}P^{\mathsf T}\otimes P$, since $\sigma_y^{\mathsf T}=-\sigma_y$ and $|\Phi\rangle\langle\Phi|=\tfrac14(I+\sigma_x\otimes\sigma_x)(I+\sigma_z\otimes\sigma_z)$. Hence $J=\tfrac14\sum_PP^{\mathsf T}\otimes\mathcal N(P)$ and, using $\operatorname{Tr}(P^{\mathsf T}Q^{\mathsf T})=2\delta_{PQ}$,

$$
\operatorname{Tr}J^2=\tfrac18\sum_P\operatorname{Tr}\mathcal N(P)^2=\tfrac18\Bigl(4T+\sum_im_i\Bigr).
$$

Substituting $\sum_im_i=8\operatorname{Tr}J^2-4T$ into $\rho_2=1+\sum_im_i/(12T)$ gives $\rho_2=\tfrac23(1+\operatorname{Tr}J^2/T)$. $\square$

**Proof of item 6.** Let $J=\sum_ip_i\alpha_i\otimes\beta_i$ be separable. Its output marginal is $\operatorname{Tr}_AJ=\bar R=\sum_ip_i\beta_i$, so $I\otimes\bar R-J=\sum_ip_i(I-\alpha_i)\otimes\beta_i\ge0$. This is the reduction criterion [Horodecki, Horodecki 1999]. Since $J\ge0$, $\operatorname{Tr}[J(I\otimes\bar R-J)]=\operatorname{Tr}[J^{1/2}(I\otimes\bar R-J)J^{1/2}]\ge0$, and $\operatorname{Tr}[J(I\otimes\bar R)]=\operatorname{Tr}\bar R^2=T$. So $\operatorname{Tr}J^2\le T$, which by item 5 means $\sum_im_i=\operatorname{Tr}G\le4T$. Write $S=\sum_ks_k\mathbf u_k\mathbf u_k^{\mathsf T}$ in an orthonormal eigenbasis. Then $\operatorname{Tr}(SG)=\sum_ks_k\mathbf u_k^{\mathsf T}G\mathbf u_k\le\lambda_{\max}(S)\operatorname{Tr}G\le4T\lambda_{\max}(S)$, so $\rho_2^\mu\le1+\lambda_{\max}(S)$. The Haar measure has $\lambda_{\max}=1/3$ and the equatorial measures have $\lambda_{\max}=1/2$.

For attainment, let $\mathbf u$ be a unit eigenvector of $S$ for $\lambda_{\max}$, let $\psi_\pm$ be the eigenvectors of $\mathbf u\cdot\boldsymbol\sigma$, and let $\sigma_\pm$ be states with orthogonal supports. The channel $\mathcal N(\rho)=\langle\psi_+|\rho|\psi_+\rangle\sigma_++\langle\psi_-|\rho|\psi_-\rangle\sigma_-$ is entanglement breaking. It has $B_{\mathbf n}=(\mathbf n\cdot\mathbf u)(\sigma_+-\sigma_-)$ and $T=\tfrac14(\operatorname{Tr}\sigma_+^2+\operatorname{Tr}\sigma_-^2)$, so $G=4T\,\mathbf u\mathbf u^{\mathsf T}$ and $\operatorname{Tr}(SG)=4T\lambda_{\max}(S)$. $\square$

**Proof of Corollary 2.** For independent Haar inputs, $\mathbb E_{\psi'}\mathcal N(\psi')=\bar R$, so the denominator is $\mathbb E_\psi\operatorname{Tr}[\mathcal N(\psi)\bar R]=T$, using that the Haar average of $\psi$ is $I/2$. The numerator is $\mathbb E\operatorname{Tr}\mathcal N(\psi)^2$. For any trace-class $X,Y$ one has $\operatorname{Tr}(XY)=\operatorname{Tr}[(X\otimes Y)\mathbb F]$ with $\mathbb F$ the swap, which is the two-copy form. The logarithmic form and its range follow from Theorem 1. $\square$

**Proof of Corollary 3.** Write $\mathbf n_\theta=(\cos\theta,\sin\theta,0)$. By the expansion in Lemma 1, $\operatorname{Tr}[\mathcal N(\rho_\theta)\mathcal N(\rho_{\theta+\varphi})]=T+\tfrac12\sum_i(n_{\theta,i}+n_{\theta+\varphi,i})\operatorname{Tr}(\bar RB_i)+\tfrac14\mathbf n_\theta^{\mathsf T}G\mathbf n_{\theta+\varphi}$. Averaging over $K\ge3$ equally spaced $\theta_k$ removes the linear terms and every term in $e^{\pm2i\theta}$. With $\cos\theta\cos(\theta+\varphi)=\tfrac12[\cos\varphi+\cos(2\theta+\varphi)]$, $\sin\theta\sin(\theta+\varphi)=\tfrac12[\cos\varphi-\cos(2\theta+\varphi)]$ and $\cos\theta\sin(\theta+\varphi)+\sin\theta\cos(\theta+\varphi)=\sin(2\theta+\varphi)$, the average is $T+\tfrac18(m_x+m_y)\cos\varphi$. At $\varphi=0$ this is $T\rho_2^{\rm eq}$, with $\rho_2^{\rm eq}=1+(m_x+m_y)/(8T)$. Dividing gives the formula. At $\varphi=\pi$ the ratio $(2-\rho_2^{\rm eq})/\rho_2^{\rm eq}$ vanishes exactly when $\rho_2^{\rm eq}=2$, which by item 3 with $\operatorname{rank}S=2$ is exact recovery. By item 6, entanglement-breaking channels have $\rho_2^{\rm eq}\le3/2$, so the ratio is at least $1/3$. $\square$

**Proof of Proposition 4.** We use direct-sum channels. Let $\mathcal K=\bigoplus_b\mathcal K_b$ and $\mathcal N(\rho)=\bigoplus_bp_b\mathcal N_b(\rho)$ with input-independent weights $p_b$ and channels $\mathcal N_b$. Any decoder $\mathcal R$ satisfies $\mathcal R(\bigoplus_bp_bX_b)=\sum_bp_b\mathcal R_b(X_b)$, where $\mathcal R_b(X)=\mathcal R(0\oplus X\oplus0)$ is a channel. The Bell fidelity is linear in the channel, so $F(\mathcal N)\le\sum_bp_bF(\mathcal N_b)$, and block-wise decoders attain this. A replacement block has $F(\mathcal N_b)=1/4$, and an isometric block has $F(\mathcal N_b)=1$.

- *$\rho_2$ near 1 with $F$ near 1.* Take $\mathcal K=\mathbb C\oplus(\mathbb C^2\otimes\mathbb C^D)$ and $\mathcal N(\rho)=\lambda\operatorname{Tr}(\rho)|0\rangle\langle0|\oplus(1-\lambda)\rho\otimes I_D/D$. Then $T=\lambda^2+(1-\lambda)^2/(2D)$, every pure input gives purity $\lambda^2+(1-\lambda)^2/D$, and $F=1-\tfrac34\lambda$. With $x=(1-\lambda)^2/(D\lambda^2)$, $\rho_2=(1+x)/(1+x/2)$. Choosing $\lambda<\varepsilon$ and then $D$ large enough that $x<\varepsilon$ gives $\rho_2<1+\varepsilon$ and $F>1-\varepsilon$.
- *$\rho_2$ near 2 with $F$ near $1/4$.* Take $\mathcal K=\mathbb C^2\oplus\mathbb C^D$ and $\mathcal N(\rho)=p\rho\oplus(1-p)\operatorname{Tr}(\rho)I_D/D$. Then $T=p^2/2+(1-p)^2/D$, pure inputs give $p^2+(1-p)^2/D$, and $F=p+\tfrac14(1-p)$. Choosing $p$ small and then $D$ large gives $\rho_2$ arbitrarily close to 2 and $F$ arbitrarily close to $1/4$.
- *$\rho_2=6/5$ with $F>0.99$.* In the first family take $\lambda=1/(n+1)$ and $D=2n^2$. Then $x=1/2$, so $\rho_2=(3/2)/(5/4)=6/5$ for every $n$. At $n=100$, $F=1-3/404>0.9925$. $\square$

The mechanism is that purity weights each output eigenvalue by its square. A small eigenvalue that is isolated from the coded part, such as the "vacuum" block above, can dominate $T$ while carrying negligible probability. Conversely, a coded block with small probability but few dimensions can dominate both purities while a large replacement block carries almost all the probability.

## Checks and worked examples

**Standard channels.** All values below follow from Theorem 1 by direct substitution.

| Channel | $T$ | $\sum_im_i$ | $\rho_2$ | $\rho_2^{\rm eq}$ |
| --- | ---: | ---: | ---: | ---: |
| Isometry $\rho\mapsto W\rho W^\dagger$ | $1/2$ | $6$ | $2$ | $2$ |
| Replacement $\rho\mapsto\operatorname{Tr}(\rho)\tau$ | $\operatorname{Tr}\tau^2$ | $0$ | $1$ | $1$ |
| Classical $z$ record | $1/2$ | $2$ | $4/3$ | $1$ |
| Classical $x$ record | $1/2$ | $2$ | $4/3$ | $3/2$ |
| Depolarizing $(1-p)\rho+pI/2$ | $1/2$ | $6(1-p)^2$ | $1+(1-p)^2$ | $1+(1-p)^2$ |
| Erasure $(1-\epsilon)\rho\oplus\epsilon\,|e\rangle\langle e|$ | $\tfrac12(1-\epsilon)^2+\epsilon^2$ | $6(1-\epsilon)^2$ | $\dfrac{(1-\epsilon)^2+\epsilon^2}{\tfrac12(1-\epsilon)^2+\epsilon^2}$ | same |

The depolarizing channel is entanglement breaking for $p\ge2/3$, where $\rho_2\le10/9<4/3$, consistent with item 6. The erasure channel is never entanglement breaking for $\epsilon<1$, because a local projection onto the unerased block recovers a multiple of $|\Phi\rangle\langle\Phi|$, yet $\rho_2=4/3$ at $\epsilon=1/2$ and $\rho_2<4/3$ for $\epsilon>1/2$. Values at or below $4/3$ therefore do not certify entanglement breaking.

**A thermal multimode example (paired control).** Let $\sigma$ be any density operator whose spectrum can be split into pairs of equal eigenvalues $\lambda_p$ and a set of unpaired eigenvalues $\lambda_s$. Define a channel that writes the qubit isometrically into each pair with weight $2\lambda_p$ and outputs the fixed eigenvector $|s\rangle$ with weight $\lambda_s$. Its mean output is exactly $\sigma$. With $P_n=\operatorname{Tr}\sigma^n$ and $L_n=\sum_s\lambda_s^n$, a pure input gives purity $\sum_p(2\lambda_p)^2+\sum_s\lambda_s^2=2P_2-L_2$. Hence $\rho_2=2-L_2/P_2$, and by the direct-sum argument $F=1-\tfrac34L_1$.

Take $\sigma=\bigotimes_{j=1}^{K}\tau_{r_j}^{\otimes N}$, a product of thermal oscillator states $\tau_r=(1-r)\sum_{k\ge0}r^k|k\rangle\langle k|$, for $N$ identical species in each of $K$ frequency bins. Let the bins be flat bands of a Bose spectrum on $y\in[\ln K,2\ln K]$ with edges $y_j=(1+j/K)\ln K$. A flat band has mean occupation $\nu_j=\frac{1}{y_j-y_{j-1}}\int_{y_{j-1}}^{y_j}\frac{dy}{e^y-1}=\frac{\ln(1-e^{-y_j})-\ln(1-e^{-y_{j-1}})}{y_j-y_{j-1}}$, and $r_j=\nu_j/(1+\nu_j)$. Group the eigenvectors by the total occupation $k_j$ of each bin, summed over species. Within a group the eigenvalue is $\prod_j(1-r_j)^Nr_j^{k_j}$ with multiplicity $\prod_j\binom{k_j+N-1}{N-1}$. Pair vectors inside each group, which leaves one singleton exactly when every factor of the multiplicity is odd. Then

$$
P_n=\prod_j\Bigl[\frac{(1-r_j)^n}{1-r_j^n}\Bigr]^N.
$$

For $N=240$, Kummer's theorem on binomial coefficients modulo 2 says $\binom{k+239}{239}$ is odd exactly when adding $k$ and $239=11101111_2$ in binary has no carries, that is when $k\,\&\,239=0$. These are the $k\in\{0,16\}+256\mathbb Z_{\ge0}$, so

$$
L_n=\prod_j(1-r_j)^{nN}\frac{1+r_j^{16n}}{1-r_j^{256n}}.
$$

At $K=109$ and $N=240$ this gives (computed, script below)

- $\rho_2=2-L_2/P_2=1.2091280$, below the entanglement-breaking ceiling $4/3$;
- Bell infidelity $1-F=\tfrac34L_1=6.46\times10^{-23}$;
- share of the purity carried by the single vacuum eigenvalue, $\prod_j(1-r_j)^{2N}/P_2=0.790872$.

The decoder is almost perfect, yet $\rho_2$ sits in the range that every entanglement-breaking channel also reaches. The vacuum eigenvalue is unpaired and carries 79% of the purity while carrying probability below $10^{-22}$.

**Numerical checks (computed).** On 500 random channels with output dimension 2 to 5 and 1 to 4 Kraus operators, the Pauli form, the Choi form and the equatorial form hold to $9\times10^{-16}$, and the observed range of $\rho_2$ is $[1.031,2.000]$. On 500 random entanglement-breaking channels with output dimension 1 to 4, $\operatorname{Tr}J^2\le T$ holds in every case, the largest $\rho_2$ is $1.136$ and the largest $\rho_2^{\rm eq}$ is $1.156$. The examples of Proposition 4 evaluate to $(\rho_2,F)=(1.000049,0.9925)$ at $\lambda=10^{-2},D=10^8$, $(1.9998,0.2575)$ at $p=10^{-2},D=10^8$, and $(6/5,0.992574)$ at $n=100$. The script below reproduces every number in this section in under one second.

```python
import numpy as np
rng = np.random.default_rng(7)
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.])
PAULI = (X, Y, Z)

def random_channel(dout, nk):
    k = rng.normal(size=(nk, dout, 2)) + 1j * rng.normal(size=(nk, dout, 2))
    w, v = np.linalg.eigh(sum(a.conj().T @ a for a in k))
    s = v @ np.diag(w ** -0.5) @ v.conj().T
    return lambda r: sum(a @ s @ r @ s @ a.conj().T for a in k)

def random_eb(dout, k):
    g = [a @ a.conj().T for a in rng.normal(size=(k, 2, 2)) + 1j * rng.normal(size=(k, 2, 2))]
    w, v = np.linalg.eigh(sum(g)); s = v @ np.diag(w ** -0.5) @ v.conj().T
    povm = [s @ e @ s for e in g]
    sts = []
    for _ in range(k):
        a = rng.normal(size=(dout, dout)) + 1j * rng.normal(size=(dout, dout)); a = a @ a.conj().T
        sts.append(a / np.trace(a))
    return lambda r: sum(np.trace(e @ r) * st for e, st in zip(povm, sts))

def tr(a): return float(np.real(np.trace(a)))

def stats(N):
    rbar = N(I2 / 2); T = tr(rbar @ rbar)
    m = [tr(N(P) @ N(P)) for P in PAULI]
    six = [(I2 + s * P) / 2 for P in PAULI for s in (1, -1)]          # a 2-design
    rho2 = np.mean([tr(N(r) @ N(r)) for r in six]) / T
    eq = [(I2 + np.cos(t) * X + np.sin(t) * Y) / 2 for t in 2 * np.pi * np.arange(5) / 5]
    rho2eq = np.mean([tr(N(r) @ N(r)) for r in eq]) / T
    E = [np.outer(I2[i], I2[j]) for i in range(2) for j in range(2)]
    J = 0.5 * np.block([[N(E[0]), N(E[1])], [N(E[2]), N(E[3])]])
    return T, m, rho2, rho2eq, tr(J @ J)

err = 0.0; lo = 9.0; hi = 0.0
for _ in range(500):
    T, m, r2, r2eq, J2 = stats(random_channel(int(rng.integers(2, 6)), int(rng.integers(1, 5))))
    err = max(err, abs(r2 * T - T - sum(m) / 12), abs(r2 - 2 / 3 * (1 + J2 / T)),
              abs(r2eq - 1 - (m[0] + m[1]) / (8 * T)))
    lo, hi = min(lo, r2), max(hi, r2)
print("random channels: max identity error %.1e, rho2 range [%.4f, %.4f]" % (err, lo, hi))
worst = [0, 0, -1]
for _ in range(500):
    T, m, r2, r2eq, J2 = stats(random_eb(int(rng.integers(1, 5)), int(rng.integers(2, 6))))
    worst = [max(worst[0], r2), max(worst[1], r2eq), max(worst[2], J2 - T)]
print("entanglement-breaking: max rho2 %.4f, max rho2_eq %.4f, max TrJ^2-T %.1e" % tuple(worst))
for lam, D in ((1e-2, 1e8), (1e-3, 1e12)):      # rho2 -> 1 while F -> 1
    T = lam**2 + (1 - lam)**2 / (2 * D); pure = lam**2 + (1 - lam)**2 / D
    print("A: rho2=%.8f F=%.6f" % (pure / T, 1 - 3 * lam / 4))
for p, D in ((1e-2, 1e8), (1e-3, 1e12)):        # rho2 -> 2 while F -> 1/4
    T = p**2 / 2 + (1 - p)**2 / D; pure = p**2 + (1 - p)**2 / D
    print("B: rho2=%.8f F=%.6f" % (pure / T, p + (1 - p) / 4))
n = 100; lam = 1 / (n + 1); D = 2 * n * n         # rho2 = 6/5 exactly
T = lam**2 + (1 - lam)**2 / (2 * D); pure = lam**2 + (1 - lam)**2 / D
print("C: rho2=%.12f F=%.6f" % (pure / T, 1 - 3 * lam / 4))
K, N = 109, 240                                    # thermal paired control
y = np.linspace(np.log(K), 2 * np.log(K), K + 1)
lg = np.log1p(-np.exp(-y)); nu = np.diff(lg) / np.diff(y); r = nu / (1 + nu)
logP = lambda n: N * np.sum(n * np.log1p(-r) - np.log1p(-r**n))
logL = lambda n: np.sum(n * N * np.log1p(-r) + np.log1p(r**(16 * n)) - np.log1p(-r**(256 * n)))
print("D: rho2=%.7f 1-F=%.4e vacuum share=%.6f" % (
    2 - np.exp(logL(2) - logP(2)), 0.75 * np.exp(logL(1)), np.exp(2 * N * np.sum(np.log1p(-r)) - logP(2))))
```

## Scope and remarks

- **What is standard.** The Pauli expansion, the Haar second moment, the Choi purity identity and the reduction criterion are textbook tools. The pure-state average of output purity also appears in the unitarity of Wallman, Granade, Harper and Flammia, which averages the output purity with the identity component removed [Wallman et al. 2015]. For qubit-to-qubit channels the numerator $\mathbb E\operatorname{Tr}[(\mathcal N(\psi)-\bar R)^2]=T(\rho_2-1)$ is proportional to that unitarity. What we did not find in the literature is the normalization by the mixed-input purity $\operatorname{Tr}\mathcal N(I/2)^2$ for outputs of arbitrary dimension, and with it the exact characterization of both endpoints, the measure-dependent rank conditions and the entanglement-breaking ceiling $1+\lambda_{\max}(S)$.
- **Information content.** By item 5, $\rho_2$ is an affine function of the reference purity ratio $\operatorname{Tr}J^2/\operatorname{Tr}\bar R^2$, so it carries the same information as the two-copy reference test. Its advantage is operational: the reference system is replaced by prepared pure inputs, and the normalization of the output cancels.
- **What it decides.** $\rho_2=1$ exactly for replacement channels, which is the semiclassical Hawking answer for a diary. $\rho_2=2$ exactly for exactly recoverable channels. A value above $4/3$ certifies that the channel is not entanglement breaking.
- **What it does not decide.** By Proposition 4, a value strictly between the endpoints, or arbitrarily near either endpoint, fixes neither the decoding fidelity nor, below $4/3$, the presence of entanglement. Quantitative fidelity statements need extra spectral control of the output, for example a bound on the tail of the spectrum of $\bar R$, or higher replica moments.
- **Use in a replica calculation.** A gravitational two-replica computation of $\rho_2$ needs two sewing prescriptions on the radiation, one with the same pure diary in both copies and one with independent diaries. The copies must be independent preparations of one physical channel. If a sum over saddles averages over a hidden label shared by the two copies, then $\rho_2=2$ certifies each member of the ensemble, not the label-averaged channel available to an observer. We do not compute $\rho_2$ for any gravitational model here.
- **Infinite dimensions.** All statements hold for a separable output space with trace-class outputs. Every quantity is a Hilbert–Schmidt pairing of trace-class operators, and the recovery construction uses a countable Kraus family.

## References

1. G. Penington, "Entanglement wedge reconstruction and the information paradox," JHEP 09 (2020) 002, arXiv:1905.08255.
2. A. Almheiri, N. Engelhardt, D. Marolf, H. Maxfield, "The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole," JHEP 12 (2019) 063, arXiv:1905.08762.
3. A. Almheiri, T. Hartman, J. Maldacena, E. Shaghoulian, A. Tajdini, "Replica wormholes and the entropy of Hawking radiation," JHEP 05 (2020) 013, arXiv:1911.12333.
4. G. Penington, S. H. Shenker, D. Stanford, Z. Yang, "Replica wormholes and the black hole interior," JHEP 03 (2022) 205, arXiv:1911.11977.
5. E. Knill, R. Laflamme, "Theory of quantum error-correcting codes," Phys. Rev. A 55, 900 (1997), arXiv:quant-ph/9604034.
6. M. Horodecki, P. Horodecki, "Reduction criterion of separability and limits for a class of distillation protocols," Phys. Rev. A 59, 4206 (1999), arXiv:quant-ph/9708015.
7. M. Horodecki, P. W. Shor, M. B. Ruskai, "General entanglement breaking channels," Rev. Math. Phys. 15, 629 (2003), arXiv:quant-ph/0302031.
8. J. J. Wallman, C. Granade, R. Harper, S. T. Flammia, "Estimating the coherence of noise," New J. Phys. 17, 113020 (2015), arXiv:1503.07865.
