"""Check the four-site lower bound and the five-site example with Python 3."""

from fractions import Fraction
from itertools import permutations, product
from math import factorial


def second_visit_counts():
    # p maps B's private labels to A's. Both players call their home 0.
    distinct = [p for p in permutations(range(4)) if p[0] != 0]
    results = []
    for first_a, first_b in product((0, 1), repeat=2):
        survivors = [p for p in distinct if p[first_b] != first_a]
        minimum = len(survivors)
        # In each private rule (x, y), x follows no mark and y follows a mark.
        for a_miss, a_hit, b_miss, b_hit in product(range(4), repeat=4):
            remaining = 0
            for p in survivors:
                second_a = a_hit if p[0] == first_a else a_miss
                second_b = b_hit if p[first_b] == 0 else b_miss
                remaining += second_a != p[second_b]
            minimum = min(minimum, remaining)
        results.append((first_a, first_b, len(survivors), minimum))
    return results


def excursion_mean(n):
    total = 0
    # Players both choose private site 1 at time one. On subsequent visits,
    # B can resolve the remaining ties by increasing private label.
    for p in permutations(range(n)):
        if p[0] == 0:
            continue
        if p[1] == 1:
            total += 1
        elif p[1] == 0:
            total += 2
        else:
            total += p.index(0)
    return Fraction(total, factorial(n))


if __name__ == '__main__':
    expected = [(0, 0, 18, 12), (0, 1, 12, 6), (1, 0, 12, 6), (1, 1, 14, 4)]
    rows = second_visit_counts()
    assert rows == expected
    for a, b, first, second in rows:
        print(f'First moves {a},{b}: {first} survive the first visit, at least {second} the second.')
    assert min(18 + first + second for _, _, first, second in rows) == 36
    for n in range(2, 9):
        assert excursion_mean(n) == Fraction(n * n - 2 * n + 4, 2 * n)
    assert excursion_mean(5) == Fraction(19, 10)
    print('Four-site lower bound 3/2. Five-site excursion mean 19/10.')
