"""Replay inspected Phase XXVII verifiers and record exact provenance; stdlib only.

Run from any directory with Python -I -B. No network, installs, or shell execution.
This records finite computations, not proof certification.
"""
import argparse
import hashlib
import json
import platform
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "scripts/verify_rs0001_incidence_trees.py": (
        "4a56d433fff14453005ee12ee483ad86226b09d6",
        "e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0"),
    "scripts/audit_rs0002_core8.py": (
        "14b80c5623412c26cf10b9d00abba878db75ff2d",
        "7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c"),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if not __debug__ or sys.flags.optimize:
        raise RuntimeError("Assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--core-only", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    runs = [("rs0001", "scripts/verify_rs0001_incidence_trees.py", [],
             "8c39478ffd08c0e3dab8e3c963708a4fb7968d9314772d863684e53a77e1b035"),
            ("rs0002-full", "scripts/audit_rs0002_core8.py", [],
             "3dc2ba2df687a8b77628e98fc0f1fa0830460b9e51bee26360ebe7abaeba12cd"),
            ("rs0002-combinatorial", "scripts/audit_rs0002_core8.py", ["--combinatorial-only"],
             "a03b776c7f848c7377afa29b924bf5b84915c27eb4e69d8ced8ed1e280a2145d")]
    manifest = {"python": sys.version, "platform": platform.platform(),
                "assertions_enabled": __debug__, "optimization": sys.flags.optimize,
                "inputs": [], "runs": []}
    for name, relative, extra, expected in runs:
        if args.core_only and name == "rs0001":
            continue
        revision, source_hash = PINS[relative]
        blob = subprocess.run(["git", "show", revision + ":" + relative],
                              cwd=ROOT, capture_output=True, check=True).stdout
        raw = (ROOT / relative).read_bytes()
        normalized = raw.replace(b"\r\n", b"\n")
        if digest(blob) != source_hash or normalized != blob:
            raise RuntimeError("Pinned source mismatch: " + relative)
        command = [sys.executable, "-I", "-B", relative, *extra]
        started = time.time()
        result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=1200)
        stdout = result.stdout.replace(b"\r\n", b"\n")
        (args.output / (name + ".stdout.txt")).write_bytes(stdout)
        (args.output / (name + ".stderr.txt")).write_bytes(result.stderr)
        manifest["inputs"].append({"path": relative, "source_commit": revision,
                                   "blob_sha256": digest(blob), "raw_sha256": digest(raw)})
        manifest["runs"].append({"name": name, "command": command,
                                 "started_unix": started, "elapsed_seconds": time.time()-started,
                                 "exit_code": result.returncode,
                                 "stdout_raw_sha256": digest(result.stdout),
                                 "stdout_lf_sha256": digest(stdout),
                                 "stderr_sha256": digest(result.stderr),
                                 "matches_previous_lf_digest": digest(stdout) == expected})
        (args.output / "replay-manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(name, "exit", result.returncode, "LF SHA256", digest(stdout), flush=True)
        if result.returncode or result.stderr or digest(stdout) != expected:
            raise RuntimeError("Replay mismatch; inspect preserved outputs")


if __name__ == "__main__":
    main()
