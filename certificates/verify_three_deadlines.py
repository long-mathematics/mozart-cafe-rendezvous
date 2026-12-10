"""Three-café deadline counterexample and a certificate distinguishing shared orientation."""

import csv
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path

from verify_ordinary import words


def failed(x, y, labelings):
    return sum(all(i != p[j] for i, j in zip(x, y, strict=True)) for p in labelings)


def deadline_verification():
    # Each word begins with home 0 at day one.
    law = {
        '001000': 2, '001121': 5, '001210': 5,
        '010000': 2, '010102': 5, '010211': 5,
        '011002': 5, '011111': 2, '011120': 5,
    }
    private = [p for p in permutations(range(3)) if p[0] != 0]
    schedules = {tuple(map(int, s)): count for s, count in law.items()}
    missed = sum(a * b * failed(x, y, private)
                 for (x, a), (y, b) in product(schedules.items(), repeat=2))
    residual = Fraction(missed, len(private) * sum(law.values())**2)
    assert residual == Fraction(5, 72) < Fraction(2, 27)
    print('Six-day private-label failure conditional on distinct homes:', residual)

    # There are only two possible relative rotations, indexed by the difference in homes.
    oriented = ['0000', '1021', '2100', '2221', '1012',
                '2212', '0120', '2011', '0102', '1222']
    rotations = [tuple((i + k) % 3 for i in range(3)) for k in (1, 2)]
    for x, y in product(oriented, repeat=2):
        assert failed(tuple(map(int, x)), tuple(map(int, y)), rotations) == 2 * (x == y)

    # At the same four-additional-visit deadline, private labels give four permutations.
    prefixes = words(3, 5)
    path = Path(__file__).with_name('three-cafe-deadline-gram.csv')
    with path.open(newline='') as source:
        rows = [tuple(map(int, row)) for row in csv.reader(source)]
    assert len(prefixes) == len(rows) == 41
    assert len({len(row) for row in rows}) == 1
    numer = min(
        failed(x, y, private) * 1000**2 - sum(a * b for a, b in zip(u, v, strict=True))
        for (x, u), (y, v) in product(zip(prefixes, rows, strict=True), repeat=2)
    )
    bound = Fraction(numer, len(private) * 1000**2)
    assert bound == Fraction(422121, 4_000_000) > Fraction(1, 10)
    print('Five-day private-label conditional failure lower bound:', bound)
    print('Five-day common-clockwise conditional failure witness:', Fraction(1, 10))


if __name__ == '__main__':
    deadline_verification()
