# Panagiotopoulos, Sparling and Christodoulou (arXiv:2305.04818), Eq. (6): the vacuum condition for Brinkmann plane waves

## Abstract

In A. Panagiotopoulos, G. Sparling and M. Christodoulou, *Incompleteness theorems for observables in general relativity*, the family $\mathrm{GPW}$ of gravitational plane waves is defined by the metric $H(u,x,y)\,du^2+du\,dv+dx^2+dy^2$ of Eq. (6). Here $H$ is quadratic in $x,y$ and satisfies $H_{xx}-H_{yy}=0$, and the text states that the members of $\mathrm{GPW}$ are vacuum solutions. For this metric the only nonzero component of the Ricci tensor is $R_{uu}=-\tfrac12(H_{xx}+H_{yy})$, so the vacuum condition is $H_{xx}+H_{yy}=0$. The printed condition admits $H=\pm(x^2+y^2)$, which is not vacuum ($R_{uu}=\mp2$), and it excludes the vacuum plane wave $H=x^2-y^2$. It is also not preserved by rotations of the transverse plane, which are among the coordinate changes the paper itself uses (its Eq. (14)). The paper's construction uses $H=W_\alpha(u)\,xy$, which satisfies both conditions. So the theorems and their proofs are unaffected once the definition reads $H_{xx}+H_{yy}=0$.

## 1. The published equation

**Source.** A. Panagiotopoulos, G. Sparling and M. Christodoulou, *Incompleteness theorems for observables in general relativity*, arXiv:2305.04818v2 (the latest arXiv version, which includes the Supplementary Material), published as Phys. Rev. Lett. **131**, 171402 (2023), DOI [10.1103/PhysRevLett.131.171402](https://doi.org/10.1103/PhysRevLett.131.171402). Equation numbers are those of arXiv v2. Crossref metadata for the DOI lists no erratum or update. The typeset journal article could not be accessed for this note, so it is not confirmed here whether the journal version prints the same sentence.

**Notation.** Coordinates are $(u,v,x,y)$, and subscripts on $H$ denote partial derivatives.

The paper states:

> Consider the family $\mathrm{GPW}$ of gravitational plane waves on $\mathbb R^4$. These are all spacetimes which can be written in Brinkmann form [30] as
> $$H(u,x,y)\,du^2+du\,dv+dx^2+dy^2,\qquad\text{(6)}$$
> where $H$ is a smooth map that is quadratic in $x,y$ and satisfies $H_{xx}-H_{yy}=0$. Since members of $\mathrm{GPW}$ are vacuum solutions [31], it suffices to see that $\mathrm{GPW}$ is rich.

The proof of Lemma 7 in the Supplementary Material repeats the condition: solutions of Killing's equation "can be found in [31, Chapter 4.3], for the case $H_{xx}-H_{yy}=0$ in which we are interested". The construction sets $H(u,x,y):=W_\alpha(u)\,xy$, and the Supplementary Material's Eq. (14) lists the coordinate changes that preserve the form (6). These include a rotation of the transverse plane by a constant angle $b$:

$$\tilde x=x\cos b+y\sin b+F(u),\qquad\tilde y=-x\sin b+y\cos b+G(u).$$

## 2. The issue

For the metric (6), the vacuum Einstein equations with $\Lambda=0$ reduce to $H_{xx}+H_{yy}=0$ (Sec. 4). The printed condition $H_{xx}-H_{yy}=0$ is a different condition.

- For $H=a(u)x^2+2b(u)xy+c(u)y^2$, the vacuum condition is $a+c=0$, while the printed condition is $a=c$. The two families share only $H=2b(u)xy$.
- The printed family contains $H=x^2+y^2$ and $H=-(x^2+y^2)$, with $R_{uu}=-2$ and $R_{uu}=+2$. These are plane waves with null-dust Ricci curvature, not vacuum solutions. For $H=x^2+y^2$, the null energy condition fails.
- The printed family excludes $H=x^2-y^2$, the standard linearly polarized vacuum plane wave.
- $H_{xx}+H_{yy}$ is the trace of the transverse Hessian, which is invariant under rotations of $(x,y)$. By contrast, $H_{xx}-H_{yy}$ rotates into $2H_{xy}$. So the printed family is not closed under the coordinate changes of Eq. (14). Rotating the paper's own $H=W\,xy$ by $b$ gives $H=W\big[\cos2b\;xy-\tfrac12\sin2b\,(x^2-y^2)\big]$, which has $H_{xx}-H_{yy}=-2W\sin2b$.

## 3. Corrected form

**Corrected definition after Eq. (6), and in the proof of Lemma 7.**

$$\boxed{H\ \text{smooth, quadratic in }x,y,\ \text{and}\ H_{xx}+H_{yy}=0}$$

Equivalently, up to terms of degree at most one in $x,y$, which carry no curvature and can be removed by the $F$, $G$ and $I$ of Eq. (14), $H=A(u)(x^2-y^2)+2B(u)\,xy$. The example $H=W_\alpha(u)\,xy$ lies in this family, as it does in the printed one.

## 4. Derivation

Write $g_{uu}=H$, $g_{uv}=\tfrac12$, $g_{xx}=g_{yy}=1$, with all other components zero. The inverse metric has $g^{uv}=2$, $g^{vv}=-4H$, $g^{xx}=g^{yy}=1$ and $g^{uu}=0$. Only $g_{uu}$ depends on the coordinates, and not on $v$. So the nonzero Christoffel symbols of the first kind, $\Gamma_{a,bc}=\tfrac12(\partial_bg_{ac}+\partial_cg_{ab}-\partial_ag_{bc})$, are

$$\Gamma_{u,uu}=\tfrac12H_u,\qquad\Gamma_{u,ui}=\tfrac12H_i,\qquad\Gamma_{i,uu}=-\tfrac12H_i\qquad(i=x,y).$$

Raising with $g^{ab}$ gives $\Gamma^v{}_{uu}=H_u$, $\Gamma^v{}_{ui}=H_i$, $\Gamma^i{}_{uu}=-\tfrac12H_i$, and $\Gamma^u{}_{bc}=0$. In particular $\Gamma^a{}_{ab}=0$ for every $b$, so

$$R_{bd}=\partial_a\Gamma^a{}_{db}-\Gamma^a{}_{de}\Gamma^e{}_{ab}.$$

The quadratic term vanishes for every $(b,d)$. No nonzero symbol has a lower index $v$. A nonzero first factor $\Gamma^a{}_{de}$ needs $a\in\{v,x,y\}$. If $a=v$, the second factor $\Gamma^e{}_{vb}$ vanishes. If $a=i\in\{x,y\}$, the second factor $\Gamma^e{}_{ib}$ is nonzero only for $e=v$, and then the first factor $\Gamma^i{}_{dv}$ vanishes. In the derivative term, $\partial_v$ of anything vanishes, and $\Gamma^i{}_{db}$ is nonzero only for $d=b=u$. Hence

$$R_{uu}=\partial_x\Gamma^x{}_{uu}+\partial_y\Gamma^y{}_{uu}=-\tfrac12\big(H_{xx}+H_{yy}\big),\qquad R_{ab}=0\ \text{otherwise},\qquad R=g^{uu}R_{uu}=0.$$

The Einstein tensor is therefore $G_{ab}=R_{ab}$, and the vacuum equations with $\Lambda=0$ hold if and only if $H_{xx}+H_{yy}=0$. For a non-vacuum member of the printed family, $T_{ab}=R_{ab}/8\pi$ is a null dust, proportional to $\ell_a\ell_b$ with $\ell_a=g_{ab}(\partial_v)^b=\tfrac12\delta^u_a$. With the null vector $k=\partial_u-H\partial_v$, $T_{ab}k^ak^b=R_{uu}/8\pi$, which is negative for $H=x^2+y^2$.

**Rotations.** For $H=ax^2+2bxy+cy^2$, $H_{xx}+H_{yy}=2(a+c)$ is the trace of the Hessian of $H$ in $(x,y)$, which a rotation leaves unchanged. The pair $(H_{xx}-H_{yy},\,2H_{xy})=(2(a-c),\,4b)$ transforms as a vector rotated by twice the angle. So $H_{xx}-H_{yy}=0$ is not a rotation-invariant condition, while $H_{xx}+H_{yy}=0$ is.

## 5. Independent checks

The listing in Appendix A computes the Ricci tensor of (6) from the metric for a general $H(u,x,y)$, and confirms $R_{uu}=-\tfrac12(H_{xx}+H_{yy})$ as the only nonzero component, with $R=0$. It then evaluates the examples:

| $H$ | $H_{xx}-H_{yy}=0$ | vacuum | $R_{uu}$ |
|---|---|---|---|
| $x^2+y^2$ | yes | no | $-2$ |
| $-(x^2+y^2)$ | yes | no | $+2$ |
| $x^2-y^2$ | no | yes | $0$ |
| $W(u)\,xy$ | yes | yes | $0$ |

It also checks the rotation statements of Sec. 4, including $H_{xx}-H_{yy}=-2W\sin2b$ for the rotated $W\,xy$. The listing runs in under 1 s.

## 6. Impact

- **Theorems and proofs.** The map $r$ of the paper sends each $\alpha$ to $H=W_\alpha(u)\,xy$. That metric satisfies $H_{xx}+H_{yy}=0$, so the image of $r$ consists of vacuum solutions. The statement that the vacuum sector is rich, and the theorems built on it, are unaffected. Only the definition of $\mathrm{GPW}$ needs the corrected sign.
- **Symmetry argument.** With the corrected definition, $\mathrm{GPW}$ is closed under the coordinate changes of Eq. (14). This is the setting in which the Killing-vector argument of Lemma 7 compares two members of the family.
- **Lemma 7.** Comparing only the coefficients of $xy\,du^2$, as the Supplementary Material does, gives $W_\alpha(u)=\frac{\cos^2b-\sin^2b}{c^2}W_\beta\big(\frac{u+a}{c}\big)$. The coefficients of $x^2\,du^2$ and $y^2\,du^2$ give in addition $\sin2b=0$, so $\cos^2b-\sin^2b=\pm1$. This is consistent with the conclusion of Lemma 7.

## 7. References

- [PSC] A. Panagiotopoulos, G. Sparling and M. Christodoulou, *Incompleteness theorems for observables in general relativity*, Phys. Rev. Lett. **131**, 171402 (2023), DOI [10.1103/PhysRevLett.131.171402](https://doi.org/10.1103/PhysRevLett.131.171402), [arXiv:2305.04818v2](https://arxiv.org/abs/2305.04818v2). Its Refs. [30] and [31] are H. W. Brinkmann, Math. Ann. **94**, 119 (1925), and P. Jordan, J. Ehlers and W. Kundt, Gen. Relativ. Gravit. **41**, 2191 (2009). They are quoted here only as cited in [PSC] and are not used for any claim of this note.

## Appendix A. Listing

Requirements: Python 3 with SymPy. Ends with `ALL PASS`.

```python
# Ricci tensor of g = H(u,x,y) du^2 + du dv + dx^2 + dy^2, the form printed in Eq. (6), and the two conditions on H.
import time
import sympy as sp
T0 = time.time(); u, v, x, y = X = sp.symbols('u v x y'); N = range(4); res = {}
def ricci(H):
    g = sp.Matrix([[H, sp.Rational(1, 2), 0, 0], [sp.Rational(1, 2), 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]); gi = g.inv()
    Gam = [[[sum(gi[a,m]*(sp.diff(g[m,b], X[c]) + sp.diff(g[m,c], X[b]) - sp.diff(g[b,c], X[m])) for m in N)/2 for c in N] for b in N] for a in N]
    Rup = lambda a, b, c, d: sp.diff(Gam[a][d][b], X[c]) - sp.diff(Gam[a][c][b], X[d]) + sum(Gam[a][c][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][c][b] for e in N)
    Ric = sp.Matrix(4, 4, lambda b, d: sp.simplify(sum(Rup(a, b, a, d) for a in N)))
    return Ric, sp.simplify(sum(gi[a,b]*Ric[a,b] for a in N for b in N))
# (1) general H: R_uu = -(H_xx + H_yy)/2 is the only nonzero component, and R = 0
H = sp.Function('H')(u, x, y); Ric, Rs = ricci(H)
target = sp.zeros(4); target[0,0] = -(sp.diff(H, x, 2) + sp.diff(H, y, 2))/2
res['general H: R_uu = -(H_xx + H_yy)/2, all other components 0, R = 0'] = sp.simplify(Ric - target) == sp.zeros(4) and Rs == 0
# (2) examples
W = sp.Function('W')(u)
for name, Hs, vac in (('x^2 + y^2', x**2 + y**2, False), ('-(x^2 + y^2)', -(x**2 + y**2), False), ('x^2 - y^2', x**2 - y**2, True), ('W(u) x y', W*x*y, True)):
    Rs_, _ = ricci(Hs); printed = sp.simplify(sp.diff(Hs, x, 2) - sp.diff(Hs, y, 2)) == 0
    print(f'H = {name:13s}: H_xx - H_yy = 0 is {printed!s:5s}; vacuum is {Rs_ == sp.zeros(4)!s:5s}; R_uu = {Rs_[0,0]}')
    res['H = ' + name + ': vacuum is ' + str(vac)] = (Rs_ == sp.zeros(4)) == vac
# (3) rotations of the transverse plane, as in Eq. (14): H_xx + H_yy is invariant, H_xx - H_yy is not
b = sp.symbols('b'); a2, b2, c2 = sp.symbols('a2 b2 c2')
Hq = a2*x**2 + 2*b2*x*y + c2*y**2
Hr = sp.expand(Hq.subs({x: x*sp.cos(b) + y*sp.sin(b), y: -x*sp.sin(b) + y*sp.cos(b)}, simultaneous=True))
lap = lambda F: sp.diff(F, x, 2) + sp.diff(F, y, 2); dif = lambda F: sp.diff(F, x, 2) - sp.diff(F, y, 2)
res['rotation: H_xx + H_yy invariant'] = sp.simplify(lap(Hr) - lap(Hq)) == 0
res['rotation: H_xx - H_yy not invariant'] = sp.simplify(dif(Hr) - dif(Hq)) != 0
Hxy = sp.expand((W*x*y).subs({x: x*sp.cos(b) + y*sp.sin(b), y: -x*sp.sin(b) + y*sp.cos(b)}, simultaneous=True))
print('W x y rotated by b:', sp.factor(sp.trigsimp(Hxy)), '| H_xx - H_yy =', sp.trigsimp(dif(Hxy)), '| H_xx + H_yy =', sp.trigsimp(lap(Hxy)))
res['W x y rotated by b has H_xx - H_yy = -2 W sin(2b)'] = sp.simplify(dif(Hxy) + 2*W*sp.sin(2*b)) == 0 and sp.simplify(lap(Hxy)) == 0
for k, val in res.items(): print(k, ':', val)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time() - T0))
```
