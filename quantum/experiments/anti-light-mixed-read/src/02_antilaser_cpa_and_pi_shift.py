"""'Anti-light' as the pi-shifted field: two concrete energy accountings.

Part A: lossless beam splitter.  Adding -E to E in one port sends all energy to the other port.
Part B: coherent perfect absorber (time-reversed laser) in 1D.  A lossy slab illuminated from
both sides with the right relative phase absorbs essentially all incident light; flipping the
relative phase by pi gives a bright output.  Transfer-matrix solution, scalar Helmholtz.
"""
import numpy as np

print("== Part A: lossless 50:50 beam splitter, inputs E and -E ==")
BS = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
for b in (1.0, -1.0, 1j):
    a = np.array([1.0, b])
    out = BS @ a
    print(f"inputs ({a[0]:+.0f},{a[1]:+.0f}) -> outputs |{abs(out[0])**2:.2f}|, |{abs(out[1])**2:.2f}| ; total in {np.sum(abs(a)**2):.2f}, out {np.sum(abs(out)**2):.2f}")
print("Destructive interference in one port is constructive in the other. No negative energy appears.")
print()


def slab_S(k, n, L):
    """Scattering matrix of a slab of complex index n, thickness L, in vacuum; wavenumber k.
    Returns S acting on (incoming left amplitude, incoming right amplitude) -> (outgoing left, outgoing right).
    """
    q = n * k
    # Interface matrices for E and dE/dx continuity: solve directly via linear system
    # Fields: left x<0: a e^{ikx} + b e^{-ikx}; slab 0<x<L: c e^{iqx} + d e^{-iqx}; right x>L: f e^{ik(x-L)} + g e^{-ik(x-L)}
    # Inputs a (from left), g (from right); outputs b (left), f (right).
    def solve(a, g):
        # unknowns b, c, d, f
        eL = np.exp(1j * q * L)
        A = np.array([
            [1, -1, -1, 0],                             # x=0 continuity: a + b = c + d
            [-1j * k, -1j * q, 1j * q, 0],              # x=0 derivative: ik a - ik b = iq c - iq d
            [0, eL, 1 / eL, -1],                        # x=L continuity: c eL + d/eL = f + g
            [0, 1j * q * eL, -1j * q / eL, -1j * k],    # x=L derivative: iq(c eL - d/eL) = ik f - ik g
        ], dtype=complex)
        rhs = np.array([-a, -1j * k * a, g, -1j * k * g], dtype=complex)
        b, c, d, f = np.linalg.solve(A, rhs)
        return b, f
    b1, f1 = solve(1.0, 0.0)
    b2, f2 = solve(0.0, 1.0)
    return np.array([[b1, b2], [f1, f2]])


print("== Part B: coherent perfect absorber, 1D lossy slab ==")
n_re = 3.0
L = 1.0
best = None
for n_im in np.linspace(0.0, 0.3, 16):
    n = n_re + 1j * n_im
    for k in np.linspace(2.0, 8.0, 1201):
        S = slab_S(k, n, L)
        w, V = np.linalg.eig(S)
        i = np.argmin(abs(w))
        if best is None or abs(w[i]) < best[0]:
            best = (abs(w[i]), k, n, V[:, i], S)
smin, k, n, v, S = best
v = v / np.linalg.norm(v)
out_cpa = S @ v
flip = v * np.array([1, -1])          # pi shift on the right-hand beam
out_flip = S @ flip
print(f"min |S eigenvalue| = {smin:.2e} at k={k:.4f}, n={n.real:.3f}+{n.imag:.4f}i, L={L}")
print(f"CPA input (|a|^2,|g|^2) = ({abs(v[0])**2:.3f},{abs(v[1])**2:.3f}), relative phase {np.degrees(np.angle(v[1]/v[0])):+.1f} deg")
print(f"  output energy fraction = {np.sum(abs(out_cpa)**2):.2e}  -> absorbed {1-np.sum(abs(out_cpa)**2):.6f}")
print(f"pi-flipped input: output energy fraction = {np.sum(abs(out_flip)**2):.3f} -> absorbed {1-np.sum(abs(out_flip)**2):.3f}")
Sl = slab_S(k, n_re + 0j, L)
print(f"lossless control at same k: |det S| = {abs(np.linalg.det(Sl)):.6f}, unitary -> no absorption possible, only redistribution")
print("The 'anti-laser' is the interferometric control of absorption: the pi shift toggles absorption, not creation of negative light.")
