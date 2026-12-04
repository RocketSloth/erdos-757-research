#!/usr/bin/env python3
"""Verify short-loss envelopes and the rank-three reserve with exact fractions."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions must be enabled")

PIN = "e3cca112e19e8c570b9137063112b2d2284e41d69adb505b6da33116c0e4b9ae"


def emit(case, **kw):
    print(json.dumps({"case": case, **kw}, sort_keys=True))


def checked_helpers():
    path = Path(__file__).with_name("verify_rs0003_spoke_forcing.py")
    data = path.read_bytes().replace(b"\r\n", b"\n")
    assert sha256(data).hexdigest() == PIN
    result = {"__name__": "_pinned_spoke_forcing", "__file__": str(path)}
    exec(compile(data, str(path), "exec"), result)
    return result


def masks(vertices):
    answer = 0
    for v in vertices:
        answer |= 1 << v
    return answer


def selected_bits(n):
    while n:
        b = n & -n
        yield b
        n ^= b


def short_rows(triples):
    neighbors = tuple(map(masks, triples))
    rows = []
    for s in range(1 << len(triples)):
        nb = 0
        indices = [i for i in range(len(triples)) if s & (1 << i)]
        for i in indices:
            nb |= neighbors[i]
        short = all(sum(i != j and bool(neighbors[i] & neighbors[j])
                        for j in indices) <= 1 for i in indices)
        rows.append((s, nb, short))
    return rows


def defects(rows, hit_blocks, hit_connectors):
    options = [(s.bit_count() - (nb & ~hit_blocks).bit_count(), short)
               for s, nb, short in rows if not s & hit_connectors]
    return max(d for d, _ in options), max(d for d, short in options if short)


def audit_tree_marginals(src):
    for i, triples in enumerate(src["TREES"]):
        blocks, connectors = src["incidence"](triples)
        per_vertex = {v: masks(j for j, e in enumerate(connectors) if v in e)
                      for b in blocks for v in b}
        rows = short_rows(triples)

        def reachable(banned):
            states = {(0, 0)}
            for j, b in enumerate(blocks):
                vs = tuple(v for v in b if v != banned)
                increments = {(0, 0)}
                for size in range(1, len(vs) + 1):
                    for subset in combinations(vs, size):
                        qm = 0
                        for v in subset:
                            qm |= per_vertex[v]
                        increments.add((1 << j, qm))
                states = {(hb | d_b, hq | d_q) for hb, hq in states for d_b, d_q in increments}
            return states

        gap = {}
        for hb, hq in reachable(None):
            full, short = defects(rows, hb, hq)
            gap[hb, hq] = (full, short)
        marginals = Counter()
        degrees = Counter(j for q in triples for j in q)
        leaf_mask = masks(j for j in degrees if degrees[j] == 1)
        for j, b in enumerate(blocks):
            bb = 1 << j
            for v in b:
                for hb, hq in reachable(v):
                    before = gap[hb, hq][1]
                    after = gap[hb | bb, hq | per_vertex[v]][1]
                    derivative = after - before + bool(hb & bb)
                    assert 0 <= derivative <= 1
                    marginals[derivative] += 1
        active = [(hb, hq) for (hb, hq), (full, short) in gap.items() if full > short]
        if len(triples) == 3:
            assert leaf_mask.bit_count() >= 5
            assert all(hq == 0 and hb & leaf_mask == leaf_mask for hb, hq in active)
        emit("short-marginals", tree=i, rank=len(triples), states=len(gap),
             active=len(active), marginal_counts=sorted(marginals.items()))


def union_distribution(groups, p):
    weights = {0: F(1)}
    for group in groups:
        after = defaultdict(F)
        for a, w in weights.items():
            after[a] += w * (1 - p)
            after[a | group] += w * p
        weights = dict(after)
    assert sum(weights.values()) == 1
    return weights


def envelope(groups, cost):
    singletons = tuple(cost(g) for g in groups)
    d = tuple(g.bit_count() - c for g, c in zip(groups, singletons, strict=True))
    return sum(singletons), sum(
        max(0, min(d[a], d[b]) - (groups[a] & groups[b]).bit_count())
        for a, b in combinations(range(len(groups)), 2))


def exact_cost(src, edges):
    em = tuple(map(masks, edges))
    tau = src["cover"](tuple(sorted(em)))

    def cost(a):
        return a.bit_count() + src["cover"](tuple(sorted(e for e in em if not a & e))) - tau

    return cost


def chain_short_cost(src, chain_edges, rank):
    triples = tuple((2 * i, 2 * i + 1, 2 * i + 2) for i in range(rank))
    blocks, connectors = src["incidence"](triples)
    assert chain_edges == blocks + connectors
    bmask, qmask = tuple(map(masks, blocks)), tuple(map(masks, connectors))
    rows = short_rows(triples)
    full_cost = exact_cost(src, chain_edges)

    def cost(a):
        hb = masks(i for i, b in enumerate(bmask) if a & b)
        hq = masks(i for i, c in enumerate(qmask) if a & c)
        full, short = defects(rows, hb, hq)
        dup = a.bit_count() - hb.bit_count()
        assert full + dup == full_cost(a)
        return short + dup

    return cost, full_cost


def components(vertices, edges):
    parts = {v: {v} for v in vertices}
    for e in edges:
        joined = set().union(*(parts[v] for v in e))
        for v in joined:
            parts[v] = joined
    return sorted({tuple(sorted(p)) for p in parts.values()})


def fixture(src, rank, collide):
    x, ce, roots = src["chain"](rank)
    gx, ge = src["gadget"]()
    he, t, ports = list(ce), set(), {}
    root_label = src["ROOT"]
    for r in roots:
        start = len(x)
        label = {v: start + v - (v > root_label) for v in range(len(gx)) if v != root_label}
        label[root_label] = r
        local = src["LOCAL_CENTERS"]
        t |= src["join"](x, he, r, gx, ge)
        row_choice = {5: 9, 6: 0, 7: 1 if collide else 4}
        for c in sorted(local):
            spokes = [e for e in ge if c in e]
            picks = [row_choice[c] if e in src["ROW_SPOKES"]
                     else min(set(e) - {c}) for e in spokes]
            assert len(picks) == len(set(picks)) == 3
            assert all(v in e and v not in local for e, v in zip(spokes, picks, strict=True))
            ports[label[c]] = tuple(label[v] for v in picks)
    src["check_host"](x, he, t)
    assert set(ports) == t
    residual = [e for e in he if not set(e) & t]
    parts = components(set(range(len(x))) - t, residual)
    assert parts[0] == tuple(range(6 * rank + 3))
    data = []
    for i, part in enumerate(parts):
        vertex_mask = masks(part)
        es = tuple(e for e in residual if vertex_mask & masks(e))
        groups = [masks(vs) & vertex_mask for vs in ports.values()]
        groups = tuple(g for g in groups if g)
        if i == 0:
            short, full = chain_short_cost(src, ce, rank)
        else:
            assert len(es) == 1 and len(part) == 3
            full = short = exact_cost(src, es)
        data.append((groups, short, full))
    return data, len(t), len(x)


def check_fixture(src, rank, collide):
    data, t, n = fixture(src, rank, collide)
    stats = [envelope(groups, short) for groups, short, _ in data]
    i_total = sum(a for a, _ in stats)
    j_total = sum(b for _, b in stats)
    assert i_total == 0
    assert j_total == (rank + 2) * (rank + 1) // 2 + collide * (rank + 2)
    evaluations = {}
    for p in (F(0), F(1, 8), F(1, 3), F(1, 2), F(1)):
        e_short = F(0)
        gap = F(0)
        for (groups, short, full), (i, j) in zip(data, stats, strict=True):
            weights = union_distribution(groups, p)
            short_mean = sum(w * short(m) for m, w in weights.items())
            expected_gap = sum(w * (full(m) - short(m)) for m, w in weights.items())
            assert short_mean <= p * i + p * p * j
            # Compare the union DP with literal sponsor subsets.
            actual = defaultdict(F)
            for s in range(1 << len(groups)):
                a = 0
                for b in selected_bits(s):
                    a |= groups[b.bit_length() - 1]
                actual[a] += p ** s.bit_count() * (1 - p) ** (len(groups) - s.bit_count())
            assert dict(actual) == weights
            e_short += short_mean
            gap += expected_gap
        assert e_short == (p ** 3 if rank == 1 else 0) + collide * (rank + 2) * p * p
        assert gap == (p ** (rank + 2) if rank >= 3 else 0)
        if p == F(1, 2):
            if rank == 3:
                assert 556 - 600 * gap >= F(173, 8)
            if rank == 4:
                assert 730 - 600 * gap >= 130
        evaluations[str(p)] = [str(x) for x in (e_short, gap, p * i_total + p * p * j_total)]
    if rank == 1:
        # An actual fixed spoke routing activates a short three-sponsor
        # blocker. Every pair of its chain requests has zero cost.
        groups, c, _ = data[0]
        assert len(groups) == 3 and c(groups[0] | groups[1] | groups[2]) == 1
        assert all(c(a | b) == 0 for a, b in combinations(groups, 2))
    emit("fixed-route-host", rank=rank, collide=collide, t=t, n=n, I=i_total, J=j_total,
         expected_short_gap_envelope=evaluations)


def check_reserve():
    # Current active-rank-three test uses either one set of size <=3,
    # or two four-element sets whose intersection has size <=2.
    half = F(1, 2)
    one = max(1 - half ** s for s in range(4))
    two = max(1 - 2 * half ** 4 + half ** (8 - overlap) for overlap in range(3))
    cap = max(one, two)
    assert cap == F(57, 64)
    assert 556 - 600 * cap == F(173, 8)
    assert 730 - 600 == 130
    emit("rank-three-reserve", one_set=str(one), two_sets=str(two), cap=str(cap),
         minimum_remaining_credit=str(556 - 600 * cap))


def check_exact_nonpositive(src):
    # Two distinct leaf requests on opposite sides have individual costs
    # one, but pool at cost one. Keep this table exact, not its envelope.
    e = exact_cost(src, ((0, 1, 2), (0, 3, 4)))
    groups = (1 << 1, 1 << 3)
    p = F(1, 2)
    i, j = envelope(groups, e)
    expected = sum(w * e(a) for a, w in union_distribution(groups, p).items())
    assert (i, j, expected) == (2, 0, F(3, 4))
    emit("nonpositive-exact-control", expected=str(expected), coarse_bound=str(p * i + p * p * j))


def main():
    src = checked_helpers()
    audit_tree_marginals(src)
    check_reserve()
    for rank, collide in ((1, False), (3, False), (3, True), (4, True)):
        check_fixture(src, rank, collide)
    check_exact_nonpositive(src)
    print("RS-0003 SHORT LOSS PASS")


if __name__ == "__main__":
    main()
