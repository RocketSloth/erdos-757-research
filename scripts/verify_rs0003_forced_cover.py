#!/usr/bin/env python3
"""Verify exact forced-cover costs and local blockers (stdlib; no writes)."""

from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
import ast
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions must be enabled")

CORE = ((0, 1, 2), (2, 3, 4), (1, 4, 5), (3, 5, 6), (0, 6, 7))
EXT = CORE + ((7, 8, 9), (8, 10, 11), (9, 12, 13))
TREES = (
    (),
    ((0, 1, 2),),
    ((0, 1, 2), (0, 3, 4)),
    ((0, 1, 2), (0, 3, 4), (0, 5, 6)),
    ((0, 1, 2), (0, 3, 4), (1, 5, 6)),
    ((0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 7, 8)),
    ((0, 1, 2), (0, 3, 4), (1, 5, 6), (3, 7, 8)),
    ((0, 1, 2), (0, 3, 4), (1, 5, 6), (2, 7, 8)),
)


def bits(vertices):
    out = 0
    for v in vertices:
        out |= 1 << v
    return out


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def masks(vertices, lo, hi):
    for size in range(lo, hi + 1):
        yield from map(bits, combinations(vertices, size))


def show(name, **values):
    print(json.dumps({"case": name, **values}, sort_keys=True))


def dual_cost(edges):
    """Cost via matching on the remaining nodes of the original edge dual."""
    original = bits(range(len(edges)))
    assert max(Counter(v for e in edges for v in e).values(), default=0) <= 2
    es = tuple(map(bits, edges))
    assert all((a & b).bit_count() <= 1 for a, b in combinations(es, 2))
    adj = [bits(j for j, f in enumerate(es) if i != j and e & f)
           for i, e in enumerate(es)]

    @cache
    def matching(nodes):
        if not nodes:
            return 0
        i = next(indices(nodes))
        rest = nodes ^ (1 << i)
        return max([matching(rest)] + [
            1 + matching(rest ^ (1 << j)) for j in indices(adj[i] & rest)
        ])

    tau = len(es) - matching(original)

    def cost(forced):
        rem = bits(i for i, edge in enumerate(es) if not edge & forced)
        return forced.bit_count() + rem.bit_count() - matching(rem) - tau

    return tau, cost


def branch_cover(edges):
    """Separate cover oracle: branch on each endpoint of an uncovered edge."""
    es = tuple(map(bits, edges))

    @cache
    def solve(remaining):
        if not remaining:
            return 0
        first = remaining & -remaining
        return 1 + min(solve(remaining & ~hit[v])
                       for v in indices(es[first.bit_length() - 1]))

    hit = {v: bits(i for i, e in enumerate(es) if e & (1 << v))
           for v in set().union(*map(set, edges))}
    all_edges = bits(range(len(es)))
    tau = solve(all_edges)

    def cost(forced):
        remaining = all_edges
        for v in indices(forced):
            remaining &= ~hit.get(v, 0)
        return forced.bit_count() + solve(remaining) - tau

    return tau, cost


def supersets_oracle(n, edges):
    """Exhaust all vertex subsets, then minimize over all supersets."""
    es = tuple(map(bits, edges))
    costs = [s.bit_count() if all(e & s for e in es) else n + 1 for s in range(1 << n)]
    for v in range(n):
        bit = 1 << v
        for s in range(1 << n):
            if not s & bit:
                costs[s] = min(costs[s], costs[s | bit])
    return costs[0], [c - costs[0] for c in costs]


def all_loads(name, n, edges):
    tau, cost = dual_cost(edges)
    nt, oracle = supersets_oracle(n, edges)
    assert tau == nt
    cuts = Counter()
    zero = {}
    for s, want in enumerate(oracle):
        assert cost(s) == want
        if want and all(oracle[s ^ (1 << v)] < want for v in indices(s)):
            # Unit marginal: s can first violate only layer "want".
            assert all(oracle[s ^ (1 << v)] == want - 1 for v in indices(s))
            cuts[want, s.bit_count()] += 1
            if want == 1:
                zero.setdefault(s.bit_count(), list(indices(s)))
    show(name, tau=tau, loads=len(oracle),
         costs=sorted(Counter(oracle).items()),
         blockers=sorted((layer, size, count) for (layer, size), count in cuts.items()),
         first_zero_blocker_by_size=zero)
    return cost


def incidence(triples):
    blocks = tuple(tuple(range(3 * i, 3 * i + 3)) for i in range(2 * len(triples) + 1))
    used = Counter()
    connectors = []
    for tri in triples:
        connectors.append(tuple(blocks[b][used[b]] for b in tri))
        used.update(tri)
    return blocks, tuple(connectors)


def hall_cost(triples, blocks, connectors):
    neighborhoods = [set(triples[i]) for i in range(len(triples))]
    bm, cm = tuple(map(bits, blocks)), tuple(map(bits, connectors))
    rows = []
    for s in range(1 << len(triples)):
        nb = set().union(*(neighborhoods[i] for i in indices(s)))
        # A forest has |V|-|E| components; original stars contribute 3|S| edges.
        cc = len(nb) - 2 * s.bit_count()
        rows.append((s, bits(nb), s.bit_count() + cc))

    def cost(a):
        hb = bits(i for i, b in enumerate(bm) if b & a)
        hc = bits(i for i, c in enumerate(cm) if c & a)
        deficiency = max((nb & hb).bit_count() - threshold
                         for s, nb, threshold in rows if not s & hc)
        return a.bit_count() - hb.bit_count() + deficiency

    return cost, rows


def tree_blockers(blocks, connectors, rows):
    candidates = {a for b in blocks for a in masks(b, 2, 2)}
    for s, nb, threshold in rows[1:]:
        if threshold != s.bit_count() + 1:  # connected original stars
            continue
        excluded = set().union(*(set(connectors[i]) for i in indices(s)))
        for selected in combinations(indices(nb), threshold + 1):
            candidates.update(bits(a) for a in product(*[
                tuple(v for v in blocks[b] if v not in excluded) for b in selected
            ]))
    return candidates


def tree_audit(name, triples):
    blocks, connectors = incidence(triples)
    edges = blocks + connectors
    tau, dual = dual_cost(edges)
    other_tau, branch = branch_cover(edges)
    hall, rows = hall_cost(triples, blocks, connectors)
    assert tau == other_tau == len(blocks)
    candidates = tree_blockers(blocks, connectors, rows)
    blockers = {}
    for a in sorted(candidates):
        assert hall(a) == dual(a) == branch(a) > 0
        if all(branch(a ^ (1 << v)) == 0 for v in indices(a)):
            blockers[a] = a.bit_count()
    n = 3 * len(blocks)
    checked = 0
    for a in masks(range(n), 0, 3):
        assert hall(a) == dual(a) == branch(a)
        assert bool(hall(a)) == any(b & a == b for b in blockers)
        checked += 1
    show(name, n=n, m=len(edges), tau=tau, small_loads=checked, candidates=len(candidates),
         zero_blockers=sorted(Counter(blockers.values()).items()))
    return blockers


def chain_sharp(rank):
    triples = tuple((2 * i, 2 * i + 1, 2 * i + 2) for i in range(rank))
    blocks, connectors = incidence(triples)
    edges = blocks + connectors
    _, cost = branch_cover(edges)
    degrees = Counter(b for tri in triples for b in tri)
    load = bits(blocks[b][1] for b, d in degrees.items() if d == 1)
    assert load.bit_count() == rank + 2
    assert cost(load) == 1 and all(cost(load ^ (1 << v)) == 0 for v in indices(load))
    # Realize the incidence tree by adjoining AP leaves, then check every triple and 4-set.
    coords = dict(zip(blocks[0], (0, 1, 2), strict=True))
    pending = list(edges[1:])
    while pending:
        i = next(i for i, e in enumerate(pending) if len(set(e) & coords.keys()) == 1)
        a = next(v for v in pending[i] if v in coords)
        u, v = sorted(set(pending.pop(i)) - coords.keys())
        coords[u] = 10 * (max(coords.values()) + 1)
        coords[v] = 2 * coords[u] - coords[a]
    arithmetic(coords, edges, coords)
    show("sharp-chain", rank=rank, load=list(indices(load)), excess=1,
         L=72 - 15 * rank, coordinates=[coords[v] for v in range(len(coords))])


def is_ap(values):
    return values[0] + values[2] == 2 * values[1]


def arithmetic(vertices, edges, coords):
    assert len({coords[v] for v in vertices}) == len(vertices)
    assert {bits(s) for s in combinations(vertices, 3)
            if is_ap(sorted(coords[v] for v in s))} == set(map(bits, edges))
    assert all(len({abs(coords[a] - coords[b]) for a, b in combinations(s, 2)}) >= 5
               for s in combinations(vertices, 4))


def split_residual(vertices, edges):
    parts = {v: {v} for v in vertices}
    for e in edges:
        merged = set().union(*(parts[v] for v in e))
        for v in merged:
            parts[v] = merged
    return sorted({tuple(sorted(p)) for p in parts.values()})


def audit_host(name, vertices, edges, centers, expected):
    r = tuple(e for e in edges if not set(e) & set(centers))
    parts = split_residual(set(vertices) - set(centers), r)
    parts = [(bits(p), dual_cost(tuple(e for e in r if set(e) <= set(p)))) for p in parts]
    tr, th = sum(t for _, (t, _) in parts), branch_cover(edges)[0]
    values = []
    for size in range(len(centers) + 1):
        for omitted in combinations(centers, size):
            pairs = [tuple(v for v in e if v != c) for c in omitted for e in edges if c in e]
            routes = []
            for endpoints in product(*pairs):
                a = bits(endpoints)
                routes.append(sum(cost(a & p) for p, (_, cost) in parts))
            values.append((omitted, min(routes)))
    k = max(len(u) - cost for u, cost in values)
    assert k == len(centers) - (th - tr)
    assert [cost for _, cost in values] == expected
    p = len(vertices) - len(edges)
    w = 88 * len(vertices) + 53 * len(edges) - 300 * th
    show(name, tau_R=tr, tau_H=th, k=k, p=p, W=w, costs=values)
    return k, w


def checked_literal(path, expected, name):
    source = path.read_bytes().replace(b"\r\n", b"\n")
    assert sha256(source).hexdigest() == expected
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError(f"literal {name} not found")


def host_audits():
    here = Path(__file__).resolve().parent
    x = checked_literal(here / "verify_rs0003_joint_witness.py",
                        "22911bd0024898e9ffb8ca0a2b711d93752c4fbb76bbb87c8115fd772bba18e8",
                        "X")
    base = ((0, 1, 2), (3, 4, 5), (0, 3, 6), (1, 4, 7), (2, 5, 8))
    base += tuple(tuple(v + 9 for v in e) for e in CORE) + ((17, 18, 19), (20, 21, 22))
    base += tuple((a, b, 23 + i) for i, (a, b) in enumerate(
        ((6, 16), (7, 16), (7, 17), (8, 17), (8, 20), (6, 20))))
    positive = base + tuple((23 + i, 29 + 2 * i, 30 + 2 * i) for i in range(6))
    xc = list(x)
    for v in range(23, 29):
        u = 10 * (max(map(abs, xc)) + 1)
        xc.extend((u, 2 * u - xc[v]))
    arithmetic(range(41), positive, xc)
    assert audit_host("JW2", range(41), positive, (6, 7, 8), [0] * 7 + [1]) == (2, 680)
    nonpositive = tuple(e for e in base if 6 not in e) + ((18, 29, 30),)
    vertices = set(range(31)) - {6, 23, 28}
    u = 10 * (max(map(abs, x)) + 1)
    arithmetic(vertices, nonpositive, x + (u, 2 * u - x[18]))
    assert audit_host("JW3", vertices, nonpositive, (7, 8), [0, 1, 1, 1]) == (1, 912)
    coords = checked_literal(here / "independent_phase27_incidence.py",
                             "f6d80010ecdb5d48d49a013fd7919434ba5d1e554e71604733ffec0432293a6d",
                             "host_coords")
    blocks, cs = incidence(TREES[-1])
    history = blocks + cs + ((0, 4, 27), (1, 7, 27), (2, 8, 27))
    arithmetic(range(28), history, coords)
    assert audit_host("28-point t=1 k=0", range(28), history, (27,), [0, 1]) == (0, 312)


def main():
    for i, triples in enumerate(TREES):
        tree_audit(f"tree-{len(triples)}-{i}", triples)
    for r in range(1, 6):
        chain_sharp(r)
    all_loads("CORE8", 8, CORE)
    all_loads("EXT14", 14, EXT)
    edge = all_loads("singleton-edge", 3, ((0, 1, 2),))
    two = all_loads("two-intersecting-edges", 5, ((0, 1, 2), (0, 3, 4)))
    iso = all_loads("isolated-point", 1, ())
    # Failure in opposite directions of additive marginal shortcuts.
    assert edge(1) + edge(2) < edge(3) + edge(0)  # not submodular
    assert two(2) + two(8) > two(10) + two(0)  # not supermodular
    assert iso(1) == 1
    host_audits()
    print("RS-0003 FORCED COVER PASS")


if __name__ == "__main__":
    main()
