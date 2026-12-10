"""Enumerate all pairs of schedules and all allowed relative labelings.

Run with Python 3 and NumPy. Each integer count represents the mass of
ordered pairs of independently sampled schedules, before normalization.
"""
import csv
from fractions import Fraction
from itertools import permutations
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
PUBLISHED_LOWER = Fraction(16896096227663227, 4800000000000000)
PUBLISHED_UPPER = Fraction(12807463810438121, 3595453372691024)


def evaluate(filename, river):
    with (HERE / filename).open(newline="") as source:
        rows = list(csv.DictReader(source))
    schedules = [row["visits"] for row in rows]
    masses = [int(row["weight"]) for row in rows]
    horizon = len(schedules[0])
    if not all(len(s) == horizon and set(s) <= set("0123") for s in schedules):
        raise ValueError("Invalid schedule")
    if min(masses) <= 0 or len(set(schedules)) != len(rows):
        raise ValueError("Expected distinct schedules with positive masses")

    words = np.array([list(map(int, s)) for s in schedules], dtype=np.int8)
    total = sum(masses)
    if total**2 >= 2**63:
        raise OverflowError("Pair mass exceeds the int64 accumulator")
    weights = np.array(masses, dtype=np.int64)
    pair_mass = weights[:, None] * weights[None, :]

    if river:
        # The two unlabeled banks are {0,1} and {2,3}.
        maps = [p for p in permutations(range(4)) if (p[0] // 2 == p[1] // 2)]
    else:
        # The original homes are distinct after a failed first visit.
        maps = [p for p in permutations(range(4)) if p[0] != 0]

    truncated_cost = 0
    terminal_mass = 0
    for mapping in maps:
        other = np.array(mapping)[words]
        live = np.ones(pair_mass.shape, dtype=bool)
        for left, right in zip(words.T, other.T):
            truncated_cost += int(pair_mass.sum(where=live))
            live &= left[:, None] != right[None, :]
        terminal_mass += int(pair_mass.sum(where=live))

    all_mass = len(maps) * total**2
    renewal_time = Fraction(truncated_cost, all_mass - terminal_mass)
    meeting_day = renewal_time if river else 1 + Fraction(3, 4) * renewal_time
    print(f"{filename}: {len(rows)} schedules, {horizon} visits, total weight {total}")
    print(f"  labelings={len(maps)}, truncated cost={truncated_cost}, "
          f"terminal mass={terminal_mass}, total mass={all_mass}")
    print(f"  expected meeting day={meeting_day} ({float(meeting_day):.12f})")
    return meeting_day


def main():
    cases = [
        ("four-cafe.csv", False, Fraction(8535853278513273, 2397071472110660)),
        ("four-cafe-256.csv", False, Fraction(2790019, 783294)),
        ("four-cafe-river.csv", True, Fraction(2784012502862205, 792327462961858)),
        ("river-simple.csv", True, Fraction(89142, 25333)),
    ]
    for filename, river, expected in cases:
        value = evaluate(filename, river)
        if value != expected or value >= (PUBLISHED_LOWER if river else PUBLISHED_UPPER):
            raise ArithmeticError(f"Certificate mismatch: {filename}")


if __name__ == "__main__":
    main()
