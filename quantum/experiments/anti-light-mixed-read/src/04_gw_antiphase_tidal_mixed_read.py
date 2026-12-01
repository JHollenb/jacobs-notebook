"""Gravity: antiphase strain, tidal tensor sign, helicity rotation, and the mixed read.

(1) For a plus-polarized wave, -h_plus equals h_plus in a transverse frame rotated by 90 degrees.
    General rule: a helicity-s field flips sign under a rotation by pi/s (s=1 photon: pi, s=2 graviton: pi/2).
    The Newtonian potential is s=0: no rotation flips it, so 'anti-gravity' there needs negative mass.
(2) Energy flux ~ <hdot_+^2 + hdot_x^2> is blind to the sign.  A mixed read against a reference line
    (photon-calibrator style) recovers the signed strain through the cross term.
(3) Two antiphase quadrupole emitters a distance d apart: the total radiated power is 2P0(1 - F(kd)).
    At d << lambda nothing is emitted (sources cancel).  No negative energy anywhere; shown with a
    scalar-wave surrogate whose pattern integral is exact.
"""
import numpy as np

print("== (1) helicity rotation ==")
hp, hx = 1.0, 0.0
H = np.array([[hp, hx], [hx, -hp]])                 # TT strain tensor, plus polarization
def rot(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])
for deg in (45, 90, 180):
    R = rot(np.radians(deg))
    Hr = R @ H @ R.T
    print(f"rotate frame by {deg:3d} deg: h_+ -> {Hr[0,0]:+.3f}, h_x -> {Hr[0,1]:+.3f}")
print("so -h_+ (antiphase GW) is the same wave seen in a frame rotated by 90 deg; for a vector E it takes 180 deg.")
# tidal tensor E_ij = -(1/2) d^2 h_ij / dt^2 for a monochromatic wave flips with h; its eigenvalues are +-, traceless
t = np.linspace(0, 1, 7)
omega = 2 * np.pi
for sgn in (+1, -1):
    E_xx = 0.5 * omega**2 * sgn * np.cos(omega * t)    # -1/2 * d2/dt2 (sgn cos) = +1/2 w^2 sgn cos
    print(f"sign {sgn:+d}: tidal E_xx at t=0 {E_xx[0]:+.2f}, E_yy {-E_xx[0]:+.2f} (traceless: stretch one axis, squeeze the other)")
print("The antiphase wave swaps which axis stretches; the Newtonian tidal tensor of a point mass has trace 0 too, but its")
print("monopole potential -GM/r is a scalar whose sign is fixed by the mass sign, not by any frame rotation.")
print()

print("== (2) sign-blind energy and the mixed read ==")
fs, T = 4096, 1.0
t = np.arange(0, T, 1 / fs)
f0 = 100.0
h_sig = 1e-21 * np.sin(2 * np.pi * f0 * t)
for sgn in (+1, -1):
    hd = np.gradient(sgn * h_sig, 1 / fs)
    print(f"sign {sgn:+d}: <hdot^2> = {np.mean(hd**2):.4e}  (identical)")
h_ref = 1e-19 * np.sin(2 * np.pi * f0 * t)           # calibrated reference line, 100x larger scale
rng = np.random.default_rng(2)
noise = 3e-21 * rng.normal(size=t.size)
for sgn in (+1, -1):
    tot = sgn * h_sig + h_ref + noise
    cross = np.mean(tot**2) - np.mean(h_ref**2) - np.mean((sgn * h_sig)**2) - np.mean(noise**2)
    est = cross / (2 * np.mean(h_ref**2) / 1e-19)      # divide by 2<h_ref * (unit-amp ref)>
    print(f"sign {sgn:+d}: baseline-subtracted quadratic read = {cross:+.3e} -> estimated signed amplitude {est:+.3e}")
print("The reference's square and the signal's square cancel in the baseline subtraction; the signed cross term 2<h h_ref> survives.")
print()

print("== (3) antiphase cancellation: where the energy goes ==")
# scalar monopole surrogate: two point sources with amplitudes +1 and -1 at separation d along z;
# far-field amplitude ~ 1 - exp(i k d cos(theta)); power pattern integrated over the sphere.
def total_power(kd, n=20001):
    th = np.linspace(0, np.pi, n)
    pat = abs(1 - np.exp(1j * kd * np.cos(th)))**2 * np.sin(th)
    return 2 * np.pi * np.trapezoid(pat, th) / (4 * np.pi)          # normalized so one source alone gives 1
for kd in (0.01, 0.1, 1.0, np.pi, 10.0):
    P = total_power(kd)
    print(f"kd = {kd:6.2f}: total power / P0 = {P:.5f}  (two independent sources would give 2; exact 2(1 - sinc(kd)) = {2*(1-np.sin(kd)/kd):.5f})")
print("At small kd the two antiphase emitters simply do not radiate: the energy was never supplied by the sources (reaction force)." )
print("At kd ~ pi the power is redistributed into other directions.  No region receives negative energy flux.")
