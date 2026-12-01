"""Shared symbolic set-up for the checks.

Metric (eq. (3.2) of the document):
    g = N^2 (-dt^2 + dx^2) + t (e^P dy^2 + e^{-P} dz^2),   N^2 = e^{L/2} t^{-1/2},
with P = P(t, x), L = L(t, x) (L is the document's lambda).

Curvature convention: R^a_{bcd} = d_c Gamma^a_{bd} - d_d Gamma^a_{bc}
+ Gamma^a_{ce} Gamma^e_{bd} - Gamma^a_{de} Gamma^e_{bc};  Ric_{bd} = R^a_{bad}.
"""
import sympy as sp

t = sp.Symbol("t", positive=True)
x, y, z = sp.symbols("x y z", real=True)
X = (t, x, y, z)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def metric(P, L):
    N2 = sp.exp(L / 2) / sp.sqrt(t)
    return sp.diag(-N2, N2, t * sp.exp(P), t * sp.exp(-P))


def curvature(g):
    """Return (Gamma, Rdown, Ric) for a diagonal metric g on coordinates X."""
    gi = sp.diag(*[1 / g[i, i] for i in range(4)])
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b])
                                         - sp.diff(g[b, c], X[d])) for d in range(4)) / 2)
             for c in range(4)] for b in range(4)] for a in range(4)]

    def rup(a, b, c, d):
        r = sp.diff(Gam[a][b][d], X[c]) - sp.diff(Gam[a][b][c], X[d])
        r += sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c] for e in range(4))
        return r

    Rup = {}
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(c + 1, 4):
                    Rup[a, b, c, d] = rup(a, b, c, d)
                    Rup[a, b, d, c] = -Rup[a, b, c, d]
            for c in range(4):
                Rup[a, b, c, c] = sp.Integer(0)

    def Rdown(a, b, c, d):
        return g[a, a] * Rup[a, b, c, d]

    Ric = sp.Matrix(4, 4, lambda b, d: sum(Rup[a, b, a, d] for a in range(4)))
    return Gam, Rdown, Ric


def curvature_operator(g, Rdown):
    """Curvature operator on 2-forms in the coordinate bivector basis PAIRS.

    calR^A_B = G^{AA} R_{AB}, with G_{AA} = g_aa g_bb for A = (a, b) (diagonal metric).
    Its traces tr(calR^k) are scalar invariants; the Kretschmann scalar is 4 tr(calR^2).
    """
    n = len(PAIRS)
    M = sp.zeros(n, n)
    for i, (a, b) in enumerate(PAIRS):
        for j, (c, d) in enumerate(PAIRS):
            M[i, j] = Rdown(a, b, c, d) / (g[a, a] * g[b, b])
    return M


def gowdy_on_shell(expr, P, L):
    """Eliminate all derivatives of L and the t-t derivatives of P using

        P_tt = P_xx - P_t / t,  L_t = t (P_t^2 + P_x^2),  L_x = 2 t P_t P_x,

    for second-order expressions (enough for curvature, not for its derivatives).
    """
    Pt, Px = sp.diff(P, t), sp.diff(P, x)
    Lt = t * (Pt**2 + Px**2)
    Lx = 2 * t * Pt * Px
    expr = expr.subs({sp.diff(L, t, 2): sp.diff(Lt, t),
                      sp.diff(L, t, x): sp.diff(Lt, x),
                      sp.diff(L, x, 2): sp.diff(Lx, x)})
    expr = expr.subs({sp.diff(L, t): Lt, sp.diff(L, x): Lx})
    expr = expr.subs(sp.diff(P, t, 2), sp.diff(P, x, 2) - sp.diff(P, t) / t)
    return expr
