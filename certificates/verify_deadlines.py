"""Verify the finite rendezvous constructions. Uses only the Python standard library."""

from bisect import bisect_left
from itertools import combinations, permutations, product
from math import comb, factorial


def verify_code(name, vertex_count, matchings, cafes):
    sizes = {len(matching) for matching in matchings}
    assert len(sizes) == 1
    size = sizes.pop()
    rows = []
    for matching in matchings:
        endpoints = [v for edge in matching for v in edge]
        assert len(set(endpoints)) == 2 * size
        row = [0]
        for first in range(1, cafes, size):
            block = [0] * vertex_count
            for label, (left, right) in enumerate(matching, first):
                if label < cafes:
                    block[left] = block[right] = label
            row.extend(block)
        rows.append(row)

    labels = set(range(cafes))
    for i, row in enumerate(rows):
        assert set(row) == labels
        for j, other in enumerate(rows):
            if i != j:
                assert {a for a, b in zip(row, other) if b == 0} == labels
    print(f"{name}: {len(rows)} rows, {cafes} cafes, {len(rows[0])} visits")

    if cafes <= 6:
        misses = sum(all(a != perm[b] for a, b in zip(row, other))
                     for perm in permutations(range(cafes))
                     for row in rows for other in rows)
        derangements = sum(all(i != j for i, j in enumerate(perm))
                           for perm in permutations(range(cafes)))
        assert misses == len(rows) * derangements


def kneser(types):
    k = (types - 1) // 2
    subsets = [frozenset(x) for x in combinations(range(types), k)]
    matchings = [[] for _ in range(types)]
    whole = set(range(types))
    for i, a in enumerate(subsets):
        for j, b in enumerate(subsets[:i]):
            if a.isdisjoint(b):
                color, = whole - a - b
                matchings[color].append((i, j))
    return len(subsets), matchings


def torus(d, k, max_overlap):
    base = 2 * k
    vertices = list(product(range(base), repeat=d))
    index = {x: i for i, x in enumerate(vertices)}
    matchings = []
    chosen = []
    for direction in combinations(range(d), k):
        direction = set(direction)
        if any(len(direction & old) > max_overlap for old in chosen):
            continue
        chosen.append(direction)
        edges = []
        for i, x in enumerate(vertices):
            if sum(x[j] for j in direction) % base >= k - max_overlap:
                continue
            y = tuple((v + (j in direction)) % base for j, v in enumerate(x))
            edges.append((i, len(vertices) + index[y]))
        matchings.append(edges)
    return 2 * len(vertices), matchings


def block_index(type_id, vector, types):
    block = 1 << type_id
    for j in range(types):
        if j != type_id:
            bit = (type_id > j) ^ ((vector >> type_id) & 1) ^ ((vector >> j) & 1)
            block |= bit << j
    return block


def bridge(path, end):
    while path[-1] != end:
        difference = path[-1] ^ end
        path.append(path[-1] ^ (difference & -difference))


def cube_routes(d, k, types):
    m = 1 << (types - 1)
    frozen = d - k
    total = 1 << frozen
    cumulative = [sum(comb(frozen, a) for a in range(b + 1))
                  for b in range(frozen + 1)]
    cuts = [bisect_left(cumulative, (j * total + m - 1) // m)
            for j in range(1, m)]
    blocks = [[[] for _ in range(1 << types)] for _ in range(types)]
    for i in range(types):
        assert len({block_index(i, band << 1, types) for band in range(m)}) == m
        for prefix in range(total):
            band = bisect_left(cuts, prefix.bit_count())
            blocks[i][block_index(i, band << 1, types)].append(prefix)

    # Each slot starts and ends at home. Convert each subcube to a Gray path.
    parts = []
    for i in range(types):
        slots = []
        for prefixes in blocks[i]:
            path = [0]
            for prefix in prefixes:
                start = prefix << k
                bridge(path, start)
                path.extend(start | (t ^ (t >> 1)) for t in range(1, 1 << k))
            bridge(path, 0)
            slots.append(path)
        parts.append(slots)
    length = max(len(path) for slots in parts for path in slots)
    rows = [[x for path in slots for x in path + [0] * (length - len(path))]
            for slots in parts]
    for row in rows:
        assert all((x ^ y).bit_count() <= 1 for x, y in zip(row, row[1:]))
    return cuts, rows


def verify_cube(d, k, types):
    cuts, rows = cube_routes(d, k, types)
    n = 1 << d
    obligations = 0
    good_distances = 0
    successes = 0
    for perm in permutations(range(d)):
        action = [sum(((x >> j) & 1) << dest for j, dest in enumerate(perm))
                  for x in range(n)]
        inverse = {y: x for x, y in enumerate(action)}
        for i, row in enumerate(rows):
            for j, other in enumerate(rows):
                offsets = {x ^ action[y] for x, y in zip(row, other)}
                successes += len(offsets)
                if i == j:
                    continue
                for u in range(n):
                    bin_i = bisect_left(cuts, (u >> k).bit_count())
                    bin_j = bisect_left(cuts, (inverse[u] >> k).bit_count())
                    if all(abs(u.bit_count() - cut) > k for cut in cuts):
                        assert bin_i == bin_j
                        good_distances += 1
                    if bin_i == bin_j:
                        assert u in offsets
                        obligations += 1
    assert good_distances > 0 and obligations >= good_distances
    total = n * factorial(d) * types ** 2
    print(f"Q_{d}: {types} types, {len(rows[0])} visits, "
          f"{obligations} same-band guarantees, {successes}/{total} successes")


if __name__ == "__main__":
    for types, cafes in [(3, 4), (5, 6), (7, 18)]:
        verify_code(f"Kneser {types}", *kneser(types), cafes)
    for d, k, overlap, cafes in [(3, 1, 0, 6), (4, 2, 1, 90)]:
        verify_code(f"Torus d={d}, k={k}", *torus(d, k, overlap), cafes)
    verify_cube(5, 1, 3)
