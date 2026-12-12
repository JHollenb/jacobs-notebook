# The folded Riemann function and finite positivity

Jacob Hollenbeck

Folding the completed zeta function by the square of its spectral coordinate converts the location of its zeros into a Stieltjes moment condition. This companion gives a finite theorem from verified zeros, a heat-flow example that fails immediately past any prescribed cutoff, and the conjugate-pair integral that sees the same obstruction. Alpöge's formally verified proof supplies the global zero statement separately. The finite estimate below uses only the earlier finite-height verification and a zero-counting bound. [Lean and Mathlib verification](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Clay Mathematics Institute](https://www.claymath.org/news/millennium-prize-problems-update/)

## Square-coordinate moments

Let $A_t(\tau)=8H_{4t}(2\tau)$ in Rodgers and Tao's normalization. Then $A_0(\tau)=\xi(1/2-i\tau)$ and $\partial_t A_t=-\partial_\tau^2 A_t$. Each $A_t$ is even with positive value at zero by its theta-kernel integral. Define $F_t(z)=A_t(\sqrt z)$ and $M_t=-F_t'/F_t$. The growth bound from the double-exponentially decreasing theta kernel gives order at most $1/2$ for $F_t$. Its zeros have reciprocals $x_j$ counted with multiplicity, $\sum_j|x_j|<\infty$, and the genus-zero product gives

$$
M_t(z)=\sum_j\frac{x_j}{1-zx_j}=\sum_{n\ge0}m_n(t)z^n,\qquad
m_n(t)=\sum_jx_j^{n+1}.
$$

All zeros of $A_t$ are real exactly when $(m_n(t))$ is a Stieltjes moment sequence. In the forward direction the representing measure is $\sum_j x_j\delta_{x_j}$. In the reverse direction analyticity near zero bounds the growth of the moments, which forces any positive representing measure on $[0,\infty)$ to have compact support. Its transform $\int(1-zx)^{-1}\,d\mu(x)$ is holomorphic off the positive real axis and agrees with $M_t$ near zero. Every pole of $M_t$ is therefore positive real. The two Stieltjes tests are the positivity of $(m_{i+j})_{0\le i,j<d}$ and $(m_{i+j+1})_{0\le i,j<d}$ for all $d$. They are strictly positive in the real-zero case because the measure has infinite support. This follows from evenness, the order bound, and decay of $A_t$ on the real axis, which together rule out a finite zero set. [Heat and Fourier normalization](https://arxiv.org/html/1801.05914v5#S1) · [Stieltjes moment theory](https://www.karlin.mff.cuni.cz/~strakos/download/2018_PozStr.pdf)

For an additional recurrence read, normalize $M_t$ by $m_0$. Positive Stieltjes coefficients $a_j$ yield a Jacobi matrix $LL^{\mathsf T}$ with $L_{kk}=\sqrt{a_{2k+1}}$ and $L_{k,k-1}=\sqrt{a_{2k}}$. Its monic leading characteristic polynomials have the step $q_{k+1}=(x-b_k)q_k-c_kq_{k-1}$, where $b_0=a_1$, $b_k=a_{2k}+a_{2k+1}$ and $c_k=a_{2k-1}a_{2k}$ for $k\ge1$. Dividing each transfer matrix by $\sqrt{c_k}$ makes its determinant one. Positivity is a condition on the sections of the Jacobi matrix. For example, two diagonal entries $1$ with off-diagonal $2$ give eigenvalues $3,-1$. [Stieltjes contraction](https://arxiv.org/abs/1807.03271)

## A finite-height bound at every moment shift

**Proposition 1.** For $A_0$, every matrix $(m_{i+j+r}(0))_{0\le i,j<d}$ with $d\le100{,}000$ and integer $r\ge0$ is positive definite using only zero verification through $T=3\cdot10^{12}$. In particular the estimate permits off-line zeros above $T$.

**Proof.** Set $L=T/2$ and take one verified zero of positive ordinate $\lambda_j$ in each interval $[L/j,L/j+20]$ for $1\le j\le d$. The intervals are disjoint. At the lowest endpoint the derivative of the zero-counting main term is $\log((L/d)/(2\pi))/(2\pi)$, so its increment over length $20$ exceeds $46$. The two errors from the Bellotti–Wong bound sum to less than $24$ anywhere in these intervals. Thus a zero exists in each interval. Write $s_j=L/\lambda_j$ and $u_j=\lambda_j^{-2}$, so $0\le j-s_j\le20j^2/L\le\eta=2/15$. Let $p$ be a nonzero real polynomial of degree less than $d$, $k=r+1$, and $W=\sum_j u_j^k p(u_j)^2>0$. [Platt–Trudgian finite verification](https://arxiv.org/abs/2004.09765) · [Bellotti–Wong zero count](https://arxiv.org/abs/2412.15470)

The Lagrange functions $\ell_j$ on the nodes $s_j^2$ satisfy $|\ell_j(y)|<10^4$ and $|\ell_j'(y)|<4\cdot10^4$ on $|y|\le1/4$. For the first bound, the unperturbed product $\prod_{h\ne j}h^2/|j^2-h^2|$ equals $2(d!)^2/((d-j)!(d+j)!)\le2$. The numerator perturbation costs at most $\exp(\pi^2/24)$. For the denominator use $|s_j-s_h|\ge |j-h|-\eta$ and $s_j+s_h\ge j+h-2\eta$. Summing the logarithmic losses gives at most

$$
\left(\frac{2\eta}{1-\eta}+\frac{2\eta}{1-2\eta/3}\right)(1+\log d).
$$

Here $j+h\ge3$ and each harmonic sum is bounded by $1+\log d$. For the derivative, multiply the product bound by $\sum_h(s_h^2-1/4)^{-1}<4$.

An unverified zero gives $x=(\lambda+i\delta)^{-2}$ with $\lambda>T$, $|\delta|\le1/2$, $|x|\le R=T^{-2}$ and $|\arg x|\le1/T$. At $y=L^2x$ we have $|y|\le1/4$ and $|\operatorname{Im}y|\le1/(4T)$. Interpolation at the real nodes and integration of the derivative from $\Re y$ to $y$ give

$$
\left|\operatorname{Im}\!\left(e^{ik\arg x/2}p(x)\right)\right|
\le \frac{10^4}{T}(1+k/2)\sum_j |p(u_j)|.
$$

The negative part of $\Re(x^kp(x)^2)$ is at most $|x|^k$ times the squared right side. Partial summation using $N(v)\le v\log v$ for $v\ge T$ bounds $\sum_{\lambda>T}|x|$ by $S=2(\log T+1)/T$. Also $u_j/R=4s_j^2\ge3j^2$. Dividing by $W$, using Cauchy–Schwarz and $|x|^k\le|x|R^{k-1}$, bounds the possible total negative part by

$$
10^8 S(1+k/2)^2\sum_j(R/u_j)^k
\le 10^8 S(1+k/2)^2\frac{\pi^2}{6\cdot3^k}<0.003.
$$

The right side is largest at $k=1$. Every other verified zero contributes nonnegatively. Thus $\sum_j x_j^k p(x_j)^2>0$. The argument handles every shift without increasing the degree cutoff. $\square$

## Heat flow and the failure of finite sections

Folding the heat equation gives $\partial_t F_t=-2F'_t-4zF''_t$. Logarithmic differentiation and coefficient comparison give

$$
\dot m_n=4(n+1)\sum_{j=0}^n m_jm_{n-j}-2(n+1)(2n+3)m_{n+1}.
$$

Every finite moment evolution depends on a higher moment. If $B_d$ is the set of times when either Hankel section of size $d$ fails strict positivity, $B_d$ is closed and the sets increase with $d$. Their union is $(-\infty,\Lambda/4)$ by the moment criterion and the de Bruijn–Newman theorem. At the threshold each fixed section is strictly positive, so $\sup B_d<\Lambda/4$ for every finite $d$ and the suprema tend to $\Lambda/4$. [Rodgers–Tao](https://arxiv.org/abs/1801.05914)

**Proposition 2.** For each $d\ge1$, there is a polynomial solution of the folded heat equation for which both size-$d$ sections are positive and both size-$(d+1)$ sections fail at all sufficiently small negative times.

**Proof.** Start with $F_0(z)=(1-z)^2\prod_{j=2}^{d}(1-z/j)$ and put $p(x)=\prod_{j=1}^d(x-1/j)$. At time zero the measure has $d$ positive nodes $x_i=1/i$ with multiplicities $\nu_i$. The size-$d$ sections are positive and $\mathcal L_0(x^r p^2)=0$ for $r=0,1$, where $\mathcal L_t(x^n)=m_n(t)$. For $P=x^rp^2$, set $Q=x(xP)'$. The quadratic term of $\dot{\mathcal L}_0(P)$ is the sum of divided differences of $Q$ weighted by $4\nu_i x_i\nu_j x_j$. Since $Q(x_i)=0$, only the diagonal remains, with $Q'(x_i)=x_i^2P''(x_i)$. The linear term is $-4\sum_i\nu_i x_i^4P''(x_i)$. Hence

$$
\left.\frac{d}{dt}\mathcal L_t(x^rp^2)\right|_{t=0}
=8\sum_i\nu_i(\nu_i-1)x_i^{r+4}p'(x_i)^2=\frac{16}{d^2}.
$$

The sign is negative on these tests just below zero, while the smaller sections stay positive by continuity. $\square$

For the theta kernel $K_t(u)=e^{tu^2}K_0(u)$ of the actual deformation, let $b_j=\int_0^\infty u^{2j}K_t(u)\,du$. Strict concavity of $v\mapsto\log K_0(\sqrt v)$ makes $g_t(u)=-K'_t(u)/(uK_t(u))$ strictly increasing. Under the probability weight $u^{2j}K_t/b_j$, integration by parts gives $\mathbb E[g_t]=(2j-1)b_{j-1}/b_j$ and $\mathbb E[U^2g_t]=2j+1$. Their positive covariance yields the classical Turán inequalities $(2j+1)b_j^2>(2j-1)b_{j-1}b_{j+1}$ for every real $t$. In particular $m_0=b_1/(2b_0)$ and $m_1=(3b_1^2-b_0b_2)/(12b_0^2)>0$. These first signs coexist with nonreal zeros below the threshold. [Theta concavity and Turán criteria](https://arxiv.org/html/1309.0055#S4)

## Conjugate-pair projection and the negative index

Let $f=A_t$ with the full-line convention $f(z)=\int\Phi(u)e^{izu}\,du$, where $\Phi$ is real and even. Its Bézout kernel is

$$
\mathcal K(z,w)=\frac{f(z)\overline{f'(w)}-f'(z)\overline{f(w)}}{z-\bar w}.
$$

The removable value at $z=\bar w$ is taken by continuity. At a complex point $z=\omega+i\eta$ with $\eta>0$ and $f(z)\ne0$, the diagonal is $-|f(z)|^2\operatorname{Im}(f'(z)/f(z))/\eta$. A zero of multiplicity $m$ in the upper half plane has $f'(z)/f(z)=m/(z-r)+O(1)$ below the zero, giving a negative diagonal there. When all zeros are real, the paired product gives a positive Gram expansion with functions $f(z)/(z-r)$ weighted by their multiplicities.

Put $G(s,d)=\int_{|s|}^\infty 2v\,\Phi(v+d/2)\Phi(v-d/2)\,dv$. In the numerator integral, midpoint and difference coordinates give the factor $-2is$. Integration by parts in $s$ cancels $z-\bar w$ through $\partial_sG=-2s\Phi(s+d/2)\Phi(s-d/2)$. On the diagonal the resulting integral is

$$
\mathcal K(\omega+i\eta,\omega+i\eta)=
\int_0^\infty 2v\,\frac{\sinh(2\eta v)}{\eta}W_\Phi(v,\omega)\,dv,\qquad
W_\Phi(v,\omega)=\int_{\mathbb R}\Phi(v+d/2)\Phi(v-d/2)e^{i\omega d}\,dd .
$$

At $\eta=0$ this is the $4v^2$ projection. Hudson's theorem gives negative values of the pointwise Wigner distribution for the non-Gaussian theta kernel. The Bézoutian tests the signed weighted projection. [Hudson](https://doi.org/10.1016/0034-4877(74)90007-X) · [Conjugate polarization in the linearization paper](linearization-boundary/linearization-boundary-paper.md#53-conjugate-pairs-and-displaced-quadrature)

The spatial kernel $J(u,v)=G((u+v)/2,u-v)$ is symmetric, strictly positive pointwise and Hilbert–Schmidt. Indeed, at integration variable $w\ge|(u+v)/2|$ one theta factor has argument of magnitude $w+|u-v|/2$ and gives a double-exponential bound. Its integral operator has negative index equal to the number of distinct upper-half-plane zeros of $f$. To see this, let $b_r(z)=f(z)/(z-r)$. The paired product gives $\mathcal K(z,w)=\sum_r m_r b_r(z)\overline{b_{\bar r}(w)}$. The convergence on compact sets follows from $\sum_r |r|^{-2}<\infty$. Each real zero contributes a positive square and each conjugate pair a form with one negative direction. This bounds the negative index from above on Fourier transforms of compactly supported frequency tests, a dense subspace of $L^2$. Conversely, for any finite set of conjugate pairs, apply at each chosen zero $r$ the evaluation derivative of order $m_r-1$. This kills every $b_\rho$ except $b_r$ and produces a nonsingular off-diagonal two-by-two block per pair. The corresponding physical-space tests are cutoffs of $(iu)^{m_r-1}e^{iru}$. The decay of $J$ gives convergence of their quadratic forms and preserves the finite negative subspace for sufficiently large cutoffs. Thus a kernel can have positive entries at every point and have arbitrarily many negative directions.

### Eisenstein readout on the imaginary geodesic

At zero heat time let $\psi(y)=\sum_{n\ge1}e^{-\pi n^2y}$ and $\Psi(u)=e^{u/2}\psi(e^{2u})$. Termwise differentiation gives $\Phi=(\partial_u^2-1/4)\Psi$ in the stated full-line Fourier convention. For fixed midpoint $v$ and $y=e^{2v}$, the $(m,n)$ term of the two-copy $\Psi$ transform has the exponential $\exp(-\pi y(m^2e^d+n^2e^{-d}))$. Shift $d$ by $\log(n/m)$ and group by $k=mn$ to obtain

$$
W_\Psi(v,\omega)=2\sqrt y\sum_{k\ge1}
\left(\sum_{mn=k}(n/m)^{i\omega}\right)K_{i\omega}(2\pi ky).
$$

In the weight-zero completed Eisenstein series $E^*(Z,s)=\pi^{-s}\Gamma(s)\zeta(2s)E(Z,s)$ for $E(Z,s)=\frac12\sum_{(c,d)=1}(\operatorname{Im}Z)^s/|cZ+d|^{2s}$, the two signs of the Fourier index on $Z=iy$ give twice this nonconstant part. Write

$$
\mathscr D_{v,\omega}=
\big[(\tfrac12\partial_v-i\omega)^2-\tfrac14\big]
\big[(\tfrac12\partial_v+i\omega)^2-\tfrac14\big].
$$

Each differentiated $\Psi$ factor gives one factor of $\mathscr D$. The operator kills the constant terms $y^{1/2\pm i\omega}$ of $E^*(iy,1/2+i\omega)$. At $\omega=0$ their combined limit is a linear polynomial in $v$ times $e^v$, also killed by the repeated root. Consequently

$$
W_\Phi(v,\omega)=\tfrac12\,\mathscr D_{v,\omega} E^*(ie^{2v},1/2+i\omega).
$$

The modular inversion $Z\mapsto-1/Z$ sends $v\mapsto-v$ and commutes with this even differential operator. The formula determines the Wigner projection's input from an automorphic function and also preserves the distinction between its signed values and positivity of the quadratic form. [O'Sullivan, Eq. 1.13](https://arxiv.org/html/1803.08210#S1)

## The completed local trace phase

The local inverse phase in the shifted mollifier calculation is the classical Kloosterman phase. For a prime $p\equiv1\bmod4$ and $r\ge2$ its equal-argument specialization is

$$
S(1,1;p^r)=\sum_{u\bmod p^r}^{\times}e^{2\pi i(u+u^{-1})/p^r}
=2p^{r/2}\cos(4\pi/p^r).
$$

For $r=2\ell$, group the units by their residue modulo $p^\ell$. The inner translate sum vanishes unless $1-u^{-2}\equiv0\bmod p^\ell$, leaving $u=\pm1$ and their weights $p^\ell$. For $r=2\ell+1$, group the units modulo $p^{\ell+1}$. The surviving representatives $u=\varepsilon+p^\ell b$ have trace $2\varepsilon+\varepsilon p^{2\ell}b^2$ modulo $p^r$, so each sign contributes $p^\ell$ times its phase and a quadratic Gauss sum of value $\sqrt p$. This applies to $p=109$ at every depth. It evaluates one complete local sum. The shifted mollifier estimate still needs an average over its actual weights, arguments, and moduli. [Gauss sums](https://dlmf.nist.gov/27.10) · [Conrey's use of Kloosterman averages](https://www.maths.dur.ac.uk/users/herbert.gangl/morethan2_5.PDF#page=19)

The [arithmetic replay](checks/riemann-mirror/check.py) checks the numerical margins used in Proposition 1, the first-failure derivative for finite seeds, and the local phase-sum reductions by exact cyclotomic polynomial identities.
