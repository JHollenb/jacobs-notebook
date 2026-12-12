"""Verify the golden-clock fidelity law and the SL_2(Z/109^e) generation proof.

Companion to ../golden-clock-fidelity-and-sl2-generation.md.
Exact integer arithmetic for every congruence; the quantum checks apply the
unitary U = F^dag L^-1 F L to vectors with FFTs (no dense N x N matrices).
Runs in well under two minutes and under 1 GB on a laptop.
"""

from fractions import Fraction
from collections import Counter
import math

import numpy as np

P = 109


# ---------------------------------------------------------------- matrices mod n
def mm(x, y, n):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % n, (a * f + b * h) % n, (c * e + d * g) % n, (c * f + d * h) % n)


def mpow(x, k, n):
    if k < 0:
        a, b, c, d = x
        x, k = ((d % n, -b % n, -c % n, a % n)), -k  # det 1 inverse
    r = (1 % n, 0, 0, 1 % n)
    while k:
        if k & 1:
            r = mm(r, x, n)
        x = mm(x, x, n)
        k >>= 1
    return r


def vp(x, p):
    if x == 0:
        return math.inf
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def order_mod(x, n):
    """Order of a det-1 matrix mod n by brute force (small n only)."""
    ident = (1 % n, 0, 0, 1 % n)
    y, k = x, 1
    while y != ident:
        y = mm(y, x, n)
        k += 1
    return k


C = (2, 1, 1, 1)


def section(title):
    print("\n== " + title)


# ------------------------------------------------------------ Result 1: arithmetic
def check_golden_arithmetic():
    section("R1.a golden map mod 109 and 109^2")
    p = P
    roots = [r for r in range(p) if (r * r - 3 * r + 1) % p == 0]
    print("roots of X^2-3X+1 mod 109:", roots, " product mod p:", roots[0] * roots[1] % p)
    lam = 12
    print("12^18, 12^27, 12^54 mod 109:", pow(lam, 18, p), pow(lam, 27, p), pow(lam, 54, p))
    # Hensel lift of 12 to mod p^2: f(r)=r^2-3r+1, f'(r)=2r-3
    lam2 = (lam - (lam * lam - 3 * lam + 1) * pow(2 * lam - 3, -1, p * p)) % (p * p)
    assert (lam2 * lam2 - 3 * lam2 + 1) % (p * p) == 0
    l54 = pow(lam2, 54, p * p)
    print("Hensel lift of 12 mod p^2:", lam2, " lambda^54 mod p^2 = 1 + p*", (l54 - 1) // p)
    mu54 = pow(pow(lam2, -1, p * p), 54, p * p)
    print("inverse root^54 = 1 + p*", ((mu54 - 1) // p) % p, " (expect -55 =", (-55) % p, ")")
    assert pow(lam, 54, p) == 1 and pow(lam, 27, p) == p - 1 and pow(lam, 18, p) != 1
    assert (l54 - 1) % p == 0 and ((l54 - 1) // p) % p == 55
    order1 = order_mod(C, p)
    c54 = mpow(C, 54, p * p)
    A = tuple(((x - y) // p) % p for x, y in zip(c54, (1, 0, 0, 1)))
    assert all((x - y) % p == 0 for x, y in zip(c54, (1, 0, 0, 1)))
    print("order of C mod 109:", order1, "  C^54 = I + p*A mod p^2 with A mod p =", A)
    assert order1 == 54 and A == (13, 26, 26, (-13) % p)
    twoC3 = ((2 * 2 - 3) * 13 % p, 2 * 13 % p, 2 * 13 % p, (2 * 1 - 3) * 13 % p)
    print("13(2C-3I) mod p:", twoC3, " 13*21 mod p:", 13 * 21 % p, " eigen 2*12-3, 2*100-3 mod p:", (2 * 12 - 3) % p, (2 * 100 - 3) % p)
    assert twoC3 == A
    # Fibonacci form of C^t and F_108
    fib = [0, 1]
    for _ in range(300):
        fib.append(fib[-1] + fib[-2])
    for t in range(1, 120):
        assert mpow(C, t, 10**30) == (fib[2 * t + 1] % 10**30, fib[2 * t] % 10**30, fib[2 * t] % 10**30, fib[2 * t - 1] % 10**30)
    print("C^t = [[F_{2t+1},F_{2t}],[F_{2t},F_{2t-1}]] checked for t<120;  v_109(F_108) =", vp(fib[108], p))
    assert vp(fib[108], p) == 1
    # order of C mod p^e and equation (1)
    for e in range(1, 7):
        n = p**e
        h = 54 * p ** (e - 1)
        assert mpow(C, h, n) == (1, 0, 0, 1)
        assert all(mpow(C, h // q, n) != (1, 0, 0, 1) for q in (2, 3, p) if h % q == 0)
    print("order of C mod 109^e = 54*109^(e-1) for e=1..6 (checked h and h/q for q|h prime)")
    count = 0
    ms = [m for m in range(-400, 401) if m != 0]
    ms += [s * u * p**k for k in range(1, 5) for u in (1, 2, 5, 108, 110, 54) for s in (1, -1)]
    for m in ms:
        s = 1 + vp(abs(m), p)
        u = m // p ** (s - 1)
        mod = p ** (s + 1)
        lhs = mpow(C, 54 * m, mod)
        rhs = tuple((i + p**s * u * a) % mod for i, a in zip((1, 0, 0, 1), A))
        assert lhs == rhs, (m, lhs, rhs)
        count += 1
    print(f"equation (1) C^(54m) = I + p^s u A mod p^(s+1) holds for {count} values of m (|m|<=400 and m=±u p^k, k<=4)")


def check_hypotheses_small_primes():
    section("R1.b hypotheses (H1)-(H2) at other odd primes")
    fib = [0, 1]
    for _ in range(2000):
        fib.append(fib[-1] + fib[-2])
    rows = []
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 101, 109]:
        h = order_mod(C, p)
        rows.append((p, h, vp(fib[2 * h], p), p % 4))
    print("p, h_p=ord(C mod p), v_p(F_{2h}), p mod 4:")
    print(rows)
    assert all(r[2] == 1 for r in rows)


# --------------------------------------------------------- Result 1: quantum model
class Weyl:
    """Finite Weyl model on Z/N, N=p^e, conventions of the note."""

    def __init__(self, p, e):
        self.p, self.e, self.N = p, e, p**e
        N = self.N
        self.inv2 = pow(2, -1, N)
        self.x = np.arange(N, dtype=np.int64)
        self.lens = np.exp(2j * np.pi * ((self.x * self.x % N) * self.inv2 % N) / N)

    def U(self, psi):  # U = F^dag L^-1 F L, F|x> = N^-1/2 sum_k w^{-kx}|k>
        return np.fft.ifft(np.conj(self.lens) * np.fft.fft(self.lens * psi, norm="ortho"), norm="ortho")

    def D(self, q, m, psi):  # D(q,m)|x> = w^{m(x+q/2)}|x+q>
        N = self.N
        q, m = q % N, m % N
        ph = np.exp(2j * np.pi * ((m * ((self.x + q * self.inv2) % N)) % N) / N)
        return np.roll(ph * psi, q)

    def Upow(self, psi, k):
        for _ in range(k):
            psi = self.U(psi)
        return psi


def check_covariance(model, rng):
    N = model.N
    worst = 0.0
    vs = [(1, 0), (0, 1), (1, 1)] + [tuple(int(t) for t in rng.integers(0, N, 2)) for _ in range(4)]
    for q, m in vs:
        psi = rng.normal(size=N) + 1j * rng.normal(size=N)
        cq, cm = (2 * q + m) % N, (q + m) % N
        lhs = model.U(model.D(q, m, psi))
        rhs = model.D(cq, cm, model.U(psi))
        worst = max(worst, np.max(np.abs(lhs - rhs)) / np.linalg.norm(psi))
    return worst


def srm_success(G):
    w, V = np.linalg.eigh(G)
    w = np.clip(w, 0, None)
    R = (V * np.sqrt(w)) @ V.conj().T
    return float(np.mean(np.abs(np.diag(R)) ** 2))


def closed_form_Pn(p, A12, A22, x, n):
    """p^-1 (sum_l sqrt(w_l))^2 with weights from the phase labels q(k)."""
    inv2 = pow(2, -1, p)
    lab = [(-A12 * inv2 * k * k - A22 * x * k) % p for k in range(p)]
    counts = np.zeros(p, dtype=object)
    counts[0] = 1
    for _ in range(n):
        new = np.zeros(p, dtype=object)
        for l in range(p):
            if counts[l]:
                for q in lab:
                    new[(l + q) % p] += counts[l]
        counts = new
    w = [int(c) / p**n for c in counts]
    return sum(math.sqrt(t) for t in w) ** 2 / p, counts


def check_quantum(p, e, x, rng, jmax=None, receiver=True):
    model = Weyl(p, e)
    N = p**e
    cov = check_covariance(model, rng)
    h = order_mod(C, p)
    ch = mpow(C, h, p * p)
    A = tuple(((t - i) // p) % p for t, i in zip(ch, (1, 0, 0, 1)))
    # Theorem 3: states U^{hj}|x>, j = 0..J-1 (J = p^{e-1} covers all residues of j, more if asked)
    J = jmax if jmax else max(p ** (e - 1), 2)
    psi = np.zeros(N, complex)
    psi[x] = 1
    states = []
    for j in range(J):
        states.append(psi)
        psi = model.Upow(psi, h)
    S = np.array(states)
    G = S.conj() @ S.T
    F = np.abs(G) ** 2
    errF = 0.0
    for j in range(J):
        for k in range(J):
            if j != k:
                s = min(e, 1 + vp(abs(k - j), p))
                errF = max(errF, abs(F[j, k] - p ** (-(e - s))))
    errpos = 0.0
    for j in range(1, J):
        s = min(e, 1 + vp(j, p))
        pred = np.where((model.x - x) % p**s == 0, p**s / N, 0.0)
        errpos = max(errpos, np.max(np.abs(np.abs(S[j]) ** 2 - pred)))
    out = {"p": p, "e": e, "x": x, "h": h, "A": A, "cov_err": cov, "fid_err": errF, "pos_err": errpos, "J": J}
    if receiver and e >= 2:
        d = p ** (e - 1)
        t_e = h * p ** (e - 2)
        zeta = np.exp(2j * np.pi / p)
        psi = np.zeros(N, complex)
        psi[x] = 1
        clock = []
        for j in range(p):
            clock.append(psi)
            psi = model.Upow(psi, t_e)
        fiber = (x + d * np.arange(p)) % N
        Cl = np.array(clock)
        outside = max(1 - float(np.sum(np.abs(c[fiber]) ** 2)) for c in Cl)
        # Fourier coefficients on the fiber: <k|psi> with |k> = p^-1/2 sum_a zeta^{-ka}|x+da>
        a = np.arange(p)
        Kmat = zeta ** (np.outer(np.arange(p), a)) / math.sqrt(p)
        A12, A22 = A[1], A[3]
        inv2 = pow(2, -1, p)
        f = np.array([(-A12 * inv2 * k * k - A22 * x * k) % p for k in range(p)])
        phase_err = 0.0
        for j in range(1, p):
            ck = Kmat @ Cl[j][fiber]
            pred = zeta ** ((j * f) % p) / math.sqrt(p)
            ratio = ck / pred
            phase_err = max(phase_err, float(np.max(np.abs(ratio - ratio[0]))), abs(abs(ratio[0]) - 1))
        Gc = Cl.conj() @ Cl.T
        P1 = srm_success(Gc)
        P2 = srm_success(Gc**2)
        P1c, _ = closed_form_Pn(p, A12, A22, x, 1)
        P2c, counts2 = closed_form_Pn(p, A12, A22, x, 2)
        offdiag = np.abs(Gc[~np.eye(p, dtype=bool)]) ** 2
        out.update({"t_e": t_e, "outside_fiber": outside, "phase_err": phase_err,
                    "P1_srm": P1, "P1_closed": P1c, "P2_srm": P2, "P2_closed": P2c,
                    "pair_fid_range": (float(offdiag.min()), float(offdiag.max())),
                    "two_copy_label_counts": sorted(Counter(int(c) for c in counts2).items())})
    return out


def check_quantum_all():
    section("R1.c finite Weyl model (FFT application of U; no dense matrices)")
    rng = np.random.default_rng(1)
    # negative control: the covariance test must fail for a wrong symplectic matrix
    m, N = Weyl(11, 2), 121
    psi = rng.normal(size=N) + 1j * rng.normal(size=N)
    good = max(np.max(np.abs(m.U(m.D(q, k, psi)) - m.D(2 * q + k, q + k, m.U(psi)))) for q, k in ((1, 0), (0, 1), (3, 7)))
    bad = min(np.max(np.abs(m.U(m.D(q, k, psi)) - m.D(q + k, q + 2 * k, m.U(psi)))) for q, k in ((1, 0), (0, 1), (3, 7)))
    print(f"covariance control at p=11,e=2: max error with C {good:.1e}, min error with wrong matrix [[1,1],[1,2]] {bad:.2f}")
    assert good < 1e-12 and bad > 1
    cases = [(3, 3, 1), (5, 3, 2), (7, 3, 3), (11, 2, 1), (13, 2, 5), (109, 1, 1), (109, 2, 1), (109, 2, 37)]
    for p, e, x in cases:
        r = check_quantum(p, e, x, rng, jmax=(2 * p ** (e - 1) + 1 if e >= 2 else 3))
        print({k: (round(v, 12) if isinstance(v, float) else v) for k, v in r.items()})
        assert r["cov_err"] < 1e-9 and r["fid_err"] < 1e-9 and r["pos_err"] < 1e-9
        if "P1_srm" in r:
            assert r["outside_fiber"] < 1e-9 and r["phase_err"] < 1e-8
            assert abs(r["P1_srm"] - r["P1_closed"]) < 1e-7 and abs(r["P2_srm"] - r["P2_closed"]) < 1e-7


def check_two_digit_phase():
    section("R1.c' explicit two-digit phases psi_+-(1+pj) = p^-1/2 zeta^(+-j^2/52 - j/2), p=109, x=1")
    p = P
    model = Weyl(p, 2)
    zeta = np.exp(2j * np.pi / p)
    psi = np.zeros(p * p, complex)
    psi[1] = 1
    plus = model.Upow(psi, 54)
    minus = model.Upow(psi, 54 * 108)  # U^{-54} up to the scalar U^{54*109}
    i52, i2 = pow(52, -1, p), pow(2, -1, p)
    worst = 0.0
    for sign, st in ((1, plus), (-1, minus)):
        j = np.arange(p)
        pred = zeta ** (((sign * j * j * i52 - j * i2) % p)) / math.sqrt(p)
        amp = st[(1 + p * j) % (p * p)]
        ratio = amp / pred
        worst = max(worst, float(np.max(np.abs(ratio - ratio[0]))), abs(abs(ratio[0]) - 1))
    print(f"max deviation from the formula up to global phase: {worst:.1e}")
    assert worst < 1e-9


def check_receiver_formulas():
    section("R1.d closed forms at p=109 and the optimality certificate")
    p = P
    P1 = (1 + (p - 1) / math.sqrt(2)) ** 2 / p**2
    P2 = (math.sqrt(2 * p - 1) + (p - 1) * math.sqrt(p - 1)) ** 2 / p**3
    print(f"P_1 = {P1:.10f}   P_2 = {P2:.10f}")
    for r in (1, 2, 3, 4):
        P2r = (math.sqrt(1 + (p - 1) * p ** (-r)) + (p - 1) * math.sqrt(1 - p ** (-r))) ** 2 / p**2
        print(f"  P_{2*r} = {P2r:.15f}  error {1-P2r:.4e}  asymptotic (p-1)p^(-2r)/4 = {(p-1)*p**(-2*r)/4:.4e}")
    # exact convolution check of the even-copy weights for 2r = 4, 6, 8
    lab = [(-13 * y * y) % p for y in range(p)]  # completed-square labels q = -13 y^2
    counts = {0: 1}
    for n in range(1, 9):
        new = {}
        for l, c in counts.items():
            for q in lab:
                new[(l + q) % p] = new.get((l + q) % p, 0) + c
        counts = new
        if n % 2 == 0:
            r = n // 2
            w0 = Fraction(counts.get(0, 0), p**n)
            wl = {Fraction(counts.get(l, 0), p**n) for l in range(1, p)}
            pred0 = Fraction(1, p) + Fraction(p - 1, p ** (r + 1))
            predl = Fraction(1, p) - Fraction(1, p ** (r + 1))
            assert w0 == pred0 and wl == {predl}, (n, w0, wl)
    print("exact weights for 2,4,6,8 copies equal u + p^-r (delta_0 - u)")
    for n in (1, 2):
        pos = (2 * p**n - 1) / p ** (n + 1)
        print(f"  position-only best success, {n} copies: {pos:.6%}")
    F1, F2 = 1 / p, 1 / p**2
    print(f"Helstrom for F=1/p: {(1+math.sqrt(1-F1))/2:.6%}   F=1/p^2: {(1+math.sqrt(1-F2))/2:.6%}")
    # Holevo-Yuen-Kennedy-Lax certificate for the Fourier measurement (n = 1, 2) in the phase-label model
    zeta = np.exp(2j * np.pi / p)
    for n in (1, 2):
        lab_counts = np.zeros(p)
        if n == 1:
            for q in lab:
                lab_counts[q] += 1
        else:
            for q1 in lab:
                for q2 in lab:
                    lab_counts[(q1 + q2) % p] += 1
        w = lab_counts / p**n
        supp = np.nonzero(w)[0]
        ell = supp
        sw = np.sqrt(w[supp])
        states = np.array([sw * zeta ** ((j * ell) % p) for j in range(p)])  # rows
        mus = np.array([zeta ** ((j * ell) % p) / math.sqrt(p) for j in range(p)])
        Y = sum(np.outer(mus[j], mus[j].conj()) @ np.outer(states[j], states[j].conj()) for j in range(p)) / p
        herm = float(np.max(np.abs(Y - Y.conj().T)))
        mineig = min(float(np.linalg.eigvalsh(Y - np.outer(states[j], states[j].conj()) / p).min()) for j in range(p))
        succ = float(np.mean([abs(mus[j].conj() @ states[j]) ** 2 for j in range(p)]))
        print(f"  n={n}: span dim {len(supp)}, Fourier-measurement success {succ:.10f}, Y-Y^dag {herm:.1e}, min eig(Y - rho_j/p) {mineig:.2e}")
        assert herm < 1e-12 and mineig > -1e-12


# ----------------------------------------------------------- Result 2: quaternions
def qn(r, s=0):
    return (Fraction(r), Fraction(s))  # r + s*phi


def nadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def nmul(x, y):  # phi^2 = phi + 1
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def nneg(x):
    return (-x[0], -x[1])


def qmul(x, y):
    a1, b1, c1, d1 = x
    a2, b2, c2, d2 = y
    m = nmul
    s = lambda *t: (sum(z[0] for z in t), sum(z[1] for z in t))
    return (
        s(m(a1, a2), nneg(m(b1, b2)), nneg(m(c1, c2)), nneg(m(d1, d2))),
        s(m(a1, b2), m(b1, a2), m(c1, d2), nneg(m(d1, c2))),
        s(m(a1, c2), nneg(m(b1, d2)), m(c1, a2), m(d1, b2)),
        s(m(a1, d2), m(b1, c2), nneg(m(c1, b2)), m(d1, a2)),
    )


def galois(x):  # phi -> 1 - phi : r + s phi -> (r + s) - s phi
    return tuple((z[0] + z[1], -z[1]) for z in x)


Q1 = (qn(1), qn(0), qn(0), qn(0))
QS = (qn(0), qn(1), qn(0), qn(0))
# t = (1 - phi i + phi^{-1} j)/2,  phi^{-1} = phi - 1
QT = (qn(Fraction(1, 2)), qn(0, Fraction(-1, 2)), qn(Fraction(-1, 2), Fraction(1, 2)), qn(0))


def qclosure(gens):
    seen = {Q1}
    frontier = [Q1]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = qmul(x, g)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return seen


def reduce_num(x, phi, n):
    r, s = x
    val = Fraction(r) + Fraction(s) * phi
    return val.numerator * pow(val.denominator, -1, n) % n


def reduce_q(q, phi, iota, n):
    a, b, c, d = (reduce_num(z, phi, n) for z in q)
    # a + b J + c D + d J D, J=[[0,-1],[1,0]], D=diag(iota,-iota), JD=[[0,iota],[iota,0]]
    return ((a + c * iota) % n, (-b + d * iota) % n, (b + d * iota) % n, (a - c * iota) % n)


def hensel(f, df, r, p, e):
    n = p
    for _ in range(e - 1):
        n *= p
        r = (r - f(r) * pow(df(r), -1, n)) % n
    assert f(r) % n == 0
    return r


def bfs_order(gens, p):
    gens = [tuple(int(t) % p for t in g) for g in gens]
    seen = np.zeros(p**4, dtype=bool)
    fa = np.array([1]); fb = np.array([0]); fc = np.array([0]); fd = np.array([1])
    seen[1 + p**3] = True
    total = 1
    while fa.size:
        na, nb, nc, nd = [], [], [], []
        for g0, g1, g2, g3 in gens:
            a = (fa * g0 + fb * g2) % p
            b = (fa * g1 + fb * g3) % p
            c = (fc * g0 + fd * g2) % p
            d = (fc * g1 + fd * g3) % p
            code = a + p * b + p * p * c + p**3 * d
            code, idx = np.unique(code, return_index=True)
            new = ~seen[code]
            seen[code[new]] = True
            na.append(a[idx][new]); nb.append(b[idx][new]); nc.append(c[idx][new]); nd.append(d[idx][new])
        fa, fb, fc, fd = (np.concatenate(z) for z in (na, nb, nc, nd))
        total += fa.size
    return total


def coords_hef(X, p):
    a, b, c, d = X
    assert (a + d) % p == 0
    return (a % p, b % p, c % p)


def det3(r):
    (a, b, c), (d, e, f), (g, h, i) = r
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def check_generation():
    section("R2.a binary icosahedral group, reductions, mixed word")
    G2I = qclosure([QS, QT])
    print("|<s,t>| over Q(phi) =", len(G2I))
    assert len(G2I) == 120
    sq = qmul(QS, QS)
    t3 = qmul(qmul(QT, QT), QT)
    st = qmul(QS, QT)
    st5 = Q1
    for _ in range(5):
        st5 = qmul(st5, st)
    minus1 = (qn(-1), qn(0), qn(0), qn(0))
    assert sq == minus1 and t3 == minus1 and st5 == minus1
    print("s^2 = t^3 = (st)^5 = -1 exactly")
    QTs = galois(QT)
    word = Q1
    for f in (QS, QS, QS, QT, QT, QTs, QT, QTs, QT):
        word = qmul(word, f)
    print("real word W = s^3 t^2 t^sigma t t^sigma t: scalar part =", word[0], "(r + s*phi); matrix trace = 2*scalar = (phi-3)/4:", (2 * word[0][0], 2 * word[0][1]))
    assert (2 * word[0][0], 2 * word[0][1]) == (Fraction(-3, 4), Fraction(1, 4))

    p = P
    phi, phib, iota = 11, 99, 33
    assert (phi * phi - phi - 1) % p == 0 and (phib * phib - phib - 1) % p == 0 and (iota * iota + 1) % p == 0
    S = reduce_q(QS, phi, iota, p)
    T11 = reduce_q(QT, phi, iota, p)
    T99 = reduce_q(QT, phib, iota, p)
    Tsig = reduce_q(QTs, phi, iota, p)
    print("S =", S, " T_11 =", T11, " T_99 =", T99, " (t^sigma on branch 11) =", Tsig)
    assert S == (0, p - 1, 1, 0) and T11 == (2, 60, 49, 108) and Tsig == T99
    B11 = {reduce_q(q, phi, iota, p) for q in G2I}
    B99 = {reduce_q(q, phib, iota, p) for q in G2I}
    print("distinct reductions: branch 11:", len(B11), " branch 99:", len(B99), " common:", len(B11 & B99))
    assert len(B11) == 120 and len(B99) == 120
    Wb = reduce_q(word, phi, iota, p)
    Wm = (1, 0, 0, 1)
    for f in (S, S, S, T11, T11, T99, T11, T99, T11):
        Wm = mm(Wm, f, p)
    print("W mod 109 (from the quaternion word) =", Wb, " (from matrix word) =", Wm)
    assert Wb == Wm == (2, 67, 13, 0)
    Nb = ((Wb[0] - 1) % p, Wb[1], Wb[2], (Wb[3] - 1) % p)
    print("N = W - I =", Nb, " N^2 mod p =", mm(Nb, Nb, p))
    assert mm(Nb, Nb, p) == (0, 0, 0, 0)
    # fixed line and a conjugate with a different fixed line
    v = (42, 1)
    assert ((Wb[0] * 42 + Wb[1]) % p, (Wb[2] * 42 + Wb[3]) % p) == v
    found = []
    for g in sorted(B11):
        w = ((g[0] * 42 + g[1]) % p, (g[2] * 42 + g[3]) % p)
        if w[1] and (w[0] * pow(w[1], -1, p)) % p == 96:
            found.append(g)
    g = found[0]
    gi = mpow(g, -1, p)
    W2 = mm(mm(g, Wb, p), gi, p)
    print(f"{len(found)} elements of branch 11 send slope 42 to slope 96, e.g. g =", g, "; g W g^-1 =", W2)
    assert ((W2[0] * 96 + W2[1]) % p, (W2[2] * 96 + W2[3]) % p) == (96, 1)
    # change of basis to (42,1), (96,1)
    Pm = (42, 96, 1, 1)
    Pinv = tuple(z * pow((42 - 96) % p, -1, p) % p for z in (1, -96 % p, -1 % p, 42))
    U1 = mm(mm(Pinv, Wb, p), Pm, p)
    L1 = mm(mm(Pinv, W2, p), Pm, p)
    print("in basis (42,1),(96,1): W ->", U1, "  gWg^-1 ->", L1)
    assert U1[0] == 1 and U1[3] == 1 and U1[2] == 0 and U1[1] != 0
    assert L1[0] == 1 and L1[3] == 1 and L1[1] == 0 and L1[2] != 0

    section("R2.b base case by brute force: order of <S, T_11, T_99> mod 109")
    order = bfs_order([S, T11, T99], p)
    print("|<S,T11,T99>| =", order, "  |SL_2(F_109)| =", p * (p * p - 1))
    assert order == p * (p * p - 1)

    section("R2.c lifting: Hensel lifts, W^(p^r), kernel spans")
    E = 7
    n = p**E
    phiE = hensel(lambda r: r * r - r - 1, lambda r: 2 * r - 1, phi, p, E)
    iotaE = hensel(lambda r: r * r + 1, lambda r: 2 * r, iota, p, E)
    phibE = (1 - phiE) % n
    WE = reduce_q(word, phiE, iotaE, n)
    assert WE == mm(mm(mm(mm(mm(mm(mm(mm(reduce_q(QS, phiE, iotaE, n), reduce_q(QS, phiE, iotaE, n), n), reduce_q(QS, phiE, iotaE, n), n), reduce_q(QT, phiE, iotaE, n), n), reduce_q(QT, phiE, iotaE, n), n), reduce_q(QT, phibE, iotaE, n), n), reduce_q(QT, phiE, iotaE, n), n), reduce_q(QT, phibE, iotaE, n), n), reduce_q(QT, phiE, iotaE, n), n)
    trW = (WE[0] + WE[3]) % n
    print("lifted W mod 109^7: trace - 2 has valuation", vp((trW - 2) % n, p), "(only trace = 2 mod p is used)")
    for r in range(1, E):
        Wr = mpow(WE, p**r, p ** (r + 1))
        pred = tuple((i + p**r * z) % p ** (r + 1) for i, z in zip((1, 0, 0, 1), Nb))
        assert Wr == pred, r
    for e in range(1, E + 1):
        assert mpow(WE, p**e, p**e) == (1, 0, 0, 1) and mpow(WE, p ** (e - 1), p**e) != (1, 0, 0, 1)
    print("W^(p^r) = I + p^r N mod p^(r+1) for r=1..6, and W has order p^e mod p^e for e=1..7")
    # three conjugates of N by branch-11 elements (those of the earlier receipt) and their determinant
    conj = [(76, 0, 0, 33), (108, 0, 0, 108), (71, 4, 102, 38)]
    rows = []
    for g in conj:
        assert g in B11
        rows.append(coords_hef(mm(mm(g, Nb, p), mpow(g, -1, p), p), p))
    print("conjugators", conj, "-> (h,E,F) rows", rows, " det mod p =", det3(rows) % p)
    assert det3(rows) % p != 0
    # the same at level e+1 with lifted conjugators, e = 1..5: g W^{p^e} g^{-1} = I + p^e Ad(g)N mod p^{e+1}
    lifted = [q for q in G2I if reduce_q(q, phi, iota, p) in conj]
    for e in range(1, 6):
        m = p ** (e + 1)
        We = mpow(reduce_q(word, phiE % m, iotaE % m, m), p**e, m)
        rws = []
        for q in lifted:
            gq = reduce_q(q, phiE % m, iotaE % m, m)
            K = mm(mm(gq, We, m), mpow(gq, -1, m), m)
            X = tuple(((z - i) % m) for z, i in zip(K, (1, 0, 0, 1)))
            assert all(z % p**e == 0 for z in X)
            rws.append(coords_hef(tuple(z // p**e for z in X), p))
        assert det3(rws) % p != 0
    print("at levels 2..6 the three lifted conjugates of W^(p^e) lie in the kernel layer and span sl_2(F_p)")
    # no section: every lift of W-bar to level 2 has order p^2
    rng = np.random.default_rng(2)
    for _ in range(200):
        x0, x1, x2 = (int(z) for z in rng.integers(0, p, 3))
        a = Wb[0] + p * x0
        b = Wb[1] + p * x1
        c = Wb[2] + p * x2
        # solve d from det = 1 mod p^2: a d = 1 + b c, a = 2 mod p is a unit
        d = (1 + b * c) * pow(a, -1, p * p) % (p * p)
        assert d % p == Wb[3]
        assert mpow((a, b, c, d), p, p * p) != (1, 0, 0, 1)
    print("200 random lifts of W-bar to SL_2(Z/109^2) all have W^p != I (order p^2)")


def check_other_primes():
    section("R2.d other primes p = 1, 9 mod 20 (both golden branches and sqrt(-1) exist)")
    G2I = qclosure([QS, QT])
    QTs = galois(QT)
    word = Q1
    for f in (QS, QS, QS, QT, QT, QTs, QT, QTs, QT):
        word = qmul(word, f)
    for p in (29, 41, 61, 89, 101, 109):
        phi = next(r for r in range(p) if (r * r - r - 1) % p == 0)
        iota = next(r for r in range(p) if (r * r + 1) % p == 0)
        gens = [reduce_q(QS, phi, iota, p), reduce_q(QT, phi, iota, p), reduce_q(QT, (1 - phi) % p, iota, p)]
        order = bfs_order(gens, p)
        traces = []
        for ph in (phi, (1 - phi) % p):
            Wm = reduce_q(word, ph, iota, p)
            traces.append((Wm[0] + Wm[3]) % p)
        print(f"p={p}: |<both branches>| = {order}  (SL_2 order {p*(p*p-1)}), trace of W on the two branches = {traces}")
        assert order == p * (p * p - 1)


if __name__ == "__main__":
    check_golden_arithmetic()
    check_hypotheses_small_primes()
    check_quantum_all()
    check_two_digit_phase()
    check_receiver_formulas()
    check_generation()
    check_other_primes()
    print("\nALL CHECKS PASSED")
