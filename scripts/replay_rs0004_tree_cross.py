#!/usr/bin/env python3
"""Record or replay a single cross-census batch with exact SHA-256 evidence."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("scripts/check_rs0004_tree_cross.py", "scripts/replay_rs0004_tree_cross.py",
           "scripts/verify_rs0004_ext14.py", "scripts/verify_rs0001_incidence_trees.py",
           "scripts/check_rs0004_capacity.py")


def lf(data):
    return data.replace(b"\r\n", b"\n")


def dig(data):
    return {key: hashlib.sha256(b).hexdigest() for key, b in (("raw", data), ("lf", lf(data)))}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, choices=[3, 4])
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    audit = "audits/phase28-rs0004"
    stem = f"rank{args.rank}-cross"
    manifest_path = ROOT / audit / f"{stem}-manifest.json"
    log_path = ROOT / audit / f"{stem}.jsonl"
    inputs = ["direct.jsonl", "mixed.jsonl", "rank2.jsonl"]
    if args.rank == 4:
        inputs.append("rank3-cross.jsonl")
    files = {path: dig((ROOT / path).read_bytes())
             for path in (*SOURCES, *(f"{audit}/{name}" for name in inputs))}
    cmd = ["-I", "-B", SOURCES[0], audit, str(args.rank)]
    if not args.record:
        old = json.loads(manifest_path.read_bytes())
        assert old["argv_after_python"] == cmd and old["exit"] == 0
        assert {k: v["lf"] for k, v in old["sources_and_inputs"].items()} == {
            k: v["lf"] for k, v in files.items()}
    run = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, check=True)
    assert not run.stderr
    info = {"argv_after_python": cmd, "exit": run.returncode, "python": sys.version,
            "sources_and_inputs": files, "stdout": dig(run.stdout), "stderr": dig(run.stderr)}
    if args.record:
        log_path.write_bytes(lf(run.stdout))
        manifest_path.write_bytes((json.dumps(info, indent=2, sort_keys=True) + "\n").encode())
    else:
        assert info["stdout"]["lf"] == old["stdout"]["lf"]
        assert info["stderr"]["lf"] == old["stderr"]["lf"]
        assert lf(run.stdout) == lf(log_path.read_bytes())
    for line in run.stdout.splitlines():
        row = json.loads(line)
        row.pop("rows", None)
        row.pop("all_supports", None)
        print(json.dumps(row, sort_keys=True))
    print(f"RS-0004 rank {args.rank} cross-census PASS: {info['stdout']['lf']}")


if __name__ == "__main__":
    main()
