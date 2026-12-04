#!/usr/bin/env python3
"""Extend the labeled EXT14 census to the unique rank-two saturated tree."""

import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    root = Path(__file__).parent
    src = runpy.run_path(str(root / "verify_rs0004_ext14.py"))
    trees = runpy.run_path(str(root / "verify_rs0001_incidence_trees.py"))
    capacity = runpy.run_path(str(root / "check_rs0004_capacity.py"))
    connectors, = list(trees["census"](2))[2].values()
    assert connectors == ((0, 1, 2), (0, 3, 4))
    blocks, connecting = trees["expand"](connectors)
    src["CASES"]["ext-rank2"] = ((14, src["EXT"]), (15, blocks + connecting))
    row = src["census"]("ext-rank2", 128)
    print(json.dumps(row, sort_keys=True))

    pool, histogram = set(), Counter()
    for data in [row, *(json.loads(line) for name in ("direct.jsonl", "mixed.jsonl")
                       for line in (args.audit / name).read_bytes().splitlines())]:
        for r in data["rows"]:
            # Retain all combinatorially feasible patterns regardless of
            # arithmetic status to bound arbitrary hosts in the new scope.
            if "arithmetic" not in r:
                continue
            ep = r["component_endpoints"]
            if data is row:
                histogram[(len(ep[0]), len(ep[1]), r["arithmetic"]["status"])] += 1
            if ep[0]:
                pool.add(frozenset(ep[0]))
            if data["case"] == "ext-ext" and ep[1]:
                pool.add(frozenset(v - 14 for v in ep[1]))
    d = Counter(sum(src["EXT"], ()))
    c = tuple(3 - d[v] for v in range(14))
    patterns = sorted(pool, key=src["bits"])
    print(json.dumps({"rank2_survivor_histogram": sorted(histogram.items()),
                      "pooled_including_rank2": capacity["pack"](c, patterns)}, sort_keys=True))


if __name__ == "__main__":
    main()
