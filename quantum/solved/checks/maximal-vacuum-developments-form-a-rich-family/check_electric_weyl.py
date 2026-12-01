"""Remark 5.2 of the document (cross-check only; not used in the proof).

Electric part of the Weyl tensor for the unit normal n = N^{-1} d_t, orthonormal frame
e_x = N^{-1} d_x, e_y = (t e^P)^{-1/2} d_y, e_z = (t e^{-P})^{-1/2} d_z, on the slice t = 1, to first
order in eps (w = 1/2):
    E = (1 - w eps q) diag(e_x, e_y, e_z) + (eps q''/2) diag(0, -1, 1),
    (e_x, e_y, e_z) = (-3/16, 3/64, 9/64),
and the coefficient  (3/2)(e_z^2 - e_y^2) - (3 J0 / (2 I0))(e_z - e_y) = 945/26624,
I0 = sum e_i^2, J0 = sum e_i^3. Also checks that the constant kappa of check_invariant_gradients.py
equals 4 (w^2 + 3) I0 * 945/26624 (the same statement in the normalization I = tr calR^2).
"""
import sympy as sp
from math import comb, factorial
from gowdy_common import t, x, metric, curvature

ok = True
w = sp.Rational(1, 2)
eps = sp.Symbol("epsilon")
Q = sp.Function("Q")(t, x)
qs = sp.symbols("q0:7")
g = metric(w * sp.log(t) + eps * Q, w**2 * sp.log(t) + 2 * w * eps * Q)
_, Rdown, Ric = curvature(g)

qpoly = sum(qs[k] * x**k / factorial(k) for k in range(len(qs)))
D = [qpoly, sp.Integer(0)]
for n in range(0, 3):
    D.append(sp.expand(sp.diff(D[n], x, 2)
                       - sum(comb(n, k) * (-1)**(n - k) * factorial(n - k) * D[k + 1] for k in range(n + 1))))

def on_slice(expr):
    """Evaluate at t = 1 as a function of x, using the jets of Q on the slice."""
    reps = {}
    for der in expr.atoms(sp.Derivative):
        i = sum(c for v, c in der.variable_count if v == t)
        j = sum(c for v, c in der.variable_count if v == x)
        reps[der] = sp.diff(D[i], x, j)
    return expr.xreplace(reps).subs(Q, qpoly).subs(t, 1)

q, q2 = sp.symbols("q q2")  # q(x) and q''(x) at the point, for display
E = []
for i in (1, 2, 3):
    Eii = Rdown(i, 0, i, 0) / (g[i, i] * (-g[0, 0]))
    e0 = sp.simplify(on_slice(Eii.subs(eps, 0)))
    e1 = sp.expand(sp.simplify(on_slice(sp.diff(Eii, eps).subs(eps, 0))).subs(x, 0))
    E.append((e0, e1))
ex = [sp.Rational(-3, 16), sp.Rational(3, 64), sp.Rational(9, 64)]
print("background E at t=1:", [e[0] for e in E])
ok &= [e[0] for e in E] == ex
claim1 = [-w * qs[0] * ex[0], -w * qs[0] * ex[1] - qs[2] / 2, -w * qs[0] * ex[2] + qs[2] / 2]
print("first-order E at (1,0):", [e[1] for e in E])
diff = [sp.simplify(E[k][1] - claim1[k]) for k in range(3)]
print("difference from (1 - w eps q) e_i + (eps q''/2)(0,-1,1):", diff)
ok &= all(d == 0 for d in diff)
# Ricci vanishes on the slice to first order (consistency of the jets)
ricok = all(sp.simplify(on_slice(sp.diff(Ric[a, b], eps).subs(eps, 0)).subs(x, 0)) == 0
            for a in range(4) for b in range(4))
print("first-order Ricci at (1,0) vanishes:", ricok)
ok &= ricok

I0 = sum(e**2 for e in ex)
J0 = sum(e**3 for e in ex)
coef = sp.Rational(3, 2) * (ex[2]**2 - ex[1]**2) - 3 * J0 / (2 * I0) * (ex[2] - ex[1])
print("I0 =", I0, " J0 =", J0, " coefficient =", coef)
ok &= coef == sp.Rational(945, 26624)
kappa = 4 * (w**2 + 3) * I0 * coef
print("4 (w^2+3) I0 * coefficient =", kappa, " (check_invariant_gradients.py reports 110565/4194304)")
ok &= kappa == sp.Rational(110565, 4194304)
print("PASS" if ok else "FAIL")
