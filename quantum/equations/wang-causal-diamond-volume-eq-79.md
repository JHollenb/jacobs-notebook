# Wang (arXiv:1904.01034), Eq. (79): the volume of a small causal diamond in vacuum

## Abstract

Eq. (79) of J. Wang, *Geometry of small causal diamonds*, gives the $d$-volume of a small Alexandrov-interval causal diamond in a vacuum spacetime through relative order $l^4$. It is written in terms of the squared electric, magnetic and spatial parts $E^2$, $H^2$, $D^2$ of the Weyl tensor. Two of its coefficients are not correct. The $E^2$ polynomial $7d^3+58d^2+146d+108$ should be $7d^3+58d^2+146d+116=(d+2)(7d^2+44d+58)$, and the $H^2$ coefficient $6(d+2)(d+6)$ should be $3(d+2)(d+6)$. In four dimensions the corrected result is $V/V_{\rm flat}=1+l^4\big(\tfrac{17}{630}E^2+\tfrac{1}{210}B^2\big)+\dots$, while the printed formula gives $\tfrac{127}{4725}E^2+\tfrac{1}{105}B^2$. The $E^2$ discrepancy comes from one sign in the paper's Eq. (77). The $H^2$ discrepancy is a factor of 2 between the paper's own intermediate equations and Eq. (79). This note gives a complete derivation and checks the corrected formula in three independent ways: against exact volumes of vacuum plane waves in $d=4$ and $d=5$ (no normal coordinates), against Schwarzschild curvature data in a static and a boosted frame, and against a random five-dimensional Weyl tensor. The error of the printed formula depends on the observer. For Schwarzschild it is $0.4\%$ too low in the static frame and $13.3\%$ too high in a frame boosted at rapidity $2\ln\varphi$, where $\varphi$ is the golden ratio. For every four-dimensional vacuum plane wave it is $14.7\%$ too high.

## 1. The published equation

**Source.** J. Wang, *Geometry of small causal diamonds*, arXiv:1904.01034v2 (the latest arXiv version, whose comment reads "published version"), published as Phys. Rev. D **100**, 064020 (2019), DOI [10.1103/PhysRevD.100.064020](https://doi.org/10.1103/PhysRevD.100.064020). Equation numbers below are those of arXiv v2. Crossref metadata for the DOI lists no erratum or update. The typeset journal article could not be accessed for this note, so the statement that the journal version prints the same equation rests on the arXiv comment.

### 1.1 Notation

- $d$ is the spacetime dimension and the signature is $(-,+,\dots,+)$. The curvature convention is $R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\Gamma^a_{ce}\Gamma^e_{db}-\Gamma^a_{de}\Gamma^e_{cb}$, under which a round sphere has positive curvature.
- A timelike geodesic $\gamma$ of proper length $2l$ runs from $p$ to $q$. Its midpoint is $O$ and its unit future tangent at $O$ is $u=e_0$. The diamond is $I^+(p)\cap I^-(q)$.
- Riemann normal coordinates (RNC) $x^\mu=(t,\,r\,n^i)$ are built on an orthonormal frame $\{e_0,e_1,\dots,e_{d-1}\}$ at $O$, with $n$ a unit vector in $\mathbb R^{d-1}$. In these coordinates $p=(-l,\mathbf 0)$ and $q=(l,\mathbf 0)$.
- The frame components of the Weyl tensor at $O$ are ([W], Eq. (1))

$$E_{ij}=C_{0i0j},\qquad H_{ijk}=C_{0ijk},\qquad D_{ijkl}=C_{ijkl},$$

with spatial indices raised by $\delta_{ij}$, and $E^2=E_{ij}E_{ij}$, $H^2=H_{ijk}H_{ijk}$, $D^2=D_{ijkl}D_{ijkl}$. In vacuum $E$ is symmetric and trace-free, $H_{iki}=0$ and $\sum_iD_{ikil}=E_{kl}$.
- In $d=4$ the magnetic part is $B_{ij}=\tfrac12\epsilon_{jkl}H_{ikl}$, and in vacuum $H^2=2B^2$ and $D^2=4E^2$.
- $\Omega_{d-2}=2\pi^{(d-1)/2}/\Gamma\big(\tfrac{d-1}{2}\big)$ is the area of the unit $(d-2)$-sphere, and $V_{\rm flat}=2\Omega_{d-2}l^d/(d(d-1))$ is the volume of the diamond in flat space.

### 1.2 The equations

Eq. (79) of [W] reads

$$V^{(d)}=\frac{2\Omega_{d-2}l^d}{d(d-1)}+\Omega_{d-2}\,l^{d+4}\,\frac{(7d^3+58d^2+146d+108)E^2+6(d+2)(d+6)H^2-3(d+2)D^2/2}{90 (d-1) (d+1) (d+2) (d+3) (d+4)}+O(l^{d+5}).\qquad\text{(W79)}$$

It is assembled from the cone boundaries, Eq. (74) of [W], and the volume element, Eqs. (76)–(77) of [W]:

$$\sqrt{g}=1-\frac{1}{180}C^{\gamma}{}_{\mu}{}^{\alpha}{}_{\nu}C_{\gamma\rho\alpha\sigma}x^\mu x^\nu x^\rho x^\sigma,\qquad\text{(W76)}$$

$$\sqrt{g}=1-\frac{1}{180}\Big[E^2t^4+\big(2E^{lk}D_{likj}+4H^{l}{}_{i}{}^{k}H_{(l|j|k)}+2E_{ik}E^{k}{}_{j}\big)n^in^jr^2t^2+r^4\big(E_{ij}E_{lk}-2H_{i}{}^{m}{}_{j}H_{lmk}+D^{m}{}_{i}{}^{n}{}_{j}D_{mlnk}\big)n^in^jn^ln^k\Big].\qquad\text{(W77)}$$

As [W] states, (W77) keeps only the terms that survive the angular integration. The two are combined in Eq. (78) of [W], which integrates the volume element over the flat diamond with prefactor $-\tfrac1{90}$ and adds the boundary term built from Eq. (74).

## 2. The issue

1. **The $H^2$ coefficient is doubled.** Integrating Eqs. (74), (77) and (78) of [W] as printed, with the sphere averages of Eqs. (7)–(10) of [W] and its identities (11), gives $3(d+2)(d+6)H^2$ in the numerator (Sec. 4.8). (W79) prints $6(d+2)(d+6)H^2$. The direct derivation of Sec. 4 also gives $3(d+2)(d+6)$.
2. **The $E^2$ polynomial is low by 8.** The $r^2t^2$ coefficient in (W77) contains $+2E_{ik}E^k{}_j$. Expanding (W76) gives $-2E_{ik}E_{kj}$ instead (Eq. (16) below). After the angular average only the trace of the $r^2t^2$ coefficient matters, and the sign error adds $4E^2$ to that trace. This lowers the $E^2$ polynomial in the numerator of (W79) by exactly 8.

Every other input is correct. This includes the boundary, Eq. (74) of [W]; the first line of the volume element, (W76); the $t^4$ term, the $DE$ and $HH$ parts of the $r^2t^2$ term, and the $r^4$ term of (W77); and the identities (11b)–(11f) of [W].

## 3. Corrected form

**Corrected Eq. (79).**

$$\boxed{V^{(d)}=\frac{2\Omega_{d-2}l^d}{d(d-1)}+\Omega_{d-2}\,l^{d+4}\,\frac{(7d^2+44d+58)\,E^2+3(d+6)\,H^2-\tfrac32D^2}{90\,(d-1)(d+1)(d+3)(d+4)}+O(l^{d+5})}$$

Over the denominator of (W79), the numerator is $(d+2)(7d^2+44d+58)E^2+3(d+2)(d+6)H^2-\tfrac32(d+2)D^2$, with $(d+2)(7d^2+44d+58)=7d^3+58d^2+146d+116$. The common factor $d+2$ cancels.

**Four dimensions.** With $V_{\rm flat}=\tfrac{2\pi}{3}l^4$, $H^2=2B^2$ and $D^2=4E^2$,

$$\boxed{\frac{V}{V_{\rm flat}}=1+l^4\left(\frac{17}{630}E^2+\frac{1}{210}B^2\right)+\dots=1+\frac{l^4}{63}\,T_{abcd}u^au^bu^cu^d+\frac{l^4}{720}\,C_{abcd}C^{abcd}+\dots}$$

Here $T_{abcd}u^au^bu^cu^d=E^2+B^2$ is the Bel–Robinson superenergy density in the normalization of Eqs. (4)–(5) of [W], and $C_{abcd}C^{abcd}=8(E^2-B^2)$. The second form follows from $17E^2+3B^2=10(E^2+B^2)+7(E^2-B^2)$.

| $d=4$ | coefficient of $E^2l^4$ | coefficient of $B^2l^4$ |
|---|---|---|
| (W79) as printed | $127/4725$ | $1/105$ |
| Eqs. (74), (77), (78) of [W] integrated | $127/4725$ | $1/210$ |
| corrected | $17/630=127/4725+1/9450$ | $1/210$ |

## 4. Derivation

Set $l=1$ and restore it by dimensional analysis: the relative correction at this order is $l^4$ times a quadratic in the curvature. A bookkeeping parameter $\lambda$ counts one power of inverse curvature length.

### 4.1 The metric

Through quartic order in RNC the metric is ([W], Eq. (6), taken there from [B])

$$g_{ab}(x)=\eta_{ab}-\tfrac13R_{acbd}x^cx^d-\tfrac16\nabla_eR_{acbd}x^ex^cx^d+\Big(\tfrac{2}{45}R_{acgd}R^g{}_{ebf}-\tfrac1{20}\nabla_c\nabla_dR_{aebf}\Big)x^cx^dx^ex^f+O(x^5).\qquad\text{(1)}$$

In vacuum $R_{abcd}=C_{abcd}$. Write $h_2,h_3,h_4$ for the terms of order 2, 3 and 4 in $x$, and define the symmetric matrix $K_{ab}(x)=C_{acbd}x^cx^d$. Then $h_2=-\tfrac13K$, and the curvature-squared part of $h_4$ is $\tfrac{2}{45}K_a{}^gK_{gb}$.

Relative order $\lambda^4$ receives three contributions: $h_2$ at second order, $h_4$ at first order and $h_3$ at first order. The $h_3$ contribution vanishes. The map $x\mapsto-x$ sends the flat diamond to itself (exchanging $p$ and $q$) and sends $h_3$ to $-h_3$, because its components are cubic in $x$. The first-order change of the volume is linear in $h_3$, so it equals its own negative. The $\nabla\nabla C$ part of $h_4$ is treated in Sec. 4.6. Until then, $h_4$ means its curvature-squared part.

### 4.2 Splitting the volume

For each direction $n$ and time $t$, the diamond is the interval $0\le r\le\min\{r_-(t,n),r_+(t,n)\}$, where $r=r_-$ is the future light cone of $p$ and $r=r_+$ the past light cone of $q$. Write $\sqrt{-g}=1+s_2+s_4+\dots$ with $s_n=O(\lambda^n)$. Through relative order $\lambda^4$,

$$V=\int d\Omega_{d-2}\int dt\,\frac{\min(r_-,r_+)^{d-1}}{d-1}+\int_{\mathcal D_{\rm flat}}(s_2+s_4)\,d^dx,\qquad\text{(2)}$$

because products of boundary shifts with $s_2$ or $s_4$ are of higher order. Here $\mathcal D_{\rm flat}$ is the flat diamond. In vacuum $s_2=\tfrac12\eta^{ab}h_{2\,ab}=-\tfrac16R_{ab}x^ax^b=0$.

### 4.3 The cone boundaries from the world function

Synge's world function $\sigma(A,B)$ is half the squared geodesic interval from $A$ to $B$ [PPV]. It is the stationary value of $S[z]=\tfrac12\int_0^1g_{ab}(z)\dot z^a\dot z^b\,ds$ over curves with $z(0)=A$ and $z(1)=B$. Near the diamond, the boundary of $I^+(p)$ is $\{\sigma(p,x)=0\}$ and the boundary of $I^-(q)$ is $\{\sigma(x,q)=0\}$. Write $g=\eta+h$, $D=B-A$ and $z=z_0+\zeta$, with $z_0(s)=A+sD$ and $\zeta(0)=\zeta(1)=0$. Expanding $S$ gives $\sigma=\sigma_0+\sigma_2+\sigma_4+O(\lambda^6)$ with

$$\sigma_0=\tfrac12\eta_{ab}D^aD^b,\qquad\sigma_2=\tfrac12\int_0^1h_{2\,ab}(z_0)D^aD^b\,ds,\qquad\text{(3)}$$

$$\sigma_4=\tfrac12\int_0^1h_{4\,ab}(z_0)D^aD^b\,ds+\tfrac12\int_0^1J_a\zeta^a\,ds,\qquad J_a=\tfrac12\partial_ah_{2\,bc}(z_0)D^bD^c-\frac{d}{ds}\big[h_{2\,ab}(z_0)D^b\big],\qquad\eta_{ab}\ddot\zeta^b=J_a.\qquad\text{(4)}$$

The second term of $\sigma_4$ comes from the deviation of the geodesic from the straight line. To second order in $\zeta$, $S$ contains $\int J_a\zeta^a\,ds$ (after an integration by parts) and $\tfrac12\int\eta_{ab}\dot\zeta^a\dot\zeta^b\,ds$. Stationarity gives $\eta\ddot\zeta=J$, and the stationary value is $\int J\zeta-\tfrac12\int J\zeta=\tfrac12\int J\zeta$. All other cross terms are $O(\lambda^6)$.

On the lower cone put $w=1+t\in[0,1]$, so the vertex is $P=-e_0$ and a point is $x=(w-1,\,r\,n)$, with $D=x-P=(w,\,r\,n)$ and $\sigma_0=\tfrac12(r^2-w^2)$. Write $r=w(1+e_2+e_4)$ with $e_n=O(\lambda^n)$. Solving $\sigma=0$ order by order gives

$$e_2=-\frac{\sigma_2}{w^2}\Big|_{r=w},\qquad e_4=-\frac{1}{w^2}\Big[\sigma_4+w\,e_2\,\partial_r\sigma_2+\tfrac12w^2e_2^2\Big]_{r=w}.\qquad\text{(5)}$$

**Closed forms.** On $z_0=P+sD$, antisymmetry of $C$ in each pair gives $C(D,z_0,e_g,z_0)=A_g-s\,N_g$, where

$$A_g=C(D,P,e_g,P),\qquad N_a=C(e_a,D,P,D).\qquad\text{(6)}$$

Since $h_2(z)(D,D)=-\tfrac13C(D,z,D,z)$ and $C(D,z_0,D,z_0)=C(D,P,D,P)$,

$$\sigma_2=-\tfrac16\,C(D,P,D,P).\qquad\text{(7)}$$

For $J$: $\tfrac12\partial_ah_{2\,bc}(z_0)D^bD^c=-\tfrac13C(D,e_a,D,P)$, and $h_{2\,ab}(z_0)D^b=-\tfrac13\big[C(e_a,P,D,P)+s\,C(e_a,D,D,P)\big]$, whose $s$-derivative is $+\tfrac13C(D,e_a,D,P)$. Hence $J_a=-\tfrac23C(D,e_a,D,P)=-\tfrac23N_a$, which is constant along the line. Then $\zeta=\tfrac12s(s-1)\,\eta^{-1}J$, and $\tfrac12\int_0^1J\cdot\zeta\,ds=\tfrac14J\cdot J\int_0^1s(s-1)\,ds=-\tfrac{1}{24}J\cdot J=-\tfrac{1}{54}N\cdot N$. The first term of (4) is $\tfrac12\cdot\tfrac{2}{45}\int_0^1(A-sN)\cdot(A-sN)\,ds=\tfrac1{45}\big(A\cdot A-A\cdot N+\tfrac13N\cdot N\big)$. Dots are taken with $\eta$. Together,

$$\sigma_4=\frac{1}{45}\big(A\cdot A-A\cdot N\big)-\frac{1}{90}N\cdot N.\qquad\text{(8)}$$

**On the cone.** With $P=-e_0$ and $D=w\,e_0+r\,n$, the definitions give

$$A=r\,(0,\;E n),\qquad N_0=-r^2E_{nn},\qquad N_i=w\,r\,(En)_i-r^2V_i,\qquad\text{(9)}$$

where $E_{nn}=E_{ij}n^in^j$, $(En)_i=E_{ij}n^j$ and $V_i=H_{kij}n^kn^j$ (note $n\cdot V=0$). Then (7) gives $\sigma_2=-\tfrac16r^2E_{nn}$, and (5) gives

$$e_2=\tfrac16E_{nn}\qquad\text{(10)}$$

for every $w$. Inserting (9) into (8), with $A\cdot A=r^2|En|^2$, $A\cdot N=wr^2|En|^2-r^3(En)\cdot V$ and $N\cdot N=-r^4E_{nn}^2+w^2r^2|En|^2-2wr^3(En)\cdot V+r^4|V|^2$, and then into (5):

$$e_4+\tfrac{d-2}{2}e_2^2=\Big(\tfrac1{24}+\tfrac{d-2}{72}\Big)E_{nn}^2-\tfrac{1}{45}(1-w)\,|En|^2+\tfrac{1}{90}w^2\big(|En|^2+|V|^2-E_{nn}^2\big)+(\text{terms odd in }n).\qquad\text{(11)}$$

The odd terms are proportional to $(En)\cdot V$. On the upper cone ($P=+e_0$, $w=1-t$, $D=-w\,e_0+r\,n$) only those odd terms change sign. The even part of (11), without the $\tfrac{d-2}{2}e_2^2$ piece, is exactly the even part of Eq. (74) of [W] with $w=l-t$; the index pattern $H_i{}^m{}_jH_{lmk}n^in^jn^ln^k$ there is $|V|^2$.

**Sphere averages.** On $S^{d-2}$, $\langle n^in^j\rangle=\delta_{ij}/(d-1)$ and $\langle n^in^jn^kn^l\rangle=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/((d-1)(d+1))$, and odd moments vanish ([W], Eqs. (7)–(10)). The cyclic identity $H_{abc}+H_{bca}+H_{cab}=0$, squared and summed, gives $3H^2+6H_{abc}H_{bca}=0$, so $H_{abc}H_{bca}=-\tfrac12H^2$ and $H_{abc}H_{cba}=+\tfrac12H^2$. With $H_{kik}=0$ and $E$ trace-free:

$$\langle E_{nn}^2\rangle=\frac{2E^2}{(d-1)(d+1)},\qquad\langle|En|^2\rangle=\frac{E^2}{d-1},\qquad\langle|V|^2\rangle=\frac{H_{kij}H_{kij}+H_{kij}H_{jik}}{(d-1)(d+1)}=\frac{3H^2}{2(d-1)(d+1)}.$$

Hence

$$\Big\langle e_4+\tfrac{d-2}{2}e_2^2\Big\rangle(w)=\frac{(d+1)E^2+4(d+1)E^2\,w+\big(2(d-1)E^2+3H^2\big)w^2}{180\,(d-1)(d+1)},\qquad\text{in }d=4:\;\;E^2\Big(\frac{w^2}{450}+\frac{w}{135}+\frac{1}{540}\Big)+B^2\,\frac{w^2}{450}.\qquad\text{(12)}$$

**Boundary term.** At $r=w(1+e)$ the flat integrand $r^{d-1}/(d-1)$ has fourth-order part $w^{d-1}\big[e_4+\tfrac{d-2}{2}e_2^2\big]$, and $dt=dw$ on each cone. The two cones contribute equally, so

$$\frac{\Delta V_{\rm bdy}}{\Omega_{d-2}}=2\int_0^1w^{d-1}\Big\langle e_4+\tfrac{d-2}{2}e_2^2\Big\rangle dw=\frac{1}{90(d-1)(d+1)}\left[\frac{(d+1)(7d+2)}{d(d+2)}E^2+\frac{3}{d+2}H^2\right].\qquad\text{(13)}$$

The $E^2$ bracket is $\tfrac{d+1}{d}+4+\tfrac{2(d-1)}{d+2}=\tfrac{7d^2+9d+2}{d(d+2)}$. In $d=4$, (13) is $\Delta V_{\rm bdy}/V_{\rm flat}=E^2/36+B^2/225$.

### 4.4 The edge

The two cones meet on a $(d-2)$-surface at $t=t_*(n)$. Integrating the lower cone over $t\in[-1,0]$ and the upper cone over $[0,1]$ puts this edge at $t=0$. Near $t=0$ write $r_-\simeq1+t+a$ and $r_+\simeq1-t+b$, with $a,b=O(\lambda^2)$. Then $t_*=(b-a)/2$, and the error per unit solid angle is

$$\int_0^{t_*}\frac{r_-^{d-1}-r_+^{d-1}}{d-1}\,dt=-\tfrac14(a-b)^2+O(\lambda^6).\qquad\text{(14)}$$

By (10), $a=b=E_{nn}/6$, so the edge contributes nothing at this order.

### 4.5 The volume element

From $\sqrt{-\det(\eta+h)}=1+\tfrac12\operatorname{tr}(\eta^{-1}h)-\tfrac14\operatorname{tr}(\eta^{-1}h\,\eta^{-1}h)+\tfrac18\big[\operatorname{tr}(\eta^{-1}h)\big]^2+\dots$, with $\operatorname{tr}(\eta^{-1}h_2)=0$, $\eta^{-1}h_2=-\tfrac13K$ and $\eta^{-1}h_4=\tfrac2{45}K^2$, it follows that

$$\sqrt{-g}=1+\frac{1}{45}\operatorname{tr}K^2-\frac{1}{36}\operatorname{tr}K^2=1-\frac{1}{180}\operatorname{tr}K^2,\qquad\operatorname{tr}K^2=K^a{}_bK^b{}_a=C^{\gamma}{}_{\mu}{}^{\alpha}{}_{\nu}C_{\gamma\rho\alpha\sigma}x^\mu x^\nu x^\rho x^\sigma.\qquad\text{(15)}$$

This is (W76). With $x=t\,e_0+r\,n$, the frame components of $K$ are $K_{00}=r^2E_{nn}$, $K_{0i}=-rt\,(En)_i+r^2V_i$ and $K_{ij}=t^2E_{ij}-rt\,(H_{ijk}+H_{jik})n^k+r^2D_{ikjl}n^kn^l$, and $\operatorname{tr}K^2=K_{00}^2-2K_{0i}K_{0i}+K_{ij}K_{ij}$. The $t^4$ coefficient is $E^2$. The $t^3r$ and $tr^3$ terms are odd in $n$. The other two are

$$t^2r^2:\quad Q_{ij}n^in^j,\qquad Q_{ij}=2E_{kl}D_{kilj}-2E_{ik}E_{kj}+2H_{kli}H_{klj}+2H_{kli}H_{lkj},\qquad\text{(16)}$$

$$r^4:\quad\big(E_{ij}E_{kl}-2H_{imj}H_{kml}+D_{minj}D_{mknl}\big)n^in^jn^kn^l.\qquad\text{(17)}$$

The $-2E_{ik}E_{kj}$ in (16) comes from $-2K_{0i}K_{0i}$; the minus sign is the Lorentzian sign of the mixed components. The trace is $\operatorname{tr}Q=2E^2-2E^2+2H^2+H^2=3H^2$, using $\sum_iD_{kili}=E_{kl}$ and $H_{kli}H_{lki}=\tfrac12H^2$. The averages $E_{ij}E_{kl}\delta^{(4)}_{ijkl}=2E^2$, $H_{imj}H_{kml}\delta^{(4)}_{ijkl}=\tfrac32H^2$ and $D_{minj}D_{mknl}\delta^{(4)}_{ijkl}=\tfrac32D^2+E^2$ (Eqs. (11c)–(11f) of [W]; the last uses the cyclic identity of $D$ the same way as for $H$) give

$$\langle(17)\rangle=\frac{3E^2-3H^2+\tfrac32D^2}{(d-1)(d+1)}.\qquad\text{(18)}$$

The flat-diamond moments per unit solid angle and per half are Beta integrals:

$$\int_0^1\!dt\int_0^{1-t}\!dr\,r^{d-2}\,\{t^4,\;t^2r^2,\;r^4\}=\left\{\frac{24}{d(d-1)(d+1)(d+2)(d+3)(d+4)},\;\frac{2}{(d+1)(d+2)(d+3)(d+4)},\;\frac{1}{(d+3)(d+4)}\right\}.\qquad\text{(19)}$$

With $\langle Q_{ij}n^in^j\rangle=\operatorname{tr}Q/(d-1)$ and a factor 2 for the two halves,

$$\frac{\Delta V_{\rm vol}}{\Omega_{d-2}}=-\frac{1}{90}\left[\frac{24\,E^2}{d(d-1)(d+1)(d+2)(d+3)(d+4)}+\frac{6\,H^2}{(d-1)(d+1)(d+2)(d+3)(d+4)}+\frac{3E^2-3H^2+\tfrac32D^2}{(d-1)(d+1)(d+3)(d+4)}\right].\qquad\text{(20)}$$

In $d=4$, (20) is $\Delta V_{\rm vol}/V_{\rm flat}=-E^2/1260+B^2/3150$.

### 4.6 The $\nabla\nabla C$ term

The term $-\tfrac1{20}\nabla_c\nabla_dC_{aebf}x^cx^dx^ex^f$ of (1) enters at first order. In $\sqrt{-g}$ it enters through half its trace, $-\tfrac1{40}\nabla_c\nabla_dR_{ef}x^cx^dx^ex^f$, which vanishes in vacuum. In the boundary it gives a linear functional of $T_{abcdef}=\nabla_a\nabla_bC_{cdef}$ at $O$ that is invariant under rotations about $u$. So it is a sum of full contractions of $T$ with $u$, $\delta_{ij}$ and, in $d=4$, $\epsilon_{ijk}$. A contraction of a Weyl index with a derivative index is a divergence, $\nabla^aC_{abcd}=0$ in vacuum, up to a commutator $[\nabla,\nabla]C$ that is quadratic in $C$. A contraction of the two derivative indices gives $\Box C$, which in vacuum is also quadratic in $C$. A contraction of Weyl indices among themselves vanishes, because $C$ is trace-free and obeys the cyclic identity. So in $d=4$ the term contributes $aE^2+bB^2+c\,E\cdot B$ with universal constants. The volume does not depend on the orientation of the frame while $E\cdot B$ is parity-odd, so $c=0$. A direct computation for Schwarzschild fixes $a=b=0$ (Sec. 5.2, Listing 4): the term gives exactly zero in the static frame, where $B=0$, and in a boosted frame, where $B\neq0$. [W] drops the term using its identity (11g). For $d\ge5$ this note relies on that identity and on the argument above; it was computed explicitly only in $d=4$.

### 4.7 Result

Adding (13), (20) and the zero edge term, and multiplying by $90(d-1)(d+1)(d+2)(d+3)(d+4)$, the $H^2$ terms give $3(d+3)(d+4)+3(d+2)-6=3(d+2)(d+6)$. The $E^2$ terms give $\big[(d+1)(7d+2)(d+3)(d+4)-24-3d(d+2)\big]/d=7d^3+58d^2+146d+116$, and the $D^2$ term is $-\tfrac32(d+2)$. This is the corrected form of Sec. 3. In $d=4$, $\big(\tfrac1{36}-\tfrac1{1260}\big)E^2+\big(\tfrac1{225}+\tfrac1{3150}\big)B^2=\tfrac{17}{630}E^2+\tfrac1{210}B^2$.

### 4.8 Where (W77) and (W79) depart

**The $t^2r^2$ term.** Compare (W77) with (16) and (17). The $t^4$ and $r^4$ terms agree, and so does the $DE$ term. In the $HH$ term, $4H^{l}{}_{i}{}^{k}H_{(l|j|k)}=2H_{lik}H_{ljk}+2H_{lik}H_{kjl}$. Since $H_{lik}=-H_{lki}$, this is $2H_{kli}H_{klj}+2H_{kli}H_{lkj}$ after renaming, which is exactly the $HH$ part of $Q_{ij}$. The $EE$ term has the opposite sign. So the $r^2t^2$ coefficient of (W77) is $\big(Q_{ij}+4E_{ik}E_{kj}\big)n^in^j$, and its trace is $4E^2+3H^2$ instead of $3H^2$. Listing 2 confirms both statements for a random Weyl tensor in $d=5$.

**The integration.** Using the trace $4E^2+3H^2$ in (20) adds $-\tfrac1{90}\cdot\tfrac{4E^2}{d-1}\cdot\tfrac{2}{(d+1)(d+2)(d+3)(d+4)}$ to $V/\Omega_{d-2}$, that is, $-8E^2$ in the numerator over $90(d-1)(d+1)(d+2)(d+3)(d+4)$. The boundary term (13) agrees with Eq. (74) of [W]. So Eqs. (74), (77) and (78) of [W] give the numerator

$$(7d^3+58d^2+146d+108)E^2+3(d+2)(d+6)H^2-\tfrac32(d+2)D^2.\qquad\text{(21)}$$

This matches (W79) in its $E^2$ and $D^2$ terms, and its $H^2$ term is half of the printed one. The printed $E^2$ polynomial is therefore what (W77) implies, and its error comes only from the sign in (W77). The printed $H^2$ coefficient follows neither from (W77) nor from (W76).

**On reading (W77).** The $HH$ term is read above with its indices in the printed order, $H^{l}{}_{i}{}^{k}=H_{lik}$. If it were instead read as $H_i{}^{lk}$, the symmetrized term would be trace-free, and integrating would give $3(d^2+8d+14)H^2$, which matches neither (W79) nor the corrected coefficient. The corrected formula does not depend on this choice, because Sec. 4.5 derives the $t^2r^2$ coefficient directly from (W76).

## 5. Independent checks

All listings are in Appendix A. They use exact rational arithmetic in SymPy, except one quadrature in mpmath, and each runs in under 5 s.

### 5.1 Exact vacuum plane waves, $d=4$ and $d=5$ (Listing 3)

This check uses neither normal coordinates nor the world-function expansion. Take the Brinkmann metric

$$ds^2=-2\,du\,dv+\sum_{i=1}^{d-2}dx_i^2+\Big(\sum_ik_ix_i^2\Big)du^2,\qquad\sum_ik_i=0,\qquad\text{(22)}$$

which is Ricci-flat with $\sqrt{-g}=1$ (the listing verifies both). Take $p=0$ and $q=(u,v,\mathbf x)=(L,L,\mathbf 0)$. The line between them is a geodesic, because $\partial_{x_i}$ of the profile vanishes on $\mathbf x=0$. Its proper length is $\tau=\sqrt2L=2l$, and its unit tangent is $e_0=(\partial_u+\partial_v)/\sqrt2$. With $e_{d-1}=(\partial_u-\partial_v)/\sqrt2$ and $e_i=\partial_{x_i}$, the frame is orthonormal on the axis.

The vector $\partial_v$ is null and parallel. Along a future causal curve $g(\partial_v,\dot z)=-\dot u\le0$, so $u$ is non-decreasing and the diamond lies in $0\le u\le L$. Parametrize causal curves by $u$. Causality, $-2v'+|\mathbf x'|^2+\mathbf x^{\sf T}K\mathbf x\le0$ with $K={\rm diag}(k_i)$, gives $v'\ge\tfrac12(|\mathbf x'|^2+\mathbf x^{\sf T}K\mathbf x)$, with equality on null curves. So the slice of $J^+(p)$ at $u=s$ is $v\ge\tfrac12\mathbf x^{\sf T}P(s)\mathbf x$, where $\mathbf x^{\sf T}P\mathbf x$ is the minimum of $\int_0^s(|\mathbf x'|^2+\mathbf x^{\sf T}K\mathbf x)\,du$ over paths from $\mathbf 0$ to $\mathbf x$. The minimizer solves $\mathbf x''=K\mathbf x$, so $P(s)={\rm diag}\big(\sqrt{k_i}\coth\sqrt{k_i}\,s\big)$ (read as $\sqrt{|k_i|}\cot\sqrt{|k_i|}\,s$ for $k_i<0$). In the same way, the slice of $J^-(q)$ is $v\le L-\tfrac12\mathbf x^{\sf T}P(L-s)\mathbf x$. The slice of the diamond at $u=s$ is therefore $\tfrac12\mathbf x^{\sf T}P(s)\mathbf x\le v\le L-\tfrac12\mathbf x^{\sf T}P(L-s)\mathbf x$. With $S=P(s)+P(L-s)$ and $\sqrt{-g}=1$, its volume is $\int d^{d-2}x\,(L-\tfrac12\mathbf x^{\sf T}S\mathbf x)_+=c_d\,L^{d/2}(\det S)^{-1/2}$, with $c_d$ independent of the profile. Therefore

$$\frac{V}{V_{\rm flat}}=\frac{\int_0^L(\det S)^{-1/2}ds}{\int_0^L\big(s(L-s)/L\big)^{(d-2)/2}ds},\qquad S_{ii}=\frac{\sqrt{k_i}\,\sinh\sqrt{k_i}L}{\sinh\sqrt{k_i}s\;\sinh\sqrt{k_i}(L-s)}.\qquad\text{(23)}$$

This holds while $|k_i|L^2$ is below the first focal point; only the small-$k$ series is needed. Expanding (23) to second order in $k$ and integrating exactly (Beta functions) gives:

- **$d=4$**, $k=(\kappa,-\kappa)$: $V/V_{\rm flat}-1=\kappa^2\tau^4/1008+O(\kappa^4\tau^8)$. In the frame above $E^2=B^2=\kappa^2/2$, and the corrected formula gives $\big(\tfrac{17}{630}+\tfrac{3}{630}\big)\tfrac{\kappa^2}{2}l^4=\kappa^2\tau^4/1008$, in agreement. (W79) gives $\tfrac{86}{75}$ times this. As a numerical cross-check, quadrature of (23) at $\tau=1$, $\kappa=10^{-3}$ gives $(V/V_{\rm flat}-1)/\kappa^2=0.000992063494$, against $1/1008=0.000992063492$.
- **$d=5$**, $k=(a,b,-a-b)$: here $E^2=(a^2+ab+b^2)/2$, $H^2=2E^2$ and $D^2=4E^2$. The exact result is $V/V_{\rm flat}-1=19\,\tau^4(a^2+ab+b^2)/18432$, which equals the corrected general-$d$ formula. (W79) gives $\tfrac{4045}{3591}=1.126$ times this.

For data with $H^2=2E^2$ and $D^2=4E^2$, as in both profiles, the corrected formula gives $V/V_{\rm flat}-1=\tfrac{d(7d+22)}{180(d+1)(d+3)}E^2l^4$. A plane wave has $E^2=B^2$ in $d=4$, so this check fixes only the sum of the $E^2$ and $B^2$ coefficients, $2/63$. Sec. 5.2 separates them.

### 5.2 Schwarzschild in a static and a boosted frame (Listings 1 and 4)

At radius $r$ in the static frame of Schwarzschild, $E=\tfrac{M}{r^3}{\rm diag}(-2,1,1)$ and $B=0$. In a frame boosted tangentially with speed $v$,

$$E'^2=\frac{6M^2}{r^6}\,\frac{1+v^2+v^4}{(1-v^2)^2},\qquad B'^2=\frac{18M^2}{r^6}\,\frac{v^2}{(1-v^2)^2},\qquad\text{(24)}$$

and $E'^2-B'^2=6M^2/r^6$ is unchanged. Listing 1 runs the whole construction of Sec. 4 in $d=4$ on the static data and on the $v=3/5$ data. These give two independent linear equations for the coefficients of $E^2$ and $B^2$, with solution $\tfrac{17}{630}$ and $\tfrac{1}{210}$. The listing then predicts the volumes for a random pure-$B$ and a random generic Weyl tensor and confirms them exactly. Listing 4 computes $\nabla\nabla{\rm Riemann}$ of Schwarzschild exactly at $r=32/7$ ($M=1$, equator), where $1-2M/r=9/16$ makes the static frame rational. It checks $R_{ab}=0$ and $\nabla\nabla R_{ab}=0$ there, and finds that the $\nabla\nabla C$ contribution to the volume is exactly zero in the static frame and at $v=3/5$. This fixes $a=b=0$ in Sec. 4.6. For any tangential boost the corrected result is

$$\frac{V}{V_{\rm flat}}-1=\frac{M^2l^4}{r^6}\,\frac{17+26v^2+17v^4}{105(1-v^2)^2},\qquad\text{while (W79) gives}\qquad\frac{M^2l^4}{r^6}\,\frac{254+524v^2+254v^4}{1575(1-v^2)^2}.\qquad\text{(25)}$$

The ratio (W79)/corrected is $254/255=0.996$ in the static frame and tends to $86/75=1.147$ as $v\to1$. A convenient exact frame in between has rapidity $2\ln\varphi$, with $\varphi=(1+\sqrt5)/2$. Then $v=\tanh(2\ln\varphi)=(\varphi^4-1)/(\varphi^4+1)=\sqrt5/3$ and $\gamma=(\varphi^2+\varphi^{-2})/2=3/2$. In units of $M^2/r^6$, $E'^2=453/8$ and $B'^2=405/8$. The corrected value is $\tfrac{743}{420}\,M^2l^4/r^6$, and (W79) gives $\tfrac{6313}{3150}\,M^2l^4/r^6$. The ratio is $12626/11145=1.133$, so the printed value is $13.3\%$ too high in this frame, against $0.4\%$ too low in the static frame.

### 5.3 A random Weyl tensor in $d=5$ (Listing 2)

In $d=5$, $E^2$, $H^2$ and $D^2$ are independent, so a single generic tensor tests all three coefficients. Listing 2 takes the Weyl part of a random algebraic curvature tensor in $d=5$. It first checks the closed forms (7)–(8) against the direct expansion (3)–(4) at random endpoints. It then computes the boundary and volume-element integrals with exact averages over $S^3$, using no averaging identities. The result is $2732777/622080$ (in units of $\Omega_3l^9$), which equals the corrected formula; (W79) gives $76234043/13063680$. The listing also integrates (W77) symbolically in $d$, reproducing (21), and verifies (16) and the relation between (W77) and (16) for the same tensor. This test uses the curvature at $O$ only, so it does not include the $\nabla\nabla C$ term.

### 5.4 Pointwise checks in $d=4$ (Listing 1)

Listing 1 also checks the Weyl identities $H^2=2B^2$, $D^2=4E^2$ and $C_{abcd}C^{abcd}=8(E^2-B^2)$; the closed forms (7)–(8) against the direct expansion (3)–(4) at random endpoints on both cones; $\sqrt{-\det g}=1-\operatorname{tr}K^2/180$ as a series at random points; and the $d=4$ form of (12) for a random generic tensor.

## 6. Impact

- (W79) is the only formula for the diamond volume $V^{(d)}$ in [W]. Table II of [W] lists edge areas and maximal-slice volumes, which are separate computations and are not examined here. The order-$l^2$ term, which involves only the Ricci tensor [GS], is unaffected, as are the non-vacuum results of [W].
- In $d=4$ the printed $B^2$ coefficient is twice the correct one, and the printed $E^2$ coefficient is $254/255$ of the correct one. The relative error therefore depends on the Weyl data seen by the observer $u$. It runs from $-0.4\%$ for purely electric data to $+100\%$ for purely magnetic data. It is $+14.7\%$ for every four-dimensional vacuum plane wave, and indeed for any data with $E^2=B^2$, and $+12.6\%$ for the five-dimensional plane wave of Sec. 5.1.
- [W] names the causal set approach to quantum gravity as a direct application. Any estimate of curvature from interval volumes that uses (W79) weights the magnetic part of the Weyl tensor by a factor of 2 too much in $d=4$. The covariant form of Sec. 3, $\tfrac{l^4}{63}T_{abcd}u^au^bu^cu^d+\tfrac{l^4}{720}C_{abcd}C^{abcd}$, separates the observer-dependent superenergy from the invariant $C_{abcd}C^{abcd}$.

## 7. References

- [W] J. Wang, *Geometry of small causal diamonds*, Phys. Rev. D **100**, 064020 (2019), DOI [10.1103/PhysRevD.100.064020](https://doi.org/10.1103/PhysRevD.100.064020), [arXiv:1904.01034v2](https://arxiv.org/abs/1904.01034v2).
- [GS] G. W. Gibbons and S. N. Solodukhin, *The geometry of small causal diamonds*, Phys. Lett. B **649**, 317–324 (2007), DOI [10.1016/j.physletb.2007.03.068](https://doi.org/10.1016/j.physletb.2007.03.068), [arXiv:hep-th/0703098](https://arxiv.org/abs/hep-th/0703098).
- [B] L. Brewin, *Riemann normal coordinate expansions using Cadabra*, Class. Quantum Grav. **26**, 175017 (2009), DOI [10.1088/0264-9381/26/17/175017](https://doi.org/10.1088/0264-9381/26/17/175017), [arXiv:0903.2087](https://arxiv.org/abs/0903.2087).
- [PPV] E. Poisson, A. Pound and I. Vega, *The motion of point particles in curved spacetime*, Living Rev. Relativ. **14**, 7 (2011), DOI [10.12942/lrr-2011-7](https://doi.org/10.12942/lrr-2011-7), [arXiv:1102.0529](https://arxiv.org/abs/1102.0529).

## Appendix A. Listings

Requirements: Python 3 with SymPy (Listing 3 also uses mpmath, a SymPy dependency). Each listing prints its checks and ends with `ALL PASS`.

### A.1 Listing 1: the derivation of Sec. 4 in $d=4$, with Schwarzschild and random Weyl data

```python
# Listing 1. Causal-diamond volume in 4D vacuum by the world-function route, exact arithmetic (Sec. 4).
import itertools as it, random, time
import sympy as sp
T0 = time.time(); R = sp.Rational; rng = random.Random(7)
eta = [-1, 1, 1, 1]; I4 = range(4); Q4 = list(it.product(I4, repeat=4))
def rand_tl():                                   # random symmetric traceless 3x3 matrix
    m = sp.Matrix(3, 3, lambda i, j: R(rng.randint(-5, 5), rng.randint(1, 3)))
    m = (m + m.T)/2; return m - m.trace()/3*sp.eye(3)
def weyl(E, B):        # C_0i0j = E_ij, C_0ijk = eps_jkl B_il, C_ijkl = -eps_ijm eps_kln E_mn
    lc = sp.LeviCivita; C = {k: 0 for k in Q4}
    for i, j in it.product(range(3), repeat=2):
        C[0,i+1,0,j+1] = C[i+1,0,j+1,0] = E[i,j]; C[i+1,0,0,j+1] = C[0,i+1,j+1,0] = -E[i,j]
        for k in range(3):
            h = sum(lc(j,k,l)*B[i,l] for l in range(3))
            C[0,i+1,j+1,k+1] = C[j+1,k+1,0,i+1] = h; C[i+1,0,j+1,k+1] = C[j+1,k+1,i+1,0] = -h
            for l in range(3):
                C[i+1,j+1,k+1,l+1] = -sum(lc(i,j,m)*lc(k,l,q)*E[m,q] for m in range(3) for q in range(3))
    return C
def is_weyl(C):
    ok = all(C[a,b,c,d] == -C[b,a,c,d] == C[c,d,a,b] and C[a,b,c,d]+C[a,c,d,b]+C[a,d,b,c] == 0 for a,b,c,d in Q4)
    return ok and all(sum(eta[a]*C[a,b,a,d] for a in I4) == 0 for b, d in it.product(I4, repeat=2))
def Cf(C, X, Y, Z, W): return sum(v*X[a]*Y[b]*Z[c]*W[d] for (a,b,c,d), v in C.items() if v != 0)
dot = lambda X, Y: sum(eta[a]*X[a]*Y[a] for a in I4)
e = [[int(a == b) for a in I4] for b in I4]
def h2(C, x): return [[-R(1,3)*Cf(C, e[a], x, e[b], x) for b in I4] for a in I4]
def h4(C, x):
    M = [[Cf(C, e[a], x, e[g], x) for g in I4] for a in I4]
    return [[R(2,45)*sum(eta[g]*M[a][g]*M[b][g] for g in I4) for b in I4] for a in I4]
s, s1 = sp.symbols('s s1')
def sigma_direct(C, P, X):   # sigma_2, sigma_4 from Eqs. (3)-(4): straight line plus deviation
    D = [X[a]-P[a] for a in I4]; z = [P[a]+s*D[a] for a in I4]
    H2, H4 = h2(C, z), h4(C, z)
    sig2 = sp.integrate(sp.expand(sum(H2[a][b]*D[a]*D[b] for a, b in it.product(I4, repeat=2))), (s, 0, 1))/2
    sig4a = sp.integrate(sp.expand(sum(H4[a][b]*D[a]*D[b] for a, b in it.product(I4, repeat=2))), (s, 0, 1))/2
    Y = sp.symbols('Y0:4'); hY = h2(C, Y)
    J = [sp.expand(R(1,2)*sum(sp.diff(hY[b][c], Y[a])*D[b]*D[c] for b, c in it.product(I4, repeat=2)).subs(dict(zip(Y, z)))
                   - sp.diff(sum(H2[a][b]*D[b] for b in I4), s)) for a in I4]
    zeta = []
    for a in I4:                                  # eta_ab zeta''^b = J_a, zeta(0) = zeta(1) = 0
        F = sp.integrate(sp.integrate(eta[a]*J[a].subs(s, s1), (s1, 0, s)), s)
        F = F - F.subs(s, 0); zeta.append(sp.expand(F - s*F.subs(s, 1)))
    sig4b = sp.integrate(sp.expand(sum(J[a]*zeta[a] for a in I4)), (s, 0, 1))/2
    return sig2, sig4a + sig4b
def sigma_closed(C, P, X):                        # closed forms, Eqs. (7)-(8)
    D = [X[a]-P[a] for a in I4]
    A = [Cf(C, D, P, e[g], P) for g in I4]; N = [Cf(C, e[a], D, P, D) for a in I4]
    return -Cf(C, D, P, D, P)/6, dot(A, A)/45 - dot(A, N)/45 + dot(N, N)/135 - dot(N, N)/54
w, r, t, lam = sp.symbols('w r t lam'); n = sp.symbols('n1:4')
def avg(expr):                                    # exact average over the unit 2-sphere
    out = 0
    for mon, co in sp.Poly(sp.expand(expr), *n).terms():
        if all(k % 2 == 0 for k in mon):
            out += co*sp.prod([sp.factorial2(k-1) for k in mon])/sp.factorial2(sum(mon)+1)
    return sp.expand(out)
def volume(C):
    cones = {}
    for name, P, x in (('lower', [-1,0,0,0], [w-1]+[r*v for v in n]), ('upper', [1,0,0,0], [1-w]+[r*v for v in n])):
        s2, s4 = [sp.expand(q) for q in sigma_closed(C, P, x)]
        e2 = sp.expand(-s2.subs(r, w)/w**2)
        e4 = sp.expand(-(s4.subs(r, w) + w*e2*sp.diff(s2, r).subs(r, w) + w**2*e2**2/2)/w**2)
        cones[name] = (avg(e4 + e2**2), e2)
    bdy = 6*sp.integrate(w**3*(cones['lower'][0] + cones['upper'][0]), (w, 0, 1))   # 4 pi/(2 pi/3) x (both cones)
    edge = -12*avg((cones['lower'][1]-cones['upper'][1]).subs(w, 1)**2)/4
    x = [t] + [r*v for v in n]; K = [[Cf(C, e[a], x, e[g], x) for g in I4] for a in I4]
    Q1 = sp.expand(sum(eta[a]*eta[g]*K[a][g]**2 for a, g in it.product(I4, repeat=2)))
    vol = 12*sp.integrate(sp.integrate(avg(-Q1/180)*r**2, (r, 0, 1-t)), (t, 0, 1))  # 2 halves x 4 pi / (2 pi/3)
    return sp.expand(bdy), sp.expand(edge), vol, cones['lower'][0]
res = {}
E, B = rand_tl(), rand_tl(); C = weyl(E, B)
E2 = sum(v**2 for v in E); B2 = sum(v**2 for v in B)
H2 = sum(C[0,i,j,k]**2 for i, j, k in it.product(range(1,4), repeat=3))
D2 = sum(C[i,j,k,l]**2 for i, j, k, l in it.product(range(1,4), repeat=4))
CC = sum(eta[a]*eta[b]*eta[c]*eta[d]*v**2 for (a,b,c,d), v in C.items())
res['Weyl symmetries; H^2 = 2B^2, D^2 = 4E^2, C.C = 8(E^2-B^2)'] = is_weyl(C) and H2 == 2*B2 and D2 == 4*E2 and CC == 8*(E2-B2)
ok = True
for P in ([-1,0,0,0], [1,0,0,0]):                 # closed form = direct expansion at random endpoints
    for _ in range(3):
        X = [R(rng.randint(-9, 9), rng.randint(1, 5)) for _ in I4]
        d_, c_ = sigma_direct(C, P, X), sigma_closed(C, P, X); ok &= (d_[0] == c_[0] and d_[1] == c_[1])
res['sigma_2, sigma_4 closed forms (7)-(8) = direct expansion (3)-(4)'] = ok
ok = True
for _ in range(3):                                # sqrt(-det g) = 1 - Q/180 + O(lam^5) at random points
    x = [R(rng.randint(-9, 9), rng.randint(1, 5)) for _ in I4]
    G = sp.Matrix(4, 4, lambda a, b: (eta[a] if a == b else 0) + lam**2*h2(C, x)[a][b] + lam**4*h4(C, x)[a][b])
    ser = sp.series(sp.sqrt(-G.det()), lam, 0, 5).removeO()
    K = [[Cf(C, e[a], x, e[g], x) for g in I4] for a in I4]
    ok &= sp.expand(ser - 1 + lam**4*sum(eta[a]*eta[g]*K[a][g]**2 for a, g in it.product(I4, repeat=2))/180) == 0
res['volume element sqrt(-g) = 1 - tr K^2/180, Eq. (15)'] = ok
print('pointwise checks %.1f s' % (time.time()-T0))
def boosted_EB(v):        # Schwarzschild Weyl data E = diag(-2,1,1), B = 0 (units M/r^3), boosted along e_2 at speed v
    C0 = weyl(sp.diag(-2, 1, 1), sp.zeros(3)); g_ = 1/sp.sqrt(1 - v**2)
    L = [[g_, 0, g_*v, 0], [0, 1, 0, 0], [g_*v, 0, g_, 0], [0, 0, 0, 1]]     # rows: new frame vectors
    C1 = {k: sum(L[k[0]][a]*L[k[1]][b]*L[k[2]][c]*L[k[3]][d]*C0[a,b,c,d] for a,b,c,d in Q4 if C0[a,b,c,d] != 0) for k in Q4}
    E = sp.Matrix(3, 3, lambda i, j: sp.simplify(C1[0,i+1,0,j+1]))
    B = sp.Matrix(3, 3, lambda i, j: sp.simplify(sum(sp.LeviCivita(j,k,l)*C1[0,i+1,k+1,l+1] for k in range(3) for l in range(3))/2))
    return E, B
out = {}
cases = {'Schwarzschild static': (sp.diag(-2, 1, 1), sp.zeros(3)), 'Schwarzschild boosted v=3/5': boosted_EB(R(3,5)),
         'pure B (random)': (sp.zeros(3), rand_tl()), 'generic (random)': (E, B)}
for name, (Ee, Bb) in cases.items():
    out[name] = (sum(v**2 for v in Ee), sum(v**2 for v in Bb)) + volume(weyl(Ee, Bb))
    print(name, ': E2 =', out[name][0], 'B2 =', out[name][1], '| boundary', out[name][2], 'edge', out[name][3], 'vol.el.', out[name][4], ' %.1f s' % (time.time()-T0))
st, bo = out['Schwarzschild static'], out['Schwarzschild boosted v=3/5']
ab, av = st[2]/st[0], st[4]/st[0]                                  # static frame: B = 0 isolates alpha
bb, bv = (bo[2] - ab*bo[0])/bo[1], (bo[4] - av*bo[0])/bo[1]        # boosted frame then gives beta
alpha, beta = ab + av, bb + bv
print('boundary', ab, bb, ' volume element', av, bv, ' total', alpha, beta)
res['boosted Schwarzschild: E^2 = 6(1+v^2+v^4)/(1-v^2)^2, B^2 = 18 v^2/(1-v^2)^2 at v = 3/5'] = (bo[0], bo[1]) == (R(2793,128), R(2025,128))
res['Eq. (12) for random generic data'] = sp.expand(out['generic (random)'][5] - (E2*(w**2/450 + w/135 + R(1,540)) + B2*w**2/450)) == 0
res['pieces 1/36, 1/225, -1/1260, 1/3150; edge 0'] = (ab, bb, av, bv) == (R(1,36), R(1,225), R(-1,1260), R(1,3150)) and all(o[3] == 0 for o in out.values())
res['total 17/630, 1/210; held-out pure-B and generic tensors agree'] = (alpha, beta) == (R(17,630), R(1,210)) and \
    all(o[2] + o[4] == alpha*o[0] + beta*o[1] for k, o in out.items() if 'random' in k)
for k, v in res.items(): print(k, ':', v)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time()-T0))
```

### A.2 Listing 2: general $d$, the published inputs integrated, and an exact $d=5$ test

```python
# Listing 2. General-d coefficient, the published Eqs. (74) and (77) integrated, and an exact d = 5 test (Secs. 4, 5.3).
import itertools as it, random, time
import sympy as sp
T0 = time.time(); R = sp.Rational; res = {}
d, w, t, r, E2, H2, D2 = sp.symbols('d w t r E2 H2 D2', positive=True)
A2, A4 = 1/(d-1), 1/((d-1)*(d+1))               # <n n> and <n n n n> on S^(d-2)
def total(trace_t2r2, boundary_even):           # relative-order l^4 volume over Omega_{d-2}, as in Eq. (79)
    bdy = 2*sp.integrate(w**(d-1)*boundary_even, (w, 0, 1), conds='none')
    mom = lambda a, b: sp.integrate(t**a*(1-t)**(d-1+b)/(d-1+b), (t, 0, 1), conds='none')
    r4 = (2*E2 - 3*H2 + R(3,2)*D2 + E2)*A4        # <(EE - 2HH + DD) n^4>
    vol = -R(2,180)*(E2*mom(4, 0) + trace_t2r2*A2*mom(2, 2) + r4*mom(0, 4))
    return sp.simplify(bdy + vol)
# boundary average <e4 + (d-2)/2 e2^2>(w), Eq. (12); its integrand is the even part of the published Eq. (74)
Enn2, En2, V2 = 2*E2*A4, E2*A2, R(3,2)*H2*A4
bnd = (R(1,24) + (d-2)/72)*Enn2 - (1-w)*En2/45 + w**2*(-Enn2 + En2 + V2)/90
den = 90*(d-1)*(d+1)*(d+2)*(d+3)*(d+4)
corr = sp.expand(sp.simplify(total(3*H2, bnd)*den))
wang_inputs = sp.expand(sp.simplify(total(4*E2 + 3*H2, bnd)*den))      # published Eq. (77): trace 4E^2 + 3H^2
wang79 = (7*d**3 + 58*d**2 + 146*d + 108)*E2 + 6*(d+2)*(d+6)*H2 - R(3,2)*(d+2)*D2
target = (d+2)*(7*d**2 + 44*d + 58)*E2 + 3*(d+2)*(d+6)*H2 - R(3,2)*(d+2)*D2
print('corrected numerator   :', sp.collect(corr, [E2, H2, D2], sp.factor))
print('Eqs. (74)+(77) give   :', sp.collect(wang_inputs, [E2, H2, D2], sp.factor))
print('printed Eq. (79) minus Eqs. (74), (77), (78):', sp.factor(sp.expand(wang79 - wang_inputs)))
res['corrected general-d numerator'] = sp.expand(corr - target) == 0
res['Eqs. (74), (77), (78) integrated reproduce Eq. (79) except H^2; printed H^2 coefficient is twice theirs'] = sp.expand(wang79 - wang_inputs - 3*(d+2)*(d+6)*H2) == 0
B2 = sp.symbols('B2', positive=True); Vf = 2/(d*(d-1))
rel = lambda num: sp.expand((num/den/Vf).subs({d: 4, H2: 2*B2, D2: 4*E2}))
print('d=4 relative: corrected', rel(target), '| printed', rel(wang79))
res['d=4: 17/630, 1/210 (corrected); 127/4725, 1/105 (printed)'] = rel(target) == R(17,630)*E2 + B2/210 and rel(wang79) == R(127,4725)*E2 + B2/105
# ---- exact d = 5 test with a random Weyl tensor: no averaging identities used
rng = random.Random(5); dim = 5; Nd = range(dim); et = [-1] + [1]*(dim-1); QN = list(it.product(Nd, repeat=4))
def sym(): m = [[R(rng.randint(-3, 3), rng.randint(1, 2)) for _ in Nd] for _ in Nd]; return [[m[a][b] + m[b][a] for b in Nd] for a in Nd]
hs = [(sym(), sym()) for _ in range(2)]
Rm = {(a,b,c,e): sum(h[a][c]*k[b][e] + h[b][e]*k[a][c] - h[a][e]*k[b][c] - h[b][c]*k[a][e] for h, k in hs) for a,b,c,e in QN}
g = [[et[a]*(a == b) for b in Nd] for a in Nd]
Ric = [[sum(et[p]*Rm[p,a,p,b] for p in Nd) for b in Nd] for a in Nd]; Rs = sum(et[a]*Ric[a][a] for a in Nd)
C = {(a,b,c,e): Rm[a,b,c,e] - R(1, dim-2)*(g[a][c]*Ric[b][e] - g[a][e]*Ric[b][c] - g[b][c]*Ric[a][e] + g[b][e]*Ric[a][c])
     + Rs/((dim-1)*(dim-2))*(g[a][c]*g[b][e] - g[a][e]*g[b][c]) for a,b,c,e in QN}
res['d=5 tensor is Weyl'] = all(sum(et[p]*C[p,b,p,e] for p in Nd) == 0 for b, e in it.product(Nd, repeat=2)) and all(C[a,b,c,e] + C[a,c,e,b] + C[a,e,b,c] == 0 for a,b,c,e in QN)
# t^2 r^2 coefficient of the volume element: expansion of Eq. (15) vs Eq. (16) vs the published Eq. (77), read as printed
Sp = range(dim-1); Ec = lambda i, j: C[0,i+1,0,j+1]; Hc = lambda i, j, k: C[0,i+1,j+1,k+1]; Dc = lambda i, j, k, l: C[i+1,j+1,k+1,l+1]
tt = sp.symbols('tt'); nv = sp.symbols('m1:%d' % dim); xx = [tt] + list(nv)
Kx = [[sum(C[a,m,q,v]*xx[m]*xx[v] for m in Nd for v in Nd) for q in Nd] for a in Nd]
t2r2 = sp.Poly(sp.expand(sum(et[a]*et[q]*Kx[a][q]**2 for a in Nd for q in Nd)), tt).as_dict().get((2,), 0)
form = lambda Q: sp.expand(sum(Q(i, j)*nv[i]*nv[j] for i in Sp for j in Sp))
Q16 = lambda i, j: (2*sum(Ec(k,l)*Dc(k,i,l,j) for k in Sp for l in Sp) - 2*sum(Ec(i,k)*Ec(k,j) for k in Sp)
                    + 2*sum(Hc(k,l,i)*Hc(k,l,j) + Hc(k,l,i)*Hc(l,k,j) for k in Sp for l in Sp))
Q77 = lambda i, j: (2*sum(Ec(l,k)*Dc(l,i,k,j) for k in Sp for l in Sp) + 4*sum(Hc(l,i,k)*(Hc(l,j,k) + Hc(k,j,l))/2 for k in Sp for l in Sp)
                    + 2*sum(Ec(i,k)*Ec(k,j) for k in Sp))
EE = lambda i, j: 4*sum(Ec(i,k)*Ec(k,j) for k in Sp)
h2v_ = sum(Hc(i,j,k)**2 for i in Sp for j in Sp for k in Sp); e2v_ = sum(Ec(i,j)**2 for i in Sp for j in Sp)
res['d=5: t^2 r^2 term of Eq. (15) = Eq. (16), trace 3H^2'] = sp.expand(t2r2 - form(Q16)) == 0 and sum(Q16(i, i) for i in Sp) == 3*h2v_
res['d=5: published Eq. (77) t^2 r^2 term minus Eq. (16) = 4 E_ik E_kj n^i n^j (trace 4E^2)'] = sp.expand(form(Q77) - form(Q16) - form(EE)) == 0 and sum(EE(i, i) for i in Sp) == 4*e2v_
Cf = lambda X, Y, Z, W: sum(v*X[a]*Y[b]*Z[c]*W[e] for (a,b,c,e), v in C.items() if v != 0)
dot = lambda X, Y: sum(et[a]*X[a]*Y[a] for a in Nd); ev = [[int(a == b) for a in Nd] for b in Nd]
s, s1 = sp.symbols('s s1')
def h2(x): return [[-R(1,3)*Cf(ev[a], x, ev[b], x) for b in Nd] for a in Nd]
def h4(x):
    M = [[Cf(ev[a], x, ev[q], x) for q in Nd] for a in Nd]
    return [[R(2,45)*sum(et[q]*M[a][q]*M[b][q] for q in Nd) for b in Nd] for a in Nd]
def sigma_direct(P, X):
    D = [X[a]-P[a] for a in Nd]; z = [P[a] + s*D[a] for a in Nd]; H2_, H4_ = h2(z), h4(z)
    sig2 = sp.integrate(sp.expand(sum(H2_[a][b]*D[a]*D[b] for a in Nd for b in Nd)), (s, 0, 1))/2
    sig4 = sp.integrate(sp.expand(sum(H4_[a][b]*D[a]*D[b] for a in Nd for b in Nd)), (s, 0, 1))/2
    Y = sp.symbols('Y0:%d' % dim); hY = h2(Y)
    J = [sp.expand(R(1,2)*sum(sp.diff(hY[b][c], Y[a])*D[b]*D[c] for b in Nd for c in Nd).subs(dict(zip(Y, z))) - sp.diff(sum(H2_[a][b]*D[b] for b in Nd), s)) for a in Nd]
    for a in Nd:
        F = sp.integrate(sp.integrate(et[a]*J[a].subs(s, s1), (s1, 0, s)), s); F = F - F.subs(s, 0)
        sig4 += sp.integrate(sp.expand(J[a]*(F - s*F.subs(s, 1))), (s, 0, 1))/2
    return sig2, sig4
def sigma_closed(P, X):
    D = [X[a]-P[a] for a in Nd]; A = [Cf(D, P, ev[q], P) for q in Nd]; N = [Cf(ev[a], D, P, D) for a in Nd]
    return -Cf(D, P, D, P)/6, dot(A, A)/45 - dot(A, N)/45 + dot(N, N)/135 - dot(N, N)/54
ok = True
for _ in range(2):
    X = [R(rng.randint(-9, 9), rng.randint(1, 5)) for _ in Nd]; P = [-1] + [0]*(dim-1)
    a_, b_ = sigma_direct(P, X), sigma_closed(P, X); ok &= (a_[0] == b_[0] and a_[1] == b_[1])
res['d=5: closed-form world function = direct expansion'] = ok
n = sp.symbols('n1:%d' % dim)
def avg(expr):                                   # exact average over the unit S^3
    out = 0
    for mon, co in sp.Poly(sp.expand(expr), *n).terms():
        if all(k % 2 == 0 for k in mon):
            out += co*sp.prod([sp.gamma(R(k+1, 2)) for k in mon])/sp.gamma(R(sum(mon)+dim-1, 2))*sp.gamma(R(dim-1, 2))/sp.pi**R(dim-1, 2)
    return sp.expand(out)
x = [w-1] + [r*v for v in n]; s2, s4 = [sp.expand(q) for q in sigma_closed([-1]+[0]*(dim-1), x)]
e2 = sp.expand(-s2.subs(r, w)/w**2); e4 = sp.expand(-(s4.subs(r, w) + w*e2*sp.diff(s2, r).subs(r, w) + w**2*e2**2/2)/w**2)
bdy5 = 2*sp.integrate(w**(dim-1)*avg(e4 + R(dim-2, 2)*e2**2), (w, 0, 1))
xx = [t] + [r*v for v in n]; K = [[Cf(ev[a], xx, ev[q], xx) for q in Nd] for a in Nd]
Q1 = sp.expand(sum(et[a]*et[q]*K[a][q]**2 for a in Nd for q in Nd))
vol5 = 2*sp.integrate(sp.integrate(avg(-Q1/180)*r**(dim-2), (r, 0, 1-t)), (t, 0, 1))
S5 = range(1, dim)
e2v = sum(C[0,i,0,j]**2 for i in S5 for j in S5); h2v = sum(C[0,i,j,k]**2 for i in S5 for j in S5 for k in S5)
d2v = sum(C[i,j,k,l]**2 for i in S5 for j in S5 for k in S5 for l in S5)
sub = {d: dim, E2: e2v, H2: h2v, D2: d2v}
print('d=5: computed', bdy5 + vol5, '| corrected formula', (target/den).subs(sub), '| printed Eq. (79)', (wang79/den).subs(sub))
res['d=5: direct computation = corrected formula, != printed'] = bdy5 + vol5 == (target/den).subs(sub) != (wang79/den).subs(sub)
for k, v in res.items(): print(k, ':', v)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time()-T0))
```

### A.3 Listing 3: exact vacuum plane waves in $d=4$ and $d=5$

```python
# Listing 3. Exact vacuum plane waves in d = 4 and d = 5 (Sec. 5.1): no normal coordinates, no world function.
import itertools as it, time
import sympy as sp, mpmath as mp
T0 = time.time(); R = sp.Rational; res = {}
def riemann(g, X):                               # R_abcd, convention R^a_bcd = d_c Gam^a_db - ...
    N = len(X); gi = g.inv()
    Gam = [[[sum(gi[a,m]*(sp.diff(g[m,b],X[c]) + sp.diff(g[m,c],X[b]) - sp.diff(g[b,c],X[m])) for m in range(N))/2 for c in range(N)] for b in range(N)] for a in range(N)]
    Rup = lambda a,b,c,d: sp.diff(Gam[a][d][b],X[c]) - sp.diff(Gam[a][c][b],X[d]) + sum(Gam[a][c][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][c][b] for e in range(N))
    return {(a,b,c,d): sp.simplify(sum(g[a,m]*Rup(m,b,c,d) for m in range(N))) for a,b,c,d in it.product(range(N), repeat=4)}
def plane_wave(ks):                              # ds^2 = -2 du dv + sum dx_i^2 + (sum k_i x_i^2) du^2
    n = len(ks); X = sp.symbols('u v x1:%d' % (n+1)); N = n + 2
    g = sp.zeros(N); g[0,1] = g[1,0] = -1; g[0,0] = sum(k*xi**2 for k, xi in zip(ks, X[2:]))
    for i in range(n): g[i+2,i+2] = 1
    Rl = riemann(g, X); at0 = {xi: 0 for xi in X}
    ricci_flat = all(sp.simplify(sum((g.inv())[a,c]*Rl[a,b,c,d] for a in range(N) for c in range(N))) == 0 for b in range(N) for d in range(N))
    s2 = 1/sp.sqrt(2); fr = [[s2, s2] + [0]*n] + [[0, 0] + [int(i == j) for j in range(n)] for i in range(n)] + [[s2, -s2] + [0]*n]
    Cfr = {idx: sp.simplify(sum(Rl[a,b,c,d].subs(at0)*fr[idx[0]][a]*fr[idx[1]][b]*fr[idx[2]][c]*fr[idx[3]][d]
                                for a,b,c,d in it.product(range(N), repeat=4) if Rl[a,b,c,d] != 0)) for idx in it.product(range(N), repeat=4)}
    S = range(1, N)
    E2 = sum(Cfr[0,i,0,j]**2 for i in S for j in S); H2 = sum(Cfr[0,i,j,k]**2 for i in S for j in S for k in S)
    D2 = sum(Cfr[i,j,k,l]**2 for i in S for j in S for k in S for l in S)
    return ricci_flat, sp.simplify(E2), sp.simplify(H2), sp.simplify(D2), fr, Cfr
s, L, y = sp.symbols('s L y', positive=True)
def exact_ratio_series(ks, order):               # V/V_flat from Eq. (23), expanded to second order in the profile
    eps, x = sp.symbols('eps x', positive=True); n = len(ks)
    phi = sp.series(sp.sqrt(y)*sp.coth(sp.sqrt(y)), y, 0, order+1).removeO()   # sqrt(y) coth sqrt(y)
    # S_i = L/(s(L-s)) * rho_i with s = L x;  1/sqrt(det S) = (s(L-s)/L)^(n/2) * prod rho_i^(-1/2)
    rho = [(1-x)*phi.subs(y, eps*k*L**2*x**2) + x*phi.subs(y, eps*k*L**2*(1-x)**2) for k in ks]
    corr = sp.expand(sp.series(sp.prod([q**R(-1,2) for q in rho]), eps, 0, order+1).removeO())
    beta = lambda p, q: sp.gamma(p+1)*sp.gamma(q+1)/sp.gamma(p+q+2)        # int_0^1 x^p (1-x)^q dx
    num = 0
    for (pe,), co in sp.Poly(corr, eps).terms():
        num += eps**pe*sum(c*beta(R(n,2)+m[0], R(n,2)) for m, c in sp.Poly(sp.expand(co), x).terms())
    return sp.simplify(num/beta(R(n,2), R(n,2)) - 1).subs(eps, 1)
# ---- d = 4: ds^2 = -2dudv + dx^2 + dy^2 + kappa (x^2 - y^2) du^2
kap, tau = sp.symbols('kappa tau', positive=True)
rf, E2, H2, D2, fr, Cfr = plane_wave([kap, -kap])
B2 = H2/2
ratio4 = sp.factor(exact_ratio_series([kap, -kap], 2))
print('d=4: Ricci-flat', rf, '| E^2 =', E2, ' B^2 =', B2, '| V/Vflat - 1 =', ratio4, '=', sp.factor(ratio4.subs(L, tau/sp.sqrt(2))))
l = tau/2
corr4, wang4 = (R(17,630)*E2 + R(1,210)*B2)*l**4, (R(127,4725)*E2 + R(1,105)*B2)*l**4
res['d=4 plane wave: kappa^2 tau^4/1008 = corrected; printed is 86/75 of it'] = rf and E2 == B2 == kap**2/2 and \
    sp.simplify(ratio4.subs(L, tau/sp.sqrt(2)) - kap**2*tau**4/1008) == 0 and sp.simplify(corr4 - kap**2*tau**4/1008) == 0 and sp.simplify(wang4/corr4) == R(86,75)
mp.mp.dps = 30
def quad(kv):                                    # exact Eq. (23) by quadrature, tau = 1
    kv = mp.mpf(kv); k = mp.sqrt(kv); Ln = 1/mp.sqrt(2)
    Sp = lambda x: k*mp.sinh(k*Ln)/(mp.sinh(k*x)*mp.sinh(k*(Ln-x))); Sm = lambda x: k*mp.sin(k*Ln)/(mp.sin(k*x)*mp.sin(k*(Ln-x)))
    return (mp.pi*Ln**2*mp.quad(lambda x: 1/mp.sqrt(Sp(x)*Sm(x)), [0, Ln])/(mp.pi/24) - 1)/kv**2
q = quad('1e-3'); print('   quadrature (V/Vflat-1)/kappa^2 at kappa=1e-3, tau=1:', mp.nstr(q, 12), ' 1/1008 =', mp.nstr(mp.mpf(1)/1008, 12))
res['d=4 quadrature'] = abs(q - mp.mpf(1)/1008) < mp.mpf('1e-8')
# ---- d = 5: ds^2 = -2dudv + dx1^2 + dx2^2 + dx3^2 + (a x1^2 + b x2^2 - (a+b) x3^2) du^2
a, b = sp.symbols('a b', positive=True); ks = [a, b, -a-b]
rf5, E25, H25, D25, _, _ = plane_wave(ks)
ratio5 = sp.factor(exact_ratio_series(ks, 2))
d = 5; den = 90*(d-1)*(d+1)*(d+2)*(d+3)*(d+4); Vflat = R(2, d*(d-1))
corr5 = ((d+2)*(7*d**2+44*d+58)*E25 + 3*(d+2)*(d+6)*H25 - R(3,2)*(d+2)*D25)/den/Vflat*l**4
wang5 = ((7*d**3+58*d**2+146*d+108)*E25 + 6*(d+2)*(d+6)*H25 - R(3,2)*(d+2)*D25)/den/Vflat*l**4
ex5 = ratio5.subs(L, tau/sp.sqrt(2))
print('d=5: Ricci-flat', rf5, '| E^2 =', sp.factor(E25), ' H^2/E^2 =', sp.simplify(H25/E25), ' D^2/E^2 =', sp.simplify(D25/E25))
print('   exact V/Vflat - 1 =', sp.factor(ex5), '| corrected:', sp.factor(corr5), '| printed / exact =', sp.simplify(wang5/ex5))
res['d=5 plane wave: exact = corrected general-d formula; printed differs'] = rf5 and sp.simplify(ex5 - corr5) == 0 and sp.simplify(wang5/ex5) != 1
for k, v in res.items(): print(k, ':', v)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time()-T0))
```

### A.4 Listing 4: Schwarzschild, the $\nabla\nabla C$ term and the boosted frames

```python
# Listing 4. Schwarzschild: the nabla-nabla-Riemann term in the static and a boosted frame, and the boosted-frame formulas (Sec. 5.2).
import itertools as it, time
import sympy as sp
T0 = time.time(); R = sp.Rational; res = {}
t, r, th, ph = X = sp.symbols('t r theta phi'); N = range(4); Q4 = list(it.product(N, repeat=4))
f = 1 - 2/r                                       # M = 1
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2); gi = g.inv()
Gam = [[[sp.cancel(sum(gi[a,m]*(sp.diff(g[m,b],X[c]) + sp.diff(g[m,c],X[b]) - sp.diff(g[b,c],X[m])) for m in N)/2) for c in N] for b in N] for a in N]
Rup = lambda a,b,c,d: sp.diff(Gam[a][d][b],X[c]) - sp.diff(Gam[a][c][b],X[d]) + sum(Gam[a][c][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][c][b] for e in N)
Rl = {(a,b,c,d): sp.cancel(sum(g[a,m]*Rup(m,b,c,d) for m in N)) for a,b,c,d in Q4}
dR = {}                                           # nabla_e R_abcd, symbolic
for e_ in N:
    for a,b,c,d in Q4:
        v = sp.diff(Rl[a,b,c,d], X[e_]) - sum(Gam[m][e_][a]*Rl[m,b,c,d] + Gam[m][e_][b]*Rl[a,m,c,d] + Gam[m][e_][c]*Rl[a,b,m,d] + Gam[m][e_][d]*Rl[a,b,c,m] for m in N)
        dR[e_,a,b,c,d] = v
pt = {r: R(32,7), th: sp.pi/2}                    # 1 - 2M/r = 9/16, so the static frame is rational
G = [[[Gam[a][b][c].subs(pt) for c in N] for b in N] for a in N]
dR0 = {k: v.subs(pt) for k, v in dR.items()}
ddR = {}                                          # nabla_f nabla_e R_abcd at the point
for f_ in N:
    for k in dR:
        e_, a, b, c, d = k; idx = [e_, a, b, c, d]
        v = sp.diff(dR[k], X[f_]).subs(pt) if f_ in (1, 2) else 0
        for slot in range(5):
            for m in N:
                j = list(idx); j[slot] = m; v -= G[m][f_][idx[slot]]*dR0[tuple(j)]
        ddR[(f_,) + k] = sp.nsimplify(v)
R0 = {k: sp.nsimplify(v.subs(pt)) for k, v in Rl.items()}
print('curvature and second derivatives at the point: %.1f s' % (time.time()-T0))
g0 = g.subs(pt); gi0 = gi.subs(pt)
res['vacuum: Ricci = 0, nabla nabla Ricci = 0'] = all(sum(gi0[a,c]*R0[a,b,c,d] for a in N for c in N) == 0 for b in N for d in N) and \
    all(sum(gi0[a,c]*ddR[f_,e_,a,b,c,d] for a in N for c in N) == 0 for f_,e_,b,d in Q4)
def frame(v):                                     # columns: e0, e1, e2, e3; boost of speed v along e_phi-hat
    gam = 1/sp.sqrt(1 - v**2); sf = sp.sqrt(1 - R(7,16)); rr = R(32,7)
    et, er, eth, eph = [1/sf, 0, 0, 0], [0, sf, 0, 0], [0, 0, 1/rr, 0], [0, 0, 0, 1/rr]
    e0 = [gam*(et[i] + v*eph[i]) for i in N]; e3 = [gam*(eph[i] + v*et[i]) for i in N]
    return [e0, er, eth, e3]
def to_frame(T, F, rank):
    out = {}
    for idx in it.product(N, repeat=rank):
        out[idx] = 0
    cur = dict(T)
    for slot in range(rank):
        new = {}
        for idx in it.product(N, repeat=rank):
            new[idx] = sum(F[idx[slot]][m]*cur[idx[:slot] + (m,) + idx[slot+1:]] for m in N if cur[idx[:slot] + (m,) + idx[slot+1:]] != 0)
        cur = new
    return {k: sp.simplify(v) for k, v in cur.items()}
eta = [-1, 1, 1, 1]; w, s = sp.symbols('w s'); n = sp.symbols('n1:4')
def avg(expr):
    out = 0
    for mon, co in sp.Poly(sp.expand(expr), *n).terms():
        if all(k % 2 == 0 for k in mon): out += co*sp.prod([sp.factorial2(k-1) for k in mon])/sp.factorial2(sum(mon)+1)
    return sp.expand(out)
def contract(T, vecs):                            # T_{i1..ik} v1^i1 ... vk^ik, last index first
    cur = T; rank = len(vecs)
    for vec in reversed(vecs):
        rank -= 1; new = {}
        for idx in it.product(N, repeat=rank):
            new[idx] = sp.expand(sum(cur[idx + (m,)]*vec[m] for m in N if cur[idx + (m,)] != 0 and vec[m] != 0))
        cur = new
    return cur[()]
def ddR_volume(Tf):
    """Contribution of -(1/20) nabla nabla R x^4 to V/V_flat - 1 (l = 1): boundary only, since its volume-element
    trace is -(1/40) nabla nabla Ricci = 0 in vacuum."""
    tot = 0
    for P in ([-1, 0, 0, 0], [1, 0, 0, 0]):
        x = [P[0]*(1 - w)] + [w*v for v in n]       # point of the flat cone at r = w
        D = [x[a] - P[a] for a in N]; z = [P[a] + s*D[a] for a in N]
        h = -R(1,20)*contract(Tf, [z, z, D, z, D, z])   # T_{cdaebf} z^c z^d D^a z^e D^b z^f
        sig4 = sp.integrate(h, (s, 0, 1))/2
        tot += 6*sp.integrate(w**3*avg(-sig4/w**2), (w, 0, 1))
    return sp.simplify(tot)
v = sp.symbols('v', positive=True)
for name, vv in (('static', 0), ('boost v=3/5', R(3,5))):
    F = frame(vv)
    Cf_ = to_frame(R0, F, 4); Tf = to_frame(ddR, F, 6)
    E2 = sum(Cf_[0,i,0,j]**2 for i in range(1,4) for j in range(1,4))
    B2 = sum((sum(sp.LeviCivita(i-1,k-1,l-1)*Cf_[k,l,0,j] for k in range(1,4) for l in range(1,4))/2)**2 for i in range(1,4) for j in range(1,4))
    F_dd = ddR_volume(Tf)
    print(name, ': E^2 r^6/M^2 =', sp.nsimplify(E2*R(32,7)**6), ' B^2 r^6/M^2 =', sp.nsimplify(B2*R(32,7)**6), ' nabla-nabla-R volume term =', F_dd, ' %.1f s' % (time.time()-T0))
    res[name + ': nabla nabla R contributes 0; E^2, B^2 as Eq. (24)'] = F_dd == 0 and sp.simplify((E2 - 6*(1+vv**2+vv**4)/(1-vv**2)**2*R(7,32)**6)) == 0 and sp.simplify(B2 - 18*vv**2/(1-vv**2)**2*R(7,32)**6) == 0
# boosted-frame formula, golden frame
E2v, B2v = 6*(1+v**2+v**4)/(1-v**2)**2, 18*v**2/(1-v**2)**2   # units M^2/r^6
corr, wang = sp.factor(R(17,630)*E2v + R(1,210)*B2v), sp.factor(R(127,4725)*E2v + R(1,105)*B2v)
vg = sp.sqrt(5)/3; phi = (1 + sp.sqrt(5))/2
print('corrected', corr, '| printed', wang)
gold = sp.radsimp(sp.expand((phi**4 - 1)/(phi**4 + 1))) == vg     # tanh(2 ln phi) = (phi^4-1)/(phi^4+1)
print('golden v = tanh(2 ln phi) = sqrt5/3:', gold, ' E^2 =', E2v.subs(v, vg), ' B^2 =', B2v.subs(v, vg),
      ' corrected', sp.nsimplify(corr.subs(v, vg)), ' printed', sp.radsimp(wang.subs(v, vg)), ' ratio', sp.nsimplify(wang.subs(v, vg)/corr.subs(v, vg)), float(wang.subs(v, vg)/corr.subs(v, vg)))
print('static ratio', sp.nsimplify(wang.subs(v, 0)/corr.subs(v, 0)), float(wang.subs(v, 0)/corr.subs(v, 0)), ' v -> 1 limit', sp.limit(wang/corr, v, 1))
res['Eq. (25) and the golden-rapidity frame'] = gold and sp.simplify(corr - (17 + 26*v**2 + 17*v**4)/(105*(1-v**2)**2)) == 0 and \
    sp.nsimplify(wang.subs(v, vg)/corr.subs(v, vg)) == R(12626, 11145) and sp.nsimplify(wang.subs(v, 0)/corr.subs(v, 0)) == R(254, 255)
for k, val in res.items(): print(k, ':', val)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time()-T0))
```
