"""Replay the two-visit lower certificate for Baston--Gal markstart on K3."""

from itertools import product

HOME, OTHER_HOME, UNMARKED = range(3)
WAIT_TWICE = ("wait", "wait")
WAIT_MOVE = ("wait", "move")
POLICIES = [WAIT_TWICE, WAIT_MOVE] + [
    ("move", after_other, after_unmarked)
    for after_other, after_unmarked in product(range(3), repeat=2)
]


def score(policy):
    if policy == WAIT_TWICE:
        return 1
    if policy[0] == "move" and policy[2] == OTHER_HOME:
        return -1
    return 0


def visits(policy, home, first_alternative):
    """Physical homes are 0 and 1. Café 2 has no mark."""
    other = 1 - home
    if policy[0] == "wait":
        return home, home if policy == WAIT_TWICE else first_alternative
    choice = policy[1 if first_alternative == other else 2]
    return first_alternative, (home, other, 2)[choice]


def scaled_cost(left, right):
    """Four equally likely private orientations, hence four times the mean."""
    costs = []
    for a, b in product((1, 2), (0, 2)):
        x, y = visits(left, 0, a), visits(right, 1, b)
        costs.append(next((t for t in (1, 2) if x[t - 1] == y[t - 1]), 3))
    return sum(costs)


def main():
    assert len(POLICIES) == 11
    witness = ("move", UNMARKED, UNMARKED)
    for a, b in product(POLICIES, repeat=2):
        cost = scaled_cost(a, b)
        assert cost == scaled_cost(b, a)
        assert cost - 7 - score(a) * score(b) >= 0
        if a == b and score(a) == 0 and a != witness:
            assert cost > 7
    assert scaled_cost(WAIT_TWICE, WAIT_TWICE) - 7 - 1 > 0
    assert scaled_cost(witness, witness) == 7
    for a, b in product((1, 2), (0, 2)):
        x, y = visits(witness, 0, a), visits(witness, 1, b)
        assert x[1] == y[1] == 2
    print("121 ordered policy pairs certified; exact conditional 7/4, time-zero mean 7/6.")


if __name__ == "__main__":
    main()
