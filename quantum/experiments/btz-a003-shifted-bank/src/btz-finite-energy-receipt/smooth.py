"""Recompute the source for a finite-width packet and solve both null-dust streams."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.optimize import brentq

from run import IN_STATE, ROOT, MassHistory


DELTA_M = 0.02
WIDTH = 0.1
CUT_START, CUT_END = 200., 500.


class LeftRamp:
    def __init__(self, label):
        self.start = np.log(label)-WIDTH/2
        self.stop = self.start+WIDTH

    def __call__(self, w):
        x = np.clip((w-self.start)/WIDTH, 0, 1)
        return 1+DELTA_M*x**3*(10+x*(-15+6*x))

    def rate(self, w):
        x = np.clip((w-self.start)/WIDTH, 0, 1)
        return (30*DELTA_M/WIDTH)*x*x*(1-x)**2


def segmented_solution(rhs, initial, edges):
    segments = []
    for a, b in zip(edges[:-1], edges[1:]):
        result = solve_ivp(rhs, (a, b), initial, method='DOP853', rtol=1e-12, atol=2e-14,
                           dense_output=True, max_step=0.10)
        if not result.success:
            raise RuntimeError(result.message)
        segments.append(result.sol)
        initial = result.y[:, -1]

    def evaluate(point):
        point = np.asarray(point)
        if point.ndim == 0:
            i = np.searchsorted(edges[1:-1], point, side='left')
            return segments[i](point)
        return np.array([evaluate(item) for item in point]).T

    return evaluate


def triangular_scalar_transfer(left, points, modes, q_ends, timelike):
    """Use the exact radial null flow of the ramp to build the scalar mesh."""
    stop = np.log(q_ends[1])
    mass = left

    def rhs(time, state):
        generator = np.array([[0., -0.5], [-mass(time)/2, 0.]])
        return (generator @ state.reshape(2, 2)).ravel()

    flow = segmented_solution(rhs, np.eye(2).ravel(), (left.start, left.stop, stop))
    line = np.linspace(left.start, stop, points)
    center = (line[1:]+line[:-1])/2
    step = line[1]-line[0]

    def geometry(w, u):
        incoming = flow(w).T.reshape(len(w), 2, 2)
        outgoing = np.linalg.inv(flow(u).T.reshape(len(u), 2, 2))[:, :, 1]
        return np.einsum('wij,uj->wui', incoming, outgoing)

    states = geometry(center, center)
    integrated = -step*step/(4*states[..., 1, None]**2)*(modes**2+mass(center)[:, None, None]/4)
    diagonals = np.arange(len(center))
    diagonal_states = geometry(center-step/6, center+step/6)
    integrated[diagonals, diagonals] = (-step*step/(4*diagonal_states[diagonals, diagonals, 1, None]**2)
                                        *(modes**2+mass(center-step/6)[:, None]/4))
    ratio = (1+integrated/4)/(1-integrated/4)
    initial = geometry(np.array([left.start]), line)[0]
    z = initial[:, 0]/initial[:, 1]
    transfer = timelike['transfer_to_boundary'](line, ratio, np.log(q_ends[0]))
    return z, transfer


class AdaptiveAngularCovariance:
    """Integrate angular harmonics on the cover, resolving the near-horizon peak."""

    def __init__(self, launch, modes, transfer, angular_order):
        self.radial, self.transfer = transfer
        self.rate = launch*(1+self.radial[:,None])
        nodes,weights = leggauss(angular_order)
        peak_width = np.sqrt(launch)
        interval = np.arcsinh(1/peak_width)
        t = .5*interval*(nodes+1)
        theta = peak_width*np.sinh(t)
        jacobian = .5*interval*peak_width*np.cosh(t)
        inner = weights*jacobian
        middle = 1+3*(nodes+1)
        outer = 7+8.5*(nodes+1)
        theta = np.r_[theta,middle,outer]
        weight = np.r_[inner,3*weights,8.5*weights]
        self.kernel = (weight[:,None]/np.pi)*np.cos(theta[:,None]*modes)
        self.cosh_minus_one = 2*np.sinh(theta/2)**2

    def at_boundary(self, u, q, derivative):
        radial = self.radial[:,None]
        base = self.cosh_minus_one[None,:]+u*self.rate
        plus,minus = base+(1+radial),base+(1-radial)
        if derivative:
            fields = -.25*self.rate*(plus**-1.5+minus**-1.5)
        else:
            fields = .5*(plus**-.5+minus**-.5)
        coefficients = fields@self.kernel
        return np.einsum('jzn,zn->jn',self.transfer(np.log(q)),coefficients)


def compute_stress(left, settings, points, maximum_mode, samples, *, make_covariance=None, switching=None):
    null = runpy.run_path(str(ROOT/'btz-null-in-state/run.py'))
    timelike = runpy.run_path(str(ROOT/'btz-timelike-in-state/run.py'))
    q_end = (settings['switch_on'], settings['switch_off'])
    mode = np.arange(maximum_mode+1)
    transfer = triangular_scalar_transfer(left, points, mode, q_end, timelike)
    if make_covariance is None:
        cov = null['Covariance'](left(left.stop), np.exp(left.start), np.linspace(*np.log(q_end), 4),
                                 points, mode, 2048, radial_transfer=transfer)
    else:
        cov = make_covariance(np.exp(left.start), mode, transfer)
    start, stop = np.log(q_end)
    late = np.sort(np.r_[np.linspace(stop, np.log(1e5), 2*samples-1), np.log([CUT_START, CUT_END])])
    segments = (np.linspace(start, stop, samples), late)
    nodes, weights = leggauss(48)
    raw, flux = [], []
    for j, v in enumerate(segments):
        u = np.exp(v)
        u = (np.clip(u, *q_end) if j == 0 else np.maximum(u, np.nextafter(q_end[1], np.inf)))
        s = settings['amplitude']*np.array([null['stress'](x, q_end, nodes, weights, cov, mode,
                                                          4*maximum_mode+48, switching=switching) for x in u])
        x = np.clip((v-np.log(CUT_START))/(np.log(CUT_END)-np.log(CUT_START)), 0, 1)
        ramp = x**3*(10+x*(-15+6*x))
        raw.append(s)
        flux.append(s*(1-ramp))
    return segments, raw, flux


# Bilinear forms for the conformal denominator D and areal numerator N.
D_FORM = np.diag([0., 0., 1., 1.])
N_FORM = np.array([[0., 0., 1., 0.], [0., 0., 0., 1.], [1., 0., -1., 0.], [0., 1., 0., 1.]])


def derivative(mass, vector):
    a, b, c, d = vector
    return -np.array([mass*c, mass*d, a, b])/2


def second_derivative(mass, rate, vector):
    return mass*vector/4-rate*np.array([vector[2], vector[3], 0., 0.])/2


class TwoStream:
    def __init__(self, segments, flux, left, scale):
        incident = MassHistory(segments, flux, scale)
        self.left = left
        self.start = incident.edges[0]
        self.end = incident.edges[-1]
        self.cut = np.log(CUT_END)
        self.right_mass = lambda v: incident(min(v, self.cut))
        self.right_rate = lambda v: incident.rate(v) if v < self.cut else 0.
        active_edges = [self.start, incident.edges[1], self.cut]
        minima = list(active_edges)
        for (lo, hi), (_, _, polynomial) in zip(zip(active_edges[:-1], active_edges[1:]), incident.phases):
            points = polynomial.roots(extrapolate=False)
            minima.extend(points[(lo < points) & (points < hi)].tolist())
        self.minimum_right_mass = min(self.right_mass(v) for v in minima)
        u0, y0 = np.exp(self.start), np.exp(left.start)
        self.normalization = u0*y0
        self.r_flow = segmented_solution(lambda v, s: derivative(self.right_mass(v), s),
                                         (1., -u0, 1., u0), (*incident.edges[:2], self.cut, self.end))
        self.l_flow = segmented_solution(lambda w, s: derivative(self.left(w), s),
                                         (1., -y0, 1., y0), (left.start, left.stop))
        self.y0 = y0

    def geometry(self, v, w):
        r, l = self.r_flow(v), self.l_flow(w)
        rv, lw = derivative(self.right_mass(v), r), derivative(self.left(w), l)
        return (r @ D_FORM @ l, r @ N_FORM @ l, rv @ D_FORM @ l, r @ D_FORM @ lw,
                rv @ N_FORM @ l, r @ N_FORM @ lw)

    def geometry_mass(self, v, w):
        d, n, dv, dw, nv, nw = self.geometry(v, w)
        return (n*n+(nv*d-n*dv)*(nw*d-n*dw)/self.normalization)/d**2

    def residuals(self, v, w):
        r, l = self.r_flow(v), self.l_flow(w)
        mr, ml = self.right_mass(v), self.left(w)
        mv, mw = self.right_rate(v), self.left.rate(w)
        rv, lw = derivative(mr, r), derivative(ml, l)
        rv2, lw2 = second_derivative(mr, mv, r), second_derivative(ml, mw, l)
        d, n, dv, dw, nv, nw = self.geometry(v, w)
        d_vw, n_vw = rv @ D_FORM @ lw, rv @ N_FORM @ lw
        return np.array([(rv2 @ N_FORM @ l*d-n*(rv2 @ D_FORM @ l))/d**2+mv/2,
                         (r @ N_FORM @ lw2*d-n*(r @ D_FORM @ lw2))/d**2+mw/2,
                         d*d_vw-dv*dw-self.normalization,
                         n_vw*d*d-(nv*dw+nw*dv+n*d_vw)*d+2*n*(dv*dw+self.normalization)])

    def arrivals(self, count):
        rows = []
        for w in np.linspace(self.left.start, self.left.stop, count):
            def boundary(v):
                return self.geometry(v, w)[0]

            if boundary(self.end) > 0:
                return None
            v = brentq(boundary, self.start, self.end, xtol=3e-13)
            d, n, dv, dw, _, _ = self.geometry(v, w)
            slope = -dw/dv
            if n <= 0 or dv >= 0 or slope <= 0:
                raise RuntimeError('Encountered a non-receiving branch of the boundary.')
            right_clock_rate = 2*np.sqrt(self.normalization*slope)/n
            power = -self.left.rate(w)*n*dv/(2*self.normalization)
            rows.append((w, v, right_clock_rate, power, abs(d)))
        return np.array(rows)

    def continuous_branch_check(self, w, v):
        _, _, c, d = self.l_flow(w)
        y = d/c
        a, b, c, d = self.r_flow(self.cut)
        k = np.sqrt(self.right_mass(self.cut))
        constant, slope = c+d*y, a+b*y
        after_cut = self.cut+2*np.arctanh(k*constant/slope)/k
        # The two conditions are affine in the monotone outgoing label y.
        # They need only be checked at the edges of the packet.
        endpoint = [0, len(y)-1]
        min_d = float(min(constant[endpoint]))
        min_slope = float(min((slope-k*constant)[endpoint]))
        correction = (y[-1]-y[0])*DELTA_M/(2*self.y0)
        radius_floor = 0.5-correction
        if min_d <= 0 or min_slope <= 0 or self.minimum_right_mass <= 0.25 or radius_floor <= 0:
            raise RuntimeError('The continuous receiving branch was not certified.')
        return {'min_right_mass_over_active_source': self.minimum_right_mass,
                'min_denominator_at_source_end_over_packet': min_d,
                'min_outgoing_vacuum_escape_margin_over_packet': min_slope,
                'lower_bound_areal_radius_before_reception': float(radius_floor),
                'max_independent_vacuum_arrival_clock_label_error': float(max(abs(after_cut-v)))}


def describe(model, count):
    arrivals = model.arrivals(count)
    if arrivals is None:
        return {'outcome': 'no_complete_packet_reception_in_time_window'}
    w, v, clock_rate, flux, error = arrivals.T
    if v.min() <= model.cut:
        raise RuntimeError('The full incoming source needs to be scheduled before packet reception.')
    t_r = v[0]+cumulative_simpson(clock_rate, x=w, initial=0)
    energy = simpson(flux, x=w)
    diagnostic_time = (v[0]+model.cut)/2
    forward_mass = model.geometry_mass(diagnostic_time, w[0])
    behind_mass = model.geometry_mass(diagnostic_time, w[-1])
    estimate = [model.residuals(tv, tw) for tv in np.linspace(model.start+.01, model.cut+.1, 55)
                for tw in w[::max(1, len(w)//20)]]
    return {'outcome': 'complete_packet_boundary_received',
            'energy_to_8G3': float(energy), 'relative_to_injected_energy': float(energy/DELTA_M),
            'right_boundary_clock_interval': [float(t_r[0]), float(t_r[-1])],
            'clock_duration': float(t_r[-1]-t_r[0]),
            'left_boundary_emission_duration': float(w[-1]-w[0]),
            'first_arrival_U_label': float(np.exp(v[0])), 'last_arrival_U_label': float(np.exp(v[-1])),
            'minimum_transmitted_mass_flux_per_left_time': float(min(flux)),
            'ahead_vacuum_mass': float(forward_mass), 'behind_vacuum_mass': float(behind_mass),
            'energy_vs_vacuum_mass_difference': float(energy-(forward_mass-behind_mass)),
            'max_layer_energy_clock_reciprocity_error': float(max(abs(flux*clock_rate-model.left.rate(w)))),
            'boundary_root_max_absolute_residual': float(max(error)),
            'continuous_receiving_branch': model.continuous_branch_check(w, v),
            'Einstein_residual_order': ['right_constraint', 'left_constraint', 'conformal', 'areal_cross'],
            'Einstein_max_absolute_residuals': np.max(np.abs(estimate), axis=0).tolist(),
            'arrival_samples': {'left_clock': w.tolist(), 'right_clock': t_r.tolist(),
                                'right_incoming_null_label': v.tolist(),
                                'transmitted_energy_times_8G3_per_left_time': flux.tolist(),
                                'transmitted_energy_times_8G3_per_right_time': (flux/clock_rate).tolist()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--fine', action='store_true')
    args = parser.parse_args()
    reference = json.loads(IN_STATE.read_text())
    previous = json.loads((ROOT/'btz-source-and-payload/results.json').read_text())
    left = LeftRamp(reference['left_shell_V'])
    points, mode, samples, integration = (481, 32, 143, 257) if args.fine else (241, 20, 81, 129)
    time, raw, flux = compute_stress(left, previous['finite_profile'], points, mode, samples)
    integrated = lambda s: float(sum(simpson(x*np.exp(v), x=v) for x, v in zip(s, time)))
    result = {'scope': 'Classical smooth transparent two-stream Einstein–AdS3 geometry with prepared leading quantum source projection.',
              'left_emission_interval': [left.start, left.stop], 'left_energy_times_8G3': DELTA_M,
              'right_source_taper_U': [CUT_START, CUT_END], 'scalar_mesh': points, 'max_scalar_mode': mode,
              'integrated_raw_horizon_stress': integrated(raw), 'integrated_projected_horizon_stress': integrated(flux),
              'reception': describe(TwoStream(time, flux, left, 1), integration),
              'source_off_control': describe(TwoStream(time, flux, left, 0), integration),
              'negative_sign_control': describe(TwoStream(time, flux, left, -1), integration),
              'phase_log_U': [v.tolist() for v in time], 'raw_source': [s.tolist() for s in raw],
              'projected_source': [s.tolist() for s in flux]}
    with args.output.open('x') as out:
        json.dump(result, out, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
