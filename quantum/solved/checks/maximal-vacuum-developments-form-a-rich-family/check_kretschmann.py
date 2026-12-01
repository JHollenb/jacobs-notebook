"""Lemma 4.3 of the document: the Kretschmann scalar.

On shell, R_abcd R^abcd = e^{-L} t^{-3} Phi(a, b, c, d) with
    a = t P_t,  b = t P_x,  c = t^2 P_xx,  d = t^2 P_tx,
and Phi a polynomial with no further dependence on t or L.
We print Phi, its value Phi(v, 0, 0, 0), and check Phi(v,0,0,0) > 0 for v in [1/4, 3/4].
"""
import sympy as sp
from gowdy_common import t, x, metric, curvature, curvature_operator, gowdy_on_shell

ok = True
P = sp.Function("P")(t, x)
L = sp.Function("L")(t, x)
g = metric(P, L)
_, Rdown, _ = curvature(g)
M = curvature_operator(g, Rdown)
K = 4 * (M * M).trace()             # = R_abcd R^abcd
K = gowdy_on_shell(K, P, L)

a, b, c, d = sp.symbols("a b c d", real=True)
K = K.subs({sp.diff(P, x, 2): c / t**2, sp.diff(P, t, x): d / t**2})
K = K.subs({sp.diff(P, t): a / t, sp.diff(P, x): b / t})
Phi = sp.expand(sp.simplify(K * sp.exp(L) * t**3))
free = Phi.free_symbols
print("Phi(a,b,c,d) =", sp.factor(Phi))
print("free symbols of Phi:", sorted(map(str, free)))
ok &= free <= {a, b, c, d} and not Phi.has(P) and not Phi.has(L)

v = sp.Symbol("v", real=True)
phi0 = sp.factor(Phi.subs({a: v, b: 0, c: 0, d: 0}))
print("Phi(v,0,0,0) =", phi0)
# positivity on [1/4, 3/4]: with u = v^2, d/du[(1-u)^2 (u+3)] = (1-u)(-3u-5) < 0 on [0,1),
# so Phi(v,0,0,0) is decreasing on [0,1) and its minimum on [1/4,3/4] is at v = 3/4.
u = sp.Symbol("u")
fu = (1 - u)**2 * (u + 3)
dfu = sp.factor(sp.diff(fu, u))
print("d/du[(1-u)^2(u+3)] =", dfu)
ok &= sp.simplify(dfu - (1 - u) * (-3 * u - 5)) == 0
ok &= sp.simplify(phi0 - fu.subs(u, v**2) / 4) == 0
mn = phi0.subs(v, sp.Rational(3, 4))
print("min of Phi(v,0,0,0) on [1/4,3/4] = Phi(3/4,0,0,0) =", mn, "~", float(mn))
ok &= mn > 0
print("Phi(1/2,0,0,0) =", phi0.subs(v, sp.Rational(1, 2)))

# cross-check against the Kasner metric: P = v log t, L = v^2 log t, exact Kretschmann
gK = metric(v * sp.log(t), v**2 * sp.log(t))
_, RdK, _ = curvature(gK)
MK = curvature_operator(gK, RdK)
KK = sp.simplify(4 * (MK * MK).trace())
kas = sp.simplify(KK - sp.exp(-v**2 * sp.log(t)) * t**-3 * phi0) == 0
print("Kasner cross-check (exact Kretschmann of P=v log t, L=v^2 log t):", kas)
ok &= kas
print("PASS" if ok else "FAIL")
