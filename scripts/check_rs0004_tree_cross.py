#!/usr/bin/env python3
"""Exhaust labeled EXT14/saturated-tree cross obstructions without cover products."""

import argparse
from collections import Counter
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path
import runpy


def hereditary_by_matching(n, edges):
    """Hall certificate after forbidding each choice of two vertices."""
    for banned in combinations(range(n), 2):
        used = {}
        for root in range(len(edges)):
            reach = set(banned)

            def augment(i):
                for v in edges[i]:
                    if v in reach:
                        continue
                    reach.add(v)
                    if v not in used or augment(used[v]):
                        used[v] = i
                        return True
                return False

            if not augment(root):
                assert sum(set(e) <= reach for e in edges) > len(reach) - 2
                return sorted(reach)
    return None


def cross_census(src, tree, blocks, connectors):
    a = 14
    n = a + 3 * len(blocks)
    bits = src["bits"]
    ext = src["EXT"]
    edges = ext + tuple(tuple(v+a for v in e) for e in tree)
    covers = [src["covers"](a, ext),
              [tuple(v+a for v in c) for c in product(*blocks)
               if all(any(v in c for v in e) for e in connectors)]]
    assert all(covers)
    vm = [0] * n
    for cs in covers:
        for i, c in enumerate(cs):
            for v in c:
                vm[v] |= 1 << i
    assert all(vm)

    @cache
    def supported(side, demand):
        vs = range(a) if side == 0 else range(a, n)
        m = (1 << len(covers[side])) - 1
        for v in demand:
            m &= vm[v]
        if not m:
            return 0
        return bits(v for v in vs if m & vm[v])

    used = {p for e in edges for p in combinations(e, 2)}
    free = [p for p in combinations(range(n), 2) if p not in used]
    pm = list(map(bits, free))
    incident = [bits(i for i, p in enumerate(free) if v in p) for v in range(n)]
    left = bits(i for i, p in enumerate(free) if p[-1] < a)
    right = bits(i for i, p in enumerate(free) if p[0] >= a)
    pair_all = (1 << len(free)) - 1
    vertex_all = (1 << n) - 1
    d = Counter(sum(edges, ()))

    @cache
    def forbidden(missing):
        # A pair is forbidden iff both endpoints are missing.
        return bits(i for i, mask in enumerate(pm) if missing & mask == mask) if missing else 0

    count = 0
    rows = []
    for i, j in combinations(range(len(free)), 2):
        if pm[i] & pm[j]:
            continue
        p, q = free[i], free[j]
        tail = pair_all ^ ((1 << (j+1)) - 1)
        tail &= ~(incident[p[0]] | incident[p[1]] | incident[q[0]] | incident[q[1]])
        if q[-1] < a:  # Both preceding pairs entirely left (lexicographic order).
            if p[-1] < a:
                tail &= ~left
        elif p[0] >= a:
            tail &= ~right
        if not tail:
            continue
        count += tail.bit_count()
        possible = 0
        for u, v in product(p, q):
            l = tuple(sorted(x for x in (u, v) if x < a))
            r = tuple(sorted(x for x in (u, v) if x >= a))
            lm, rm = supported(0, l), supported(1, r)
            if lm and rm:
                possible |= lm | rm
            if possible == vertex_all:
                break
        bad = tail & forbidden(vertex_all ^ possible)
        while bad:
            low = bad & -bad
            ps = (p, q, free[low.bit_length()-1])
            bad ^= low
            support = sum(ps, ())
            host = edges + tuple((*pair, n) for pair in ps)
            f7 = src["f7_stars"](host)
            assert f7 == src["f7_five_edges"](host)
            rows.append({"pairs": ps,
                         "component_endpoints": [sorted(v for v in support if v < a),
                                                 sorted(v for v in support if v >= a)],
                         "center_f7": n in f7, "full_f7_centers": f7,
                         "hereditary_failure": hereditary_by_matching(n+1, host),
                         "degree_capacity": all(d[v] < 3 for v in support)})
    counts = Counter((r["degree_capacity"], r["center_f7"], bool(r["full_f7_centers"]),
                      r["hereditary_failure"] is not None) for r in rows)
    return {"n": n, "min_covers": list(map(len, covers)), "free_pairs": len(free),
            "cross_triples": count, "cross_obstructions": len(rows),
            "filters": [[*k, v] for k, v in sorted(counts.items())], "rows": rows}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    parser.add_argument("rank", type=int, choices=[3, 4])
    args = parser.parse_args()
    here = Path(__file__).parent
    src = runpy.run_path(str(here / "verify_rs0004_ext14.py"))
    trees = runpy.run_path(str(here / "verify_rs0001_incidence_trees.py"))
    cap = runpy.run_path(str(here / "check_rs0004_capacity.py"))
    levels = list(trees["census"](args.rank))
    rank2 = json.loads((args.audit / "rank2.jsonl").read_bytes().splitlines()[0])
    prior = [json.loads(line) for name in ("direct.jsonl", "mixed.jsonl")
             for line in (args.audit / name).read_bytes().splitlines()] + [rank2]
    pool = set()
    for case in prior:
        for row in case["rows"]:
            if "arithmetic" in row:
                for i, ep in enumerate(row["component_endpoints"][:2 if case["case"] == "ext-ext" else 1]):
                    if ep:
                        pool.add(frozenset(v-14*i for v in ep))
    if args.rank == 4:
        earlier = [json.loads(x) for x in (args.audit / "rank3-cross.jsonl").read_bytes().splitlines()]
        pool.update(map(frozenset, earlier[-1]["all_supports"]))

    def run(rank, template):
        b, c = trees["expand"](template)
        row = cross_census(src, b+c, b, c)
        return {"rank": rank, "connectors": template, **row}

    template, = levels[2].values()
    check = json.loads(json.dumps(run(2, template)))
    expected = [{k: v for k, v in row.items() if k != "arithmetic"}
                for row in rank2["rows"] if all(row["component_endpoints"])]
    def comparable(rows):
        # A violating vertex set need not equal the prior algorithm's witness.
        return [{**r, "hereditary_failure": r["hereditary_failure"] is not None} for r in rows]

    assert comparable(check["rows"]) == comparable(expected)
    assert check["free_pairs"] == len(rank2["free_pairs"])
    assert check["min_covers"] == list(map(len, rank2["min_covers_by_component"]))
    internal = sum(sum(not ((p & q) | (p & r) | (q & r))
                       for p, q, r in combinations([src["bits"](p) for p in rank2["free_pairs"]
                                                    if side(p)], 3))
                   for side in (lambda p: p[1] < 14, lambda p: p[0] >= 14))
    assert check["cross_triples"] == rank2["disjoint_triples"] - internal
    print(json.dumps({"rank2_exact_cross_check": check["cross_triples"],
                      "obstructions": len(expected), "internal_triples": internal}, sort_keys=True))

    for template in levels[args.rank].values():
        row = run(args.rank, template)
        survivors = [r for r in row["rows"] if r["degree_capacity"] and
                     not r["full_f7_centers"] and r["hereditary_failure"] is None]
        pool.update(frozenset(r["component_endpoints"][0]) for r in survivors)
        print(json.dumps({**row, "admissible_cross": len(survivors),
                          "arithmetic_tested": 0}, sort_keys=True))
    d = Counter(sum(src["EXT"], ()))
    ordered = sorted(pool, key=src["bits"])
    print(json.dumps({"all_supports": [sorted(p) for p in ordered],
                      "packing": cap["pack"](tuple(3-d[v] for v in range(14)), ordered)}, sort_keys=True))


if __name__ == "__main__":
    main()
