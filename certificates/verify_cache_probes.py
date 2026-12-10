"""Exact coordinated suffix costs and unrestricted rendezvous lower bounds.

Run python3 -B certificates/verify_cache_probes.py from the repository root.
The Gram factors are gzipped CSV. Only Python's standard library is required.
"""

import csv
import gzip
from fractions import Fraction
from functools import cache
from itertools import permutations
from pathlib import Path

from verify_ordinary import lower_bound as capacity_gram_bound
from verify_ordinary import words as ordinary_words
from verify_river import prefix_orbits, river_group

HERE = Path(__file__).resolve().parent


class ProbeProblem:
    def __init__(self, group):
        self.group_size = len(group)
        self.n = len(group[0])
        self.cells = [0] * self.n ** 2
        for i, mapping in enumerate(group):
            for y, x in enumerate(mapping):
                self.cells[self.n * x + y] |= 1 << i

    def after_prefix(self, a, b):
        remaining = (1 << self.group_size) - 1
        cost = 0
        for x, y in zip(a, b, strict=True):
            cost += remaining.bit_count()
            remaining &= ~self.cells[self.n * x + y]
        return cost, remaining

    @cache
    def capacity_bound(self, remaining):
        if not remaining:
            return 0
        most = max((remaining & cell).bit_count() for cell in self.cells)
        return sum(range(remaining.bit_count(), 0, -most))

    @cache
    def optimal_cost(self, remaining):
        if not remaining:
            return 0
        size = remaining.bit_count()
        lower = self.capacity_bound(remaining)
        children = sorted({remaining & ~cell for cell in self.cells if remaining & cell},
                          key=int.bit_count)
        best = size + self.optimal_cost(children[0])
        for child in children[1:]:
            if best == lower:
                break
            if size + self.capacity_bound(child) < best:
                best = min(best, size + self.optimal_cost(child))
        return best


def gram_bound(problem, histories, gram_file):
    opener = gzip.open if gram_file.endswith('.gz') else open
    with opener(HERE / gram_file, 'rt', newline='') as source:
        factors = [list(map(int, row)) for row in csv.reader(source)]
    assert len(factors) == len(histories) and len({len(row) for row in factors}) == 1
    minimum = None
    improved = 0
    scale_squared = 10 ** 10
    for i, a in enumerate(histories):
        for j in range(i + 1):
            base, remaining = problem.after_prefix(a, histories[j])
            suffix = problem.optimal_cost(remaining)
            improved += (1 if i == j else 2) * (suffix > problem.capacity_bound(remaining))
            dot = sum(x * y for x, y in zip(factors[i], factors[j], strict=True))
            entry = (base + suffix) * scale_squared - problem.group_size * dot
            minimum = entry if minimum is None else min(minimum, entry)
    return Fraction(minimum, problem.group_size * scale_squared), improved


def ordinary(problem_size):
    return ProbeProblem(list(permutations(range(problem_size))))


if __name__ == '__main__':
    five = ordinary(5)
    six = ordinary(6)
    six_group = river_group(3)
    river_six = ProbeProblem(six_group)

    # Both prefixes leave 48 possible mappings and permit a probe that hits 24.
    for a, b, expected_cost in [('00012', '00000', 72), ('00120', '00112', 84)]:
        _, remaining = five.after_prefix(map(int, a), map(int, b))
        assert remaining.bit_count() == 48 and five.capacity_bound(remaining) == 72
        assert five.optimal_cost(remaining) == expected_cost

    cases = [
        (five, ordinary_words(5, 5), 'probe-five-h5.csv.gz', Fraction(58065103699, 15000000000)),
        (six, ordinary_words(6, 5), 'probe-six-h5.csv.gz', Fraction(398607381367, 90000000000)),
        (river_six, prefix_orbits(six_group, 5), 'probe-river-six-h5.csv.gz', Fraction(8541446969, 2000000000)),
        (five, ordinary_words(5, 6), 'probe-five-h6.csv.gz', Fraction(5003588333, 1250000000)),
        (six, ordinary_words(6, 6), 'probe-six-h6.csv.gz', Fraction(413867341319, 90000000000)),
    ]
    for problem, histories, filename, expected in cases:
        lower, improved = gram_bound(problem, histories, filename)
        assert lower == expected
        print(f'{filename}: {lower} = {float(lower):.12f}; '
              f'{improved} of {len(histories) ** 2} ordered prefix pairs improve.')

    old_factor = 'six-cafe-lower-gram.csv'
    previous = capacity_gram_bound(6, 5, old_factor)
    improved, _ = gram_bound(six, ordinary_words(6, 5), old_factor)
    assert previous == Fraction(132399648011, 30000000000)
    assert improved == Fraction(26479930997, 6000000000) and improved > previous
    print(f'Same five-visit six-site factor: {previous} increases to {improved}.')

    four_group = river_group(2)
    river_four = ProbeProblem(four_group)
    # Check every posterior reachable after any finite sequence of misses.
    reachable = {(1 << len(four_group)) - 1}
    pending = list(reachable)
    while pending:
        remaining = pending.pop()
        assert river_four.optimal_cost(remaining) == river_four.capacity_bound(remaining)
        for cell in river_four.cells:
            child = remaining & ~cell
            if child not in reachable:
                reachable.add(child)
                pending.append(child)
    print(f'2+2: exact and capacity bounds agree in all {len(reachable)} reachable states.')
