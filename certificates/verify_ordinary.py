"""Replay finite lower certificates and one-round Anderson–Weber upper bounds."""

import csv
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
SCALE = 100_000


def words(n, visits):
    histories = [(0,)]
    for _ in range(visits - 1):
        histories = [prefix + (label,) for prefix in histories
                     for label in range(min(n, 2 + max(prefix)))]
    return histories


def lower_bound(n, visits, filename):
    """Use integer bit sets to count the surviving relative permutations."""
    histories = words(n, visits)
    with (HERE / filename).open(newline='') as source:
        gram_rows = [tuple(map(int, row)) for row in csv.reader(source)]
    assert len(gram_rows) == len(histories)
    assert len({len(row) for row in gram_rows}) == 1
    matches = [[0] * n for _ in range(n)]
    for index, permutation in enumerate(permutations(range(n))):
        for column, row in enumerate(permutation):
            matches[row][column] |= 1 << index
    cells = [cell for row in matches for cell in row]
    count = factorial(n)
    minimum = None
    for i, x in enumerate(histories):
        for j, y in enumerate(histories[:i + 1]):
            possible = (1 << count) - 1
            cost = 0
            for row, column in zip(x, y, strict=True):
                cost += possible.bit_count()
                possible &= ~matches[row][column]
            if possible:
                largest = max((possible & cell).bit_count() for cell in cells)
                cost += sum(range(possible.bit_count(), 0, -largest))
            dot = sum(a * b for a, b in zip(gram_rows[i], gram_rows[j], strict=True))
            value = cost * SCALE**2 - count * dot
            minimum = value if minimum is None else min(value, minimum)
    return Fraction(minimum, count * SCALE**2)


def tour_constants(n):
    """Evaluate K and delta by conditioning on both players' first tour stops."""
    length = n - 1
    left = tuple(range(1, n))
    right = (0, *range(2, n))
    costs, failures = Counter(), Counter()
    for x, y in product(permutations(left), permutations(right)):
        starts = x[0], y[0]
        first = next((j for j, (u, v) in enumerate(zip(x, y), 1) if u == v), n)
        costs[starts] += min(first, length)
        failures[starts] += first == n
    total = factorial(length)**2
    per_start = factorial(length - 1)**2
    k = Fraction(sum(costs.values()), total)
    d = Fraction(sum(failures.values()), total)
    cost_gain, failure_gain = d**2 * k, d**3

    def allowed(labels, u, v):
        return [u] if u == v else [i for i in labels if i not in (u, v)]

    for first, second in product(product(left, right), repeat=2):
        a = allowed(left, first[0], second[0])
        b = allowed(right, first[1], second[1])
        weight = Fraction(failures[first] * failures[second],
                          total**2 * len(a) * len(b) * per_start)
        cost_gain -= weight * sum(costs[pair] for pair in product(a, b))
        failure_gain -= weight * sum(failures[pair] for pair in product(a, b))
    return k, d, cost_gain, failure_gain


def mean_days(n, wait):
    k, d, cost_gain, failure_gain = tour_constants(n)
    a, b = wait**2, (1 - wait)**2
    q = a + b * d
    v = (a * (n - 1) + n * wait * (1 - wait) + b * k) / (1 - q)
    gain = cost_gain + failure_gain * v
    calendar = v - b**3 * gain / (1 - q**3 + b**3 * failure_gain)
    both = b / (1 - a)
    moving = v - both**3 * gain / (1 - (both * d)**3 + both**3 * failure_gain)
    return tuple(1 + Fraction(n - 1, n) * cost for cost in (v, calendar, moving))


if __name__ == '__main__':
    five = lower_bound(5, 5, 'five-cafe-lower-gram.csv')
    six = lower_bound(6, 5, 'six-cafe-lower-gram.csv')
    assert tour_constants(5) == (Fraction(97, 32), Fraction(11, 24),
                                Fraction(271, 18432), Fraction(17, 4608))
    ordinary, calendar, upper_five = mean_days(5, Fraction(3, 10))
    print('Five cafés, lower:', five)
    print('Five cafés, upper:', upper_five)
    print('Six cafés, lower:', six)
    assert Fraction(25614709570940731, 7190927842998076) < five
    assert ordinary == Fraction(7204, 1645)
    assert calendar == Fraction(146605046179, 33499078060)
    assert upper_five == Fraction(2291949091, 523815040) < calendar < ordinary < six
    assert five == Fraction(38634524257, 10**10)
    assert six == Fraction(132399648011, 3 * 10**10)
