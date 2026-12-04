"""Regression: replay from a source export without Git or historical objects.

Also ensure modified verifier bytes are rejected before they can execute.
Standard library only; no repository mutation, network or installs.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory(prefix="erdos757-replay-") as directory:
        exported = Path(directory)
        scripts = exported / "scripts"
        scripts.mkdir()
        for name in ("reproduce_phase27_recovery.py", "verify_rs0001_incidence_trees.py",
                     "audit_rs0002_core8.py"):
            shutil.copyfile(root / "scripts" / name, scripts / name)
        assert not (exported / ".git").exists()
        command = [sys.executable, "-I", "-B", str(scripts / "reproduce_phase27_recovery.py"),
                   "--output", str(exported / "evidence")]
        result = subprocess.run(command, cwd=exported, capture_output=True, timeout=1200)
        assert result.returncode == 0, result.stderr.decode(errors="replace")
        assert not result.stderr
        manifest = json.loads((exported / "evidence/replay-manifest.json").read_text())
        assert len(manifest["runs"]) == 3
        assert all(r["exit_code"] == 0 and r["matches_previous_lf_digest"]
                   for r in manifest["runs"])
        print(result.stdout.decode().strip())
        source = scripts / "verify_rs0001_incidence_trees.py"
        source.write_bytes(source.read_bytes() + b"\nraise RuntimeError('must never execute')\n")
        rejected = subprocess.run(command[:-1] + [str(exported / "rejected")],
                                  cwd=exported, capture_output=True, timeout=60)
        assert rejected.returncode != 0
        assert b"Pinned source mismatch" in rejected.stderr
        assert b"must never execute" not in rejected.stderr
        assert not list((exported / "rejected").glob("*.stdout.txt"))
        print("SOURCE EXPORT REPLAY AND TAMPER REJECTION PASS")


if __name__ == "__main__":
    main()
