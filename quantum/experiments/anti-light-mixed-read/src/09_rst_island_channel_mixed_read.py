"""P1: RST island channel toy (Theorem R two-weight form) and the three certificates.

Channel on one diary qubit, flagged mixture of three branches, each tensored with a thermal radiation factor tau:
  flag 0 (weight p_in):  identity                     (diary inside the island, decoder on R u I sees it)
  flag 1 (weight p_mid): partial dephasing, strength q (branch point straddles the diary)
  flag 2 (weight p_out): replacement by I/2            (diary outside, Hawking-like)
Computed: rho_2 (two-copy ratio), four-copy Jensen certificate l_P, single-copy t_P and d_P, the PROVED bounds
F_Petz >= (1 + sum l_P)/4 and F_Petz >= (d_X^2 + d_Y^2)/2, the exact F_Petz, and the sign-flip (Z o N) test.
Definitions from dilaton-radiation-paulis.md and rst-loss-theorem-and-replica-purity-ratio.md.
"""
import numpy as np
from scipy.linalg import sqrtm

I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0, -1.0]).astype(complex)
PAULI = {"X": X, "Y": Y, "Z": Z}

def thermal(d, beta):
    w = np.exp(-beta * np.arange(d)); return np.diag(w / w.sum())

def channel(rho, p, q, tau, flip=False):
    p_in, p_mid, p_out = p
    deph = (1 - q) * rho + q * Z @ rho @ Z
    out_q = [p_in * rho, p_mid * deph, p_out * np.trace(rho) * I2 / 2]
    if flip:
        out_q = [Z @ o @ Z for o in out_q]
    blocks = [np.kron(o, tau) for o in out_q]
    d = blocks[0].shape[0]
    M = np.zeros((3 * d, 3 * d), complex)
    for i, b in enumerate(blocks):
        M[i*d:(i+1)*d, i*d:(i+1)*d] = b
    return M

def psd_inv_sqrt(R, tol=1e-12):
    w, V = np.linalg.eigh(R); w = np.where(w > tol, w, np.inf)
    return V @ np.diag(1 / np.sqrt(w)) @ V.conj().T

def certs(p, q, tau, flip=False):
    N = lambda rho: channel(rho, p, q, tau, flip)
    R = N(I2 / 2); T = np.real(np.trace(R @ R))
    B = {k: N(P) for k, P in PAULI.items()}
    m0 = {k: np.real(np.trace(B[k] @ B[k])) for k in B}
    rho2 = 1 + sum(m0.values()) / (12 * T)
    m1 = {k: np.real(np.trace(B[k] @ R @ B[k] @ R)) for k in B}
    ell = {k: (m0[k] / 4) * np.sqrt(m0[k] / m1[k]) if m0[k] > 0 else 0.0 for k in B}
    Rm = psd_inv_sqrt(R)
    t = {k: np.real(np.trace(B[k] @ Rm @ B[k] @ Rm)) / 4 for k in B}
    d = {k: np.sum(abs(np.linalg.eigvalsh((B[k] + B[k].conj().T) / 2))) / 2 for k in B}
    F_petz = (1 + t["X"] + t["Y"] + t["Z"]) / 4
    F_four = (1 + ell["X"] + ell["Y"] + ell["Z"]) / 4
    F_single = (d["X"] ** 2 + d["Y"] ** 2) / 2
    S2 = -np.log(np.real(np.trace(tau @ tau))); S4 = -np.log(np.real(np.trace(np.linalg.matrix_power(tau, 4)))) / 3
    return dict(rho2=rho2, F_petz=F_petz, F_four=F_four, F_single=F_single, t=t, d=d, ell=ell, S2mS4=S2 - S4, T=T)

q = 0.25
print("== P1a/P1b/P1c: rho_2, four-copy and single-copy certificates vs thermal radiation factor ==")
print(" p_out  p_mid | d_env beta | S2-S4 |  rho_2   | F_exact(Petz) | four-copy bound | single-copy bound (d_X^2+d_Y^2)/2")
for (p_out, p_mid) in ((0.0002, 0.0002), (0.01, 0.02), (0.03, 0.02)):
    p = (1 - p_out - p_mid, p_mid, p_out)
    for d_env, beta in ((1, 1.0), (8, 1.0), (32, 0.25), (64, 0.1)):
        c = certs(p, q, thermal(d_env, beta))
        print(f"{p_out:6.4f} {p_mid:6.4f} | {d_env:5d} {beta:4.2f} | {c['S2mS4']:5.3f} | {c['rho2']:.6f} | {c['F_petz']:13.6f} | {c['F_four']:15.6f} | {c['F_single']:.6f}")
print("rho_2 and the single-copy numbers are independent of the thermal factor; the four-copy bound decays with S2-S4.")
# Factorization law (PROVED): B_P = b_P (x) tau and R = r (x) tau, so m0 scales by Tr tau^2 and m1 by Tr tau^4,
# hence l_P(tau) = l_P(pure) * exp(-1.5 (S2 - S4)).  A thermal factor alone caps S2-S4 near 0.23; the observer
# twist in the corpus adds C_O/8 -> infinity.  Evaluate the law for the first row and extrapolate.
p = (1 - 0.0004, 0.0002, 0.0002)
c_pure = certs(p, q, thermal(1, 1.0)); ell_pure = sum(c_pure["ell"].values())
c_th = certs(p, q, thermal(64, 0.1))
print(f"factorization check: predicted four-copy bound at S2-S4={c_th['S2mS4']:.3f}: {(1 + ell_pure*np.exp(-1.5*c_th['S2mS4']))/4:.6f} vs matrix {c_th['F_four']:.6f}")
print("extrapolated four-copy bound (1 + sum l_P e^{-1.5 (S2-S4)})/4 vs S2-S4, same channel (single-copy bound stays 0.9994):")
for s in (0.5, 1.0, 1.5, 3.0, 10.0):
    print(f"  S2-S4 = {s:5.1f}: four-copy bound {(1 + ell_pure*np.exp(-1.5*s))/4:.4f}")
print()
print("== P1d: sign flip Z o N ==")
p = (0.97, 0.02, 0.01); tau = thermal(8, 1.0)
c0, c1 = certs(p, q, tau), certs(p, q, tau, flip=True)
print(f"rho_2 unflipped {c0['rho2']:.12f}, flipped {c1['rho2']:.12f}, difference {abs(c0['rho2']-c1['rho2']):.1e}")
print(f"m_P unchanged; t_X: {c0['t']['X']:+.6f} vs {c1['t']['X']:+.6f} (same), but the Pauli transfer signs flip:")
# decoder calibrated on unflipped sign: Bell fidelity on flipped channel = (1 - tX - tY + tZ)/4
F_wrong = (1 - c1['t']['X'] - c1['t']['Y'] + c1['t']['Z']) / 4
print(f"  Bell fidelity of the unflipped-calibrated Petz decoder on the flipped channel = {F_wrong:.6f} (vs {c0['F_petz']:.6f} with the right sign)")
# mixed read: single-copy <X> on N(|+><+|) against the reference phase
plus = (I2 + X) / 2
for name, fl in (("unflipped", False), ("flipped", True)):
    out = channel(plus, p, q, tau, fl)
    d = 2 * tau.shape[0]
    Xbig = np.zeros_like(out)
    for i in range(3):
        Xbig[i*d:(i+1)*d, i*d:(i+1)*d] = np.kron(X, np.eye(tau.shape[0]))
    print(f"  mixed read <X> on N(|+>) {name}: {np.real(np.trace(out @ Xbig)):+.6f}   (contrast bound 2 p_in - 1 = {2*p[0]-1:+.4f})")
print("The two-copy ratio cannot see the sign; the single-copy read against the calibrated phase reads it directly.")
