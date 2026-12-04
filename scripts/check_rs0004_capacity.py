#!/usr/bin/env python3
"""Exact attachment-incidence packing for the recorded RS-0004 domain."""

import argparse
from collections import Counter
from functools import cache
from itertools import combinations
import json
from pathlib import Path

SIZES = {"ext": (14,), "ext-edge": (14, 3), "ext-core": (14, 8),
         "ext-ext": (14, 14), "ext-claw": (14, 9)}


def masks(supports):
    return tuple(sorted(sum(1 << v for v in s) for s in supports))


def interface(vertices, edges, covers):
    cs = list(map(set, covers))
    assert set.union(*cs) == vertices
    pairs = [p for p in map(set, combinations(sorted(vertices), 2))
             if not any(p <= e for e in edges)]
    disjoint = [(p, q) for p, q in combinations(pairs, 2) if not p & q]
    assert all(any(c & p and c & q for c in cs) for p, q in disjoint)
    return {"vertices_supported": len(vertices), "two_free_pair_tests": len(disjoint)}


def pack(cap, supports):
    # Any support containing another is dominated for the capacity relaxation.
    minimal = tuple(p for p in supports if not any(q < p for q in supports))

    @cache
    def best(left):
        ans = ()
        for p in minimal:
            if all(left[v] for v in p):
                tail = best(tuple(c - (v in p) for v, c in enumerate(left)))
                if 1 + len(tail) > len(ans):
                    ans = (tuple(sorted(p)), *tail)
        return ans

    witness = best(cap)
    small = []
    for k in range(len(cap) + 1):
        for s in combinations(range(len(cap)), k):
            if all(set(s) & p for p in minimal):
                small.append((sum(cap[v] for v in s), s))
    return {"patterns": len(supports), "inclusion_minimal": len(minimal),
            "relaxed_cap": len(witness), "packing": witness,
            "minimum_weight_hitting_set": min(small)}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    pool, internal = set(), set()
    cap = ()
    interfaces = {}
    for file in ("direct.jsonl", "mixed.jsonl"):
        for line in (args.audit / file).read_bytes().splitlines():
            case = json.loads(line)
            d = Counter(v for e in case["residual_edges"] for v in e)
            offset = 0
            for size, cs in zip(SIZES[case["case"]], case["min_covers_by_component"], strict=True):
                vertices = set(range(offset, offset + size))
                offset += size
                es = [set(e) for e in case["residual_edges"] if set(e) & vertices]
                assert all(e <= vertices for e in es)
                name = str(len(vertices))
                result = interface(vertices, es, cs)
                if name in interfaces:
                    assert interfaces[name] == result
                interfaces[name] = result
            local = tuple(3 - d[v] for v in range(14))
            if cap:
                assert local == cap
            cap = local
            ext_components = 2 if case["case"] == "ext-ext" else 1
            cross = 0
            hist = Counter()
            # Include undecided rows: capacity exclusion must not depend on
            # dropping any arithmetically unresolved candidate.
            for row in case["rows"]:
                if "arithmetic" not in row:
                    continue
                assert row["degree_capacity"] and not row["full_f7_centers"]
                assert row["hereditary_failure"] is None
                supports = row["component_endpoints"]
                cross += sum(bool(s) for s in supports) == 2
                hist[tuple(map(len, supports))] += 1
                for i, support in enumerate(supports[:ext_components]):
                    if support:
                        pool.add(frozenset(v - 14*i for v in support))
                if case["case"] == "ext":
                    internal.add(frozenset(supports[0]))
            print(json.dumps({"case": case["case"], "surviving_cross": cross,
                              "endpoint_count_histogram": sorted(hist.items())}, sort_keys=True))

    def ordered(ps):
        return sorted(ps, key=lambda p: masks([p])[0])

    print(json.dumps({"cap": cap, "internal_only": pack(cap, ordered(internal)),
                      "pooled": pack(cap, ordered(pool)), "hall_interfaces": interfaces}, sort_keys=True))


if __name__ == "__main__":
    main()
