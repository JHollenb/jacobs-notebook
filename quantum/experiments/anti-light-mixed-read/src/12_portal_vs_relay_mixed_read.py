"""P4: does a mixed (homodyne) read distinguish a portal from an ordinary relay?

Three-mode transfer matrices on bins (-1, 0, +1).  Relay: T_R = U2 D U1 with symmetric U1, U2 and diagonal D
(reciprocal: T_R = T_R^T, as in the corpus relay post).  'Portal': any T_P with the same complex transfer
amplitude from bin -1 to bin +1.  Nonreciprocal variant: an isolator-like phase that differs forward vs reverse.
Mixed read: |E_out + L e^{i theta}|^2 - |E_out|^2 - |L|^2 = 2 Re(E_out L* e^{-i theta}) vs theta.
"""
import numpy as np
from scipy.linalg import expm

def coupler(i, j, g):
    H = np.zeros((3, 3), complex); H[i, j] = H[j, i] = g
    return expm(-1j * H)

U1 = coupler(0, 1, 0.9); U2 = coupler(1, 2, 0.9)
D = np.diag(np.exp(1j * np.array([0.0, 0.7, 0.0])))
T_relay = U2 @ D @ U1            # pulses in order 1 then 2, launch at bin -1, collect at bin +1
T_relay_rev = U1 @ D @ U2        # reversed pulse order, launch at +1, collect at -1 (the corpus's reversed run)
# reciprocity of the corpus relay: (U2 D U1)^T = U1 D U2, so the two runs share the complex amplitude
assert np.allclose(T_relay.T, T_relay_rev)
amp = T_relay[2, 0]
assert np.isclose(T_relay_rev[0, 2], amp)
# 'portal': different internal structure, same end-to-end amplitude both ways (reciprocal geometry)
T_portal = np.zeros((3, 3), complex); T_portal[2, 0] = amp; T_portal[0, 2] = amp; T_portal[1, 1] = 1
# nonreciprocal variant (frame dragging or a Faraday-type element): reverse amplitude picks up e^{i chi}
chi = 0.4
T_nonrec = T_portal.copy(); T_nonrec[0, 2] = amp * np.exp(1j * chi)
T_relay_iso = T_relay_rev.copy(); T_relay_iso[0, 2] = T_relay_rev[0, 2] * np.exp(1j * chi)   # relay plus an isolator phase

def mixed_read(T, src, dst, L=3.0, thetas=np.linspace(0, 2*np.pi, 37)):
    e = np.zeros(3, complex); e[src] = 1
    E = (T @ e)[dst]
    return np.array([abs(E + L*np.exp(1j*th))**2 - abs(E)**2 - L**2 for th in thetas])

f_relay = mixed_read(T_relay, 0, 2); f_portal = mixed_read(T_portal, 0, 2)
print(f"end-to-end amplitude |t| = {abs(amp):.4f}, phase {np.degrees(np.angle(amp)):+.1f} deg; power meter sees {abs(amp)**2:.4f} in both")
print(f"P4a: mixed-read fringe difference relay vs portal: max |delta| = {np.max(abs(f_relay - f_portal)):.1e}")
b_relay = mixed_read(T_relay_rev, 2, 0); b_portal = mixed_read(T_portal, 2, 0)
b_nonrec = mixed_read(T_nonrec, 2, 0); b_relay_iso = mixed_read(T_relay_iso, 2, 0)
print(f"P4b: reverse-direction fringe, relay vs reciprocal portal: {np.max(abs(b_relay - b_portal)):.1e}")
print(f"     reverse fringe, reciprocal portal vs nonreciprocal portal: {np.max(abs(b_portal - b_nonrec)):.3f} (nonzero: the signed read sees nonreciprocity)")
print(f"     reverse fringe, nonreciprocal portal vs relay-with-isolator: {np.max(abs(b_nonrec - b_relay_iso)):.1e} (a relay reproduces it)")
print("The mixed read measures the complex transfer amplitude, forward and reverse. Any device with the same amplitudes is indistinguishable.")
print("Distinguishing a portal needs an observable the relay cannot supply: geometry (independent timing/lensing) or fresh receipt attributable to the route.")
