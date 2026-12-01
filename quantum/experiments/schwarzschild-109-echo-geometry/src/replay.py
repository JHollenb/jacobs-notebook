"""Replay the radial-clock, Frobenius, null-cone and holonomy calculations."""

import json
from collections import Counter
from fractions import Fraction
from math import factorial, gcd, isqrt, log, sqrt

from sympy import primerange, primitive_root

from golden_bridge_solver import (
    GoldenRing, ONE, evaluate, ratios, roots_109, scalar_solve, split_solve,
)
from schwarzschild_orbit import CircularOrbit


P = 109
TYPES = {-1: "nonsplit", 0: "unipotent", 1: "split"}


def reduce(value, modulus):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def chi(value, p):
    residue = pow(value % p, (p - 1) // 2, p)
    return -1 if residue == p - 1 else residue


def slopes(r):
    proper = CircularOrbit(r).acceleration_slope
    return {
        "proper": proper,
        "killing": proper * (r - 3) / r,
        "azimuth": proper * r**2 * (r - 3),
        "newtonian": -Fraction(1, r**3),
    }


def quartic_jacobi_sum(p):
    # The 109 convention in quantum_depth_bridge.py takes chi_4(11) = i.
    generator = 11 if p == P else int(primitive_root(p))
    phase_by_residue = {pow(generator, k, p): k % 4 for k in range(p - 1)}
    phases = Counter((phase_by_residue[x] + phase_by_residue[1 - x + p]) % 4
                     for x in range(2, p))
    return phases[0] - phases[2], phases[1] - phases[3]


def survey(p):
    # Even excluded residues are retained in the full projective point count.
    polynomial = [r * (r - 3) * (6 - r) % p for r in range(p)]
    trace = -sum(chi(value, p) for value in polynomial)
    rows = {r: {clock: TYPES[chi(reduce(k, p), p)] for clock, k in slopes(r).items()}
            for r in range(p) if r not in (0, 2, 3)}
    counts = {clock: dict(Counter(row[clock] for row in rows.values()))
              for clock in rows[1]}
    assert counts["proper"]["split"] - counts["proper"]["nonsplit"] == -trace - chi(-8, p)
    jacobi = None
    unit_order = None
    unit_has_new_digit = None
    if p % 4 == 1:
        jacobi = quartic_jacobi_sum(p)
        assert sum(value**2 for value in jacobi) == p
        assert trace == -2 * chi(6, p) * jacobi[0]
        unit = lift_root(lambda x: x*x - trace*x + p, lambda x: 2*x - trace,
                         trace % p, p, 2)
        unit_order = order(unit, p)
        unit_has_new_digit = pow(unit, unit_order, p*p) != 1
    else:
        assert trace == 0

    # Prograde equatorial Kerr at a/M=1/2. Include the two points at infinity
    # precisely when -1 is square. Here the variable u represents sqrt(r/M).
    kerr_polynomial = [-4*u**4 + 24*u**2 - 16*u + 3 for u in range(p)]
    kerr_trace = -sum(chi(value, p) for value in kerr_polynomial) - chi(-1, p)
    assert abs(kerr_trace) <= isqrt(4*p)
    return {
        "schwarzschild_trace": trace,
        "schwarzschild_projective_points": p + 1 - trace,
        "quartic_jacobi_sum": jacobi,
        "frobenius_residue_order": unit_order,
        "frobenius_order_grows_at_second_digit": unit_has_new_digit,
        "clock_counts": counts,
        "kerr_half_spin_azimuth_trace": kerr_trace,
        "kerr_half_spin_projective_points": p + 1 - kerr_trace,
        **({"radius_rows": rows, "proper_square_class_polynomial": polynomial,
            "kerr_quartic_character_rows": [chi(value, p) for value in kerr_polynomial]}
           if p == P else {}),
    }


def lift_root(f, derivative, residue, p, digits):
    modulus = p**digits
    root = residue
    for _ in range((digits - 1).bit_length()):
        root = (root - f(root) * pow(derivative(root), -1, modulus)) % modulus
    assert f(root) % modulus == 0
    return root


def order(unit, p):
    return next(k for k in range(1, p) if pow(unit, k, p) == 1)


def hasse_coefficient(p, level, modulus):
    """Coefficient of x^(p^level-1) in (x^3-9x)^((p^level-1)/2)."""
    k = (p**level - 1) // 4
    coefficient = 1
    # No carry in k+k in base p. Remove p-factors before inverting.
    for j in range(1, k + 1):
        numerator, denominator = k + j, j
        while numerator % p == 0:
            numerator //= p
        while denominator % p == 0:
            denominator //= p
        coefficient = coefficient * numerator * pow(denominator, -1, modulus) % modulus
    return coefficient * pow(-9, k, modulus) % modulus


def frobenius_tower(trace, jacobi):
    real, imaginary = jacobi
    rows = []
    for digits in range(1, 7):
        modulus = P**digits
        i = lift_root(lambda x: x*x + 1, lambda x: 2*x, 33, P, digits)
        unit = lift_root(lambda x: x*x - trace*x + P, lambda x: 2*x - trace,
                         trace, P, digits)
        assert unit == (real + imaginary*i) % modulus
        other = (trace - unit) % modulus
        period = order(unit, P) * P**(digits - 1)
        assert pow(unit, period, modulus) == 1
        assert all(pow(unit, period // factor, modulus) != 1
                   for factor in (2, 3, P) if period % factor == 0)
        row = {"digits": digits, "i": i, "unit_root": unit,
               "other_root": other, "unit_root_order": period}
        if digits <= 3:
            current = hasse_coefficient(P, digits, modulus)
            previous = hasse_coefficient(P, digits - 1, modulus)
            row["hasse_coefficients"] = [current, previous]
            row["hasse_ratio"] = current * pow(previous, -1, modulus) % modulus
            assert row["hasse_ratio"] == unit
        rows.append(row)

    # Independent point count in F_(p^2), using the norm to evaluate its character.
    d = next(i for i in range(2, P) if chi(i, P) < 0)

    def curve_character(a, b):
        re = a * (a*a + 3*d*b*b - 9) % P
        im = b * (3*a*a + d*b*b - 9) % P
        return chi(re*re - d*im*im, P)
    extension_count = P**2 + 1 + sum(curve_character(a, b) for a in range(P) for b in range(P))
    assert extension_count == P**2 + 1 - (trace**2 - 2*P)
    return {"levels": rows, "quadratic_field_points": extension_count,
            "first_principal_unit_digit": (pow(rows[1]["unit_root"], P - 1, P**2) - 1)//P}


def cayley(k, h):
    d = 1 - h*h*k/4
    return ((1 + h*h*k/4)/d, h/d, h*k/d)


def midpoint_power(k, step, exponent, modulus):
    diagonal, upper, _ = cayley(k, step)
    base = reduce(diagonal, modulus), reduce(upper, modulus)
    reduced_k = reduce(k, modulus)

    def multiply(x, y):
        a, b = x
        c, d = y
        return (a*c + reduced_k*b*d) % modulus, (a*d + b*c) % modulus

    result = (1, 0)
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        exponent >>= 1
        base = multiply(base, base)
    return result


def three_midpoint_clocks():
    targets = {"split": (P - 1, (2, 3)), "unipotent": (P, (P,)),
               "nonsplit": (P + 1, (2, 5, 11))}
    examples = {}
    step = Fraction(1)
    for radius in range(4, P):
        k = slopes(radius)["azimuth"]
        if reduce(4 - k, P) == 0:
            continue
        kind = TYPES[chi(reduce(k, P), P)]
        if kind in examples:
            continue
        period, factors = targets[kind]
        assert midpoint_power(k, step, period, P) == (1, 0)
        if any(midpoint_power(k, step, period // f, P) == (1, 0) for f in factors):
            continue
        first_lift = midpoint_power(k, step, period, P**2)
        if first_lift == (1, 0):
            continue
        sixth_period = period * P**5
        assert midpoint_power(k, step, sixth_period, P**6) == (1, 0)
        assert all(midpoint_power(k, step, sixth_period // f, P**6) != (1, 0)
                   for f in (*factors, P))
        examples[kind] = {"radius": radius, "azimuth_slope": str(k), "step": 1,
                          "first_period": period, "first_period_power_mod_p2": first_lift,
                          "sixth_period": sixth_period}
    assert examples.keys() == targets.keys()
    return examples


def transfer_algorithms():
    k = slopes(5)["azimuth"]
    h = Fraction(2)
    diagonal, upper, lower = cayley(k, h)
    assert diagonal**2 - upper*lower == 1
    verlet_trace = 2 + h*h*k
    rows = {}
    for p in (101, 107, P, 113, 149, 7741):
        ring = GoldenRing(p)
        golden = (1, 1)
        period = next(t for t in range(1, p + 2) if ring.power(golden, t) == ONE)
        rows[p] = {"golden_period": period,
                   "cayley": TYPES[chi(reduce(4*diagonal**2 - 4, p), p)],
                   "verlet": TYPES[chi(reduce(verlet_trace**2 - 4, p), p)]}

    # Calibrate the exact continuous step separately from the midpoint step.
    gap = 2*sqrt(5)*log((1 + sqrt(5))/2)
    orbit = CircularOrbit(5)
    proper_to_azimuth = 5*sqrt(2)
    reads = []
    for dose in (1e-4, 1e-5, 1e-6):
        row = {"dose_per_azimuth": dose, "per_step": {}}
        for steps in (1, 2):
            lower_r, error_a = orbit.native_radius("azimuth", steps*gap, [0, -dose/proper_to_azimuth])
            upper_r, error_b = orbit.native_radius("azimuth", steps*gap, [0, dose/proper_to_azimuth])
            predicted = float(upper) if steps == 1 else float(2*diagonal*upper)
            measured = (upper_r - lower_r) / (2*dose)
            row["per_step"][steps] = {"measured": measured, "forecast": predicted,
                                      "error": measured - predicted,
                                      "first_integral_residual": max(error_a, error_b)}
        reads.append(row)
    return {"midpoint_step": str(h), "midpoint_entries_diagonal_upper_lower": list(map(str, (
                diagonal, upper, lower))), "verlet_trace": str(verlet_trace),
            "prime_controls": rows, "three_clocks_at_step_one": three_midpoint_clocks(),
            "continuous_calibrated_step": gap, "native_reads": reads}


def golden_orbit_reads():
    rows = []
    state = (17, 29)
    step = Fraction(2)
    k = slopes(5)["azimuth"]
    for digits in range(1, 7):
        modulus = P**digits
        ring = GoldenRing(modulus)
        roots = roots_109(digits)
        gain = evaluate((1, 1), roots[0], modulus)
        sqrt_k = reduce(Fraction(1, 5), modulus) * (2*roots[0] - 1) % modulus
        cycle = 54 * P**(digits - 1)
        assert pow(gain, cycle, modulus) == 1
        assert all(pow(gain, cycle // d, modulus) != 1 for d in (2, 3, P) if cycle % d == 0)
        for gap in dict.fromkeys((1, 27, 54, 27*P, cycle // 2, cycle)):
            q = pow(gain, gap, modulus)
            qi = pow(q, -1, modulus)
            half = pow(2, -1, modulus)
            a, b = (q + qi)*half % modulus, (q - qi)*pow(2*sqrt_k, -1, modulus) % modulus
            assert (a, b) == midpoint_power(k, step, gap, modulus)
            r0, v0 = state
            observed = (a*r0 + b*v0) % modulus
            velocity, count = scalar_solve(b, observed - a*r0, modulus)
            stride = modulus // count
            assert (velocity - v0) % stride == 0
            expected_count = P * gcd(P**(digits - 1), gap) if gap % 27 == 0 else 1
            assert count == expected_count
            if count > 1:
                assert scalar_solve(b, observed - a*r0 + 1, modulus) is None

            # The other embedding swaps the two eigenmodes. Give the actual
            # golden kernel both embeddings of the radial observations.
            weight, = ratios(ring, (2*gap,))
            values = [ring.multiply(weight, (y, 0)) for y in (observed, r0)]
            solution, split_count = split_solve(ring, [weight], values, roots)
            plus, minus_scaled = (evaluate(x, roots[0], modulus) for x in solution)
            recovered = sqrt_k*(plus - q*minus_scaled) % modulus
            assert (recovered - velocity) % stride == 0 and split_count == count**2

            # An adjacent tick supplies the missing digit even when the long gap aliases.
            q_next = q*gain % modulus
            qi_next = pow(q_next, -1, modulus)
            a_next = (q_next + qi_next)*half % modulus
            b_next = (q_next - qi_next)*pow(2*sqrt_k, -1, modulus) % modulus
            next_read = (a_next*r0 + b_next*v0) % modulus
            next_velocity, next_count = scalar_solve(b_next, next_read - a_next*r0, modulus)
            assert (next_velocity, next_count) == (v0, 1)
            rows.append({"digits": digits, "gap": gap, "multiplier": q, "cycle": cycle,
                         "radius_reads": [r0, observed], "velocity_pivot": b,
                         "velocity_representative": velocity, "velocity_step": stride,
                         "velocity_count": count, "golden_split_solver_count": split_count,
                         "adjacent_velocity_count": next_count, "adjacent_read": next_read})
    return {"initial_radial_state": state, "levels": rows}


def light_cone(p):
    squares = Counter(x*x % p for x in range(p))
    pair = Counter()
    for a, na in squares.items():
        for b, nb in squares.items():
            pair[(a+b) % p] += na*nb
    # First nonzero projective coordinate normalized to 1, in order t,x,y,z.
    charts = [sum(pair[(1-z*z) % p] for z in range(p)), pair[p-1], squares[p-1], 0]
    expected = (p+1)**2 if chi(-1, p) == 1 else p*p + 1
    assert sum(charts) == expected
    return {"projective_charts": charts, "one_digit": expected, "two_digits": expected*p*p}


def holonomy(p):
    # A radial rectangle on the t,r section with width in p Z_p and a flat
    # Rindler rectangle whose first edge has the identical connection integral.
    near, dt = Fraction(5), Fraction(1, 2)
    rows = []
    for width in (Fraction(p, 10000), Fraction(p*p, 1_000_000)):
        far = near + width
        eta = dt*(near**-2 - far**-2)
        for digits in range(1, 5):
            modulus = p**digits
            # Norm-one, determinant-one rational encoding of rapidity. This
            # agrees with exp(eta) through quadratic order in eta.
            gain = reduce((1 + eta/2)/(1 - eta/2), modulus)
            recovered = 2*(gain - 1)*pow(gain + 1, -1, modulus) % modulus
            assert recovered == reduce(eta, modulus)
            # For p >= 107, k-v_p(k!) >= digits for k >= digits here.
            p_adic_exponential = reduce(sum(eta**k / factorial(k) for k in range(digits)), modulus)
            rows.append({"digits": digits, "width": str(width), "rapidity": str(eta),
                         "rapidity_residue": recovered, "cayley_gain": gain,
                         "p_adic_gain": p_adic_exponential, "rindler_gain": 1})
    return rows


def main():
    primes = [*map(int, primerange(7, 260)), 7741]
    surveys = {p: survey(p) for p in primes}
    primary = surveys[P]
    assert order(6, P) == 108
    report = {
        "schema": "schwarzschild-109-clock-replay-v1",
        "survey": surveys,
        "frobenius_tower": frobenius_tower(primary["schwarzschild_trace"], primary["quartic_jacobi_sum"]),
        "transfer_algorithms": transfer_algorithms(),
        "golden_orbit_reads": golden_orbit_reads(),
        "light_cone": {p: light_cone(p) for p in (101, 107, P, 113)},
        "holonomy": {p: holonomy(p) for p in (107, P, 113)},
    }
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
