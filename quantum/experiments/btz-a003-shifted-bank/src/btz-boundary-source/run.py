"""Point-split the boundary source on the ahead generator for specified cross data."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'btz-source-and-payload'
RING = ROOT / 'btz-finite-flux-shell' / 'run.py'


def covariance_derivative(y, gamma, images):
    """Return sum (gamma+cosh(phi+2*pi*m))^-3/2 and its y derivative."""
    total = (gamma + y)**-1.5
    derivative = -1.5 * (gamma + y)**-2.5
    if images == 0:
        return total, derivative
    s = np.sqrt((y - 1) * (y + 1))
    phi = np.arcsinh(s)
    for i in range(1, images + 1):
        offset = 2 * np.pi * i
        plus = gamma + np.cosh(phi + offset)
        minus = gamma + np.cosh(phi - offset)
        total += plus**-1.5 + minus**-1.5
        b = np.sinh(offset)
        # The signed derivative of the pair has a finite limit at s=0.
        difference = minus**-2.5 * np.expm1(-2.5 * np.log1p(2 * s * b / minus))
        quotient = np.divide(difference, s, out=-5 * b * minus**-3.5, where=s > 0)
        derivative -= 1.5 * (np.cosh(offset) * (plus**-2.5 + minus**-2.5) + y * b * quotient)
    return total, derivative


def source_model(source, settings, images=0, left_shift=0):
    """Use specified BTZ mixed covariance, with optional left clock displacement."""
    start, stop = (settings[key] for key in ('switch_on', 'switch_off'))
    c = np.exp(-left_shift)

    def stress(u, order=64):
        if u <= start:
            return 0.0
        nodes, weights, x = source['quadrature_nodes'](order)
        high = min(u, stop)
        q = ((start + high + (high - start) * nodes) / 2)[:, None]
        y = 1 + (u / q - 1) * x
        angular, slope = covariance_derivative(y, c * u * q, images)
        weight = 1 / np.sqrt(1 + y)
        derivative = x / q * weight * (slope - angular / (2 * (1 + y)))
        interior = np.pi * (high - start) / 2 * (weights @ derivative.mean(axis=1))
        edge = covariance_derivative(np.ones((1, 1)), c * u**2, images)[0][0, 0]
        moving_endpoint = np.pi / np.sqrt(2) * edge if u <= stop else 0
        return float(-c * (moving_endpoint + interior))

    return stress


def check_point_split(source, settings, images, left_shift, order):
    """Differentiate the undifferentiated pair kernel on independent point arguments."""
    start, stop = (settings[key] for key in ('switch_on', 'switch_off'))
    c = np.exp(-left_shift)
    nodes, weights, x = source['quadrature_nodes'](order)
    unit_stress = source_model(source, settings, images, left_shift)

    def pair(u, w):
        high = min(u, stop)
        q = ((start + high + (high - start) * nodes) / 2)[:, None]
        y = 1 + (u / q - 1) * x
        phi = np.arcsinh(np.sqrt((y - 1) * (y + 1)))
        angular = sum((c * w * q + np.cosh(phi + 2 * np.pi * m))**-0.5
                      for m in range(-images, images + 1))
        angular /= np.sqrt(1 + y) * q
        return 2 * np.pi * (high - start) / 2 * (weights @ angular.mean(axis=1))

    step = 1e-3
    weights_diff = np.array([1, -8, 8, -1]) / (12 * step)
    offsets = step * np.array([-2, -1, 1, 2])
    error = []
    for u in (0.7, 1.3, 1.85, 2.1, 3, 5):
        box = np.array([[pair(u + p, u + q) for q in offsets] for p in offsets])
        error.append(abs(float(weights_diff @ box @ weights_diff) - unit_stress(u, order)))
    return float(max(error))


def integrated_stress(stress, settings, order):
    start, stop, amplitude = (settings[key] for key in ('switch_on', 'switch_off', 'amplitude'))
    during = quad(lambda u: stress(u, order), start, stop, epsabs=3e-9)[0]
    tail = quad(lambda inv: stress(1 / inv, order) / inv**2, 0, 1 / stop,
                epsabs=3e-9, limit=180)[0]
    return amplitude * np.array((during, tail))


def profile(ring, stress, settings, points, order, scale):
    start, stop, amplitude = (settings[key] for key in ('switch_on', 'switch_off', 'amplitude'))
    v0, vf = np.log((start, stop))
    result = []
    for lo, hi in ((v0, vf), (vf, ring['V_LIMIT'])):
        time = np.linspace(lo, hi, points)
        u = np.exp(time)
        if lo == v0:
            u = np.clip(u, np.nextafter(start, np.inf), stop)
        else:
            u = np.maximum(u, np.nextafter(stop, np.inf))
        flux = [4 * t**2 * scale * amplitude * stress(t, order) for t in u]
        result.append((lo, hi, CubicSpline(time, flux)))
    return tuple(result)


def geometry_audit(ring, launch, incoming):
    ring_wave = runpy.run_path(str(ROOT / 'btz-ring-propagation' / 'run.py'))
    start, stop, _ = incoming[0]
    shell = ring_wave['shell_history'](ring, launch, 0.06, incoming)
    result = ring['solve'](lambda v, r: (r**2 - shell(v)[3]) / 2, start, stop, (1.0,))
    time = np.linspace(start, stop, 257)
    generator = result.sol(time)[0]
    radius = np.array([shell(v)[0] for v in time])
    return {'initial_generator_gap': float(1 - radius[0]),
            'min_generator_gap_while_coupling_on': float(min(generator - radius)),
            'generator_radius_at_switch_off': float(generator[-1]),
            'ring_radius_at_switch_off': float(radius[-1])}


def bracket_shift(source, ring, launch, settings, points, order, wraps):
    def trace(skew):
        stress = source_model(source, settings, wraps, skew)
        incoming = profile(ring, stress, settings, points, order, 1)
        return ring['trace'](launch, 1.5, 0.06, incoming, tight=True)

    low, high = 0.05, 0.14
    good, poor = trace(low), trace(high)
    if good['outcome'] != 'received' or poor['outcome'] == 'received':
        return {'sampled_limits': [low, high], 'sampled_outcomes': [good, poor]}
    for _ in range(9):
        middle = (low + high) / 2
        result = trace(middle)
        if result['outcome'] == 'received':
            low, good = middle, result
        else:
            high, poor = middle, result
    return {'transition_interval': [low, high], 'outcomes': [good, poor]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--fine', action='store_true')
    args = parser.parse_args()
    source = runpy.run_path(str(SOURCE / 'run.py'))
    ring = runpy.run_path(str(RING))
    prior = json.loads((SOURCE / 'results.json').read_text())
    settings = prior['finite_profile']
    launch = prior['null_shell_payload']['positive_shell_launch_V']
    points, order, wraps = (480, 96, 7) if args.fine else (240, 48, 5)
    zero_wrap = source_model(source, settings)
    sample = (0.51, 1, 1.8, 1.99999, 2.00001, 2.5, 5, 10, 100)
    previous_error = max(abs(zero_wrap(u, order) - source['gjw_unit_stress'](
        u, settings['switch_on'], settings['switch_off'], order)) for u in sample)
    target = float(sum(integrated_stress(zero_wrap, settings, order)))
    rows = []
    profiles = {}
    for name, images, skew in (('covering_reference', 0, 0), ('periodic_reference', wraps, 0),
                               ('left_clock_early', wraps, -0.05), ('left_clock_late', wraps, 0.05),
                               ('left_clock_later', wraps, 0.10)):
        stress = source_model(source, settings, images, skew)
        integrated = integrated_stress(stress, settings, order)
        matched_scale = target / float(sum(integrated))
        for mode, scale in (('fixed_coupling', 1), ('matched_integral', matched_scale)):
            incoming = profile(ring, stress, settings, points, order, scale)
            case = ring['trace'](launch, 1.5, 0.06, incoming, tight=True)
            rows.append({'covariance': name, 'clock_displacement': skew, 'angular_wrap_count_each_way': images,
                         'normalization': mode, 'scale': scale,
                         'integrated_stress_during': float(integrated[0] * scale),
                         'integrated_stress_tail': float(integrated[1] * scale),
                         'integrated_stress_total': float(sum(integrated) * scale), **case})
            if mode == 'fixed_coupling':
                profiles[name] = [settings['amplitude'] * stress(u, order) for u in sample]
    output = {'scope': 'Leading h on the ahead null generator, supplied conditional mixed covariance, Vaidya projection.',
              'covering_reference_max_unit_stress_error': previous_error,
              'max_unit_stress_error_vs_numerical_point_split': check_point_split(
                  source, settings, wraps, 0.10, order),
              'geometry_audit': geometry_audit(ring, launch, ring['incoming_profile'](settings, 640)),
              'stress_sample_U': sample, 'fixed_coupling_stress_samples': profiles,
              'resolution': {'source_grid_points_per_phase': points, 'quadrature_order': order, 'wraps': wraps},
              'sampled_fixed_coupling_late_clock_transition': bracket_shift(
                  source, ring, launch, settings, points, order, wraps),
              'rows': rows}
    with args.output.open('x') as handle:
        json.dump(output, handle, indent=2)
        handle.write('\n')


if __name__ == '__main__':
    main()
