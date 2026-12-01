"""Checks for 'A return-fidelity law for SL_2(Z) in the Weil representation modulo p^e'.

Exact integer arithmetic for congruences; numpy (dense, N <= 343) for the unitaries.
  python3 check.py        (about 10-20 s)
"""
import numpy as np


def mul(A, B, n=None):
    a, b, c, d = A
    e, f, g, h = B
    r = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return tuple(x % n for x in r) if n else r


def mpow(A, k, n):
    """A^k mod n for k >= 0 (A in SL_2)."""
    R, B = (1, 0, 0, 1), tuple(x % n for x in A)
    while k:
        if k & 1:
            R = mul(R, B, n)
        B = mul(B, B, n)
        k >>= 1
    return R


def inv(A):
    a, b, c, d = A
    return (d, -b, -c, a)


I = (1, 0, 0, 1)


def is_id(M, n):
    return tuple(x % n for x in M) == (1 % n, 0, 0, 1 % n)


def vp(x, p):
    if x == 0:
        return 10**9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def order_mod(g, n, cap=10**6):
    M = tuple(x % n for x in g)
    P, t = M, 1
    while not is_id(P, n):
        P = mul(P, M, n)
        t += 1
        if t > cap:
            raise RuntimeError
    return t


def hk(g, p):
    h = order_mod(g, p)
    Mh = mpow(g, h, p**40)
    k = min(vp(x - y, p) for x, y in zip(Mh, I))
    A = tuple(((x - y) // p**k) % p for x, y in zip(Mh, I))
    return h, k, A


ok = True
C = (2, 1, 1, 1)

# 1. Order law N_m = h p^max(0, m-k), brute force.
cases = [(C, p) for p in (3, 5, 7, 11, 13)] + [((5, 2, 2, 1), 13), ((1, 1, 0, 1), 7),
                                                ((82, 9, 9, 1), 3), ((4, -1, 1, 0), 7)]
for g, p in cases:
    h, k, _ = hk(g, p)
    for m in range(1, 4):
        n = order_mod(g, p**m)
        ok &= n == h * p ** max(0, m - k)
print("order law, brute force:", ok)

# 2. Sign level at 109: C^(27*109^(e-1)) = -I mod 109^e, and the order is 54*109^(e-1).
for e in range(1, 6):
    n = 109**e
    M = mpow(C, 27 * 109 ** (e - 1), n)
    ok &= M == (n - 1, 0, 0, n - 1)
    ok &= is_id(mpow(C, 54 * 109 ** (e - 1), n), n) and not is_id(mpow(C, 54 * 109 ** (e - 2), n), n) if e > 1 else True
print("C^(27*109^(e-1)) = -I mod 109^e for e<=5:", ok, " h,k at 109:", hk(C, 109)[:2])

# 3. k_p = v_p(F_{2 h_p}) for C (Fibonacci numbers from C^h upper-right entry).
for p in (3, 7, 11, 13, 29, 41, 61, 109):
    h, k, A = hk(C, p)
    F2h = mpow(C, h, 10**80)[1]  # exact for these sizes
    ok &= A[1] != 0 and vp(F2h, p) == k == 1
print("A12 unit and k_p = v_p(F_2h) = 1 for C at listed primes:", ok)


# 4. Weil unitaries and the fidelity law.
def weyl(q, m, N):
    w = np.exp(2j * np.pi / N)
    inv2 = pow(2, -1, N)
    D = np.zeros((N, N), complex)
    for z in range(N):
        D[(z + q) % N, z] = w ** ((m * (z + q * inv2)) % N)
    return D


def weil(g, N):
    a, b, c, d = (x % N for x in g)
    Dc = weyl(b, d, N)
    vals, vecs = np.linalg.eig(Dc)
    idx = np.where(abs(vals - 1) < 1e-8)[0]
    assert len(idx) == 1
    phi = vecs[:, idx[0]]
    phi /= np.linalg.norm(phi)
    U = np.zeros((N, N), complex)
    for z in range(N):
        U[:, z] = weyl(z * a, z * c, N) @ phi
    err = max(abs(U.conj().T @ U - np.eye(N)).max(),
              abs(U @ weyl(1, 0, N) - weyl(a, c, N) @ U).max(),
              abs(U @ weyl(0, 1, N) - weyl(b, d, N) @ U).max())
    return U, err


def fidelity_dev(g, p, e, start, J=30):
    N = p**e
    h, k, _ = hk(g, p)
    U, err = weil(g, N)
    Uh = np.linalg.matrix_power(U, h)
    psi = [start]
    for _ in range(J):
        psi.append(Uh @ psi[-1])
    dev = 0
    for j in range(J + 1):
        for jj in range(j + 1, J + 1):
            s = min(e, k + vp(jj - j, p))
            dev = max(dev, abs(abs(np.vdot(psi[j], psi[jj])) ** 2 - p ** (-(e - s))))
    return dev, err, h, k


def basis(N, x):
    v = np.zeros(N, complex)
    v[x % N] = 1
    return v


for g, p, e in [(C, 3, 4), (C, 5, 3), (C, 7, 3), ((1, 1, 0, 1), 7, 3), ((4, -1, 1, 0), 7, 3),
                ((82, 9, 9, 1), 3, 5), ((6, -1, 1, 0), 5, 3)]:
    dev, err, h, k = fidelity_dev(g, p, e, basis(p**e, 1))
    _, _, A = hk(g, p)
    print(f"g={g} p={p} e={e} h={h} k={k} A12 mod p={A[1]}: covariance err {err:.1e}, law dev {dev:.1e}")
    ok &= err < 1e-9 and dev < 1e-9 and A[1] != 0

# A12 = 0 mod p: law fails from the position state, holds from U_g|x> with g = [[1,1],[0,1]].
for g in [(1, 0, 1, 1), (4, 9, 27, 61), (1, 3, 1, 4)]:
    p, e = 3, 3
    N = p**e
    _, _, A = hk(g, p)
    dev_pos, _, _, _ = fidelity_dev(g, p, e, basis(N, 1))
    Ug, _ = weil((1, 1, 0, 1), N)
    dev_g, _, _, _ = fidelity_dev(g, p, e, Ug @ basis(N, 1))
    print(f"g={g} A12 mod 3={A[1]}: position-start dev {dev_pos:.3f}, U_g-start dev {dev_g:.1e}")
    ok &= A[1] == 0 and dev_pos > 0.1 and dev_g < 1e-9

# 5. Half-period is parity: U^(N_e/2) = c * Pi for C at p=7, e=3 (h = 8).
N = 343
U, _ = weil(C, N)
h, k, _ = hk(C, 7)
V = np.linalg.matrix_power(U, (h // 2) * 7 ** (3 - k))
Pi = np.zeros((N, N))
for z in range(N):
    Pi[(-z) % N, z] = 1
c = V[0, 0]
ok &= abs(abs(c) - 1) < 1e-9 and abs(V - c * Pi).max() < 1e-8 and abs(U @ Pi - Pi @ U).max() < 1e-9
print("U^(N_e/2) = c Pi at p=7, e=3:", abs(V - c * Pi).max() < 1e-8)

# 6. Clock types: h divides p-1 (split), p+1 (non-split), or is 1, 2, p, 2p (null).
import random
random.seed(1)
viol = 0
for _ in range(400):
    a, b = random.randint(-40, 40), random.randint(1, 40)
    # random integer matrix of determinant 1 with given first row via extended gcd
    from math import gcd
    if gcd(a, b) != 1:
        continue
    c, d = None, None
    for dd in range(-200, 201):
        if (a * dd - 1) % b == 0:
            d = dd
            c = (a * d - 1) // b
            break
    g = (a, b, c, d)
    t = a + d
    if abs(t) <= 2:
        continue
    for p in (3, 5, 7, 11, 13, 29, 109):
        h = order_mod(g, p)
        Dl = (t * t - 4) % p
        if Dl == 0:
            good = h in (1, 2, p, 2 * p)
        elif pow(Dl, (p - 1) // 2, p) == 1:
            good = (p - 1) % h == 0
        else:
            good = (p + 1) % h == 0
        viol += not good
print("clock-type violations:", viol)
ok &= viol == 0
print("ALL CHECKS PASSED" if ok else "FAILURE")
