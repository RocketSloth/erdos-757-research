#!/usr/bin/env python3
"""Phase XV Ass8 — universal Q-bound obstruction from EX/QI/MR/FS.

Exact Fraction arithmetic only. No OPL / Erdos-757-Research checkout.

Records the mathematical obstruction (not a search failure):
  - QI feasible region includes all-k_x≤1 (B=0)
  - MR gives only constant floor Q≥⌈p/2⌉ on p=2
  - FS floors are conditional on packings
  - S_K: Q=3+K, n=11+9K, Q/n→1/9 with excess 16/(9(11+9K))
  - gap 1/9 − 501/8500 = 3991/76500

Also confirms Ass4 QI.2 promotion prior (EX1 audit present).
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase15-ass8-universal-q-bound.json"

EX_AUDIT = STORE / "internal/phase15-private-edge-exchange-audit.md"
QI_AUDIT = STORE / "internal/phase15-exchange-inequalities-audit.md"
MR_AUDIT = STORE / "internal/phase15-matching-resilience-audit.md"
FS_AUDIT = STORE / "internal/phase15-full-star-packing-audit.md"
SK_CENSUS = STORE / "internal/phase14-construction-grouping-census.md"
ASS4_CERT = STORE / "data/certificates/phase15-ass4-exchange-inequalities.json"


def sk_qn(K: int) -> Fraction:
    return Fraction(3 + K, 11 + 9 * K)


def sk_excess(K: int) -> Fraction:
    """Q/n − 1/9 = 16 / (9(11+9K))."""
    return Fraction(16, 9 * (11 + 9 * K))


def first_K_below(target: Fraction) -> int | None:
    """Smallest K≥0 with Q/n < target, or None if target ≤ 1/9."""
    if target <= Fraction(1, 9):
        return None
    # K > (3 − 11t)/(9t − 1)
    t = target
    bound = (3 - 11 * t) / (9 * t - 1)
    K = max(0, int(bound) + 1)
    while sk_qn(K) >= t:
        K += 1
        if K > 10**7:
            raise RuntimeError("search overflow")
    return K


def B_minus_s_contrib(k: int) -> Fraction:
    return Fraction(k * (k - 2), 2)


def main():
    missing = [p for p in (EX_AUDIT, QI_AUDIT, MR_AUDIT, FS_AUDIT, SK_CENSUS) if not p.exists()]
    if missing:
        raise SystemExit(f"missing priors: {missing}")

    gap = Fraction(1, 9) - Fraction(501, 8500)
    assert gap == Fraction(3991, 76500)

    # S_K identities
    sk_rows = []
    for K in range(0, 6):
        qn = sk_qn(K)
        ex = sk_excess(K)
        assert qn - Fraction(1, 9) == ex
        assert Fraction(3 + K, 11 + 9 * K) == qn
        # slack 9α − 5n = 8 with α = 7+5K, n=11+9K
        n = 11 + 9 * K
        alpha = 7 + 5 * K
        Q = 3 + K
        assert 2 * alpha - n == Q
        assert 9 * alpha - 5 * n == 8
        sk_rows.append(
            {
                "K": K,
                "n": n,
                "Q": Q,
                "Qn": str(qn),
                "excess_over_1_9": str(ex),
                "slack_9a_5n": 8,
            }
        )

    # Per-k contributions to B−s
    contrib = {k: str(B_minus_s_contrib(k)) for k in range(0, 5)}
    assert B_minus_s_contrib(1) == Fraction(-1, 2)
    assert B_minus_s_contrib(2) == 0
    assert B_minus_s_contrib(3) == Fraction(3, 2)
    assert B_minus_s_contrib(4) == 4

    # Margin thresholds vs S_K
    margin_cases = []
    for name, eps in [
        ("zero", Fraction(0)),
        ("half_gap", gap / 2),
        ("exact_gap", gap),
        ("gap_plus_1_76500", gap + Fraction(1, 76500)),
        ("double_gap", 2 * gap),
    ]:
        target = Fraction(501, 8500) + eps
        K_fail = first_K_below(target)
        margin_cases.append(
            {
                "name": name,
                "eps": str(eps),
                "target_Qn": str(target),
                "target_minus_1_9": str(target - Fraction(1, 9)),
                "first_K_with_Qn_below_target": K_fail,
                "Qn_at_that_K": None if K_fail is None else str(sk_qn(K_fail)),
            }
        )

    # p=2 need for 5n/9 via QI: B−s ≥ (n−18)/9
    need_rows = []
    for n in (11, 14, 20, 29, 38, 100):
        need = Fraction(n - 18, 9)
        need_rows.append(
            {
                "n": n,
                "need_B_minus_s": str(need),
                "spread_B_minus_s_max": "0 (actually −s ≤ 0)",
                "spread_suffices": need <= 0,
            }
        )

    # Ass4 cert QI.2 promotion check
    ass4 = json.loads(ASS4_CERT.read_text()) if ASS4_CERT.exists() else None
    qi2_status = None
    if ass4:
        for c in ass4.get("claims", []):
            if c.get("id") == "QI.2":
                qi2_status = c.get("status")

    # QI audit text must mention ESTABLISHED for QI.2 after promotion
    qi_text = QI_AUDIT.read_text()
    qi2_promoted_in_audit = (
        "QI.2" in qi_text
        and "**`ESTABLISHED`** (EX1 prior)" in qi_text
    )

    claims = [
        {
            "id": "UQ.0",
            "claim": "Ass4 QI.2 promoted unconditional via EX1",
            "status": "ESTABLISHED",
            "ass4_cert_QI2": qi2_status,
            "ass4_audit_promoted": qi2_promoted_in_audit,
        },
        {
            "id": "UQ.1",
            "claim": "EX+QI ⇒ uniform Q≥n/9 or Q/n≥501/8500+ε",
            "status": "REFUTED",
            "obstruction": "spread k_x≤1 feasible ⇒ B−s=−s; cannot force (n−18)/9",
        },
        {
            "id": "UQ.2",
            "claim": "MR1–3 ⇒ same",
            "status": "REFUTED",
            "obstruction": "only constant floor Q≥⌈p/2⌉=1 on p=2",
        },
        {
            "id": "UQ.3",
            "claim": "FS.1–9 ⇒ same",
            "status": "REFUTED",
            "obstruction": "floors conditional on packing existence; Pasch empty",
        },
        {
            "id": "UQ.4",
            "claim": "Combined EX/QI/MR/FS ⇒ same",
            "status": "REFUTED",
            "obstruction": "conjunction still admits spread+sparse-star+S_K wall",
        },
        {
            "id": "UQ.5",
            "claim": "Exchange-critical decompositions force one-credit/9 universally",
            "status": "REFUTED",
            "obstruction": "EX does not force any k_x≥2 cluster",
        },
        {
            "id": "UQ.6",
            "claim": "S_K one-credit/9 is asymptotic wall for the toolkit",
            "status": "ESTABLISHED",
        },
        {
            "id": "UQ.7",
            "claim": "Exact gap 1/9 − 501/8500 = 3991/76500",
            "status": "ESTABLISHED",
            "value": str(gap),
        },
        {
            "id": "UQ.8",
            "claim": "Improved universal constant",
            "status": "NOT_CLAIMED",
        },
        {
            "id": "OL-46/47",
            "claim": "OL-46/47",
            "status": "INCOMPLETE",
        },
    ]

    # Sanity: promotion must be visible
    if qi2_status != "ESTABLISHED":
        # Allow running before Ass4 cert regen; still require audit promotion text
        if not qi2_promoted_in_audit:
            raise SystemExit("QI.2 not promoted in Ass4 audit")

    cert = {
        "assignment": "Phase XV Ass8",
        "title": "Universal Q lower bound obstruction (EX/QI/MR/FS)",
        "independence": "store-only; exact integers/Fraction; no OPL",
        "date": "2026-12-02",
        "priors_present": {
            "EX": str(EX_AUDIT),
            "QI": str(QI_AUDIT),
            "MR": str(MR_AUDIT),
            "FS": str(FS_AUDIT),
            "S_K_census": str(SK_CENSUS),
        },
        "claims": claims,
        "thresholds": {
            "five_ninths": "Q >= n/9 <=> alpha >= 5n/9",
            "beat_9001_17000": "Q/n >= 501/8500 <=> alpha/n >= 9001/17000",
            "gap_1_9_vs_501_8500": str(gap),
            "S_K_Qn_limit": "1/9",
            "S_K_excess": "16/(9(11+9K))",
        },
        "B_minus_s_per_k": contrib,
        "S_K_rows": sk_rows,
        "margin_vs_S_K": margin_cases,
        "QI_p2_need_for_5n9": need_rows,
        "obstruction_summary": {
            "QI_spread": "all k_x in {0,1} ⇒ B=0, B−s=−s; EX1 vacuous",
            "MR_floor": "Q >= ceil(p/2) = 1 on p=2 empty packing",
            "FS_conditional": "Q >= ceil((p+u+z)/2) only when packing exists",
            "S_K_wall": "Q/n → 1/9 from above; one net credit per 9 verts",
            "no_exchange_critical_force": "toolkit does not force k_x≥2",
            "conclusion": (
                "EX/QI/MR/FS cannot prove Q≥n/9 or Q/n≥501/8500+ε; "
                "no improved universal constant claimed"
            ),
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")
    print(f"wrote {CERT}")
    print("gap=", gap)
    print("QI.2 ass4_cert=", qi2_status, "audit_promoted=", qi2_promoted_in_audit)
    for c in claims:
        print(f"  {c['id']}: {c['status']}")


if __name__ == "__main__":
    main()
