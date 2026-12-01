"""The C^27 = -I element on a Weyl mode: parity, Wigner origin, time reversal, Loschmidt echo.

Finite Weyl quantization of the golden map C=[[2,1],[1,1]] on N=109 sites (metaplectic, b=1):
   U[x',x] = N^{-1/2} exp(2 pi i (a x^2 - 2 x x' + d x'^2) / (2 b N)),   C=[[a,b],[c,d]].
Checks: U D(v) U^dag = D(Cv) (Weyl covariance), U^27 = parity (up to phase), U^54 = I (up to phase),
cat states with identical position records but parity +-1 = N*W(0,0), antiunitary time reversal
Theta = L^{-1} K with Theta U Theta^{-1} = U^{-1}, and a Loschmidt echo under an imperfect reversal.
Also verifies the tower statement C^{27 p^{e-1}} = -I mod p^e for e=1..5 in exact integers.
"""
import numpy as np

N = 109
a, b, c, d = 2, 1, 1, 1
inv2b = pow(2 * b, -1, N)
x = np.arange(N)
X, Xp = np.meshgrid(x, x, indexing="ij")          # X = input, Xp = output
phase = ((a * X * X - 2 * X * Xp + d * Xp * Xp) * inv2b) % N
U = np.exp(2j * np.pi * phase / N).T / np.sqrt(N)   # U[x', x]
assert np.allclose(U.conj().T @ U, np.eye(N), atol=1e-12)

w = np.exp(2j * np.pi / N)
def D(q, pm):
    """Weyl displacement D(q,p)|x> = w^{p x + p q/2}|x+q> with the odd-N half."""
    half = pow(2, -1, N)
    M = np.zeros((N, N), complex)
    for xx in range(N):
        M[(xx + q) % N, xx] = w ** ((pm * xx + pm * q * half) % N)
    return M

def proportional(A, B, tol=1e-9):
    i = np.unravel_index(np.argmax(abs(B)), B.shape)
    lam = A[i] / B[i]
    return np.allclose(A, lam * B, atol=tol), lam

# Weyl covariance U D(v) U^dag = D(Cv) up to phase
for v in [(1, 0), (0, 1), (3, 7)]:
    Cv = ((a * v[0] + b * v[1]) % N, (c * v[0] + d * v[1]) % N)
    ok, lam = proportional(U @ D(*v) @ U.conj().T, D(*Cv))
    print(f"U D{v} U^dag = D{Cv} up to phase: {ok} (phase {np.angle(lam):+.3f})")

Pi = np.zeros((N, N)); Pi[(-x) % N, x] = 1       # parity |x> -> |-x>
U27 = np.linalg.matrix_power(U, 27)
U54 = U27 @ U27
ok27, lam27 = proportional(U27, Pi)
ok54, lam54 = proportional(U54, np.eye(N))
print(f"U^27 = parity up to phase: {ok27} (phase {np.angle(lam27):+.4f} rad)")
print(f"U^54 = identity up to phase: {ok54} (phase {np.angle(lam54):+.4f} rad)")

# Cat states: same position record, opposite parity, parity = N * W(0,0)
e1 = np.zeros(N, complex); e1[1] = 1
em1 = np.zeros(N, complex); em1[N - 1] = 1
plus, minus = (e1 + em1) / np.sqrt(2), (e1 - em1) / np.sqrt(2)
print(f"position records identical: {np.allclose(abs(plus)**2, abs(minus)**2)}")
for name, psi in (("+", plus), ("-", minus)):
    par = np.real(psi.conj() @ Pi @ psi)
    print(f"  cat{name}: <parity> = {par:+.3f}  ->  W(0,0) = <parity>/N = {par/N:+.5f}")
# Parity commutes with U, so the sign survives the whole clock
print(f"[U, parity] = 0: {np.allclose(U @ Pi, Pi @ U)}")

# Antiunitary time reversal Theta = L^{-1} K, with L the lens phase w^{x^2 * (a/(2b))}... use the corpus form:
# C = T L with T=[[1,1],[0,1]] (free shear) and L=[[1,0],[1,1]] (lens shear); hat L = diag(w^{x^2/2}).
hatL = np.diag(w ** ((x * x * pow(2, -1, N)) % N))
def Theta(psi):
    return hatL.conj() @ psi.conj()
rng = np.random.default_rng(0)
psi = rng.normal(size=N) + 1j * rng.normal(size=N); psi /= np.linalg.norm(psi)
lhs = Theta(U @ psi)                              # Theta U psi
rhs = np.linalg.inv(U) @ Theta(psi)               # U^{-1} Theta psi
ok, lam = proportional(lhs[:, None], rhs[:, None])
print(f"Theta U = U^-1 Theta on a random state (up to phase): {ok}")

# Loschmidt echo: forward 20 steps, reverse 20 steps with a perturbed map (lens strength off by eps)
def U_of(aa, bb, dd):
    inv = pow(2 * bb, -1, N)
    ph = ((aa * X * X - 2 * X * Xp + dd * Xp * Xp) * inv) % N
    return np.exp(2j * np.pi * ph / N).T / np.sqrt(N)
print("Loschmidt echo |<psi| Ureverse^20 U^20 |psi>|^2 with a perturbed reverse step (max phase error per step = 2 pi eps):")
Uf20 = np.linalg.matrix_power(U, 20)
for eps in (0.0, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2):
    Urev = np.linalg.inv(U) @ np.diag(np.exp(2j * np.pi * eps * (x * x) / N**2))  # small extra quadratic phase
    echo = abs(psi.conj() @ np.linalg.matrix_power(Urev, 20) @ Uf20 @ psi) ** 2
    print(f"  eps = {eps:7.4f}: echo = {echo:.4f}")

# Time-crystal question: is the sign flip at tick 27 rigid under a perturbation of the map?
# A discrete time crystal needs a subharmonic response robust to generic perturbations.  Here the
# perturbed map U' = U exp(i eps x^2 ...) no longer has U'^27 = parity; measure how well it still flips <x>.
print("Rigidity of the half-turn: |<psi| U'^27 parity |psi>| (1 = perfect sign flip) vs perturbation eps")
cat = np.zeros(N, complex); cat[5] = 1.0   # odd-position probe state |5>, parity sends it to |-5>
for eps in (0.0, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2):
    Up = U @ np.diag(np.exp(2j * np.pi * eps * (x * x) / N**2))
    flip = abs(cat.conj() @ Pi @ np.linalg.matrix_power(Up, 27) @ cat)
    print(f"  eps = {eps:7.4f}: flip fidelity = {flip:.4f}")
print("No plateau: the sign flip degrades continuously, like a Loschmidt echo. This is a clock, not a time crystal.")

# Exact tower: C^{27 p^{e-1}} = -I mod p^e
def matpow_mod(M, n, m):
    R = [[1, 0], [0, 1]]
    while n:
        if n & 1:
            R = [[sum(R[i][k] * M[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]
        M = [[sum(M[i][k] * M[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]
        n >>= 1
    return R
print("Half-turn in the tower: C^(27 p^(e-1)) mod p^e")
for e in range(1, 6):
    m = N ** e
    H = matpow_mod([[2, 1], [1, 1]], 27 * N ** (e - 1), m)
    neg = [[m - 1, 0], [0, m - 1]]
    print(f"  e={e}: C^(27*109^{e-1}) == -I mod 109^{e}: {H == neg}")
