# Chester, Dempsey and Pufu (arXiv:2412.14094), Appendix B: the odd-rank prefactor after Eq. (B.6) and the free-energy definition before Eq. (B.9)

## Abstract

Appendix B of Chester, Dempsey and Pufu reviews the exact recursion for the mass-deformed $S^3$ partition function of ABJ(M) theory, together with the matrix model and its large-$N$ Fermi-gas form. Two sentences in that appendix contain slips of notation. (i) The paragraph after Eq. (B.6) states which recursion prefactor is singular at small mass. It names the $\ell=0$ prefactor $(I_{2,0,N}+I_{2,0,-N})^{-1}$ for both even and odd rank $N$. For odd $N$ the singular prefactor is the $\ell=1$ one, $(I_{2,1,N}+I_{2,1,-N})^{-1}$, which appears in Eq. (B.6). (ii) The sentence that introduces Eq. (B.9) defines "$Z(m_\pm)\equiv-\log F(m_\pm)$". This interchanges the partition function and the free energy. The paper's convention, fixed by its Eq. (2.13), is $F=-\log Z$. Neither slip changes any number in the paper. Both are still present in the journal version.

## 1. The published equation

**Source.** S. M. Chester, R. Dempsey and S. S. Pufu, *Higher-derivative corrections in M-theory from precision numerical bootstrap*, arXiv:2412.14094v1 (the only arXiv version), published as JHEP 07 (2025) 096, DOI [10.1007/JHEP07(2025)096](https://doi.org/10.1007/JHEP07(2025)096). Appendix B. Equation numbers are those of the journal version, which follow the same order as the arXiv source.

### 1.1 Notation

- $m_\pm$ are two real masses and $Z_{k,M,N}(m_+,m_-)$ is the $S^3$ partition function of the mass-deformed $U(N)_k\times U(N+M)_{-k}$ theory. $F=-\log Z$ is the free energy (Section 2.2).
- The paper defines

$$I_{k,\ell,N}=\exp\!\left(\frac{N\pi}{2}(m_+-m_-)\right)-(-1)^N\exp\!\left(\frac{2\pi i\ell}{k}\right)\exp\!\left(\frac{N\pi}{2}(m_++m_-)\right).\qquad\text{(B.2)}$$

- For $k=2$ the recursion couples $M=0$ and $M=1$. With $Z'_{2,1,N}$ a rescaled $Z_{2,1,N}$ (B.4), the paper writes

$$Z_{2,0,N}=\frac{1}{I_{2,0,N}+I_{2,0,-N}}\Bigg[\sum_{n=0}^{N-1}\left(i\,e^{\frac{i\pi}{2}m_+m_-}\right)^{2n}Z'_{2,1,n}Z'_{2,1,N-1-n}-\sum_{n=1}^{N-1}I_{2,0,2n-N}Z_{2,0,n}Z_{2,0,N-n}\Bigg],\qquad\text{(B.5)}$$

$$Z'_{2,1,N}=\frac{1}{I_{2,1,N}+I_{2,1,-N}}\,\frac{1}{Z'_{2,1,0}}\Bigg[\sum_{n=0}^{N-1}\left(i\,e^{\frac{i\pi}{2}m_+m_-}\right)^{-2n}Z_{2,0,n}Z_{2,0,N-1-n}-\sum_{n=1}^{N-1}I_{2,1,2n-N}Z'_{2,1,n}Z'_{2,1,N-n}\Bigg].\qquad\text{(B.6)}$$

### 1.2 The two sentences

**After Eq. (B.6):**

> In this case, the prefactor $(I_{2,0,N}+I_{2,0,-N})^{-1}$ is $\mathcal O\!\left(\frac{1}{m_1m_2}\right)$ when $N$ is even, and the prefactor $(I_{2,0,N}+I_{2,0,-N})^{-1}$ is $\mathcal O\!\left(\frac{1}{m_1m_2}\right)$ when $N$ is odd. Thus, to get the expansions of $Z_{2,0,N}$ and $Z_{2,1,N}$ up to terms of degree $p$, we need the expansions at all lower values of $N$ up to degree $p+2$, regardless of the value of $N$.

Here $m_1m_2$ stands for $m_+m_-$. For comparison, the corresponding $k=1$ paragraph after Eq. (B.3) reads: "When $N$ is odd, the leading term in the prefactor $(I_{1,0,N}+I_{1,0,-N})^{-1}$ in (B.1) is a constant […] However, when $N$ is even the prefactor has a leading term $\mathcal O\!\left(\frac{1}{m_+m_-}\right)$."

**Before Eq. (B.9):**

> The mass-deformed partition function $Z(m_\pm)\equiv-\log F(m_\pm)$ can be computed in terms of the matrix model integral [12]

$$Z(m_+,m_-)=\int\frac{d^{N+M}\mu\,d^N\nu}{N!\,(N+M)!}\,e^{i\pi k\left[\sum_i\nu_i^2-\sum_a\mu_a^2\right]}\,\frac{\prod_{a<b}4\sinh^2[\pi(\mu_a-\mu_b)]\prod_{i<j}4\sinh^2[\pi(\nu_i-\nu_j)]}{\prod_{i,a}4\cosh[\pi(\mu_a-\nu_i+m_+/2)]\cosh[\pi(\nu_i-\mu_a+m_-/2)]}.\qquad\text{(B.9)}$$

## 2. The issue

### 2.1 The odd-rank prefactor

The sentence after (B.6) names the same $\ell=0$ prefactor in both clauses. Both cannot hold: Section 4.1 shows that $(I_{2,0,N}+I_{2,0,-N})^{-1}$ is singular for even $N$ and tends to $1/4$ for odd $N$. The prefactor that is singular at odd $N$ is $(I_{2,1,N}+I_{2,1,-N})^{-1}$, the $\ell=1$ prefactor of (B.6). The conclusion of the paragraph, that degree $p+2$ is needed at all lower ranks for every $N$, is correct. It holds because at each $N$ exactly one of the two coupled recursions has a singular prefactor.

### 2.2 The free-energy definition

Read literally, "$Z(m_\pm)\equiv-\log F(m_\pm)$" makes the free energy $F=e^{-Z}$. That contradicts the rest of the paper. The paper introduces $F(m_+,m_-)$ as "the free energy of the mass-deformed theory on $S^3$" (Section 2.2), and (B.9) and (B.10) display the partition function $Z$. Equation (2.13), $c_T=\frac{64}{\pi^2}\partial^2F/\partial m_\pm^2$, is positive only for $F=-\log Z$ (Section 4.2). The intended definition is $F(m_\pm)\equiv-\log Z(m_\pm)$.

## 3. Corrected form

**After Eq. (B.6):**

> In this case, the prefactor $(I_{2,0,N}+I_{2,0,-N})^{-1}$ is $\mathcal O\!\left(\frac{1}{m_+m_-}\right)$ when $N$ is even, and the prefactor $(I_{2,1,N}+I_{2,1,-N})^{-1}$ is $\mathcal O\!\left(\frac{1}{m_+m_-}\right)$ when $N$ is odd.

**Before Eq. (B.9):**

> The mass-deformed partition function $Z(m_\pm)$, with free energy $F(m_\pm)\equiv-\log Z(m_\pm)$, can be computed in terms of the matrix model integral

## 4. Derivation

### 4.1 Small-mass behaviour of $D_\ell\equiv I_{k,\ell,N}+I_{k,\ell,-N}$

Let $x=\frac{\pi N}{2}(m_+-m_-)$ and $y=\frac{\pi N}{2}(m_++m_-)$. In (B.2), replacing $N\to-N$ sends $x\to-x$ and $y\to-y$ and leaves $(-1)^N$ unchanged. Hence

$$D_\ell=2\cosh x-2(-1)^N e^{2\pi i\ell/k}\cosh y.$$

For $k=2$, $e^{2\pi i\ell/2}=(-1)^\ell$, so $D_\ell=2\big[\cosh x-(-1)^{N+\ell}\cosh y\big]$. Two cases follow.

- $N+\ell$ even: $D_\ell=2(\cosh x-\cosh y)=-4\sinh\frac{x+y}{2}\sinh\frac{y-x}{2}=-4\sinh\frac{\pi Nm_+}{2}\sinh\frac{\pi Nm_-}{2}=-\pi^2N^2m_+m_-+O(m^4)$. The prefactor $D_\ell^{-1}$ is $O\big(1/(m_+m_-)\big)$.
- $N+\ell$ odd: $D_\ell=2(\cosh x+\cosh y)=4+O(m^2)$. The prefactor tends to $1/4$.

So the singular prefactor is $\ell=0$ for even $N$ and $\ell=1$ for odd $N$. At $N=2$ the leading coefficient of $D_0$ is $-4\pi^2$; at $N=3$ the leading coefficient of $D_1$ is $-9\pi^2$, while $D_0\to4$.

For $k=1$ only $\ell=0$ occurs and $e^{2\pi i\ell/k}=1$, so $D_0=2[\cosh x-(-1)^N\cosh y]$. This is singular for even $N$ and regular for odd $N$, in agreement with the paper's $k=1$ paragraph.

### 4.2 The sign fixed by Eq. (2.13)

The base case of the recursion is $Z_{k,M,1}=[4k\cosh(\pi m_+/2)\cosh(\pi m_-/2)]^{-1}$ (B.3). For $F=-\log Z$, $F=\log4k+\log\cosh(\pi m_+/2)+\log\cosh(\pi m_-/2)$, so $\partial^2F/\partial m_\pm^2|_0=\pi^2/4$ and (2.13) gives $c_T=16$, the value of the free $\mathcal N=8$ theory. For $F=+\log Z$, (2.13) gives $c_T=-16$, which is impossible because $c_T>0$ in a unitary theory. The same convention reproduces the paper's Table 3; for example, the interacting $U(2)_1\times U(2)_{-1}$ theory has $F_{\mathrm{int}}=\log4\pi+\log\frac{\sinh\pi m_+}{\pi m_+}+\log\frac{\sinh\pi m_-}{\pi m_-}-\log\frac{\sin(\pi m_+m_-/2)}{\pi m_+m_-/2}$ from (B.1), and (2.13) gives $c_T^{(\mathrm{int})}=64/3$, the Table 3 entry.

## 5. Independent checks

The listing in Appendix A expands $D_\ell$ symbolically for $k=1$, $N=1,\dots,4$ and for $k=2$, $N=1,\dots,4$, $\ell=0,1$. In every case the constant term is $0$ exactly when $N+\ell$ is even (and $k=2$) or $N$ is even (and $k=1$), with mixed coefficient $-\pi^2N^2$; otherwise the constant term is $4$. The listing also evaluates (2.13) on the base case (B.3) for both sign conventions and returns $c_T=16$ for $F=-\log Z$ and $c_T=-16$ for $F=+\log Z$. It runs in about 3 s on one core.

## 6. Impact

Both slips are notational. No equation used in a computation is affected: (B.5) and (B.6) themselves carry the correct $\ell$ labels, and every tabulated value we checked ($c_T$ in Table 3 for $k=1$ at $N=2,3$ and for $k=2$ at $N=2$) is consistent with $F=-\log Z$. A reader implementing the $k=2$ recursion from the prose would look for the singular prefactor at odd $N$ in the wrong recursion. A reader taking the definition before (B.9) literally would use the wrong sign for $F$, which flips the sign of every quantity derived from it, including the mixed derivative that enters the paper's Eq. (2.16).

The journal version (JHEP 07 (2025) 096) still names $(I_{2,0,N}+I_{2,0,-N})^{-1}$ for both even and odd $N$ after Eq. (B.6), and still reads "$Z(m_\pm)\equiv-\log F(m_\pm)$" before Eq. (B.9).

## 7. References

1. S. M. Chester, R. Dempsey and S. S. Pufu, *Higher-derivative corrections in M-theory from precision numerical bootstrap*, arXiv:2412.14094; JHEP 07 (2025) 096, DOI 10.1007/JHEP07(2025)096. Eqs. (2.13), (B.1)–(B.6), (B.9), (B.10); Table 3.
2. T. Nosaka, *Large N expansion of mass deformed ABJM matrix model: M2-instanton condensation and beyond*, arXiv:2401.11484; JHEP 03 (2024) 087. Cited by Ref. 1 as the source of the recursions (B.1), (B.5), (B.6).
3. A. Kapustin, B. Willett and I. Yaakov, *Exact results for Wilson loops in superconformal Chern–Simons theories with matter*, arXiv:0909.4559; JHEP 03 (2010) 089. Cited by Ref. 1 (its Ref. [12]) for the matrix model (B.9).

## Appendix A. Listing

Requires Python 3 and sympy. Runs in about 3 s.

```python
import sympy as sp
mp, mm = sp.symbols('m_p m_m'); pi = sp.pi
def I(k, l, N):   # CDP (B.2)
    return sp.exp(N*pi/2*(mp - mm)) - (-1)**N*sp.exp(2*pi*sp.I*l/k)*sp.exp(N*pi/2*(mp + mm))
for k in (1, 2):
    for N in (1, 2, 3, 4):
        for l in ((0,) if k == 1 else (0, 1)):
            D = sp.expand(sp.series(sp.series((I(k, l, N) + I(k, l, -N)).rewrite(sp.exp), mp, 0, 3).removeO(), mm, 0, 3).removeO())
            c0, cx = D.subs({mp: 0, mm: 0}), D.coeff(mp, 1).coeff(mm, 1)
            print(f'k={k} N={N} l={l}: D = {sp.nsimplify(c0)} + ({sp.nsimplify(cx)}) m+ m- + ...',
                  '-> prefactor 1/D singular' if c0 == 0 else '-> prefactor regular')
# free-energy convention: N = 1 base case (B.3), Z = 1/(4k cosh(pi m+/2) cosh(pi m-/2))
k = sp.symbols('k', positive=True)
Z1 = 1/(4*k*sp.cosh(pi*mp/2)*sp.cosh(pi*mm/2))
for name, F in (('F = -log Z', -sp.log(Z1)), ('F = +log Z', sp.log(Z1))):
    print(name, ': c_T = (64/pi^2) d^2F/dm+^2 =', sp.simplify(64/pi**2*sp.diff(F, mp, 2).subs({mp: 0, mm: 0})))
```

Output:

```
k=1 N=1 l=0: D = 4 + (0) m+ m- + ... -> prefactor regular
k=1 N=2 l=0: D = 0 + (-4*pi**2) m+ m- + ... -> prefactor 1/D singular
k=1 N=3 l=0: D = 4 + (0) m+ m- + ... -> prefactor regular
k=1 N=4 l=0: D = 0 + (-16*pi**2) m+ m- + ... -> prefactor 1/D singular
k=2 N=1 l=0: D = 4 + (0) m+ m- + ... -> prefactor regular
k=2 N=1 l=1: D = 0 + (-pi**2) m+ m- + ... -> prefactor 1/D singular
k=2 N=2 l=0: D = 0 + (-4*pi**2) m+ m- + ... -> prefactor 1/D singular
k=2 N=2 l=1: D = 4 + (0) m+ m- + ... -> prefactor regular
k=2 N=3 l=0: D = 4 + (0) m+ m- + ... -> prefactor regular
k=2 N=3 l=1: D = 0 + (-9*pi**2) m+ m- + ... -> prefactor 1/D singular
k=2 N=4 l=0: D = 0 + (-16*pi**2) m+ m- + ... -> prefactor 1/D singular
k=2 N=4 l=1: D = 4 + (0) m+ m- + ... -> prefactor regular
F = -log Z : c_T = (64/pi^2) d^2F/dm+^2 = 16
F = +log Z : c_T = (64/pi^2) d^2F/dm+^2 = -16
```
