#!/usr/bin/env python3
"""Independent exact CORE8 attachment and full local host audit (stdlib only)."""

import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import lcm

CORE = ((0, 1, 2), (2, 3, 4), (1, 4, 5), (3, 5, 6), (0, 6, 7))
SINGLE = ((0, 1, 2),)
F7 = ((0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6))
NEEDS = 7


def covers(n, edges):
    """Scan cardinalities; return every first-size cover, including on isolates."""
    for k in range(n + 1):
        hits = [c for c in combinations(range(n), k) if
                all(any(v in c for v in edge) for edge in edges)]
        if hits:
            return hits
    raise AssertionError("all vertices cover every edge")


def pairings(vertices):
    """Each perfect matching once: pair the least remaining vertex first."""
    if not vertices:
        yield ()
        return
    a, *rest = vertices
    for i, b in enumerate(rest):
        for tail in pairings(rest[:i] + rest[i + 1:]):
            yield ((a, b),) + tail


def mask(c, pairs):
    return sum(1 << i for i, p in enumerate(pairs) if any(v in c for v in p))


def exact_star_f7(pairs, residual):
    """F7 centered at the added vertex, as a (not necessarily induced) subgraph."""
    support = frozenset(v for pair in pairs for v in pair)
    transversals = {frozenset(e) for e in residual
                    if all(len(set(e).intersection(p)) == 1 for p in pairs)}
    return any(support - e in transversals for e in transversals)


def f7_centers(n, edges):
    return [v for v in range(n)
            if any(len({a for p in star for a in p}) == 6 and
                   exact_star_f7(star, [e for e in edges if v not in e])
                   for star in combinations([tuple(a for a in e if a != v)
                                             for e in edges if v in e], 3))]


def hall_failure(edges):
    """Return a vertex-set witness to e(S)>|S|-2, for |S|>=2, or None."""
    # A violating set with an edge has a violating subset equal to its edge union.
    unions = {frozenset()}
    for e in edges:
        unions |= {u | set(e) for u in unions}
    for u in sorted(unions, key=lambda x: (len(x), sorted(x))):
        if len(u) >= 3 and sum(set(e) <= u for e in edges) > len(u) - 2:
            return sorted(u)
    return None


def oriented(edges, forbidden=()):
    for mid in product(*edges):
        if len(set(mid)) == len(mid) and not set(mid).intersection(forbidden):
            yield mid


def quotient(n, edges, mid):
    """Columns of a rational nullspace basis, scaled to integer vectors."""
    a = [[Fraction(-2 if v == m else int(v in e)) for v in range(n)]
         for e, m in zip(edges, mid, strict=True)]
    pivots = []
    for j in range(n):
        k = len(pivots)
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        a[k] = [x / a[k][j] for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[k])]
        pivots.append(j)
    pos = {p: i for i, p in enumerate(pivots)}
    vectors = [tuple(-a[pos[v]][f] if v in pos else Fraction(v == f)
                     for f in range(n) if f not in pos) for v in range(n)]
    d = lcm(*(x.denominator for v in vectors for x in v))
    return [tuple(int(d * x) for x in v) for v in vectors]


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def arithmetic_failure(q, mid):
    if len(set(q)) != len(q):
        return "collision"
    all_sums = [plus(a, b) for a, b in combinations(q, 2)]
    if len(set(all_sums)) != len(all_sums):
        return "pair_sum"
    sums = set(all_sums)
    if {v for v, a in enumerate(q) if plus(a, a) in sums} != set(mid):
        return "extra_ap"
    return None


def validate(n, edges, mid, x):
    assert len(set(x)) == n
    assert all(len({abs(x[a] - x[b]) for a, b in combinations(c, 2)}) >= 5
               for c in combinations(range(n), 4))
    by_sum = {x[a] + x[b]: (a, b) for a, b in combinations(range(n), 2)}
    assert len(by_sum) == n * (n - 1) // 2
    actual = {(tuple(sorted((*by_sum[2 * x[m]], m))), m)
              for m in range(n) if 2 * x[m] in by_sum}
    assert actual == set(zip(edges, mid, strict=True))


def realize(n, edges, choices):
    failures = Counter()
    for mid in choices:
        q = quotient(n, edges, mid)
        fail = arithmetic_failure(q, mid)
        if fail:
            failures[fail] += 1
            continue
        # A nonzero integer linear form on the kernel is a nonzero polynomial
        # at (1,b,b^2,...). This explicit large base avoids all such roots.
        b = 4 * max(abs(x) for v in q for x in v) + 2
        x = tuple(sum(c * b**i for i, c in enumerate(v)) for v in q)
        validate(n, edges, mid, x)
        return {"witness": {"x": x, "mid": mid}}
    return {"none": dict(failures), "orientations_tested": sum(failures.values())}


def shifted(edges, off):
    return tuple(tuple(v + off for v in e) for e in edges)


def census(right):
    n = 8 + (8 if right == CORE else 3)
    edges = CORE + shifted(right, 8)
    blocked = {p for e in edges for p in combinations(e, 2)}
    left_covers, right_covers = covers(8, CORE), covers(n - 8, right)
    full_covers = covers(n, edges)
    assert set(full_covers) == {a + tuple(v + 8 for v in b)
                                for a, b in product(left_covers, right_covers)}
    # Independent cover-incidence check on every pairing, not just survivors.
    hit_bits = {p: sum(1 << i for i, t in enumerate(full_covers)
                       if any(v in t for v in p))
                for p in combinations(range(n), 2) if p not in blocked}
    triples = 0
    obs = []
    for support in combinations(range(n), 6):
        induced = [e for e in edges if set(e) <= set(support)]
        for pairs in pairings(support):
            if any(p in blocked for p in pairs):
                continue
            triples += 1
            left = {mask(c, pairs) for c in left_covers}
            rhs = {mask(tuple(v + 8 for v in c), pairs) for c in right_covers}
            recoverable = any(a | b == NEEDS for a, b in product(left, rhs))
            p, q, r = pairs
            assert recoverable == bool(hit_bits[p] & hit_bits[q] & hit_bits[r])
            if recoverable:
                continue
            star = tuple((*p, n) for p in pairs)
            host = edges + star
            obs.append({"pairs": pairs, "cross": support[0] < 8 <= support[-1],
                        "induced": induced, "center_f7": exact_star_f7(pairs, edges),
                        "full_f7_centers": f7_centers(n + 1, host),
                        "hall_witness": hall_failure(host)})
    counts = Counter(("cross" if r["cross"] else "internal",
                      "F7" if r["center_f7"] else "survivor", len(r["induced"]))
                     for r in obs)
    full_filters = Counter(("cross" if r["cross"] else "internal",
                            "F7" if r["full_f7_centers"] else "no F7",
                            "Hall failure" if r["hall_witness"] else "no Hall failure")
                           for r in obs)
    return {"free_pairs": n * (n - 1) // 2 - len(blocked),
            "min_covers": len(left_covers) * len(right_covers), "triples": triples,
            "counts": [[*k, v] for k, v in sorted(counts.items())],
            "full_filters": [[*k, v] for k, v in sorted(full_filters.items())],
            "rows": obs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--combinatorial-only", action="store_true")
    args = parser.parse_args()
    c = covers(8, CORE)
    free = [p for p in combinations(range(8), 2) if not any(set(p) <= set(e)
                                                          for e in CORE)]
    disjoint = [(p, q) for p, q in combinations(free, 2) if not set(p) & set(q)]
    assert set().union(*(set(t) for t in c)) == set(range(8))
    out = {"core": {"min_covers": c, "free_pairs": free, "disjoint_pairs": len(disjoint),
                    "uncovered_disjoint_pairs": [(p, q) for p, q in disjoint
                                                  if not any(mask(t, (p, q)) == 3 for t in c)]}}
    assert not out["core"]["uncovered_disjoint_pairs"]
    assert f7_centers(7, F7) == [0] and f7_centers(7, F7[:-1]) == []
    if not args.combinatorial_only:
        # An F7 embedded in a weak Sidon set would have no extra AP:
        # its seven vertices have at most 5 APs (min/max not midpoints).
        out["f7_arithmetic"] = realize(7, F7, oriented(F7))
        assert "none" in out["f7_arithmetic"]
    for name, right, n in (("core_singleton", SINGLE, 11), ("two_core", CORE, 16)):
        table = out[name] = census(right)
        for r in table["rows"]:
            if r["cross"]:
                assert name == "two_core"
                assert any(4 in p for p in r["pairs"])
                assert any(12 in p for p in r["pairs"])
                assert not r["full_f7_centers"] and not r["hall_witness"]
            else:
                assert r["hall_witness"]
        if args.combinatorial_only:
            continue
        # A full-host orientation restricts to viable residual orientations.
        def viable(es, nv):
            return [m for m in oriented(es)
                    if arithmetic_failure(quotient(nv, es, m), m) is None]

        left, rhs = viable(CORE, 8), viable(right, n - 8)
        table["viable_component_orientations"] = [len(left), len(rhs)]
        for r in table["rows"]:
            if r["full_f7_centers"] or r["hall_witness"]:
                continue
            star = tuple((*p, n) for p in r["pairs"])
            host = CORE + shifted(right, 8) + star

            def choices():
                for a, b in product(left, rhs):
                    m = a + tuple(v + 8 for v in b)
                    for s in oriented(star, m):
                        yield m + s

            r["arithmetic"] = realize(n + 1, host, choices())
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
