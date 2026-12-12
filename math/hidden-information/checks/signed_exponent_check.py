#!/usr/bin/env python3
"""Exact checks for signed exponent separation and scalar return probes."""

from itertools import combinations, product
from math import gcd, lcm

from acquisition_distribution import lucas_matrix, mat_pow, stage_one_exponent, success_count


def lift_signs(orders, signs):
    residue, period = 0, 1
    for order, sign in zip(orders, signs):
        common = gcd(period, order)
        difference = sign - residue
        if difference % common:
            return None
        quotient = order // common
        if quotient > 1:
            multiplier = (difference // common) * pow(period // common, -1, quotient) % quotient
            residue += period * multiplier
        period *= quotient
    return residue or period


def check_separating_sets():
    for orders in combinations(range(3, 11), 3):
        for signs in product((1, -1), repeat=len(orders)):
            lifted = lift_signs(orders, signs)
            candidates = (e for e in range(1, lcm(*orders) + 1)
                          if all((e - sign) % order == 0 for order, sign in zip(orders, signs)))
            assert lifted == next(candidates, None)
            compatible = all((signs[i] - signs[j]) % gcd(orders[i], orders[j]) == 0
                             for i, j in combinations(range(len(orders)), 2))
            assert (lifted is not None) == compatible

    primes, orders = (7, 31, 127), (3, 5, 7)
    for p, order in zip(primes, orders):
        assert next(e for e in range(1, p) if pow(2, e, p) == 1) == order
    rows = ((1, 1), (1, -1), (-1, 1))
    exponents = tuple(lift_signs(orders, column) for column in zip(*rows))
    signatures = [tuple(sign == 1 for sign in row) for row in rows]
    assert exponents == (76, 64) and success_count(signatures) == 3
    for i, j in combinations(range(len(primes)), 2):
        modulus = primes[i] * primes[j]
        exponent = next(e for e, left, right in zip(exponents, rows[i], rows[j]) if left != right)
        image = pow(2, exponent, modulus)
        assert 1 < gcd(image - 2, modulus) < modulus

    connected_orders = (3, 15, 5)
    assert next(e for e in range(1, 151) if pow(2, e, 151) == 1) == 15
    assert all(lift_signs(connected_orders, (1, middle, -1)) is None for middle in (1, -1))
    assert lift_signs((3, 5), (1, -1)) == 4


def check_least_witness_and_sequence():
    for a, b in product(range(3, 13), repeat=2):
        common = gcd(a, b)
        if 2 % common == 0:
            t = (-(2 // common) * pow(a // common, -1, b // common)) % (b // common)
            witness = 1 + a * t
            assert witness == lift_signs((a, b), (1, -1)) < lcm(a, b)
        else:
            assert lift_signs((a, b), (1, -1)) is None

    image = pow(2, 4, 217)
    assert image == 16 and gcd(image - 2, 217) == 7
    assert (image + pow(image, -1, 217) - 2 - pow(2, -1, 217)) % 217 == 0
    assert stage_one_exponent(3) == 6 and gcd(pow(2, 6, 217) - 1, 217) == 7
    for bound in range(1, 13):
        exponent = stage_one_exponent(bound)
        assert (exponent % 3, exponent % 5) not in {(1, 4), (2, 1)}


def check_reciprocal_returns():
    primes = (5, 7, 11, 13, 17, 19, 23)
    for trace in (3, 4):
        matrix = lucas_matrix(trace)
        disc = trace**2 - 4
        for p, q in combinations((p for p in primes if disc % p), 2):
            # Euler's criterion supplies the two local splitting signs.
            p_sign = 1 if pow(disc, (p - 1) // 2, p) == 1 else -1
            q_sign = 1 if pow(disc, (q - 1) // 2, q) == 1 else -1
            period = next(e for e in range(1, p + 2) if mat_pow(matrix, e, p)[1] == 0)
            assert (p - p_sign) % (2 * period) == 0
            for sign, bound in product((1, -1), (1, 2, 3, 5)):
                smooth = stage_one_exponent(bound)
                tick = smooth * ((p * q - sign * p_sign * q_sign) // 2)
                residual = period // gcd(period, smooth)
                shifted = (q - sign * q_sign) // 2
                assert (mat_pow(matrix, tick, p)[1] == 0) == (shifted % residual == 0)

    golden = lucas_matrix(3)
    assert next(e for e in range(1, 8) if mat_pow(golden, e, 7)[1] == 0) == 4
    assert next(e for e in range(1, 12) if mat_pow(golden, e, 11)[1] == 0) == 5
    assert gcd(mat_pow(golden, 2, 77)[1], 77) == gcd(mat_pow(golden, 38, 77)[1], 77) == 1
    assert gcd(mat_pow(golden, 76, 77)[1], 77) == 7


if __name__ == '__main__':
    check_separating_sets()
    check_least_witness_and_sequence()
    check_reciprocal_returns()
    print('Signed CRT portfolios, least witnesses, time sequences, and reciprocal clocks verified.')
