#!/usr/bin/env python3
"""Replay finite positivity margins, heat counterexamples, and local trace sums."""

import json
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction

from sympy import Poly, prod, symbols


def check_interpolation_margins():
    with localcontext() as ctx:
        ctx.prec = 50
        height = Decimal(3 * 10**12)
        half_height = height / 2
        degree = Decimal(100_000)
        pi_upper = Decimal(22) / 7
        eta = Decimal(2) / 15
        assert 20 * degree**2 / half_height == eta
        assert half_height / (degree - 1) - half_height / degree > 20
        interval_gain = 20 * (half_height / degree / (2 * pi_upper)).ln() / (2 * pi_upper)
        log_height = (half_height + 20).ln()
        endpoint_error = Decimal("0.10076") * log_height
        endpoint_error += Decimal("0.24460") * log_height.ln() + Decimal("8.08344")
        assert interval_gain > 46 and 2 * endpoint_error < 24

        denominator_loss = 2 * eta / (1 - eta) + 2 * eta / (1 - 2 * eta / 3)
        basis_bound = 2 * (pi_upper**2 / 24 + denominator_loss * (1 + degree.ln())).exp()
        derivative_factor = (pi_upper**2 / 6) / ((1 - eta)**2 - Decimal(1) / 4)
        assert basis_bound < 10_000 and derivative_factor < 4
        assert 4 * (1 - eta)**2 >= 3
        tail_sum = 2 * (height.ln() + 1) / height
        relative_loss = 10**8 * tail_sum * (Decimal(3) / 2)**2 * pi_upper**2 / 18
        assert relative_loss < Decimal("0.003")
        return str(relative_loss.quantize(Decimal("0.00000001"), rounding=ROUND_CEILING))


def check_heat_seeds():
    x, z = symbols("x z")
    for size in range(1, 9):
        seed = Poly((1 - z) ** 2 * prod(1 - z / j for j in range(2, size + 1)), z)
        rate = -2 * seed.diff() - 4 * Poly(z, z) * seed.diff().diff()
        # Compute the Taylor coefficients of -d/dz(rate / seed) by exact division.
        ratio = []
        for order in range(2 * size + 3):
            previous = sum(Fraction(seed.nth(j)) * ratio[order - j] for j in range(1, order + 1))
            ratio.append(Fraction(rate.nth(order)) - previous)
        moments = [Fraction(1) + sum(Fraction(1, j ** (n + 1)) for j in range(1, size + 1))
                   for n in range(2 * size + 3)]
        rates = [-(n + 1) * ratio[n + 1] for n in range(2 * size + 2)]
        for n, measured in enumerate(rates):
            convolution = sum(moments[j] * moments[n - j] for j in range(n + 1))
            assert measured == 4 * (n + 1) * convolution - 2 * (n + 1) * (2 * n + 3) * moments[n + 1]
        vanishing_polynomial = Poly(prod(x - Fraction(1, j) for j in range(1, size + 1)), x)
        for shift in (0, 1):
            test = Poly(x**shift, x) * vanishing_polynomial**2
            assert sum(Fraction(test.nth(n)) * moments[n] for n in range(test.degree() + 1)) == 0
            assert sum(Fraction(test.nth(n)) * rates[n] for n in range(test.degree() + 1)) == Fraction(16, size**2)


def check_local_trace_sums():
    cases = [(p, depth) for p in (5, 13) for depth in (2, 3, 4)]
    cases += [(109, 2), (109, 3)]
    for prime, depth in cases:
        modulus = prime**depth
        differences = [0] * modulus
        for unit in range(1, modulus):
            if unit % prime:
                phase = (unit + pow(unit, -1, modulus)) % modulus
                differences[phase] += 1
        weight = prime ** (depth // 2)
        for sign in (1, -1):
            if depth % 2:
                for b in range(prime):
                    phase = (2 * sign + sign * (modulus // prime) * b**2) % modulus
                    differences[phase] -= weight
            else:
                differences[2 * sign % modulus] -= weight
        # Divisibility by Phi_{p^r}(z) = sum_j z^(j*p^(r-1)) is exact.
        stride = modulus // prime
        assert all(coefficient == differences[phase % stride]
                   for phase, coefficient in enumerate(differences))
    return cases


if __name__ == "__main__":
    loss = check_interpolation_margins()
    check_heat_seeds()
    cases = check_local_trace_sums()
    print(json.dumps({
        "mechanics_status": "pass",
        "relative_negative_tail_bound": loss,
        "checked_heat_seed_sizes": list(range(1, 9)),
        "checked_trace_sum_prime_and_depth": cases,
    }, indent=2))
