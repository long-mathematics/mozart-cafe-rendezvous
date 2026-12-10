"""Exact three-visit rendezvous probabilities. Run with Python 3 alone.

From the repository root, run python3 certificates/verify_river_deadline.py.
"""

from fractions import Fraction
from itertools import combinations, permutations

from verify_river import prefix_orbits, river_group


def solve_face(counts, support):
    """Solve C_S x = v 1, sum(x) = 1, returning positive stationary points."""
    k = len(support)
    rows = [[counts[i][j] for j in support] + [-1, 0] for i in support]
    rows.append([1] * k + [0, 1])
    # Fraction-free Gaussian elimination with exact division by the last pivot.
    last_pivot = 1
    for j in range(k + 1):
        pivot_row = next((i for i in range(j, k + 1) if rows[i][j]), None)
        if pivot_row is None:
            return None
        rows[j], rows[pivot_row] = rows[pivot_row], rows[j]
        pivot = rows[j][j]
        for i in range(j + 1, k + 1):
            factor = rows[i][j]
            for t in range(j + 1, k + 2):
                numerator = pivot * rows[i][t] - factor * rows[j][t]
                assert numerator % last_pivot == 0
                rows[i][t] = numerator // last_pivot
            rows[i][j] = 0
        last_pivot = pivot
    solution = [Fraction(0)] * (k + 1)
    for j in reversed(range(k + 1)):
        rhs = rows[j][-1] - sum(rows[j][i] * solution[i] for i in range(j + 1, k + 1))
        solution[j] = Fraction(rhs, rows[j][j])
    if min(solution[:-1]) <= 0:
        return None
    return solution[-1], solution[:-1]


def deadline_optimum(group):
    words = prefix_orbits(group, 3)
    counts = [
        [sum(all(x != p[y] for x, y in zip(a, b)) for p in group) for b in words]
        for a in words
    ]
    best = None
    for k in range(1, len(words) + 1):
        for support in combinations(range(len(words)), k):
            solution = solve_face(counts, support)
            if solution is None:
                continue
            value, probabilities = solution
            if best is None or value < best[0]:
                best = value, dict(zip((words[i] for i in support), probabilities))
    return 1 - best[0] / len(group), best[1]


if __name__ == '__main__':
    cases = [
        ('ordinary four', list(permutations(range(4))), Fraction(41, 68)),
        ('2+2 river', river_group(2), Fraction(41, 68)),
        ('ordinary six', list(permutations(range(6))), Fraction(131, 306)),
        ('3+3 river', river_group(3), Fraction(13, 30)),
    ]
    for name, group, target in cases:
        value, strategy = deadline_optimum(group)
        assert value == target
        policy = ', '.join(''.join(map(str, word)) + '=' + str(p) for word, p in strategy.items())
        print(f'{name}: maximum three-day success {value}; {policy}')
    assert Fraction(13, 30) - Fraction(131, 306) == Fraction(4, 765)
