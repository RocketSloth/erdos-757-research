#!/usr/bin/env python3
"""Check the exact finite premises of the scoped mixed obstruction count."""

import argparse
from itertools import combinations
import json
from pathlib import Path


def admissible(row):
    return (row["degree_capacity"] and not row["full_f7_centers"]
            and row["hereditary_failure"] is None)


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    parser.add_argument("core_control", type=Path)
    args = parser.parse_args()

    def load(stem):
        return [json.loads(line) for line in
                (args.audit / f"{stem}.jsonl").read_bytes().splitlines()]

    core = json.loads(args.core_control.read_bytes())
    assert len(core["core"]["min_covers"]) == 13
    two = [r for r in core["two_core"]["rows"]
           if not r["full_f7_centers"] and r["hall_witness"] is None]
    assert len(two) == 4 and all(r["cross"] for r in two)
    assert all({4, 12} <= {v for p in r["pairs"] for v in p} for r in two)

    low = load("core-tree-low-ranks")
    assert [r["rank"] for r in low] == [0, 1]
    assert all(not r["cross_rows"] and r["cross_obstructions"] == 0 for r in low)
    core_tree = [load("core-tree-rank2")[-1]]
    for rank, reps in ((3, ("star", "path")),
                       (4, ("block-branch", "connector-star", "connector-path"))):
        for rep in reps:
            row, = load(f"core-tree-rank{rank}-{rep}")
            assert row["representative"] == rep and row["rank"] == rank
            core_tree.append(row)
    assert [r["rank"] for r in core_tree] == [2, 3, 3, 4, 4, 4]
    for case in core_tree:
        counts_by_side = case["obstructions"]
        assert counts_by_side["cross"] == 0 and sum(counts_by_side.values()) == len(case["rows"])
        for r in case["rows"]:
            assert not all(r["component_endpoints"])
            if r["component_endpoints"][0]:
                assert r["hereditary_failure"] is not None

    direct, edge = load("direct")
    assert direct["case"] == "ext"
    pool = set()
    ext_core = []
    counts = {}
    for case in [direct, edge, *load("mixed"), load("rank2")[0]]:
        name = case["case"]
        rows = [r for r in case["rows"] if admissible(r)]
        counts[name] = sum(len(r["component_endpoints"]) == 2 and
                           all(r["component_endpoints"]) for r in rows)
        if name == "ext-core":
            # The right-hand component is CORE8 shifted by 14.
            assert sum(18 in e for e in case["residual_edges"]) == 2
            ext_core = [r for r in rows if all(r["component_endpoints"])]
            assert len(ext_core) == 4 and all(18 in r["component_endpoints"][1] for r in ext_core)
            assert all(not r["component_endpoints"][1] or r["component_endpoints"][0]
                       for r in rows)
        for r in rows:
            for i, support in enumerate(r["component_endpoints"][:2 if name == "ext-ext" else 1]):
                if support:
                    pool.add(frozenset(v-14*i for v in support))
    for rank, shapes in ((3, 2), (4, 3)):
        _, *cases, summary = load(f"rank{rank}-cross")
        assert len(cases) == shapes and all(c["rank"] == rank for c in cases)
        assert all(not any(map(admissible, c["rows"])) for c in cases)
        assert pool == set(map(frozenset, summary["all_supports"]))

    # Independent exhaustive three-multiset check for the degree-capacity cap.
    ext_edges = direct["residual_edges"]
    cap = [3 - sum(v in edge for edge in ext_edges) for v in range(14)]
    supports = sorted(map(tuple, map(sorted, pool)))
    assert len(supports) == 34
    assert min(min(s) for s in supports) >= 0 and max(max(s) for s in supports) < 14
    # Any nonempty support must consume a positive slot, so repeating it
    # three times is impossible (capacity is at most two at every vertex).
    assert all(0 < c <= 2 for c in cap)
    checked = 0
    for i, j, k in combinations(range(len(supports) + 2), 3):
        triple = [supports[i], supports[j-1], supports[k-2]]
        assert any(sum(v in s for s in triple) > cap[v] for v in range(14))
        checked += 1
    assert checked == 7140
    cross = [counts[n] for n in ("ext-edge", "ext-claw", "ext-rank2")] + [0, 0]
    assert cross == [0] * 5 and counts["ext-ext"] == 4
    print(json.dumps({"core_core_hub": 4, "core_ext_hub": 4, "core_core_rows": len(two),
                      "core_ext_rows": len(ext_core), "core_tree_templates": len(low) + len(core_tree),
                      "ext_tree_cross_survivors_by_rank": cross,
                      "ext_supports": len(supports), "ext_support_triples_rejected": checked},
                     sort_keys=True))


if __name__ == "__main__":
    main()
