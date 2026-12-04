#!/usr/bin/env python3
"""Replay the exact RS-0004 batches and record or check deterministic logs."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BATCHES = {"direct": ["ext", "ext-edge"], "mixed": ["ext-core", "ext-ext", "ext-claw"]}
SOURCES = ("scripts/verify_rs0004_ext14.py", "scripts/audit_rs0002_core8.py",
           "scripts/record_rs0004_replay.py")


def lf(b):
    return b.replace(b"\r\n", b"\n")


def hashes(b):
    return {"raw": hashlib.sha256(b).hexdigest(), "lf": hashlib.sha256(lf(b)).hexdigest()}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--record", type=Path)
    mode.add_argument("--check", type=Path)
    args = p.parse_args()
    out = args.record or args.check
    files = {path: hashes((ROOT / path).read_bytes()) for path in SOURCES}
    old = json.loads((out / "manifest.json").read_bytes()) if args.check else None
    if old is not None:
        assert {k: v["lf"] for k, v in files.items()} == {
            k: v["lf"] for k, v in old["sources"].items()}
    manifest = {"python": sys.version, "sources": files, "runs": {}}
    logs = {}
    for batch, cases in BATCHES.items():
        cmd = ["-I", "-B", SOURCES[0], *cases]
        run = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, check=True)
        assert not run.stderr
        logs[f"{batch}.jsonl"] = lf(run.stdout)
        evidence = {"argv_after_python": cmd, "exit": run.returncode,
                    "stdout": hashes(run.stdout), "stderr": hashes(run.stderr)}
        manifest["runs"][batch] = evidence
        if old is not None:
            want = old["runs"][batch]
            assert want["argv_after_python"] == cmd and want["exit"] == 0
            assert all(want[s]["lf"] == evidence[s]["lf"] for s in ("stdout", "stderr"))
            assert lf((out / f"{batch}.jsonl").read_bytes()) == logs[f"{batch}.jsonl"]
        for line in run.stdout.splitlines():
            row = json.loads(line)
            print(row["case"], row["disjoint_triples"], row["obstructions"],
                  row["arithmetic_status"], flush=True)
    if args.record:
        out.mkdir(parents=True, exist_ok=True)
        for name, data in logs.items():
            (out / name).write_bytes(data)
        (out / "manifest.json").write_bytes((json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode())
    print("RS-0004 REPLAY PASS")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    main()
