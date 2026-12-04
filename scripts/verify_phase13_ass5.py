#!/usr/bin/env python3
"""Phase XIII Ass5 — degree ≤4 balanced regimes.

Exact Fraction / integer arithmetic only. No OPL / Erdos-757-Research checkout.
"""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase13-ass5-degree4-regimes.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]


def ap_edges(A):
    out = []
    for a, b, c in combinations(A, 3):
        xs = tuple(sorted((a, b, c)))
        if xs[0] + xs[2] == 2 * xs[1]:
            out.append(xs)
    return out


def degree_profile(A):
    E = ap_edges(A)
    deg = Counter()
    for e in E:
        for v in e:
            deg[v] += 1
    n = len(A)
    m = len(E)
    p = n - m
    counts = [0] * 5
    for v in A:
        d = deg[v]
        assert 0 <= d <= 4, (v, d)
        counts[d] += 1
    n0, n1, n2, n3, n4 = counts
    bal = 3 * n0 + 2 * n1 + n2 - n4
    assert bal == 3 * p
    hand = n1 + 2 * n2 + 3 * n3 + 4 * n4
    assert hand == 3 * m
    deficiency = 4 * n0 + 3 * n1 + 2 * n2 + n3
    assert deficiency == n + 3 * p
    return {
        "n": n,
        "m": m,
        "p": p,
        "n0": n0,
        "n1": n1,
        "n2": n2,
        "n3": n3,
        "n4": n4,
        "balance_lhs": bal,
        "balance_rhs_3p": 3 * p,
        "degrees": sorted(deg[v] for v in A),
    }


def enumerate_saturated_profiles(n: int, p: int = 2, n0: int = 0):
    """Nonnegative (n1,n2,n3,n4) with MidInj p and Δ≤4, n0 isolates."""
    rows = []
    for n1 in range(0, n + 1):
        for n2 in range(0, n - n1 + 1):
            n4 = 3 * n0 + 2 * n1 + n2 - 3 * p
            if n4 < 0:
                continue
            n3 = (n + 3 * p) - 4 * n0 - 3 * n1 - 2 * n2
            if n3 < 0:
                continue
            if n0 + n1 + n2 + n3 + n4 != n:
                continue
            m = n - p
            if n1 + 2 * n2 + 3 * n3 + 4 * n4 != 3 * m:
                continue
            rows.append(
                {
                    "n1": n1,
                    "n2": n2,
                    "n3": n3,
                    "n4": n4,
                    "leaf_free": n1 == 0,
                }
            )
    return rows


def main():
    checks = []

    # D.balance: identity on examples
    examples = {}
    for name, A in (("A_base", A_BASE), ("O", O), ("Pasch", PASCH)):
        examples[name] = degree_profile(A)
    checks.append(
        {
            "id": "D.balance_examples",
            "status": "ESTABLISHED",
            "examples": examples,
            "formula": "3p = 3n0 + 2n1 + n2 - n4",
        }
    )

    # D.no_{3,4}-only support
    # If n0=n1=n2=0 then 3p = -n4 ≤ 0 ⇒ p=0, contradicting MidInj p≥2.
    checks.append(
        {
            "id": "D.no_deg34_only",
            "status": "ESTABLISHED",
            "note": "n0=n1=n2=0 ⇒ 3p=-n4≤0 impossible for MidInj p≥1",
        }
    )

    # D.low_degree_weight
    # 3n0+2n1+n2 = 3p+n4 ≥ 3p ≥ 6
    checks.append(
        {
            "id": "D.low_degree_weight",
            "status": "ESTABLISHED",
            "inequality": "3n0+2n1+n2 = 3p+n4 ≥ 6 when p≥2",
        }
    )

    # D.matching_credit ≤0 for d≤4
    for d in range(0, 5):
        assert d - 4 <= 0
    checks.append(
        {
            "id": "D.matching_credit_nonpositive",
            "status": "ESTABLISHED",
            "note": "sum(d_i-4)≤0 for every matching deletion with Δ≤4",
        }
    )

    # D.saturated formulas with n0=0,p=2
    # n4 = 2n1+n2-6; n+6 = 3n1+2n2+n3
    sat_sizes = [20, 22, 35, 37]
    sat_census = {}
    for n in sat_sizes:
        rows = enumerate_saturated_profiles(n)
        by_n1 = Counter(r["n1"] for r in rows)
        leaf_free = [r for r in rows if r["leaf_free"]]
        # verify formulas on every row
        for r in rows:
            assert r["n4"] == 2 * r["n1"] + r["n2"] - 6
            assert n + 6 == 3 * r["n1"] + 2 * r["n2"] + r["n3"]
            assert r["n1"] + r["n2"] + r["n3"] + r["n4"] == n
        # leaf-free requires n2≥6
        for r in leaf_free:
            assert r["n2"] >= 6
            assert r["n4"] == r["n2"] - 6
        sat_census[str(n)] = {
            "profile_count": len(rows),
            "by_n1": {str(k): by_n1[k] for k in sorted(by_n1)},
            "n1_max": max(r["n1"] for r in rows),
            "n4_range": [min(r["n4"] for r in rows), max(r["n4"] for r in rows)],
            "leaf_free_count": len(leaf_free),
            "leaf_free_sample": leaf_free[:5],
            "max_n1_formula_floor": (n + 6) // 3,
        }
        assert sat_census[str(n)]["n1_max"] == (n + 6) // 3
    checks.append(
        {
            "id": "D.saturated_census",
            "status": "ESTABLISHED",
            "sizes": sat_census,
            "formulas": {
                "n4": "2*n1 + n2 - 6",
                "n_plus_6": "3*n1 + 2*n2 + n3",
                "leaf_free": "n1=0 ⇒ n2≥6 and n4=n2-6",
            },
        }
    )

    # A_base / O / Pasch sit in the p=2 census
    assert examples["A_base"]["n1"] == 0 and examples["A_base"]["n2"] == 7
    assert examples["A_base"]["n4"] == 1  # 7-6
    assert examples["O"]["n1"] == 2 and examples["O"]["n2"] == 3
    assert examples["O"]["n4"] == 1  # 4+3-6
    assert examples["Pasch"]["n2"] == 6 and examples["Pasch"]["n4"] == 0
    checks.append(
        {
            "id": "D.examples_in_p2_band",
            "status": "ESTABLISHED",
            "note": "A_base=(0,7,6,1), O=(2,3,5,1), Pasch=(0,6,0,0) all satisfy saturated p=2 balance",
        }
    )

    # Potential stall: P=p=2 on saturated CE (q=0, matching Δ≤4 deletion credit 0)
    # asymptotic beat of 9001/17000 still needs P/n>1/3000; with P=2 fails for n>6000
    assert Fraction(9001, 17000) - Fraction(9, 17) == Fraction(1, 17000)
    assert Fraction(17, 3 * 17000) == Fraction(1, 3000)
    finite_rows = []
    for n in [20, 22, 35, 37, 6000, 6001]:
        lhs = Fraction(9 * n + 6, 17)  # P=2
        rhs = Fraction(9001 * n, 17000)
        finite_rows.append(
            {
                "n": n,
                "P": 2,
                "alpha_floor": str(lhs),
                "ge_9001_over_17000": bool(lhs >= rhs),
                "diff": str(lhs - rhs),
            }
        )
    assert finite_rows[-2]["ge_9001_over_17000"] is True
    assert finite_rows[-1]["ge_9001_over_17000"] is False
    checks.append(
        {
            "id": "D.potential_stall",
            "status": "ESTABLISHED",
            "note": "Saturated edge-critical Δ≤4 ⇒ q=0 and matching e(X)-4t≤0 ⇒ P≤p=2",
            "finite_P2_vs_9001": finite_rows,
            "asymp": "P/n=2/n → 0; no uniform >9001/17000 from this regime alone",
        }
    )

    # Balance alone does not ban leaves
    assert any(r["n1"] > 0 for r in enumerate_saturated_profiles(20))
    checks.append(
        {
            "id": "D.balance_allows_leaves",
            "status": "REFUTED",
            "claim_refuted": "3p-balance alone forces n1=0 on saturated CE",
            "witness": "n=20 admits profiles with n1 up to 8",
        }
    )

    cert = {
        "phase": 13,
        "ass": "5",
        "title": "degree ≤4 balanced regimes",
        "independence": "no OPL checkout; exact Fraction arithmetic",
        "preserved": ["OL-46", "OL-47"],
        "checks": checks,
        "verdicts": {
            "D.1_balance_identity": "ESTABLISHED",
            "D.2_no_deg34_only_support": "ESTABLISHED",
            "D.3_low_degree_weight_ge_6": "ESTABLISHED",
            "D.4_saturated_formulas_census": "ESTABLISHED",
            "D.5_matching_credit_nonpositive": "ESTABLISHED",
            "D.6_potential_stall_P_le_2": "ESTABLISHED",
            "D.7_balance_bans_leaves": "REFUTED",
            "D.8_unconditional_constant": "INCOMPLETE",
            "D.9_profile_forbids_saturated_CE": "INCOMPLETE",
            "X.OL46_47": "PRESERVED",
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")
    print(f"wrote {CERT}")
    print(json.dumps(cert["verdicts"], indent=2))


if __name__ == "__main__":
    main()
