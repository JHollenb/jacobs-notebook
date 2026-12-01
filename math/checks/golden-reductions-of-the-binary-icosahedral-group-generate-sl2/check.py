"""Checks for 'Two Galois-conjugate reductions of the binary icosahedral group generate SL_2(Z/109^e)'.

Exact arithmetic throughout (Q(phi) as pairs of Fractions; integers mod p^K).
  python3 check.py            (the generation-mod-p closures dominate; about 30-50 s)
  python3 check.py --quick    (skips the breadth-first closures)
"""
import sys
from fractions import Fraction as Fr

QUICK = "--quick" in sys.argv


# ---- Q(phi), phi^2 = phi + 1, elements r + s*phi -------------------------------------
class Qp:
    def __init__(self, r, s=0):
        self.r, self.s = Fr(r), Fr(s)

    def __add__(self, o):
        return Qp(self.r + o.r, self.s + o.s)

    def __sub__(self, o):
        return Qp(self.r - o.r, self.s - o.s)

    def __neg__(self):
        return Qp(-self.r, -self.s)

    def __mul__(self, o):  # (r+s f)(u+v f) = ru + (rv+su) f + sv (f+1)
        return Qp(self.r * o.r + self.s * o.s, self.r * o.s + self.s * o.r + self.s * o.s)

    def __eq__(self, o):
        return self.r == o.r and self.s == o.s

    def __hash__(self):
        return hash((self.r, self.s))

    def sigma(self):  # phi -> 1 - phi
        return Qp(self.r + self.s, -self.s)

    def ev(self, phi, n):
        return (self.r.numerator * pow(self.r.denominator, -1, n)
                + self.s.numerator * pow(self.s.denominator, -1, n) * phi) % n


PHI = Qp(0, 1)
ZERO, ONE = Qp(0), Qp(1)
HALF = Qp(Fr(1, 2))


def qmul(x, y):
    a1, b1, c1, d1 = x
    a2, b2, c2, d2 = y
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
            a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
            a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qsigma(x):
    return tuple(c.sigma() for c in x)


s = (ZERO, ONE, ZERO, ZERO)
phinv = PHI - ONE
t = (HALF, -(HALF * PHI), HALF * phinv, ZERO)
ok = True

# Fact: s^2 = t^3 = (st)^5 = -1 and <s,t> has 120 elements.
minus1 = (-ONE, ZERO, ZERO, ZERO)
ok &= qmul(s, s) == minus1 and qmul(qmul(t, t), t) == minus1
st = qmul(s, t)
x = st
for _ in range(4):
    x = qmul(x, st)
ok &= x == minus1
group = {(ONE, ZERO, ZERO, ZERO)}
frontier = list(group)
while frontier:
    nxt = []
    for g in frontier:
        for h in (s, t):
            y = qmul(g, h)
            if y not in group:
                group.add(y)
                nxt.append(y)
    frontier = nxt
print("|<s,t>| =", len(group))
ok &= len(group) == 120

# The mixed word W = s^3 t^2 t^sigma t t^sigma t: scalar part (phi - 3)/8.
ts = qsigma(t)
W = s
for f in (s, s, t, t, ts, t, ts, t):
    W = qmul(W, f)
print("scalar part of W:", W[0].r, "+", W[0].s, "phi")
ok &= W[0] == Qp(Fr(-3, 8), Fr(1, 8))


# ---- matrices mod n -------------------------------------------------------------------
def mm(A, B, n):
    a, b, c, d = A
    e, f, g, h = B
    return ((a * e + b * g) % n, (a * f + b * h) % n, (c * e + d * g) % n, (c * f + d * h) % n)


def hensel_root(f, df, r, p, K):
    n = p
    for _ in range(K):
        n *= p
        r = (r - f(r) * pow(df(r), -1, n)) % n
    return r % p**K


def rho(q, phi, iota, n):
    a, b, c, d = (x.ev(phi, n) for x in q)
    return ((a + c * iota) % n, (-b + d * iota) % n, (b + d * iota) % n, (a - c * iota) % n)


p = 109
K = 7
n = p**K
phiK = hensel_root(lambda x: x * x - x - 1, lambda x: 2 * x - 1, 11, p, K)
iotaK = hensel_root(lambda x: x * x + 1, lambda x: 2 * x, 33, p, K)
S = rho(s, phiK, iotaK, n)
T = rho(t, phiK, iotaK, n)
Tp = rho(ts, phiK, iotaK, n)
red = lambda M, m: tuple(x % m for x in M)
print("mod 109: S", red(S, p), "T", red(T, p), "T'", red(Tp, p))
ok &= red(S, p) == (0, 108, 1, 0) and red(T, p) == (2, 60, 49, 108) and red(Tp, p) == (37, 104, 5, 73)
ok &= red(Tp, p) == red(rho(t, (1 - phiK) % n, iotaK, n), p)

Wm = S
for f in (S, S, T, T, Tp, T, Tp, T):
    Wm = mm(Wm, f, n)
Wbar = red(Wm, p)
print("W mod 109:", Wbar, " W from quaternion word:", red(rho(W, phiK, iotaK, n), p))
ok &= Wbar == (2, 67, 13, 0) and Wbar == red(rho(W, phiK, iotaK, n), p)
ok &= (Wbar[0] + Wbar[3]) % p == 2 and (Wbar[0] * Wbar[3] - Wbar[1] * Wbar[2]) % p == 1

# Images of 2I on the two branches, and the three conjugators of the lifting step.
img = {red(rho(q, phiK, iotaK, n), p) for q in group}
img2 = {red(rho(q, (1 - phiK) % n, iotaK, n), p) for q in group}
print("branch image sizes:", len(img), len(img2), " common:", len(img & img2))
ok &= len(img) == 120 and len(img2) == 120
for g in [(76, 0, 0, 33), (108, 0, 0, 108), (71, 4, 102, 38)]:
    ok &= g in img


def coords(Y, m):  # traceless Y -> (h, E, F)
    return (Y[0] % m, Y[1] % m, Y[2] % m)


Nbar = ((Wbar[0] - 1) % p, Wbar[1], Wbar[2], (Wbar[3] - 1) % p)
rows = []
for g in [(76, 0, 0, 33), (108, 0, 0, 108), (71, 4, 102, 38)]:
    gi = (g[3], -g[1] % p, -g[2] % p, g[0])
    rows.append(coords(mm(mm(g, Nbar, p), gi, p), p))
(a, b, c), (d, e, f), (g_, h, i) = rows
det = (a * (e * i - f * h) - b * (d * i - f * g_) + c * (d * h - e * g_)) % p
print("conjugate coordinates:", rows, " det mod 109 =", det)
ok &= rows == [(1, 42, 96), (1, 67, 13), (13, 52, 24)] and det == 11

# Lemma: W^(p^r) = I + p^r Nbar mod p^(r+1), r = 1..K-1, using the lifted W mod p^K.
P = Wm
for r in range(1, K):
    # P = W^(p^(r-1)) mod p^K ; raise to the p-th power
    Q = (1, 0, 0, 1)
    for _ in range(p):
        Q = mm(Q, P, n)
    P = Q
    m = p ** (r + 1)
    expect = tuple((x + p**r * y) % m for x, y in zip((1, 0, 0, 1), Nbar))
    ok &= red(P, m) == expect
print("W^(p^r) = I + p^r Nbar mod p^(r+1) for r=1..6:", ok)
print("v_109(tr W - 2) at level 7:", min(k for k in range(K + 1) if ((Wm[0] + Wm[3] - 2) % p ** (k + 1)) != 0))


# Breadth-first closure of <S, T, T'> mod p.
def closure_size(gens, m):
    seen = {(1, 0, 0, 1)}
    frontier = [(1, 0, 0, 1)]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                y = mm(g, h, m)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return len(seen)


if not QUICK:
    for q in (29, 41, 61, 89, 101, 109):
        ph = [r for r in range(q) if (r * r - r - 1) % q == 0][0]
        io = [r for r in range(q) if (r * r + 1) % q == 0][0]
        gens = [rho(x, ph, io, q) for x in (s, t)] + [rho(ts, ph, io, q)]
        size = closure_size(gens, q)
        print(f"p={q}: |<S,T,T'>| = {size}, |SL2(F_p)| = {q * (q * q - 1)}")
        ok &= size == q * (q * q - 1)
print("ALL CHECKS PASSED" if ok else "FAILURE")
