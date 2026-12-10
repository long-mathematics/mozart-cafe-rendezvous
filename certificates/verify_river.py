"""Verify the river-game bounds with Python 3 and its standard library.

Run python3 certificates/verify_river.py from the repository root.
"""

import csv
from fractions import Fraction
from functools import cache
from itertools import permutations
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
GRAM_SCALE = 100_000


def river_group(bank_size):
    """Use banks 0..r-1 and r..2r-1. A permutation sends private to physical labels."""
    return [
        p for p in permutations(range(2 * bank_size))
        if all(x // bank_size == p[0] // bank_size for x in p[:bank_size])
    ]


def prefix_orbits(group, horizon):
    size = len(group[0])
    words = [(0,)]
    for _ in range(1, horizon):
        words = sorted({
            min(tuple(p[x] for x in word + (c,)) for p in group)
            for word in words for c in range(size)
        })
    return words


def lower_certificate(bank_size, name):
    group = river_group(bank_size)
    words = prefix_orbits(group, 5)
    with (DIRECTORY / name).open() as source:
        gram_factor = [list(map(int, row)) for row in csv.reader(source)]
    assert len(gram_factor) == len(words)
    assert len({len(row) for row in gram_factor}) == 1

    size = 2 * bank_size
    cells = {
        (x, y): sum(1 << i for i, p in enumerate(group) if x == p[y])
        for x in range(size) for y in range(size)
    }

    @cache
    def tail(remaining):
        if not remaining:
            return 0
        best = max((remaining & cell).bit_count() for cell in cells.values())
        return sum(range(remaining.bit_count(), 0, -best))

    scale_squared = GRAM_SCALE ** 2
    minimum = None
    for i, first in enumerate(words):
        for j in range(i + 1):
            remaining = (1 << len(group)) - 1
            cost = 0
            for left, right in zip(first, words[j]):
                cost += remaining.bit_count()
                remaining &= ~cells[left, right]
            cost += tail(remaining)
            dot = sum(x * y for x, y in zip(gram_factor[i], gram_factor[j]))
            residual = cost * scale_squared - len(group) * dot
            if minimum is None or residual < minimum:
                minimum = residual
    return Fraction(minimum, len(group) * scale_squared)


def six_upper():
    bank_size = 3
    group = river_group(bank_size)
    with (DIRECTORY / 'river-six-upper.csv').open() as source:
        weighted = [
            (tuple(map(int, row['word'])), int(row['weight']))
            for row in csv.DictReader(source)
        ]
    assert all(len(word) == 10 and max(word) < 6 and weight > 0
               for word, weight in weighted)
    assert len(weighted) == len({word for word, weight in weighted}) == 51
    weight_sum = sum(weight for _, weight in weighted)
    total = Fraction(1)
    counts = []
    for same_bank, initial_mass in [(True, Fraction(2, 6)), (False, Fraction(3, 6))]:
        relative = [p for p in group if p[0] != 0 and (p[0] < 3) == same_bank]
        normalizer = len(relative) * weight_sum ** 2
        cost = failures = 0
        for first, lhs_weight in weighted:
            for second, rhs_weight in weighted:
                mass = lhs_weight * rhs_weight
                for p in relative:
                    for day, (x, y) in enumerate(zip(first, second), start=1):
                        if x == p[y]:
                            cost += day * mass
                            break
                    else:
                        cost += len(first) * mass
                        failures += mass
        assert 0 <= failures < normalizer
        total += initial_mass * Fraction(cost, normalizer - failures)
        counts.append((len(relative), cost, failures, normalizer))
    return total, counts


def anderson_weber_six():
    relative = [p for p in permutations(range(6)) if p[0] != 0]
    first_hit = [next((i for i in range(1, 6) if p[i] == i), 6) for p in relative]
    assert (len(relative), sum(min(t, 5) for t in first_hit), first_hit.count(6)) == (
        600, 2201, 265
    )
    # Numerator of 36000 * ((1 - 521/100)(1 - b(p)) + 5 a(p)/6).
    def scaled_difference(p):
        q = 1 - p
        cost = 5 * p ** 2 + 6 * p * q + Fraction(2201, 600) * q ** 2
        fails = p ** 2 + Fraction(265, 600) * q ** 2
        return 36_000 * ((1 - Fraction(521, 100)) * (1 - fails) + Fraction(5, 6) * cost)
    for p in (0, 1, Fraction(1, 2)):
        assert scaled_difference(p) == 298549 * p ** 2 - 173978 * p + 25429
    assert 173978 ** 2 < 4 * 298549 * 25429


if __name__ == '__main__':
    four_lower = lower_certificate(2, 'river-four-lower-gram.csv')
    six_lower = lower_certificate(3, 'river-six-lower-gram.csv')
    upper, counts = six_upper()
    anderson_weber_six()
    assert four_lower == Fraction('3.210521669')
    assert six_lower > Fraction('4.24182')
    assert upper < Fraction('5.17735')
    print(f'2+2 lower bound = {four_lower} = {float(four_lower):.12f}')
    print(f'3+3 lower bound = {six_lower} = {float(six_lower):.12f}')
    for state, row in zip(('same bank', 'opposite banks'), counts):
        print(f'{state}: labelings, cost, failures, total = {row}')
    print(f'3+3 upper bound = {upper} = {float(upper):.12f}')
    print('Every ordinary six-café Anderson–Weber policy has mean above 5.21.')
