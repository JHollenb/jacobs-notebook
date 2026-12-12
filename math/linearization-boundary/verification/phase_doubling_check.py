#!/usr/bin/env python3
"""Check Chebyshev parity, the odd CRT phase split, and the lifted dyadic record."""

from itertools import product

previous, current = 0, 1
for t in range(30):
    assert current % 2 == (t % 3 != 2)
    previous, current = current, (109 * current - previous) % 2

for d in (109, 109**2):
    for label in range(2 * d):
        binary, odd = label % 2, label % d
        assert (d * binary + 2 * (pow(2, -1, d) * odd % d)) % (2 * d) == label

# Test the Gaussian module (Z/4Z)[i] of rank two, with i * (a, b) = (-b, a).
original_records, lifted_records = set(), set()
for x, y, a, b in product(range(4), repeat=4):
    paired = (x - b, y + a, x + b, y - a)
    original_records.add(tuple(coordinate % 4 for coordinate in paired))
    lifted_records.add(tuple(coordinate % 8 for coordinate in paired))
assert len(original_records) == 4**4 // 2**2
assert len(lifted_records) == 4**4

print("Chebyshev parity, doubled-phase CRT, and dyadic lift checked.")
