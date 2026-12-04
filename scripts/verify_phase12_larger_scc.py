#!/usr/bin/env python3
"""Verify Phase XII Ass8 larger-SCC arithmetic certificate."""
from __future__ import annotations
import json
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase12-larger-scc-arith.json"

def g(n):
    return (5 * n + 8) // 9

def main():
    cert = json.loads(CERT.read_text())
    S_CE = {int(k): v for k, v in cert["summary"]["S_CE"].items()} if isinstance(next(iter(cert["summary"]["S_CE"].keys())), str) else cert["summary"]["S_CE"]
    # keys are str in JSON
    S_CE = {int(k): v for k, v in cert["summary"]["S_CE"].items()}
    JUMP = {1, 2, 4, 6, 8}
    fails = 0
    for rec in cert["cycle_slack_tables"]:
        k = rec["k"]
        rdrop = rec["rdrop_floor_k_2"]
        assert rdrop == k // 2
        for rs, info in rec["by_residue"].items():
            res = int(rs)
            S = S_CE[res]
            expect = S - 9 * rdrop + 5 * k
            if info["s_upper"] != expect:
                print("bad s_upper", k, res); fails += 1
            for n in range(max(k + 1, 6), 501):
                if n % 9 != res:
                    continue
                a = g(n) - 1
                upper, lower = a - rdrop, g(n - k)
                if upper < lower:
                    reason = "alpha_gap"
                elif expect < 0:
                    reason = "slack_neg"
                else:
                    reason = "open"
                if reason != info["cycle_IS_reason"]:
                    print("reason mismatch", k, res, n, reason, info["cycle_IS_reason"]); fails += 1
                    break
    # spot checks
    r3 = next(x for x in cert["cycle_slack_tables"] if x["k"] == 3)
    r4 = next(x for x in cert["cycle_slack_tables"] if x["k"] == 4)
    assert r3["combined_ban"] == [1, 6, 8]
    assert r4["combined_ban"] == [1, 6, 8]
    assert r4["probe"] == [2, 4]
    assert cert["summary"]["forced_2sum_on_directed_cycle"] is False
    assert cert["summary"]["private_C3_forced_2sum"] is True
    assert cert["summary"]["failures"] == 0
    print("ok" if fails == 0 else f"fails={fails}")
    return fails

if __name__ == "__main__":
    raise SystemExit(main())
