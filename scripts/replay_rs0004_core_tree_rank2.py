#!/usr/bin/env python3
"""Replay or record exact CORE8/tree census evidence from a clean source export."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audits" / "phase28-rs0004"
STEM = "core-tree-rank2"
CHECK = "scripts/check_rs0004_core_tree_rank2.py"
SOURCES_AND_INPUTS = (
    CHECK, "scripts/replay_rs0004_core_tree_rank2.py", "scripts/verify_rs0004_ext14.py",
    "scripts/check_rs0004_tree_cross.py", "audits/phase28-rs0004/core-tree-low-ranks.jsonl",
    "audits/recovery-2026-12-04/rs0002-full.stdout.txt", "audits/phase28-rs0004/rank2.jsonl",
)


def lf(data):
    return data.replace(b"\r\n", b"\n")


def digest(data):
    return {"raw": sha256(data).hexdigest(), "lf": sha256(lf(data)).hexdigest()}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    cmd = ["-I", "-B", CHECK]
    manifest_path = AUDIT / f"{STEM}-manifest.json"
    log_path = AUDIT / f"{STEM}.jsonl"
    # Recording is for a new batch, not an overwrite of evidence.
    if args.record and (manifest_path.exists() or log_path.exists()):
        parser.error("recording would overwrite evidence")
    files = {path: digest((ROOT / path).read_bytes()) for path in SOURCES_AND_INPUTS}
    if not args.record:
        old = json.loads(manifest_path.read_bytes())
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
        log_path.write_bytes(lf(run.stdout))
        manifest_path.write_bytes((json.dumps(info, indent=2, sort_keys=True) + "\n").encode())
    else:
        assert all(info[k]["lf"] == old[k]["lf"] for k in ("stdout", "stderr"))
        assert lf(run.stdout) == lf(log_path.read_bytes())
    for line in run.stdout.splitlines():
        row = json.loads(line)
        row = {k: v for k, v in row.items()
               if k not in ("rows", "min_covers_by_component", "free_pairs", "residual_edges")}
        print(json.dumps(row, sort_keys=True))
    print(f"RS-0004 CORE8/tree census PASS: {info['stdout']['lf']}")


if __name__ == "__main__":
    main()
