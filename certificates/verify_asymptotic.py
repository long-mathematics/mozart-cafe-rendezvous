"""Check the modified asymptotic strategy via Du's finite limiting kernel.

Only the 223 published components and one changed component are needed.
Run with --full to recompute the published baseline from its schedules as well.
"""
import argparse
from fractions import Fraction
import gzip
from hashlib import sha256
import json
from math import factorial, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COIN = 10**15
ZERO = (0, 0)


def ceildiv(a, b):
    return -(-a // b)


def scaled(x):
    return (x.numerator * UNIT // x.denominator,
            ceildiv(x.numerator * UNIT, x.denominator))


def times(x, y):
    return (x[0] * y[0] // UNIT, ceildiv(x[1] * y[1], UNIT))


def ratio(x, a, b):
    return x[0] * a // b, ceildiv(x[1] * a, b)


def plus(*xs):
    return sum(x[0] for x in xs), sum(x[1] for x in xs)


def minus(x, y):
    return x[0] - y[1], x[1] - y[0]


def powers():
    # The alternating terms at 1/32 decrease from the first term.
    x = Fraction(-1, 32)
    low = sum(x**i / factorial(i) for i in range(26))
    high = low - x**25 / factorial(25)
    step = (scaled(low)[0], scaled(high)[1])
    result = [ONE]
    for _ in range(192):
        result.append(times(result[-1], step))
    return result


def set_precision(digits):
    """Initialize the integer scale and its outward-rounded exponential table."""
    global UNIT, ONE, EXP
    UNIT = 10**digits
    ONE = (UNIT, UNIT)
    EXP = powers()


set_precision(30)


def pair(left, right):
    lw, lc, ls = left
    rw, rc, rs = right
    masks = [(1 << 32) - 1] * 6
    joint = 0
    prefix = ZERO
    for a, b in zip(lw, rw):
        before = prod(mask.bit_count() for mask in masks)
        if before == 0:
            return prefix
        if a > 0 and b > 0:
            slot = times(EXP[joint], minus(ONE, EXP[1]))
            prefix = plus(prefix, ratio(slot, before, 32**6))
            joint += 1
        else:
            if a > 0:
                masks[-b] &= ~(1 << (a - 1))
            if b > 0:
                masks[3 - a] &= ~(1 << (b - 1))
            after = prod(mask.bit_count() for mask in masks)
            prefix = plus(prefix, ratio(EXP[joint], before + after, 64 * 32**6))

    sizes = [mask.bit_count() for mask in masks]
    alive = ratio(EXP[joint], prod(sizes), 32**6)
    ranks = []
    for i, mask in enumerate(masks):
        rank_sum = sum(2 * k + 1 for k in range(32) if mask & (1 << k))
        numerator = rank_sum * prod(sizes[:i] + sizes[i + 1:])
        ranks.append(ratio(EXP[joint], numerator, 64 * 32**6))

    tree = [None] * 63
    for k in reversed(range(63)):
        a, b = lc[k], rc[k]
        ww, tt = a * b, (COIN - a) * (COIN - b)
        step = ratio(plus(ratio(alive, ww, 1),
                          ratio(times(alive, minus(ONE, EXP[32])), tt, 1),
                          ratio(ranks[rs[k]], (COIN - a) * b, 1),
                          ratio(ranks[3 + ls[k]], a * (COIN - b), 1)), 1, COIN**2)
        if k < 31:
            more = plus(ratio(tree[2*k+1], ww, COIN**2),
                        ratio(times(EXP[32], tree[2*k+2]), tt, COIN**2))
            tree[k] = plus(step, more)
        else:
            survival = ratio(plus(ratio(ONE, ww, 1), ratio(EXP[32], tt, 1)),
                             1, COIN**2)
            value = alive
            for _ in range(58):
                value = plus(step, times(survival, value))
            tree[k] = value
    return plus(prefix, tree[0])


def published_law():
    raw = gzip.decompress((ROOT / 'du-asymptotic-law.json.gz').read_bytes())
    if sha256(raw).hexdigest() != 'ea75b1da400c412010a7fc9ab7f91229a551a42584319e496a3323d0b20b1bba':
        raise ValueError("Published schedule data do not match the source")
    return json.loads(raw)


def component(alphabet, word, coins, sites, denominator):
    mapping = {c: i for i, c in enumerate(alphabet)}
    mapping.update({'H': -1, '@': -2})
    assert len(word) == 192 and len(coins) == len(sites) == 63
    assert denominator > 0 and COIN % denominator == 0
    assert all(type(x) is int and 0 <= x <= denominator for x in coins)
    assert all(type(x) is int and x in (0, 1, 2) for x in sites)
    visits = tuple(mapping[c] for c in word)
    assert all(-2 <= x <= 32 for x in visits)
    return visits, [x * (COIN // denominator) for x in coins], sites


def decode_law(law):
    words = list(law['word_masses'])
    masses = [law['word_masses'][w] for w in words]
    assert masses and all(type(m) is int and m > 0 for m in masses)
    schedules = [component(law['alphabet'], w, law['tail_history'][w],
                           law['tail_waiting_history'][w], law['coin_denominator'])
                 for w in words]
    return schedules, masses


def read_laws():
    law = published_law()
    patch = json.loads((ROOT / 'asymptotic-component.json').read_text())
    base, masses = decode_law(law)
    words = list(law['word_masses'])
    changed = component(law['alphabet'], patch['new_word'], patch['wait_coins'],
                        patch['waiting_sites'], patch['coin_denominator'])
    h = Fraction(*patch['mass_transferred'])
    index = words.index(patch['source_word'])
    assert 0 < h <= Fraction(masses[index], sum(masses))
    return base, masses, index, changed, h


def mean(values, masses):
    return ratio(plus(*(ratio(v, w, 1) for v, w in zip(values, masses))),
                 1, sum(masses))


def law_cost(base, masses):
    rows = [ZERO for _ in base]
    total = sum(masses)
    for i, b in enumerate(base):
        for j in range(i+1):
            cost = pair(b, base[j])
            rows[i] = plus(rows[i], ratio(cost, masses[j], 1))
            if i != j:
                rows[j] = plus(rows[j], ratio(cost, masses[i], 1))
    return ratio(mean(rows, masses), 1, total)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full', action='store_true')
    args = ap.parse_args()
    base, masses, idx, new, h = read_laws()
    old = base[idx]
    # Two signed differences, evaluated after nonnegative pair costs.
    change = mean([minus(pair(new, b), pair(old, b)) for b in base], masses)
    bend = minus(plus(pair(new, new), pair(old, old)), ratio(pair(new, old), 2, 1))
    du = (828459808205237729670730180472, 828459808205237729670730180473)
    if args.full:
        check = law_cost(base, masses)
        assert max(check[0], du[0]) <= min(check[1], du[1])
        du = check
    val = plus(du, ratio(change, 2*h.numerator, h.denominator),
               ratio(bend, h.numerator**2, h.denominator**2))
    assert val[1] < 828459777823 * 10**18
    print("limiting cost interval =", val, "/", UNIT)


if __name__ == '__main__':
    main()
