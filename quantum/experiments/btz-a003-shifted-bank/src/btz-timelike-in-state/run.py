"""Prepare a pressured BTZ ring, evolve the mixed state, and replay its dust phase."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson, solve_ivp
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq


ROOT = Path(__file__).resolve().parent.parent
ETA = 1.5


class Preparation:
    """A circular shell enters from the boundary and becomes dust at r=2."""

    def __init__(self, mu, width, launch):
        self.mu, self.width = mu, width
        lapse = np.sqrt(3 + mu**2 * np.sinh(ETA)**2) - mu * np.cosh(ETA)
        self.mass = 4 - lapse*lapse
        if mu == 0:
            self.mass = 1.0
        self.jump_per_load = (self.mass - 1) / mu if mu else 2 * np.sqrt(3) * np.cosh(ETA)
        self.k = np.sqrt(self.mass)
        self.edge = 1 / self.k
        clocks = solve_ivp(lambda z, w: self.clock_rates(z), (0, self.edge), (0., 0.),
                           dense_output=True, method='DOP853', rtol=2e-12, atol=1e-14)
        if not clocks.success:
            raise RuntimeError(clocks.message)
        self.start = float(np.log(launch) - clocks.sol(0.5)[0])
        self.clocks = lambda z: self.start + clocks.sol(z)
        sample = np.linspace(0, self.edge, 4001)
        self.z_at_outer_time = PchipInterpolator(self.clocks(sample)[1], sample)

    def scaled_d(self, z):
        below_release = 2 * z <= 1
        c = np.where(below_release, 2 * np.exp(self.width * (1 - (2*z)**(1/self.width))),
                     1 / np.maximum(z, 0.25))
        mu_z = self.mu * c * z*z
        b_mid = self.jump_per_load / (2*c)
        b_inner, b_outer = b_mid + mu_z/2, b_mid - mu_z/2
        p = -np.sqrt(b_inner*b_inner - 1 + z*z)
        return b_inner - p, b_outer - p, p, c

    def clock_rates(self, z):
        inner, outer, p, _ = self.scaled_d(z)
        return np.stack((-1/(p*inner), -1/(p*outer)))

    def outgoing_label(self, z):
        return self.clocks(z)[1] + 2/self.k * np.arctanh(self.k*z)

    def check(self, ring, launch):
        _, _, _, reference_mass = ring['approach'](launch, ETA, self.mu, 0.5)
        release = self.clocks(0.5)
        d_in, d_out, p, _ = self.scaled_d(0.5)
        density_ratio = 1 - (2*np.linspace(0, 0.5, 501))**(1/self.width)
        return {'old_btz_left_time_at_boundary_injection': self.start,
                'old_btz_V_at_boundary_injection': float(np.exp(self.start)),
                'release_left_times_inner_outer': release.tolist(),
                'left_outer_horizon_crossing_time': float(self.clocks(self.edge)[1]),
                'preparation_left_exterior_mass': self.mass,
                'reference_mass_difference': float(self.mass - reference_mass),
                'reference_local_release_rapidity_difference': float(
                    np.arcsinh(-2*p / np.sqrt(4-self.mass)) - ETA),
                'release_clock_ratio_inner_to_outer': float(d_out/d_in),
                'sampled_surface_pressure_over_density_range': [float(min(density_ratio)), float(max(density_ratio))]}


def characteristic_mesh(prep, points, end, modes):
    """Build the integrated scalar potential on a triangular double-null mesh."""
    line = np.linspace(prep.start, end, points)
    step = line[1] - line[0]
    intervals = len(line) - 1
    t = (line[:-1] + line[1:]) / 2
    z_cross = np.array([brentq(lambda z: prep.outgoing_label(z)-u, 0,
                               prep.edge*(1-1e-12), xtol=8e-15) for u in line])
    pass_time = prep.clocks(z_cross)[1]

    def geometry(outgoing, incoming):
        zc = np.array([brentq(lambda z: prep.outgoing_label(z)-u, 0,
                              prep.edge*(1-1e-12), xtol=8e-15) for u in outgoing])
        cross_inner, cross_outer = prep.clocks(zc)
        times = np.minimum(incoming, prep.clocks(prep.edge)[1])
        zs = prep.z_at_outer_time(times)
        wi = prep.clocks(zs)[0]
        dc_in, dc_out, _, _ = prep.scaled_d(zs)
        clock = dc_out/dc_in
        inner_prime, outer_prime = prep.clock_rates(zc)
        ray_ratio = (inner_prime + 2/(1-zc**2)) / (outer_prime + 2/(1-prep.mass*zc**2))
        old_phase = (cross_inner + 2*np.arctanh(zc) - wi[:, None]) / 2
        old_z = np.tanh(old_phase)
        new_z = np.tanh(prep.k*(outgoing[None, :] - incoming[:, None])/2) / prep.k
        interior = incoming[:, None] < cross_outer[None, :]
        c = np.where(interior, clock[:, None] * (1-old_z**2)*ray_ratio[None, :],
                     1-prep.mass*new_z**2) / 2
        return c, np.where(interior, 1., prep.mass)

    regular_c, regular_m = geometry(t, t)
    # A diagonal cell reflects its physical half across the AdS boundary.
    diag = np.arange(intervals)
    diagonal_c, diagonal_m = geometry(t + step/6, t - step/6)
    regular_c[diag, diag] = diagonal_c[diag, diag]
    regular_m[diag, diag] = diagonal_m[diag, diag]
    bottom = np.maximum(line[:-1, None], pass_time[None, :-1])
    top = np.minimum(line[1:, None], pass_time[None, 1:])
    overlap = np.maximum(top - bottom, 0)
    shell_z = prep.z_at_outer_time(np.clip((top+bottom)/2, prep.start, prep.clocks(prep.edge)[1]))
    _, scaled_outer_d, _, c = prep.scaled_d(shell_z)
    shell_term = overlap * scaled_outer_d * prep.mu * c * shell_z / 4
    shell_term[diag, diag] *= 2
    integrated = (shell_term[..., None] - step*step * regular_c[..., None]
                  * (modes**2 + regular_m[..., None]/4) / 2)
    ratio = (1 + integrated/4) / (1 - integrated/4)
    inner_cross = prep.clocks(z_cross)[0]
    initial_z = np.tanh((inner_cross - prep.start)/2 + np.arctanh(z_cross))
    return line, initial_z, ratio, int(np.count_nonzero(overlap > 0))


def transfer_to_boundary(line, ratio, earliest):
    """Transpose of the characteristic box recurrence, including Neumann reflection."""
    points = len(line)
    first = max(1, np.searchsorted(line, earliest) - 2)
    row = np.zeros((points, ratio.shape[2], points-first))
    for j in range(points-1, 0, -1):
        if j >= first:
            row[j, :, j-first] += 1
        previous = np.zeros_like(row)
        for i in range(points-1, j, -1):
            step = row[i] * ratio[j-1, i-1, :, None]
            row[i-1] += step
            previous[i] += step
            previous[i-1] -= row[i]
        previous[j] += 2 * row[j] * ratio[j-1, j-1, :, None]
        previous[j-1] -= row[j]
        row = previous
    return CubicSpline(line[first:], row.transpose(2, 0, 1), axis=0)


def make_covariance(prep, null, points, modes, fft_points, q_end):
    start, stop = np.log(q_end)
    line, z, ratio, crossed = characteristic_mesh(prep, points, stop, modes)
    transfer = transfer_to_boundary(line, ratio, start)
    cov = null['Covariance'](prep.mass, np.exp(prep.start), line, points, modes, fft_points,
                             radial_transfer=(z, transfer))
    return cov, crossed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--fine', action='store_true')
    args = parser.parse_args()
    null = runpy.run_path(str(ROOT / 'btz-null-in-state/run.py'))
    ring = runpy.run_path(str(ROOT / 'btz-finite-flux-shell/run.py'))
    prior = json.loads((ROOT / 'btz-source-and-payload/results.json').read_text())
    launch = prior['null_shell_payload']['positive_shell_launch_V']
    source = prior['finite_profile']
    q_end = (source['switch_on'], source['switch_off'])
    amplitude = source['amplitude']
    points, max_mode, fft_points, q_points, u_points = ((481, 32, 2048, 48, 113) if args.fine
                                                       else (241, 20, 1024, 32, 65))
    modes = np.arange(max_mode + 1)
    nodes, weights = leggauss(q_points)
    v_start, v_stop = np.log(q_end)
    sections = (np.linspace(v_start, v_stop, u_points),
                np.linspace(v_stop, ring['V_LIMIT'], 2*u_points - 1))
    results, raw = [], []
    reference_total = None
    reference_drives = None
    cases = ((0., 0.2), (0.00025, 0.2), (0.0005, 0.2), (0.00075, 0.2),
             (0.001, 0.2), (0.003, 0.2), (0.06, 0.2), (0.06, 0.35))
    for mu, width in cases:
        prep = Preparation(mu, width, launch)
        cov, crossed = make_covariance(prep, null, points, modes, fft_points, q_end)
        metrics = prep.check(ring, launch)
        checks = np.array([0.55, 1, 1.8])
        if mu == 0:
            test = [cov.at_boundary(u, checks, d) for u in (0.6, 1., 1.6, 5.) for d in (0, 1)]
            exact = [cov.zero_jump_exact(u, checks, d) for u in (0.6, 1., 1.6, 5.) for d in (0, 1)]
            metrics['zero_load_wightman_error'] = null['relative_errors'](np.concatenate(test), np.concatenate(exact))
        stresses = []
        for j, section in enumerate(sections):
            observed = np.exp(section)
            observed = (np.clip(observed, *q_end) if j == 0
                        else np.maximum(observed, np.nextafter(q_end[1], np.inf)))
            stresses.append(amplitude * np.array([null['stress'](u, q_end, nodes, weights, cov, modes,
                                                                 3*max_mode+48) for u in observed]))
        components = [float(simpson(s*np.exp(v), x=v)) for v, s in zip(sections, stresses)]
        integrated = sum(components)
        drives = [(v[0], v[-1], CubicSpline(v, 4*np.exp(2*v)*s)) for v, s in zip(sections, stresses)]
        if reference_total is None:
            reference_total = integrated
            reference_drives = drives
        native = ring['trace'](launch, ETA, mu, drives, tight=True)
        matched = ring['trace'](launch, ETA, mu, drives, scale=reference_total/integrated, tight=True)
        results.append({'rest_load_4Gm': mu, 'pressure_ramp_log_radius_width': width,
                        'shell_intersected_cells': crossed, 'preparation': metrics,
                        'integrated_stress': integrated, 'stress_integral_by_phase': components,
                        'fixed_coupling': native,
                        'reference_stress_replay': ring['trace'](launch, ETA, mu, reference_drives, tight=True),
                        'matched_integral': matched, 'matched_flux_scale': reference_total/integrated,
                        'zeroth_and_first_mixed_modes_at_U1': cov.at_boundary(1, checks, False)[:, :2].tolist()})
        raw.append([s.tolist() for s in stresses])
        print(f'load={mu:.5f} width={width:.2f}  integral={integrated:.9g}  {native["outcome"]}', flush=True)
    result = {'scope': 'Specified timelike ring injection, first-order probe scalar, circular null stress projection.',
              'launch_old_BTZ_V': launch, 'launch_rapidity': ETA, 'coupling_amplitude': amplitude,
              'resolution': {'characteristic_points': points, 'angular_modes_max': max_mode,
                             'angular_fft_points': fft_points, 'insertion_quadrature_points': q_points,
                             'source_u_points_on': u_points},
              'phases_log_U': [v.tolist() for v in sections], 'rows': results, 'stress_profiles': raw}
    with args.output.open('x') as handle:
        json.dump(result, handle, indent=2)
        handle.write('\n')


if __name__ == '__main__':
    main()
