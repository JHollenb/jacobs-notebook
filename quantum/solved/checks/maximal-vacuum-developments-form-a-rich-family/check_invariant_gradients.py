"""Lemma 5.1 of the document: independence of the gradients of two curvature invariants.

Let calR be the curvature operator on 2-forms and I = tr(calR^2), J = tr(calR^3).
For the family member with P = w log t + eps Q, w = 1/2, Q(1,x) = q(x), Q_t(1,x) = 0, we compute

    Delta(eps) = I_t J_x - I_x J_t   at (t, x) = (1, 0)

to first order in eps. Delta(0) = 0 because the eps = 0 metric (Kasner) does not depend on x.
The claim is  d Delta/d eps |_{eps=0} = kappa * q'''(0)  with an explicit kappa != 0, and no
dependence on q(0), q'(0), q''(0), q''''(0), ...

Method. First-order quantities depend only on the first-order perturbation of the metric, which is
    P = w log t + eps Q,   L = w^2 log t + 2 w eps Q        (exact to first order in eps; see the proof of Lemma 5.1),
so we use that metric with Q an arbitrary function and take d/d eps at eps = 0. Derivatives of Q at
(1, 0) are then replaced by their values forced by the linear equation Q_tt = Q_xx - Q_t/t and the
data Q(1,x) = q(x), Q_t(1,x) = 0, with q^(k)(0) =: q_k left symbolic.
"""
import sympy as sp
from math import comb, factorial
from gowdy_common import t, x, metric, curvature, curvature_operator

ok = True
w = sp.Rational(1, 2)
eps = sp.Symbol("epsilon")
Q = sp.Function("Q")(t, x)
qs = sp.symbols("q0:9")
g = metric(w * sp.log(t) + eps * Q, w**2 * sp.log(t) + 2 * w * eps * Q)
_, Rdown, _ = curvature(g)
M = curvature_operator(g, Rdown)
M2 = M * M
I = M2.trace()
J = (M2 * M).trace()

# t-derivatives of Q at t = 1 as polynomials in x (q as a Taylor polynomial with symbolic jet)
qpoly = sum(qs[k] * x**k / factorial(k) for k in range(len(qs)))
D = [qpoly, sp.Integer(0)]
for n in range(0, 4):  # D_{n+2} = D_n'' - sum_k C(n,k) (-1)^{n-k} (n-k)! D_{k+1}
    D.append(sp.expand(sp.diff(D[n], x, 2)
                       - sum(comb(n, k) * (-1)**(n - k) * factorial(n - k) * D[k + 1] for k in range(n + 1))))

def at_point(expr):
    reps = {}
    for der in expr.atoms(sp.Derivative):
        i = sum(c for v, c in der.variable_count if v == t)
        j = sum(c for v, c in der.variable_count if v == x)
        reps[der] = sp.diff(D[i], x, j).subs(x, 0)
    expr = expr.xreplace(reps)
    return sp.simplify(expr.subs(Q, qs[0]).subs({t: 1, x: 0}))

I0, J0 = I.subs(eps, 0), J.subs(eps, 0)
I1, J1 = sp.diff(I, eps).subs(eps, 0), sp.diff(J, eps).subs(eps, 0)
I0t, J0t = at_point(sp.diff(I0, t)), at_point(sp.diff(J0, t))
I0x, J0x = at_point(sp.diff(I0, x)), at_point(sp.diff(J0, x))
I1x, J1x = at_point(sp.diff(I1, x)), at_point(sp.diff(J1, x))
print("background at t=1: I =", at_point(I0), " J =", at_point(J0))
print("background I_t, J_t at (1,0):", I0t, J0t, " I_x, J_x:", I0x, J0x)
ok &= I0x == 0 and J0x == 0 and I0t != 0
print("first-order I_x:", sp.expand(I1x))
print("first-order J_x:", sp.expand(J1x))
Delta1 = sp.expand(I0t * J1x - I1x * J0t)
print("d Delta/d eps at eps=0:", Delta1)
kappa = sp.simplify(Delta1 / qs[3])
only_q3 = sp.simplify(sp.diff(Delta1, qs[3], 2)) == 0 and Delta1.free_symbols == {qs[3]}
print("depends only (linearly) on q'''(0):", only_q3, "; kappa =", kappa, "~", float(kappa))
ok &= only_q3 and kappa != 0

# Value for the family: q'''(0) = -(10 pi)^3 (check_profile.py)
print("Delta'(0) for the family = kappa * (-(10 pi)^3) =", sp.simplify(kappa * -(10 * sp.pi)**3))
print("PASS" if ok else "FAIL")
