#!/usr/bin/env python3
"""Reproduce the exact combinatorial two-center EXT14 coexistence tables."""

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
SELF = "scripts/replay_rs0004_ext14_pairs.py"
AUDIT = "audits/phase28-rs0004"
STEM = "ext14-pairs"
DIRECT, MIXED = (f"{AUDIT}/{s}.jsonl" for s in ("direct", "mixed"))
EXT_SRC = "scripts/verify_rs0004_ext14.py"
HALL_SRC = "scripts/check_rs0004_tree_cross.py"
PINS = {
    DIRECT: "3567ef2748cfec853476cfa28cbaa5328355ca4e19a12e22524d9f904445e481",
    MIXED: "0dc59ebb0f37cd06c0abcc4230cd6887c01cadaa1d2ce8336b49f8752510f1fb",
    EXT_SRC: "30d3e7eb0d76004fd9deb9ba7a38d21fc2ffe216d02cfaf8c678f4a435727f37",
    HALL_SRC: "6305891ec78019279ebf18eb95d1a2f99616c6932c5d0ecd128b144eec378e10",
}

# (roles of centers, IDs of their neighbors; 0 means no other component).
CASES = (
    ("II", (0, 0)), ("IC", (0, 1)), ("IE", (0, 1)),
    ("CC", (1, 1)), ("CC", (1, 2)), ("CE", (1, 2)),
    ("EE", (1, 1)), ("EE", (1, 2)),
)


def lf(data):
    return data.replace(b"\r\n", b"\n")


def digest(data):
    return {"raw": sha256(data).hexdigest(), "lf": sha256(lf(data)).hexdigest()}


def read_patterns(data, ext):
    tables = {r["case"]: r for path in (DIRECT, MIXED)
              for r in map(json.loads, data[path].splitlines())}
    result = {}
    for role, case, sizes in (("I", "ext", (14,)), ("C", "ext-core", (14, 8)),
                              ("E", "ext-ext", (14, 14))):
        table = tables[case]
        assert len(table["min_covers_by_component"]) == len(sizes)
        covers = [tuple(map(set, cs)) for cs in table["min_covers_by_component"]]
        vertex_component = [i for i, size in enumerate(sizes) for _ in range(size)]
        patterns = []
        for r in table["rows"]:
            if not (r["degree_capacity"] and not r["full_f7_centers"]
                    and r["hereditary_failure"] is None and all(r["component_endpoints"])):
                continue
            pairs = tuple(map(tuple, r["pairs"]))
            assert not ext["routing_hit"](pairs, covers, vertex_component)
            patterns.append(pairs)
        result[role] = tuple(sorted(set(patterns)))
        assert len(result[role]) == len(patterns)
    assert tuple(map(len, result.values())) == (48, 4, 4)
    cross = tuple(((a, 4) if a == 0 else (4, a), (7, 21),
                   (14, 18) if b == 14 else (18, b))
                  for a, b in product((0, 6), (14, 20)))
    assert result["C"] == result["E"] == tuple(sorted(cross))
    # Swapping the two EXT14 sides preserves the four cross rows.
    swap = lambda v: (v + 14) % 28
    assert {tuple(sorted(tuple(sorted(map(swap, p))) for p in ps)) for ps in cross} == set(cross)
    return result


def census(roles, neighbors, patterns, ext, matching):
    components = {0: (14, ext["EXT"])}
    for role, neighbor in zip(roles, neighbors, strict=True):
        if role != "I":
            component = (8, ext["CORE"]) if role == "C" else (14, ext["EXT"])
            assert components.setdefault(neighbor, component) == component
    offsets, n, edges = {}, 0, ()
    for i, (size, local) in sorted(components.items()):
        offsets[i] = n
        edges += tuple(tuple(v + n for v in e) for e in local)
        n += size

    def relabel(pairs, neighbor):
        return tuple(tuple(v if v < 14 else v - 14 + offsets[neighbor] for v in p) for p in pairs)

    same = roles[0] == roles[1] and neighbors[0] == neighbors[1]
    choices = (combinations(patterns[roles[0]], 2) if same else
               product(*(patterns[role] for role in roles)))
    stats = Counter(dict.fromkeys(("candidates", "linear", "degree_capacity", "linear_capacity_pass",
                                  "f7_free_after_linear_capacity", "hereditary_after_linear_capacity",
                                  "joint_survivors"), 0))
    rows = []
    for a, b in choices:
        ps, qs = (relabel(p, i) for p, i in zip((a, b), neighbors, strict=True))
        host = edges + tuple((*p, n) for p in ps) + tuple((*q, n + 1) for q in qs)
        counts = Counter(v for e in host for v in e)
        linear = all(len(set(e) & set(f)) <= 1 for e, f in combinations(host, 2))
        assert linear == (not (set(ps) & set(qs)))
        capacity = max(counts.values()) <= 3
        stats["candidates"] += 1
        stats["linear"] += linear
        stats["degree_capacity"] += capacity
        row = {"first_pairs": ps, "second_pairs": qs, "linear": linear,
               "degree_capacity": capacity}
        if linear and capacity:
            stats["linear_capacity_pass"] += 1
            centers = ext["f7_stars"](host)
            assert centers == ext["f7_five_edges"](host)
            fail = ext["hereditary_failure"](host)
            assert (fail is None) == (matching(n + 2, host) is None)
            stats["f7_free_after_linear_capacity"] += not centers
            stats["hereditary_after_linear_capacity"] += fail is None
            stats["joint_survivors"] += not centers and fail is None
            row.update(full_f7_centers=centers, hereditary_failure=fail)
        rows.append(row)
    if roles == "II":
        assert [stats[k] for k in ("candidates", "linear_capacity_pass",
                                  "f7_free_after_linear_capacity", "joint_survivors")] == [
                                      1128, 84, 84, 80]
    if "I" not in roles:
        assert stats["degree_capacity"] == 0
    return {"roles": roles, "neighbors": neighbors, "residual_edges": edges, "centers": (n, n + 1),
            "counts": dict(sorted(stats.items())), "arithmetic_tested": 0, "rows": rows}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--emit", action="store_true")
    mode.add_argument("--record", action="store_true")
    args = parser.parse_args()
    data = {rel: (ROOT / rel).read_bytes() for rel in (SELF, *PINS)}
    files = {path: digest(b) for path, b in data.items()}
    for path, expected in PINS.items():
        assert files[path]["lf"] == expected, path
    if args.emit:
        ext, hall = (runpy.run_path(str(ROOT / p)) for p in (EXT_SRC, HALL_SRC))
        patterns = read_patterns(data, ext)
        for roles, neighbors in CASES:
            print(json.dumps(census(roles, neighbors, patterns, ext,
                                    hall["hereditary_by_matching"]), sort_keys=True))
        return
    manifest = ROOT / AUDIT / f"{STEM}-manifest.json"
    log = ROOT / AUDIT / f"{STEM}.jsonl"
    if args.record and (manifest.exists() or log.exists()):
        parser.error("recording would overwrite evidence")
    cmd = ["-I", "-B", SELF, "--emit"]
    if not args.record:
        old = json.loads(manifest.read_bytes())
        assert old["argv_after_python"] == cmd and old["exit"] == 0
        assert {k: v["lf"] for k, v in old["sources_and_inputs"].items()} == {
            k: v["lf"] for k, v in files.items()}
    run = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True)
    if run.returncode or run.stderr:
        sys.stderr.buffer.write(run.stderr)
        raise SystemExit(run.returncode or 1)
    info = {"argv_after_python": cmd, "exit": run.returncode, "python": sys.version,
            "sources_and_inputs": files, "stdout": digest(run.stdout), "stderr": digest(run.stderr)}
    if args.record:
        log.write_bytes(lf(run.stdout))
        manifest.write_bytes((json.dumps(info, indent=2, sort_keys=True) + "\n").encode())
    else:
        assert all(info[k]["lf"] == old[k]["lf"] for k in ("stdout", "stderr"))
        assert lf(run.stdout) == lf(log.read_bytes())
    for line in run.stdout.splitlines():
        row = json.loads(line)
        witness = next((r for r in row["rows"] if r.get("full_f7_centers") == []
                        and r["hereditary_failure"] is None), None)
        print(json.dumps({k: row[k] for k in ("roles", "neighbors", "counts")}
                         | {"first_combinatorial_witness": witness}, sort_keys=True))
    print(f"RS-0004 EXT14 pair census PASS: {info['stdout']['lf']}")


if __name__ == "__main__":
    main()
