#!/usr/bin/env python3
"""Saturated-tree two-pair interfaces and EXT14 with isolated endpoints."""

import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import runpy


def tree_interfaces(scripts):
    p = runpy.run_path(str(scripts / "verify_rs0001_incidence_trees.py"))
    counts = []
    for r, reps in enumerate(p["census"](4)):
        counts.append(len(reps))
        for connectors in reps.values():
            blocks, expanded = p["expand"](connectors)
            n = 3 * len(blocks)
            # One point per pairwise disjoint block is a lower bound.
            # A product choice hitting every connector attains that bound.
            vm = [0] * n
            k = 0
            for c in product(*blocks):
                if all(any(v in c for v in e) for e in expanded):
                    for v in c:
                        vm[v] |= 1 << k
                    k += 1
            assert k and all(vm)
            pairs = [(a, b) for a, b in combinations(range(n), 2)
                     if not any(a in e and b in e for e in blocks + expanded)]
            tested = 0
            failures = []
            for p1, p2 in combinations(pairs, 2):
                if set(p1).isdisjoint(p2):
                    tested += 1
                    if not (vm[p1[0]] | vm[p1[1]]) & (vm[p2[0]] | vm[p2[1]]):
                        failures.append((p1, p2))
            print(json.dumps({"rank": r, "connectors": connectors, "minimum_covers": k,
                              "free_pairs": len(pairs), "disjoint_pair_tests": tested,
                              "two_pair_failures": failures}, sort_keys=True))
    assert counts == [1, 1, 1, 2, 3]


def isolated_ports(scripts, audit):
    p = runpy.run_path(str(scripts / "verify_rs0004_ext14.py"))
    d, = [r for line in (audit / "direct.jsonl").read_bytes().splitlines()
          if (r := json.loads(line))["case"] == "ext"]
    seed = next(row["arithmetic"]["x"] for row in d["rows"]
                if row.get("arithmetic", {}).get("status") == "integer")
    # Restrict the existing local realization to EXT14.
    x = [v - min(seed[:14]) for v in seed[:14]]
    edges = list(p["EXT"])
    deg = Counter(sum(edges, ()))
    starts = [v for v in range(14) for _ in range(3 - deg[v])]
    centers = set()

    def leaf(u):
        i = len(x)
        t = 10 * (max(x) + 1)
        x.extend((t, 2*t-x[u]))
        edges.append((u, i, i+1))
        return i

    for v in starts:
        c = leaf(v)
        centers.add(c)
        leaf(c)
        leaf(c)
    assert len(centers) == 18
    assert all(len(centers.intersection(e)) <= 1 for e in edges)
    degrees = Counter(sum(edges, ()))
    assert max(degrees.values()) == 3 and all(degrees[c] == 3 for c in centers)
    assert len(set(x)) == len(x)
    assert len({a+b for a, b in combinations(x, 2)}) == len(x)*(len(x)-1)//2
    assert all(len(set(e) & set(f)) <= 1 for e, f in combinations(edges, 2))
    actual = set()
    mids = []
    for tri in combinations(range(len(x)), 3):
        a, b, c = sorted(tri, key=x.__getitem__)
        if x[a] + x[c] == 2*x[b]:
            actual.add(tri)
            mids.append(b)
    assert actual == set(edges) and len(mids) == len(set(mids))
    assert not p["f7_stars"](tuple(edges))
    residual = tuple(e for e in edges if not centers.intersection(e))
    assert residual == p["EXT"]
    assert all(any(e[0] == c and min(e[1:]) >= 14 and not centers.intersection(e[1:])
                   for e in edges) for c in centers)
    print(json.dumps({"isolate_example": {"vertices": len(x), "edges": len(edges),
                      "centers": sorted(centers), "distinct_pair_of_isolates_per_center": True,
                      "isolates_in_residual": len(x) - 14 - len(centers),
                      "coordinates": x, "ap_edges": edges}}, sort_keys=True))


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    scripts = Path(__file__).parent
    tree_interfaces(scripts)
    isolated_ports(scripts, args.audit)


if __name__ == "__main__":
    main()
