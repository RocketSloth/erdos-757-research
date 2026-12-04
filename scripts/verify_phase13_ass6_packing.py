#!/usr/bin/env python3
"""Exact verifier for Phase XIII Ass6 source-component packing budgets.

Recomputes:
  - S_CE table on jump residues
  - (R,D) budgets 4r-5d vs S_CE
  - exact gaps g(n)-(g(n-r-d)+r) for partner-compressed source cycles
  - the spotlight identity g(n-7)+4 = g(n) on all CE residues (budget +1)
  - two-C3 overlap catalog

Exit 0 iff all expected identities hold.
"""
from __future__ import annotations

import json
from collections import Counter
from math import ceil
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase13-ass6-packing.json"

SURVIVING = (1, 2, 4, 6, 8)
EXPECTED_S = {1: -5, 2: -1, 4: -2, 6: -3, 8: -4}


def g(n: int) -> int:
    return ceil(5 * n / 9)


def S_CE(n: int) -> int:
    return 9 * (g(n) - 1) - 5 * n


def gaps_for(r: int, d: int, res: int, kmax: int = 300) -> list[int]:
    out: list[int] = []
    for k in range(0, kmax):
        n = 9 * k + res
        if n < r + d + 1:
            continue
        out.append(g(n) - (g(n - r - d) + r))
    return out


def main() -> int:
    failures: list[str] = []

    # S_CE constant per residue
    for res in SURVIVING:
        vals = {S_CE(9 * k + res) for k in range(0, 400) if 9 * k + res >= 1}
        if vals != {EXPECTED_S[res]}:
            failures.append(f"S_CE residue {res}: {vals}")

    # Spotlight: (4,3) budget +1
    if 4 * 4 - 5 * 3 != 1:
        failures.append("budget 4*4-5*3 != 1")
    for res in SURVIVING:
        gaps = gaps_for(4, 3, res)
        if not gaps or any(gap != 0 for gap in gaps):
            failures.append(f"(4,3) res {res}: expected gap 0, got {Counter(gaps)}")
        if not (1 > EXPECTED_S[res]):
            failures.append(f"(4,3) should overdraw S_CE at res {res}")

    # Also check g(n-7)+4 vs g(n) on all residues 0..8
    for res in range(9):
        for k in range(0, 200):
            n = 9 * k + res
            if n < 8:
                continue
            gap = g(n) - (g(n - 7) + 4)
            expect = -1 if res == 0 else 0
            if gap != expect:
                failures.append(f"g(n-7)+4 identity fail n={n}: gap={gap}")
                break

    catalog = [
        # name, r, d, frac_survive residues, exact_kill residues
        ("C3_P3", 3, 3, {2, 4, 6}, {1, 8}),
        ("C4_P2", 4, 2, set(), {1, 2, 4, 6, 8}),
        ("C4_P3", 4, 3, set(), {1, 2, 4, 6, 8}),
        ("C4_P4", 4, 4, {2, 4, 6, 8}, {1}),
        ("C5_P3", 5, 3, set(), {1, 2, 4, 6, 8}),
        ("C6_P2", 6, 2, set(), {1, 2, 4, 6, 8}),
        ("two_C3_share0", 6, 6, {1, 2, 4, 6, 8}, set()),
        ("two_C3_share1", 6, 5, {2}, {1, 4, 6, 8}),
        ("two_C3_share2", 6, 4, set(), {1, 2, 4, 6, 8}),
        ("two_C3_share3", 6, 3, set(), {1, 2, 4, 6, 8}),
        ("closed4_iso", 2, 2, {2, 4}, {1, 6, 8}),
    ]

    cert_rows = []
    for name, r, d, frac_surv, exact_kill in catalog:
        budget = 4 * r - 5 * d
        row = {
            "name": name,
            "r": r,
            "d": d,
            "budget": budget,
            "per_residue": {},
        }
        for res in SURVIVING:
            S = EXPECTED_S[res]
            frac = budget <= S
            if frac != (res in frac_surv):
                failures.append(
                    f"{name} res {res}: frac_surv={frac}, expected {res in frac_surv}"
                )
            gaps = gaps_for(r, d, res)
            always_kill = bool(gaps) and all(gap <= 0 for gap in gaps)
            always_miss = bool(gaps) and all(gap > 0 for gap in gaps)
            if (res in exact_kill) != always_kill:
                failures.append(
                    f"{name} res {res}: always_kill={always_kill}, "
                    f"expected {res in exact_kill}, gaps={Counter(gaps)}"
                )
            if frac and not always_miss:
                # fractional survivor must have strictly positive exact gap
                failures.append(
                    f"{name} res {res}: frac survivor without positive gaps {Counter(gaps)}"
                )
            row["per_residue"][str(res)] = {
                "S_CE": S,
                "budget_gt_S": budget > S,
                "exact_gap_counter": {str(k): v for k, v in sorted(Counter(gaps).items())},
                "exact_always_kills_CE": always_kill,
            }
        cert_rows.append(row)

    # chi(C_k) lower bounds on |P|
    for k, chi in [(3, 3), (4, 2), (5, 3), (6, 2), (7, 3), (8, 2)]:
        if (2 if k % 2 == 0 else 3) != chi:
            failures.append(f"chi(C_{k}) mismatch")

    # Budget monotonicity: fewer partners ⇒ larger budget
    for k in (3, 4, 5, 6):
        chi = 2 if k % 2 == 0 else 3
        b_minP = 4 * k - 5 * chi
        b_maxP = 4 * k - 5 * k
        if b_minP < b_maxP:
            failures.append(f"C{k}: compressed budget should dominate max-P budget")

    cert = {
        "title": "Phase XIII Ass6 source-component packing certificates",
        "created_local_america_chicago": "2026-12-02",
        "independence": "Store-only; no OPL / Erdos-757-Research checkout used",
        "definitions": {
            "g(n)": "ceil(5n/9)",
            "S_CE": "9*(g(n)-1)-5n",
            "budget": "4*|R|-5*|D|",
            "spotlight": "4*4-5*3=1 for source C4 with |P|=3",
        },
        "global_slack_S_CE": {str(k): v for k, v in EXPECTED_S.items()},
        "spotlight_budget_1": {
            "r": 4,
            "d": 3,
            "budget": 1,
            "exact_identity": "g(n-7)+4 = g(n) on all n mod 9 in {1,2,3,4,5,6,7,8}; = g(n)+1 on n≡0",
            "frac_kills_all_CE_residues": True,
            "exact_kills_all_CE_residues": True,
        },
        "ass6_catalog": cert_rows,
        "failures": len(failures),
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")

    if failures:
        print("FAILURES:")
        for f in failures[:60]:
            print(" ", f)
        print(f"total={len(failures)}")
        return 1

    print("OK: Phase XIII Ass6 packing identities verified")
    print("S_CE:", EXPECTED_S)
    print("spotlight budget 4*4-5*3 =", 4 * 4 - 5 * 3)
    print("wrote", CERT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
