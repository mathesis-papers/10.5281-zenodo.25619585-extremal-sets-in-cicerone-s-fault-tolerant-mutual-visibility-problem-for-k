"""Finite examples and the four-edge case of Theorem 1."""
from itertools import combinations

k = 60
n = k + 4
vertices = range(1, n + 1)
star = {(1, i) for i in range(2, n + 1)}
matching = {(2, 3), (4, 5), (6, 7), (8, 9)}
omitted = star | matching
selected = set(combinations(vertices, 2)) - omitted
counts = []
essential = set()
total = 0
for triple in combinations(vertices, 3):
    total += 1
    if sum(pair in selected for pair in combinations(triple, 2)) >= 2:
        witnesses = {e for e in omitted if set(e).isdisjoint(triple)}
        if len(witnesses) < k + 1:
            raise ValueError(f"Too few witnesses for {triple}")
        if len(witnesses) == k + 1:
            essential.update(witnesses)
        counts.append(len(witnesses))
if (len(omitted), len(selected), total, len(counts), min(counts)) != (
    67, 1949, 41664, 39711, 61
) or essential != omitted:
    raise ValueError("Unexpected counts or inessential omission")
print(f"k={k}, n={n}, omitted={len(omitted)}, selected={len(selected)}")
print(f"triples={total}, active={len(counts)}, minimum witnesses={min(counts)}")
print(f"omitted edges disjoint from some tight active triple={len(essential)}")

# Four edges have at most eight endpoints. Isolated vertices can fill a
# triple when fewer than three endpoints suffice to cover the edges.
leaves = range(8)
triples = list(map(set, combinations(leaves, 3)))
tested = passed = 0
for edges in combinations(combinations(leaves, 2), 4):
    tested += 1
    is_matching = len(set().union(*edges)) == 8
    has_cover = any(all(not t.isdisjoint(e) for e in edges)
                    and sum(t.issuperset(e) for e in edges) <= 1
                    for t in triples)
    if has_cover == is_matching:
        raise ValueError(f"Unexpected cover criterion for {edges}")
    passed += int(not has_cover)
print(f"four-edge graphs on eight labelled vertices={tested}, "
      f"without an active cover={passed}")

