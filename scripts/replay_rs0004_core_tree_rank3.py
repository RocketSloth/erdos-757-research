#!/usr/bin/env python3
"""Reproduce the two separate labeled CORE8/rank-three censuses."""

import argparse
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import runpy
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SELF = "scripts/replay_rs0004_core_tree_rank3.py"
AUDIT = ROOT / "audits" / "phase28-rs0004"
STEM = "core-tree-rank3"
INCIDENCE = "scripts/verify_rs0001_incidence_trees.py"
RANK2 = "scripts/check_rs0004_core_tree_rank2.py"
EXT = "scripts/verify_rs0004_ext14.py"
TREE = "scripts/check_rs0004_tree_cross.py"
PINS = {
    INCIDENCE: "e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0",
    RANK2: "32fe6fd6c0d21cf0b55a9a39b08296ae3b5b1fdf6efab3a7754a01583c98db4a",
    EXT: "30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37",
    TREE: "6305891ec78019279ebf18eb95d1a2f99616c6932c5d0ecd128b144eec378e10",
}
CASES = {
    "star": ((0, 1, 2), (0, 3, 4), (0, 5, 6)),
    "path": ((0, 1, 2), (0, 3, 4), (1, 5, 6)),
}


def lf(data):
    return data.replace(b"\r\n", b"\n")


def digest(data):
    return {"raw": sha256(data).hexdigest(), "lf": sha256(lf(data)).hexdigest()}


def source_hashes():
    files = {path: digest((ROOT / path).read_bytes()) for path in (SELF, *PINS)}
    for path, expected in PINS.items():
        assert files[path]["lf"] == expected, path
    return files


def positive_control(core, ext):
    # Two singleton edges, a known six-row cross obstruction control.
    # Each minimum cover has one vertex per edge and cannot hit three
    # disjoint pairs. Every bijection produces the complementary F7 edges.
    edges = ((0, 1, 2), (3, 4, 5))
    free = tuple(p for p in combinations(range(6), 2) if not any(set(p) <= set(e) for e in edges))
    expected = {tuple(zip(edges[0], right, strict=True)) for right in permutations(edges[1])}
    covers = [tuple((v,) for v in edge) for edge in edges]
    counts, bad = core["local_masks"](6, 3, covers, free, ext["bits"])
    assert counts == [0, 6, 0] and len(bad) == len(expected) and set(bad) == expected
    assert core["product_reference"](6, 3, covers, free, ext) == (counts, expected)
    for pairs in bad:
        host = edges + tuple((*p, 6) for p in pairs)
        assert ext["f7_stars"](host) == ext["f7_five_edges"](host) == [6]


def emit(case):
    src = {path: runpy.run_path(str(ROOT / path)) for path in PINS}
    incidence, core, ext, tree = (src[path] for path in (INCIDENCE, RANK2, EXT, TREE))
    reps = list(incidence["census"](3))[3]
    # Compare exact labeled representatives with the pinned rank-three census.
    assert len(reps) == 2 and set(reps.values()) == set(CASES.values())
    positive_control(core, ext)
    connectors = CASES[case]
    blocks, edges = incidence["expand"](connectors)
    row = core["census"](21, blocks + edges, ext, tree)
    print(json.dumps({"rank": 3, "representative": case, "block_connectors": connectors,
                     **row}, sort_keys=True))


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--emit", choices=CASES)
    mode.add_argument("--record", action="store_true")
    args = parser.parse_args()
    files = source_hashes()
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
        print(f"RS-0004 CORE8/rank-three {case} PASS: {evidence['stdout']['lf']}", flush=True)
    if args.record:
        for case, log in logs.items():
            log.write_bytes(outputs[case])
        manifest.write_bytes((json.dumps(info, indent=2, sort_keys=True) + "\n").encode())


if __name__ == "__main__":
    main()
