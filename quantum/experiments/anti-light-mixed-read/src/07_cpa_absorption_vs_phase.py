"""E3: is the coherent perfect absorber's phase-controlled absorption a Prop. 4 read?

Absorption of two-sided illumination a=(1, e^{i phi})/sqrt2 of the lossy slab from checks/02 as a function of phi.
Fit A(phi) = A0 + A1 cos(phi) + B1 sin(phi) + A2 cos(2 phi) + B2 sin(2 phi).  Prop. 4 structure predicts the modulation
is a pure first harmonic (the cross term 2 Re(E1 E2*)) with no cos(2 phi) at leading order, and that the depth A1
equals twice the product of the single-beam absorbed amplitudes defined through the slab's absorption form 1 - S^dag S.
"""
import numpy as np, importlib.util, io, contextlib, pathlib

spec = importlib.util.spec_from_file_location("cpa", pathlib.Path(__file__).with_name("02_antilaser_cpa_and_pi_shift.py"))
cpa = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(cpa)
S = cpa.S                                   # scattering matrix at the CPA point found in checks/02
A = np.eye(2) - S.conj().T @ S              # absorption form: absorbed power = a^dag A a (Hermitian)
phis = np.linspace(0, 2 * np.pi, 361, endpoint=False)
absorbed = []
for phi in phis:
    a = np.array([1.0, np.exp(1j * phi)]) / np.sqrt(2)
    absorbed.append(np.real(a.conj() @ A @ a))
absorbed = np.array(absorbed)
X = np.column_stack([np.ones_like(phis), np.cos(phis), np.sin(phis), np.cos(2 * phis), np.sin(2 * phis)])
coef, *_ = np.linalg.lstsq(X, absorbed, rcond=None)
A0, A1, B1, A2, B2 = coef
print("absorption vs relative phase, Fourier fit:")
print(f"  A0 = {A0:.6f}  A1 cos = {A1:+.6f}  B1 sin = {B1:+.6f}  A2 cos2 = {A2:+.2e}  B2 sin2 = {B2:+.2e}")
print(f"  second harmonic / first harmonic = {np.hypot(A2,B2)/np.hypot(A1,B1):.1e}  (exactly zero for a quadratic form: PROVED)")
# Prop. 4 identity for the quadratic form Q(a) = a^dag A a:  Q(E1+E2) - Q(E1) - Q(E2) = 2 Re(E1^dag A E2)
E1 = np.array([1.0, 0.0]) / np.sqrt(2); E2 = np.array([0.0, 1.0]) / np.sqrt(2)
Q = lambda v: np.real(v.conj() @ A @ v)
cross = 2 * np.real(E1.conj() @ A @ E2)
print(f"  single-beam absorptions Q(E1) = {Q(E1):.6f}, Q(E2) = {Q(E2):.6f}; A0 = Q(E1)+Q(E2) = {Q(E1)+Q(E2):.6f}")
print(f"  modulation depth sqrt(A1^2+B1^2) = {np.hypot(A1,B1):.6f}; |2 E1^dag A E2| = {abs(2*(E1.conj() @ A @ E2)):.6f}")
print(f"  max absorption {absorbed.max():.6f} at phi = {np.degrees(phis[absorbed.argmax()]):.0f} deg; min {absorbed.min():.6f} at phi = {np.degrees(phis[absorbed.argmin()]):.0f} deg")
print("The CPA switch is the off-diagonal element of the absorption form, i.e. the Prop. 4 cross term; the 'anti' phase is the one that")
print("makes 2 Re(E1^dag A E2) most negative.  Perfect absorption needs |cross| = Q(E1)+Q(E2), i.e. A of rank one: S has a zero eigenvalue.")
