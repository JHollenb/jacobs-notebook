"""Track both mass aspects of a finite-energy payload through projected quantum flux."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline


ROOT = Path(__file__).resolve().parent.parent
IN_STATE = ROOT/'btz-null-in-state/long.json'
INWARD_RADIUS = 0.1


class MassHistory:
    """Right-side Vaidya mass sourced by the prepared horizon stress."""

    def __init__(self, times, stress, scale):
        self.edges = [times[0][0], times[0][-1], times[1][-1]]
        self.phases = []
        base = 1.
        for time, s in zip(times, stress):
            rate = CubicSpline(time, scale*4*np.exp(2*time)*s)
            integral = rate.antiderivative()
            offset = base-integral(time[0])
            base = float(integral(time[-1])+offset)
            self.phases.append((integral, offset, rate))

    def __call__(self, v):
        integral, offset, _ = self.phases[int(v>self.edges[1])]
        return float(integral(v)+offset)

    def rate(self, v):
        return float(self.phases[int(v>self.edges[1])][2](v))


def initial_state(start, launch, mass_jump):
    x = np.exp(start)*launch
    z = (1+x)/(1-x)
    return z, mass_jump/(z*z-1), 0., 0.


def record(status, end, z, h, mass, mass_jump):
    f_a = 1-mass*z*z
    result = {'outcome': status, 'terminal_v_right': float(end), 'terminal_U': float(np.exp(end)),
              'terminal_compact_radius': float(z), 'right_ahead_mass_aspect': mass,
              'right_behind_mass_aspect': float(mass-h*f_a)}
    if status == 'boundary_received':
        result.update({'incoming_energy_times_8G3': mass_jump, 'received_energy_times_8G3': float(h),
                       'received_to_injected_energy_ratio': float(h/mass_jump) if mass_jump else None})
    return result


def evolved(history, launch, mass_jump, rtol):
    state = initial_state(history.edges[0], launch, mass_jump)

    def rhs(v, y):
        z, h, _, _ = y
        mass = history(v)
        return ((mass*z*z-1)/2, -mass*z*h, 1/(1+h*z*z), -h*z*z*history.rate(v))

    def received(v, y):
        return y[0]

    def inward(v, y):
        return y[0]-1/INWARD_RADIUS

    def turn(v, y):
        return 1-history(v)*y[0]**2

    received.terminal, received.direction = True, -1
    inward.terminal, inward.direction = True, 1
    turn.direction = 1
    paths, turns = [], []
    phase_exchange = []
    status = 'time_window_censored'
    for lo, hi in zip(history.edges[:-1], history.edges[1:]):
        sol = solve_ivp(rhs, (lo, hi), state, events=(received, inward, turn),
                        method='DOP853', rtol=rtol, atol=rtol/200, max_step=0.035, dense_output=True)
        if not sol.success:
            raise RuntimeError(sol.message)
        paths.append(sol)
        phase_exchange.append(float(sol.y[3, -1]-state[3]))
        state = sol.y[:, -1]
        for v, branch in zip(sol.t_events[2], sol.y_events[2]):
            z, h, _, _ = branch
            ma = history(v)
            turns.append({'right_v': float(v), 'r': float(1/z),
                          'mass_gap_on_outward_transition': float(-h*(1-ma*z*z)),
                          'regular_mass_factor_ratio_at_transition': float(1+h*z*z)})
        if sol.status:
            status = 'boundary_received' if sol.t_events[0].size else 'inward_diagnostic_crossing'
            break
    final = paths[-1].t[-1]
    z, h, w, exchange = state
    ma = history(final)
    result = record(status, final, z, h, ma, mass_jump)
    track = np.concatenate([np.linspace(sol.t[0], sol.t[-1], 150) for sol in paths])
    zs, hs, ws, _ = np.concatenate([sol.sol(np.linspace(sol.t[0], sol.t[-1], 150)) for sol in paths], axis=1)
    ahead = np.array([history(v) for v in track])
    behind = ahead-hs*(1-ahead*zs*zs)
    result.update({'outward_turns': turns, 'minimum_ahead_mass_sampled': float(min(ahead)),
                   'minimum_behind_mass_sampled': float(min(behind)),
                   'relative_ingoing_time_at_endpoint': float(w), 'minimum_w_prime': float(min(1/(1+hs*zs*zs))),
                   'oriented_mass_exchange_by_phase': phase_exchange,
                   'mass_accounting_residual': float(exchange-(h*(1-ma*z*z)+mass_jump)),
                   'path': {'v_right': track.tolist(), 'z': zs.tolist(), 'ahead_mass': ahead.tolist(),
                            'behind_mass': behind.tolist(), 'inner_time_shifted': ws.tolist(), 'shell_energy_H': hs.tolist()}})
    return result


def discrete_junctions(history, launch, mass_jump, points):
    """Approximate the incident flux by discrete DTR crossings and exact BTZ flight."""
    z, h, _, _ = initial_state(history.edges[0], launch, mass_jump)
    prior_mass = 1.
    max_junction = 0.
    max_static_mass_error = 0.
    for lo, hi in zip(history.edges[:-1], history.edges[1:]):
        times = np.linspace(lo, hi, points+1)
        for left, right in zip(times[:-1], times[1:]):
            mass = history((left+right)/2)
            compact_before, compact_after = 1-prior_mass*z*z, 1-mass*z*z
            behind_before = prior_mass-h*compact_before
            behind_after = mass-h*compact_after
            f_b_before, f_b_after = 1-behind_before*z*z, 1-behind_after*z*z
            max_junction = max(max_junction, abs(compact_before*f_b_after-compact_after*f_b_before))
            k = np.sqrt(mass)
            y = k*z
            duration = right-left
            status = 'time_window_censored'
            if y < 1:
                t = 2*np.arctanh(y)/k
                if t <= duration:
                    status, duration = 'boundary_received', t
            elif y > 1:
                bound = k/INWARD_RADIUS
                t = 2*np.arctanh((bound-y)/(bound*y-1))/k
                if t <= duration:
                    status, duration = 'inward_diagnostic_crossing', t
            p = np.tanh(k*duration/2)
            next_z = (y-p)/((1-y*p)*k)
            next_h = h*(1-y*p)**2/(1-p*p)
            max_static_mass_error = max(max_static_mass_error,
                                        abs(behind_after-(mass-next_h*(1-mass*next_z*next_z))))
            z, h, prior_mass = next_z, next_h, mass
            if status != 'time_window_censored':
                result = record(status, left+duration, z, h, mass, mass_jump)
                result.update({'max_DTR_crossing_residual': max_junction,
                               'max_stationary_flight_behind_mass_error': max_static_mass_error,
                               'incident_steps_per_phase': points})
                return result
    return {'outcome': 'time_window_censored', 'incident_steps_per_phase': points,
            'max_DTR_crossing_residual': max_junction,
            'max_stationary_flight_behind_mass_error': max_static_mass_error}


def neighbor_check(history, launch, arrival):
    step = 2e-5
    earlier = [evolved(history, launch*np.exp(-j*step), 0., 3e-13) for j in (1, 2)]
    if any(item['outcome'] != 'boundary_received' for item in earlier):
        raise RuntimeError('Earlier neighbor failed to reach a corresponding boundary endpoint.')
    a, b = [item['terminal_v_right'] for item in earlier]
    slope = (3*arrival-4*a+b)/(2*step)
    return {'left_clock_step': step, 'right_time_derivative_per_left_time': float(slope),
            'received_energy_ratio_from_timing': float(1/slope)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    original = json.loads(IN_STATE.read_text())
    times = [np.array(v) for v in original['phase_log_U']]
    launch = original['left_shell_V']
    rows = []
    for row in original['cases']:
        mass = row['mass_after_injection']
        jump = row['mass_jump']
        stress = [np.array(s) for s in original['stress_profiles'][str(mass)]]
        history = MassHistory(times, stress, 1.)
        integrated = evolved(history, launch, jump, 3e-11)
        refined = evolved(history, launch, jump, 3e-13)
        checks = {str(points): discrete_junctions(history, launch, jump, points) for points in (2000, 8000)}
        case = {'left_mass_increase': jump, 'coupling_induced_integrated_null_stress': row['integrated_stress'],
                'continuous_forward': integrated, 'continuous_tight': refined, 'discrete_DTR': checks}
        if jump and refined['outcome'] == 'boundary_received':
            case['leading_neighbor_clock_check'] = neighbor_check(history, launch, refined['terminal_v_right'])
        rows.append(case)
    example = next(row for row in original['cases'] if np.isclose(row['mass_jump'], 0.022))
    sample = example['mass_jump']
    s = [np.array(p) for p in original['stress_profiles'][str(example['mass_after_injection'])]]
    controls = {str(value): evolved(MassHistory(times, s, value), launch, sample, 3e-13) for value in (0., -1.)}
    analytic_inward_u = (1-INWARD_RADIUS)/((1+INWARD_RADIUS)*launch)
    output = {'scope': 'Finite positive-energy null payload. Prepared leading quantum source projected into circular null dust.',
              'initial_BTZ_mass_parameter': 1., 'left_payload_launch_V': launch,
              'source_end_U': original['max_measured_U'], 'cases': rows, 'finite_energy_source_controls': controls,
              'source_off_BTZ_inward_U': analytic_inward_u,
              'source_off_inward_U_error': abs(controls['0.0']['terminal_U']-analytic_inward_u)}
    with args.output.open('x') as dest:
        json.dump(output, dest, indent=2)
        dest.write('\n')


if __name__ == '__main__':
    main()
