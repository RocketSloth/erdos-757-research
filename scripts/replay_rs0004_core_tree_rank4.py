#!/usr/bin/env python3
"""Reproduce the three separate labeled CORE8/rank-four censuses."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import runpy
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SELF = "scripts/replay_rs0004_core_tree_rank4.py"
AUDIT = ROOT / "audits" / "phase28-rs0004"
STEM = "core-tree-rank4"
INCIDENCE = "scripts/verify_rs0001_incidence_trees.py"
RANK2 = "scripts/check_rs0004_core_tree_rank2.py"
RANK3 = "scripts/replay_rs0004_core_tree_rank3.py"
EXT = "scripts/verify_rs0004_ext14.py"
TREE = "scripts/check_rs0004_tree_cross.py"
PINS = {
    INCIDENCE: "e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0",
    RANK2: "32fe6fd6c0d21cf0b55a9a39b08296ae3b5b1fdf6efab3a7754a01583c98db4a",
    RANK3: "a1b732dc6c6c74ce981759ed070f23847496b303175a323152f2e10b52d73f6e",
    EXT: "30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37",
    TREE: "6305891ec78019279ebf18eb95d1a2f99616c6932c5d0ecd128b144eec378e10",
}
CASES = {
    "block-branch": (((0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 7, 8)), 4035),
    "connector-star": (((0, 1, 2), (0, 3, 4), (1, 5, 6), (2, 7, 8)), 4115),
    "connector-path": (((0, 1, 2), (0, 3, 4), (1, 5, 6), (3, 7, 8)), 4147),
}
SCOPES = ("left", "cross", "right")


def census(blocks, connectors, expected_covers, core, ext, tree):
    split = 8
    n = split + 27
    left = ext["CORE"]
    right = core["shift"](blocks + connectors, split)
    edges = left + right
    assert set(sum(edges, ())) == set(range(n))
    right_covers = (c for c in product(*blocks) if all(set(c).intersection(e) for e in connectors))
    covers = [ext["covers"](split, left), core["shift"](right_covers, split)]
    assert [len(cs) for cs in covers] == [13, expected_covers]
    assert {len(c) for c in covers[1]} == {len(blocks)}  # tight disjoint-block lower bound
    used = {p for e in edges for p in combinations(e, 2)}
    assert len(used) == 3 * len(edges)
    free = [p for p in combinations(range(n), 2) if p not in used]
    counts, bad = core["local_masks"](n, split, covers, free, ext["bits"])
    ref_counts, ref_bad = core["product_reference"](n, split, covers, free, ext)
    assert counts == ref_counts
    assert len(bad) == len(ref_bad) and set(bad) == ref_bad

    deg = Counter(sum(edges, ()))
    families = [tuple(map(set, cs)) for cs in covers]
    assert all(ext["hereditary_failure"](side) is None for side in (left, right))
    rows = []
    hist = {scope: Counter() for scope in SCOPES}
    for pairs in bad:
        assert not ext["routing_hit"](pairs, families, [0] * split + [1] * (n - split))
        endpoints = sorted(sum(pairs, ()))
        l, r = ([v for v in endpoints if v < split], [v for v in endpoints if v >= split])
        star = tuple((*p, n) for p in pairs)
        host = edges + star
        f7 = ext["f7_stars"](host)
        assert f7 == ext["f7_five_edges"](host)
        # If the star is internal, the opposite residual component has
        # already passed and cannot affect hereditary feasibility.
        checked = edges if l and r else left if l else right
        hall = ext["hereditary_failure"](checked + star)
        matching = tree["hereditary_by_matching"](n + 1, host)
        assert (hall is None) == (matching is None)
        if hall is not None:
            assert sum(set(e) <= set(hall) for e in host) > len(hall) - 2
        capacity = all(deg[v] < 3 for v in endpoints)
        hist["cross" if l and r else "left" if l else "right"][
            capacity, n in f7, bool(f7), hall is not None] += 1
        rows.append({"pairs": pairs, "component_endpoints": [l, r],
                     "center_f7": n in f7, "full_f7_centers": f7,
                     "hereditary_failure": hall, "degree_capacity": capacity})

    return {"residual_edges": edges, "min_covers_by_component": covers, "free_pairs": free,
            "disjoint_triples": dict(zip(SCOPES, counts, strict=True)),
            "obstructions": {k: h.total() for k, h in hist.items()},
            "combinatorially_admissible": {k: h[True, False, False, False] for k, h in hist.items()},
            "filter_counts_degree_centerF7_fullF7_hereditaryFailure": {
                k: [list(t) + [v] for t, v in sorted(h.items())] for k, h in hist.items()},
            "rows": rows, "arithmetic_tested": 0}


def emit(case):
    tools = {path: runpy.run_path(str(ROOT / path)) for path in PINS}
    incidence, core, ext, tree = (tools[p] for p in (INCIDENCE, RANK2, EXT, TREE))
    reps = list(incidence["census"](4))[4]
    assert len(reps) == 3 and set(reps.values()) == {v[0] for v in CASES.values()}
    tools[RANK3]["positive_control"](core, ext)
    template, expected_covers = CASES[case]
    blocks, connectors = incidence["expand"](template)
    assert len(blocks) == 9 and len(connectors) == 4
    row = census(blocks, connectors, expected_covers, core, ext, tree)
    print(json.dumps({"rank": 4, "representative": case, "block_connectors": template,
                     **row}, sort_keys=True))


def lf(data):
    return data.replace(b"\r\n", b"\n")


def digest(data):
    return {"raw": sha256(data).hexdigest(), "lf": sha256(lf(data)).hexdigest()}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--emit", choices=CASES)
    mode.add_argument("--record", action="store_true")
    args = parser.parse_args()
    files = {path: digest((ROOT / path).read_bytes()) for path in (SELF, *PINS)}
    for path, expected in PINS.items():
        assert files[path]["lf"] == expected, path
    if args.emit:
        emit(args.emit)
        return
    manifest = AUDIT / f"{STEM}-manifest.json"
    logs = {case: AUDIT / f"{STEM}-{case}.jsonl" for case in CASES}
    if args.record and any(p.exists() for p in (manifest, *logs.values())):
        parser.error("recording would overwrite evidence")
    if not args.record:
        prior = json.loads(manifest.read_bytes())
        assert {k: v["lf"] for k, v in prior["sources"].items()} == {
            k: v["lf"] for k, v in files.items()}
        assert set(prior["runs"]) == set(CASES)
    info = {"python": sys.version, "sources": files, "runs": {}}
    outputs = {}
    for case, log in logs.items():
        cmd = ["-I", "-B", SELF, "--emit", case]
        run = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True)
        if run.returncode or run.stderr:
            sys.stderr.buffer.write(run.stderr)
            raise SystemExit(run.returncode or 1)
        evidence = {"argv_after_python": cmd, "exit": run.returncode,
                    "stdout": digest(run.stdout), "stderr": digest(run.stderr)}
        info["runs"][case] = evidence
        outputs[case] = lf(run.stdout)
        if not args.record:
            want = prior["runs"][case]
            assert want["argv_after_python"] == cmd and want["exit"] == 0
            assert all(evidence[k]["lf"] == want[k]["lf"] for k in ("stdout", "stderr"))
            assert outputs[case] == lf(log.read_bytes())
        row = json.loads(run.stdout)
        row["free_pairs"] = len(row["free_pairs"])
        row["min_covers_by_component"] = list(map(len, row["min_covers_by_component"]))
        for field in ("rows", "residual_edges"):
            del row[field]
        print(json.dumps(row, sort_keys=True), flush=True)
        print(f"RS-0004 CORE8/rank-four {case} PASS: {evidence['stdout']['lf']}", flush=True)
    if args.record:
        for case, log in logs.items():
            log.write_bytes(outputs[case])
        manifest.write_bytes((json.dumps(info, indent=2, sort_keys=True) + "\n").encode())


if __name__ == "__main__":
    main()
