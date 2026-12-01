# Décanini and Folacci (arXiv:gr-qc/0512118), Eq. (135): the power of the mass in the three-dimensional ambiguity tensor

## Abstract

Eq. (135) of Y. Décanini and A. Folacci, *Hadamard renormalization of the stress-energy tensor for a quantized scalar field in a general spacetime of arbitrary dimension*, gives the most general local conserved tensor $\Theta_{\mu\nu}$ by which the renormalized stress-energy tensor of a scalar field is ambiguous in three spacetime dimensions. It prints $\Theta_{\mu\nu}=A\,m^3g_{\mu\nu}++B\,m^2[R_{\mu\nu}-(1/2)Rg_{\mu\nu}]$. The paper states that $\Theta_{\mu\nu}$ has dimension $(\text{mass})^D=(\text{mass})^3$, and the sentence introducing Eq. (135) derives it from the Lagrangian ${\cal L}=mR$, whose functional derivative is $m[(1/2)Rg_{\mu\nu}-R_{\mu\nu}]$. Both fix the Einstein-tensor term as $B\,m\,[R_{\mu\nu}-(1/2)Rg_{\mu\nu}]$. The printed $m^2$ gives that term dimension $(\text{mass})^4$. The paper's own forms in $D=4,5,6$ (Eqs. (139), (145), (156)) all carry $B\,m^{D-2}$, which is $m^1$ for $D=3$. The doubled plus sign is a separate typographical slip. The paper's conclusion from Eq. (135), that $\Theta_{\mu\nu}$ vanishes for $m=0$ and so cannot produce a trace anomaly in $D=3$, holds with the corrected power.

## 1. The published equation

**Source.** Y. Décanini and A. Folacci, *Hadamard renormalization of the stress-energy tensor for a quantized scalar field in a general spacetime of arbitrary dimension*, arXiv:gr-qc/0512118v2 (the latest arXiv version), published as Phys. Rev. D **78**, 044025 (2008), DOI [10.1103/PhysRevD.78.044025](https://doi.org/10.1103/PhysRevD.78.044025). Section IV ("Important remarks and complements"), subsection A ("Ambiguities and trace anomaly"), item $D=3$. Equation numbers are those of arXiv v2. Crossref metadata for the DOI lists no erratum or update. The typeset journal article could not be accessed for this note.

**Notation.** $D$ is the spacetime dimension and $m$ the mass of the scalar field. $\Theta_{\mu\nu}$ is a local conserved tensor that may be added to the renormalized expectation value $\langle\psi|T_{\mu\nu}|\psi\rangle_{\rm ren}$. The metric $g_{\mu\nu}$ is dimensionless, and $R$, $R_{\mu\nu}$, $R_{\mu\nu\rho\sigma}$ have dimension $(\text{mass})^2$.

The general rule is stated at the start of the subsection:

> it is important to keep in mind that $\Theta_{\mu\nu}$ is a local conserved tensor of dimension $(\mathrm{mass})^D$ and that it can be obtained by functional derivation with respect to the metric tensor from a geometrical Lagrangian of dimension $(\mathrm{mass})^D$. We note also that $g_{\mu\nu}$ is dimensionless while $R$, $R_{\mu\nu}$ and $R_{\mu\nu\rho\sigma}$ have dimension $(\mathrm{mass})^2$.

The $D=3$ item reads:

> For $D=3$, there are only two independent geometrical Lagrangians of dimension $(\mathrm{mass})^3$ which remain finite in the massless limit: ${\cal L}=m^3$ and ${\cal L}=mR$. So, it is natural to consider that $\Theta_{\mu\nu}$ is necessarily a linear combination of their functional derivatives $m^3g_{\mu\nu}/2$ and $m[(1/2)Rg_{\mu\nu}-R_{\mu\nu}]$, i.e. that
> $$\Theta_{\mu\nu}=A\,m^3g_{\mu\nu}++B\,m^2[R_{\mu\nu}-(1/2)Rg_{\mu\nu}]\qquad\text{(135)}$$
> where $A$ and $B$ are dimensionless constants. It should be noted that $\Theta_{\mu\nu}$ given by (135) vanishes for $m=0$. Thus, it cannot be used in order to modified (84).

For comparison, the paper's other dimensions read:

$$D=2:\quad\Theta_{\mu\nu}=A\,m^2g_{\mu\nu},\qquad\text{(134)}$$

$$D=4:\quad\Theta_{\mu\nu}=A\,m^4g_{\mu\nu}+B\,m^2[R_{\mu\nu}-(1/2)Rg_{\mu\nu}]+\textstyle\sum_iC_iH^{(4,2)(i)}_{\mu\nu},\qquad\text{(139)}$$

$$D=5:\quad\Theta_{\mu\nu}=A\,m^5g_{\mu\nu}+B\,m^3[R_{\mu\nu}-(1/2)Rg_{\mu\nu}]+\textstyle\sum_iC_i\,m\,H^{(4,2)(i)}_{\mu\nu},\qquad\text{(145)}$$

$$D=6:\quad\Theta_{\mu\nu}=A\,m^6g_{\mu\nu}+B\,m^4[(1/2)Rg_{\mu\nu}-R_{\mu\nu}]+\textstyle\sum_iC_i\,m^2H^{(4,2)(i)}_{\mu\nu}+\dots\qquad\text{(156)}$$

Here the $H^{(4,2)(i)}_{\mu\nu}$ are the conserved tensors of order four obtained from $R^2$, $R_{pq}R^{pq}$ and $R_{pqrs}R^{pqrs}$.

## 2. The issue

In Eq. (135) the Einstein-tensor term carries $m^2$. Every statement around it requires $m^1$.

1. **Dimension.** $\Theta_{\mu\nu}$ has dimension $(\text{mass})^3$ in $D=3$, while $m^2[R_{\mu\nu}-\tfrac12Rg_{\mu\nu}]$ has dimension $(\text{mass})^4$.
2. **Derivation in the same paragraph.** The text derives $\Theta_{\mu\nu}$ from ${\cal L}=mR$, whose functional derivative is $m[(1/2)Rg_{\mu\nu}-R_{\mu\nu}]$, with one power of $m$.
3. **The other dimensions.** Eqs. (139), (145) and (156) carry $B\,m^{D-2}$ on the Einstein tensor, that is $m^2$, $m^3$ and $m^4$. For $D=3$ the same rule gives $m^1$.

Separately, the "$++$" before $B$ is a doubled sign.

## 3. Corrected form

**Corrected Eq. (135).**

$$\boxed{\Theta_{\mu\nu}=A\,m^3g_{\mu\nu}+B\,m\,\big[R_{\mu\nu}-\tfrac12Rg_{\mu\nu}\big]}$$

where $A$ and $B$ are dimensionless constants. The sign in front of $B$ is a convention, since $B$ is arbitrary.

## 4. Derivation

A local conserved tensor built from the metric, its curvature and the mass $m$, and finite as $m\to0$, is the metric functional derivative of a local geometrical Lagrangian of the same dimension, $(\text{mass})^D$ (Sec. IV A of the paper). In $D=3$ the curvature invariants of order 2 are built from $R$ alone, up to total derivatives, and higher-order invariants have dimension at least $(\text{mass})^4$. So the candidates of dimension $(\text{mass})^3$ that stay finite as $m\to0$ are ${\cal L}=m^3$ and ${\cal L}=mR$, as the paper states.

Their functional derivatives are

$$\frac{1}{\sqrt{-g}}\frac{\delta}{\delta g^{\mu\nu}}\int d^3x\sqrt{-g}\,m^3=-\tfrac12m^3g_{\mu\nu},\qquad\frac{1}{\sqrt{-g}}\frac{\delta}{\delta g^{\mu\nu}}\int d^3x\sqrt{-g}\,mR=m\big[R_{\mu\nu}-\tfrac12Rg_{\mu\nu}\big].$$

These use $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$ and $\delta(\sqrt{-g}R)=\sqrt{-g}\,(R_{\mu\nu}-\tfrac12Rg_{\mu\nu})\,\delta g^{\mu\nu}+(\text{total derivative})$. The overall signs differ from the paper's "$m^3g_{\mu\nu}/2$ and $m[(1/2)Rg_{\mu\nu}-R_{\mu\nu}]$" by a convention for $\delta/\delta g$, which the arbitrary constants $A$ and $B$ absorb. In both forms the power of $m$ multiplying the Einstein tensor is one. The general rule is $\mathcal L=m^{D-2}R$, which gives $B\,m^{D-2}[R_{\mu\nu}-\tfrac12Rg_{\mu\nu}]$, as in Eqs. (139), (145) and (156). In $D=2$ the Einstein tensor vanishes identically, consistent with Eq. (134).

## 5. Independent checks

The listing in Appendix A computes the Einstein tensor of three-dimensional anti-de Sitter space of radius $L$ from the metric. It finds $R=-6/L^2$ and $G_{\mu\nu}=g_{\mu\nu}/L^2$, so with a dimensionless metric $G_{\mu\nu}$ carries $(\text{mass})^2$. It then solves $k+2=D$ for the power $m^k$ on $G_{\mu\nu}$ and compares the result with the printed exponents in Eqs. (135), (139), (145) and (156). The printed exponent matches $D-2$ for $D=4,5,6$, and it is 2 rather than 1 for $D=3$. The listing runs in under 1 s.

## 6. Impact

- **The paper's conclusion is unchanged.** Both terms of the corrected Eq. (135) still vanish at $m=0$, so the statement that no trace anomaly arises in $D=3$ from these ambiguities holds as written.
- **Uses of Eq. (135) as a parametrization.** The correction matters where Eq. (135) is used to parametrize the renormalization ambiguity of $\langle T_{\mu\nu}\rangle$ for a massive scalar in three dimensions, for example on anti-de Sitter or black-hole backgrounds. There the ambiguity in the coefficient of the Einstein tensor scales as $m$, not $m^2$. As $m\to0$ it therefore vanishes linearly rather than quadratically in $m$.

## 7. References

- [DF] Y. Décanini and A. Folacci, *Hadamard renormalization of the stress-energy tensor for a quantized scalar field in a general spacetime of arbitrary dimension*, Phys. Rev. D **78**, 044025 (2008), DOI [10.1103/PhysRevD.78.044025](https://doi.org/10.1103/PhysRevD.78.044025), [arXiv:gr-qc/0512118v2](https://arxiv.org/abs/gr-qc/0512118v2).

## Appendix A. Listing

Requirements: Python 3 with SymPy. Ends with `ALL PASS`.

```python
# Mass dimension of the D = 3 ambiguity tensor, Eq. (135), against the paper's own D = 2, 4, 5, 6 forms.
import time
import sympy as sp
T0 = time.time(); res = {}
# (1) Einstein tensor of AdS_3 of radius L: G_mn = g_mn / L^2, so G carries (mass)^2 when g is dimensionless
t, r, ph, L = sp.symbols('t r phi L', positive=True); X = (t, r, ph); N = range(3)
g = sp.diag(-(1 + r**2/L**2), 1/(1 + r**2/L**2), r**2); gi = g.inv()
Gam = [[[sum(gi[a,m]*(sp.diff(g[m,b], X[c]) + sp.diff(g[m,c], X[b]) - sp.diff(g[b,c], X[m])) for m in N)/2 for c in N] for b in N] for a in N]
Ric = sp.Matrix(3, 3, lambda b, d: sp.simplify(sum(sp.diff(Gam[a][d][b], X[a]) - sp.diff(Gam[a][a][b], X[d])
                                                  + sum(Gam[a][a][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][a][b] for e in N) for a in N)))
Rs = sp.simplify(sum(gi[a,b]*Ric[a,b] for a in N for b in N)); G = sp.simplify(Ric - Rs*g/2)
res['AdS_3: R = -6/L^2 and G_mn = g_mn/L^2'] = sp.simplify(Rs + 6/L**2) == 0 and sp.simplify(G - g/L**2) == sp.zeros(3)
# (2) dimension count: Theta has (mass)^D; m^k [R_mn - R g_mn/2] has (mass)^(k+2), so k = D - 2
D, k = sp.symbols('D k', integer=True)
kD = sp.solve(sp.Eq(k + 2, D), k)[0]
printed = {2: None, 3: 2, 4: 2, 5: 3, 6: 4}   # exponent of m on the Einstein-tensor term in Eqs. (134), (135), (139), (145), (156); none in D = 2
for d_, p in printed.items():
    print('D = %d: required exponent %d, printed %s' % (d_, kD.subs(D, d_), p))
res['Eqs. (139), (145), (156) print m^(D-2)'] = all(printed[d_] == kD.subs(D, d_) for d_ in (4, 5, 6))
res['Eq. (135) prints m^2, required m^1 = m'] = printed[3] == 2 and kD.subs(D, 3) == 1
for kk, val in res.items(): print(kk, ':', val)
print('ALL PASS' if all(res.values()) else 'FAIL', ' %.1f s' % (time.time() - T0))
```
