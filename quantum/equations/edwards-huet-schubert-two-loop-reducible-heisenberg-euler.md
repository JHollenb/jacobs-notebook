# Edwards, Huet and Schubert (arXiv:1807.10697), Eq. (1) and Tables 1–2: the one-particle-reducible two-loop coefficients need the factor 1/2

## Abstract

Edwards, Huet and Schubert (EHS) computed the one-particle-reducible (1PR) contribution to the low-energy two-loop $N$-photon amplitudes of spinor and scalar QED. Their input is the constant-field formula $\mathcal L^{(2)\,1\mathrm{PR}}=\frac{\partial\mathcal L^{(1)}}{\partial F^{\mu\nu}}\frac{\partial\mathcal L^{(1)}}{\partial F_{\mu\nu}}$ (their Eq. (1)), which they attribute to Gies and Karbstein (GK). GK found that this term is nonzero, contrary to earlier belief. In the fourth arXiv version of their paper they restored a factor $\tfrac12$, which they state was missing in their earlier versions and in the published one. The reducible columns of EHS Tables 1 and 2 are exactly the formula without the $\tfrac12$, so every reducible entry is twice the correct value, and every total that contains one is shifted. One might ask whether the factor is a matter of how the constant-field limit is taken. It is not, for these entries. The constant-field limit of the 1PR term does depend on the direction from which the photon momentum goes to zero; we state and prove this as a theorem. But the tabulated coefficients are on-shell low-energy amplitudes with an even number of photons of each helicity. For those amplitudes we prove that the tree exchange equals the multilinear expansion of $\tfrac12\,\partial\mathcal L^{(1)}\cdot\partial\mathcal L^{(1)}$ exactly, channel by channel, with no limit taken. We give the corrected reducible and total entries and extend the reducible coefficients through order $F^{16}$. As a representative number, the two-loop correction to the coefficient of $\mathcal G^4=(\mathbf E\cdot\mathbf B)^4$ becomes $\frac{116689}{15960}\frac{\alpha}{\pi}\approx+1.6983\%$ of the one-loop value. The tables as printed imply $+1.6612\%$. The halved formula reproduces all sixteen scalar-QED coefficients tabulated by Gupta and Thalapillil. We also summarize, as context, the discussion of this coefficient by Evans and Rafelski.

## 1. The published equation

### 1.1 Edwards, Huet and Schubert

**Source.** J. P. Edwards, A. Huet and C. Schubert, *On the low-energy limit of the QED N-photon amplitudes: part 2*, arXiv:1807.10697v1 (the only arXiv version), published as Nucl. Phys. B 935 (2018) 198, DOI [10.1016/j.nuclphysb.2018.07.026](https://doi.org/10.1016/j.nuclphysb.2018.07.026). The equation numbers are the same in the arXiv version and in the publisher's proof of the journal article.

The text introducing Eq. (1) reads: "Gies and Karbstein [41] recently showed that this diagram actually gives a finite contribution, if one takes into account the divergence of the connecting photon propagator in the zero-momentum limit. A careful analysis of that limit led them to the following simple covariant formula that expresses this contribution to the two-loop Lagrangian in terms of derivatives of the one-loop Lagrangian:"

$$\mathcal L^{(2)\,1\mathrm{PR}}=\frac{\partial\mathcal L^{(1)}}{\partial F^{\mu\nu}}\,\frac{\partial\mathcal L^{(1)}}{\partial F_{\mu\nu}}.\qquad\text{(1)}$$

EHS write the two-loop low-energy amplitudes with $K$ photons of positive and $L=N-K$ of negative helicity as

$$\Gamma^{(2)(EH)}_{\mathrm{spin}}=-\frac{\alpha\pi m^4}{8\pi^2}\Big(\frac{2e}{m^2}\Big)^N c^{(2)}_{\mathrm{spin}}\Big(\frac K2,\frac L2\Big)\chi^+_K\chi^-_L,\qquad \Gamma^{(2)(EH)}_{\mathrm{scal}}=\frac{\alpha\pi m^4}{16\pi^2}\Big(\frac{2e}{m^2}\Big)^N c^{(2)}_{\mathrm{scal}}\Big(\frac K2,\frac L2\Big)\chi^+_K\chi^-_L\qquad\text{(18), (19)}$$

where $\chi^\pm$ are spinor-helicity structures. They obtain the reducible part of $c^{(2)}$ from (1) through

$$\tilde c^{(2,\mathrm{red})}_{\mathrm{spin}}\Big(\frac K2,\frac L2\Big)=\frac{1}{2\pi^2}\sum_{N_1=4}^{K+L-2}\ \sum_{k_1=\max(N_1-L,0)}^{\min(N_1,K+2)}c^{(1)}_{\mathrm{spin}}\Big(\frac{k_1}{2},\frac{N_1-k_1}{2}\Big)\,c^{(1)}_{\mathrm{spin}}\Big(\frac{K+2-k_1}{2},\frac{L-N_1+k_1}{2}\Big)\,k_1(K+2-k_1),\qquad\text{(34)}$$

$$c^{(2,\mathrm{red})}\Big(\frac K2,\frac L2\Big)=\tilde c^{(2,\mathrm{red})}\Big(\frac K2,\frac L2\Big)+\tilde c^{(2,\mathrm{red})}\Big(\frac L2,\frac K2\Big),\qquad\text{(35)}$$

with the global prefactor $\frac{1}{2\pi^2}$ replaced by $-\frac{1}{4\pi^2}$ for scalar QED. Here $c^{(1)}$ are the one-loop coefficients of their Eqs. (14)–(15). Tables 1 (spinor) and 2 (scalar) list $c^{(2,\mathrm{irr})}$, $c^{(2,\mathrm{red})}$ and the total $c^{(2)}$ through order $F^{10}$. The reducible entries, in units of $1/\pi^2$, are:

| $(K/2,L/2)$ | (5,0) | (4,1) | (3,2) | (4,0) | (3,1) | (2,2) | (3,0) | (2,1) |
|---|---|---|---|---|---|---|---|---|
| Table 1, spinor | $\frac{467}{4233600}$ | $-\frac{12241}{38102400}$ | $\frac{14837}{2721600}$ | $\frac{1}{10080}$ | $\frac{1}{22680}$ | $\frac{703}{226800}$ | $\frac{1}{7200}$ | $\frac{11}{12960}$ |
| Table 2, scalar | $-\frac{467}{8467200}$ | $-\frac{449}{762048}$ | $-\frac{4507}{2721600}$ | $-\frac{1}{20160}$ | $-\frac{1}{2835}$ | $-\frac{143}{226800}$ | $-\frac{1}{14400}$ | $-\frac{1}{3240}$ |

The $(2,0)$ and $(1,1)$ reducible entries are $0$.

### 1.2 The Gies–Karbstein formula and its correction

**Source.** H. Gies and F. Karbstein, *An addendum to the Heisenberg–Euler effective action beyond one loop*, arXiv:1612.07251, published as JHEP 03 (2017) 108. Equation numbers below are those of the arXiv versions.

- In arXiv versions v1–v3, Eq. (32) reads $\mathcal L^{2\text{-loop}}_{\mathrm{HE}}\big|_{1\mathrm{PR}}=\frac{\partial\mathcal L^{1\text{-loop}}_{\mathrm{HE}}}{\partial F^{\mu\nu}}\frac{\partial\mathcal L^{1\text{-loop}}_{\mathrm{HE}}}{\partial F_{\mu\nu}}=\mathcal F\big[(\partial_{\mathcal F}\mathcal L)^2-(\partial_{\mathcal G}\mathcal L)^2\big]+2\mathcal G\,\partial_{\mathcal F}\mathcal L\,\partial_{\mathcal G}\mathcal L$. Eq. (47) reads $\Gamma^{2\text{-loop}}_{\mathrm{HE}}\big|_{1\mathrm{PR}}=\int_pj^\mu(p)D_{\mu\nu}(p)j^\nu(-p)$.
- Version 4 was posted in December 2020, after EHS's paper (July 2018). The v4 comment reads: "Eqs. (32), (35), (39), (47), (48), (50) and (B7) corrected by a factor of 1/2 missing in the previous and the published versions". In v4 and v5, Eq. (47) reads $\Gamma^{2\text{-loop}}_{\mathrm{HE}}\big|_{1\mathrm{PR}}=\frac12\int_pj^\mu(p)D_{\mu\nu}(p)j^\nu(-p)$, and Eq. (32) reads

$$\mathcal L^{2\text{-loop}}_{\mathrm{HE}}\big|_{1\mathrm{PR}}=\frac12\frac{\partial\mathcal L^{1\text{-loop}}_{\mathrm{HE}}}{\partial F^{\mu\nu}}\frac{\partial\mathcal L^{1\text{-loop}}_{\mathrm{HE}}}{\partial F_{\mu\nu}}=\frac12\mathcal F\Big[\Big(\frac{\partial\mathcal L}{\partial\mathcal F}\Big)^2-\Big(\frac{\partial\mathcal L}{\partial\mathcal G}\Big)^2\Big]+\mathcal G\,\frac{\partial\mathcal L}{\partial\mathcal F}\frac{\partial\mathcal L}{\partial\mathcal G}.$$

  The weak-field result Eq. (35) changes its prefactor from $\frac{1}{90}$ to $\frac{1}{180}$. The v5 comment is "typos removed".

EHS's Eq. (1) is GK's Eq. (32) in the form of v1–v3 and of the published article. Edwards and Schubert (arXiv:1704.00482, Sect. 2) independently obtained the same un-halved expression. They constructed the reducible diagram by joining two copies of the one-photon amplitude with a Feynman-gauge propagator, without a factor $\tfrac12$.

### 1.3 Notation

- Heaviside–Lorentz units, $\hbar=c=1$, $\alpha=e^2/4\pi$; coefficient tables use $m=1$.
- Metric $g=\mathrm{diag}(-1,1,1,1)$, $\epsilon^{0123}=+1$, $F^{i0}=E^i$, $F^{ij}=\epsilon^{ijk}B^k$, $\tilde F^{\mu\nu}=\frac12\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}$. Then $\tilde{\tilde F}=-F$.
- Invariants $\mathcal F=\frac14F_{\mu\nu}F^{\mu\nu}=\frac12(\mathbf B^2-\mathbf E^2)$ and $\mathcal G=\frac14F_{\mu\nu}\tilde F^{\mu\nu}=\mathbf E\cdot\mathbf B$. The sign of $\mathcal G$ plays no role, because the one-loop Lagrangians are even in $\mathcal G$.
- $\mathcal L^{(1)}(\mathcal F,\mathcal G)$ is the renormalized one-loop Euler–Heisenberg (spinor) or Weisskopf (scalar) Lagrangian, with $\mathcal L_{\mathcal F}=\partial\mathcal L^{(1)}/\partial\mathcal F$ and $\mathcal L_{\mathcal G}=\partial\mathcal L^{(1)}/\partial\mathcal G$.
- $H^{\mu\nu}=\partial\mathcal L^{(1)}/\partial F_{\mu\nu}$, with all sixteen components $F_{\mu\nu}$ treated as independent. $H\cdot H=H_{\mu\nu}H^{\mu\nu}$ and $(HH)_{\mu\nu}=H_{\mu\alpha}H_\nu{}^\alpha$.
- A real antisymmetric tensor is self-dual (SD) if $\tilde X=iX$ and anti-self-dual (ASD) if $\tilde X=-iX$; $X^\pm=\frac12(X\mp i\tilde X)$ are the SD and ASD parts.
- $\int_p=\int d^4p/(2\pi)^4$, $\tilde f(p)=\int d^4x\,e^{-ip\cdot x}f(x)$.

## 2. The issue

1. **The printed entries are the un-halved formula.** EHS's Eqs. (34)–(35) reproduce all ten reducible entries of each table. Independently, expanding $H\cdot H$ of the one-loop Lagrangians and projecting onto EHS's variables reproduces the same twenty entries exactly (Section 4.5). Every reducible entry is therefore linear in Eq. (1), without the $\tfrac12$.
2. **The formula they used was corrected at its source.** GK's v4 restores the factor $\tfrac12$ in the exchange, Eq. (47), and in all its consequences, including Eq. (32).
3. **The factor is not a choice of limit for these entries.** The constant-field limit of the 1PR term depends on the direction of the vanishing photon momentum (Theorem 2 below). Some families of backgrounds give the un-halved value, so one could ask whether Eq. (1) is a legitimate alternative prescription. For EHS's tables it is not. Their coefficients are on-shell low-energy amplitudes, and all of them have an even number of photons of each helicity, because the indices $(K/2,L/2)$ are integers. For such amplitudes the reducible exchange equals the multilinear expansion of $\tfrac12H\cdot H$ exactly, channel by channel (Theorem 1). No constant-field limit enters.

Hence every reducible entry of Tables 1 and 2 is twice the correct value, and every total containing a nonzero reducible entry is shifted.

## 3. Corrected form

### 3.1 The formula

$$\mathcal L^{(2)}_{1\mathrm{PR}}=\frac12\,\frac{\partial\mathcal L^{(1)}}{\partial F^{\mu\nu}}\frac{\partial\mathcal L^{(1)}}{\partial F_{\mu\nu}}=\frac12H\cdot H=\frac12\mathcal F\big(\mathcal L_{\mathcal F}^2-\mathcal L_{\mathcal G}^2\big)+\mathcal G\,\mathcal L_{\mathcal F}\mathcal L_{\mathcal G}.$$

In EHS's Eq. (34) the prefactor $\frac{1}{2\pi^2}$ becomes $\frac{1}{4\pi^2}$, and for scalar QED $-\frac{1}{4\pi^2}$ becomes $-\frac{1}{8\pi^2}$. Their closed forms for the all-plus reducible coefficients $c^{(2,\mathrm{red})}(n,0)$ at the end of their Section 3 are halved in the same way. The spinor-to-scalar ratio $-2$ of the all-plus reducible coefficients is unchanged.

### 3.2 Corrected Tables 1 and 2

Entries are $\pi^2$ times the coefficient, with $m=1$. The irreducible columns are unchanged. Entries with $K<L$ follow by symmetry. The $(2,0)$ and $(1,1)$ rows have no reducible part and are unchanged.

**Spinor QED (corrects Table 1).**

| $(K/2,L/2)$ | $c^{(2,\mathrm{red})}$ printed | $c^{(2,\mathrm{red})}$ corrected | $c^{(2)}$ printed | $c^{(2)}$ corrected | change of total |
|---|---|---|---|---|---|
| (5,0) | 467/4233600 | 467/8467200 | 4219/529200 | 67037/8467200 | −0.69% |
| (4,1) | −12241/38102400 | −12241/76204800 | −12193/2381400 | −75587/15240960 | −3.14% |
| (3,2) | 14837/2721600 | 14837/5443200 | −786509/2041200 | −6336583/16329600 | +0.71% |
| (4,0) | 1/10080 | 1/20160 | 323/57600 | 249/44800 | −0.88% |
| (3,1) | 1/22680 | 1/45360 | −151099/6350400 | −50413/2116800 | +0.09% |
| (2,2) | 703/226800 | 703/453600 | −1659967/12700800 | −1679651/12700800 | +1.19% |
| (3,0) | 1/7200 | 1/14400 | 107/14400 | 53/7200 | −0.93% |
| (2,1) | 11/12960 | 11/25920 | −5711/129600 | −961/21600 | +0.96% |

**Scalar QED (corrects Table 2).**

| $(K/2,L/2)$ | $c^{(2,\mathrm{red})}$ printed | $c^{(2,\mathrm{red})}$ corrected | $c^{(2)}$ printed | $c^{(2)}$ corrected | change of total |
|---|---|---|---|---|---|
| (5,0) | −467/8467200 | −467/16934400 | 7961/1058400 | 127843/16934400 | +0.37% |
| (4,1) | −449/762048 | −449/1524096 | 7296889/76204800 | 7319339/76204800 | +0.31% |
| (3,2) | −4507/2721600 | −4507/5443200 | 4793417/16329600 | 2403469/8164800 | +0.28% |
| (4,0) | −1/20160 | −1/40320 | 4181/806400 | 4201/806400 | +0.48% |
| (3,1) | −1/2835 | −1/5670 | 271379/6350400 | 90833/2116800 | +0.41% |
| (2,2) | −143/226800 | −143/453600 | 2039147/25401600 | 136477/1693440 | +0.39% |
| (3,0) | −1/14400 | −1/28800 | 193/28800 | 97/14400 | +0.52% |
| (2,1) | −1/3240 | −1/6480 | 8483/259200 | 947/28800 | +0.47% |

### 3.3 Reducible coefficients beyond the published tables

The tables stop at $F^{10}$. The corrected reducible coefficients continue as follows, again as $\pi^2$ times the coefficient. Irreducible two-loop coefficients at these orders are not available to us, so no totals are given.

| order | spinor $c^{(2,\mathrm{red})}(K/2,L/2)$ | scalar $c^{(2,\mathrm{red})}(K/2,L/2)$ |
|---|---|---|
| $F^{12}$ | (6,0): 127/1330560; (5,1): −16483/41912640; (4,2): 696793/139708800; (3,3): 1931527/104781600 | (6,0): −127/2661120; (5,1): −15377/20956320; (4,2): −421913/139708800; (3,3): −493697/104781600 |
| $F^{14}$ | (7,0): 640417/2594592000; (6,1): −27042703/32691859200; (5,2): 1472402599/163459296000; (4,3): 17839372933/163459296000 | (7,0): −640417/5189184000; (6,1): −21532171/8172964800; (5,2): −224866207/14859936000; (4,3): −507228079/14859936000 |
| $F^{16}$ | (8,0): 184007/201801600; (7,1): −269303/378378000; (6,2): 67605341/20432412000; (5,3): 7010674709/10216206000; (4,4): 7163419121/4540536000 | (8,0): −184007/403603200; (7,1): −4396289/336336000; (6,2): −1031222393/10216206000; (5,3): −25577065757/81729648000; (4,4): −2044607221/4540536000 |

### 3.4 A representative number: the $\mathcal G^4$ coefficient

At $\mathcal F=0$ the one-loop spinor Lagrangian contains $\frac{19}{945\pi^2}\frac{e^8}{m^{12}}\mathcal G^4$. Relative to this, the two-loop shifts in units of $\alpha/\pi$ are:

| contribution | two-loop/one-loop | with $\alpha=1/137.035999084$ |
|---|---|---|
| irreducible (EHS Table 1 irreducible column) | $\frac{119237}{15960}$ | $+1.7354\%$ |
| reducible, as printed | $-\frac{91}{285}$ | $-0.0742\%$ |
| reducible, corrected | $-\frac{91}{570}$ | $-0.0371\%$ |
| total, as printed | $\frac{38047}{5320}$ | $+1.6612\%$ |
| **total, corrected** | $\frac{116689}{15960}$ | $+1.6983\%$ |

## 4. Derivation

### 4.1 The derivative of the one-loop Lagrangian

With all sixteen $F_{\mu\nu}$ independent, $\partial\mathcal F/\partial F_{\mu\nu}=\frac12F^{\mu\nu}$ and $\partial\mathcal G/\partial F_{\mu\nu}=\frac12\tilde F^{\mu\nu}$. Hence

$$H^{\mu\nu}=\tfrac12\big(\mathcal L_{\mathcal F}F^{\mu\nu}+\mathcal L_{\mathcal G}\tilde F^{\mu\nu}\big).$$

Using $F\cdot F=4\mathcal F$, $F\cdot\tilde F=4\mathcal G$ and $\tilde F\cdot\tilde F=-4\mathcal F$, this gives $H\cdot H=\mathcal F(\mathcal L_{\mathcal F}^2-\mathcal L_{\mathcal G}^2)+2\mathcal G\mathcal L_{\mathcal F}\mathcal L_{\mathcal G}$. So the second line of GK v4/v5 Eq. (32) is $\frac12H\cdot H$, and EHS's Eq. (1) is $H\cdot H$. The second line, written in $\mathcal F$ and $\mathcal G$, is free of any ambiguity in how derivatives with respect to an antisymmetric tensor are normalized.

### 4.2 The reducible term is a tree exchange with symmetry factor $\tfrac12$

Let $\Gamma^{(1)}[A]$ be the one-loop effective action. For slowly varying fields it is $\int d^4x\,\mathcal L^{(1)}(F(x))$ plus derivative corrections suppressed by $\partial^2/m^2$; this is the locally constant field approximation (LCFA). The induced current is

$$j^\nu=\frac{\delta\Gamma^{(1)}}{\delta A_\nu}=-2\,\partial_\mu H^{\mu\nu},$$

because $\delta\Gamma^{(1)}=\int H^{\mu\nu}\delta F_{\mu\nu}=2\int H^{\mu\nu}\partial_\mu\delta A_\nu$. Antisymmetry of $H$ gives $\partial_\nu j^\nu=0$ identically.

The 1PR two-loop term joins two such currents by one photon propagator. In Euclidean signature, with the Feynman-gauge action $\frac12\int a_\mu(-\partial^2)a_\mu$ for the fluctuation $a$ and the linear coupling $\int J_\mu a_\mu$, the Gaussian integral gives

$$\int\mathcal Da\,e^{-\frac12\int a(-\partial^2)a-\int J\cdot a}\propto e^{+\frac12\int J\,G\,J}\quad\Longrightarrow\quad\Delta\Gamma_E=-\frac12\int J_\mu\,G\,J_\mu,\qquad\tilde G(p)=\frac1{p^2}.$$

The $\tfrac12$ is the symmetry factor of the diagram in which two identical one-loop tadpoles are joined by one line. The Minkowski form is GK v4/v5 Eq. (47), $\Gamma_{1\mathrm{PR}}=\frac12\int_p\tilde j^\mu(p)D_{\mu\nu}(p)\tilde j^\nu(-p)$ with $D_{\mu\nu}=g_{\mu\nu}/(p^2-i\epsilon)$. Inserting $\tilde j^\nu(p)=-2ip_\mu\tilde H^{\mu\nu}(p)$,

$$\Gamma_{1\mathrm{PR}}=2\int_p\frac{p_\mu p_\nu}{p^2-i\epsilon}\,\tilde H^{\mu\alpha}(p)\,\tilde H^{\nu}{}_{\alpha}(-p).\qquad\text{(D1)}$$

Gauge terms in the propagator, proportional to $p_\mu$ or $p_\nu$, drop out because $p_\nu\tilde j^\nu(p)=0$.

### 4.3 Leading low-energy amplitudes: the even-helicity identity

Take $N$ on-shell photons with incoming momenta $k_i$ ($k_i^2=0$, $\sum_ik_i=0$) and field strengths $F_i$, as plane waves $F_ie^{ik_i\cdot x}$. A photon of definite helicity has a field strength of definite duality. Up to the sign convention for $\tilde F$, positive helicity corresponds to SD in the all-incoming convention. Let $K$ be the number of SD photons. At leading low-energy order, $O(k^N)$, each one-loop vertex is the multilinear expansion of $\mathcal L^{(1)}$. Write $H_S$ for the coefficient of $\prod_{i\in S}t_i$ in $H\big(\sum_it_iF_i\big)$, and $q_S=\sum_{i\in S}k_i$. Inserting $F=\sum_it_iF_ie^{ik_i\cdot x}$ into (D1), the multilinear part pairs each subset $S$ with its complement $S^c$, and each unordered split occurs twice ($p=q_S$ and $p=q_{S^c}$). Stripping the common factor $(2\pi)^4\delta^4(\sum k_i)$:

$$A^{\mathrm{red}}_N=4\sum_{\{S,S^c\}}\frac{q_\mu\,H_S^{\mu\alpha}\,H_{S^c}{}^{\nu}{}_{\alpha}\,q_\nu}{q^2},\qquad q=q_S.$$

A local term $\kappa\int H\cdot H$ contributes $2\kappa\sum_{\{S,S^c\}}H_S\cdot H_{S^c}$. So $\frac12H\cdot H$ gives $A^{\mathrm{iso}}_N=\sum_{\{S,S^c\}}H_S\cdot H_{S^c}$, and the un-halved $H\cdot H$ gives $2A^{\mathrm{iso}}_N$.

**Lemma 1 (duality rule).** $H_S$ is SD if $S$ contains an odd number of SD photons and ASD if it contains an even number.

*Proof.* With $F^\pm=\frac12(F\mp i\tilde F)$, one has $F^+\cdot F^-=0$, $\mathcal F-i\mathcal G=\frac12F^+\cdot F^+$ and $\mathcal F+i\mathcal G=\frac12F^-\cdot F^-$. So $\mathcal L^{(1)}$ is a function of $X_\pm=F^\pm\cdot F^\pm$, and $H=2\mathcal L_{X_+}F^++2\mathcal L_{X_-}F^-$. At $F=\sum t_iF_i$, $F^+$ is the sum over SD photons and $F^-$ the sum over ASD photons, so $X_+$ is quadratic in SD photons and $X_-$ in ASD photons. Each multilinear monomial of $\mathcal L_{X_\pm}$ therefore contains an even number of SD and an even number of ASD photons. The $F^+$ term contributes to $H_S$ only when $S$ contains an odd number of SD photons, the $F^-$ term only when it contains an even number. Exactly one survives for a given $S$. $\square$

**Lemma 2 (products of dual tensors).** Let $X,Y$ be antisymmetric. If both are SD or both are ASD, then $X_{\mu\alpha}Y_\nu{}^\alpha+Y_{\mu\alpha}X_\nu{}^\alpha=\frac12g_{\mu\nu}\,X\cdot Y$. If $X$ is SD and $Y$ is ASD, then $X_{\mu\alpha}Y_\nu{}^\alpha$ is symmetric and traceless and $X\cdot Y=0$.

*Proof.* Polarizing the identity $F_{\mu\alpha}\tilde F^{\nu\alpha}=\frac14\delta_\mu^\nu F\cdot\tilde F$ gives $X_{\mu\alpha}\tilde Y^{\nu\alpha}+Y_{\mu\alpha}\tilde X^{\nu\alpha}=\frac12\delta_\mu^\nu X\cdot\tilde Y$. Substituting $\tilde Y=iY$ and $\tilde X=iX$ gives the first statement. Substituting $\tilde Y=iY$ and $\tilde X=-iX$ gives $X_{\mu\alpha}Y^{\nu\alpha}-Y_{\mu\alpha}X^{\nu\alpha}=\frac12\delta^\nu_\mu X\cdot Y$. Since $X\cdot\tilde Y=\tilde X\cdot Y$, we get $iX\cdot Y=-iX\cdot Y$, so $X\cdot Y=0$. The tensor $X_{\mu\alpha}Y_\nu{}^\alpha$ is then symmetric, with trace $X\cdot Y=0$. $\square$

**Theorem 1 (even-helicity identity).** If $K$ is even, then $A^{\mathrm{red}}_N=A^{\mathrm{iso}}_N$ exactly, channel by channel, for every on-shell configuration at leading low-energy order. The reducible amplitude is the multilinear expansion of $\frac12H\cdot H$, and the un-halved formula gives twice it.

*Proof.* If $K$ is even, $S$ and $S^c$ contain SD numbers of equal parity, so by Lemma 1 $H_S$ and $H_{S^c}$ have the same duality. By Lemma 2, with $X=H_S$ and $Y=H_{S^c}$,

$$q_\mu X^{\mu\alpha}Y^{\nu}{}_\alpha q_\nu=\tfrac12q_\mu q_\nu\big(X^{\mu\alpha}Y^\nu{}_\alpha+Y^{\mu\alpha}X^\nu{}_\alpha\big)=\tfrac14q^2\,X\cdot Y,$$

so each channel gives $4\,qXYq/q^2=X\cdot Y=H_S\cdot H_{S^c}$, for any $q$. $\square$

EHS's coefficient indices $(K/2,L/2)$ are integers, so every tabulated amplitude has $K$ and $L=N-K$ even, whichever helicity is identified with SD. Theorem 1 applies to every entry. The reducible coefficient of each entry is that of $\frac12H\cdot H$. In each channel the kernel $q_\mu q_\nu/q^2$ acts on the same-duality product as $g_{\mu\nu}/4$; this is the isotropic value of Section 4.4. For odd $K$ the numerators involve the symmetric traceless product of Lemma 2, and the identity does not apply. We make no statement about those amplitudes here; they do not appear in the tables.

### 4.4 Why the constant-field limit alone does not fix the factor

In a strictly constant field the current $j$ vanishes, and (D1) is the limit of a quantity of the form $0\cdot\infty$. Its value depends on how the limit is approached. Write the Euclidean form of (D1) as

$$\Delta\Gamma_E=-2\int_p\frac{p_\mu p_\rho}{p^2}\,\tilde H_{\mu\nu}(p)\,\tilde H_{\rho\nu}(p)^*.\qquad\text{(D1E)}$$

The kernel $P_{\mu\rho}(p)=p_\mu p_\rho/p^2$ is, for each $p$, the orthogonal projector onto $p$. It is bounded, $0\le P\le1$, but it has no limit at $p=0$.

**Theorem 2 (direction-dependent limit; Euclidean).** Let $H^{(\lambda)}_{\mu\nu}(x)=H^0_{\mu\nu}\phi_\lambda(x)+R^{(\lambda)}_{\mu\nu}(x)$, with $H^0$ constant and antisymmetric and $\phi_\lambda$ real. Assume three things. (i) $V_\lambda=\int\phi_\lambda^2\to\infty$. (ii) $\|R^{(\lambda)}\|^2/V_\lambda\to0$, where $\|\cdot\|$ is the $L^2$ norm summed over components. (iii) The weights $w_\lambda=|\tilde\phi_\lambda|^2/V_\lambda$ have converging direction moments $M^{(\lambda)}_{\mu\rho}=\int_pw_\lambda\,p_\mu p_\rho/p^2\to M_{\mu\rho}$. Then $M$ is symmetric, positive semidefinite and of unit trace, and

$$\lim_{\lambda\to\infty}\frac{\Delta\Gamma_E^{(\lambda)}}{V_\lambda}=-2\,M_{\mu\rho}H^0_{\mu\nu}H^0_{\rho\nu}.$$

*Proof.* By Parseval, $\int_pw_\lambda=1$, which gives the stated properties of $M$. The $H^0\phi_\lambda$ part of (D1E) is exactly $-2V_\lambda M^{(\lambda)}_{\mu\rho}H^0_{\mu\nu}H^0_{\rho\nu}$. Because $P(p)$ is an orthogonal projector, Cauchy–Schwarz and Parseval give $\big|\int_p\tilde X^*_{\mu\nu}P_{\mu\rho}\tilde Y_{\rho\nu}\big|\le\|X\|\,\|Y\|$. The cross terms are therefore bounded by $4|H^0|\sqrt{V_\lambda}\,\|R^{(\lambda)}\|=o(V_\lambda)$, and the $RR$ term by $2\|R^{(\lambda)}\|^2=o(V_\lambda)$. $\square$

**Scope.** The theorem concerns the profile of $H$. It applies directly to a constant field $F_0$ in two cases. The first is a plateau family: the field equals $F_0$ on a growing region and has bounded transition layers of fixed width, so $R$ is a surface term. The second is a simple $F_0$ ($\mathcal G=0$): for $F=F_0\phi(x)$, $\mathcal L_{\mathcal G}=0$ and $H$ has the single profile $\frac12\mathcal L_{\mathcal F}\phi$. For a non-simple $F_0$ with a smooth profile, $H=a(x)F_0+b(x)\tilde F_0$ has two different profiles. The limit is then the two-profile version of the theorem, with cross moments $M^{ab}=\lim\int_p\tilde a\,\tilde b^*P/V$. If the weight also concentrates at $p\to0$, derivative corrections to the LCFA carry extra powers of $p$ and drop out; we take this standard power counting as given, as GK do.

**Minkowski form.** Inserting $H=H^0\phi(x)$ into GK Eq. (48), $\Gamma_{1\mathrm{PR}}=\frac12\int_x\int_{x'}G^{\mu\nu}(x-x')H_\mu{}^\alpha(x)H_{\nu\alpha}(x')$ with $G^{\mu\nu}(x)=4\int_p\frac{p^\mu p^\nu}{p^2-i\epsilon}e^{ip\cdot x}$, gives

$$\mathcal L^{1\mathrm{PR}}[M]=2M^{\mu\nu}H_{\mu\alpha}H_\nu{}^\alpha,\qquad M^{\mu\nu}=\int_pw(p)\frac{p^\mu p^\nu}{p^2-i\epsilon},\qquad g_{\mu\nu}M^{\mu\nu}=1.\qquad\text{(D2)}$$

The last relation holds when the weight avoids the light cone. We use (D2) only for such weights, for example families varying along one non-null direction, static families, and the covariant choice $M=g/4$.

**Consequences.**

1. **Isotropic families.** If the family is invariant under a group acting irreducibly on $\mathbb R^4$ (rotations, or the hypercubic group), then $M=\frac14\mathbb 1$. The Minkowski counterpart is $M=g/4$, and (D2) gives $\frac12H\cdot H$, GK's v4 value. GK fix the limit by $\int_xG^{\mu\nu}(x)=g^{\mu\nu}$ (their Eq. (49)), and Edwards and Schubert by $\int d^Dk\,\delta^D(k)\,k^\mu k^\nu/k^2=\eta^{\mu\nu}/D$. Both are this isotropic choice. $M=g/4$ is the only admissible tensor built from the metric alone. Covariance does not single it out among tensors built from the field: for example $M^{\mu\nu}=F_0^{\mu\alpha}F_0^\nu{}_\alpha/(F_0\cdot F_0)$ is Lorentz covariant, has unit trace, and for simple $F_0$ gives the un-halved $H\cdot H$.
2. **Decomposition.** Write $\Theta_{\mu\nu}[H]=(HH)_{\mu\nu}-\frac14g_{\mu\nu}H\cdot H$, which is traceless. Then $\mathcal L^{1\mathrm{PR}}[M]=\frac12H\cdot H+2M^{\mu\nu}\Theta_{\mu\nu}[H]$. By Lemma 2 with $X=Y=H$, $\Theta[H]=0$ for SD or ASD $H$. All dependence on the family therefore sits in the SD×ASD cross term, the same structure that Theorem 1 exploits.
3. **Bounds.** If the Euclidean $H^0$ has skew eigenvalues $\pm ih_1$, $\pm ih_2$, the ratio to the isotropic value, $4\,\mathrm{tr}(MQ)/\mathrm{tr}\,Q$ with $Q=H^0H^{0T}$, lies between $2h_2^2/(h_1^2+h_2^2)$ and $2h_1^2/(h_1^2+h_2^2)$, and so between $0$ and $2$. The un-halved value is the largest any Euclidean family can give. It is reached only for simple $H^0$ with $M$ in its plane.
4. **One direction.** For $M=nn/n^2$, (D2) gives $2\,n_\mu H^{\mu\alpha}H^\nu{}_\alpha n_\nu/n^2$. With $\mathbf E_H^i=H^{i0}$ and $\mathbf B_H^i=\frac12\epsilon^{ijk}H^{jk}$, so that $\frac12H\cdot H=\mathbf B_H^2-\mathbf E_H^2$:

| $H$ | $n=t$ | $n=x$ | $n=y$ | $n=z$ | isotropic |
|---|---|---|---|---|---|
| electric, $\mathbf E_H=E\hat z$ | $-2E^2$ | $0$ | $0$ | $-2E^2$ | $-E^2$ |
| magnetic, $\mathbf B_H=B\hat z$ | $0$ | $2B^2$ | $2B^2$ | $0$ | $B^2$ |

For a pure electric background, $\mathbf E_H=-\frac12\partial\mathcal L^{(1)}/\partial\mathbf E$. A limit along $t$ or along $\mathbf E$ gives $-\frac12(\partial\mathcal L^{(1)}/\partial E)^2=H\cdot H$, the un-halved value. A limit perpendicular to $\mathbf E$ gives $0$, and the isotropic limit gives $-\frac14(\partial\mathcal L^{(1)}/\partial E)^2$.

5. **A classical check of the time direction.** For a homogeneous $E(t)$ in temporal gauge, the fluctuation $a(t)$ along $\mathbf E$ has Lagrangian $\frac12\dot a^2-P\dot a$ with $P=\partial\mathcal L^{(1)}/\partial E$. The equation of motion gives $\dot a=P$, and the on-shell value is $\frac12P^2-P^2=-\frac12P^2$. This is the $n=t$ entry. The Gaussian $\tfrac12$ is present, and the direction weighting doubles the isotropic value.
6. **Bianchi constraint (Lemma 3).** If $F=F_0\phi(x)$ obeys $dF=0$, then $d\phi\wedge F_0=0$. If $F_0$ is not simple, $v\mapsto v\wedge F_0$ is injective on one-forms, so $\phi$ is constant. If $F_0=a\wedge b$ is simple, $d\phi$ lies in the span of $a$ and $b$, so $\phi$ depends only on the two coordinates of the plane of $F_0$. Then $H=hF_0$, $M$ lies in that plane, and (D2) gives $H\cdot H$ for every unit-trace $M$ in the plane. Every Maxwell-consistent background of factorized form, such as a homogeneous pulse $\mathbf E(t)$, a capacitor field $E_z(z)$ or a long solenoid, therefore gives the un-halved value.
7. **Static families are depolarization.** For a time-independent family, $M^{00}=0$ and $M^{ij}=N^{ij}$ is a unit-trace spatial tensor. For a uniform profile on a region, $N$ is the volume-averaged depolarization (demagnetizing) tensor of the region, and for an ellipsoid it is the usual one. Then (D2) becomes $-\frac12\mathbf P\cdot N\cdot\mathbf P+\frac12\mathbf M\cdot(1-N)\cdot\mathbf M$ with $\mathbf P=\partial\mathcal L^{(1)}/\partial\mathbf E$ and $\mathbf M=\partial\mathcal L^{(1)}/\partial\mathbf B$. This is the textbook self-energy of a uniformly polarized and magnetized body. A sphere gives $2/3$ (pure $E$) and $4/3$ (pure $B$) of the isotropic value. A long cylinder along $\mathbf B$ and a thin slab normal to $\mathbf E$ give $2$. No static region gives the covariant $M=g/4$, which needs $M^{00}=-\frac14$.

The constant-field 1PR Lagrangian is therefore not determined by the constant field alone. The isotropic $\frac12H\cdot H$ is one member of a family of values, and physically realizable backgrounds can give others, including the un-halved one. This is why the correction to EHS's tables needs Theorem 1 rather than an appeal to a particular limit. For the on-shell amplitudes they tabulate, the external momenta fix $M=g/4$ channel by channel.

### 4.5 From the formula to EHS's coefficients

EHS expand the one-loop Lagrangians, their Eqs. (8)–(9), in variables $\chi_\pm$. Matching the weak-field expansion of (8)–(9) term by term against their coefficients (14)–(15) fixes $\chi_\pm=-\frac12(\mathcal F\pm i\mathcal G)$ through order $F^{16}$ for both theories (the sign of $\mathcal G$ is immaterial). With this map:

- the reducible part $\kappa\,H\cdot H$ of the two-loop Lagrangian, divided by the normalizations of (18)–(19), $-\frac{\alpha\pi}{8\pi^2}(2e)^N$ (spinor) and $+\frac{\alpha\pi}{16\pi^2}(2e)^N$ (scalar), gives $c^{(2,\mathrm{red})}(K/2,L/2)$;
- $\kappa=1$ reproduces all twenty printed reducible entries exactly, and agrees with EHS's (34)–(35) for every $(K,L)$ through $F^{16}$;
- $\kappa=\frac12$ gives the corrected entries of Section 3.

For the $\mathcal G^4$ number, set $\mathcal F=0$. The one-loop coefficient is $\frac{19}{945\pi^2}$ (with $e=m=1$). The un-halved reducible coefficient of $\mathcal G^4$, divided by it, is $-\frac{91}{285}\frac{\alpha}{\pi}$, so the corrected one is $-\frac{91}{570}\frac\alpha\pi$. The irreducible part follows from the printed irreducible entries $(4,0)$, $(3,1)$, $(2,2)$ of Table 1 with $\chi_\pm=\mp\frac i2\mathcal G$, and is $\frac{119237}{15960}\frac\alpha\pi$. Its normalization is confirmed by the $\mathcal G^2$ entries $(2,0)$, $(1,1)$, which reproduce Ritus' ratio $\frac{1315}{252}\frac\alpha\pi$ (as quoted in GK Eq. (34): $\frac{1315}{36}$ against the one-loop $7$).

### 4.6 Context: the Evans–Rafelski discussion of this coefficient

Evans and Rafelski have questioned the coefficient of the 1PR term by comparing it with the Schwinger–Dyson (vacuum-polarization) series:

- In arXiv:2306.07887 (Acta Phys. Pol. A 143 (2023) S13), their Eq. (24) gives $\mathcal L_2(\mathcal E)=-\big(\partial\mathcal L_1/\partial\mathcal E\big)^2$ for a pure electric field. They state that GK's $\frac12(\partial\mathcal L_1/\partial F^{\mu\nu})^2=(\partial\mathcal L_1/\partial\mathcal B)^2-(\partial\mathcal L_1/\partial\mathcal E)^2$ reduces to it.
- In arXiv:2311.00891 (Phys. Rev. D 110 (2024) 036012) a footnote reads: "A factor $-1/2$ difference with respect to the generally accepted Schwinger-Dyson series at two-loop order arises".
- In arXiv:2403.09745, a comment on the all-loop strong-magnetic-field result of arXiv:1903.06998, they state that the published version "disagrees with the Dyson series by factor $-1$" and the post-publication arXiv-corrected version "by factor $-1/2$".
- GK's v4 acknowledges correspondence with S. Evans that led to that version. Gupta and Thalapillil thank S. Evans for pointing out the factor $\frac12$.

Three facts from Sections 4.1–4.4 bear on this discussion. They concern magnitudes only.

1. **Derivative conventions.** If each of the six independent components $F_{\mu\nu}$, $\mu<\nu$, is differentiated once, the resulting tensor is $D=2H$, and $\frac12D\cdot D=4\cdot\frac12H\cdot H$. The identity quoted by Evans and Rafelski holds in that convention. In GK's sixteen-component convention, the one in which the two lines of GK's Eq. (32) agree, the pure-electric values are $-\frac14(\partial\mathcal L_1/\partial E)^2$ (isotropic, GK v4) and $-\frac12(\partial\mathcal L_1/\partial E)^2$ (homogeneous $E(t)$, item 5 of Section 4.4). Evans and Rafelski's Eq. (24) is $-(\partial\mathcal L_1/\partial E)^2$. The three numbers differ by factors of 2 and 4. We have not traced their Legendre-transform construction, and we do not claim which value it gives in a common convention.
2. **Quadratic Lagrangians give the Dyson magnitude for every Maxwell field.** Take $\mathcal L^{(1)}=-\Pi\mathcal F$ with constant $\Pi$, the leading-logarithm strong-field form Evans and Rafelski consider. Then $H=-\frac12\Pi F$, and for $F=dA$ each Fourier mode obeys $|p_\mu\tilde F_{\mu\nu}|^2/p^2=\frac12|\tilde F|^2$. So (D1E) is local and equals exactly twice the isotropic value, $H\cdot H=\Pi^2\mathcal F$, for every background. Its magnitude is that of the two-loop term $-\Pi^2\mathcal F$ of the Dyson chain $-\mathcal F/(1-\Pi)$. The renormalized weak-field $\mathcal L^{(1)}$ has no quadratic term, so this applies to the strong-field form only.
3. **On-shell even-helicity amplitudes need $\frac12$** (Theorem 1).

On this reading the two positions concern different quantities. One is the constant-field value along Maxwell-consistent factorized or quadratic-Lagrangian configurations, which has the un-halved magnitude. The other is the isotropic value, which the on-shell amplitudes tabulated by EHS require. The relative sign that Evans and Rafelski emphasize depends on conventions for $\Pi$ and on whether the background potential or its source is held fixed. We do not address it.

## 5. Independent checks

All of the following are reproduced by the listings in Appendix A. A.1 uses exact rational arithmetic and runs in about 3 s. A.2 is numerical and runs in under 1 s.

1. **Two routes to the printed entries.** (a) EHS's (34)–(35), evaluated with their (14)–(15), reproduce all twenty printed reducible entries. (b) The weak-field expansion of their (8)–(9) through $F^{16}$, followed by $H\cdot H$ and the $\chi_\pm$ map, reproduces the same twenty entries and agrees with (a) for all 78 helicity assignments from $F^6$ through $F^{16}$. Printed totals equal irreducible plus reducible in every row.
2. **GK's own correction.** $\frac12H\cdot H$ of the weak-field spinor Lagrangian reproduces GK v4/v5 Eq. (35), $\frac{\mathcal L^{2\text{-loop}}|_{1\mathrm{PR}}}{m^4}=\frac\alpha\pi\frac{1}{4\pi^2}\frac{1}{180}\big[\tilde{\mathcal F}\big(\frac{32}{45}\tilde{\mathcal F}^2+\frac{14}{45}\tilde{\mathcal G}^2\big)\big]$. The un-halved formula gives the $\frac{1}{90}$ of v1–v3.
3. **Gupta–Thalapillil, scalar QED.** Gupta and Thalapillil (arXiv:2311.05688v2; Eur. Phys. J. C 85 (2025) 307) use the halved formula and tabulate sixteen coefficients $a^{(2R)}_n$, $n=0,\dots,15$, in $\mathcal L^{(2)}_{1\text{-PR}}\simeq\frac{q^2m^4}{1024\pi^4}\big(\frac{qB}{m^2}\big)^6\sum_na^{(2R)}_n\big(\frac{qB}{m^2}\big)^{2n}$, with $a^{(2R)}_0=\frac{49}{8100}$. For a pure magnetic field, $\frac12H\cdot H=\frac14(\partial\mathcal L^{(1)}/\partial B)^2$. With the Weisskopf series this reproduces all sixteen $a^{(2R)}_n$ exactly. Projecting EHS's printed scalar reducible entries onto a pure magnetic field at order $B^6$ gives exactly twice $a^{(2R)}_0$.
4. **Normalization of the irreducible column.** The printed $\mathcal G^2$ irreducible entries reproduce Ritus' two-loop/one-loop ratio $\frac{1315}{252}\frac\alpha\pi$, as quoted in GK Eq. (34).
5. **Lemmas 1–2 and Theorem 1.** Lemma 1 holds for all 40 duality assignments of 3-photon vertices of a generic quartic and 5-photon vertices of a generic sextic $\mathcal L(\mathcal F,\mathcal G)$, with $H_S\ne0$ in each case. The identity $4\,qXYq/q^2=X\cdot Y$ holds for random same-duality pairs and random $q$ to $10^{-12}$. The opposite-duality product is symmetric and traceless.
6. **Direction tensor.** The listing checks: the isotropic, one-direction and $F_0F_0/(F_0\cdot F_0)$ values of (D2); the conventions $\mathcal G=+\mathbf E\cdot\mathbf B$ and $\tilde{\tilde F}=-F$; and the static depolarization form of (D2).

## 6. Impact

- **Corrected amplitudes.** Every nonzero reducible coefficient in EHS Tables 1 and 2 is halved, and with it the corresponding low-energy six-, eight- and ten-photon amplitudes. The totals change by between $0.09\%$ and $3.1\%$ (Section 3.2). The irreducible columns are not affected. The closed forms for the all-plus reducible coefficients are halved as well.
- **Size in a physical coefficient.** The two-loop correction to the $\mathcal G^4$ coefficient moves from $+1.6612\%$ to $+1.6983\%$ of the one-loop value, a shift of $0.0371$ percentage points.
- **Extension.** The corrected reducible coefficients through $F^{16}$ (Section 3.3) can be combined with irreducible coefficients at those orders when these become available.
- **Prescription.** The direction dependence of the constant-field 1PR term (Section 4.4) is a separate physical statement: for a given background the value depends on the shape of the field region, as in classical depolarization. It does not affect the tabulated amplitudes, which Theorem 1 fixes without reference to any limit.
- **Journal version.** The publisher's proof of the Nucl. Phys. B article prints Eq. (1) without the factor $\frac12$ and Tables 1 and 2 with the same entries as arXiv:1807.10697v1. We have not compared the final paginated version. The INSPIRE record lists no erratum.

## 7. References

1. J. P. Edwards, A. Huet and C. Schubert, *On the low-energy limit of the QED N-photon amplitudes: part 2*, arXiv:1807.10697; Nucl. Phys. B 935 (2018) 198, DOI 10.1016/j.nuclphysb.2018.07.026. Eqs. (1), (8), (9), (14), (15), (18), (19), (34), (35); Tables 1–2.
2. H. Gies and F. Karbstein, *An addendum to the Heisenberg–Euler effective action beyond one loop*, arXiv:1612.07251 (v1–v5); JHEP 03 (2017) 108, DOI 10.1007/JHEP03(2017)108. Eqs. (32), (34), (35), (47)–(49); v4 comment on the factor $\frac12$.
3. J. P. Edwards and C. Schubert, *One-particle reducible contribution to the one-loop scalar propagator in a constant field*, arXiv:1704.00482; Nucl. Phys. B 923 (2017) 339, DOI 10.1016/j.nuclphysb.2017.08.002. Sewing construction without $\frac12$ and the isotropic replacement $\int d^Dk\,\delta^D(k)k^\mu k^\nu/k^2=\eta^{\mu\nu}/D$.
4. L. C. Martin, C. Schubert and V. M. Villanueva Sandoval, *On the low-energy limit of the QED N-photon amplitudes*, arXiv:hep-th/0301022; Nucl. Phys. B 668 (2003) 335. Source of the irreducible coefficients used in Ref. 1.
5. S. Gupta and A. Thalapillil, *Resurgence in the scalar quantum electrodynamics Euler–Heisenberg Lagrangian*, arXiv:2311.05688v2; Eur. Phys. J. C 85 (2025) 307, DOI 10.1140/epjc/s10052-025-13992-7. Halved 1PR formula, footnote crediting S. Evans, and the table of $a^{(2R)}_n$.
6. S. Evans and J. Rafelski, *Improving Euler–Heisenberg–Schwinger effective action with dressed photons*, arXiv:2306.07887; Acta Phys. Pol. A 143 (2023) S13, DOI 10.12693/APhysPolA.143.S13. Eq. (24).
7. S. Evans and J. Rafelski, *Everlasting interaction: polarization summation without a Landau pole*, arXiv:2311.00891; Phys. Rev. D 110 (2024) 036012, DOI 10.1103/PhysRevD.110.036012.
8. S. Evans and J. Rafelski, *Comment on "All-loop result for the strong magnetic field limit of the Heisenberg–Euler effective Lagrangian"*, arXiv:2403.09745.
9. F. Karbstein, *An all-loop result for the strong magnetic field limit of the Heisenberg–Euler effective Lagrangian*, arXiv:1903.06998; Phys. Rev. Lett. 122 (2019) 211602, DOI 10.1103/PhysRevLett.122.211602; erratum Phys. Rev. Lett. 133 (2024) 199902, DOI 10.1103/PhysRevLett.133.199902. The paper commented on in Ref. 8.

## Appendix A. Listings

### A.1 Tables, extension, $\mathcal G^4$ and Gupta–Thalapillil (exact rationals; sympy; about 3 s)

```python
from fractions import Fraction as Fr
from math import comb, factorial as fac
import sympy as sp
ok = True
def check(c, msg):
    global ok; ok &= bool(c); print(('PASS ' if c else 'FAIL ') + msg)
B = [Fr(1)] + [Fr(0)]*60
for m in range(1, 61): B[m] = -sum(comb(m+1, k)*B[k] for k in range(m))/(m+1)
def c1(K, L, scal=False):   # EHS Eqs. (14), (15); K, L even photon numbers
    N = K+L; s = Fr(0)
    for k in range(K+1):
        for l in range(L+1):
            t = Fr((-1)**(N-K-l))*B[k+l]*B[N-k-l]/(fac(k)*fac(l)*fac(K-k)*fac(L-l))
            if scal: t *= (1-Fr(2)**(1-k-l))*(1-Fr(2)**(1-N+k+l))
            s += t
    return Fr((-1)**(N//2)*fac(N-3))*s
F, G, cp, cm, u, v = sp.symbols('F G chip chim u v')
NMAX = 16
def L1(scal):   # pi^2 * L^(1), e = m = 1, weak-field series through F^NMAX, as polynomial in (F, G)
    if scal: phi = [-(Fr(2)**(2*n)-2)*B[2*n]/fac(2*n) for n in range(NMAX//2+1)]; pref = Fr(1, 16)
    else:    phi = [Fr(2)**(2*n)*B[2*n]/fac(2*n) for n in range(NMAX//2+1)]; pref = Fr(-1, 8)
    # x coth x and y cot y (or x/sinh x, y/sin y) with u = a^2, v = -b^2;  u + v = 2F, u v = -G^2
    L = 0
    for n in range(2, NMAX//2+1):
        L += sp.Rational(pref*fac(2*n-3))*sum(sp.Rational(phi[i]*phi[n-i])*u**i*v**(n-i) for i in range(n+1))
    from sympy.polys.polyfuncs import symmetrize
    sym, rem, defs = symmetrize(sp.expand(L), [u, v], formal=True); assert rem == 0
    return sp.expand(sym.subs({defs[0][0]: 2*F, defs[1][0]: -G**2}))
def HH(L):      # H.H = dL/dF_{mn} dL/dF^{mn} (all 16 components independent) = F(L_F^2 - L_G^2) + 2 G L_F L_G
    LF, LG = sp.diff(L, F), sp.diff(L, G)
    return sp.expand(F*(LF**2-LG**2)+2*G*LF*LG)
def chi(expr):  # F = -(chi+ + chi-), G = i(chi+ - chi-), i.e. chi_pm = -(F +- iG)/2
    return sp.Poly(sp.expand(expr.subs({F: -(cp+cm), G: sp.I*(cp-cm)}, simultaneous=True)), cp, cm)
printed = {  # EHS Tables 1, 2 (x pi^2): (irr, red, total)
 'spin': {(5,0):('317/40320','467/4233600','4219/529200'),(4,1):('-8707/1814400','-12241/38102400','-12193/2381400'),
          (3,2):('-3190547/8164800','14837/2721600','-786509/2041200'),(4,0):('2221/403200','1/10080','323/57600'),
          (3,1):('-151379/6350400','1/22680','-151099/6350400'),(2,2):('-37763/282240','703/226800','-1659967/12700800'),
          (3,0):('7/960','1/7200','107/14400'),(2,1):('-5821/129600','11/12960','-5711/129600'),
          (2,0):('5/192','0','5/192'),(1,1):('-391/2592','0','-391/2592')},
 'scal': {(5,0):('611/80640','-467/8467200','7961/1058400'),(4,1):('349609/3628800','-449/762048','7296889/76204800'),
          (3,2):('688637/2332800','-4507/2721600','4793417/16329600'),(4,0):('67/12800','-1/20160','4181/806400'),
          (3,1):('273619/6350400','-1/2835','271379/6350400'),(2,2):('2055163/25401600','-143/226800','2039147/25401600'),
          (3,0):('13/1920','-1/14400','193/28800'),(2,1):('8563/259200','-1/3240','8483/259200'),
          (2,0):('3/128','0','3/128'),(1,1):('307/5184','0','307/5184')}}
out = {}
for th in ('spin', 'scal'):
    sc = th == 'scal'; L = L1(sc); P1 = chi(L)
    pref1 = Fr(1, 16) if sc else Fr(-1, 8)
    check(all(Fr(str(P1.coeff_monomial(cp**(K//2)*cm**((N-K)//2)))) == pref1*2**N*c1(K, N-K, sc)
              for N in range(4, NMAX+1, 2) for K in range(0, N+1, 2)),
          f'{th}: weak-field expansion of EHS Eq. ({9 if sc else 8}) reproduces their c1 (Eq. {15 if sc else 14}) through F^{NMAX}')
    P2 = chi(HH(L))
    norm2 = Fr(1, 64) if sc else Fr(-1, 32)    # two-loop prefactor of EHS Eqs. (18),(19) with alpha = e^2/(4 pi), e = m = 1
    red = lambda K, Lh, P2=P2, norm2=norm2: Fr(str(P2.coeff_monomial(cp**K*cm**Lh)))/(norm2*2**(2*K+2*Lh))   # un-halved, x pi^2
    tab = {k: tuple(Fr(x) for x in v) for k, v in printed[th].items()}
    check(all(red(*k) == tab[k][1] for k in tab), f'{th}: un-halved H.H reproduces all 10 printed reducible entries')
    check(all(tab[k][0]+tab[k][1] == tab[k][2] for k in tab), f'{th}: printed total = irr + red in every row')
    out[th] = (tab, red)
    for N in (12, 14, 16):
        print(f'   {th} F^{N} corrected red:', ', '.join(f'({K},{N//2-K}): {red(K, N//2-K)/2}' for K in range(N//2, (N//2+1)//2-1, -1) if K >= N//2-K))
# all-plus ratio spinor/scalar = -2
check(all(out['spin'][1](n, 0) == -2*out['scal'][1](n, 0) for n in range(3, 9)), 'all-plus reducible spinor/scalar ratio = -2 through F^16')
# GK v4 Eq. (35): (1/2)H.H of weak-field spinor L1 = (alpha/pi)(1/4pi^2)(1/180)[F(32/45 F^2 + 14/45 G^2)]
Ls = L1(False); half = sp.Poly(sp.expand(HH(Ls)/2), F, G)
# (1/2)H.H carries e^8/pi^4 (e=1); GK: (e^2/(4 pi^2))(1/(4 pi^2))(1/180)(32/45) -> coefficient (1/16)(1/180)(32/45) of e^8/pi^4
check(Fr(str(half.coeff_monomial(F**3))) == Fr(1,16)*Fr(1,180)*Fr(32,45) and
      Fr(str(half.coeff_monomial(F*G**2))) == Fr(1,16)*Fr(1,180)*Fr(14,45), 'GK v4/v5 Eq. (35) (prefactor 1/180) = (1/2) H.H; un-halved gives 1/90')
# G^4 at F = 0, relative to one loop, in units alpha/pi
LG = sp.Poly(sp.expand(Ls.subs(F, 0)), G); dp = Fr(str(LG.coeff_monomial(G**4))); dG2 = Fr(str(LG.coeff_monomial(G**2)))
c4 = Fr(str(sp.Poly(sp.expand(HH(Ls).subs(F, 0)), G).coeff_monomial(G**4)))
red_unhalved = 4*c4/dp
g = sp.symbols('g'); tab = out['spin'][0]
def irrG(rows, power):   # coefficient of G^power from the printed irreducible column at F = 0 (chi_pm = -/+ iG/2)
    e = sum(sp.Rational(str(tab[(max(a,b), min(a,b))][0]))*(-sp.I*g/2)**a*(sp.I*g/2)**b for a, b in rows)
    return Fr(str(sp.expand(e).coeff(g, power)))
irr4 = -32*irrG([(4,0),(3,1),(2,2),(1,3),(0,4)], 4)/dp
irr2 = -2*irrG([(2,0),(1,1),(0,2)], 2)/dG2
check(dp == Fr(19, 945), f'one-loop G^4 coefficient = 19/(945 pi^2) e^8/m^12 (got {dp})')
check(irr2 == Fr(1315, 252), f'irreducible G^2 two-loop/one-loop from printed column = Ritus 1315/252 alpha/pi (got {irr2})')
check(red_unhalved == Fr(-91, 285), f'reducible G^4 shift, un-halved = {red_unhalved} alpha/pi; halved = {red_unhalved/2}')
tot = irr4 + red_unhalved/2; alpha = 1/137.035999084; import math
print(f'   irreducible {irr4} = {float(irr4)*alpha/math.pi*100:.4f}%; total corrected {tot} = {float(tot)*alpha/math.pi*100:.4f}%;'
      f' total as printed {irr4+red_unhalved} = {float(irr4+red_unhalved)*alpha/math.pi*100:.4f}%')
check(tot == Fr(116689, 15960), 'corrected total G^4 two-loop/one-loop = 116689/15960 alpha/pi')
# Gupta-Thalapillil (arXiv:2311.05688) scalar QED, pure B: L_1PR = q^2 m^4/(1024 pi^4) (qB/m^2)^6 sum a_n (qB/m^2)^{2n}
GT = ['49/8100','-31/2700','58433/1587600','-5161351/26195400','629915089/378378000','-35555913023/1702701000',
      '2806953752810761/7641722088000','-552956876118767/64017954000','15229529901011542321/58256338140000',
      '-650336486466192684637/65776701790800','428964436921204922260687/939667168440000',
      '-3012135397426829997023747/119265448302000','6785551823434972770541748948323/4115850620902020000',
      '-8462680145742528698979498502657/67508660977758000',
      '3876135337081567976230866367314231534199/352968763887563791968000',
      '-3885536678316440235723614259967162597697/3539125306359262620000']
GT = [Fr(x) for x in GT]
s = [-(Fr(2)**(2*n)-2)*B[2*n]/fac(2*n) for n in range(22)]          # x/sinh x
d = {n: s[n]*fac(2*n-3)*2*n for n in range(2, 22)}                 # 16 pi^2 dL1/dB = sum d_n B^{2n-1}
halfB = [sum(d[n1]*d[k+4-n1] for n1 in range(2, k+3)) for k in range(16)]   # (1/4)(dL/dB)^2 * 1024 pi^4
check(halfB == GT, 'halved formula (1/2)H.H = (1/4)(dL/dB)^2 reproduces all 16 GT coefficients a_0..a_15')
# EHS scalar Table 2 on pure B at order B^6 (chi_pm = -B^2/4): coefficient of e^8 B^6/pi^4
tabs = out['scal'][0]; S6 = 2*tabs[(3,0)][1] + 2*tabs[(2,1)][1]
check(S6*Fr(-1, 64) == 2*GT[0]/1024, 'EHS scalar reducible entries at B^6 = 2 x GT a_0')
# EHS Eqs. (34)-(35), evaluated directly, agree with the un-halved H.H for every (K, L) through F^16
def tilde(K, L, scal):   # Eq. (34) x pi^2; K, L photon numbers; prefactor 1/(2 pi^2) spinor, -1/(4 pi^2) scalar
    s = Fr(0)
    for N1 in range(4, K+L-1, 2):
        for k1 in range(max(N1-L, 0), min(N1, K+2)+1, 2):
            s += c1(k1, N1-k1, scal)*c1(K+2-k1, L-N1+k1, scal)*k1*(K+2-k1)
    return (Fr(-1, 4) if scal else Fr(1, 2))*s
check(all(tilde(K, N-K, sc) + tilde(N-K, K, sc) == out[th][1](K//2, (N-K)//2)
          for th, sc in (('spin', False), ('scal', True)) for N in range(6, 17, 2) for K in range(0, N+1, 2)),
      'EHS Eqs. (34)-(35) = un-halved H.H for all 78 (K, L) from F^6 through F^16')
print('ALL', 'PASS' if ok else 'FAIL')
```

Output:

```
PASS spin: weak-field expansion of EHS Eq. (8) reproduces their c1 (Eq. 14) through F^16
PASS spin: un-halved H.H reproduces all 10 printed reducible entries
PASS spin: printed total = irr + red in every row
   spin F^12 corrected red: (6,0): 127/1330560, (5,1): -16483/41912640, (4,2): 696793/139708800, (3,3): 1931527/104781600
   spin F^14 corrected red: (7,0): 640417/2594592000, (6,1): -27042703/32691859200, (5,2): 1472402599/163459296000, (4,3): 17839372933/163459296000
   spin F^16 corrected red: (8,0): 184007/201801600, (7,1): -269303/378378000, (6,2): 67605341/20432412000, (5,3): 7010674709/10216206000, (4,4): 7163419121/4540536000
PASS scal: weak-field expansion of EHS Eq. (9) reproduces their c1 (Eq. 15) through F^16
PASS scal: un-halved H.H reproduces all 10 printed reducible entries
PASS scal: printed total = irr + red in every row
   scal F^12 corrected red: (6,0): -127/2661120, (5,1): -15377/20956320, (4,2): -421913/139708800, (3,3): -493697/104781600
   scal F^14 corrected red: (7,0): -640417/5189184000, (6,1): -21532171/8172964800, (5,2): -224866207/14859936000, (4,3): -507228079/14859936000
   scal F^16 corrected red: (8,0): -184007/403603200, (7,1): -4396289/336336000, (6,2): -1031222393/10216206000, (5,3): -25577065757/81729648000, (4,4): -2044607221/4540536000
PASS all-plus reducible spinor/scalar ratio = -2 through F^16
PASS GK v4/v5 Eq. (35) (prefactor 1/180) = (1/2) H.H; un-halved gives 1/90
PASS one-loop G^4 coefficient = 19/(945 pi^2) e^8/m^12 (got 19/945)
PASS irreducible G^2 two-loop/one-loop from printed column = Ritus 1315/252 alpha/pi (got 1315/252)
PASS reducible G^4 shift, un-halved = -91/285 alpha/pi; halved = -91/570
   irreducible 119237/15960 = 1.7354%; total corrected 116689/15960 = 1.6983%; total as printed 38047/5320 = 1.6612%
PASS corrected total G^4 two-loop/one-loop = 116689/15960 alpha/pi
PASS halved formula (1/2)H.H = (1/4)(dL/dB)^2 reproduces all 16 GT coefficients a_0..a_15
PASS EHS scalar reducible entries at B^6 = 2 x GT a_0
PASS EHS Eqs. (34)-(35) = un-halved H.H for all 78 (K, L) from F^6 through F^16
ALL PASS
```

### A.2 Lemmas 1–2, Theorem 1 and the direction tensor (numpy; under 1 s)

```python
# Minkowski, eta = diag(-1,1,1,1), eps^{0123} = +1; tensors stored with upper indices
import itertools, numpy as np
rng = np.random.default_rng(1); ok = True
def check(c, m):
    global ok; ok &= bool(c); print(('PASS ' if c else 'FAIL ') + m)
eta = np.diag([-1., 1, 1, 1])
eps = np.zeros((4,)*4)
for p in itertools.permutations(range(4)):
    eps[p] = np.linalg.det(np.eye(4)[list(p)])
low = lambda X: eta @ X @ eta
dual = lambda X: 0.5*np.einsum('mnrs,rs->mn', eps, low(X))
dot = lambda X, Y: np.sum(low(X)*Y)
def rand_anti():
    A = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4)); return A - A.T
sd = lambda X: 0.5*(X - 1j*dual(X)); asd = lambda X: 0.5*(X + 1j*dual(X))
X = rand_anti()
check(np.allclose(dual(dual(X)), -X), 'double dual = -1 in Minkowski signature')
check(np.allclose(dual(sd(X)), 1j*sd(X)) and np.allclose(dual(asd(X)), -1j*asd(X)), 'F+ = (F - i*F~)/2 is self-dual, F- anti-self-dual')
# G = (1/4) F.F~ = +E.B with F^{i0} = E^i, F^{ij} = eps_{ijk} B^k
E, Bv = rng.normal(size=3), rng.normal(size=3)
Fr_ = np.zeros((4,4)); Fr_[1:,0] = E; Fr_[0,1:] = -E
for i, j, k in [(0,1,2),(1,2,0),(2,0,1)]: Fr_[1+i,1+j] = Bv[k]; Fr_[1+j,1+i] = -Bv[k]
check(np.isclose(dot(Fr_, dual(Fr_))/4, E @ Bv) and np.isclose(dot(Fr_, Fr_)/4, (Bv@Bv - E@E)/2), 'F = (B^2-E^2)/2 and G = +E.B with the stated conventions')
# Lemma 2 and the identity of Theorem 1
mx1 = mx2 = mx3 = 0
for _ in range(50):
    for pair in ((sd, sd), (asd, asd)):
        A, Bt = pair[0](rand_anti()), pair[1](rand_anti())
        lhs = low(A) @ eta @ low(Bt).T + low(Bt) @ eta @ low(A).T
        mx1 = max(mx1, np.abs(lhs - 0.5*eta*dot(A, Bt)).max())
        q = rng.normal(size=4); ql = eta @ q
        num = ql @ A @ eta @ Bt.T @ ql            # q_mu A^{mu a} B^{nu}_a q_nu
        mx2 = max(mx2, abs(4*num/(q @ eta @ q) - dot(A, Bt)))
    A, Bt = sd(rand_anti()), asd(rand_anti())
    T = low(A) @ eta @ low(Bt).T
    mx3 = max(mx3, np.abs(T - T.T).max(), abs(np.trace(np.linalg.inv(eta) @ T)), abs(dot(A, Bt)))
check(mx1 < 1e-12, f'Lemma 2: same duality -> X_ma Y_n^a + Y_ma X_n^a = (1/2) g_mn X.Y (max err {mx1:.1e})')
check(mx2 < 1e-10, f'Theorem 1 identity: 4 q.X.Y.q / q^2 = X.Y for any q (max err {mx2:.1e})')
check(mx3 < 1e-12, f'Lemma 2: opposite duality -> X_ma Y_n^a symmetric, traceless, X.Y = 0 (max {mx3:.1e})')
# Lemma 1: duality of the multilinear H_S for a generic quartic and a generic sextic L(F, G)
c = rng.normal(size=4)
def H(Fm, order):
    Fi, Gi = dot(Fm, Fm)/4, dot(Fm, dual(Fm))/4
    if order == 4: LF, LG = 2*c[0]*Fi, 2*c[1]*Gi                       # L = c0 F^2 + c1 G^2
    else: LF, LG = 3*c[2]*Fi**2 + c[3]*Gi**2, 2*c[3]*Fi*Gi           # L = c2 F^3 + c3 F G^2
    return 0.5*(LF*Fm + LG*dual(Fm))
def HS(Fs, order):   # multilinear coefficient by inclusion-exclusion (H homogeneous of degree order-1)
    n = len(Fs); tot = 0
    for r in range(1, n+1):
        for T in itertools.combinations(range(n), r):
            tot = tot + (-1)**(n-r)*H(sum(Fs[i] for i in T), order)
    return tot
bad = 0; cases = 0
for order, n in ((4, 3), (6, 5)):
    for signs in itertools.product((1, -1), repeat=n):
        Fs = [sd(rand_anti()) if s > 0 else asd(rand_anti()) for s in signs]
        h = HS(Fs, order); K = sum(s > 0 for s in signs)
        want = 1j if K % 2 else -1j
        bad += (not np.allclose(dual(h), want*h)) or np.abs(h).max() < 1e-6; cases += 1
check(bad == 0, f'Lemma 1: H_S is nonzero and SD iff S has an odd number of SD photons ({cases} assignments, 3- and 5-photon vertices)')
# Direction tensor (D2): isotropic M = g/4, one-direction M = nn/n^2, M = F0F0/(F0.F0)
Hm = Fr_*0; Hm[3,0], Hm[0,3] = 0.7, -0.7          # pure electric H along z
def L1PR(M, Hx): return 2*np.sum(low(M)*(Hx @ eta @ Hx.T))    # (D2): 2 M_{mn} H^{m a} H^n_a
M_iso = np.linalg.inv(eta)/4
check(np.isclose(L1PR(M_iso, Hm), 0.5*dot(Hm, Hm)), 'isotropic M = g/4 gives (1/2) H.H')
nt = np.array([1., 0, 0, 0]); nz = np.array([0, 0, 0, 1.]); nx = np.array([0, 1., 0, 0])
Mn = lambda n: np.outer(n, n)/(n @ eta @ n)
check(np.isclose(L1PR(Mn(nt), Hm), dot(Hm, Hm)) and np.isclose(L1PR(Mn(nz), Hm), dot(Hm, Hm)) and np.isclose(L1PR(Mn(nx), Hm), 0),
      'pure E: limit along t or along E gives H.H (twice isotropic); perpendicular gives 0')
F0 = 2.0*Hm                                       # a simple F0 (pure E); H = 0.9 F0
Mf = (F0 @ eta @ F0.T)/dot(F0, F0)                # M^{mn} = F0^{m a} F0^n_a / (F0.F0): Lorentz covariant
check(np.isclose(np.sum(eta*Mf), 1) and np.isclose(L1PR(Mf, 0.9*F0), dot(0.9*F0, 0.9*F0)),
      'M = F0F0/(F0.F0) has unit trace and gives H.H (twice the isotropic value) for simple F0')
# static families: M = N (depolarization tensor) -> -(1/2) P.N.P + (1/2) Mg.(1-N).Mg with P = dL/dE, Mg = dL/dB
Nd = np.diag([0.2, 0.3, 0.5]); M4 = np.zeros((4,4)); M4[1:,1:] = Nd
EH, BH = rng.normal(size=3), rng.normal(size=3)       # E_H^i = H^{i0} = -(1/2) dL/dE^i, B_H = (1/2) dL/dB
Hs = np.zeros((4,4)); Hs[1:,0] = EH; Hs[0,1:] = -EH
for i, j, k in [(0,1,2),(1,2,0),(2,0,1)]: Hs[1+i,1+j] = BH[k]; Hs[1+j,1+i] = -BH[k]
P, Mg = -2*EH, 2*BH
check(np.isclose(L1PR(M4, Hs), -0.5*P@Nd@P + 0.5*Mg@(np.eye(3)-Nd)@Mg), 'static family: (D2) = -(1/2) P.N.P + (1/2) M.(1-N).M (depolarization self-energy)')
print('ALL', 'PASS' if ok else 'FAIL')
```

Output:

```
PASS double dual = -1 in Minkowski signature
PASS F+ = (F - i*F~)/2 is self-dual, F- anti-self-dual
PASS F = (B^2-E^2)/2 and G = +E.B with the stated conventions
PASS Lemma 2: same duality -> X_ma Y_n^a + Y_ma X_n^a = (1/2) g_mn X.Y (max err 3.7e-15)
PASS Theorem 1 identity: 4 q.X.Y.q / q^2 = X.Y for any q (max err 6.6e-13)
PASS Lemma 2: opposite duality -> X_ma Y_n^a symmetric, traceless, X.Y = 0 (max 2.0e-15)
PASS Lemma 1: H_S is nonzero and SD iff S has an odd number of SD photons (40 assignments, 3- and 5-photon vertices)
PASS isotropic M = g/4 gives (1/2) H.H
PASS pure E: limit along t or along E gives H.H (twice isotropic); perpendicular gives 0
PASS M = F0F0/(F0.F0) has unit trace and gives H.H (twice the isotropic value) for simple F0
PASS static family: (D2) = -(1/2) P.N.P + (1/2) M.(1-N).M (depolarization self-energy)
ALL PASS
```
