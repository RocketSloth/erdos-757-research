#!/usr/bin/env python3
"""Reproduce the CORE8+edge control and classify CORE8+rank-one cross rows."""

import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("control", type=Path)
    args = p.parse_args()
    src = runpy.run_path(str(Path(__file__).with_name("verify_rs0004_ext14.py")))
    expected = json.loads(args.control.read_bytes())["core_singleton"]
    cases = src["CASES"]
    for rank, (size, tree) in enumerate(((3, src["EDGE"]), (9, src["CLAW"]))):
        name = f"core-rank{rank}"
        cases[name] = ((8, src["CORE"]), (size, tree))
        # Intentionally use the exact prior full-product enumeration for this small domain.
        # No arithmetic is needed for either control or comparability of filters.
        row = src["census"](name, 0)
        if rank == 0:
            assert row["disjoint_triples"] == expected["triples"]
            assert len(row["free_pairs"]) == expected["free_pairs"]
            a, b = map(len, row["min_covers_by_component"])
            assert a*b == expected["min_covers"]
            assert len(row["rows"]) == len(expected["rows"])
            pinned = {tuple(map(tuple, r["pairs"])): r for r in expected["rows"]}
            assert {r["pairs"] for r in row["rows"]} == set(pinned)
            for new in row["rows"]:
                old = pinned[new["pairs"]]
                assert new["center_f7"] == old["center_f7"]
                assert new["full_f7_centers"] == old["full_f7_centers"]
                assert new["hereditary_failure"] == old["hall_witness"]
                assert all(new["component_endpoints"]) == old["cross"]
                assert new["degree_capacity"]
        filters = Counter()
        cross = [r for r in row["rows"] if all(r["component_endpoints"])]
        for r in cross:
            filters[(r["degree_capacity"], r["center_f7"], bool(r["full_f7_centers"]),
                     r["hereditary_failure"] is not None)] += 1
        out = {"rank": rank, "free_pairs": len(row["free_pairs"]),
               "disjoint_triples": row["disjoint_triples"], "obstructions": row["obstructions"],
               "cross_obstructions": len(cross),
               "cross_filters_degree_centered_full_hereditary_failure": [[*k, v] for k, v in sorted(filters.items())],
               "admissible_cross": filters[(True, False, False, False)], "cross_rows": cross}
        print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
