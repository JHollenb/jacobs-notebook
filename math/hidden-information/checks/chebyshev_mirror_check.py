#!/usr/bin/env python3
"""Exact, standard-library checks for the Chebyshev-mirror companion note."""

import argparse
import json
from itertools import combinations, product
from math import gcd
from pathlib import Path
from random import Random


WHEEL_MODULUS = 647460
WHEEL_WEIGHTS = (1, 109, 11880, 647351, 623699, 0, 23761, 109, 635580, 647351, 647459, 0)


def weights(base, count):
    result = []
    previous, current = 0, 1
    for _ in range(count):
        result.append(current)
        previous, current = current, base * current - previous
    return result


def value(digits, base):
    return sum(digit * weight for digit, weight in zip(digits, weights(base, len(digits))))


def greedy(number, base):
    previous, current = 0, 1
    places = []
    while current <= number:
        places.append(current)
        previous, current = current, base * current - previous
    digits = []
    for weight in reversed(places):
        digit, number = divmod(number, weight)
        digits.append(digit)
    return tuple(reversed(digits))


def legal(digits, base):
    marked = False
    for digit in reversed(digits):
        if digit == base - 1:
            if marked:
                return False
            marked = True
        elif digit != base - 2:
            marked = False
    return True


def add_mod(left, right):
    result = left + right
    return result - WHEEL_MODULUS if result >= WHEEL_MODULUS else result


def wheel_residue(digits):
    """Read packed base-109 lanes without quotient or remainder operations."""
    residue = 0
    lane = 0
    for digit in digits:
        term = WHEEL_WEIGHTS[lane]
        if term:
            while digit:
                if digit & 1:
                    residue = add_mod(residue, term)
                digit >>= 1
                term = add_mod(term, term)
        lane += 1
        if lane == len(WHEEL_WEIGHTS):
            lane = 0
    return residue


def carry(digits, base, high_first, include_blocks):
    coefficients = list(digits)
    coefficients.extend([0] * (len(greedy(value(digits, base), base)) + 1 - len(coefficients)))
    place_order = tuple(range(len(coefficients) - 1))
    if high_first:
        place_order = place_order[::-1]

    while True:
        for high in place_order:
            if coefficients[high] >= base:
                coefficients[high] -= base
                coefficients[high + 1] += 1
                if high:
                    coefficients[high - 1] += 1
                break
            if include_blocks and coefficients[high] == base - 1:
                low = high - 1
                while low >= 0 and coefficients[low] == base - 2:
                    low -= 1
                if low >= 0 and coefficients[low] == base - 1:
                    coefficients[low : high + 1] = [0] * (high - low + 1)
                    coefficients[high + 1] += 1
                    if low:
                        coefficients[low - 1] += 1
                    break
        else:
            while coefficients and coefficients[-1] == 0:
                coefficients.pop()
            return tuple(coefficients)


def check_digits_and_carries():
    rng = Random(109)
    for base, width in [(2, 8), (3, 6), (4, 5), (6, 4), (109, 2)]:
        legal_values = sorted(value(digits, base) for digits in product(range(base), repeat=width) if legal(digits, base))
        assert legal_values == list(range(weights(base, width + 1)[-1]))
        for number in legal_values:
            digits = greedy(number, base)
            assert len(digits) <= width and legal(digits, base) and value(digits, base) == number
            shifted = [0] * (len(digits) + 1)
            for lane, digit in enumerate(digits):
                shifted[lane + 1] += digit
                if lane:
                    shifted[lane - 1] += digit
            assert value(shifted, base) == base * number

        blocked = (base - 1, base - 1)
        assert carry(blocked, base, False, False) == blocked
        assert carry(blocked, base, True, True) == (0, 0, 1)
        for _ in range(50):
            digits = tuple(rng.randrange(3 * base) for _ in range(5))
            stable = carry(digits, base, False, False)
            assert value(stable, base) == value(digits, base)
            assert stable == carry(digits, base, True, False)
            expected = greedy(value(digits, base), base)
            assert carry(digits, base, False, True) == carry(digits, base, True, True) == expected


def check_products_and_wheel():
    for base in [2, 3, 4, 6, 109]:
        row = weights(base, 73)
        trace, next_trace = 2, base
        for lane, weight in enumerate(row[:-1]):
            previous_weight = row[lane - 1] if lane else 0
            assert weight**2 - previous_weight * row[lane + 1] == 1
            assert trace**2 - (base**2 - 4) * previous_weight**2 == 4
            trace, next_trace = next_trace, base * next_trace - trace
            if lane % 3 == 2:
                assert weight % (base**2 - 1) == 0
            if lane % 2:
                assert weight % base == 0
        for a, b in product(range(30), repeat=2):
            assert row[a] * row[b] == sum(row[a + b - 2 * k] for k in range(min(a, b) + 1))
    assert 109**2 - 4 == 3 * 37 * 107
    assert tuple(weight % WHEEL_MODULUS for weight in weights(109, 72)) == WHEEL_WEIGHTS * 6

    digits = greedy(837289, 109)
    assert digits == (21, 52, 70) and wheel_residue(digits) == 189829
    assert tuple(value(digits, 109) % modulus for modulus in (108, 109, 110)) == (73, 60, 79)
    rng = Random(647460)
    for _ in range(1000):
        digits = tuple(rng.randrange(109) for _ in range(rng.randrange(1, 73)))
        assert wheel_residue(digits) == value(digits, 109) % WHEEL_MODULUS


def check_triangle():
    fixed_units = ((5, 2), (7, 3), (13, 5))
    for exponent in range(1, 25):
        signs = []
        for prime, unit in fixed_units:
            inverse = pow(unit, -1, prime)
            assert unit != inverse
            image = pow(unit, exponent, prime)
            signs.append(1 if image == unit else -1 if image == inverse else 0)
        assert sum(left * right == -1 for left, right in combinations(signs, 2)) <= 2

    unit, exponent = 87, 5
    for p, q in combinations((5, 7, 11), 2):
        modulus = p * q
        image = pow(unit, exponent, modulus)
        inverse = pow(unit, -1, modulus)
        assert (image + pow(image, -1, modulus) - unit - inverse) % modulus == 0
        divisors = (gcd(image - unit, modulus), gcd(image - inverse, modulus))
        assert any(1 < divisor < modulus for divisor in divisors)
        if 11 in (p, q):
            assert image in (unit % modulus, inverse)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write a JSON mechanics receipt")
    args = parser.parse_args()

    check_digits_and_carries()
    check_products_and_wheel()
    check_triangle()
    receipt = {
        "schema": "chebyshev-mirror-v1",
        "mechanics_status": "pass",
        "checks": ["digits_and_carries", "products_and_wheel", "triangle"],
        "wheel_modulus": WHEEL_MODULUS,
        "wheel_weights": WHEEL_WEIGHTS,
    }
    output = json.dumps(receipt, indent=2) + "\n"
    if args.out is not None:
        args.out.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
