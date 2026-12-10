"""Exact small examples for notes/caching.md, using only the standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product


def independent_popularity():
    p = (F(1, 2), F(1, 6), F(1, 6), F(1, 6))
    chances = [sum(x * y for x, y in zip(p, q)) for q in permutations(p)]
    assert Counter(chances) == {F(1, 3): 6, F(2, 9): 18}
    mean = sum(1 / c for c in chances) / len(chances)
    assert mean == F(33, 8)
    print("Four cafés with private iid popularity:", mean)


def uniform_climb():
    n = 4
    states = list(permutations(range(n), 2))
    moves = {}
    for front, back in states:
        after = []
        for item in range(n):
            if item == front:
                after.append((front, back))
            elif item == back:
                after.append((back, front))
            else:
                after.append((front, item))
        moves[(front, back)] = after
    # At uniform popularity the stationary law is uniform on the ordered cache states.
    assert Counter(y for transitions in moves.values() for y in transitions) == {x: n for x in states}
    repeat = F(sum(x[0] == y[0] for x in states for y in moves[x]), n * len(states))
    assert repeat == F(3, 4)
    lam = (n * repeat - 1) / (n - 1)
    conditional_failure = 1 - (1 - lam**2) / n
    assert 1 + F(n - 1, 1) / (1 - lam**2) == F(32, 5)
    survivors = Counter((x, y) for x, y in product(states, repeat=2) if x[0] != y[0])
    denominator = len(states)**2
    for t in range(1, 6):
        probability = F(survivors.total(), denominator)
        lower = F(n - 1, n) * conditional_failure**(t - 1)
        assert probability >= lower
        if t == 3:
            print("Uniform capacity-two CLIMB, failure through day three:", probability,
                  "versus the lower bound", lower)
        following = Counter()
        for (x, y), count in survivors.items():
            for u, v in product(moves[x], moves[y]):
                if u[0] != v[0]:
                    following[u, v] += count
        survivors = following
        denominator *= n**2


if __name__ == "__main__":
    independent_popularity()
    uniform_climb()
