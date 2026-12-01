"""M2: negative conditional entropy ('anti-information') against the RST two-copy ratio rho_2.

Identity (PROVED from Theorem B): rho_2 = (2/3)(1 + Tr J^2 / T) with J the Choi state of N on the maximally mixed
input and T = Tr N(I/2)^2 = Tr rho_B^2.  The Renyi-2 conditional entropy of the Choi state is
H_2(R|B) = ln Tr rho_B^2 - ln Tr rho_RB^2 = -ln(3 rho_2/2 - 1).  So rho_2 = 4/3 <=> H_2(R|B) = 0.
Compare with the von Neumann coherent information I_c = -S(R|B) = S(B) - S(RB) on random channels and on the
flagged island channel of checks/09.
"""
import numpy as np
from scipy.linalg import logm

rng = np.random.default_rng(7)
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0, -1.0]).astype(complex)
bell = np.zeros(4, complex); bell[0] = bell[3] = 1 / np.sqrt(2)      # |Phi> on R(ref) x A(input)

def vn(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-13]
    return -np.sum(w * np.log(w))

def random_isometry(dout, din=2):
    A = rng.normal(size=(dout, din)) + 1j * rng.normal(size=(dout, din))
    Q, _ = np.linalg.qr(A)
    return Q[:, :din]

def choi_and_rho2(V, dB):
    """V: isometry input(2) -> B (dB) x E.  Returns Choi state rho_RB, rho_2, H2(R|B), I_c."""
    dE = V.shape[0] // dB
    # apply V on the A half of |Phi>_{RA}: state on R x (B x E)
    psi = (np.kron(np.eye(2), V) @ bell).reshape(2, dB, dE)
    rho_RB = np.einsum('rbe,sce->rbsc', psi, psi.conj()).reshape(2 * dB, 2 * dB)
    rho_B = np.einsum('rbe,rce->bc', psi, psi.conj())
    T = np.real(np.trace(rho_B @ rho_B)); J2 = np.real(np.trace(rho_RB @ rho_RB))
    rho2 = (2 / 3) * (1 + J2 / T)
    H2 = np.log(T) - np.log(J2)
    Ic = vn(rho_B) - vn(rho_RB)
    return rho2, H2, Ic

print("== M2a: identity H2(R|B) = -ln(3 rho_2/2 - 1) on random channels ==")
rows = []
for k in range(3000):
    dB = int(rng.integers(2, 5)); dE = int(rng.integers(1, 5))
    V = random_isometry(dB * dE)
    rho2, H2, Ic = choi_and_rho2(V, dB)
    rows.append((rho2, H2, Ic))
rows = np.array(rows)
viol_id = np.max(abs(rows[:, 1] - (-np.log(1.5 * rows[:, 0] - 1))))
print(f"  max |H2(R|B) + ln(3 rho_2/2 - 1)| over 3000 channels: {viol_id:.1e}")
for r2 in (1.0, 4/3, 1.960, 1.9998, 2.0):
    print(f"  rho_2 = {r2:.4f} -> H2(R|B) = {-np.log(1.5*r2-1):+.4f} nats = {-np.log(1.5*r2-1)/np.log(2):+.4f} bits")
print("== M2b: I_c <= -H2(R|B) ? ==")
gap = -rows[:, 1] - rows[:, 2]
print(f"  min over channels of (-H2 - I_c) = {gap.min():+.3e}  (nonnegative = no violation); max = {gap.max():.3f} nats")
print("== M2c: lower envelope of I_c vs rho_2 ==")
r2, Ic = rows[:, 0], rows[:, 2] / np.log(2)
for lo, hi in ((1.0, 1.1), (1.3, 4/3), (4/3, 1.40), (1.40, 1.60), (1.60, 1.80), (1.80, 1.96), (1.96, 2.0)):
    m = (r2 >= lo) & (r2 < hi)
    if m.sum():
        print(f"  rho_2 in [{lo:.3f},{hi:.3f}): n={m.sum():4d}, I_c min {Ic[m].min():+.3f}, max {Ic[m].max():+.3f} bits; fraction with I_c>0: {(Ic[m]>0).mean():.2f}")
    else:
        print(f"  rho_2 in [{lo:.3f},{hi:.3f}): no random channels sampled")
# erasure family: p identity, (1-p) replacement with flag
print("== erasure family (p identity + flag, 1-p replacement + flag): exact curve ==")
for p in (0.3, 0.414, 0.5, 0.6, 0.83, 0.95, 0.99):
    V = np.zeros((2 * 2 * 2, 2), complex)   # B = flag(2) x qubit(2), E = (2) ; build Stinespring explicitly
    # branch 0: identity, env |0>; branch 1: replace by I/2 via swap with env maximally mixed -> use env qubit as the output and input to env
    # isometry: |a> -> sqrt(p) |0>_f |a>_B |0>_E + sqrt(1-p) |1>_f (|Phi>_{B E'} tensor |a> moved into E) : need E of dim 4; do directly
    dB, dE = 4, 4
    V = np.zeros((dB * dE, 2), complex)
    Phi = np.zeros((2, 2), complex); Phi[0, 0] = Phi[1, 1] = 1 / np.sqrt(2)
    for a in range(2):
        v = np.zeros((2, 2, 2, 2), complex)           # (flag, Bq, E1, E2)
        v[0, a, 0, 0] += np.sqrt(p)
        for b in range(2):
            for e in range(2):
                v[1, b, e, a] += np.sqrt(1 - p) * Phi[b, e]
        V[:, a] = v.reshape(-1)
    rho2, H2, Ic = choi_and_rho2(V, dB)
    print(f"  p = {p:.3f}: rho_2 = {rho2:.4f}, H2(R|B) = {H2/np.log(2):+.4f} bits, I_c = {Ic/np.log(2):+.4f} bits (2p-1 = {2*p-1:+.3f})")
print("== M2d: flagged island channel of checks/09 ((p_out, p_mid) = (0.01, 0.02), q = 1/4) ==")
p_in, p_mid, p_out, q = 0.97, 0.02, 0.01, 0.25
# Stinespring: flag(3) x qubit(2) output; env: for dephasing a qubit, for replacement 2 qubits
dB, dE = 6, 8
V = np.zeros((dB * dE, 2), complex)
Phi = np.zeros((2, 2), complex); Phi[0, 0] = Phi[1, 1] = 1 / np.sqrt(2)
for a in range(2):
    v = np.zeros((3, 2, 8), complex)
    v[0, a, 0] += np.sqrt(p_in)
    # dephasing: sqrt(1-q) I |a> |e=1> + sqrt(q) Z|a> |e=2>
    v[1, a, 1] += np.sqrt(p_mid) * np.sqrt(1 - q)
    v[1, a, 2] += np.sqrt(p_mid) * np.sqrt(q) * (1 if a == 0 else -1)
    for b in range(2):
        for e in range(2):
            v[2, b, 4 + 2 * e + a] += np.sqrt(p_out) * Phi[b, e]
    V[:, a] = v.reshape(-1)
rho2, H2, Ic = choi_and_rho2(V, dB)
print(f"  rho_2 = {rho2:.6f} (checks/09: 1.999681), H2(R|B) = {H2/np.log(2):+.4f} bits, I_c = {Ic/np.log(2):+.4f} bits")
print("  State merging: the diary can be merged into the island algebra with |S(R|B)| ebits gained per use when S(R|B) < 0.")
print("  Both quantities are channel properties: neither is a single-shot fidelity certificate.")
