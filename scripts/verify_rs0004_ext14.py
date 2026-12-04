#!/usr/bin/env python3
"""Exact labeled EXT14 one-center census; Python standard library only."""

import argparse
from collections import Counter
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path
import runpy


CORE = ((0, 1, 2), (2, 3, 4), (1, 4, 5), (3, 5, 6), (0, 6, 7))
EXT = CORE + ((7, 8, 9), (8, 10, 11), (9, 12, 13))
EDGE = ((0, 1, 2),)
CLAW = ((0, 3, 6), (0, 1, 2), (3, 4, 5), (6, 7, 8))
CASES = {
    "ext": ((14, EXT),),
    "ext-edge": ((14, EXT), (3, EDGE)),
    "ext-core": ((14, EXT), (8, CORE)),
    "ext-ext": ((14, EXT), (14, EXT)),
    "ext-claw": ((14, EXT), (9, CLAW)),
}


def bits(vs):
    return sum(1 << v for v in vs)


def covers(n, edges):
    em = tuple(map(bits, edges))
    for k in range(n + 1):
        hits = [c for c in combinations(range(n), k) for cm in (bits(c),)
                if all(cm & e for e in em)]
        if hits:
            return hits
    raise AssertionError("all vertices form a cover")


def masks_for_pairs(pairs, component_covers, vertex_component):
    # Each endpoint may be covered by the same local witness as other endpoints.
    # The full Cartesian product is represented as a bitset indexed by witnesses.
    seen = [0] * len(vertex_component)
    for mask_index, cs in enumerate(product(*component_covers)):
        for v in sum(cs, ()):
            seen[v] |= 1 << mask_index
    return {p: seen[p[0]] | seen[p[1]] for p in pairs}


def f7_stars(edges):
    result = set()
    em = set(map(bits, edges))
    for v in sorted(set().union(*map(set, edges))):
        star = [bits(e) ^ (1 << v) for e in edges if v in e]
        for ps in combinations(star, 3):
            u = sum(ps)
            assert u.bit_count() == 6  # All callers supply a linear host.
            if any(e & u == e and all(e & p for p in ps) and u ^ e in em for e in em):
                result.add(v)
    return sorted(result)


def f7_five_edges(edges):
    # Independent recognition using the (3,2,2,2,2,2,2) degree signature.
    out = set()
    for sub in combinations(edges, 5):
        d = Counter(sum(sub, ()))
        if sorted(d.values()) == [2] * 6 + [3]:
            out.update(v for v, degree in d.items() if degree == 3)
    return sorted(out)


def hereditary_failure(edges):
    # Some vertex set fails iff some nonempty edge family has small union.
    states = {(0, 0)}
    for e in map(bits, edges):
        new = {(u | e, c + 1) for u, c in states}
        bad = sorted(u for u, c in new if c > u.bit_count() - 2)
        if bad:
            return [v for v in range(bad[0].bit_length()) if bad[0] & (1 << v)]
        states.update(new)
    return None


def independent_hereditary(n, edges):
    em = tuple(map(bits, edges))
    return not any(sum(e & s == e for e in em) > s.bit_count() - 2
                   for s in range(1 << n) if s.bit_count() >= 2)


def routing_hit(ps, local_covers, vertex_component):
    for choices in product(*ps):
        demands = [set() for _ in local_covers]
        for v in choices:
            demands[vertex_component[v]].add(v)
        if all(any(a <= c for c in cs) for a, cs in zip(demands, local_covers, strict=True)):
            return True
    return False


def pairings(vs):
    if not vs:
        yield ()
        return
    for i, b in enumerate(vs[1:], 1):
        for tail in pairings(vs[1:i] + vs[i+1:]):
            yield ((vs[0], b),) + tail


def independently_check_small(n, pairs, local_covers, index, obs, full_n):
    if n > 17:
        return
    obstruction_set = {tuple(map(tuple, r["pairs"])) for r in obs}
    seen = 0
    for supp in combinations(range(n), 6):
        for ps in pairings(supp):
            if all(p in pairs for p in ps):
                seen += 1
                assert (ps in obstruction_set) == (not routing_hit(ps, local_covers, index))
    assert seen == full_n


@cache
def kernel_solver():
    return runpy.run_path(str(Path(__file__).with_name("audit_rs0002_core8.py")))


@cache
def viable(n, edges):
    k = kernel_solver()
    return tuple(md for md in k["oriented"](edges)
                 if k["arithmetic_failure"](k["quotient"](n, edges, md), md) is None)


def arithmetic(parts, es, star, n, budget):
    k = kernel_solver()
    orientations = []
    offset = 0
    for size, edges in parts:
        orientations.append([tuple(v + offset for v in m) for m in viable(size, edges)])
        offset += size
    failures = Counter()
    for choices in product(*orientations):
        mid0 = sum(choices, ())
        for tail in k["oriented"](star, mid0):
            if sum(failures.values()) == budget:
                return {"status": "undecided", "tried": budget, "failures": dict(failures)}
            mid = mid0 + tail
            result = k["realize"](n, es + star, [mid])
            if "witness" in result:
                x = result["witness"]["x"]
                actual = set()
                for a, b, c in combinations(range(n), 3):
                    i, j, l = sorted((a, b, c), key=x.__getitem__)
                    if x[i] + x[l] == 2*x[j]:
                        actual.add(((a, b, c), j))
                assert actual == set(zip(es + star, mid, strict=True))
                assert len({x[i]+x[j] for i, j in combinations(range(n), 2)}) == n*(n-1)//2
                return {"status": "integer", "tried": 1 + sum(failures.values()),
                        "failures": dict(failures), **result["witness"]}
            failures.update(result["none"])
    return {"status": "impossible", "tried": sum(failures.values()), "failures": dict(failures)}


def census(name, budget):
    parts = CASES[name]
    n = 0
    edges, local, index = (), [], []
    for i, (size, es) in enumerate(parts):
        local.append([tuple(v + n for v in c) for c in covers(size, es)])
        index.extend([i] * size)
        edges += tuple(tuple(v + n for v in e) for e in es)
        n += size
    local_sets = [tuple(map(set, cs)) for cs in local]
    used = {p for e in edges for p in combinations(e, 2)}
    deg = Counter(sum(edges, ()))
    free = [p for p in combinations(range(n), 2) if p not in used]
    pm = tuple(map(bits, free))
    hit = masks_for_pairs(free, local, index)
    hits = [hit[p] for p in free]
    count = 0
    rows = []
    for i, j in combinations(range(len(free)), 2):
        if pm[i] & pm[j]:
            continue
        u = pm[i] | pm[j]
        ij_hit = hits[i] & hits[j]
        for l in range(j+1, len(free)):
            if u & pm[l]:
                continue
            count += 1
            if ij_hit & hits[l]:
                continue
            ps = (free[i], free[j], free[l])
            assert not routing_hit(ps, local_sets, index)
            support = sum(ps, ())
            star = tuple((*p, n) for p in ps)
            host = edges + star
            assert all(len(set(e) & set(f)) <= 1 for e, f in combinations(host, 2))
            f7 = f7_stars(host)
            assert f7 == f7_five_edges(host)
            hall = hereditary_failure(host)
            if n <= 17:
                assert (hall is None) == independent_hereditary(n+1, host)
            capacity = all(deg[v] < 3 for v in support)
            row = {"pairs": ps, "component_endpoints": [sorted(v for v in support if index[v] == a)
                                                       for a in range(len(parts))],
                   "center_f7": n in f7, "full_f7_centers": f7,
                   "hereditary_failure": hall, "degree_capacity": capacity}
            if capacity and not f7 and hall is None:
                row["arithmetic"] = arithmetic(parts, edges, star, n+1, budget)
            rows.append(row)
    independently_check_small(n, set(free), local_sets, index, rows, count)
    joint = Counter((r["degree_capacity"], r["center_f7"], bool(r["full_f7_centers"]),
                     r["hereditary_failure"] is not None) for r in rows)
    return {"case": name, "n_residual": n, "residual_edges": edges, "min_covers_by_component": local,
            "free_pairs": free, "disjoint_triples": count, "obstructions": len(rows),
            "filter_counts_degree_centerF7_fullF7_hereditaryFailure": [[*k, v] for k, v in sorted(joint.items())],
            "arithmetic_status": dict(Counter(r["arithmetic"]["status"] for r in rows if "arithmetic" in r)),
            "orientation_budget_per_survivor": budget, "rows": rows}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="+", choices=list(CASES))
    parser.add_argument("--orientation-budget", type=int, default=128)
    args = parser.parse_args()
    if args.orientation_budget < 0:
        parser.error("budget must be nonnegative")
    for case in args.cases:
        print(json.dumps(census(case, args.orientation_budget), sort_keys=True))


if __name__ == "__main__":
    main()
