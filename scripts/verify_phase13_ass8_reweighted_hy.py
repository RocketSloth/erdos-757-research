#!/usr/bin/env python3
"""Phase XIII Ass8 — reweighted Henning–Yeo consequence audit.

Exact Fraction / integer arithmetic only. No OPL / Erdos-757-Research checkout.
Does NOT prove the public reweighted inequality; certifies exact consequences
and combination obstructions relative to 9001/17000.
"""
from __future__ import annotations

import json
from fractions import Fraction
from math import ceil
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase13-ass8-reweighted-hy.json"

JUMP = {1, 2, 4, 6, 8}


def g(n: int) -> int:
    return ceil(5 * n / 9)


def tau_ce(n: int) -> int:
    return n - g(n) + 1


def classical_L(n: int) -> int:
    """Minimal m forced by classical HY at a size-min CE."""
    return ceil((17 * tau_ce(n) - 5 * n) / 3)


def rh_L(n: int, h: int = 0) -> int:
    """Minimal m forced by public RH at a size-min CE (h parameter)."""
    num = 17000 * tau_ce(n) - 4009 * n - 983 * h
    if num <= 0:
        return 0
    return ceil(num / 3990)


def main() -> None:
    checks = []

    # --- R1: public arithmetic identities ---
    diff = Fraction(9001, 17000) - Fraction(9, 17)
    assert diff == Fraction(1, 17000)

    # MidInj + h=0 ⇒ 17000τ ≤ 4009n + 3990(n-2) = 7999n - 7980
    # α ≥ (9001n + 7980)/17000
    assert 4009 + 3990 == 7999
    assert 17000 - 7999 == 9001
    assert 3990 * 2 == 7980

    # With anchors p = n-m: α ≥ (9001n + 3990p - 983h)/17000
    for n, p, h in [(14, 2, 0), (20, 2, 0), (29, 3, 1), (100, 2, 0)]:
        m = n - p
        rhs = 4009 * n + 3990 * m + 983 * h
        # α ≥ n - rhs/17000 = (17000n - rhs)/17000
        num = 17000 * n - rhs
        assert num == 9001 * n + 3990 * p - 983 * h

    checks.append(
        {
            "id": "R.identities",
            "status": "ESTABLISHED",
            "9001/17000-9/17": str(diff),
            "m_le_n-2_h0_floor": "(9001n+7980)/17000",
            "anchor_form": "(9001n+3990p-983h)/17000",
        }
    )

    # --- R2: RH (h=0) strictly dominates classical×1000 ---
    # 5000n+3000m - (4009n+3990m) = 990(n-m) + n > 0 for all n≥1, all m
    dominance_rows = []
    for n, m in [(1, 0), (10, 0), (10, 8), (14, 12), (20, 18), (100, 50), (100, 98)]:
        d = (5000 * n + 3000 * m) - (4009 * n + 3990 * m)
        assert d == 990 * (n - m) + n
        assert d > 0
        dominance_rows.append({"n": n, "m": m, "classical1000_minus_RH": d})
    checks.append(
        {
            "id": "R.dominates_classical_h0",
            "status": "ESTABLISHED",
            "identity": "5000n+3000m-(4009n+3990m)=990(n-m)+n",
            "rows": dominance_rows,
            "note": "For h=0 the public RH RHS is strictly smaller than classical HY×1000 for every n≥1 and every m; +983h can erase the gap when h is large.",
        }
    )

    # --- R3: uniform >9001/17000 needs linear credit ---
    # (9001n + 3990 Q - 983h)/(17000 n) > 9001/17000
    # iff 3990 Q - 983 h > 0  (strict for each fixed n, still → 9001/17000)
    # For a larger leading constant 9002/17000: need 3990 Q - 983 h ≥ n
    assert Fraction(1, 3990) < Fraction(1, 3000)
    need_rows = []
    for n in [14, 100, 3990, 3991, 7980, 12000]:
        # h=0: Q >= ceil(n/3990) to reach leading ≥ 9002/17000 in the continuous form
        need_Q = ceil(Fraction(n, 3990))
        val = Fraction(9001 * n + 3990 * need_Q, 17000 * n)
        assert val >= Fraction(9002, 17000)
        if need_Q >= 1:
            val_m = Fraction(9001 * n + 3990 * (need_Q - 1), 17000 * n)
            assert val_m < Fraction(9002, 17000)
        need_rows.append({"n": n, "min_Q_for_ge_9002/17000": need_Q})
    # Forced MidInj credit Q=p≥2 gives only O(1): at n=12000, 2 < ceil(12000/3990)=4
    assert need_rows[-1]["min_Q_for_ge_9002/17000"] == 4
    checks.append(
        {
            "id": "R.beat_9001_threshold",
            "status": "ESTABLISHED",
            "asymp_need_h0": "Q/n > 0 with Q = p+q_eff growing; specifically Q/n ≥ 1/3990 to reach leading 9002/17000",
            "compare_classical_to_reach_9001": "classical path needed Q/n > 1/3000 just to reach 9001/17000",
            "rows": need_rows,
        }
    )

    # --- R4: vertex-deletion break-even under RH ---
    # 17000(τ-t) ≤ 4009(n-t)+3990(m-e)+983h'
    # ⇒ 17000τ ≤ 4009n+3990m+983h' + 12991 t - 3990 e
    assert 17000 - 4009 == 12991
    be = Fraction(12991, 3990)
    assert be == Fraction(12991, 3990)
    checks.append(
        {
            "id": "R.vertex_breakeven",
            "status": "ESTABLISHED",
            "e_over_t_need": str(be),
            "classical_was": "4",
            "note": "RH softens the Ass3 -4 ledger to -12991/3990 ≈ 3.2559; still requires e/t above that break-even.",
        }
    )

    # --- R5: CE floors — RH vs classical on jump residues n≤500 ---
    classical_impossible = []
    rh_impossible = []
    rh_only = []
    stricter = 0
    total_jump = 0
    detail = []
    for n in range(1, 501):
        if n % 9 not in JUMP:
            continue
        total_jump += 1
        cL = classical_L(n)
        rL = rh_L(n, 0)
        cap = n - 2 if n >= 2 else 0
        c_imp = cL > cap
        r_imp = rL > cap
        if c_imp:
            classical_impossible.append(n)
        if r_imp:
            rh_impossible.append(n)
        if r_imp and not c_imp:
            rh_only.append(n)
        if rL > cL:
            stricter += 1
        if n <= 60 or r_imp or c_imp:
            detail.append(
                {
                    "n": n,
                    "tau_CE": tau_ce(n),
                    "classical_L": cL,
                    "rh_L_h0": rL,
                    "cap": cap,
                    "classical_impossible": c_imp,
                    "rh_impossible": r_imp,
                }
            )

    # Phase XI list of classical impossibles for n≤500
    assert classical_impossible == [
        1,
        2,
        4,
        6,
        8,
        10,
        11,
        13,
        15,
        17,
        19,
        24,
        26,
        28,
    ]
    # New conditional kills under RH+h=0+MidInj
    assert rh_only == [20, 22, 35, 37]
    assert 20 in rh_impossible and 22 in rh_impossible

    # Spot-check n=20: 17000*9 = 153000 > 4009*20+3990*18 = 152000
    assert 17000 * 9 == 153000
    assert 4009 * 20 + 3990 * 18 == 152000
    assert rh_L(20, 0) == 19

    checks.append(
        {
            "id": "R.ce_floors",
            "status": "CONDITIONAL",
            "hypothesis": "public RH with h=0 + MidInj m≤n-2",
            "classical_impossible_n_le_500": classical_impossible,
            "rh_impossible_n_le_500": rh_impossible,
            "rh_only_new_kills": rh_only,
            "rh_stricter_floor_count": stricter,
            "jump_residues_n_le_500": total_jump,
            "detail_sample": detail,
            "note": "CONDITIONAL on RH. New kills 20,22,35,37 were classical saturated (m_min=n-2) survivors.",
        }
    )

    # --- R6: RH+m≤n-2 does NOT force α≥g(n) for large jump n ---
    # 9001/17000 < 5/9, so asymptotically no
    assert Fraction(9001, 17000) < Fraction(5, 9)
    gap = Fraction(5, 9) - Fraction(9001, 17000)
    survivors = []
    killed_by_floor = []
    for n in range(1, 200):
        if n % 9 not in JUMP:
            continue
        rhs = 7999 * n - 7980
        tau_max = rhs // 17000
        alpha_min = n - tau_max
        if alpha_min >= g(n):
            killed_by_floor.append(n)
        else:
            survivors.append(n)
    assert 29 in survivors  # first jump survivor under continuous floor
    assert 20 in killed_by_floor
    checks.append(
        {
            "id": "R.not_five_ninths",
            "status": "ESTABLISHED",
            "9001/17000_lt_5/9": str(gap),
            "killed_by_alpha_floor_n_lt_200": killed_by_floor,
            "survivors_n_lt_200_count": len(survivors),
            "first_survivors": survivors[:12],
            "note": "Even granting RH+h=0+m≤n-2, large jump CEs remain arithmetically feasible.",
        }
    )

    # --- R7: combination obstruction — forced credit is O(1) ---
    # A_base: p=2,q=0,Δ≤4; P=2; at large n, 2 < n/3990
    a_base = {
        "n": 14,
        "m": 12,
        "p": 2,
        "alpha": 8,
        "q_max": 0,
        "rh_slack": 4009 * 14 + 3990 * 12 - 17000 * 6,
        "classical_slack": 5 * 14 + 3 * 12 - 17 * 6,
    }
    assert a_base["rh_slack"] == 2006
    assert a_base["classical_slack"] == 4
    # Finite: with Q=2,h=0, α/n ≥ (9001n+7980)/(17000n).
    # Constant term alone beats 9002/17000 iff 7980 ≥ n; for n>7980 the ratio sits
    # in (9001/17000, 9002/17000) and → 9001/17000. No uniform c>9001/17000.
    for n in [6000, 7980, 7981, 12000, 39900]:
        ratio = Fraction(9001 * n + 7980, 17000 * n)
        assert ratio > Fraction(9001, 17000)
        if n <= 7980:
            assert ratio >= Fraction(9002, 17000)
        else:
            assert ratio < Fraction(9002, 17000)
    checks.append(
        {
            "id": "R.combination_obstruction",
            "status": "ESTABLISHED",
            "A_base": a_base,
            "claims": {
                "m_ge_L_helps_alpha_floor": "REFUTED — larger m weakens RH α lower bound",
                "critical_core_beats_uniformly": "REFUTED — A_base has q_max=0 so core adds no edge credit",
                "forced_P_beats_uniformly": "REFUTED — forced P=p≥2 is O(1); need Q/n≥1/3990 for leading 9002/17000",
                "deg_profile_prune_on_saturated_CE": "vacuous — Phase XII Δ≤4 on saturated min CEs",
            },
            "note": "Same obstruction family as Phase XII Ass4 / Phase XIII Ass3: no universal linear credit.",
        }
    )

    # --- R8: independence / preservation markers ---
    checks.append(
        {
            "id": "R.rh_independently_proved",
            "status": "INCOMPLETE",
            "reason": "no OPL Lean checkout; coefficients 4009/3990/983 and parameter h not re-derived",
        }
    )
    checks.append(
        {
            "id": "R.OL46_47",
            "status": "PRESERVED",
            "detail": "INCOMPLETE — no deg-1 ban; RH consequences do not force δ≥2",
        }
    )

    cert = {
        "phase": "XIII",
        "assignment": "Ass8",
        "date": "2026-12-02",
        "independence": "no OPL / Erdos-757-Research checkout",
        "public_form": "17000 τ ≤ 4009n + 3990m + 983h (linear F7-free 3-uniform, no 3-regular subhypergraph)",
        "public_source": "Tao optimization constants C_5b / teorth.github.io (OPL26, theorem nine001_le_sSup)",
        "preserved": ["OL-46", "OL-47"],
        "arith": "fractions.Fraction + integer ceil/floor",
        "checks": checks,
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")
    print(f"wrote {CERT}")
    print("all Ass8 checks passed")


if __name__ == "__main__":
    main()
