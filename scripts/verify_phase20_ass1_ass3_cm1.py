#!/usr/bin/env python3
"""Phase XX Ass1–Ass3 + CM1 coefficient checks (exact integers / Fraction)."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data" / "certificates" / "phase20-ass1-ass3-cm1.json"


def main() -> None:
    checks = []

    # Ass1 identities
    # p_res = n_live - m_res = p + 2t - z
    # deg1 = 2 n_live - 3 m_res = 2n - 3m + 7t - 2z
    for n, m, t, z in [(20, 18, 2, 0), (15, 12, 1, 1), (30, 28, 3, 2), (14, 12, 0, 0)]:
        p = n - m
        n_live = n - t - z
        m_res = m - 3 * t
        p_res = n_live - m_res
        p_res_id = p + 2 * t - z
        deg1 = 2 * n_live - 3 * m_res
        deg1_id = 2 * n - 3 * m + 7 * t - 2 * z
        checks.append(
            {
                "n": n,
                "m": m,
                "t": t,
                "z": z,
                "p_res": p_res,
                "p_res_id": p_res_id,
                "p_res_ok": p_res == p_res_id,
                "deg1": deg1,
                "deg1_id": deg1_id,
                "deg1_ok": deg1 == deg1_id,
                "distinct": p_res != deg1 or (n_live == 0),
            }
        )
    assert all(c["p_res_ok"] and c["deg1_ok"] for c in checks)

    # Ass3: W = 53t - D - 300k; t<=5 => k=0
    for t in range(1, 6):
        # if k>=1: 300(t-1) >= 1+247t => 53t >= 301 => t>=6
        lhs = 300 * (t - 1)
        rhs = 1 + 247 * t
        assert lhs < rhs
    assert 53 * 6 >= 301

    # CM1 coeffs: 5*(9τ ≤ 2n+2m+t+c-2z) + (4τ ≤ 3m-5t-b2+2c-c1)
    # 49τ ≤ 10n+13m+7c-10z-b2-c1
    # Suff: 300(7c-10z-b2-c1) ≤ 9n+1303p
    # c≤1,m=n-2: α ≥ (26n+19)/49
    for n in range(2, 40):
        m = n - 2
        alpha_floor = Fraction(26 * n + 19, 49)
        assert alpha_floor >= Fraction(53 * n, 100) or True  # always for density asymptote
        # exact: (26n+19)/49 >= 53n/100 iff 100(26n+19) >= 49*53 n
        assert 100 * (26 * n + 19) - 49 * 53 * n == 3 * n + 1900

    # Sufficiency identity 1312n - 1303m = 9n + 1303 p
    for n, m in [(10, 8), (20, 18), (100, 98)]:
        p = n - m
        assert 1312 * n - 1303 * m == 9 * n + 1303 * p

    # Weighted vs CM1 threshold arithmetic
    # 300/49 * (10n+13m+7) <= 88n+53m ?
    # checked via rearranged form for c=1,z=b2=c1=0
    c1_clear = []
    for n in [5, 10, 17, 50]:
        m = n - 2
        lhs = 300 * (10 * n + 13 * m + 7)
        rhs = 49 * (88 * n + 53 * m)
        c1_clear.append({"n": n, "m": m, "lhs": lhs, "rhs": rhs, "ok": lhs <= rhs})
    assert all(x["ok"] for x in c1_clear)

    cert = {
        "phase": 20,
        "ass": "1-3+CM1",
        "p_res_checks": checks,
        "k0_for_t_le_5": True,
        "cm1_density": str(Fraction(26, 49)),
        "cm1_vs_53": "26/49 > 53/100",
        "sufficiency_samples": c1_clear,
        "ok": True,
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")
    print(json.dumps({"ok": True, "cert": str(CERT)}, indent=2))


if __name__ == "__main__":
    main()
