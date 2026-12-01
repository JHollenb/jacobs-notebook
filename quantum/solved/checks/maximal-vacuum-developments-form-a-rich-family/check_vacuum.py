"""Lemma 3.2 and Proposition 3.4(3) of the document.

(a) The metric g = N^2(-dt^2+dx^2) + t(e^P dy^2 + e^{-P} dz^2), N^2 = e^{L/2} t^{-1/2},
    is Ricci flat whenever P_tt + P_t/t - P_xx = 0, L_t = t(P_t^2+P_x^2), L_x = 2 t P_t P_x.
    Here P and L are arbitrary functions of (t, x): this is the exact (nonlinear) statement.
(b) Integrability: d_x[t(P_t^2+P_x^2)] - d_t[2 t P_t P_x] = -2 t P_x (P_tt + P_t/t - P_xx).
(c) With t = e^{-s}: Q_tt + Q_t/t = e^{2s} Q_ss  (so the wave equation is Q_ss = e^{-2s} Q_xx).
(d) P = w log t solves the wave equation; L_s = -[(t P_t)^2 + (t P_x)^2] for s = -log t.
(e) Gram determinant of d_y, d_z equals t^2.
"""
import sympy as sp
from gowdy_common import t, x, X, metric, curvature, gowdy_on_shell

ok = True
P = sp.Function("P")(t, x)
L = sp.Function("L")(t, x)
g = metric(P, L)
_, _, Ric = curvature(g)
ric = sp.Matrix(4, 4, lambda a, b: sp.simplify(gowdy_on_shell(Ric[a, b], P, L)))
print("(a) Ricci tensor on shell:", ric.tolist())
ok &= ric == sp.zeros(4, 4)
# negative control: without imposing the field equations the Ricci tensor is not zero
ctrl = sp.simplify(Ric[1, 1]) != 0
print("    control (no equations imposed): Ric_xx nonzero:", ctrl)
ok &= ctrl

Pt, Px = sp.diff(P, t), sp.diff(P, x)
lhs = sp.diff(t * (Pt**2 + Px**2), x) - sp.diff(2 * t * Pt * Px, t)
rhs = -2 * t * Px * (sp.diff(P, t, 2) + Pt / t - sp.diff(P, x, 2))
b = sp.simplify(lhs - rhs) == 0
print("(b) integrability identity holds:", b)
ok &= b

s = sp.Symbol("s", real=True)
Qs = sp.Function("Qs")(s, x)          # Q as a function of (s, x)
Qt = Qs.subs(s, -sp.log(t))           # Q(t, x) = Qs(-log t, x)
wave_t = sp.diff(Qt, t, 2) + sp.diff(Qt, t) / t
target = (sp.exp(2 * s) * sp.diff(Qs, s, 2)).subs(s, -sp.log(t))
c = sp.simplify(sp.expand(wave_t.doit() - target.doit())) == 0
print("(c) Q_tt + Q_t/t = e^{2s} Q_ss:", c)
ok &= c

w = sp.Symbol("w", positive=True)
d1 = sp.simplify(sp.diff(w * sp.log(t), t, 2) + sp.diff(w * sp.log(t), t) / t) == 0
Lfun = sp.Function("L")(t, x)
# L_s = dL/ds = -t L_t when t = e^{-s}
d2 = sp.simplify(-t * (t * (Pt**2 + Px**2)) + ((t * Pt)**2 + (t * Px)**2)) == 0
print("(d) w log t solves the wave equation:", d1, "; L_s = -[(tP_t)^2+(tP_x)^2]:", d2)
ok &= d1 and d2

gram = sp.simplify(g[2, 2] * g[3, 3] - g[2, 3]**2)
print("(e) Gram determinant of (d_y, d_z):", gram)
ok &= sp.simplify(gram - t**2) == 0

# (f) second fundamental form of the slice t = 1, K_ij = (2N)^{-1} d_t g_ij, for the data of Section 3.4:
#     P(1,x) = eps q, P_t(1,x) = w = 1/2, P_x(1,x) = eps q', L(1,x) = eps q, L_t = t(P_t^2 + P_x^2).
eps, q0, q1 = sp.symbols("epsilon q q1", real=True)
dg = [sp.diff(g[i, i], t) for i in (1, 2, 3)]
N = sp.sqrt(-g[0, 0])
Kd = [e / (2 * N) for e in dg]
Kd = [gowdy_on_shell(e, P, L) for e in Kd]
vals = {sp.diff(P, t): sp.Rational(1, 2), sp.diff(P, x): eps * q1}
Kd = [sp.simplify(e.subs(vals).subs({P: eps * q0, L: eps * q0}).subs(t, 1)) for e in Kd]
claim = [sp.exp(eps * q0 / 4) * (eps**2 * q1**2 / 2 - sp.Rational(3, 8)) / 2,
         sp.Rational(3, 4) * sp.exp(eps * q0 * sp.Rational(3, 4)),
         sp.Rational(1, 4) * sp.exp(-eps * q0 * sp.Rational(5, 4))]
fk = all(sp.simplify(a_ - b_) == 0 for a_, b_ in zip(Kd, claim))
print("(f) K_xx, K_yy, K_zz at t=1:", Kd, " match:", fk)
ok &= fk

print("PASS" if ok else "FAIL")
