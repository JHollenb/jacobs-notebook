# Chester, Dempsey and Pufu (arXiv:2412.14094), Eq. (2.16) and Tables 7–9: the tabulated mixed-mass quantity has the opposite sign

## Abstract

Chester, Dempsey and Pufu impose a new localization constraint, Eq. (2.16), on the numerical bootstrap of 3d $\mathcal N=8$ ABJ(M) theory. Its left-hand side is $-\frac{64}{\pi^2c_T^2}\,\partial^4F/\partial m_+^2\partial m_-^2$, and Tables 7, 8 and 9 are captioned with exactly this expression. Every entry in those tables is positive, and so is the curve in Fig. 11(d). With the paper's convention $F=-\log Z$, which its Eq. (2.13) requires, the quantity is negative. At rank two it equals $-3/128$ for $k=1$ (Table 7 prints $3/128$) and $-3/256$ for $k=2$ (Table 8 prints $3/256$). We obtain $-3/128$ in two ways: from the paper's recursion, and from an independent Fermi-gas evaluation of the paper's matrix model, whose mixed derivative is $\pi^2/6$. At $N=3$, $k=1$, the quantity equals minus the Table 7 entry to 12 digits. At large $N$, the paper's own Fermi-gas formula gives $-1/c_T$. This agrees with the published large-$c_T$ expansion of Binder, Chester and Pufu, and with the paper's integral functional (2.17) evaluated on the tree-level supergravity correlator, which also gives $-1/c_T$. The tabulated numbers are therefore $+\frac{64}{\pi^2c_T^2}\,\partial^4F/\partial m_+^2\partial m_-^2$. The paper does not state which sign was passed to its numerical bootstrap, and we could not verify it. We make no claim that the bootstrap results change. The journal version prints the same tables.

## 1. The published equation

**Source.** S. M. Chester, R. Dempsey and S. S. Pufu, *Higher-derivative corrections in M-theory from precision numerical bootstrap*, arXiv:2412.14094v1 (the only arXiv version), published as JHEP 07 (2025) 096, DOI [10.1007/JHEP07(2025)096](https://doi.org/10.1007/JHEP07(2025)096). Equation, table and figure numbers are those of the journal version. They follow the same order as the arXiv source.

The relevant statements are:

$$c_T=\frac{64}{\pi^2}\frac{\partial^2F}{\partial m_\pm^2}\bigg|_{m_\pm=0},\qquad\text{(2.13)}$$

$$-\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}\bigg|_{m_\pm=0}=I\big[\mathcal S^i_{\mathrm{conn.}}\big],\qquad\text{(2.16)}$$

$$I[\mathcal S^i]\equiv\frac1{96}\int dR\,d\theta\,\sin\theta\left[\frac{\mathcal S^1(U,V)}{U}+\frac{\mathcal S^2(U,V)}{U^2}+\frac{V\mathcal S^3(U,V)}{U^2}\right]_{U=1+R^2-2R\cos\theta,\ V=R^2},\qquad\text{(2.17)}$$

$$\vec{\mathcal S}_{\mathrm{conn.}}=\vec{\mathcal S}-\begin{pmatrix}1&U&\frac UV&0&0&0\end{pmatrix}.\qquad\text{(2.18)}$$

- **Table 7**, caption "Exact values of $-\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}$ for the $\mathrm{ABJM}^{(\mathrm{int})}_{k=1}$ theory with $2\le N\le5$." The $N=2$ entry is $\frac{3}{128}$. The $N=3$ entry is $\frac{648-216\pi+\pi^3}{192(31-10\pi)^2}\approx0.0127130$.
- **Table 8**, the same caption for $\mathrm{ABJM}_{k=2}$. The $N=2$ entry is $\frac{3}{256}$.
- **Table 9**, the same caption for the ABJ theory $U(N+1)_2\times U(N)_{-2}$.
- **Figure 11(d)** plots the same quantity against $1/N$. In the arXiv figure file the vertical axis is labelled $-\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}$, and all exact points and Fermi-gas curves are positive. The $k=1$ curve reaches about $0.0234$ at $N=2$.

All twelve table entries are positive. Multiplied by the $c_T$ values of the paper's Table 3, they give

| $N$ | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| $c_T\times$ Table 7 ($k=1$, interacting) | $+0.500$ | $+0.598$ | $+0.662$ | $+0.708$ |
| $c_T\times$ Table 8 ($k=2$) | $+0.500$ | $+0.662$ | $+0.741$ | $+0.788$ |
| $c_T\times$ Table 9 (ABJ) | $+0.620$ | $+0.704$ | $+0.760$ | $+0.799$ |

### 1.1 Notation

- $Z(m_+,m_-)$ is the $S^3$ partition function of the theory deformed by two real masses $m_\pm$, and $F=-\log Z$ is its free energy (Section 2 explains why this is the paper's convention). The paper writes it as a matrix integral for $U(N)_k\times U(N+M)_{-k}$; at $M=0$ this is

$$Z=\int\frac{d^N\mu\,d^N\nu}{(N!)^2}\,e^{i\pi k\left[\sum_i\nu_i^2-\sum_a\mu_a^2\right]}\,\frac{\prod_{a<b}4\sinh^2[\pi(\mu_a-\mu_b)]\prod_{i<j}4\sinh^2[\pi(\nu_i-\nu_j)]}{\prod_{i,a}4\cosh[\pi(\mu_a-\nu_i+m_+/2)]\cosh[\pi(\nu_i-\mu_a+m_-/2)]}.\qquad\text{(B.9)}$$

- $c_T$ is the stress-tensor two-point coefficient, with $c_T=16$ for the free $\mathcal N=8$ theory. For $k=1$ the theory is a free sector times an interacting sector, and Table 7 refers to the interacting sector, with $c_T^{(\mathrm{int})}=c_T-16$ and $F_{\mathrm{int}}=F-F_{\mathrm{free}}$.
- $\mathcal S^i(U,V)$ are the R-symmetry components of the stress-tensor four-point function in the paper's Eq. (2.4), with cross ratios $U,V$. $I[\cdot]$ is the linear functional (2.17).
- The paper's recursion for $k=1$ is

$$Z_{1,0,N}=\frac{1}{I_{1,0,N}+I_{1,0,-N}}\left[\sum_{n=0}^{N-1}\left(i\,e^{\frac{i\pi}{2}m_+m_-}\right)^{2n+1-N}Z_{1,0,n}Z_{1,0,N-1-n}-\sum_{n=1}^{N-1}I_{1,0,2n-N}Z_{1,0,n}Z_{1,0,N-n}\right],\qquad\text{(B.1)}$$

with $I_{k,\ell,N}=e^{\frac{N\pi}{2}(m_+-m_-)}-(-1)^Ne^{\frac{2\pi i\ell}{k}}e^{\frac{N\pi}{2}(m_++m_-)}$ (B.2), $Z_{1,0,0}=1$ and $Z_{k,M,1}=[4k\cosh(\pi m_+/2)\cosh(\pi m_-/2)]^{-1}$ (B.3).
- The paper's large-$N$ formula is $Z\approx e^AC^{-1/3}\,\mathrm{Ai}\big[C^{-1/3}(N-B)\big]$ with $C=\frac{2}{\pi^2k(1+m_+^2)(1+m_-^2)}$ (B.10).

## 2. The issue

**The convention is $F=-\log Z$.** Equation (2.13) requires $\partial^2F/\partial m_\pm^2>0$, because $c_T>0$ in a unitary theory. At $N=1$, (B.3) gives $Z=[4k\cosh(\pi m_+/2)\cosh(\pi m_-/2)]^{-1}$. Then $-\log Z$ has $\partial^2/\partial m_\pm^2=\pi^2/4$ and (2.13) gives $c_T=16$, the free-theory value. The choice $F=+\log Z$ would give $c_T=-16$. The same convention reproduces the Table 3 values we checked: $64/3$ and $16(10\pi-31)/(\pi-3)$ for the interacting $k=1$ theory at $N=2,3$, and $128/3$ for $k=2$ at $N=2$. The sentence before (B.9), "The mass-deformed partition function $Z(m_\pm)\equiv-\log F(m_\pm)$", has the names interchanged; with $F=-\log Z$ it is consistent with (2.13).

**With that convention the quantity in (2.16) is negative.** The mixed derivative $\partial^4F/\partial m_+^2\partial m_-^2$ is positive in every case we computed: $\pi^2/6$ at $N=2$, $k=1$; $\pi^2/3$ at $N=2$, $k=2$; positive at $N=3$, $k=1$; and positive at large $N$. The prefactor $-64/(\pi^2c_T^2)$ is negative. Tables 7–9 and Fig. 11(d) show positive values under a caption and axis label that carry the minus sign.

## 3. Corrected form

Either the entries of Tables 7–9 and the curves of Fig. 11(d) change sign, or their caption and axis label should read $+\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}$. Explicitly, for the entries checked here:

| theory | $N$ | $-\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}$ | printed |
|---|---|---|---|
| $\mathrm{ABJM}^{(\mathrm{int})}_{k=1}$ | 2 | $-\frac{3}{128}$ | $+\frac{3}{128}$ |
| $\mathrm{ABJM}^{(\mathrm{int})}_{k=1}$ | 3 | $-\frac{648-216\pi+\pi^3}{192(31-10\pi)^2}\approx-0.0127130297$ | $+0.0127130297$ |
| $\mathrm{ABJM}_{k=2}$ | 2 | $-\frac{3}{256}$ | $+\frac{3}{256}$ |
| any, $N\to\infty$ | | $-\frac{1}{c_T}+\dots$ | positive |

The magnitudes agree with the printed entries in every case we checked. The ABJ entries of Table 9 carry the same caption and show the same pattern ($c_T$ times the entry rises from $+0.62$ towards $+1$), but we did not compute them independently.

The constraint that the bootstrap must impose, written with the sign made explicit, is

$$I\big[\mathcal S^i_{\mathrm{conn.}}\big]=-\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}\bigg|_{0}<0,\qquad\text{e.g. }I\big[\mathcal S^i_{\mathrm{conn.}}\big]=-\frac{3}{128}\ \text{for }\mathrm{ABJM}^{(\mathrm{int})}_{N=2,k=1}.$$

## 4. Derivation

### 4.1 Exact value at $N=2$, $k=1$ from the recursion

At $N=2$ the second sum in (B.1) contains only $I_{1,0,0}=1-1=0$. With $u=\pi m_+m_-/2$ and $q=i\,e^{iu}$, the first sum is $(q^{-1}+q)Z_{1,0,1}=-2\sin u\,Z_{1,0,1}$, and the denominator is $I_{1,0,2}+I_{1,0,-2}=2\cosh\pi(m_+-m_-)-2\cosh\pi(m_++m_-)=-4\sinh\pi m_+\sinh\pi m_-$. The interacting factor is $Z_{\mathrm{int}}=Z_{1,0,2}/Z_{1,0,1}=\sin u/(2\sinh\pi m_+\sinh\pi m_-)$, so

$$F_{\mathrm{int}}=\log4\pi+\log\frac{\sinh\pi m_+}{\pi m_+}+\log\frac{\sinh\pi m_-}{\pi m_-}-\log\frac{\sin u}{u}.$$

From $\log(\sinh x/x)=x^2/6+O(x^4)$, (2.13) gives $c_T^{(\mathrm{int})}=\frac{64}{\pi^2}\cdot\frac{\pi^2}{3}=\frac{64}{3}$, as in the paper's Table 3. The only term that depends on both masses is $-\log(\sin u/u)=u^2/6+u^4/180+\dots$, whose leading part is $\frac{\pi^2}{24}m_+^2m_-^2$. Hence

$$\frac{\partial^4F_{\mathrm{int}}}{\partial m_+^2\partial m_-^2}\bigg|_0=4\cdot\frac{\pi^2}{24}=\frac{\pi^2}{6},\qquad -\frac{64}{\pi^2\left(c_T^{(\mathrm{int})}\right)^2}\frac{\partial^4F_{\mathrm{int}}}{\partial m_+^2\partial m_-^2}\bigg|_0=-\frac{64\cdot9}{4096\,\pi^2}\cdot\frac{\pi^2}{6}=-\frac{3}{128}.$$

The free sector $F_{\mathrm{free}}=-\log Z_{1,0,1}$ is a sum of a function of $m_+$ and a function of $m_-$, so it has no mixed derivative.

### 4.2 Independent Fermi-gas derivation from the matrix model (B.9)

This derivation does not use (B.1).

1. **Cauchy determinant.** For any shift $c$, $\frac{\prod_{a<b}2\sinh\pi(\mu_a-\mu_b)\prod_{i<j}2\sinh\pi(\nu_i-\nu_j)}{\prod_{a,i}2\cosh\pi(\mu_a-\nu_i+c)}=\det_{a,i}\frac{1}{2\cosh\pi(\mu_a-\nu_i+c)}$. Applying it once with $c=m_+/2$ and once (with the roles of $\mu,\nu$ exchanged) with $c=m_-/2$ turns the integrand of (B.9) into $e^{i\pi k(\sum\nu^2-\sum\mu^2)}\det A\,\det B$ with $A(\mu,\nu)=\frac{1}{2\cosh\pi(\mu-\nu+m_+/2)}$ and $B(\nu,\mu)=\frac{1}{2\cosh\pi(\nu-\mu+m_-/2)}$.
2. **Fermi gas.** The identity $\frac{1}{N!}\int d^N\nu\det_{a,i}A(\mu_a,\nu_i)\det_{i,b}B(\nu_i,\mu_b)=\det_{a,b}(A\cdot B)(\mu_a,\mu_b)$ gives $Z=\frac{1}{N!}\int d^N\mu\,\det_{a,b}\rho(\mu_a,\mu_b)$, with $\rho(\mu,\mu')=e^{-i\pi k\mu^2}\int d\nu\,A(\mu,\nu)\,e^{i\pi k\nu^2}B(\nu,\mu')$. Hence $Z_{N=1}=\mathrm{Tr}\,\rho$ and $Z_{N=2}=\frac12\big[(\mathrm{Tr}\,\rho)^2-\mathrm{Tr}\,\rho^2\big]$.
3. **Operator form.** Let $\hat x,\hat p$ satisfy $[\hat x,\hat p]=i/2\pi$, so that $\langle x|p\rangle=e^{2\pi ipx}$. The Fourier identity $\frac{1}{2\cosh\pi x}=\int dp\,\frac{e^{2\pi ipx}}{2\cosh\pi p}$ gives $A=g_a(\hat p)$ and $B=g_b(\hat p)$ with $g_c(p)=\frac{e^{2\pi ipc}}{2\cosh\pi p}$, $a=m_+/2$, $b=m_-/2$. Since $e^{-i\pi k\hat x^2}\hat p\,e^{i\pi k\hat x^2}=\hat p+k\hat x$, we get $\rho=g_a(\hat Q)\,g_b(\hat P)$ with $\hat Q=\hat p+k\hat x$, $\hat P=\hat p$ and $[\hat Q,\hat P]=ik/2\pi$.
4. **Traces.** For a canonical pair with $[\hat Q,\hat P]=ik/2\pi$, $\mathrm{Tr}\,f(\hat Q)g(\hat P)=\frac1k\int f\int g$, and $\langle Q|g_b(\hat P)|Q'\rangle=\frac{1}{k}\,\frac{1}{2\cosh\pi\left(\frac{Q-Q'}{k}+b\right)}$. With $\int g_c=\frac{1}{2\cosh\pi c}$,

$$\mathrm{Tr}\,\rho=\frac{1}{4k\cosh\pi a\cosh\pi b},$$

which reproduces the base case (B.3). For $\mathrm{Tr}\,\rho^2$, change variables to $w=Q_1+Q_2$, $z=Q_1-Q_2$, use $4\cosh\pi Q_1\cosh\pi Q_2=2(\cosh\pi w+\cosh\pi z)$, and do the $w$ integral with $\int dw\,\frac{e^{2\pi iaw}}{\cosh\pi w+\cosh\pi z}=\frac{2\sin2\pi az}{\sinh\pi z\,\sinh2\pi a}$. The result is

$$\mathrm{Tr}\,\rho^2=\frac{1}{k^2}\int_{-\infty}^{\infty}dz\,\frac{\sin(2\pi az)}{8\sinh\pi z\,\sinh2\pi a\,\cosh\pi\left(\frac zk+b\right)\cosh\pi\left(\frac zk-b\right)}.$$

5. **Results at $k=1$.** The massless value is $Z_{N=2}=0.019894367886\ldots=1/(16\pi)$, to 30 digits. Dividing by the free factor $\mathrm{Tr}\,\rho$ gives an $F_{\mathrm{int}}$ that agrees with the closed form of Section 4.1 to $8\times10^{-31}$ at the three generic mass points $(m_+,m_-)=(0.3,0.7),(0.9,0.45),(1.3,0.2)$. A finite-difference mixed derivative taken directly from the integral gives $\partial^4F_{\mathrm{int}}/\partial m_+^2\partial m_-^2=1.64493406$, which is $\pi^2/6$. With $c_T^{(\mathrm{int})}=21.3333332$ the quantity in (2.16) is $-0.0234375003$, which is $-3/128$.
6. **Results at $k=2$.** Here there is no free sector, and Table 8 refers to the full theory. The same integrals with $k=2$ give $c_T=42.6666663$, matching the Table 3 value $128/3$. They also give $\partial^4F/\partial m_+^2\partial m_-^2=3.28986812$, which is $\pi^2/3$, and the quantity in (2.16) is $-0.0117187502$, which is $-3/256$. Table 8 prints $+3/256$.

### 4.3 Rank three

Evaluating (B.1) at $N=3$, $k=1$ numerically gives $c_T^{(\mathrm{int})}=46.9997871051$. This equals the Table 3 value $16(10\pi-31)/(\pi-3)$ to all digits shown. The quantity in (2.16) is $-0.0127130296951$, which is exactly minus the Table 7 entry, $0.0127130296951$. The computation uses 50-digit arithmetic, central differences and Richardson extrapolation, and it uses the closed form of Section 4.1 for the $N=2$ input. So the table has the right magnitude and the opposite sign at $N=3$ as well.

### 4.4 Large $N$ from the paper's formula (B.10)

At leading order $F=-\log Z\simeq\frac23C^{-1/2}N^{3/2}=\frac{2\pi}{3}\sqrt{\frac k2}\,N^{3/2}\sqrt{(1+m_+^2)(1+m_-^2)}$. Since $\partial_m^2\sqrt{1+m^2}\big|_0=1$, the diagonal and mixed derivatives at the origin are equal:

$$\frac{\partial^4F}{\partial m_+^2\partial m_-^2}\bigg|_0=\frac{\partial^2F}{\partial m_\pm^2}\bigg|_0=\frac{\pi^2c_T}{64}\quad\Longrightarrow\quad-\frac{64}{\pi^2c_T^2}\frac{\partial^4F}{\partial m_+^2\partial m_-^2}\bigg|_0=-\frac{1}{c_T}+\dots$$

### 4.5 The supergravity correlator gives the same sign

The right-hand side of (2.16) can be evaluated without localization. At leading order in $1/c_T$, the connected correlator is the tree-level supergravity term. Binder, Chester and Pufu (arXiv:1906.07195) write

$$\mathcal S^i_{\mathrm{conn}}(U,V)=\int\frac{ds\,dt}{(4\pi i)^2}\,U^{s/2}V^{u/2-1}\,\Gamma^2\!\left(1-\tfrac s2\right)\Gamma^2\!\left(1-\tfrac t2\right)\Gamma^2\!\left(1-\tfrac u2\right)M^i(s,t),\qquad u=4-s-t$$

(their Eq. (2.10)), with the same disconnected part as (2.18). They also give $M^i=\frac{32}{\pi^2}\frac{1}{c_T}M^i_{\mathrm{SG}}+\dots$ (their Eqs. (4.6), (4.29)), where

$$M^1_{\mathrm{SG}}=-\frac{(t-2)(u-2)}{s(s+2)}\left(\frac{4\,\Gamma\left(\frac{1-s}{2}\right)}{\sqrt\pi\,\Gamma\left(1-\frac s2\right)}-(4+s)\right)$$

(their Eq. (2.50)). The coefficient $32/\pi^2$ is fixed in that paper by the squared OPE coefficient of the stress-tensor multiplet, $\lambda^2=64/c_T>0$ (their Eq. (4.28)), which gives (4.29). For the second and third components we use the crossing images $M^2(s,t)=M^1(t,s)$ and $M^3(s,t)=M^1(u,t)$, as required by crossing symmetry of the correlator; Ref. 1 notes that the integrand of (2.17) is crossing symmetric. Two facts follow:

1. **Published relations.** Binder, Chester and Pufu define $I_{+-}[\mathcal S^i]=\int dR\,d\theta\,\sin\theta\,\mathcal S^1/U$ (their Eq. (3.36)) and derive $\frac{\partial^4\log Z}{\partial m_+^2\partial m_-^2}=\frac{\pi^2c_T^2}{2^{11}}I_{+-}[\mathcal S^i]$ (their Eq. (3.37)). They find $I_{+-}[M_{\mathrm{SG}}]=-\pi^2$ (their Eq. (4.30)). Together these give $\frac{\partial^4\log Z}{\partial m_+^2\partial m_-^2}=\frac{\pi^2c_T^2}{2^{11}}\cdot\frac{32}{\pi^2c_T}\cdot(-\pi^2)=-\frac{\pi^2}{64}c_T$. This is the leading term of their localization result, $\frac{1}{c_T^2}\frac{\partial^4\log Z}{\partial m_+^2\partial m_-^2}=-\frac{\pi^2}{64}\frac{1}{c_T}+O(c_T^{-5/3})$ (their Eq. (3.41)). With $F=-\log Z$ this is Section 4.4 again: $\partial^4F/\partial m_+^2\partial m_-^2>0$, and the left side of (2.16) is $-1/c_T$.
2. **Direct evaluation of (2.17).** We evaluated each of the three terms of (2.17) on $M_{\mathrm{SG}}$. The $(R,\theta)$ integral of $U^\alpha V^\beta$ is done in closed form, $\int_0^\infty dR\int_0^\pi d\theta\,\sin\theta\,U^\alpha V^\beta=\frac{\sqrt\pi}{2}\frac{\Gamma(\beta+\frac12)\Gamma(\alpha+\frac32)\Gamma(-\alpha-\beta-\frac12)}{\Gamma(1-\beta)\Gamma(-\alpha)\Gamma(\alpha+\beta+2)}$, which we also verified by direct quadrature. The remaining Mellin integrals are done numerically on straight contours, $(\mathrm{Re}\,s,\mathrm{Re}\,t)=(0.5,1.75)$, $(1.75,0.5)$ and $(1.75,1.75)$ for the three terms. These contours keep the poles of $M_{\mathrm{SG}}$ on the correct side. The three integrals are each $-9.86960440=-\pi^2$, so

$$c_T\,I\big[\mathcal S^i_{\mathrm{conn}}\big]=\frac{32}{\pi^2}\cdot\frac{3(-\pi^2)}{96}=-1.00000000\quad\text{at order }1/c_T.$$

This is the right-hand side of (2.16), and it agrees with the left-hand side of Section 4.4 when $F=-\log Z$. It shows that (2.16) itself is written with a consistent sign and that the tables are not.

## 5. Independent checks

| check | method | result | printed |
|---|---|---|---|
| $F$ convention | (2.13) at $N=1$ | $F=-\log Z$ gives $c_T=16$; $+\log Z$ gives $-16$ | Table 3 consistent with $-\log Z$ |
| $N=2$, $k=1$ | recursion (B.1), exact | $\partial^4F_{\mathrm{int}}=\pi^2/6$, quantity $-3/128$ | $+3/128$ |
| $N=2$, $k=1$ | Fermi gas from (B.9), numerical | $1.64493406$, quantity $-0.0234375003$ | $+3/128$ |
| $N=2$, $k=2$ | Fermi gas from (B.9), numerical | $c_T=42.6666663$, quantity $-0.0117187502$ | $+3/256$ |
| $N=3$, $k=1$ | recursion (B.1), numerical | quantity $-0.0127130296951$ | $+0.0127130296951$ |
| $N\to\infty$ | (B.10), exact | $-1/c_T$ | $c_T\times$ entry $\approx+0.5\ldots+0.8$, rising |
| $N\to\infty$ | published expansion (BCP Eq. (3.41)) | $-1/c_T$ | |
| $N\to\infty$ | functional (2.17) on supergravity | $c_T I=-1.00000000$ | |

The listings in Appendix A reproduce every row except the published expansion. Each listing runs in a few seconds on one core; the second needs about 0.3 GB of memory.

## 6. Impact

- **The record of the localization input.** Tables 7–9 and Fig. 11(d) are the paper's record of the left-hand side of its new constraint (2.16). As printed, every value has the opposite sign to the quantity defined in (2.16) with $F=-\log Z$. A reader who takes the tables at face value would impose $I[\mathcal S_{\mathrm{conn}}]=+3/128$ instead of $-3/128$ at $N=2$, $k=1$, and a positive value instead of about $-1/c_T$ at large $N$.
- **The bootstrap results.** The paper does not print the number passed to its semidefinite-programming solver or the sign convention of the integrated superconformal blocks $I[G_{\mathcal M}]$. Whether the numerics used the correct sign therefore cannot be determined from the paper. We have not verified it, and we make no claim that the published bounds or islands change. A direct test is to evaluate the implemented functional on the generalized-free-field plus tree-level supergravity correlator and confirm that it returns $-1/c_T$, as in Section 4.5.
- **Journal version.** The journal version (JHEP 07 (2025) 096) prints Tables 7, 8 and 9 with the same caption and the same positive entries, including $3/128$ and $3/256$ at $N=2$. Its Fig. 11(d) has positive tick labels. The sentence before (B.9) also still reads "$Z(m_\pm)\equiv-\log F(m_\pm)$".

## 7. References

1. S. M. Chester, R. Dempsey and S. S. Pufu, *Higher-derivative corrections in M-theory from precision numerical bootstrap*, arXiv:2412.14094; JHEP 07 (2025) 096, DOI 10.1007/JHEP07(2025)096. Eqs. (2.13), (2.16)–(2.18), (B.1)–(B.3), (B.9), (B.10); Tables 3, 7–9; Fig. 11(d).
2. D. J. Binder, S. M. Chester and S. S. Pufu, *AdS$_4$/CFT$_3$ from weak to strong string coupling*, arXiv:1906.07195; JHEP 01 (2020) 034, DOI 10.1007/JHEP01(2020)034. Mellin representation, Eq. (2.10); supergravity amplitude, Eq. (2.50); large-$c_T$ expansion, Eq. (4.6), with coefficient $32/\pi^2$, Eqs. (4.28)–(4.29); $I_{+-}$ and its relation to $\partial^4\log Z/\partial m_+^2\partial m_-^2$, Eqs. (3.36)–(3.37); large-$c_T$ localization result, Eq. (3.41); $I_{+-}[M_{\mathrm{SG}}]=-\pi^2$, Eq. (4.30). Equation numbers refer to the arXiv version.
3. A. Kapustin, B. Willett and I. Yaakov, *Exact results for Wilson loops in superconformal Chern–Simons theories with matter*, arXiv:0909.4559; JHEP 03 (2010) 089. Cited by Ref. 1 for the matrix model (B.9).
4. M. Mariño and P. Putrov, *ABJM theory as a Fermi gas*, arXiv:1110.4066; J. Stat. Mech. (2012) P03001. The Fermi-gas rewriting used in Section 4.2.
5. T. Nosaka, *Large N expansion of mass deformed ABJM matrix model: M2-instanton condensation and beyond*, arXiv:2401.11484; JHEP 03 (2024) 087. Cited by Ref. 1 as the source of the recursion (B.1).

## Appendix A. Listings

### A.1 Rank two, rank three and large $N$ (mpmath, sympy)

```python
import mpmath as mp, sympy as sp
mp.mp.dps = 30; pi = mp.pi
# (a) N = 2 Fermi gas from the matrix model (B.9): Z_2 = [(Tr rho)^2 - Tr rho^2]/2, a = m_+/2, b = m_-/2
def tr1(a, b, k): return 1/(4*k*mp.cosh(pi*a)*mp.cosh(pi*b))
def tr2(a, b, k):
    ker = (lambda z: mp.sin(2*pi*a*z)/mp.sinh(2*pi*a)) if a != 0 else (lambda z: z)
    f = lambda z: ker(z)/(8*mp.sinh(pi*z)*mp.cosh(pi*(z/k + b))*mp.cosh(pi*(z/k - b)))
    return mp.quad(f, [-mp.inf, 0, mp.inf])/k**2
def F(x, y, k):   # F = -log Z; at k = 1 the free U(1) x U(1) factor Z_1 = Tr rho is divided out
    Z = (tr1(x/2, y/2, k)**2 - tr2(x/2, y/2, k))/2
    return -mp.log(Z/tr1(x/2, y/2, 1) if k == 1 else Z)
def header(F):    # c_T = (64/pi^2) F_{++} and -(64/(pi^2 c_T^2)) F_{++--}, central differences + Richardson
    def est(h):
        D = lambda y: (F(h, y) - 2*F(0, y) + F(-h, y))/h**2
        return D(0), (D(h) - 2*D(0) + D(-h))/h**2
    (a1, b1), (a2, b2) = est(mp.mpf('0.02')), est(mp.mpf('0.01'))
    d2, mix = (4*a2 - a1)/3, (4*b2 - b1)/3
    cT = 64/pi**2*d2
    return cT, mix, -64/(pi**2*cT**2)*mix
print('Z_2(k=1) - 1/(16 pi) =', mp.nstr(tr1(0, 0, 1)**2/2 - tr2(0, 0, 1)/2 - 1/(16*pi), 3))
def Fclosed(x, y):   # log(4 pi) + log(sinh(pi x)/(pi x)) + log(sinh(pi y)/(pi y)) - log(sin(u)/u), u = pi x y/2
    u = pi*x*y/2
    return mp.log(4*pi) + mp.log(mp.sinh(pi*x)/(pi*x)) + mp.log(mp.sinh(pi*y)/(pi*y)) - mp.log(mp.sin(u)/u)
print('max |F_int - closed form| at 3 points =', mp.nstr(max(abs(F(x, y, 1) - Fclosed(x, y)) for x, y in
      [(mp.mpf('0.3'), mp.mpf('0.7')), (mp.mpf('0.9'), mp.mpf('0.45')), (mp.mpf('1.3'), mp.mpf('0.2'))]), 3))
for k in (1, 2):
    cT, mix, h = header(lambda x, y: F(x, y, k))
    print(f'N=2, k={k}: c_T = {mp.nstr(cT, 9)}, d4F/dm+^2dm-^2 = {mp.nstr(mix, 9)}, header = {mp.nstr(h, 9)}')
# (b) N = 3, k = 1 from the recursion (B.1)-(B.3); the N = 2 step is used in its closed form
def shc(x): return mp.sinh(pi*x)/(pi*x) if x != 0 else mp.mpf(1)
def snc(x): return mp.sin(x)/x if x != 0 else mp.mpf(1)
def F3(a, b):
    I = lambda N: mp.exp(N*pi/2*(a - b)) - (-1)**N*mp.exp(N*pi/2*(a + b))
    q = 1j*mp.exp(1j*pi/2*a*b)
    Z1 = 1/(4*mp.cosh(pi*a/2)*mp.cosh(pi*b/2))
    Z2 = Z1*snc(pi*a*b/2)/(4*pi*shc(a)*shc(b))
    Z3 = (q**-2*Z2 + Z1*Z1 + q**2*Z2 - I(-1)*Z1*Z2 - I(1)*Z2*Z1)/(I(3) + I(-3))
    return -mp.log(mp.re(Z3/Z1))
mp.mp.dps = 50
def est3(h):
    D = lambda y: (F3(h, y) - 2*F3(0, y) + F3(-h, y))/h**2
    return D(0), (D(h) - 2*D(0) + D(-h))/h**2
(a1, b1), (a2, b2) = est3(mp.mpf('1e-4')), est3(mp.mpf('5e-5'))
cT3 = 64/pi**2*(4*a2 - a1)/3; h3 = -64/(pi**2*cT3**2)*(4*b2 - b1)/3
print('N=3, k=1: c_T =', mp.nstr(cT3, 12), ' Table 3:', mp.nstr(16*(10*pi - 31)/(pi - 3), 12))
print('          header =', mp.nstr(h3, 12), ' Table 7 entry:', mp.nstr((648 - 216*pi + pi**3)/(192*(31 - 10*pi)**2), 12))
# (c) large N from (B.10): F ~ (2/3) C^(-1/2) N^(3/2), C = 2/(pi^2 k (1+m+^2)(1+m-^2))
x, y, k, N = sp.symbols('x y k N', positive=True)
FN = sp.Rational(2, 3)*(2/(sp.pi**2*k*(1 + x**2)*(1 + y**2)))**sp.Rational(-1, 2)*N**sp.Rational(3, 2)
d2 = sp.diff(FN, x, 2).subs({x: 0, y: 0}); mix = sp.diff(FN, x, 2, y, 2).subs({x: 0, y: 0})
print('large N: c_T * header =', sp.simplify((64/sp.pi**2*d2)*(-64/(sp.pi**2*(64/sp.pi**2*d2)**2))*mix))
```

Output:

```
Z_2(k=1) - 1/(16 pi) = -3.08e-33
max |F_int - closed form| at 3 points = 7.89e-31
N=2, k=1: c_T = 21.3333332, d4F/dm+^2dm-^2 = 1.64493406, header = -0.0234375003
N=2, k=2: c_T = 42.6666663, d4F/dm+^2dm-^2 = 3.28986812, header = -0.0117187502
N=3, k=1: c_T = 46.9997871051  Table 3: 46.9997871051
          header = -0.0127130296951  Table 7 entry: 0.0127130296951
large N: c_T * header = -1
```

### A.2 The functional (2.17) on the supergravity correlator (numpy, scipy; about 0.3 GB)

```python
import numpy as np
from scipy.special import loggamma
G = lambda z: np.exp(loggamma(z))
def J(a, b):   # int_0^inf dR int_0^pi dth sin(th) U^a V^b, U = 1 + R^2 - 2R cos(th), V = R^2
    return np.sqrt(np.pi)/2*G(b + .5)*G(a + 1.5)*G(-a - b - .5)/(G(1 - b)*G(-a)*G(a + b + 2))
def M1(s, t):  # tree-level supergravity Mellin amplitude, component 1
    u = 4 - s - t
    return -(t - 2)*(u - 2)/(s*(s + 2))*(4*G((1 - s)/2)/(np.sqrt(np.pi)*G(1 - s/2)) - (4 + s))
def term(comp, p, q, cs, ct, L=30.0, h=0.06):   # int ds dt/(4 pi i)^2 Gammas M^comp J(s/2 + p, u/2 - 1 + q)
    y = np.arange(-L, L + h/2, h); Y1, Y2 = np.meshgrid(y, y, indexing='ij')
    s, t = cs + 1j*Y1, ct + 1j*Y2; u = 4 - s - t
    M = {1: M1(s, t), 2: M1(t, s), 3: M1(u, t)}[comp]
    f = G(1 - s/2)**2*G(1 - t/2)**2*G(1 - u/2)**2*M*J(s/2 + p, u/2 - 1 + q)
    return f.sum()*h*h/(16*np.pi**2)
# weights of the three terms of (2.17): S^1/U, S^2/U^2, V S^3/U^2; contours keep the M_SG poles on the correct side
parts = [term(1, -1, 0, 0.5, 1.75), term(2, -2, 0, 1.75, 0.5), term(3, -2, 1, 1.75, 1.75)]
print('the three integrals in (2.17) for M_SG:', ', '.join('%.8f' % z.real for z in parts), '; -pi^2 = %.8f' % -np.pi**2)
print('c_T * I[S_conn] at order 1/c_T = %.8f' % (32/np.pi**2*sum(parts).real/96))
```

Output:

```
the three integrals in (2.17) for M_SG: -9.86960440, -9.86960440, -9.86960440 ; -pi^2 = -9.86960440
c_T * I[S_conn] at order 1/c_T = -1.00000000
```
