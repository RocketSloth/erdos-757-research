#!/usr/bin/env python3
"""Verify CORE8 local masks against complete controls, then census CORE8/rank two."""

import argparse
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
LOW = "audits/phase28-rs0004/core-tree-low-ranks.jsonl"
OLD = "audits/recovery-2026-12-04/rs0002-full.stdout.txt"
RANK2 = "audits/phase28-rs0004/rank2.jsonl"
EXT_SRC = "scripts/verify_rs0004_ext14.py"
TREE_SRC = "scripts/check_rs0004_tree_cross.py"
PINS = {
    LOW: "535d39554eea76cde62e990e4130920a6a550c0281e71378b50171bc5cedf6c0",
    OLD: "3dc2ba2df687a8b77628e98fc0f1fa0830460b9e51bee26360ebe7abaeba12cd",
    RANK2: "0155c8d33cf558657f315e96b21f5afe601af4274560169d1c48681ef4a8f74a",
    EXT_SRC: "30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37",
    TREE_SRC: "6305891ec78019279ebf18eb95d1a2f99616c6932c5d0ecd128b144eec378e10",
}


def local_masks(n, split, covers, free, bits):
    """Return all disjoint-triple counts and exact labeled obstruction sets."""
    domains = (range(split), range(split, n))
    memberships = [
        {v: bits(i for i, c in enumerate(cs) if v in c) for v in vs}
        for vs, cs in zip(domains, covers, strict=True)
    ]

    @cache
    def supported(side, demand):
        hits = (1 << len(covers[side])) - 1
        for v in demand:
            hits &= memberships[side][v]
        return bits(v for v, m in memberships[side].items() if hits & m)

    universe = (1 << n) - 1
    all_pairs = (1 << len(free)) - 1
    incident = [bits(i for i, p in enumerate(free) if v in p) for v in range(n)]
    left = bits(i for i, (_, v) in enumerate(free) if v < split)
    right = bits(i for i, (u, _) in enumerate(free) if u >= split)

    @cache
    def forbidden(missing):
        return bits(i for i, p in enumerate(free) if bits(p) & missing == bits(p))

    pm = tuple(map(bits, free))
    counts = [0, 0, 0]  # wholly left, across the split, wholly right
    obstructions = []
    for i, j in combinations(range(len(free)), 2):
        if pm[i] & pm[j]:
            continue
        p, q = free[i], free[j]
        tail = all_pairs ^ ((1 << (j + 1)) - 1)
        for v in p + q:
            tail &= ~incident[v]
        if not tail:
            continue
        start = (1 << i) | (1 << j)
        l = (tail & left).bit_count() if start & left == start else 0
        r = (tail & right).bit_count() if start & right == start else 0
        counts[0] += l
        counts[1] += tail.bit_count() - l - r
        counts[2] += r
        possible = 0
        for route in product(p, q):
            lm = supported(0, tuple(sorted(v for v in route if v < split)))
            rm = supported(1, tuple(sorted(v for v in route if v >= split)))
            if lm and rm:
                possible |= lm | rm
        bad = tail & forbidden(universe ^ possible)
        while bad:
            low = bad & -bad
            obstructions.append((p, q, free[low.bit_length() - 1]))
            bad ^= low
    return counts, obstructions


def product_reference(n, split, covers, free, src):
    """Visit each six-set and its 15 matchings; use full cover-product bitsets."""
    hits = src["masks_for_pairs"](free, covers, [0] * split + [1] * (n - split))
    counts = [0, 0, 0]
    obstructions = set()
    for support in combinations(range(n), 6):
        side = 0 if support[-1] < split else 2 if support[0] >= split else 1
        for ps in src["pairings"](support):
            p, q, r = (hits.get(pair) for pair in ps)
            if p is None or q is None or r is None:
                continue
            counts[side] += 1
            if not p & q & r:
                obstructions.add(ps)
    return counts, obstructions


def shift(edges, offset):
    return tuple(tuple(v + offset for v in e) for e in edges)


def rows_by_pairs(rows):
    return {tuple(map(tuple, r["pairs"])): r for r in rows}


def census(right_size, right_edges, src, tree):
    split = 8
    n = split + right_size
    edges = src["CORE"] + shift(right_edges, split)
    assert set(sum(edges, ())) == set(range(n))
    covers = [src["covers"](split, src["CORE"]),
              shift(src["covers"](right_size, right_edges), split)]
    # A saturated tree has disjoint blocks covering all vertices. A
    # minimum cover must pick one point per block that hits all connectors.
    blocks = tuple(tuple(range(i, i + 3)) for i in range(0, right_size, 3))
    assert set(blocks) <= set(right_edges)
    connectors = set(right_edges) - set(blocks)
    assert set(covers[1]) == set(shift(
        (c for c in product(*blocks) if all(set(c).intersection(e) for e in connectors)), split))
    used = {p for e in edges for p in combinations(e, 2)}
    assert len(used) == 3 * len(edges)
    free = [p for p in combinations(range(n), 2) if p not in used]
    counts, obstructions = local_masks(n, split, covers, free, src["bits"])
    ref_counts, ref_obstructions = product_reference(n, split, covers, free, src)
    assert counts == ref_counts
    assert len(obstructions) == len(ref_obstructions) and set(obstructions) == ref_obstructions

    d = Counter(sum(edges, ()))
    rows = []
    families = [tuple(map(set, cs)) for cs in covers]
    for ps in obstructions:
        assert not src["routing_hit"](ps, families, [0] * split + [1] * right_size)
        support = sorted(sum(ps, ()))
        host = edges + tuple((*p, n) for p in ps)
        f7 = src["f7_stars"](host)
        assert f7 == src["f7_five_edges"](host)
        hall = src["hereditary_failure"](host)
        assert (hall is None) == (tree["hereditary_by_matching"](n + 1, host) is None)
        rows.append({"pairs": ps, "component_endpoints": [
            [v for v in support if v < split], [v for v in support if v >= split]],
            "center_f7": n in f7, "full_f7_centers": f7, "hereditary_failure": hall,
            "degree_capacity": all(d[v] < 3 for v in support)})
    scopes = {"left": [], "cross": [], "right": []}
    for row in rows:
        l, r = row["component_endpoints"]
        scopes["cross" if l and r else "left" if l else "right"].append(row)

    def filters(rs):
        c = Counter((r["degree_capacity"], r["center_f7"], bool(r["full_f7_centers"]),
                     r["hereditary_failure"] is not None) for r in rs)
        return [list(k) + [v] for k, v in sorted(c.items())], c[True, False, False, False]

    return {"residual_edges": edges, "min_covers_by_component": covers, "free_pairs": free,
            "disjoint_triples": dict(zip(scopes, counts, strict=True)),
            "obstructions": {k: len(v) for k, v in scopes.items()},
            "filter_counts_degree_centerF7_fullF7_hereditaryFailure": {
                k: filters(v)[0] for k, v in scopes.items()},
            "combinatorially_admissible": {k: filters(v)[1] for k, v in scopes.items()},
            "arithmetic_tested": 0, "rows": rows}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls-only", action="store_true")
    args = parser.parse_args()
    data = {rel: (ROOT / rel).read_bytes() for rel in PINS}
    for rel, expected in PINS.items():
        assert sha256(data[rel].replace(b"\r\n", b"\n")).hexdigest() == expected, rel
    src, tree = (runpy.run_path(str(ROOT / rel)) for rel in (EXT_SRC, TREE_SRC))
    controls = list(map(json.loads, data[LOW].splitlines()))
    assert len(controls) == 2
    for rank, (n, e) in enumerate(((3, src["EDGE"]), (9, src["CLAW"]))):
        row = census(n, e, src, tree)
        want = controls[rank]
        actual = {"rank": rank, "free_pairs": len(row["free_pairs"]),
                  "disjoint_triples": sum(row["disjoint_triples"].values()),
                  "obstructions": sum(row["obstructions"].values()),
                  "cross_obstructions": row["obstructions"]["cross"],
                  "admissible_cross": row["combinatorially_admissible"]["cross"],
                  "cross_filters_degree_centered_full_hereditary_failure":
                      row["filter_counts_degree_centerF7_fullF7_hereditaryFailure"]["cross"],
                  "cross_rows": [r for r in row["rows"] if all(r["component_endpoints"])]}
        assert actual == want
        if rank == 0:
            old = json.loads(data[OLD])["core_singleton"]
            assert row["disjoint_triples"]["cross"] > 0
            a, b = map(len, row["min_covers_by_component"])
            assert a * b == old["min_covers"]
            actual_rows, expected_rows = map(rows_by_pairs, (row["rows"], old["rows"]))
            assert actual_rows.keys() == expected_rows.keys()
            for ps, new in actual_rows.items():
                pinned = expected_rows[ps]
                assert new["center_f7"] == pinned["center_f7"]
                assert new["full_f7_centers"] == pinned["full_f7_centers"]
                assert new["hereditary_failure"] == pinned["hall_witness"]
                assert all(new["component_endpoints"]) == pinned["cross"]
                assert new["degree_capacity"]
        print(json.dumps({"rank": rank, **row}, sort_keys=True), flush=True)

    if args.controls_only:
        return
    prior = json.loads(data[RANK2].splitlines()[0])
    # Rank-two connectors on blocks 012 and 034, with distinct incident block ports.
    right = tuple(tuple(range(i, i + 3)) for i in range(0, 15, 3)) + ((0, 3, 6), (1, 9, 12))
    assert shift(prior["residual_edges"][len(src["EXT"]):], -14) == right
    row = census(15, right, src, tree)
    assert set(shift(prior["min_covers_by_component"][1], -6)) == set(
        row["min_covers_by_component"][1])
    prior_internal = {ps: r for ps, r in rows_by_pairs(prior["rows"]).items()
                      if not r["component_endpoints"][0]}
    new_internal = {shift(ps, 6): r for ps, r in rows_by_pairs(row["rows"]).items()
                    if not r["component_endpoints"][0]}
    assert prior_internal.keys() == new_internal.keys()
    for ps, old in prior_internal.items():
        new = new_internal[ps]
        assert old["center_f7"] == new["center_f7"]
        assert [29 if v == 23 else v + 6 for v in new["full_f7_centers"]] == old["full_f7_centers"]
        assert old["degree_capacity"] == new["degree_capacity"]
        assert (old["hereditary_failure"] is None) == (new["hereditary_failure"] is None)
    old_status = Counter(r["arithmetic"]["status"] for r in prior_internal.values()
                         if "arithmetic" in r)
    assert old_status == {"integer": 48, "undecided": 16}
    print(json.dumps({"rank": 2, **row, "prior_ext14_internal_rank2_arithmetic": old_status},
                     sort_keys=True))


if __name__ == "__main__":
    main()
