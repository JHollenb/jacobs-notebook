"""Checks for the RST replica-ratio note. Runs in about 30 s with NumPy and SciPy.

A. Sharp six-copy Petz bound (Theorem S) on the amplitude-damping channel at gamma = 0.7.
B. Theorem M on rho -> U(rho (x) omega)U^dag with thermal omega: c_P(a,b) = 1 and F_Petz = 1.
C. The H2 identity, the complement formula and the two-weight form on random channels.
D. Proposition P: <0|exp(sQ)|0> = exp(-s Tr A / 2) det(T_22(s))^(-1/2) on two modes (Fock space).
E. The quantum-inequality constant B(d) and the margin m(d) of Theorem F; zero d_c.
"""
import numpy as np
import scipy.linalg as sl
from scipy import integrate, optimize

rng = np.random.default_rng(109)
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.]).astype(complex)
PAULI = (X, Y, Z)

def herm_pow(R, p):
    w, v = np.linalg.eigh(R)
    w = np.where(w > 1e-14, w, 0.0)
    wp = np.where(w > 0, np.abs(w) ** p if p >= 0 else np.where(w > 0, w, 1) ** p, 0.0)
    return (v * wp) @ v.conj().T

def petz_t(N, P):
    R = N(I2 / 2); B = N(P); Rm = herm_pow(R, -0.5)
    return np.real(np.trace(B @ Rm @ B @ Rm)) / 4

def moments(N, P, kmax):
    R = N(I2 / 2); B = N(P)
    return [np.real(np.trace(B @ np.linalg.matrix_power(R, k) @ B @ np.linalg.matrix_power(R, k))) for k in range(kmax + 1)]

# ---------- A. six-copy bound
g = 0.7
K = [np.array([[1, 0], [0, np.sqrt(1 - g)]]), np.array([[0, np.sqrt(g)], [0, 0]])]
AD = lambda r: sum(k @ r @ k.conj().T for k in K)
R = AD(I2 / 2); b = np.real(np.trace(np.linalg.matrix_power(R, 6))) ** (1 / 3)
four = six = exact = 1.0
for P in PAULI:
    m0, m1, m2 = moments(AD, P, 2)
    four += m0 / 4 * np.sqrt(m0 / m1)
    mu, nu = m1 / m0, m2 / m0
    if nu - mu * mu < 1e-15:
        six += m0 / (4 * np.sqrt(mu))
    else:
        x = (b * mu - nu) / (b - mu); q = (mu - x) / (b - x)
        six += m0 / 4 * ((1 - q) / np.sqrt(x) + q / np.sqrt(b))
    exact += petz_t(AD, P)
print(f"A. amplitude damping 0.7: four-copy {four/4:.8f}  six-copy (cap (Tr R^6)^(1/3)) {six/4:.8f}  exact Petz {exact/4:.8f}")

# ---------- B. Theorem M example
dE = 4
om = np.diag(rng.dirichlet(np.ones(dE)))
H = rng.normal(size=(2 * dE, 2 * dE)) + 1j * rng.normal(size=(2 * dE, 2 * dE)); U = sl.expm(1j * (H + H.conj().T))
NM = lambda r: U @ np.kron(r, om) @ U.conj().T
RM = NM(I2 / 2); worst = 0.0
for P in PAULI:
    BP = NM(P)
    for a in range(4):
        for bb in range(4):
            lhs = np.real(np.trace(BP @ np.linalg.matrix_power(RM, a) @ BP @ np.linalg.matrix_power(RM, bb)))
            rhs = 4 * np.real(np.trace(np.linalg.matrix_power(RM, a + bb + 2)))
            worst = max(worst, abs(lhs / rhs - 1))
FM = (1 + sum(petz_t(NM, P) for P in PAULI)) / 4
print(f"B. thermal spectator: max |c_P(a,b) - 1| = {worst:.1e}, F_Petz = {FM:.12f}, spectrum of R not flat: {np.round(np.linalg.eigvalsh(RM)[-4:],4)}")

# ---------- C. H2 identity and complement
def random_stinespring(dR, dE):
    V = rng.normal(size=(dR * dE, 2)) + 1j * rng.normal(size=(dR * dE, 2))
    V, _ = np.linalg.qr(V)
    def N(r, comp=False):
        full = (V @ r @ V.conj().T).reshape(dR, dE, dR, dE)
        return np.einsum('aibi->ab', full) if not comp else np.einsum('iaib->ab', full)
    return N

def rho2(N):
    T = np.real(np.trace(N(I2 / 2) @ N(I2 / 2)))
    return 1 + sum(np.real(np.trace(N(P) @ N(P))) for P in PAULI) / (12 * T)

def choi(N):
    E = [np.outer(I2[i], I2[j]) for i in range(2) for j in range(2)]
    return 0.5 * np.block([[N(E[0]), N(E[1])], [N(E[2]), N(E[3])]])

err = 0.0
for _ in range(200):
    N = random_stinespring(int(rng.integers(2, 5)), int(rng.integers(1, 5)))
    r2 = rho2(N); J = choi(N); T = np.real(np.trace(N(I2 / 2) @ N(I2 / 2)))
    H2 = -np.log(np.real(np.trace(J @ J)) / T)                 # S2(AR) - S2(R)
    Nc = lambda r: N(r, comp=True)
    err = max(err, abs(H2 + np.log(1.5 * r2 - 1)), abs(rho2(Nc) - 2 * r2 / (3 * r2 - 2)))
print(f"C. H2(A|R) = -ln(3 rho2/2 - 1) and rho2(N^c) = 2 rho2/(3 rho2 - 2): max error {err:.1e} over 200 channels")
for w in (0.0, 0.3, 1.0, 5.0):
    pi2 = 1 / (1 + w); r2 = 1 + 1 / (1 + 2 * w)
    print(f"   two-weight w={w}: rho2={r2:.6f} = 2/(2-pi2) {2/(2-pi2):.6f}; H2 = ln((2-pi2)/(1+pi2)) {np.log((2-pi2)/(1+pi2)):.6f} vs {-np.log(1.5*r2-1):.6f}")

# ---------- D. metaplectic vacuum characteristic function
n, L = 2, 50
A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); A = 0.3 * (A + A.conj().T) / 2
B = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); B = 0.3 * (B + B.T) / 2
a1 = np.diag(np.sqrt(np.arange(1, L)), 1); IL = np.eye(L)
ops = [np.kron(a1, IL), np.kron(IL, a1)]
Q = sum(A[i, j] * ops[i].conj().T @ ops[j] for i in range(n) for j in range(n))
Q = Q + 0.5 * sum(B[i, j] * ops[i].conj().T @ ops[j].conj().T + np.conj(B[i, j]) * ops[i] @ ops[j] for i in range(n) for j in range(n))
Hm = np.block([[A, B], [B.conj(), A.conj()]]); eta = np.diag([1.] * n + [-1.] * n)
worst = 0.0
for s in (0.3, -0.4, 0.7j, 1.1j, -0.9j):
    fock = sl.expm(s * Q)[0, 0]
    T = sl.expm(s * eta @ Hm)
    formula = np.exp(-s * np.trace(A) / 2) * np.linalg.det(T[n:, n:]) ** -0.5
    worst = max(worst, abs(fock - formula))
k2_fock = np.real((Q @ Q)[0, 0]); k2_formula = 0.5 * np.real(np.trace(B @ B.conj().T))
print(f"D. Fock vs det formula: max |diff| {worst:.1e} at five s values; variance {k2_fock:.12f} vs Tr(BB*)/2 {k2_formula:.12f}")

# ---------- E. QEI constant and margin
def fB(a, d):
    if a <= 0: return 0.0
    if a <= d: return np.exp(-a) + a - 1
    return d - np.exp(-a) * (np.exp(d) - 1)

def fBp(a, d):
    if a <= 0: return 0.0
    if a <= d: return 1 - np.exp(-a)
    return np.exp(-a) * (np.exp(d) - 1)

def Bq(d):
    f = lambda a: fBp(a, d) ** 2 / fB(a, d) if fB(a, d) > 0 else 2.0
    return 0.25 * (integrate.quad(f, 0, d, limit=200)[0] + integrate.quad(f, d, np.inf, limit=200)[0])

gap = lambda d: 0.75 * (d - 1 + np.exp(-d))
for d in (0.5, 1.0, 1.5, 2.0, 3.0):
    print(f"E. d={d}: gap {gap(d):.4f}  B {Bq(d):.5f}  m {gap(d)-Bq(d):+.4f}")
dc = optimize.brentq(lambda d: gap(d) - Bq(d), 1.0, 2.5)
print(f"   zero of m: d_c = {dc:.4f}; classical threshold min gap/d at d=1: {gap(1.0):.4f}")
