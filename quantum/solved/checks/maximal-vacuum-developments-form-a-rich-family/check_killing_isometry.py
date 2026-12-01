"""Lemmas 5.3 and 5.4 of the document: Killing equations and the pulled-back metric.

(a) For X = Y(t,x,y,z) d_y + Z(t,x,y,z) d_z, the Killing equations L_X g = 0 for the metric
    eq. (3.2) are exactly
        Y_t = Y_x = Z_t = Z_x = 0,  Y_y = 0,  Z_z = 0,  e^P Y_z + e^{-P} Z_y = 0.
(b) For Phi(t,x,y,z) = (c t, xi(t,x), M (y,z)^T + beta(t,x)) with constant c > 0 and constant
    invertible M, the pull-back Phi^* g_b has the coefficients listed by the script; the proof
    reads off  d beta = 0,  xi_t = 0,  xi_x = +-c,  M diagonal or antidiagonal.
"""
import sympy as sp
from gowdy_common import t, x, y, z, X, metric

ok = True
P = sp.Function("P")(t, x)
L = sp.Function("L")(t, x)
g = metric(P, L)

# (a) Lie derivative of g along X = Y d_y + Z d_z
Y = sp.Function("Y")(t, x, y, z)
Zf = sp.Function("Z")(t, x, y, z)
V = [0, 0, Y, Zf]
LX = sp.Matrix(4, 4, lambda m, n: sum(V[r] * sp.diff(g[m, n], X[r]) for r in range(4))
               + sum(g[r, n] * sp.diff(V[r], X[m]) for r in range(4))
               + sum(g[m, r] * sp.diff(V[r], X[n]) for r in range(4)))
names = "txyz"
nonzero = {f"{names[m]}{names[n]}": sp.factor(LX[m, n]) for m in range(4) for n in range(m, 4) if sp.simplify(LX[m, n]) != 0}
for k, v in nonzero.items():
    print(f"(a) (L_X g)_{k} =", v)
expected = {"ty": g[2, 2] * sp.diff(Y, t), "tz": g[3, 3] * sp.diff(Zf, t),
            "xy": g[2, 2] * sp.diff(Y, x), "xz": g[3, 3] * sp.diff(Zf, x),
            "yy": 2 * g[2, 2] * sp.diff(Y, y), "zz": 2 * g[3, 3] * sp.diff(Zf, z),
            "yz": g[2, 2] * sp.diff(Y, z) + g[3, 3] * sp.diff(Zf, y)}
match = set(nonzero) == set(expected) and all(sp.simplify(nonzero[k] - expected[k]) == 0 for k in expected)
print("    matches the listed system:", match)
ok &= match

# (b) pull-back of g_b = metric(Pb, Lb) by Phi
Pb = sp.Function("Pb")
Lb = sp.Function("Lb")
c = sp.Symbol("c", positive=True)
M11, M12, M21, M22 = sp.symbols("M11 M12 M21 M22", real=True)
xi = sp.Function("xi")(t, x)
b1 = sp.Function("beta1")(t, x)
b2 = sp.Function("beta2")(t, x)
newc = [c * t, xi, M11 * y + M12 * z + b1, M21 * y + M22 * z + b2]
gb = metric(Pb(t, x), Lb(t, x))
gb_at = gb.subs({t: c * t, x: xi}, simultaneous=True)
Jac = sp.Matrix(4, 4, lambda i, j: sp.diff(newc[i], X[j]))
pull = sp.simplify(Jac.T * gb_at * Jac)
for (i, j) in [(0, 1), (0, 2), (1, 2), (0, 0), (1, 1), (2, 3)]:
    print(f"(b) (Phi^* g_b)_{names[i]}{names[j]} =", sp.factor(pull[i, j]))
# mixed base-transverse coefficients: (t,y),(t,z) as a linear system in (beta1_t, beta2_t) has matrix
# t~ * diag(e^{Pb}, e^{-Pb}) composed with M^T  -> invertible, so beta_t = 0; same for beta_x.
ty, tz = pull[0, 2], pull[0, 3]
A = sp.Matrix([[sp.diff(ty, sp.diff(b1, t)), sp.diff(ty, sp.diff(b2, t))],
               [sp.diff(tz, sp.diff(b1, t)), sp.diff(tz, sp.diff(b2, t))]])
detA = sp.factor(sp.simplify(A.det()))
print("    det of the (beta1_t, beta2_t) system in (t,y),(t,z):", detA)
ok &= sp.simplify(detA - (c * t)**2 * (M11 * M22 - M12 * M21)) == 0
xy, xz = pull[1, 2], pull[1, 3]
Ax = sp.Matrix([[sp.diff(xy, sp.diff(b1, x)), sp.diff(xy, sp.diff(b2, x))],
                [sp.diff(xz, sp.diff(b1, x)), sp.diff(xz, sp.diff(b2, x))]])
detAx = sp.factor(sp.simplify(Ax.det()))
print("    det of the (beta1_x, beta2_x) system in (x,y),(x,z):", detAx)
ok &= sp.simplify(detAx - (c * t)**2 * (M11 * M22 - M12 * M21)) == 0
# the mixed coefficients are linear in d beta (no other terms):
lin = all(sp.simplify(e.subs({b1: 0, b2: 0}).doit()) == 0 for e in (ty, tz, xy, xz))
print("    mixed base-transverse coefficients vanish when beta is constant:", lin)
ok &= lin
# Gram matrix of the transverse block, beta constant
gram = sp.simplify(pull[2:, 2:].subs({b1: 0, b2: 0}).doit())
print("(b) transverse block (beta const):", gram)
offd = sp.factor(gram[0, 1])
print("    off-diagonal:", offd, " (vanishes for two values of e^{2 Pb} iff M11 M12 = M21 M22 = 0)")
ok &= sp.simplify(offd - c * t * (M11 * M12 * sp.exp(Pb(c * t, xi)) + M21 * M22 * sp.exp(-Pb(c * t, xi)))) == 0
print("PASS" if ok else "FAIL")
