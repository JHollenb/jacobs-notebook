"""Evolve the BTZ in-state through a left null quench, then point-split its source."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson, solve_ivp
from scipy.interpolate import CubicSpline


ROOT = Path(__file__).resolve().parent.parent
REFERENCE = ROOT / 'btz-source-and-payload'
MASSES = (1.0, 1.005, 1.02, 1.024, 1.03, 1.08, 1.454)


def right_kernel(u, q, modes, angular_count):
    """U derivative of the smooth part of each retarded angular coefficient."""
    x = (1 + np.cos(np.pi * (np.arange(angular_count) + 0.5) / angular_count)) / 2
    delta = (u / q[:, None] - 1) * x
    sinh = np.sqrt(delta * (2 + delta))
    angle = np.arcsinh(sinh)[..., None] * modes
    denom = np.sqrt(2 + delta)[..., None]
    derivative = np.divide(np.sin(angle), sinh[..., None],
                           out=np.broadcast_to(modes, angle.shape).copy().astype(float),
                           where=sinh[..., None] > 0)
    regular = -x[None, :, None] * (np.cos(angle) / (2 * denom**3) + modes * derivative / denom)
    return regular.mean(axis=1) / q[:, None]


def boundary_transfer(mass, shell_time, left_times, points, modes):
    """Adjoint of the radial exterior evolution, with the observable at z=0."""
    horizon = 1 / np.sqrt(mass)
    # At late boundary times the initial-data footprint is concentrated near y=1.
    coordinate = np.linspace(0, 1, points)
    y = 1 - (1 - coordinate)**2
    widths = np.diff(y)[:, None]
    drift = (1 - y*y)[:, None] / horizon
    potential = (modes**2 + mass / 4) * horizon / 2
    near, far = widths[:-1], widths[:-1] + widths[1:]
    first = -(1 / near + 1 / far)
    second = far / (near * widths[1:])
    third = -near / (far * widths[1:])

    def spatial_adjoint(row):
        weighted = drift * row / 2
        weighted[0] += row.sum(axis=0) / (2 * horizon)
        result = np.zeros_like(row)
        result[:-2] += first * weighted[:-2]
        result[1:-1] += second * weighted[:-2]
        result[2:] += third * weighted[:-2]
        result[-2] -= weighted[-2] / widths[-1]
        result[-1] += weighted[-2] / widths[-1]
        suffix = np.cumsum(row[::-1], axis=0)[::-1]
        panels = widths * suffix[1:] / 2
        result[1:] -= potential * panels
        result[:-1] -= potential * panels
        return result

    row = np.zeros((points, len(modes)))
    row[0] = 1
    samples = []
    max_advective_rate = float(np.max(drift[:-1] / widths))
    for start, stop in zip(np.r_[shell_time, left_times[:-1]], left_times):
        n = max(1, int(np.ceil((stop - start) * max_advective_rate / 0.8)))
        dt = (stop - start) / n
        for _ in range(n):
            k1 = spatial_adjoint(row)
            k2 = spatial_adjoint(row + dt/2*k1)
            k3 = spatial_adjoint(row + dt/2*k2)
            k4 = spatial_adjoint(row + dt*k3)
            row += dt/6 * (k1 + 2*k2 + 2*k3 + k4)
        samples.append(row.copy())
    return y * horizon, CubicSpline(left_times, np.array(samples), axis=0)


class Covariance:
    """Periodic angular harmonics of the continued BTZ in-state."""

    def __init__(self, mass, launch, left_times, points, modes, fft_points, *, radial_transfer=None):
        if radial_transfer is None:
            radial_transfer = boundary_transfer(mass, np.log(launch), left_times, points, modes)
        self.z, self.transfer = radial_transfer
        self.launch = launch
        self.fft_points = fft_points
        self.periods = 12
        self.indices = modes * self.periods
        self.coshangle = np.cosh(2 * np.pi * self.periods * np.fft.fftfreq(fft_points))

    def harmonics(self, fields):
        return np.fft.rfft(fields, axis=-1).real[..., self.indices] * (self.periods / self.fft_points)

    def initial(self, u, derivative):
        radial = self.z[:, None]
        rate = self.launch * (1 + radial)
        base = self.coshangle[None, :] + u * rate
        if derivative:
            fields = -rate / 4 * ((base + radial)**-1.5 + (base - radial)**-1.5)
        else:
            fields = ((base + radial)**-0.5 + (base - radial)**-0.5) / 2
        return self.harmonics(fields)

    def zero_jump_exact(self, u, q, derivative):
        base = self.coshangle[None, :] + u * q[:, None]
        fields = -q[:, None] * base**-1.5 / 2 if derivative else base**-0.5
        return self.harmonics(fields)

    def at_boundary(self, u, q, derivative):
        initial = self.initial(u, derivative)
        return np.einsum('jzn,zn->jn', self.transfer(np.log(q)), initial)


def stress(u, q_end, nodes, weights, cov, modes, angular_count, exact=False, *, switching=None):
    q_start, q_stop = q_end
    upper = min(u, q_stop)
    # Independent samples on the insertion coordinate with its d q / q measure.
    q = (q_start + upper + (upper - q_start) * nodes) / 2
    inside = q_start <= u <= q_stop
    if inside:
        q = np.r_[q, u]
    evolve = cov.zero_jump_exact if exact else cov.at_boundary
    derivative = evolve(u, q, True)
    if switching is not None:
        derivative *= switching(q)[:,None]
    multiplicity = np.where(modes == 0, 1, 2)
    if inside:
        edge = derivative[-1] @ multiplicity / (np.sqrt(2) * u)
        q, derivative = q[:-1], derivative[:-1]
    else:
        edge = 0
    kernel = right_kernel(u, q, modes, angular_count)
    integrand = ((kernel * derivative) @ multiplicity) / q
    return 2 * np.pi * (edge + (upper - q_start) / 2 * (weights @ integrand))


def trace_payload(times, profiles, launch, scale, limit):
    """Propagate an outgoing null payload in the same circular Vaidya projection."""
    r0 = (1 - np.exp(times[0][0]) * launch) / (1 + np.exp(times[0][0]) * launch)
    state = (r0, 1.0)
    max_radius = r0

    def receiver(v, state):
        return state[0] - 2

    def fallback(v, state):
        return state[0] - 0.1

    receiver.terminal, receiver.direction = True, 1
    fallback.terminal, fallback.direction = True, -1
    for phase, (v, s) in enumerate(zip(times, profiles)):
        drive = CubicSpline(v, scale * s)
        end = min(v[-1], limit)

        def rhs(t, state):
            r, m = state
            return ((r*r - m) / 2, 4 * np.exp(2*t) * drive(t))

        result = solve_ivp(rhs, (v[0], end), state, events=(receiver, fallback),
                           method='DOP853', rtol=2e-10, atol=3e-12, max_step=0.06)
        if not result.success:
            raise RuntimeError(result.message)
        state = result.y[:, -1]
        max_radius = max(max_radius, float(np.max(result.y[0])))
        if result.t_events[0].size:
            status = 'received'
            break
        if result.t_events[1].size:
            status = 'fell_back'
            break
        if end == limit:
            status = 'censored'
            break
    return {'outcome': status, 'terminal_v': float(result.t[-1]), 'terminal_U': float(np.exp(result.t[-1])),
            'max_sampled_radius': max_radius, 'terminal_ahead_mass': float(state[1]), 'phase': phase}


def relative_errors(observed, exact):
    whole = float(np.linalg.norm(observed - exact) / np.linalg.norm(exact))
    by_mode = np.linalg.norm(observed - exact, axis=0) / np.linalg.norm(exact, axis=0)
    return whole, by_mode[:4].tolist()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    resolution = parser.add_mutually_exclusive_group()
    resolution.add_argument('--fine', action='store_true')
    resolution.add_argument('--long', action='store_true', help='refine the grid and extend the tail')
    args = parser.parse_args()
    previous = json.loads((REFERENCE / 'results.json').read_text())
    benchmark = runpy.run_path(str(ROOT / 'btz-boundary-source/run.py'))
    prior_source = runpy.run_path(str(REFERENCE / 'run.py'))
    finite = previous['finite_profile']
    amplitude, start, stop = (finite[k] for k in ('amplitude', 'switch_on', 'switch_off'))
    launch = previous['null_shell_payload']['positive_shell_launch_V']
    q_end = (start, stop)
    if args.long:
        points, max_mode, fft_points, quadrature, u_points = 321, 40, 3072, 64, 193
    elif args.fine:
        points, max_mode, fft_points, quadrature, u_points = 201, 32, 2048, 56, 145
    else:
        points, max_mode, fft_points, quadrature, u_points = 101, 20, 1024, 36, 75
    modes = np.arange(max_mode + 1)
    angular_count = 3 * max_mode + 48
    left_times = np.linspace(np.log(start), np.log(stop), 129)
    end = np.log(100_000 if args.long else 3000)
    intervals = (np.linspace(np.log(start), np.log(stop), u_points),
                 np.linspace(np.log(stop), end, 2*u_points - 1))
    nodes, weights = leggauss(quadrature)
    cover = benchmark['source_model'](prior_source, finite, images=7)
    cases, raw = [], {}
    max_kernel_error = None
    periodic_target = None
    masses = (1.0, 1.02, 1.022, 1.024, 1.03, 1.454) if args.long else MASSES
    exact_integral = None
    for mass in masses:
        cov = Covariance(mass, launch, left_times, points, modes, fft_points)
        if mass == 1.0:
            q = np.array([0.5, 0.64, 1, 1.32, 2])
            checks = [(u, deriv) for u in (0.51, 1, 1.6, 3, 25, 200) for deriv in (False, True)]
            approx = np.concatenate([cov.at_boundary(u, q, d) for u, d in checks])
            exact = np.concatenate([cov.zero_jump_exact(u, q, d) for u, d in checks])
            covariance_errors = relative_errors(approx, exact)
            check_u = (0.51, 1, 1.8, 2.001, 3, 5, 10, 50)
            max_kernel_error = max(abs(stress(u, q_end, nodes, weights, cov, modes, angular_count, exact=True)
                                       - cover(u, 96)) for u in check_u)

        def phase_values(v, phase, exact=False):
            u = np.exp(v)
            if phase == 0:
                u = np.clip(u, start, stop)
            else:
                u = np.maximum(u, np.nextafter(stop, np.inf))
            return amplitude * np.array([stress(x, q_end, nodes, weights, cov, modes, angular_count,
                                              exact=exact) for x in u])

        values = [phase_values(v, j) for j, v in enumerate(intervals)]
        integral = [float(simpson(s * np.exp(v), x=v)) for v, s in zip(intervals, values)]
        integrated = sum(integral)
        if periodic_target is None:
            periodic_target = integrated
            if args.long:
                exact_values = [phase_values(v, j, exact=True) for j, v in enumerate(intervals)]
                exact_integral = float(sum(simpson(s * np.exp(v), x=v) for v, s in zip(intervals, exact_values)))
        case = {'mass_after_injection': mass, 'mass_jump': mass - 1,
                'integrated_stress': integrated, 'stress_integral_by_phase': integral,
                'fixed_coupling': trace_payload(intervals, values, launch, 1, end),
                'matched_integral': trace_payload(intervals, values, launch, periodic_target / integrated, end)}
        if args.long:
            fingerprint = cov.at_boundary(1.0, np.array([0.55, 1.0, 1.8]), False)
            case['zeroth_and_first_covariance_modes_at_U1'] = fingerprint[:, :2].tolist()
        cases.append(case)
        raw[str(mass)] = [s.tolist() for s in values]
        print(f'M={mass:.3f}  integrated stress {integrated:.8g}  {cases[-1]["fixed_coupling"]["outcome"]}',
              flush=True)
    result = {'scope': 'BTZ thermal in-state through a null mass quench. Linear coupling, circular Vaidya projection.',
              'left_shell_V': launch, 'stress_window_U': [start, stop], 'coupling_amplitude': amplitude,
              'max_measured_U': float(np.exp(end)), 'phase_log_U': [v.tolist() for v in intervals],
              'resolution': {'radial_points': points, 'max_angular_mode': max_mode, 'fft_points': fft_points,
                             'radial_grid': 'quadratically clustered at post-shell horizon',
                             'angle_quadrature': angular_count, 'insertion_quadrature': quadrature,
                             'source_u_points_on': u_points},
              'zero_jump_wightman_relative_error': covariance_errors,
              'max_stationary_kernel_quadrature_error': max_kernel_error,
              'cases': cases, 'stress_profiles': raw}
    if args.long:
        result['stationary_exact_integrated_stress_same_cutoff'] = exact_integral
        result['coupling_off_check'] = trace_payload(intervals, [np.zeros_like(v) for v in intervals], launch, 0, end)
    with args.output.open('x') as handle:
        json.dump(result, handle, indent=2)
        handle.write('\n')


if __name__ == '__main__':
    main()
