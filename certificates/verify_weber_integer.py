"""Check all supplied integer circulant certificates in Weber's K3 game."""

from fractions import Fraction
from itertools import product
from pathlib import Path


def cap(word):
    # The indicator of survival through j visits is 1 until the first digit 2.
    return 1 + next((i for i, digit in enumerate(word) if digit == 2), len(word))


def verify(path):
    k = int(path.stem.rsplit("-", 1)[1])
    words = list(product(range(3), repeat=k))
    zero = (0,) * k
    reps = [u for u in words if next((a for a in u if a), 0) == 1]
    pair_weights = list(map(int, path.read_text().split()))
    assert len(reps) == len(pair_weights)

    # Recover the full, nonsymmetric integer first row.
    row = {zero: k + 1}
    for u, y in zip(reps, pair_weights):
        opposite = tuple(-a % 3 for a in u)
        assert 0 <= y <= cap(u) + cap(opposite)
        row[u] = min(y, cap(u))
        row[opposite] = y - row[u]
    assert len(row) == 3 ** k
    assert all(0 <= x <= cap(u) for u, x in row.items())
    total = sum(row.values())
    value = (Fraction(5, 2) - Fraction(5, 2 * 3 ** ((k + 1)//2)) if k % 2
             else Fraction(5, 2) - Fraction(3, 2 * 3 ** (k//2)))
    assert Fraction(total, 3 ** k) == value

    # Direct real Fourier eigenvalues, multiplied by 2. Both signs give the same value.
    minimum = 2 * total
    for h in reps:
        mass = row[zero] + sum(y for u, y in zip(reps, pair_weights)
                               if sum(a*b for a, b in zip(h, u)) % 3 == 0)
        minimum = min(minimum, 3*mass - total)
    assert minimum >= 0
    print(f"k={k}: {len(reps)} pair weights; sum={total}; "
          f"minimum doubled eigenvalue={minimum}; value={value}")


if __name__ == "__main__":
    for path in sorted(Path(__file__).parent.glob("weber-integer-*.txt")):
        verify(path)
