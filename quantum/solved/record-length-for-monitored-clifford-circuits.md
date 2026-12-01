# Record length for monitored Clifford circuits

## Abstract

A quantum input is processed by a monitored circuit. The measurement outcomes form a classical record held by one party, and the final quantum registers go to a receiver who must restore the input's entanglement with a reference. We ask how many distinct values a message computed from the record must take. For any process, a message with $L$ values can raise the best achievable entanglement fidelity by at most a factor of $L$: $F^*(L)\le L\,F^*(1)$, even with shared entanglement. For a schedule of Clifford gates, Pauli measurements and Pauli feed-forward over $\mathbb F_p$ in which the input is recoverable, the optimum is exactly $F^*(L)=\min(1,L/p^{m})$ with $m=2k-I(R:Q)/\log_2p$, where $k$ is the number of input qudits and $I(R:Q)$ is the reference–system mutual information after the record is discarded. Asymptotically, $m\log_2p$ equals the conditional mutual information $I(R:M|Q)$ between the reference and the record given the system, and $I(R:M|Q)$ lower-bounds the record rate of every process with near-perfect recovery. Outside the stabilizer class the exact law fails: for $n$ Bell pairs hit by random, recorded $T$ gates, $2k-I(R:Q)$ is only $0.2333\,n$ bits, yet exact recovery without entanglement needs all $n$ record bits, and the no-message fidelity is exactly $\cos^{2n}(\pi/16)$.

## Problem

A sender holds the classical record $M$ of a monitored quantum process, and a receiver holds the process's final quantum registers $Q$. Initially the process input was maximally entangled with a reference $R$ of dimension $d$. The sender sends the receiver a message $W$ that takes at most $L$ values. The receiver then applies a decoding channel, chosen according to $W$, to $Q$ and tries to restore the maximally entangled state with $R$. We ask:

1. How large can the entanglement fidelity be, as a function of $L$?
2. What is the smallest $L$ that allows exact recovery, and what is the smallest rate in the asymptotic limit?
3. When the process is a monitored Clifford circuit, can these be expressed through entropies of the state obtained by discarding the record?

## Main result

Notation is fixed in the next section. $F^*(L)$ is the best fidelity with an $L$-valued message and no shared entanglement. $F^*_E(L)$ is the same with arbitrary shared entanglement, which includes shared randomness. $\rho_{RQ}$ is the unread state, obtained by averaging over the record.

> **Theorem 1 (a message multiplies the fidelity by at most its alphabet size).** For every process and every $L\ge1$,
>
> $$F^*_E(L)\ \le\ L\,F^*(1),\qquad F^*_E(1)=F^*(1).$$

> **Theorem 2 (Clifford record-length law).** Let the process be a monitored Clifford schedule over $\mathbb F_p$ with $k$ input qudits, and suppose the input is recoverable from the system together with the full record. Then
>
> $$m_{\rm rec}:=2k-\frac{I(R:Q)_\rho}{\log_2 p}$$
>
> is an integer with $0\le m_{\rm rec}\le2k$. With $N=p^{m_{\rm rec}}$, for every $L\ge1$,
>
> $$F^*(L)=F^*_E(L)=\min\Bigl(1,\frac LN\Bigr).$$
>
> The optimum is attained by a deterministic encoder and a decoder that measures a syndrome and then inverts one encoding isometry.

> **Corollary 3.** In the setting of Theorem 2:
>
> **(i)** Fidelity at least $1-\varepsilon$ is possible exactly when $L\ge\lceil(1-\varepsilon)N\rceil$. So tolerating error $\varepsilon$ saves at most $\log_p\frac1{1-\varepsilon}$ symbols, and saves nothing when $\varepsilon<1/N$.
>
> **(ii)** A message that keeps all but $j$ of the $m_{\rm rec}$ symbols, so that $L=N/p^j$, gives fidelity exactly $p^{-j}$. At $p=109$, each dropped base-109 symbol costs a factor of 109.
>
> **(iii)** For $n$ independent copies, $F^*_E(L)=\min(1,L/N^n)$. A rate $\frac1n\log_pL\le m_{\rm rec}-\delta$ forces $F\le p^{-n\delta}$.

> **Theorem 4 (asymptotic form).** Let $d$ be the input dimension.
>
> **(a)** If every conditional state $\rho^m_{RQ}$ is pure and has maximally mixed marginal on $R$, then
>
> $$2\log_2d-I(R:Q)_\rho=I(R:M|Q).$$
>
> In particular $m_{\rm rec}=I(R:M|Q)/\log_2p$ in Theorem 2.
>
> **(b)** For every process and every protocol with $L$ message values, shared entanglement allowed, and fidelity $F\ge3/4$, put $\varepsilon=\sqrt{1-F}$. Then
>
> $$\log_2L\ \ge\ 2\log_2d-I(R:Q)_\rho-3\varepsilon\log_2d-2h(\varepsilon).$$
>
> **(c)** Hence for $n$ independent copies and any sequence of protocols with $F_n\to1$, $\liminf_n\frac1n\log_2L_n\ge2\log_2d-I(R:Q)_\rho$. For Clifford schedules this rate, $m_{\rm rec}\log_2p$, is attained exactly with one copy and zero error.

> **Theorem 5 (the law fails for $T$ gates).** Take $n$ Bell pairs, so $p=2$, $k=n$ and $d=2^n$. Let the record be $n$ independent uniform bits $m_i$, and let the system half of pair $i$ undergo $T^{m_i}$ with $T=\mathrm{diag}(1,e^{i\pi/4})$. Then:
>
> **(a)** Every conditional state is maximally entangled, and $2n-I(R:Q)=I(R:M|Q)=n\,h(\cos^2\frac\pi{16})=0.233327\,n$ bits, while $H(M|Q)=n$ bits.
>
> **(b)** $F^*_E(1)=F^*(1)=\cos^{2n}(\pi/16)=(0.961940)^n$.
>
> **(c)** No protocol without shared entanglement and with fewer than $2^n$ message values recovers exactly. For $0\le j\le n$, $\cos^{2(n-j)}(\pi/16)\le F^*(2^j)\le\min\bigl(1,2^j\cos^{2n}(\pi/16)\bigr)$.
>
> **(d)** The formula $\min(1,L/2^{m_{\rm rec}})$ with $m_{\rm rec}=0.233327\,n$ is therefore wrong in both directions. At $L=1$ it gives $(0.850671)^n$ instead of $(0.961940)^n$. For $n\ge2$ and $L=2^n-1$ it gives 1, while no unassisted protocol reaches fidelity 1.

## Setup and notation

**Processes and protocols.** Let $d\ge2$. The reference $R$ and the input register $Q_{\rm in}$ have dimension $d$ and start in $|\Phi_d\rangle=d^{-1/2}\sum_{j=0}^{d-1}|j\rangle_R|j\rangle_{Q_{\rm in}}$. A process is an instrument $\{\mathcal N_m\}_{m\in\mathcal M}$ from $Q_{\rm in}$ to an output system $Q$: completely positive maps whose sum is trace preserving. Write

$$
P(m)\,\rho^m_{RQ}=(\mathrm{id}_R\otimes\mathcal N_m)(\Phi_d),\qquad \rho_{RQ}=\sum_mP(m)\,\rho^m_{RQ}
$$

for the conditional states and the unread state. The record $M$ is distributed according to $P$, and $\rho_{RQM}=\sum_mP(m)\rho^m_{RQ}\otimes|m\rangle\langle m|_M$.

An entanglement-assisted protocol with $L$ message values consists of three parts:

1. a shared state $\tau_{A_0B_0}$;
2. for each record $m$, a POVM $\{\Pi^m_w\}_{w=1}^L$ on the sender's $A_0$;
3. decoding channels $\mathcal D_w$ from $QB_0$ to a register $R'\cong\mathbb C^d$.

With $\tau^{m,w}_{B_0}=\operatorname{tr}_{A_0}[(\Pi^m_w\otimes I)\tau_{A_0B_0}]$, its entanglement fidelity is

$$
F=\sum_{m,w}P(m)\,\bigl\langle\Phi_d\bigr|(\mathrm{id}_R\otimes\mathcal D_w)\bigl(\rho^m_{RQ}\otimes\tau^{m,w}_{B_0}\bigr)\bigl|\Phi_d\bigr\rangle .
$$

Taking $B_0$ trivial gives the unassisted protocols, which have possibly randomized encoders. $F^*(L)$ and $F^*_E(L)$ are the suprema of $F$ over unassisted and assisted protocols, respectively. The input is *recoverable* if for every $m$ with $P(m)>0$ some channel $\mathcal D_m$ on $Q$ has $\langle\Phi_d|(\mathrm{id}\otimes\mathcal D_m)(\rho^m)|\Phi_d\rangle=1$.

**Entropies.** All logarithms are base 2 unless a base is written, and $h(x)=-x\log x-(1-x)\log(1-x)$. $H$ is the von Neumann entropy. $I(A:B)=H(A)+H(B)-H(AB)$ and $I(A:B|C)=H(AC)+H(BC)-H(ABC)-H(C)$. The chain rule $I(A:BC)=I(A:C)+I(A:B|C)$ holds. For a classical register $W$, $0\le H(W|E)\le H(W)\le\log|W|$ [NC00, Ch. 11].

**Weyl (generalized Pauli) operators over $\mathbb F_p$.** Let $p$ be prime and $\omega=e^{2\pi i/p}$. On $\mathbb C^p$, let $X|j\rangle=|j+1\rangle$ and $Z|j\rangle=\omega^j|j\rangle$. For $n$ qudits and $x=(x^{(1)},\dots,x^{(n)})\in\mathbb F_p^{2n}$ with $x^{(i)}=(x^{(i)}_1,x^{(i)}_2)$, let $D(x)=\bigotimes_iX^{x^{(i)}_1}Z^{x^{(i)}_2}$. With the symplectic form $[x,y]=\sum_i\bigl(x^{(i)}_2y^{(i)}_1-x^{(i)}_1y^{(i)}_2\bigr)$,

$$
D(x)D(y)=\omega^{[x,y]}D(y)D(x),\qquad D(x)D(y)\propto D(x+y),\qquad \operatorname{tr}\bigl(D(x)^\dagger D(y)\bigr)=p^n\delta_{xy}.
$$

So every operator expands as $A=p^{-n}\sum_x\operatorname{tr}(D(x)^\dagger A)\,D(x)$. For a subspace $V$, $V^\perp=\{x:[x,v]=0\ \forall v\in V\}$ has dimension $2n-\dim V$. $V$ is *isotropic* if $V\subseteq V^\perp$ and *Lagrangian* if $V=V^\perp$, which forces $\dim V=n$. A unit vector $\psi$ is a *stabilizer state with label space* $S$ if $S$ is Lagrangian and $\psi$ is an eigenvector of every $D(s)$, $s\in S$.

A *Clifford unitary* is a unitary $U$ with $UD(x)U^\dagger\propto D(F_Ux)$ for all $x$. The map $F_U$ is additive, because $D(x)D(y)\propto D(x+y)$ and Weyl operators with different labels are linearly independent, hence $\mathbb F_p$-linear. It preserves $[\cdot,\cdot]$, because conjugation preserves commutation phases [Got99].

**Monitored Clifford schedules.** Take $d=p^k$. The system $Q$ consists of $n_Q\ge k$ qudits of dimension $p$, of which the first $k$ form $Q_{\rm in}$ and the rest start in $|0\rangle$. A schedule is a fixed finite sequence of steps on $Q$ of three kinds:

- **(C)** a Clifford unitary $U$;
- **(M)** a measurement of the eigenbasis of $D(a)$ for a fixed label $a$ on $Q$. Since $D(a)^p$ is a scalar, the eigenvalues have the form $c_a\omega^j$ for a fixed $c_a$, and the outcome $j\in\mathbb F_p$ is appended to the record;
- **(P)** a Weyl operator $D(f(\text{outcomes so far}))$ on $Q$, with $f$ a fixed affine map.

Only the Weyl corrections in (P) depend on outcomes. A reset of a qudit to $|0\rangle$ is a $Z$ measurement followed by $X^{-j}$. Labels on $RQ$ are written $x\oplus y\in\mathbb F_p^{2k}\oplus\mathbb F_p^{2n_Q}$, and $n=k+n_Q$.

## Proof

**Lemma A (stabilizer states).** In this lemma the system has $n'$ qudits and labels lie in $\mathbb F_p^{2n'}$. Let $\psi$ be a stabilizer state with label space $S$.

(i) For $x\notin S$, $\langle\psi|D(x)|\psi\rangle=0$. For $s\in S$, $D(s)\psi=\lambda\psi$ with $\lvert\lambda\rvert=1$.

(ii) $D(t)\psi\perp D(t')\psi$ if $t-t'\notin S$, and $D(t)\psi\propto D(t')\psi$ if $t-t'\in S$.

(iii) Let $T$ be isotropic and let $\mu:T\to U(1)$ be the eigenvalue function of a common eigenvector of all $D(y)$, $y\in T$. Then $P_\mu=\lvert T\rvert^{-1}\sum_{y\in T}\overline{\mu(y)}D(y)$ is the projector onto the joint eigenspace $\{\phi:D(y)\phi=\mu(y)\phi\ \forall y\in T\}$, and that space has dimension $p^{n'}/\lvert T\rvert$.

*Proof.* (i) Since $S=S^\perp$, there is $s\in S$ with $[s,x]\ne0$, and $D(s)\psi=\lambda\psi$. Then $\langle\psi|D(x)|\psi\rangle=\langle\psi|D(s)^\dagger D(x)D(s)|\psi\rangle=\omega^{-[s,x]}\langle\psi|D(x)|\psi\rangle$, which forces 0. (ii) $D(t)^\dagger D(t')\propto D(t'-t)$. Apply (i), or use $D(t'-t)\psi\propto\psi$. (iii) If $D(y)D(y')=c\,D(y+y')$, then acting on the common eigenvector gives $\mu(y)\mu(y')=c\,\mu(y+y')$. So $y\mapsto\overline{\mu(y)}D(y)$ is a unitary representation of the abelian group $T$, and $P_\mu$ is its averaging projector onto the vectors on which every $\overline{\mu(y)}D(y)$ acts as 1. Its trace is $\lvert T\rvert^{-1}\operatorname{tr}D(0)=p^{n'}/\lvert T\rvert$. $\square$

**Lemma B (sum rule).** Let $\mathcal E$ be a channel on $\mathbb C^d$ and $\{\chi_j\}$ an orthonormal set in $\mathbb C^d\otimes\mathbb C^d$. Then $\sum_j\langle\Phi_d|(\mathrm{id}\otimes\mathcal E)(|\chi_j\rangle\langle\chi_j|)|\Phi_d\rangle\le1$.

*Proof.* Extend the set to an orthonormal basis. Every added term is nonnegative, and the full sum equals $\langle\Phi_d|(\mathrm{id}\otimes\mathcal E)(I\otimes I)|\Phi_d\rangle=\langle\Phi_d|I\otimes\mathcal E(I)|\Phi_d\rangle=\operatorname{tr}\mathcal E(I)/d=1$. $\square$

**Lemma C (structure of monitored Clifford schedules).** For every monitored Clifford schedule there are:

- a Lagrangian $S\subset\mathbb F_p^{2n}$ (labels on $RQ$);
- a stabilizer state $\psi^\circ$ with label space $S$;
- an integer $r\ge0$ and an affine map $\theta:\mathbb F_p^r\to\mathbb F_p^{2n}/S$.

They have the following properties. The records of positive probability are in bijection with $u\in\mathbb F_p^r$, and each has probability $p^{-r}$. The conditional state for the record corresponding to $u$ is $D(t)\psi^\circ$ up to a phase, for any representative $t$ of $\theta(u)$.

*Proof.* Induction over the steps. *Start.* $\psi^\circ=|\Phi_d\rangle_{RQ_{\rm in}}\otimes|0\rangle^{\otimes(n_Q-k)}$, with $r=0$ and $\theta=0$. Here $|\Phi_p\rangle$ is a common eigenvector of $X\otimes X$ and $Z\otimes Z^{-1}$, and $|0\rangle$ is an eigenvector of $Z$. The corresponding $2k+(n_Q-k)=n$ labels are independent and pairwise orthogonal under $[\cdot,\cdot]$, for example $[(1,0;1,0),(0,1;0,-1)]=-1+1=0$, so they span a Lagrangian. *(C).* $U$ acts on $Q$ only. $U\psi^\circ$ is a stabilizer state with label space $F_US$, which is Lagrangian because $F_U$ is symplectic. Also $UD(t)\psi^\circ\propto D(F_Ut)U\psi^\circ$, so $\theta\mapsto F_U\theta$. *(P).* $D(f(u))D(t)\psi^\circ\propto D(t+f(u))\psi^\circ$, so $\theta\mapsto\theta+f$, which is still affine. *(M) with $a\in S$.* $D(a)\psi^\circ=c_a\omega^{j^\circ}\psi^\circ$. Since $D(a)D(t)=\omega^{[a,t]}D(t)D(a)$, the state $D(t)\psi^\circ$ is an eigenvector with outcome $j^\circ+[a,t]$, which is deterministic and well defined modulo $S$. Nothing changes. *(M) with $a\notin S$.* Let $P_j$ be the spectral projector for outcome $j$. From the commutation relation, $D(t)P_jD(t)^\dagger=P_{j+[a,t]}$. Choose $s_0\in S$ with $[a,s_0]=1$, which is possible because $a\notin S^\perp$. Then $P_jD(js_0)=D(js_0)P_0$, and $D(js_0)\psi^\circ\propto\psi^\circ$, so $P_j\psi^\circ\propto D(js_0)P_0\psi^\circ$. All $P_j\psi^\circ$ therefore have equal norm, hence norm $p^{-1/2}$. Put $\psi^{\circ\prime}=\sqrt p\,P_0\psi^\circ$. It is an eigenvector of $D(a)$ and of every $D(s)$, $s\in S\cap a^\perp$, since these commute with $D(a)$ and hence with $P_0$. Its label space $S'=(S\cap a^\perp)+\mathbb F_pa$ is isotropic of dimension $(n-1)+1$, hence Lagrangian. For any $t$, $\lVert P_jD(t)\psi^\circ\rVert^2=\lVert P_{j-[a,t]}\psi^\circ\rVert^2=1/p$, so the new outcome $j$ is uniform and independent of the past. The post-measurement state is

$$
P_jD(t)\psi^\circ=D(t)P_{j-[a,t]}\psi^\circ\ \propto\ D\bigl(t+(j-[a,t])\,s_0\bigr)\psi^{\circ\prime}.
$$

So $u\mapsto(u,j)$, $r\mapsto r+1$, and $\theta'=\theta+(j-[a,\theta])s_0$, which is affine. Changing $t$ by $s\in S$ changes $\theta'$ by $s-[a,s]s_0\in S\cap a^\perp\subseteq S'$, so $\theta'$ is well defined modulo $S'$. Deterministic outcomes are functions of earlier fresh ones, which gives the bijection between records and $u$ and the probabilities $p^{-r}$. $\square$

Let $\mathcal T=\theta(\mathbb F_p^r)$, an affine subspace of $V=\mathbb F_p^{2n}/S$ with direction $\mathcal T_0$. Since $U$ is uniform, $G=\theta(U)$ is uniform on $\mathcal T$, because the fibers of an affine map are cosets of its kernel. By Lemma C the conditional state depends on the record only through $G$. Write $\psi_g=D(g)\psi^\circ$ for $g\in\mathcal T$, using any representative.

**Lemma D (sectors and frames).** Assume the input is recoverable. Let $S_Q=\{y:0\oplus y\in S\}$, and let $\sigma:V\to S_Q^*$ be the linear map $\sigma(t)(y)=[0\oplus y,t]$. Put $K=\mathcal T_0\cap\ker\sigma$ and $N=\lvert K\rvert$. Then:

(a) $S\cap(\mathbb F_p^{2k}\oplus0)=0$, $\dim S_Q=n_Q-k$, and $\lvert\ker\sigma\rvert=p^{2k}$;

(b) $\operatorname{tr}_R\psi_g=p^{-k}\Pi_{\sigma(g)}$, where the $\Pi_c$ are rank-$p^k$ projectors that are equal for equal $c$ and orthogonal for different $c$;

(c) $I(R:Q)_\rho=2k\log p-\log N$. Hence $N=p^{m_{\rm rec}}$, and $m_{\rm rec}$ is an integer in $[0,2k]$.

*Proof.* (a) A pure state on $RQ$ admits an exact decoder exactly when its $R$-marginal is $I/d$. If the marginal is $I/d$, Schmidt decomposition gives $\psi=(I\otimes V)|\Phi_d\rangle$ for an isometry $V$, and $X\mapsto V^\dagger XV+\operatorname{tr}((I-VV^\dagger)X)\,\sigma_0$ inverts it. Conversely, decoders do not change the $R$-marginal. The Weyl coefficients of the $R$-marginal of $\psi_g$ are $\langle\psi_g|D(x\oplus0)^\dagger|\psi_g\rangle$, which by Lemma A(i) are nonzero exactly when $x\oplus0\in S$. So recoverability means $S\cap(\mathbb F_p^{2k}\oplus0)=0$. Now $x\oplus0\in S=S^\perp$ if and only if $x$ is orthogonal to the projection $\pi_R(S)$. Hence $\pi_R(S)=\mathbb F_p^{2k}$, and $\dim S_Q=\dim\ker(\pi_R|_S)=n-2k=n_Q-k$. Finally, $\ker\sigma=(0\oplus S_Q)^\perp/S$ has dimension $(2n-(n_Q-k))-n=2k$.

(b) By Lemma A(i), the Weyl coefficients of $\operatorname{tr}_R\psi_g$ vanish off $S_Q$. For $y\in S_Q$, $D(0\oplus y)\psi_g=\mu_g(y)\psi_g$ with $\mu_g(y)=\omega^{[0\oplus y,g]}\mu_0(y)$. So $\operatorname{tr}_R\psi_g=p^{-n_Q}\sum_{y\in S_Q}\overline{\mu_g(y)}D(y)=p^{-k}P_{\mu_g}$ in the notation of Lemma A(iii), with rank $p^{n_Q}/p^{n_Q-k}=p^k$. Moreover $\mu_g=\mu_{g'}$ if and only if $\sigma(g)=\sigma(g')$. Joint eigenspaces for different eigenvalue functions are orthogonal.

(c) The $\psi_g$, $g\in\mathcal T$, are pairwise orthogonal by Lemma A(ii), and $G$ is uniform, so $H(RQ)=\log\lvert\mathcal T\rvert$. Since $R$ is never acted on, $H(R)=k\log p$. By (b), $\rho_Q=\sum_cP(c)\,p^{-k}\Pi_c$ with orthogonal blocks, so $H(Q)=H(\sigma(G))+k\log p$. The variable $\sigma(G)$ is uniform on $\sigma(\mathcal T)$, whose fibers in $\mathcal T$ are cosets of $K$, so $H(\sigma(G))=\log(\lvert\mathcal T\rvert/N)$. Adding up gives $I(R:Q)=2k\log p-\log N$. Since $K\le\ker\sigma$, $N\le p^{2k}$. $\square$

**Proof of Theorem 1.** Since $0\le\Pi^m_w\le I$, we have $\tau^{m,w}_{B_0}\le\tau_{B_0}$. Because $\rho^m\ge0$, it follows that $\sum_mP(m)\rho^m_{RQ}\otimes\tau^{m,w}_{B_0}\le\rho_{RQ}\otimes\tau_{B_0}$ for each $w$. Complete positivity of $\mathrm{id}\otimes\mathcal D_w$ preserves this order, so

$$
F\le\sum_{w=1}^L\bigl\langle\Phi_d\bigr|(\mathrm{id}\otimes\mathcal D_w)(\rho_{RQ}\otimes\tau_{B_0})\bigl|\Phi_d\bigr\rangle .
$$

Each term is the fidelity of the unassisted, message-free decoder $X\mapsto\mathcal D_w(X\otimes\tau_{B_0})$ on $\rho_{RQ}$, hence at most $F^*(1)$. With $L=1$ this gives $F^*_E(1)\le F^*(1)$, and the reverse inequality is trivial. $\square$

**Proof of Theorem 2.** *Converse.* Consider a message-free decoder $\mathcal D$ on $Q$. Group the frames by sector $c\in\sigma(\mathcal T)$, and fix an isometry $V_c$ from $\mathbb C^d$ onto the range of $\Pi_c$. For $g$ in sector $c$, $\psi_g$ has $R$-marginal $I/d$ and $Q$-support $\operatorname{ran}\Pi_c$ by Lemma D. So $\psi_g=(I\otimes V_cU_g)|\Phi_d\rangle$ with $U_g$ unitary on $\mathbb C^d$. By Lemma A(ii) the vectors $(I\otimes U_g)|\Phi_d\rangle$, for $g$ in one sector, are orthonormal, and each sector contains $N$ frames. Lemma B applied to $\mathcal E_c=\mathcal D(V_c\cdot V_c^\dagger)$ gives $\frac1N\sum_{g\in\text{sector }c}\langle\Phi_d|(\mathrm{id}\otimes\mathcal D)(\psi_g)|\Phi_d\rangle\le\frac1N$. Averaging over sectors, $F^*(1)\le1/N$, and Theorem 1 gives $F^*_E(L)\le\min(1,L/N)$.

*Achievability.* Let $L\le N$. For each sector $c$ fix a base frame $g_c$, so that sector $c$ is $g_c+K$. Partition $K$ into $L$ nonempty parts $B_1,\dots,B_L$ and fix $b_w\in B_w$. The encoder sends $w$ when $G-g_{\sigma(G)}\in B_w$. Given $w$, the decoder measures $\{\Pi_c\}$ (the complementary outcome never occurs) and on outcome $c$ applies $X\mapsto U^\dagger_{g_c+b_w}V_c^\dagger XV_cU_{g_c+b_w}$. If the true frame is $g$, the output is $(I\otimes U^\dagger_{g_c+b_w}U_g)\Phi_d(\cdots)^\dagger$, whose fidelity with $\Phi_d$ is $\lvert\langle\psi_{g_c+b_w}|\psi_g\rangle\rvert^2=\delta_{g,g_c+b_w}$. Given $c$, $G$ is uniform on $g_c+K$, so $P(w\mid c)=\lvert B_w\rvert/N$ and the frame equals $g_c+b_w$ with conditional probability $1/\lvert B_w\rvert$. Hence $F=\sum_w\frac{\lvert B_w\rvert}N\cdot\frac1{\lvert B_w\rvert}=\frac LN$. For $L\ge N$, use singletons and get $F=1$. $\square$

**Proof of Corollary 3.** (i) and (ii) are direct readings of $\min(1,L/N)$. For (iii), $n$ copies of a schedule form a schedule with $nk$ input qudits whose unread state is $\rho^{\otimes n}$, so $I(R:Q)$ and $m_{\rm rec}$ scale by $n$. $\square$

**Proof of Theorem 4.** (a) In $\rho_{RQM}$, $H(RQM)=H(M)+\sum_mP(m)H(\rho^m_{RQ})=H(M)$, and $H(QM)=H(M)+\sum_mP(m)H(\rho^m_Q)=H(M)+\log d$, because a pure state with $R$-marginal $I/d$ has $Q$-entropy $\log d$. With $H(R)=\log d$ this gives $I(R:QM)=2\log d$, and the chain rule gives $I(R:M|Q)=2\log d-I(R:Q)$.

(b) Let $\rho'=\sum_wP(w)|w\rangle\langle w|_W\otimes\sigma^w_{RQB_0}$ be the state after the message, and $\omega_{RR'}$ the decoded state. The receiver's operation is one channel from $QB_0W$ to $R'$, so by data processing $I(R:R')_\omega\le I(R:QB_0W)_{\rho'}=I(R:QB_0)_{\rho'}+I(R:W|QB_0)_{\rho'}$. Summing over $w$ uses $\sum_w\Pi^m_w=I$, so the $RQB_0$ marginal is $\rho_{RQ}\otimes\tau_{B_0}$ and $I(R:QB_0)=I(R:Q)_\rho$. Since $W$ is classical, $I(R:W|QB_0)=H(W|QB_0)-H(W|RQB_0)\le\log L$. So $I(R:R')_\omega\le I(R:Q)_\rho+\log L$.

For the lower bound, note that $\langle\Phi_d|\omega|\Phi_d\rangle=F$, and $T=\frac12\lVert\omega-\Phi_d\rVert_1\le\varepsilon$ [FvdG99]. Also $\omega_R=I/d$, and $\frac12\lVert\omega_{R'}-I/d\rVert_1\le\varepsilon$. Audenaert's bound $\lvert H(\alpha)-H(\beta)\rvert\le T\log(D-1)+h(T)$ for states of dimension $D$ [Aud07, Thm. 1] has a right side that increases in $T$ on $[0,1-1/D]$, and $\varepsilon\le\frac12\le1-1/D$. It gives $H(RR')_\omega\le\varepsilon\log(d^2-1)+h(\varepsilon)$ and $H(R')_\omega\ge\log d-\varepsilon\log(d-1)-h(\varepsilon)$. Hence $I(R:R')_\omega\ge2\log d-3\varepsilon\log d-2h(\varepsilon)$. Combining the two bounds gives (b).

(c) Apply (b) to the $n$-fold process, with dimension $d^n$ and unread state $\rho^{\otimes n}$, divide by $n$, and let $\varepsilon_n\to0$. For Clifford schedules, Theorem 2 with $L=N$ gives $F=1$ with $\log L=m_{\rm rec}\log p$, and (a) identifies this with $I(R:M|Q)$. $\square$

**Proof of Theorem 5.** (a) $\rho^m=(I\otimes T_m)\Phi_{2^n}(I\otimes T_m)^\dagger$ with $T_m=\bigotimes_iT^{m_i}$. These are maximally entangled, so Theorem 4(a) applies. The unread state is $\rho_1^{\otimes n}$ with $\rho_1=\frac12[\Phi_2+(I\otimes T)\Phi_2(I\otimes T)^\dagger]$. The two vectors have overlap $\langle\Phi_2|I\otimes T|\Phi_2\rangle=(1+e^{i\pi/4})/2$, of modulus $\cos(\pi/8)$, so $\rho_1$ has eigenvalues $(1\pm\cos(\pi/8))/2=\cos^2(\pi/16),\sin^2(\pi/16)$. Both marginals are maximally mixed, so $I(R:Q)=n\bigl(2-h(\cos^2\frac\pi{16})\bigr)$. Since $\rho^m_Q=I/2^n$ for every $m$, $M$ is independent of $Q$ and $H(M|Q)=H(M)=n$.

(b) Let a decoder have Kraus operators $K_j$ on $\mathbb C^d$, $d=2^n$. Then $F=2^{-n}d^{-2}\sum_j\sum_m\lvert\operatorname{tr}(K_jT_m)\rvert^2$. Let $v_j$ be the diagonal of $K_j$. Then $\operatorname{tr}(K_jT_m)=\sum_x(v_j)_xe^{i\pi m\cdot x/4}$, so $\sum_m\lvert\operatorname{tr}(K_jT_m)\rvert^2=v_j^\dagger Gv_j$. Here $G_{xy}=\prod_i(1+e^{i\pi(y_i-x_i)/4})$, that is, $G=M_1^{\otimes n}$ with $M_1=\left(\begin{smallmatrix}2&1+e^{i\pi/4}\\1+e^{-i\pi/4}&2\end{smallmatrix}\right)$, and $\lambda_{\max}(M_1)=2+\lvert1+e^{i\pi/4}\rvert=2+2\cos(\pi/8)$. Using $\sum_j\lVert v_j\rVert^2\le\sum_j\operatorname{tr}(K_j^\dagger K_j)=d$,

$$
F\le\frac{(2+2\cos\frac\pi8)^n\,d}{2^n d^2}=\Bigl(\frac{1+\cos\frac\pi8}2\Bigr)^n=\cos^{2n}\frac\pi{16}.
$$

The decoder $(T^{-1/2})^{\otimes n}$, with $T^{1/2}=\mathrm{diag}(1,e^{i\pi/8})$, attains this bound. It is a product, and each pair contributes $\frac12\sum_\pm\lvert\langle\Phi_2|I\otimes T^{\pm1/2}|\Phi_2\rangle\rvert^2=\lvert1+e^{i\pi/8}\rvert^2/4=\cos^2(\pi/16)$. Theorem 1 gives $F^*_E(1)=F^*(1)$.

(c) Fix the encoder's randomness, including any shared randomness. Suppose some message $w$ is sent with positive probability for two records $m\ne m'$, and the decoder $\mathcal D_w$ recovers both exactly. Then $(\mathrm{id}\otimes\mathcal D_w\circ\mathcal U_m)(\Phi)=\Phi$, where $\mathcal U_m=T_m\cdot T_m^\dagger$, so $\mathcal D_w\circ\mathcal U_m=\mathrm{id}$, because a channel is determined by its Choi state. Likewise for $m'$. Hence $\mathcal D_w=\mathcal U_m^{-1}=\mathcal U_{m'}^{-1}$, and $T_m^\dagger T_{m'}=\mathrm{diag}(e^{i\pi(m'-m)\cdot x/4})_x$ is a scalar. That forces $m=m'$. So each message serves at most one of the $2^n$ records, which all have positive probability, and $L\ge2^n$. By compactness of the sets of encoders and decoders, $F^*(L)<1$ for $L<2^n$. For the lower bound, send $j$ record bits, undo $T^{m_i}$ exactly on those pairs, and apply $T^{-1/2}$ on the other $n-j$ pairs. The upper bound is Theorem 1 with (b). (d) follows from (a)–(c) and $2^{-0.233327}=0.850671$. $\square$

## Checks, a worked example and a reproduction recipe

**Golden teleportation at $p=109$.** Let $Q=Q_1Q_2Q_3$ with $Q_1=Q_{\rm in}$ and $k=1$.

1. Prepare $\Phi_p$ on $Q_2Q_3$ with a Fourier gate on $Q_2$ and the sum gate $|a,b\rangle\mapsto|a,a+b\rangle$.
2. Perform a Bell measurement on $Q_1Q_2$: a fixed Clifford rotation followed by $Z$ measurements.
3. Reset $Q_1$ and $Q_2$.

This is a monitored Clifford schedule. By the teleportation identity [BBCJPW93], given the outcomes, the state of $RQ_3$ is $(I\otimes V D(x))|\Phi_p\rangle$, where $V$ is a fixed unitary and $x\in\mathbb F_p^2$ is a bijective function of the two outcomes, so $x$ is uniform. The input is recoverable. The unread state of $RQ_3$ averages $p^2$ orthonormal Bell states, giving $I/p^2$, and $Q_1Q_2$ end in $|00\rangle$. So $I(R:Q)=0$, $m_{\rm rec}=2$ and $N=109^2=11881$. Theorem 2 gives $F^*(L)=\min(1,L/11881)$.

Now consider the golden records $W_g(x)=\bigl(x_1,(C^gx)_1\bigr)$ with $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$, which read the first coordinate of the frame at ticks $0$ and $g$ of the golden clock. Since $C^g=\left(\begin{smallmatrix}F_{2g+1}&F_{2g}\\F_{2g}&F_{2g-1}\end{smallmatrix}\right)$, the record $W_g$ is injective exactly when $109\nmid F_{2g}$. By strong divisibility $\gcd(F_a,F_b)=F_{\gcd(a,b)}$ [Luc78], together with $109\mid F_{27}=196418=2\cdot17\cdot53\cdot109$ and $109\nmid F_1,F_3,F_9$, we have $109\mid F_n$ if and only if $27\mid n$. So:

- If $27\nmid g$, $W_g$ has $11881$ values and gives $F=1$.
- If $27\mid g$, then $C^{27}\equiv-I \pmod{109}$, the second reading is $\pm x_1$, and $W_g$ has $109$ values. The syndrome is constant here, because $Q_1Q_2$ are always reset, so $W_g$ partitions the 11881 frames into 109 bins of 109 frames each. The binning argument in the proof of Theorem 2 gives $F=1/109$, which is the optimum $F^*(109)$.

In both cases the golden readout is an optimal record of its size, and at the blind gaps $g\in27\mathbb Z$ exactly one base-109 symbol is lost.

**Computational checks (reproduction script at the end of the Checks section, under one second).**

- *Sum rule.* For a random channel on $\mathbb C^6$, the sum in Lemma B over the 36 Weyl–Bell states equals $1.000000000000$.
- *Lemma C and Lemma D.* We drew 40 random qubit schedules on one reference qubit and three system qubits, using $H$, $S$, CNOT, $Z$ measurement and reset. In each of the 31 schedules with recoverable input, the distinct conditional states are orthogonal and equiprobable, all syndrome sectors have the same number $N$ of frames, and $2k-I(R:Q)=\log_2N$. These are dense state-vector computations, independent of the stabilizer formalism.
- *$T$ gates.* For $n=1,2,3$:
  - $\lambda_{\max}(M_1)=3.847759065023=2+2\cos(\pi/8)$;
  - $2n-I(R:Q)=0.233327\,n$;
  - the decoder $(T^{-1/2})^{\otimes n}$ gives $0.9619397663$, $0.9253281139$ and $0.8901099096$, equal to $\cos^{2n}(\pi/16)$;
  - the Clifford-law values $2^{-(2n-I)}$ are $0.850671$, $0.723641$ and $0.615581$.
- *Golden record.* $C^{27}\equiv-I \pmod{109}$. Among gaps $g\le120$, the record $W_g$ has 109 values exactly at $g=27,54,81,108$ and $11881$ values at every other gap.

### Reproduction script

Python 3 with numpy. It runs in under one second.

```python
# Checks for "Record length for monitored Clifford circuits". Python 3 + numpy, a few seconds.
import itertools, math
import numpy as np
rng = np.random.default_rng(3)

def entropy(r):
    w = np.linalg.eigvalsh((r + r.conj().T)/2); w = w[w > 1e-12]
    return float(-(w*np.log2(w)).sum())
def ptrace(rho, dims, keep):
    t = rho.reshape(dims + dims)
    for i in sorted(set(range(len(dims))) - set(keep), reverse=True):
        t = np.trace(t, axis1=i, axis2=i + t.ndim//2)
    k = int(np.prod([dims[i] for i in keep])); return t.reshape(k, k)

# 1. Sum rule: for any channel E on C^N, sum over all N^2 Weyl labels b of <Phi|(id x E)(D(b) Phi D(b)^+)|Phi> = 1.
N = 6; om = np.exp(2j*np.pi/N); X = np.roll(np.eye(N), 1, axis=0); Zc = np.diag(om**np.arange(N))
Kraus = [rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N)) for _ in range(4)]
S = sum(K.conj().T @ K for K in Kraus); w_, v_ = np.linalg.eigh(S); Sinv = v_ @ np.diag(w_**-0.5) @ v_.conj().T
Kraus = [K @ Sinv for K in Kraus]                                   # now sum K^+ K = I
tot = sum(sum(abs(np.trace(K @ np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Zc, b)))**2 for K in Kraus)/N**2
          for a in range(N) for b in range(N))
print(f"sum rule, random channel on C^{N}: sum_b F_e = {tot:.12f}")

# 2. Random qubit Clifford schedules (k = 1 reference qubit, n = 3 system qubits): structure behind Theorem 2.
H = np.array([[1, 1], [1, -1]])/np.sqrt(2); Sg = np.diag([1, 1j])
def op1(U, q, n): return np.kron(np.kron(np.eye(2**q), U), np.eye(2**(n - q - 1)))
def cnot(c, t, n):
    M = np.zeros((2**n, 2**n))
    for x in range(2**n):
        b = [(x >> (n - 1 - i)) & 1 for i in range(n)]
        if b[c]: b[t] ^= 1
        M[sum(bit << (n - 1 - i) for i, bit in enumerate(b)), x] = 1
    return M
good = trials = 0
for trial in range(40):
    k, nq = 1, 3; n = k + nq
    psi = np.zeros(2**n, complex); psi[0] = psi[(1 << (n - 1)) | (1 << (n - 2))] = 2**-0.5    # Bell pair R-Q1, rest |0>
    sched = []
    for _ in range(rng.integers(4, 12)):
        r = rng.random()
        if r < 0.45: sched.append(("U", op1(H if rng.random() < .5 else Sg, k + rng.integers(nq), n)))
        elif r < 0.8:
            c, t = rng.choice(np.arange(k, n), 2, replace=False); sched.append(("U", cnot(c, t, n)))
        else: sched.append(("M", k + 1 + rng.integers(nq - 1)))       # Z measurement, then reset to |0>
    branches = {(): psi}
    for kind, arg in sched:
        new = {}
        for rec, v in branches.items():
            if kind == "U": new[rec] = arg @ v; continue
            for m in (0, 1):
                u = op1(np.diag([1 - m, m]), arg, n) @ v
                if np.linalg.norm(u) > 1e-12:
                    new[rec + (m,)] = op1(np.array([[0, 1], [1, 0]]), arg, n) @ u if m else u
        branches = new
    dims = [2]*n; R, Q = [0], list(range(1, n))
    cond = [(np.linalg.norm(v)**2, v/np.linalg.norm(v)) for v in branches.values()]
    if not all(abs(entropy(ptrace(np.outer(v, v.conj()), dims, R)) - k) < 1e-9 for _, v in cond):
        continue                                                         # input not exactly recoverable: skip
    trials += 1
    rho = sum(p*np.outer(v, v.conj()) for p, v in cond)
    m_rec = 2*k - (entropy(ptrace(rho, dims, R)) + entropy(ptrace(rho, dims, Q)) - entropy(rho))
    reps, probs = [], []
    for p, v in cond:                                                    # distinct conditional rays and their weights
        i = next((i for i, u in enumerate(reps) if abs(abs(np.vdot(u, v)) - 1) < 1e-9), None)
        if i is None: reps.append(v); probs.append(p)
        else: probs[i] += p
    orth = all(abs(np.vdot(reps[i], reps[j])) < 1e-9 for i in range(len(reps)) for j in range(i))
    marg = [ptrace(np.outer(v, v.conj()), dims, Q) for v in reps]
    sectors = []
    for i, mq in enumerate(marg):
        s = next((s for s in sectors if np.abs(marg[s[0]] - mq).max() < 1e-9), None)
        (s.append(i) if s else sectors.append([i]))
    sizes = {len(s) for s in sectors}
    good += orth and max(probs) - min(probs) < 1e-9 and len(sizes) == 1 and abs(m_rec - math.log2(sizes.pop())) < 1e-9
print(f"random Clifford schedules with exactly recoverable input: {good} of {trials} have orthogonal, uniform"
      " conditional states, equal sector sizes N, and m_record = log2 N")

# 3. T-gate counterexample: record bit per Bell pair says whether T = diag(1, e^{i pi/4}) hit that pair.
h = lambda x: -x*math.log2(x) - (1 - x)*math.log2(1 - x)
c2 = math.cos(math.pi/16)**2
M1 = np.array([[2, 1 + np.exp(1j*np.pi/4)], [1 + np.exp(-1j*np.pi/4), 2]])
print(f"lambda_max(M1) = {np.linalg.eigvalsh(M1).max():.12f} ; 2 + 2 cos(pi/8) = {2 + 2*math.cos(math.pi/8):.12f}")
for npairs in (1, 2, 3):
    d = 2**npairs; xs = np.array(list(itertools.product((0, 1), repeat=npairs)))
    vecs = []
    for m in itertools.product((0, 1), repeat=npairs):
        v = np.zeros(d*d, complex); v[np.arange(d)*d + np.arange(d)] = np.exp(1j*np.pi/4*(xs @ np.array(m)))/np.sqrt(d)
        vecs.append(v)
    rho = sum(np.outer(v, v.conj()) for v in vecs)/len(vecs)
    I_RQ = entropy(ptrace(rho, [d, d], [0])) + entropy(ptrace(rho, [d, d], [1])) - entropy(rho)
    dec = np.kron(np.eye(d), np.diag(np.exp(-1j*np.pi/8*xs.sum(1))))   # T^{-1/2} on every pair
    phi = np.eye(d).reshape(-1)/np.sqrt(d)
    F1 = sum(abs(np.vdot(phi, dec @ v))**2 for v in vecs)/len(vecs)
    print(f"n = {npairs}: 2n - I(R:Q) = {2*npairs - I_RQ:.6f} bits (n h(cos^2 pi/16) = {npairs*h(c2):.6f});"
          f" F*(1) = {F1:.10f} = cos^(2n)(pi/16) = {c2**npairs:.10f}; Clifford-law value 2^-(2n-I) = {2**-(2*npairs - I_RQ):.6f}")

# 4. Golden teleportation record at p = 109: W_g = (x1, (C^g x)_1) is injective iff 109 does not divide F_2g iff 27 does not divide g.
p = 109
def cpow(g):                                                         # C^g mod p, C = [[2, 1], [1, 1]]
    R, B = [[1, 0], [0, 1]], [[2, 1], [1, 1]]
    while g:
        if g & 1: R = [[(R[0][0]*B[0][0] + R[0][1]*B[1][0]) % p, (R[0][0]*B[0][1] + R[0][1]*B[1][1]) % p],
                       [(R[1][0]*B[0][0] + R[1][1]*B[1][0]) % p, (R[1][0]*B[0][1] + R[1][1]*B[1][1]) % p]]
        B = [[(B[0][0]*B[0][0] + B[0][1]*B[1][0]) % p, (B[0][0]*B[0][1] + B[0][1]*B[1][1]) % p],
             [(B[1][0]*B[0][0] + B[1][1]*B[1][0]) % p, (B[1][0]*B[0][1] + B[1][1]*B[1][1]) % p]]
        g >>= 1
    return R
sizes = {}
for g in range(1, 121):
    a, b = cpow(g)[0]                                                # first row (F_{2g+1}, F_{2g}) mod p
    sizes[g] = len({(x1, (a*x1 + b*x2) % p) for x1 in range(p) for x2 in range(p)})
print("C^27 mod 109 =", cpow(27), "; gaps g <= 120 whose record has 109 values:", [g for g in sizes if sizes[g] == p],
      "; every other gap:", sorted(set(v for v in sizes.values() if v != p)), "values")
```

## Scope and remarks

**What is proved.** Theorems 1–5 and Corollary 3 are proved in full above. The only results used from the literature are Audenaert's continuity bound, the Fuchs–van de Graaf inequality, strong divisibility of Fibonacci numbers, and standard entropy inequalities. The computations in the reproduction script are checks, not steps of the proofs.

**Scope.** Theorem 2 assumes a prime field, Weyl measurements, Pauli-only feed-forward, and a recoverable input. If the input is not recoverable, Lemma D(a) fails and no record suffices for fidelity 1. Clifford gates chosen adaptively from outcomes, noise, and composite dimensions are not treated. For non-stabilizer processes, Theorem 4 gives only a lower bound on the rate. The optimal asymptotic rate between $I(R:M|Q)$ and $H(M|Q)$ is not determined here, with or without entanglement. In the $T$-gate example this is the range from $0.2333\,n$ to $n$ bits. We also do not settle whether shared entanglement can lower the zero-error message count in Theorem 5(c).

**Strong converse.** For Clifford schedules, Corollary 3(iii) is a strong converse. For general processes, Theorem 1 combined with the identity $F^*(1)=2^{-H_{\min}(R|Q)}/d$ of König, Renner and Schaffner [KRS09, Thm. 2] gives $F\le L\,2^{-H_{\min}(R|Q)}/d$. A strong converse at the rate $2\log d-I(R:Q)$ would plausibly follow by smoothing this bound and applying the quantum asymptotic equipartition property [TCR09]. We have not carried this out, and we make no claim about it. In the Clifford case the min-entropy and the von Neumann entropy coincide: $H_{\min}(R|Q)=H(R|Q)=\log N-\log d$, by Lemma D and Theorem 2.

**Comparison with state redistribution.** Suppose the receiver had to obtain the record register itself, coherently with all its copies. Model the decohered record by the pure state $\sum_m\sqrt{P(m)}\,|m\rangle_A|m\rangle_C|m\rangle_E\,|\psi_m\rangle_{RQ}$. The sender holds $A$ and $C$, the environment holds $E$, and $RE$ is the reference. Moving $C$ to the receiver, who holds $Q$, is state redistribution. Devetak and Yard showed that with free entanglement its optimal quantum communication rate is $\frac12I(C;RE|Q)$ [DY08]. Here $H(C|QRE)=H(A)-H(AC)=0$, so $\frac12I(C;RE|Q)=\frac12H(M|Q)$ qubits. By teleportation this is $H(M|Q)$ classical bits, which is also the rate for compressing $M$ with quantum side information $Q$ [DW03]. Our task asks only for the reference's purifier, and its lower bound $I(R:M|Q)=H(M|Q)-H(M|RQ)$ is strictly smaller whenever the record is not a function of the conditional state. For Clifford schedules, replacing $M$ by the sufficient statistic $G$ of Lemma C closes the gap: $H(G|Q)=I(R:G|Q)=\log N$.

**Relation to the literature.** Correcting a channel with classical information from its environment was introduced by Gregoratti and Werner [GW03]. It has been studied for capacities [HK05, Win07] and in terms of information–disturbance trade-offs [Bus07]. In those works the full outcome of the environment measurement is available to the receiver. Theorem 1 restricted to unassisted protocols is equivalent, via [KRS09], to a bound $H_{\min}(R|QW)\ge H_{\min}(R|Q)-\log L$ for a classical $W$ with $L$ values, which is a familiar type of chain rule for min-entropy. We give a direct proof because we also allow entanglement. We did not find in the literature the exact law $F^*(L)=\min(1,L/p^{m_{\rm rec}})$ for monitored Clifford circuits, the identification of the record length with $2k-I(R:Q)/\log_2p$, or the $T$-gate separation. We make no stronger novelty claim.

## References

- [Aud07] K. M. R. Audenaert, "A sharp continuity estimate for the von Neumann entropy," J. Phys. A 40, 8127 (2007). arXiv:quant-ph/0610146.
- [BBCJPW93] C. H. Bennett, G. Brassard, C. Crépeau, R. Jozsa, A. Peres, W. K. Wootters, "Teleporting an unknown quantum state via dual classical and Einstein–Podolsky–Rosen channels," Phys. Rev. Lett. 70, 1895 (1993). doi:10.1103/PhysRevLett.70.1895.
- [Bus07] F. Buscemi, "Channel correction via quantum erasure," Phys. Rev. Lett. 99, 180501 (2007). arXiv:quant-ph/0611111.
- [DW03] I. Devetak, A. Winter, "Classical data compression with quantum side information," Phys. Rev. A 68, 042301 (2003). arXiv:quant-ph/0209029.
- [DY08] I. Devetak, J. Yard, "Exact cost of redistributing multipartite quantum states," Phys. Rev. Lett. 100, 230501 (2008). arXiv:quant-ph/0612050.
- [FvdG99] C. A. Fuchs, J. van de Graaf, "Cryptographic distinguishability measures for quantum-mechanical states," IEEE Trans. Inf. Theory 45, 1216 (1999). arXiv:quant-ph/9712042.
- [Got99] D. Gottesman, "Fault-tolerant quantum computation with higher-dimensional systems," Chaos Solitons Fractals 10, 1749 (1999). arXiv:quant-ph/9802007.
- [GW03] M. Gregoratti, R. F. Werner, "Quantum lost and found," J. Mod. Opt. 50, 915 (2003). arXiv:quant-ph/0209025.
- [HK05] P. Hayden, C. King, "Correcting quantum channels by measuring the environment," Quantum Inf. Comput. 5, 156 (2005). arXiv:quant-ph/0409026.
- [KRS09] R. König, R. Renner, C. Schaffner, "The operational meaning of min- and max-entropy," IEEE Trans. Inf. Theory 55, 4337 (2009). arXiv:0807.1338.
- [Luc78] É. Lucas, "Théorie des fonctions numériques simplement périodiques," Amer. J. Math. 1, 184–240 and 289–321 (1878).
- [NC00] M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press (2000), Chapter 11.
- [TCR09] M. Tomamichel, R. Colbeck, R. Renner, "A fully quantum asymptotic equipartition property," IEEE Trans. Inf. Theory 55, 5840 (2009). arXiv:0811.1221.
- [Win07] A. Winter, "On environment-assisted capacities of quantum channels," Markov Process. Relat. Fields 13, 297 (2007). arXiv:quant-ph/0507045.
