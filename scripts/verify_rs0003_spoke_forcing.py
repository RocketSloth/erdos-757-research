#!/usr/bin/env python3
"""RS-0003: integer AP hosts and a bounded Hall-deficit census; no writes."""

from collections import Counter
from functools import cache
from itertools import combinations, product
import json

if not __debug__:
    raise SystemExit("Assertions must be enabled")

ROWS = ((0, 1, 8), (2, 3, 4))
ROW_SPOKES = ((2, 5, 9), (0, 3, 6), (1, 4, 7))
SEED = (-193, -629, -711, -83, -1339, 9, 27, 81, 243, 729)
LOCAL_CENTERS = frozenset((5, 6, 7))
ROOT = 9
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


def emit(case, **kw):
    print(json.dumps({"case": case, **kw}, sort_keys=True))


def mask(vertices):
    out = 0
    for v in vertices:
        out |= 1 << v
    return out


def bits(n):
    while n:
        bit = n & -n
        yield bit
        n ^= bit


def arithmetic(values, edges):
    """Pair sums are injective; APs and their middles are checked exactly."""
    assert len(set(values)) == len(values)
    by_value = {x: i for i, x in enumerate(values)}
    sums, aps = set(), {}
    for i, j in combinations(range(len(values)), 2):
        s = values[i] + values[j]
        assert s not in sums
        sums.add(s)
        if s % 2 == 0 and s // 2 in by_value:
            midpoint = by_value[s // 2]
            assert midpoint not in aps
            aps[midpoint] = tuple(sorted((i, j, midpoint)))
    assert set(aps.values()) == {tuple(sorted(e)) for e in edges}
    return aps


def check_host(values, edges, centers):
    mids = arithmetic(values, edges)
    em = tuple(map(mask, edges))
    cm = mask(centers)
    assert len(set(em)) == len(edges)
    assert all(e.bit_count() == 3 and (e & cm).bit_count() <= 1 for e in em)
    assert all((a & b).bit_count() <= 1 for a, b in combinations(em, 2))
    degrees = Counter(v for e in edges for v in e)
    assert len(degrees) == len(values) and max(degrees.values()) == 3
    assert {v for v in degrees if degrees[v] == 3} == set(centers)
    seen = 1
    while True:
        new = seen
        for e in em:
            if e & seen:
                new |= e
        if new == seen:
            break
        seen = new
    assert seen.bit_count() == len(values)
    # In a linear 3-graph F7 is a degree-three star and two
    # complementary transversals of its disjoint endpoint pairs.
    for v in sorted(centers):
        vb = 1 << v
        pairs = tuple(e ^ vb for e in em if e & vb)
        assert len(pairs) == 3
        union = pairs[0] | pairs[1] | pairs[2]
        for e in em:
            if all((e & p).bit_count() == 1 for p in pairs):
                assert (union ^ e) not in em
    # Midpoint injection implies the hereditary count: no midpoint
    # of a contained edge can be an extreme point of the subset.
    assert len(mids) == len(edges)


def leaf(values, edges, old):
    u = 10 * (max(map(abs, values)) + 1)
    i = len(values)
    values.extend((u, 2 * u - values[old]))
    edges.append((old, i, i + 1))
    return i, i + 1


def gadget():
    x, e = list(SEED), list(ROWS + ROW_SPOKES)
    arithmetic(x, e)
    for c in sorted(LOCAL_CENTERS):
        for _ in range(2):
            u, v = leaf(x, e, c)
            leaf(x, e, u)
            leaf(x, e, v)
    assert len(x) == 46 and len(e) == 23
    check_host(x, e, LOCAL_CENTERS)
    assert ROOT not in arithmetic(x, e)
    return x, tuple(e)


def incidence(triples):
    blocks = tuple(tuple(range(3 * b, 3 * b + 3)) for b in range(2 * len(triples) + 1))
    used = Counter()
    connectors = []
    for tri in triples:
        connectors.append(tuple(blocks[b][used[b]] for b in tri))
        used.update(tri)
    return blocks, tuple(connectors)


def chain(r):
    triples = tuple((2 * i, 2 * i + 1, 2 * i + 2) for i in range(r))
    blocks, connectors = incidence(triples)
    pending = list(blocks[1:] + connectors)
    values = {0: 0, 1: 1, 2: 2}
    while pending:
        i = next(i for i, e in enumerate(pending) if len(set(e) & values.keys()) == 1)
        e = pending.pop(i)
        old = next(v for v in e if v in values)
        u, v = sorted(set(e) - values.keys())
        values[u] = 10 * (max(values.values()) + 1)
        values[v] = 2 * values[u] - values[old]
    d = Counter(b for e in triples for b in e)
    roots = tuple(blocks[b][2] for b in sorted(d) if d[b] == 1)
    x = [values[v] for v in range(len(values))]
    assert len(roots) == r + 2
    assert not set(roots) & arithmetic(x, blocks + connectors).keys()
    return x, blocks + connectors, roots


def join(values, edges, old_root, gx, ge):
    scale = 8 * max(abs(x - values[old_root]) for x in values) + 1
    locations = {ROOT: old_root}
    for v, a in enumerate(gx):
        if v != ROOT:
            locations[v] = len(values)
            values.append(values[old_root] + scale * (a - gx[ROOT]))
    edges.extend(tuple(locations[v] for v in e) for e in ge)
    return {locations[c] for c in LOCAL_CENTERS}


@cache
def cover(edges):
    """Branch on an uncovered edge; factor disjoint subfamilies."""
    if not edges:
        return 0
    assert edges[0] != 0
    touched = edges[0]
    while True:
        union = touched
        for e in edges:
            if e & touched:
                union |= e
        if union == touched:
            break
        touched = union
    rest = tuple(e for e in edges if not e & touched)
    if rest:
        return cover(tuple(e for e in edges if e & touched)) + cover(rest)
    first = min(edges, key=lambda a: (a.bit_count(), -sum(bool(a & b) for b in edges)))
    return 1 + min(cover(tuple(e for e in edges if not e & v)) for v in bits(first))


def constrained(edges, take, ban):
    remaining = tuple(sorted({e & ~ban for e in edges if not e & take}))
    if remaining and remaining[0] == 0:
        return None
    return take.bit_count() + cover(remaining)


def local_cover(ge, root_present, omitted):
    # omitted=None: direct host cover. Otherwise count only residual
    # vertices, and require the spokes of the named omitted centers.
    root = 1 << ROOT
    ban = 0 if root_present else root
    if omitted is not None:
        keep = LOCAL_CENTERS - omitted
        ge = [e for e in ge if not set(e) & keep]
        ban |= mask(LOCAL_CENTERS)
    want = constrained(tuple(map(mask, ge)), root if root_present else 0, ban)
    return None if want is None else want - root_present


def arithmetic_host(r, gx, ge):
    x, ce, roots = chain(r)
    rootmask = mask(roots)
    triples = tuple(mask((2 * i, 2 * i + 1, 2 * i + 2)) for i in range(r))
    hit_blocks = mask(v // 3 for v in roots)
    assert all(not e & rootmask for e in map(mask, ce[2 * r + 1:]))
    assert all((nb & ~hit_blocks).bit_count() >= 1 for nb in triples)
    assert all(((a | b) & ~hit_blocks).bit_count() >= 2
               for a, b in combinations(triples, 2) if a & b)
    he, t = list(ce), set()
    for root in roots:
        t |= join(x, he, root, gx, ge)
    check_host(x, he, t)
    assert len(x) == 6 * r + 3 + 45 * len(roots)
    assert len(he) == 3 * r + 1 + 23 * len(roots)
    # Cost for every possible exact pattern on the separator vertices,
    # independently via hyperedge branching on each side.
    chain_table = {}
    cm = tuple(map(mask, ce))
    for choices in product((0, 1), repeat=len(roots)):
        taken = mask(root for root, choice in zip(roots, choices, strict=True) if choice)
        chain_table[choices] = constrained(cm, taken, rootmask ^ taken)
    special = (None, frozenset(), LOCAL_CENTERS) + tuple(
        LOCAL_CENTERS - {v} for v in sorted(LOCAL_CENTERS))
    profiles = {u: tuple(local_cover(ge, z, u) for z in (0, 1)) for u in special}
    assert profiles[None] == (15, 14)
    assert profiles[frozenset()] == (14, 14)
    assert profiles[LOCAL_CENTERS] == (15, 14)
    assert all(profiles[u] == (14, 14) for u in special[3:])

    def stitched(omitted_by_gadget):
        return min(c + sum(profiles[u][z] for u, z in
                           zip(omitted_by_gadget, choices, strict=True))
                   for choices, c in chain_table.items() if c is not None)

    q, n, m = len(roots), len(x), len(he)
    tau_r = stitched((frozenset(),) * q)
    tau_h = stitched((None,) * q)
    skip_all = stitched((LOCAL_CENTERS,) * q) - tau_r
    proper = Counter()
    for g in range(q):
        for u in special[3:]:
            states = [LOCAL_CENTERS] * q
            states[g] = u
            proper[stitched(states) - tau_r] += 1
    left = constrained(cm, rootmask, 0)
    assert left == (2 * r + 1) + 1
    assert all(constrained(cm, rootmask ^ v, 0) == 2 * r + 1 for v in bits(rootmask))
    assert tau_r == 2 * r + 1 + 14 * q and tau_h == tau_r + 1
    assert skip_all == 1 and proper == {0: 3 * q}
    assert len(t) == 3 * q
    w = 88 * n + 53 * m - 300 * tau_h
    assert (n, m, len(t), tau_r, tau_h, w) == (
        (246, 125, 15, 77, 78, 4873) if r == 3 else (297, 151, 18, 93, 94, 5939))
    emit("spoke-host", rank=r, n=n, m=m, t=len(t), tau_R=tau_r, tau_H=tau_h,
         k=len(t) - (tau_h - tau_r), k_short=len(t), W=w,
         roots=roots, largest_coordinate_digits=max(len(str(abs(a))) for a in x),
         all_centers_excess=skip_all, one_center_kept_excess=sorted(proper.items()),
         separator_states=len(chain_table), exact_pairs=n * (n - 1) // 2)


def state_census(triples, index):
    blocks, cs = incidence(triples)
    r = len(cs)
    ns = tuple(mask(e) for e in triples)
    bmask, qmask = tuple(map(mask, blocks)), tuple(map(mask, cs))
    # Choose any nonempty subset of each block (or none). Retain exactly
    # the set of occupied blocks and hit connectors; these determine delta.
    states = {(0, 0)}
    for j, b in enumerate(blocks):
        increments = set()
        for m in range(1 << len(b)):
            chosen = mask(v for k, v in enumerate(b) if m & (1 << k))
            increments.add((1 << j if m else 0,
                            mask(i for i, q in enumerate(qmask) if q & chosen)))
        states = {(h | dh, q | dq) for h, q in states for dh, dq in increments}
    rows = []
    for chosen in range(1 << r):
        ij = [i for i in range(r) if chosen & (1 << i)]
        neighbors = 0
        for i in ij:
            neighbors |= ns[i]
        # A connected component of >=3 connectors has a path of length
        # two (allowing a triangle); detect it in the chosen projection.
        short = all(sum(i != j and bool(ns[i] & ns[j]) for j in ij) <= 1 for i in ij)
        rows.append((chosen, neighbors, short))
    deltas, strict_zero = Counter(), 0
    for hb, hq in states:
        eligible = [(s.bit_count() - (n & ~hb).bit_count(), short)
                    for s, n, short in rows if not s & hq]
        full = max(v for v, _ in eligible)
        short = max(v for v, valid in eligible if valid)
        unhit = tuple(sorted([b for i, b in enumerate(bmask) if not hb & (1 << i)]
                             + [e for i, e in enumerate(qmask) if not hq & (1 << i)]))
        assert full == cover(unhit) - (len(blocks) - hb.bit_count())
        assert 0 <= full - short <= (r >= 3)
        deltas[full - short] += 1
        strict_zero += (full == 1 and short == 0)
    emit("Hall-states", tree=index, rank=r, states=len(states),
         full_minus_short=sorted(deltas.items()), strict_from_zero=strict_zero)


def failed_completions():
    fixed = (-556518, 1724982, -582648, -1165308, 12, 792, 52272, 3449952)
    failures = []
    for spare, root in product((-2838018, 4006482), (-1166088, -290928)):
        vals = fixed + (spare, root)
        assert {e for e in combinations(range(10), 3)
                if (lambda q: q[0] + q[2] == 2 * q[1])(sorted(vals[v] for v in e))
                } == {tuple(sorted(e)) for e in ROWS + ROW_SPOKES}
        bad = next(s for s in combinations(range(10), 4)
                   if len({abs(vals[a] - vals[b]) for a, b in combinations(s, 2)}) < 5)
        failures.append((spare, root, bad))
    emit("failed-JW2-completions", bad_four_sets=failures)


def main():
    failed_completions()
    gx, ge = gadget()
    for i, triples in enumerate(TREES):
        state_census(triples, i)
    for r in (3, 4):
        arithmetic_host(r, gx, ge)
    print("RS-0003 SPOKE FORCING PASS")


if __name__ == "__main__":
    main()
