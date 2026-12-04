"""Independent bitmask census, edge-subset F7 test, and integer witness audit.

No imports from either research verifier. Only standard-library exact arithmetic.
Enumeration: every 3-subset of free pairs, retaining exactly disjoint triples.
F7 test: five-edge subsets with seven vertices, linearity, degrees 3,2,2,2,2,2,2.
Hereditary test: every vertex subset, rather than unions of edge subsets.
"""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

CORE = ((0,1,2),(2,3,4),(1,4,5),(3,5,6),(0,6,7))


def bitset(vertices):
    return sum(1 << v for v in vertices)


def minimum_covers(n, edges):
    masks = [bitset(e) for e in edges]
    # Enumerate every vertex subset, retaining the minimum-weight layer.
    best = n + 1
    result = []
    for subset in range(1 << n):
        size = subset.bit_count()
        if size <= best and all(subset & e for e in masks):
            if size < best:
                best, result = size, []
            result.append(subset)
    return result


def f7_degree_centers(edges):
    found = set()
    for selected in combinations(edges, 5):
        counts = Counter(v for e in selected for v in e)
        if sorted(counts.values()) != [2]*6 + [3]:
            continue
        if any(len(set(a) & set(b)) > 1 for a,b in combinations(selected,2)):
            continue
        found.add(next(v for v in counts if counts[v] == 3))
    return found


def hereditary_bad(n, edges):
    masks = [bitset(e) for e in edges]
    for subset in range(1 << n):
        size = subset.bit_count()
        if size >= 2 and sum(subset & e == e for e in masks) > size - 2:
            return True
    return False


def census(right):
    edges = CORE + tuple(tuple(v+8 for v in e) for e in right)
    n = 8 + (8 if right == CORE else 3)
    covers = minimum_covers(n, edges)
    free = [p for p in combinations(range(n),2)
            if not any(set(p) <= set(e) for e in edges)]
    pm = [bitset(p) for p in free]
    all_covers = (1 << len(covers)) - 1
    hits = [sum(1 << i for i,c in enumerate(covers) if c & p) for p in pm]
    triples, obstructions, centered, full, hereditary_left = 0,0,0,0,0
    survivors = []
    for a,b,c in combinations(range(len(free)),3):
        if (pm[a]|pm[b]|pm[c]).bit_count() != 6:
            continue
        triples += 1
        if all_covers & hits[a] & hits[b] & hits[c]:
            continue
        obstructions += 1
        pairs = [free[i] for i in (a,b,c)]
        host = edges + tuple(tuple(p)+(n,) for p in pairs)
        centers = f7_degree_centers(host)
        centered += n in centers
        full += bool(centers)
        bad = hereditary_bad(n+1,host)
        if not centers and not bad:
            hereditary_left += 1
            survivors.append(pairs)
    result = {"free_pairs":len(free), "min_covers":len(covers),"triples":triples,
              "obstructions":obstructions,"center_f7":centered,"full_f7":full,
              "hereditary_f7_survivors":hereditary_left,"survivors":survivors}
    expected = (90,169,51068,34,12,20,4) if right == CORE else (37,39,2119,15,6,10,0)
    assert tuple(result[k] for k in list(result)[:-1]) == expected
    for row in survivors:
        assert any(4 in p for p in row) and any(12 in p for p in row)
    return result


def validate_witnesses(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    checked = []
    for row in data["two_core"]["rows"]:
        if "arithmetic" not in row:
            continue
        witness = row["arithmetic"]["witness"]
        x = witness["x"]
        edges = CORE + tuple(tuple(v+8 for v in e) for e in CORE)
        edges += tuple(tuple(p)+(16,) for p in row["pairs"])
        assert len(x) == len(set(x)) == 17
        assert all(len({abs(x[a]-x[b]) for a,b in combinations(s,2)}) >= 5
                   for s in combinations(range(17),4))
        actual = {tuple(s) for s in combinations(range(17),3)
                  if 2*sorted(x[v] for v in s)[1] == sum(sorted(x[v] for v in s)[::2])}
        assert actual == {tuple(sorted(e)) for e in edges}
        assert all(2*x[mid] == sum(x[v] for v in e if v != mid)
                   for e,mid in zip(edges,witness["mid"],strict=True))
        checked.append(row["pairs"])
    assert len(checked) == 4
    return checked


def main():
    if not __debug__ or sys.flags.optimize:
        raise RuntimeError("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witness-json",type=Path,required=True)
    args = parser.parse_args()
    # Negative and positive F7 controls, including the exact original P2 row.
    f7 = ((0,1,2),(0,3,4),(0,5,6),(1,3,5),(2,4,6))
    assert f7_degree_centers(f7) == {0}
    assert not f7_degree_centers(f7[:-1])
    p2 = CORE + ((8,9,10),) + ((0,3,11),(1,7,11),(2,5,11))
    assert f7_degree_centers(p2) == {2}  # residual center; added center 11 is absent
    result = {"core_singleton":census(((0,1,2),)), "two_core":census(CORE),
              "integer_witnesses_checked":validate_witnesses(args.witness_json)}
    def canonical(rows):
        return {tuple(sorted(tuple(sorted(p)) for p in row)) for row in rows}
    assert len(canonical(result["integer_witnesses_checked"])) == 4
    assert canonical(result["integer_witnesses_checked"]) == canonical(result["two_core"]["survivors"])
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
