#!/usr/bin/env python3
"""Verify the explicit pair-triple pattern in every recorded rank 2–4 cross table."""

import argparse
from itertools import permutations
import json
from pathlib import Path


PENDANTS = ((8, 10, 11), (9, 12, 13))


def verify(rank, row, covers):
    observed = {tuple(map(tuple, r["pairs"])) for r in row["rows"]
                if all(r["component_endpoints"])}
    assert all(r["center_f7"] for r in row["rows"] if all(r["component_endpoints"]))
    expected = {tuple(zip(p, q, strict=True))
                for p in PENDANTS
                for b in range(2*rank+1)
                for q in permutations(range(14+3*b, 17+3*b))}
    assert observed == expected
    print(json.dumps({"rank": rank, "connectors": row.get("connectors"),
                      "exact_pendant_block_rows": len(expected), "ext14_covers": len(covers)},
                     sort_keys=True))


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()

    def load(stem):
        return [json.loads(line) for line in (args.audit / f"{stem}.jsonl").read_bytes().splitlines()]

    row, _ = load("rank2")
    covers = tuple(map(set, row["min_covers_by_component"][0]))
    assert len(covers) == 73
    assert all(len(set(e) & c) == 1 for e in PENDANTS for c in covers)
    verify(2, row, covers)
    for rank in (3, 4):
        for row in load(f"rank{rank}-cross")[1:-1]:
            verify(rank, row, covers)


if __name__ == "__main__":
    main()
