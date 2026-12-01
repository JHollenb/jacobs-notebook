"""Trace spectator rays and test clocks from old left BTZ to the right receiver."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, RectBivariateSpline


ROOT = Path(__file__).resolve().parent.parent
LIGHT_LABELS = (4e-5, 8e-5, 12e-5, 16e-5, 20e-5, 35e-5)
CLOCK_LAUNCH = 6e-5
RAPIDITIES = (1.5, 3.0, 5.0, 6.0)


class OpticalMetric:
    """Areal radius gauge in z=1/r, including a regular conformal boundary."""

    def __init__(self, directory, scale=1.):
        self.summary = json.loads((directory/'summary.json').read_text())
        self.index = self.summary['resolution']['exterior_radii']-1
        self.scale = scale
        self.phase = []
        self.times = []
        self.diagnostics = []
        floor = 0.
        with np.load(directory/'fields.npz') as archive:
            for i in range(2):
                v, z = archive[f'v_{i}'], archive[f'z_{i}']
                self.times.append(v)
                beta = scale*archive[f'beta_{i}']
                radial_mass = scale*archive[f'mass_offset_{i}']
                antiderivative = CubicSpline(v, scale*archive[f'horizon_mass_v_{i}']).antiderivative()
                mass_shift = floor+antiderivative(v)-antiderivative(v[0])
                floor = mass_shift[-1]
                interior_span = z[:, -1]-1
                exterior = z[0, :self.index+1]
                interior = (z[0, self.index:]-1)/interior_span[0]
                full_f = self.compact_exterior(exterior, scale*archive[f'bilinears_{i}'][:, :self.index+1],
                                               mass_shift)
                inner_f = 1-z[:, self.index:]**2*(1+mass_shift[:, None]+radial_mass[:, self.index:])
                outer_lapse = RectBivariateSpline(v, exterior, beta[:, :self.index+1])
                outer_f = RectBivariateSpline(v, exterior, full_f)
                self.phase.append((CubicSpline(v, interior_span), outer_f, outer_lapse,
                                   RectBivariateSpline(v, interior, inner_f),
                                   RectBivariateSpline(v, interior, beta[:, self.index:])))
                valid = exterior >= 0.25
                old_f = 1-exterior[valid]**2*(1+mass_shift[:, None]+radial_mass[:, :self.index+1][:, valid])
                phi_boundary = scale*archive[f'bilinears_{i}'][:, 0, 4]
                self.diagnostics.append({'max_compact_radial_constraint_difference_for_z_ge_0p25': float(
                    np.max(np.abs(old_f-full_f[:, valid]))), 'max_boundary_gradient_error': float(np.max(np.abs(
                        outer_f.ev(v, 0, dy=1)+outer_lapse.ev(v, 0, dy=1)-phi_boundary/2)))})

    @staticmethod
    def compact_exterior(z, data, mass_shift):
        _, _, zz, angular, phi = np.moveaxis(data, -1, 0)
        y = (1-z*z)*zz + z*z*angular - 0.75*phi
        # The z term of y cancels at the conformal boundary. Integrate y(0) analytically.
        regular = np.empty_like(y)
        regular[:, 1:] = (y[:, 1:]-y[:, :1])/z[1:]**2
        regular[:, 0] = CubicSpline(z, y, axis=1).derivative(2)(0)/2
        primitive = CubicSpline(z, regular, axis=1).antiderivative()
        change = z*z*mass_shift[:, None] + 2*y[:, :1]*(z-z*z) - 2*z*z*(primitive(z)-primitive(1)[:, None])
        return 1-z*z-change

    def at(self, v, z):
        phase = int(v > self.times[0][-1])
        width, ext_f, ext_b, int_f, int_b = self.phase[phase]
        if z <= 1:
            x, div, f, beta = max(z, 0.), 1., ext_f, ext_b
        else:
            div = float(width(v))
            x, f, beta = (z-1)/div, int_f, int_b
            if x > 1.002:
                raise RuntimeError(f'Optical ray left prepared domain at v={v}, z={z}')
        return f.ev(v, x).item(), beta.ev(v, x).item(), f.ev(v, x, dy=1).item()/div, beta.ev(v, x, dy=1).item()/div


def event_at(z, direction, terminal=False):
    def event(v, ray):
        return ray[0]-z

    event.direction = direction
    event.terminal = terminal
    return event


def integrate(metric, initial, rhs, events, end):
    start, cutoff = metric.times[0][[0, -1]]
    paths = []
    for lo, hi in ((start, cutoff), (cutoff, end)):
        result = solve_ivp(rhs, (lo, hi), initial, method='DOP853', events=events, dense_output=True,
                           max_step=0.08, atol=2e-13, rtol=2e-10)
        if not result.success:
            raise RuntimeError(result.message)
        paths.append(result)
        initial = result.y[:, -1]
        if result.status == 1:
            break
    return paths


def crossings(paths, index):
    return [(float(t), y) for result in paths for t, y in zip(result.t_events[index], result.y_events[index])]


def diagnostic_path(paths):
    time = np.concatenate([np.linspace(p.t[0], p.t[-1], 121) for p in paths])
    z = np.concatenate([p.sol(np.linspace(p.t[0], p.t[-1], 121))[0] for p in paths])
    return {'v_right': time.tolist(), 'z': z.tolist(),
            'maximum_old_V_along_sampled_right_leg': float(max((z-1)/((z+1)*np.exp(time))))}


def light(metric, label, end, angle):
    initial_u = np.exp(metric.times[0][0])
    z0 = (1+initial_u*label)/(1-initial_u*label)
    log_derivative = np.log(2*initial_u/(1-initial_u*label)**2)

    def rhs(v, ray):
        f, beta, f_z, beta_z = metric.at(v, ray[0])
        factor = -np.exp(beta)/2
        return factor*f, factor*(f_z+f*beta_z)

    events = (event_at(0., -1, True), event_at(1.1, 1, True), event_at(1., -1), event_at(0.5, -1),
              event_at(0.025, -1), event_at(0.0125, -1))
    paths = integrate(metric, (z0, log_derivative), rhs, events, end)
    arrived = crossings(paths, 0)
    inward = crossings(paths, 1)
    record = {'launch_old_V': label, 'left_boundary_time': float(np.log(label)),
              'left_pre_switch_boundary_U': -1/label,
              'angle_on_both_boundaries': angle, 'outcome': 'boundary_received' if arrived else (
                  'inward_diagnostic_crossing' if inward else 'time_window_censored'),
              'source_scale': metric.scale, 'last_right_time': float(paths[-1].t[-1]),
              'path': diagnostic_path(paths),
              'right_old_horizon_crossing_time': next((row[0] for row in crossings(paths, 2)), None),
              'right_r2_arrival_clock_label': next((row[0] for row in crossings(paths, 3)), None)}
    if arrived:
        time, y = arrived[0]
        record.update({'right_boundary_arrival_time': time,
                       'right_boundary_arrival_U': float(np.exp(time)),
                       'common_boundary_clock_elapsed': float(time-np.log(label)),
                       'arrival_time_derivative_per_left_send_time': float(2*label*np.exp(y[1])),
                       'linear_cap_arrival_time_differences': {
                           str(z): float(crossings(paths, i)[0][0]+2*z-time)
                           for i, z in ((4, 0.025), (5, 0.0125))}})
    return record


def clock(metric, ring, label, eta, end):
    u0 = np.exp(metric.times[0][0])
    radius, proper_gap, elapsed, _ = ring['approach'](label, eta, 0., u0)
    v_in = (1-radius)/(u0*(1+radius))

    def rhs(v, ray):
        z, d, _ = ray
        f, beta, f_z, beta_z = metric.at(v, z)
        factor = np.exp(beta)/2
        return (-factor*(f-z*z*d*d), d*factor*(2*f/z-f_z-(f+z*z*d*d)*beta_z), 2*factor*d)

    paths = integrate(metric, (1/radius, proper_gap, elapsed), rhs,
                      (event_at(0.5, -1, True), event_at(1.1, 1, True)), end)
    result = crossings(paths, 0)
    last = paths[-1]
    return {'launch_old_V': label, 'local_launch_speed_over_c': float(np.tanh(eta)), 'launch_rapidity': eta,
            'left_station_launch_ingoing_clock_label': float(np.log(label)),
            'old_V_at_right_switch_on': float(v_in), 'onboard_time_before_right_switch_on': float(elapsed),
            'outcome': 'station_received' if result else ('inward_diagnostic_crossing' if crossings(paths, 1)
                                                         else 'time_window_censored'),
            'right_station_arrival_ingoing_clock_label': float(last.t[-1]) if result else None,
            'onboard_elapsed_proper_time': float(last.y[2, -1]), 'path': diagnostic_path(paths)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('metric', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    metric = OpticalMetric(args.metric)
    end = metric.times[-1][-1]
    ring = runpy.run_path(str(ROOT/'btz-finite-flux-shell/run.py'))
    signals = [light(metric, label, end, 0.6) for label in LIGHT_LABELS]
    center, step = LIGHT_LABELS[2], 1e-7
    neighboring = [light(metric, label, end, 0.6) for label in (center-step, center+step)]
    time_difference = (neighboring[1]['right_boundary_arrival_time']-neighboring[0]['right_boundary_arrival_time'])
    finite_diff = time_difference/(np.log(center+step)-np.log(center-step))
    controls = [light(OpticalMetric(args.metric, scale), center, end, 0.6) for scale in (0., -1.)]
    clocks = [clock(metric, ring, CLOCK_LAUNCH, eta, end) for eta in RAPIDITIES]
    output = {'scope': 'Radial test signals and clocks on the complete covered path of the leading reconstructed metric.',
              'source': metric.summary.get('switch_profile', 'Original rectangular switch'),
              'right_metric_old_V_cap': metric.summary['source_free_right_domain_old_V_upper'],
              'right_metric_max_U': float(np.exp(end)), 'compact_metric_checks': metric.diagnostics,
              'light_signals': signals, 'source_controls': controls, 'station_clocks': clocks,
              'arrival_derivative_check': {'finite_difference': float(finite_diff),
                  'variational': signals[2]['arrival_time_derivative_per_left_send_time'],
                  'left_launch_V': center}}
    with args.output.open('x') as dest:
        json.dump(output, dest, indent=2)
        dest.write('\n')


if __name__ == '__main__':
    main()
