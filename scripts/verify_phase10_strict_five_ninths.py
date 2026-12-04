#!/usr/bin/env python3
"""Verifier for Ass6 arithmetic identities (strict 5/9 / strengthened conjecture).

Exact integer arithmetic. Independence from OPL / Erdos checkout.
Exit 0 iff all checks pass.
"""
from __future__ import annotations

import hashlib
import json
from math import ceil, floor
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase10-strict-five-ninths.json"


def g(n: int) -> int:
    return ceil(5 * n / 9)


def h(n: int) -> int:
    return floor(5 * n / 9) + 1


def main():
    checks = []

    # h == g off multiples of 9; h == g+1 on multiples
    for n in range(1, 200):
        if n % 9 == 0:
            ok = h(n) == g(n) + 1 == 5 * (n // 9) + 1
        else:
            ok = h(n) == g(n)
        if not ok:
            raise SystemExit(f"h/g mismatch at n={n}")
    checks.append({"name": "h_vs_g_mod9", "n_range": "1..199", "ok": True})

    # 9α>5n ⟺ α ≥ h(n)
    for n in range(1, 100):
        for a in range(0, n + 3):
            lhs = 9 * a > 5 * n
            rhs = a >= h(n)
            if lhs != rhs:
                raise SystemExit(f"equiv fail n={n} a={a}")
    checks.append({"name": "equiv_9a_gt_5n_vs_h", "ok": True})

    # HY worst-case lower vs h at 9k
    hy_rows = []
    for k in range(1, 12):
        n = 9 * k
        m = n - 2
        tau_ub = (5 * n + 3 * m) // 17
        hy_alpha = n - tau_ub
        hy_rows.append(
            {
                "n": n,
                "hy_alpha_lower": hy_alpha,
                "g": g(n),
                "h": h(n),
                "hy_proves_h": hy_alpha >= h(n),
            }
        )
    assert hy_rows[0]["hy_proves_h"] is True  # n=9
    assert all(not r["hy_proves_h"] for r in hy_rows[1:])
    checks.append({"name": "HY_proves_h_only_n9", "rows": hy_rows, "ok": True})

    # Self-similar slack identity
    for K in range(0, 40):
        n = 11 + 9 * K
        a = 7 + 5 * K
        assert 9 * a - 5 * n == 8
        assert a == h(n) == g(n)
    checks.append({"name": "self_similar_slack8_meets_h", "ok": True})

    # Ma–Tang seed slack
    assert 9 * 8 - 5 * 14 == 2
    checks.append({"name": "A_base_slack2", "ok": True})

    report = {
        "assignment": "phase10-ass6-strict-five-ninths",
        "verdict": "OPEN_CANDIDATE",
        "n9_no_tight": "ESTABLISHED_via_HY",
        "checks": checks,
    }
    blob = json.dumps(report, sort_keys=True)
    report["certificate_sha256"] = hashlib.sha256(blob.encode()).hexdigest()
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(report, indent=2))
    print("OK", report["certificate_sha256"])
    print("wrote", CERT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
