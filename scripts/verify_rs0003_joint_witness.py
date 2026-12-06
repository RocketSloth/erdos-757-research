#!/usr/bin/env python3
"""RS-0003: exact local tests for joint cover witnesses (stdlib, no I/O)."""

from collections import Counter
from functools import cache
from itertools import combinations, product
import json

if not __debug__:
    raise SystemExit("Assertions must be enabled")

CORE = ((0, 1, 2), (2, 3, 4), (1, 4, 5), (3, 5, 6), (0, 6, 7))
ROWS = ((0, 1, 2), (3, 4, 5))
SPOKES = ((0, 3, 6), (1, 4, 7), (2, 5, 8))
SLOTS = ((6, 16), (7, 16), (7, 17), (8, 17), (8, 20), (6, 20))
MIXED = (
    ROWS + SPOKES + tuple(tuple(v + 9 for v in e) for e in CORE)
    + ((17, 18, 19), (20, 21, 22))
    + tuple((*pair, 23 + i) for i, pair in enumerate(SLOTS))
)
# Fixed certificate. The worktree search used the pinned CORE8 solver to find
# the first two blocks; this checker tests every AP and every 4-point subset.
X = (
    584232, -556518, 1724982, -582648, -1165308, 12, 792, 52272, 3449952,
    -4040586124800, -4044760569140, -4036411680460, 16973773680,
    -8089797134600, 275996320, 33671551040, 4107929226880, 595109130105800,
    10265496214334255771800, 20530991833559381437800, 177077438367640995959596820000,
    3054545261108420990514970397328220000, 6109090345139403613388944835059620000,
    2053964613836, 2053964639576, 297554565079036, 297554566777876,
    88538719183820497979800134976, 88538719183820497979798410396,
)


def bits(vs):
    return sum(1 << v for v in vs)


def covers(vs, edges):
    for k in range(len(vs) + 1):
        hits = tuple(c for c in map(bits, combinations(sorted(vs), k))
                     if all(c & e for e in edges))
        if hits:
            return k, hits
    raise AssertionError("all vertices form a cover")


@cache
def tau(edges):
    if not edges:
        return 0
    return 1 + min(tau(tuple(e for e in edges if not e & (1 << v)))
                   for v in range(edges[0].bit_length()) if edges[0] & (1 << v))


def connected_parts(vs, edges):
    parts = {1 << v for v in vs}
    for e in edges:
        hit = {p for p in parts if p & e}
        parts.difference_update(hit)
        parts.add(sum(hit))
    return sorted(parts)


def hereditary(edges):
    # A bad vertex set containing edges has a bad subfamily of edges whose
    # union lies inside it. Check all nonempty edge subfamilies.
    unions = [(0, 0)]
    for e in edges:
        unions += [(u | e, c + 1) for u, c in unions]
    assert all(c <= u.bit_count() - 2 for u, c in unions[1:])
    return len(unions) - 1


def arithmetic(vs, edges, coords):
    assert len({coords[v] for v in vs}) == len(vs)
    actual, mids = set(), []
    for tri in combinations(sorted(vs), 3):
        a, b, c = sorted(tri, key=coords.__getitem__)
        if coords[a] + coords[c] == 2 * coords[b]:
            actual.add(bits(tri))
            mids.append(b)
    assert actual == set(edges) and len(mids) == len(set(mids))
    sums = [coords[a] + coords[b] for a, b in combinations(sorted(vs), 2)]
    assert len(sums) == len(set(sums))
    n4 = 0
    for quad in combinations(sorted(vs), 4):
        assert len({abs(coords[a] - coords[b]) for a, b in combinations(quad, 2)}) >= 5
        n4 += 1
    return n4


def add_leaf(coords, v):
    """Append two points forming a new progression through v."""
    m = max(abs(x) for x in coords)
    u = 10 * (m + 1)
    return coords + (u, 2*u-coords[v])


def f7_free(vs, edges):
    # In a linear 3-graph F7 is characterized by this five-edge
    # pattern: one 3-edge star and two complementary transversals.
    for c in vs:
        mask = 1 << c
        for star in combinations([e ^ mask for e in edges if e & mask], 3):
            u = sum(star)  # Star pairs are disjoint by linearity.
            assert u.bit_count() == 6
            for e in edges:
                if all((p & e).bit_count() == 1 for p in star):
                    assert (u ^ e) not in edges


def audit(name, vertices, edge_tuples, centers, coords):
    edges = tuple(sorted(bits(e) for e in edge_tuples))
    tmask = bits(centers)
    vmask = bits(vertices)
    assert len(set(edges)) == len(edges)
    assert all(not e & ~vmask for e in edges)
    assert all(e.bit_count() == 3 and (e & tmask).bit_count() <= 1 for e in edges)
    assert all((e & f).bit_count() <= 1 for e, f in combinations(edges, 2))
    d = {v: sum(bool(e & (1 << v)) for e in edges) for v in vertices}
    assert max(d.values()) == 3 and all(d[c] == 3 for c in centers)
    assert len(connected_parts(vertices, edges)) == 1
    assert all(any(e & (1 << v) and e & tmask for e in edges)
               for v in vertices if v not in centers and d[v] == 3)
    f7_free(vertices, edges)
    # For larger certificates, distinct AP midpoints (checked below)
    # imply the hereditary bound, since neither extreme can be a midpoint.
    tested = hereditary(edges) if len(edges) <= 18 else None
    n4 = arithmetic(vertices, edges, coords)

    r = tuple(e for e in edges if not e & tmask)
    ps = connected_parts(vertices - set(centers), r)
    sizes, local, credits = [], [], []
    for p in ps:
        vs = [v for v in vertices if p & (1 << v)]
        es = tuple(e for e in r if e & p)
        l, cs = covers(vs, es)
        local.append(cs)
        n, m = len(vs), len(es)
        sizes.append((n, m, l))
        L = 600*l - 123*n - 159*m
        credits.append((L, 36*(n-m)-L))
    trs, th = tau(r), tau(edges)
    assert trs == sum(z for _, _, z in sizes)
    joint = Counter()
    star = [[e ^ (1 << c) for e in edges if e & (1 << c)] for c in centers]
    for choice in product(*local):
        cover = sum(choice)  # Component masks are disjoint.
        recovered = tuple(c for c, pairs in zip(centers, star, strict=True)
                          if all(cover & p for p in pairs))
        joint[recovered] += 1
    subset_counts = []
    for j in range(len(centers) + 1):
        for s in combinations(centers, j):
            subset_counts.append((s, sum(count for got, count in joint.items()
                                         if set(s) <= set(got))))
    n, m, t = len(vertices), len(edges), len(centers)
    k = t - (th - trs)
    w = 88*n + 53*m - 300*th
    assert 2*w == 17*(n-m) - 72*t + 600*k + sum(c for _, c in credits)
    print(json.dumps({
        "case": name, "n": n, "m": m, "t": t, "tau_R": trs, "tau_H": th,
        "k": k, "W": w, "components_n_m_tau": sorted(sizes),
        "components_L_credit": sorted(credits), "minimum_cover_products": sum(joint.values()),
        "recoverability_counts": subset_counts, "quadruples": n4,
        "nonempty_edge_subfamilies": tested,
    }, sort_keys=True))
    return subset_counts, k, w


def main():
    edges = MIXED
    coords = X
    for v in range(23, 29):
        i = len(coords)
        edges += ((v, i, i+1),)
        coords = add_leaf(coords, v)
    counts, k, w = audit("all-positive mixed", set(range(len(coords))), edges, (6, 7, 8), coords)
    assert counts == [((), 767637), ((6,), 103275), ((7,), 103275), ((8,), 131625),
                      ((6, 7), 13050), ((6, 8), 16830), ((7, 8), 16830), ((6, 7, 8), 0)]
    assert (k, w) == (2, 680)

    # Delete one center and its edges. Add a residual edge through 18:
    # 18 becomes the only size-one hit of the new two-edge component,
    # and thus its vertex 17 is absent from every residual minimum cover.
    reduced = tuple(e for e in MIXED if 6 not in e) + ((18, 29, 30),)
    coords = add_leaf(X, 18)
    # Delete the two also-isolated former spoke midpoints.
    vs = set(range(31)) - {6, 23, 28}
    counts, k, w = audit("nonpositive component", vs, reduced, (7, 8), coords)
    assert counts == [((), 351), ((7,), 0), ((8,), 0), ((7, 8), 0)]
    assert (k, w) == (1, 912)
    print("RS-0003 JOINT WITNESS PASS")


if __name__ == "__main__":
    main()
