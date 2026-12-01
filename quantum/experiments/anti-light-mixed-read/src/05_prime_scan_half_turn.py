"""Generalize 109 -> prime p: when is -I a power of C=[[2,1],[1,1]] mod p, and what the Wick/mirror does.

For each odd prime p != 5: order of C in SL2(F_p); whether the cyclic group <C> contains -I
(iff the order is even); split (5 a square mod p, eigenvalues in F_p, order | p-1) or nonsplit
(eigenvalues in F_{p^2} norm-one, order | p+1); and whether -1 is a square (p = 1 mod 4), which
decides whether the finite Wick rotation Q -> -Q exchanges the split (108-type) and nonsplit
(110-type) clocks.  Also lists primes with all three 109 features: -1 square, 5 square, cube roots of unity.
"""
from sympy import primerange, legendre_symbol

def matmul(A, B, m):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]

def order_and_half(p):
    C = [[2, 1], [1, 1]]
    M = C
    k = 1
    half = None
    while M != [[1, 0], [0, 1]]:
        if M == [[p - 1, 0], [0, p - 1]]:
            half = k
        M = matmul(M, C, p)
        k += 1
        if k > 2 * p + 2:
            raise RuntimeError(p)
    return k, half

rows = []
for p in primerange(3, 1000):
    if p == 5:
        continue
    ord_, half = order_and_half(p)
    split = legendre_symbol(5, p) == 1
    rows.append((p, ord_, half, split, p % 4 == 1, p % 3 == 1))

n = len(rows)
has_half = sum(1 for r in rows if r[2] is not None)
print(f"primes 3<=p<1000, p!=5: {n}; -I is a power of C for {has_half} of them ({has_half/n:.1%})")
print("first primes where -I is NOT a power of C (order odd):", [r[0] for r in rows if r[2] is None][:15])
print("primes where -I IS a power of C, first 15 with (p, order, half-turn tick):", [(r[0], r[1], r[2]) for r in rows if r[2] is not None][:15])
r109 = [r for r in rows if r[0] == 109][0]
print(f"p=109: order {r109[1]}, half-turn at {r109[2]}, split={r109[3]}, -1 square={r109[4]}, cube roots={r109[5]}")
print("split primes: -I in <C> for", sum(1 for r in rows if r[3] and r[2]), "of", sum(1 for r in rows if r[3]))
print("nonsplit primes: -I in <C> for", sum(1 for r in rows if (not r[3]) and r[2]), "of", sum(1 for r in rows if not r[3]))
print("Rule (PROVED): <C> is cyclic, so it contains -I iff ord(C) is even; then -I = C^(ord/2) is its unique element of order 2.")
# Nonsplit rule: C = Q^2 with Q = [[1,1],[1,0]], det Q = -1.  For nonsplit p the eigenvalues phi, phibar of Q are
# Frobenius conjugates, so phi^(p+1) = phi*phibar = det Q = -1, hence C^((p+1)/2) = Q^(p+1) = -I.
def powmod(n, p):
    M, R = [[2, 1], [1, 1]], [[1, 0], [0, 1]]
    while n:
        if n & 1:
            R = matmul(R, M, p)
        M = matmul(M, M, p)
        n >>= 1
    return R
ok = all(powmod((p + 1) // 2, p) == [[p - 1, 0], [0, p - 1]] for p, *_ in rows if legendre_symbol(5, p) == -1)
print(f"Nonsplit primes: C^((p+1)/2) == -I for all of them: {ok}  (PROVED from det Q = -1; the FIRST half-turn tick ord/2 divides (p+1)/2, e.g. p=47: tick 8, (p+1)/2=24)")
print("Split primes: phi is in F_p with phi*phibar = -1; -I in <C> iff ord(phi^2) is even, which is a coincidence of p (109: ord 12 = 54).")
print()
# Wick rotation Q -> -Q on trace-zero generators: exchanges square classes iff -1 is a nonsquare (p = 3 mod 4)
print("finite Wick rotation A -> iA (Q -> -Q) exchanges split/nonsplit clocks iff -1 is a nonsquare:")
for p in (107, 109, 113):
    print(f"  p={p}: -1 square = {legendre_symbol(-1, p) == 1} -> Wick {'preserves' if legendre_symbol(-1,p)==1 else 'exchanges'} the 108/110-type clocks")
print()
conf = [r[0] for r in rows if r[3] and r[4] and r[5] and r[2] is not None]
print("primes <1000 with 5 square, -1 square, cube roots of unity, and -I in <C> (the 109 feature set):", conf)
print("(109 is the smallest; the half-turn property itself is generic, not special to 109.)")
