#!/usr/bin/env python3
"""Checks the "Composite moduli" paragraph of Section 3 of linearization-boundary-paper.md.

  * Weyl covariance and the position law |<z|U_G|x>|^2 = g/N for z = a x (mod g), g = gcd(b, N),
    on dense unitaries for composite odd N, including N with a square factor;
  * the full position law for U_C^t, t < 40, at N = 15, 21, 33, 35, 39, where proper divisors g of N
    occur as gcd(b, N) (random words at squarefree N give only g = 1 and N);
  * the overlap |<psi_s|psi_t>|^2 = gcd(N, b_{t-s})/N for psi_t = U^t |0>, U a Weil operator of the
    golden matrix C = [[2,1],[1,1]], with b_t = F_{2t} the upper-right entry of C^t;
  * the arithmetic for N = 109 * 653 at step 54 (b = 3706, support 653, every nonzero outcome
    has gcd(N, z) = 109), and the first steps with gcd(N, b_t) = 109.
Exit status 0 and "ALL PASS" if every check holds.  Needs numpy.
"""
import sys
from math import gcd

import numpy as np

RESULTS = []


def check(name, ok):
    RESULTS.append((name, bool(ok)))
    print(("PASS  " if ok else "FAIL  ") + name)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def matmul(A, B):
    return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]


def matpow(A, t):
    R = [[1, 0], [0, 1]]
    for _ in range(t):
        R = matmul(R, A)
    return R


class Weil:
    """Dense Weil operators on C^N, N odd, with D(q,m)|z> = w^{m(z + q/2)}|z+q>."""

    def __init__(self, N):
        self.N = N
        self.w = np.exp(2j * np.pi / N)
        self.half = pow(2, -1, N)
        z = np.arange(N)
        # chirp realizes Lambda = [[1,0],[1,1]]; Fourier realizes J = [[0,1],[-1,0]]
        self.L = np.diag(self.w ** ((z * z * self.half) % N))
        self.F = np.array([[self.w ** (-(a * b) % N) for b in range(N)] for a in range(N)]).T / np.sqrt(N)
        # F|z> = N^{-1/2} sum_y w^{-zy} |y>  => matrix entry F[y, z]

    def D(self, q, m):
        N = self.N
        M = np.zeros((N, N), dtype=complex)
        for z in range(N):
            M[(z + q) % N, z] = self.w ** ((m * (z + q * self.half)) % N)
        return M


def word_unitary(W, word):
    """word: list of 'L', 'F', 'Li', 'Fi'; returns (matrix in SL2(Z), unitary)."""
    Lam = [[1, 0], [1, 1]]
    Jm = [[0, 1], [-1, 0]]
    inv = {'L': [[1, 0], [-1, 1]], 'F': [[0, -1], [1, 0]]}
    G = [[1, 0], [0, 1]]
    U = np.eye(W.N, dtype=complex)
    for s in word:
        if s == 'L':
            G, U = matmul(G, Lam), U @ W.L
        elif s == 'F':
            G, U = matmul(G, Jm), U @ W.F
        elif s == 'Li':
            G, U = matmul(G, inv['L']), U @ W.L.conj().T
        elif s == 'Fi':
            G, U = matmul(G, inv['F']), U @ W.F.conj().T
    return G, U


rng = np.random.default_rng(7)

# ---- position law on composite odd N ---------------------------------------------------------
for N in (9, 15, 21, 25, 35, 45):
    W = Weil(N)
    ok_cov = True
    ok_law = True
    gs_seen = set()
    for _ in range(12):
        word = list(rng.choice(['L', 'F', 'Li', 'Fi'], size=int(rng.integers(3, 9))))
        G, U = word_unitary(W, word)
        # covariance: U D(v) U^dag = D(G v)  (matrices act on column vectors (q, m))
        for _ in range(3):
            q, m = int(rng.integers(0, N)), int(rng.integers(0, N))
            lhs = U @ W.D(q, m) @ U.conj().T
            Gq = (G[0][0] * q + G[0][1] * m) % N
            Gm = (G[1][0] * q + G[1][1] * m) % N
            ok_cov = ok_cov and np.allclose(lhs, W.D(Gq, Gm), atol=1e-9)
        a, b = G[0][0], G[0][1]
        g = gcd(b % N, N)
        gs_seen.add(g)
        P = np.abs(U) ** 2  # P[z, x] = |<z|U|x>|^2
        for x in range(N):
            for z in range(N):
                want = g / N if (z - a * x) % g == 0 else 0.0
                if abs(P[z, x] - want) > 1e-9:
                    ok_law = False
    check(f"N={N}: Weyl covariance of U_G for random words", ok_cov)
    check(f"N={N}: position law g/N on z = a x (mod g); gcds seen {sorted(gs_seen)}", ok_law)

# ---- full position law for powers of the golden matrix, with proper divisors g of N --------------------
# Random words rarely give a proper divisor of a squarefree N, so use U = U_C^t, t < 40.
for N in (15, 21, 33, 35, 39):
    W = Weil(N)
    G1, U1 = word_unitary(W, ['Fi', 'Li', 'F', 'L'])
    assert G1 == [[2, 1], [1, 1]], G1
    Ut = np.eye(N, dtype=complex)
    Gt = [[1, 0], [0, 1]]
    gs_seen = set()
    ok_law = True
    for t in range(1, 40):
        Ut = U1 @ Ut
        Gt = matmul(Gt, [[2, 1], [1, 1]])
        a, b = Gt[0][0] % N, Gt[0][1] % N
        g = gcd(b, N)
        gs_seen.add(g)
        P = np.abs(Ut) ** 2
        X, Z = np.meshgrid(np.arange(N), np.arange(N))  # P[z, x]
        want = np.where((Z - a * X) % g == 0, g / N, 0.0)
        ok_law = ok_law and np.allclose(P, want, atol=1e-9)
    proper = sorted(g for g in gs_seen if 1 < g < N)
    check(f"N={N}: full position law for U_C^t, t<40, all x, z; gcds seen {sorted(gs_seen)}",
          ok_law and len(proper) > 0)

# ---- overlap of U^s|0> and U^t|0> for the golden matrix -----------------------------------------
Cg = [[2, 1], [1, 1]]
for N in (15, 21, 35, 45, 63):
    W = Weil(N)
    # C = T Lambda with T = F^-1 L^-1 F   (T = [[1,1],[0,1]])
    G, U = word_unitary(W, ['Fi', 'Li', 'F', 'L'])
    assert G == Cg, G
    psi = [np.eye(N, dtype=complex)[:, 0]]
    for t in range(1, 13):
        psi.append(U @ psi[-1])
    ok = True
    seen = set()
    for s in range(0, 13):
        for t in range(0, 13):
            ov = abs(np.vdot(psi[s], psi[t])) ** 2
            d = abs(t - s)
            b = matpow(Cg, d)[0][1] if d else 0
            want = gcd(N, b) / N if d else 1.0
            seen.add(gcd(N, b) if d else N)
            ok = ok and abs(ov - want) < 1e-9
    check(f"N={N}: |<psi_s|psi_t>|^2 = gcd(N, b_|t-s|)/N for 0<=s,t<=12; gcd values {sorted(seen)}", ok)

# ---- N = 109 * 653 ----------------------------------------------------------------------------------
N = 109 * 653
check("109 * 653 = 71177", N == 71177)
b54 = matpow(Cg, 54)[0][1]
check("b_54 = F_108 and C^54 has upper-right entry F_108", b54 == fib(108))
check("b_54 = 3706 mod N", b54 % N == 3706)
check("gcd(N, 3706) = 109, support size N/g = 653", gcd(N, 3706) == 109 and N // gcd(N, 3706) == 653)
supp = [z for z in range(N) if z % 109 == 0]
check("support {z: 109 | z} has 653 points; every nonzero one has gcd(N, z) = 109",
      len(supp) == 653 and all(gcd(N, z) == 109 for z in supp if z != 0) and gcd(N, 0) == N)
check("probability of a nonzero outcome is 1 - 1/653", abs((len(supp) - 1) / len(supp) - (1 - 1 / 653)) < 1e-15)
first = [t for t in range(1, 200) if gcd(N, fib(2 * t) % N) == 109]
check(f"steps t < 200 with gcd(N, b_t) = 109 are {first[:3]}... (multiples of 27); no step gives 653 or N",
      first == [27, 54, 81, 108, 135, 162, 189]
      and all(gcd(N, fib(2 * t) % N) in (1, 109) for t in range(1, 200)))
check("step 27: b = 50794 mod N", fib(54) % N == 50794)
check("classical route: gcd(F_108 mod N, N) = 109", gcd(fib(108) % N, N) == 109)

bad = [n for n, ok in RESULTS if not ok]
print(f"\n{len(RESULTS) - len(bad)}/{len(RESULTS)} checks passed")
print("ALL PASS" if not bad else "FAIL: " + "; ".join(bad))
sys.exit(1 if bad else 0)
