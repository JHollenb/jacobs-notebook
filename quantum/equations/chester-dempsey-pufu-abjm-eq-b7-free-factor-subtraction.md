# Chester, Dempsey and Pufu (arXiv:2412.14094), Eq. (B.7): the free-sector subtraction must use $c_T^{(\mathrm{int})}$

## Abstract

Appendix B of Chester, Dempsey and Pufu gives Eq. (B.7), which extracts the squared OPE coefficient $\lambda^2_{(B,2)}$ of the interacting sector of $U(N)_1\times U(N)_{-1}$ ABJM theory from its value in the full theory, which also contains a decoupled free sector. The printed numerator subtracts $\tfrac{1024}{3}c_T$. The rule for squared OPE coefficients in a product of two conformal field theories requires $\tfrac{1024}{3}c_T^{(\mathrm{int})}=\tfrac{1024}{3}(c_T-16)$. At rank $N=2$ the printed formula returns $-12$, which is impossible for a squared OPE coefficient in a unitary theory. The corrected formula returns $0$, which is the value listed in the paper's own Table 4. We derive the product rule, show that it is an exact identity of the paper's localization relations (2.13)–(2.15), and check the correction without using the product rule: applying (2.13)–(2.15) directly to the full rank-two free energy gives $\lambda^2_{(B,2)}=256/49$, which the printed formula maps to $-12$ and the corrected formula maps to $0$. The tables agree with the corrected formula at $N=2$ and $N=3$, so only the printed equation is affected. The journal version prints the same equation.

## 1. The published equation

**Source.** S. M. Chester, R. Dempsey and S. S. Pufu, *Higher-derivative corrections in M-theory from precision numerical bootstrap*, arXiv:2412.14094v1 (the only arXiv version), published as JHEP 07 (2025) 096, DOI [10.1007/JHEP07(2025)096](https://doi.org/10.1007/JHEP07(2025)096). Appendix B, Eq. (B.7). Equation and table numbers below are those of the journal version, which follow the same order as the arXiv source.

The text and equation read:

> For $k=1$, there is an important caveat in the OPE coefficients: the $U(N)_k\times U(N)_{-k}$ model flows to the product of a free theory with $c_T=16$ and an interacting theory. We are interested in the interacting part, and so we use the following formulas from [20]:

$$c_T^{(\mathrm{int})}=c_T-16,\qquad \left(\lambda^2_{(B,2)}\right)^{(\mathrm{int})}=\frac{\lambda^2_{(B,2)}\,c_T^2-\frac{1024}{3}\,c_T}{\left(c_T^{(\mathrm{int})}\right)^2}.\qquad\text{(B.7)}$$

Their Ref. [20] is Agmon, Chester and Pufu, arXiv:1907.13222. Table 4 of the paper lists $\left(\lambda^2_{(B,2)}\right)^{(\mathrm{int})}$ for the $k=1$ interacting theory at $N=2,\dots,5$; the $N=2$ entry is $0$ and the $N=3$ entry is $\frac{16(3888-2557\pi+420\pi^2)}{3(31-10\pi)^2}\approx 5.59348$.

### 1.1 Notation

- The theories are three-dimensional $\mathcal N=8$ superconformal field theories. $S$ is the superconformal primary of the stress-tensor multiplet, a scalar of dimension 1.
- $c_T$ is the coefficient of the stress-tensor two-point function, normalized so that the free $\mathcal N=8$ theory of eight real scalars and eight Majorana fermions has $c_T=16$. It is additive under products of decoupled theories.
- $\lambda^2_{\mathcal M}$ is the squared OPE coefficient of the superconformal multiplet $\mathcal M$ in $S\times S$, normalized so that the identity contributes $1$. The paper uses $\lambda^2_{\mathrm{Stress}}=256/c_T$ for the stress-tensor multiplet and $\lambda^2_{(B,+)}$, $\lambda^2_{(B,2)}$ for two short multiplets (the paper's Table 1).
- $F(m_+,m_-)=-\log Z(m_+,m_-)$ is the free energy on $S^3$ of the theory deformed by two real masses $m_\pm$. The paper's localization relations are

$$c_T=\frac{64}{\pi^2}\frac{\partial^2F}{\partial m_\pm^2}\bigg|_{m_\pm=0},\qquad\text{(2.13)}$$

$$-\frac{2^{13}}{\pi^4c_T^2}\frac{\partial^4F}{\partial m_\pm^4}\bigg|_{m_\pm=0}=-4+\frac12\lambda^2_{(B,+)}+\frac18\lambda^2_{(B,2)},\qquad\text{(2.14)}$$

$$4\lambda^2_{\mathrm{Stress}}-5\lambda^2_{(B,+)}+\lambda^2_{(B,2)}+16=0.\qquad\text{(2.15)}$$

- $Z_{k,M,N}$ is the partition function of the mass-deformed $U(N)_k\times U(N+M)_{-k}$ theory. At $k=1$ the paper gives the recursion

$$Z_{1,0,N}=\frac{1}{I_{1,0,N}+I_{1,0,-N}}\left[\sum_{n=0}^{N-1}\left(i\,e^{\frac{i\pi}{2}m_+m_-}\right)^{2n+1-N}Z_{1,0,n}Z_{1,0,N-1-n}-\sum_{n=1}^{N-1}I_{1,0,2n-N}\,Z_{1,0,n}Z_{1,0,N-n}\right],\qquad\text{(B.1)}$$

$$I_{k,\ell,N}=e^{\frac{N\pi}{2}(m_+-m_-)}-(-1)^N e^{\frac{2\pi i\ell}{k}}\,e^{\frac{N\pi}{2}(m_++m_-)},\qquad\text{(B.2)}$$

with base cases $Z_{k,M,1}=\big[4k\cosh(\pi m_+/2)\cosh(\pi m_-/2)\big]^{-1}$ and $Z_{1,0,0}=1$ (B.3).

## 2. The issue

The numerator of (B.7) subtracts $\tfrac{1024}{3}c_T$, where $c_T$ is the central charge of the full theory. The cross term of the product rule (Section 4.1) is $2\,c_T^{\mathrm{free}}c_T^{(\mathrm{int})}\lambda^2_{(B,2),\mathrm{GFFT}}=2\cdot16\cdot\tfrac{32}{3}\,c_T^{(\mathrm{int})}=\tfrac{1024}{3}c_T^{(\mathrm{int})}$. The printed formula therefore uses $c_T$ where $c_T^{(\mathrm{int})}=c_T-16$ belongs.

The difference is not small. At every $N$ the printed formula differs from the correct one by

$$\Delta=-\frac{1024}{3}\,\frac{c_T-c_T^{(\mathrm{int})}}{\left(c_T^{(\mathrm{int})}\right)^2}=-\frac{16384}{3\left(c_T^{(\mathrm{int})}\right)^2}.$$

At $N=2$, where $c_T^{(\mathrm{int})}=64/3$, this gives $\Delta=-12$, and the printed formula returns $\left(\lambda^2_{(B,2)}\right)^{(\mathrm{int})}=-12$. A squared OPE coefficient of a real operator in a unitary theory cannot be negative. The paper's Table 4 lists $0$ at $N=2$, which is the value of the corrected formula.

## 3. Corrected form

$$\left(\lambda^2_{(B,2)}\right)^{(\mathrm{int})}=\frac{\lambda^2_{(B,2)}\,c_T^2-\frac{1024}{3}\,c_T^{(\mathrm{int})}}{\left(c_T^{(\mathrm{int})}\right)^2}=\frac{\lambda^2_{(B,2)}\,c_T^2-\frac{1024}{3}\,(c_T-16)}{(c_T-16)^2}.$$

The first line of (B.7), $c_T^{(\mathrm{int})}=c_T-16$, is correct as printed.

## 4. Derivation

### 4.1 Squared OPE coefficients in a product theory

Let $T=T_1\otimes T_2$ be a product of two decoupled $\mathcal N=8$ theories with the superconformal algebra acting diagonally. The stress tensor is $T_{\mu\nu}=T^{(1)}_{\mu\nu}+T^{(2)}_{\mu\nu}$, so $c_T=c_1+c_2$. If $\hat S_i$ is the unit-normalized stress-tensor superprimary of $T_i$, the unit-normalized superprimary of the product is

$$S=a_1\hat S_1+a_2\hat S_2,\qquad a_i=\sqrt{c_i/c_T},\qquad a_1^2+a_2^2=1,$$

because supersymmetry fixes the normalization of $\hat S_i$ relative to $T^{(i)}_{\mu\nu}$ in the same way in both factors. The four-point function of $S$ has three kinds of terms. Terms with four $\hat S_1$ or four $\hat S_2$ give $a_1^4G_1+a_2^4G_2$, where $G_i$ is the four-point function of $T_i$. Terms with an odd number of $\hat S_1$ vanish because $\langle\hat S_i\rangle=0$. Terms with two $\hat S_1$ and two $\hat S_2$ factorize into products of two-point functions. There are six placements, and each of the three Wick pairings of the generalized free field theory (GFFT) appears twice, once with $\hat S_1$ on the first pair and once with $\hat S_2$ on it. Hence

$$\langle SSSS\rangle=a_1^4G_1+a_2^4G_2+2a_1^2a_2^2\,G_{\mathrm{GFFT}}.$$

The identity appears with coefficient $1$ in each of $G_1$, $G_2$ and $G_{\mathrm{GFFT}}$, and $(a_1^2+a_2^2)^2=1$. The superconformal block expansion is linear, so for every non-identity multiplet

$$c_T^2\,\lambda^2=c_1^2\lambda_1^2+c_2^2\lambda_2^2+2c_1c_2\,\lambda^2_{\mathrm{GFFT}}.\qquad\text{(R1)}$$

For the stress-tensor multiplet $\lambda^2_{\mathrm{Stress,GFFT}}=0$, and (R1) reproduces $c_T^2\cdot256/c_T=c_1^2\cdot256/c_1+c_2^2\cdot256/c_2$, as it must.

### 4.2 The free and GFFT inputs, from the paper's own relations

Eliminating $\lambda^2_{(B,+)}$ between (2.14) and (2.15), with $\lambda^2_{\mathrm{Stress}}=256/c_T$ and $A\equiv-(2^{13}/\pi^4)\,\partial^4F/\partial m_\pm^4|_0$, gives

$$c_T^2\,\lambda^2_{(B,2)}=\frac{40A+96c_T^2-4096c_T}{9},\qquad c_T^2\,\lambda^2_{(B,+)}=\frac{8A+48c_T^2+1024c_T}{9}.\qquad\text{(R2)}$$

- **GFFT.** For a family of theories with $c_T\to\infty$ in which $\partial^4F/\partial m_\pm^4$ grows like $c_T$ (as at large $N$, where $F\propto N^{3/2}$ and $c_T\propto N^{3/2}$), $A/c_T^2\to0$ and (R2) gives $\lambda^2_{(B,2),\mathrm{GFFT}}=32/3$ and $\lambda^2_{(B,+),\mathrm{GFFT}}=16/3$. The value $32/3$ is the one used by Agmon, Chester and Pufu in Eq. (41) of arXiv:1711.07343.
- **Free theory.** The free theory is $U(1)_1\times U(1)_{-1}$, with $Z_{1,0,1}=[4\cosh(\pi m_+/2)\cosh(\pi m_-/2)]^{-1}$. Then $F_{\mathrm{free}}=\log4+\log\cosh(\pi m_+/2)+\log\cosh(\pi m_-/2)$, so $\partial^2F/\partial m_\pm^2=\pi^2/4$, $c_T=16$, and $\partial^4F/\partial m_\pm^4=-\pi^4/8$. Then (R2) gives $\lambda^2_{(B,+),\mathrm{free}}=16$ and $\lambda^2_{(B,2),\mathrm{free}}=0$.

### 4.3 The product rule is an exact identity of (2.13)–(2.15)

For decoupled factors, $F=F_1+F_2$, so both $A$ and $c_T$ are additive. Substituting $A=A_1+A_2$ and $c_T=c_1+c_2$ into the first relation of (R2),

$$c_T^2\lambda^2_{(B,2)}-c_1^2\lambda^2_{(B,2),1}-c_2^2\lambda^2_{(B,2),2}=\frac{96\big[(c_1+c_2)^2-c_1^2-c_2^2\big]-4096\,(c_1+c_2-c_1-c_2)}{9}=\frac{64}{3}c_1c_2=2c_1c_2\cdot\frac{32}{3},$$

which is (R1) with $\lambda^2_{(B,2),\mathrm{GFFT}}=32/3$. So at every $N$ the paper's localization relations, applied to $F_{\mathrm{int}}=F-F_{\mathrm{free}}$, give exactly what (R1) gives. With $c_1=16$ and $\lambda^2_{(B,2),\mathrm{free}}=0$, solving (R1) for the interacting factor gives the corrected (B.7):

$$\left(\lambda^2_{(B,2)}\right)^{(\mathrm{int})}=\frac{c_T^2\lambda^2_{(B,2)}-2\cdot16\cdot\frac{32}{3}\,c_T^{(\mathrm{int})}}{\left(c_T^{(\mathrm{int})}\right)^2}=\frac{c_T^2\lambda^2_{(B,2)}-\frac{1024}{3}\,c_T^{(\mathrm{int})}}{\left(c_T^{(\mathrm{int})}\right)^2}.$$

### 4.4 Explicit evaluation at $N=2$, $k=1$

At $N=2$, (B.1) has two terms in the first sum, $n=0$ and $n=1$, and $I_{1,0,0}=1-1=0$ removes the second sum. With $q=i\,e^{iu}$ and $u=\pi m_+m_-/2$, the first sum is $(q^{-1}+q)Z_{1,0,1}=-2\sin u\,Z_{1,0,1}$. The denominator is $I_{1,0,2}+I_{1,0,-2}=2\cosh\pi(m_+-m_-)-2\cosh\pi(m_++m_-)=-4\sinh\pi m_+\sinh\pi m_-$. Hence

$$Z_{1,0,2}=Z_{1,0,1}\,\frac{\sin u}{2\sinh\pi m_+\,\sinh\pi m_-},\qquad Z_{1,0,2}\big|_{m_\pm=0}=\frac14\cdot\frac{1}{4\pi}=\frac{1}{16\pi}.$$

The full theory is the product of the free factor $Z_{1,0,1}$ and the interacting factor $Z_{\mathrm{int}}=Z_{1,0,2}/Z_{1,0,1}$, so

$$F_{\mathrm{int}}=\log4\pi+\log\frac{\sinh\pi m_+}{\pi m_+}+\log\frac{\sinh\pi m_-}{\pi m_-}-\log\frac{\sin u}{u}.$$

Using $\log(\sinh x/x)=x^2/6-x^4/180+\dots$:

| theory | $c_T$ | $\partial^4F/\partial m_\pm^4$ | $\lambda^2_{(B,+)}$ from (R2) | $\lambda^2_{(B,2)}$ from (R2) |
|---|---|---|---|---|
| free, $F_{\mathrm{free}}$ | $16$ | $-\pi^4/8$ | $16$ | $0$ |
| interacting, $F_{\mathrm{int}}$ | $64/3$ | $-2\pi^4/15$ | $64/5$ | $0$ |
| full, $F_{\mathrm{free}}+F_{\mathrm{int}}$ | $112/3$ | $-31\pi^4/120$ | $2384/245$ | $256/49$ |

The interacting $c_T=64/3$ agrees with the paper's Table 3, and the interacting $\lambda^2_{(B,2)}=0$ agrees with its Table 4. Inserting the full-theory values into (B.7) and multiplying numerator and denominator by 9:

$$\text{printed:}\quad\frac{\frac{256}{49}\cdot12544-1024\cdot112}{4096}=\frac{65536-114688}{4096}=-12,\qquad\text{corrected:}\quad\frac{\frac{256}{49}\cdot12544-1024\cdot64}{4096}=\frac{65536-65536}{4096}=0.$$

## 5. Independent checks

1. **Non-circular check at $N=2$.** The full-theory value $\lambda^2_{(B,2)}=256/49$ in the table of Section 4.4 comes from (2.13)–(2.15) applied directly to $F_{\mathrm{free}}+F_{\mathrm{int}}$, without the product rule. The printed (B.7) maps it to $-12$. The corrected (B.7) maps it to $0$, which is the value the same relations give from $F_{\mathrm{int}}$ alone and the value in Table 4.
2. **Forward product rule.** Inserting $c_1=16$, $\lambda^2_{(B,2),\mathrm{free}}=0$, $c_2=64/3$, $\lambda^2_{(B,2),\mathrm{int}}=0$ into (R1) gives $\lambda^2_{(B,2)}=\frac{2\cdot16\cdot\frac{64}{3}\cdot\frac{32}{3}}{(112/3)^2}=\frac{256}{49}$, the same full-theory value.
3. **$N=3$.** Evaluating (B.1) numerically at $N=3$ (50-digit arithmetic, central differences with Richardson extrapolation) gives $c_T^{(\mathrm{int})}=46.9997871051$, equal to the Table 3 value $16(10\pi-31)/(\pi-3)$ to all digits shown, and, from (R2) applied to $F_{\mathrm{int}}$, $\left(\lambda^2_{(B,2)}\right)^{(\mathrm{int})}=5.59348269$, equal to the Table 4 entry. The printed (B.7) would give $5.59348269-16384/\big(3\cdot46.99979^2\big)=3.12115005$.
4. **Listing.** The sympy listing in Appendix A rederives every exact number in Section 4.4 from (B.1)–(B.3) and (2.13)–(2.15), and checks the product identity of Section 4.3 symbolically. It runs in about 3 s on one core.

## 6. Impact

The error is in the printed formula only. The paper's Table 4 agrees with the corrected formula at $N=2$ (exactly) and at $N=3$ (to the precision shown above), so the tabulated OPE coefficients and the bootstrap inputs built from them are not affected by this slip. A reader who implements (B.7) as printed obtains interacting values shifted by $-16384/\big(3(c_T^{(\mathrm{int})})^2\big)$: $-12$ at $N=2$, $-2.47$ at $N=3$, and a shift that falls off as $(c_T^{(\mathrm{int})})^{-2}$ at larger $N$. The negative result at $N=2$ makes the slip easy to detect there, but at larger $N$ the printed formula gives positive, plausible-looking numbers.

The journal version (JHEP 07 (2025) 096, Appendix B) prints the same numerator, $\lambda^2_{(B,2)}c_T^2-\frac{1024}{3}c_T$.

## 7. References

1. S. M. Chester, R. Dempsey and S. S. Pufu, *Higher-derivative corrections in M-theory from precision numerical bootstrap*, arXiv:2412.14094; JHEP 07 (2025) 096, DOI 10.1007/JHEP07(2025)096. Source of Eqs. (2.13)–(2.15), (B.1)–(B.3), (B.7) and Tables 3–4.
2. N. B. Agmon, S. M. Chester and S. S. Pufu, *Solving M-theory with the conformal bootstrap*, arXiv:1711.07343; JHEP 06 (2018) 159, DOI 10.1007/JHEP06(2018)159. Eq. (41) (arXiv v2) states the product rule $\big(\lambda^{\mathrm{ABJM}_{N,1}}_{(B,2)}\big)^2=\big[2c_{T,\mathrm{free}}c_{T,\mathrm{int}}\lambda^2_{(B,2),\mathrm{GFFT}}+c_{T,\mathrm{int}}^2\lambda^2_{(B,2),\mathrm{int}}\big]/c_T^2$ with $\lambda^2_{(B,2),\mathrm{GFFT}}=32/3$, and notes that $\lambda^2_{(B,2)}=0$ in the free theory.
3. N. B. Agmon, S. M. Chester and S. S. Pufu, *The M-theory archipelago*, arXiv:1907.13222; JHEP 02 (2020) 010, DOI 10.1007/JHEP02(2020)010. Cited by Ref. 1 as the source of (B.7).
4. T. Nosaka, *Large N expansion of mass deformed ABJM matrix model: M2-instanton condensation and beyond*, arXiv:2401.11484; JHEP 03 (2024) 087. Cited by Ref. 1 as the source of the recursion (B.1).

## Appendix A. Listing

Requires Python 3 and sympy. Runs in about 3 s.

```python
import sympy as sp
mp, mm, A1, A2, c1, c2 = sp.symbols('m_p m_m A1 A2 c1 c2')
pi = sp.pi
# CDP (B.1)-(B.3) at k = 1, N = 2 (I_{1,0,0} = 0, Z_{1,0,0} = 1)
I = lambda N: sp.exp(N*pi/2*(mp - mm)) - (-1)**N*sp.exp(N*pi/2*(mp + mm))
q = sp.I*sp.exp(sp.I*pi/2*mp*mm)
Z1 = 1/(4*sp.cosh(pi*mp/2)*sp.cosh(pi*mm/2))
Z2 = (q**-1*Z1 + q*Z1)/(I(2) + I(-2))
u = pi*mp*mm/2
Zint_closed = sp.sin(u)/(2*sp.sinh(pi*mp)*sp.sinh(pi*mm))
assert sp.simplify((Z2/Z1 - Zint_closed).rewrite(sp.exp)) == 0
F_free = sp.log(4*sp.cosh(pi*mp/2)*sp.cosh(pi*mm/2))                      # -log Z_{1,0,1}
F_int = sp.log(4*pi) + sp.log(sp.sinh(pi*mp)/(pi*mp)) + sp.log(sp.sinh(pi*mm)/(pi*mm)) - sp.log(sp.sin(u)/u)
def d(F, a, b):   # d^{a+b} F / dm_+^a dm_-^b at 0, from the double Taylor series
    s = sp.series(sp.series(F, mp, 0, 6).removeO(), mm, 0, 4).removeO()
    return sp.simplify(sp.diff(s, mp, a, mm, b).subs({mp: 0, mm: 0}))
def lambdas(F):   # CDP (2.13)-(2.15), lambda^2_Stress = 256/c_T
    cT = 64/pi**2*d(F, 2, 0); X = -2**13/(pi**4*cT**2)*d(F, 4, 0)
    lp, l2 = sp.symbols('lp l2')
    s = sp.solve([sp.Eq(X, -4 + lp/2 + l2/8), sp.Eq(4*256/cT - 5*lp + l2 + 16, 0)], [lp, l2])
    return sp.nsimplify(cT), sp.nsimplify(s[lp]), sp.nsimplify(s[l2])
for name, F in (('free', F_free), ('int', F_int), ('total', F_free + F_int)):
    print(name, 'c_T, lambda^2_(B,+), lambda^2_(B,2) =', lambdas(F))
cT, _, l2tot = lambdas(F_free + F_int); cTi = lambdas(F_int)[0]
print('(B.7) as printed  :', (l2tot*cT**2 - sp.Rational(1024, 3)*cT)/cTi**2)
print('(B.7) corrected   :', (l2tot*cT**2 - sp.Rational(1024, 3)*cTi)/cTi**2)
# (2.14)-(2.15) give c^2 lambda^2_(B,2) = (40 A + 96 c^2 - 4096 c)/9 with A = -2^13 d^4F/pi^4; for additive A and c:
l2c = lambda A, c: (40*A + 96*c**2 - 4096*c)/9
print('product identity  :', sp.expand(l2c(A1 + A2, c1 + c2) - l2c(A1, c1) - l2c(A2, c2)), '= 2 c1 c2 (32/3)')
```

Output:

```
free c_T, lambda^2_(B,+), lambda^2_(B,2) = (16, 16, 0)
int c_T, lambda^2_(B,+), lambda^2_(B,2) = (64/3, 64/5, 0)
total c_T, lambda^2_(B,+), lambda^2_(B,2) = (112/3, 2384/245, 256/49)
(B.7) as printed  : -12
(B.7) corrected   : 0
product identity  : 64*c1*c2/3 = 2 c1 c2 (32/3)
```
