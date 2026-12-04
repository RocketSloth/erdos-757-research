#!/usr/bin/env python3
"""Resolve the bounded replay's claw rows and test two internal EXT14 centers."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import runpy


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    m = runpy.run_path(str(Path(__file__).with_name("verify_rs0004_ext14.py")))
    direct, = [r for line in (args.audit / "direct.jsonl").read_bytes().splitlines()
               if (r := json.loads(line))["case"] == "ext"]
    claw, = [r for line in (args.audit / "mixed.jsonl").read_bytes().splitlines()
             if (r := json.loads(line))["case"] == "ext-claw"]

    # If the disjoint-union host is realizable, so is its induced claw+center
    # restriction. Exhaust there instead of repeating many EXT14 orientations.
    cases = []
    for r in claw["rows"]:
        if r.get("arithmetic", {}).get("status") != "undecided":
            continue
        es = m["CLAW"]
        ps = [tuple(v - 14 for v in p) for p in r["pairs"]]
        assert all(0 <= v < 9 for p in ps for v in p)
        star = tuple((*p, 9) for p in ps)
        result = m["arithmetic"](((9, es),), es, star, 10, 3**7)
        assert result["status"] == "impossible"
        assert result["tried"] == 282
        cases.append({"pairs": r["pairs"], **result})
    assert len(cases) == 8
    print(json.dumps({"restricted_claw_negative_certificates": cases}, sort_keys=True))

    def star(ps, v):
        return tuple((*p, v) for p in ps)

    rows = [r for r in direct["rows"] if "arithmetic" in r]
    ext = m["EXT"]
    d0 = Counter(sum(ext, ()))
    filters = Counter()
    survivors = []
    for a, b in combinations(rows, 2):
        ps, qs = a["pairs"], b["pairs"]
        filters["row_pairs"] += 1
        counts = d0 + Counter(v for p in ps + qs for v in p)
        if max(counts.values()) > 3 or set(map(tuple, ps)) & set(map(tuple, qs)):
            continue
        filters["linear_capacity_pass"] += 1
        added = star(ps, 14) + star(qs, 15)
        if m["f7_stars"](ext + added):
            continue
        filters["full_f7_free"] += 1
        if m["hereditary_failure"](ext + added) is not None:
            continue
        filters["hereditary_pass"] += 1
        survivors.append((ps, qs, added))
    result = None
    for ps, qs, added in survivors:
        a = m["arithmetic"](((14, ext),), ext, added, 16, 512)
        filters["arithmetic_attempts"] += 1
        if a["status"] == "integer":
            result = {"first_pairs": ps, "second_pairs": qs, **a}
            break
    print(json.dumps({"two_internal_ext14_filters": dict(filters),
                      "first_integer_witness_only": result}, sort_keys=True))


if __name__ == "__main__":
    main()
