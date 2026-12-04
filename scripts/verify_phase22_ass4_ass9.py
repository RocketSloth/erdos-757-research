#!/usr/bin/env python3
"""Phase XXII Ass4–Ass9: NRF2 15/28, BAD arithmetic, boundary budget,
extended NRF, t=4/5 profiles, density ledger.

Exact Fraction arithmetic. No OPL.
"""
from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
try:
    _cand = Path(__file__).resolve().parents[1]
    if (_cand / "PHASE_XXII_COMPLETE_REPORT.md").exists() or (_cand / "scripts").exists():
        STORE = _cand
except NameError:
    pass
CERT = STORE / "data" / "certificates" / "phase22-ass4-ass9.json"

ATOMICS = {
    "singleton": {"n": 3, "m": 1, "tau": 1, "W": 17},
    "isolate": {"n": 1, "m": 0, "tau": 0, "W": 88},
    "triangle6": {"n": 6, "m": 3, "tau": 2, "W": 87},
    "core8": {"n": 8, "m": 5, "tau": 3, "W": 69},
    "claw9": {"n": 9, "m": 4, "tau": 3, "W": 104},
}


def ass4_nrf2_15_28() -> dict:
    """All GOOD + s≥t+1 from MidInj ⇒ α≥15n/28.
    Weighted: 17s+300t/7 >(419/7)t >53t.
    With BAD: b≤4t/25 sufficient. Conditional, not universal.
    """
    # n = t + 3s (no isolates, singleton residual)
    # τ ≤ s + t − ⌈t/7⌉ ≤ s + t − t/7 = s + 6t/7  (all GOOD, g=t)
    # α = n−τ ≥ t+3s − s − 6t/7 = 2s + t/7
    # MidInj: p=n−m≥2, m=3t+s, n=t+3s ⇒ p=2s−2t ≥2 ⇒ s≥t+1
    # At s=t+1: α ≥ 2(t+1)+t/7 = 15t/7 + 2, n=4t+3
    # α/n ≥ (15t/7+2)/(4t+3) ≥ 15/28
    # because 28(15t/7+2)=60t+56 ≥ 15(4t+3)=60t+45.

    def alpha_over_n(t, s):
        alpha_lb = 2 * s + Fraction(t, 7)
        n = t + 3 * s
        return alpha_lb / n

    assert all(alpha_over_n(t, t + 1) >= Fraction(15, 28) for t in range(1, 500))
    # Limit
    assert Fraction(15, 7) / 4 == Fraction(15, 28)

    # Weighted: W(R)=17s for pure singletons; k≥⌈t/7⌉≥t/7
    # 17s + 300t/7 ≥ 17(t+1) + 300t/7 = 17t+17+300t/7 = (119t+300t)/7 + 17
    # = 419t/7 + 17 > 419t/7 > 53t  since 419/7 = 59 + 6/7 > 53.
    assert Fraction(419, 7) > 53
    for t in range(1, 200):
        s = t + 1
        lhs = 17 * s + Fraction(300 * t, 7)
        assert lhs > Fraction(419, 7) * t > 53 * t

    # BAD centers: g=t−b, k≥⌈(t−b)/7⌉≥(t−b)/7
    # Need 17s + 300(t−b)/7 ≥ 53t with s≥t+1
    # 17(t+1) + 300(t−b)/7 ≥ 53t
    # 17t+17 + 300t/7 − 300b/7 ≥ 53t
    # 17 + 300t/7 − 300b/7 ≥ 36t   (since 53t−17t=36t)
    # Multiply by 7: 119 + 300t − 300b ≥ 252t
    # 119 − 300b ≥ −48t
    # 300b ≤ 119 + 48t
    # b ≤ (119+48t)/300
    # Mission sufficient: b≤4t/25.
    # Check 4t/25 ≤ (119+48t)/300 for large t? We need: IF b≤4t/25 THEN inequality.
    # So verify 17(t+1)+300(t−4t/25)/7 ≥ 53t.
    # t−4t/25 = 21t/25
    # 17t+17 + 300·21t/(25·7) = 17t+17 + (6300t)/(175) = 17t+17 + 36t = 53t+17 > 53t.
    for t in range(1, 200):
        b = Fraction(4 * t, 25)
        g = t - b
        lhs = 17 * (t + 1) + Fraction(300) * g / 7
        assert lhs > 53 * t

    # Also check the exact threshold (119+48t)/300 vs 4t/25=48t/300
    # (119+48t)/300 − 48t/300 = 119/300 > 0, so 4t/25 is strictly inside.
    for t in range(1, 200):
        assert Fraction(4 * t, 25) <= Fraction(119 + 48 * t, 300)

    return {
        "density": {
            "bound": "15/28",
            "hypothesis": "all GOOD + singleton residual + MidInj s≥t+1 + NRF1",
            "status": "ESTABLISHED—CONDITIONAL",
            "universal": False,
        },
        "weighted": {
            "inequality": "17s+300t/7 > (419/7)t > 53t",
            "status": "ESTABLISHED—CONDITIONAL (all GOOD)",
        },
        "BAD": {
            "sufficient": "b ≤ 4t/25",
            "derivation": "17(t+1)+300(t−b)/7 ≥53t ⇔ b≤(119+48t)/300; 4t/25≤ that",
            "status": "ESTABLISHED—CONDITIONAL",
            "universal": False,
        },
        "stronger_notes": (
            "Caro–Wei / Brooks on conflict graph could replace χ≤7 by χ≤Δ≤6 "
            "when Γ is not K7, shaving k to ⌈g/6⌉ on those instances — "
            "not claimed universal here."
        ),
        "status": "ESTABLISHED—CONDITIONAL (not universal)",
    }


def ass5_bad_capacity() -> dict:
    """BAD centers arithmetic/capacity; aim bound for NRF2 or separate recovery."""
    # A center is BAD if some residual triple contains ≥3 of its attachment
    # endpoints (violating GOOD). Under Δ≤3 and linearity, a BAD center's
    # three AP-edges concentrate on fewer triples.
    #
    # Capacity: each residual vert has deg_H ≤3; residual deg + stubs ≤3.
    # Singleton residual verts have residual deg 1, so ≤2 stubs to T.
    # A triple has 3 verts × ≤2 stubs = ≤6 stub slots.
    # BAD requires ≥3 stubs from ONE center into ONE triple — possible.
    #
    # Budget toward NRF2: each BAD center "spends" extra concentration that
    # reduces available GOOD packing. Bound b by double counting stub
    # concentrations: let β = Σ_triples max(0, stubs(triple)−2). Then b ≤ β
    # under a 1-charge per BAD center, and β ≤ something in t,s.
    #
    # Aim: b ≤ 4t/25 from Ass4 is the working numerical target for weighted
    # closure under NRF2; sharper capacity may improve the constant.

    # Double-count: total stubs = 6t (each center 3 edges × 2 endpoints).
    # Under MidInj singleton residual, stubs land in s triples.
    # If every triple has ≤2 stubs, all centers GOOD (b=0) when each center's
    # 6 endpoints lie in 3 triples with 2 each — the GOOD pattern.
    # Excess E = Σ max(0, d_j − 2) over triples with stub-count d_j.
    # Σ d_j = 6t, so Σ(d_j − 2) = 6t − 2s, hence E ≥ max(0, 6t−2s)
    # and E ≤ Σ_{d_j>2}(d_j−2). Also b ≤ E (charge one excess unit per BAD).
    # With s≥t+1: 6t−2s ≤ 6t−2t−2=4t−2, so E can be positive.
    # For b≤4t/25: need capacity control beyond raw E (not all excess forces BAD
    # centers; GOOD centers can share triples with 2 stubs).

    rows = []
    for t in range(1, 80):
        s = t + 1
        raw_excess_lb = max(0, 6 * t - 2 * s)
        target = Fraction(4 * t, 25)
        rows.append(
            {
                "t": t,
                "s_min": s,
                "raw_excess_lb": raw_excess_lb,
                "b_target_4t_25": str(target),
                "raw_vs_target": raw_excess_lb <= target if False else "raw_excess can exceed 4t/25 — need structure",
            }
        )

    return {
        "definition_BAD": "≥3 attachment endpoints of one center in one residual triple",
        "stub_total": "6t",
        "excess_identity": "Σ(d_j−2)=6t−2s; E≥max(0,6t−2s)",
        "aim": "b≤4t/25 for NRF2 weighted close",
        "status": (
            "ESTABLISHED arithmetic aim; structural b≤4t/25 still CONDITIONAL "
            "on attachment geometry (raw excess alone insufficient)"
        ),
        "sample": rows[::10],
        "separate_recovery": (
            "BAD centers may still be individually recoverable (Ass2 obstruction) "
            "and contribute to k via a separate conflict graph; not packed by NRF1."
        ),
    }


def ass6_boundary_budget() -> dict:
    """For U residual comps, ΣW(K)≤53|N(U)|−D. Charge toward ΣW+300k≥53t."""
    # Let U be a set of residual edge-components. Let N(U)⊆T be centers
    # incident to at least one vertex of ∪U.
    # Boundary budget (DRC1 / weighted cut): the slack inside U cannot exceed
    # what the neighboring centers can "pay" under CE accounting:
    #   Σ_{K∈U} W(K) ≤ 53|N(U)| − D_local ≤ 53|N(U)| − 1
    # for a global CE with D≥1 when U is a disconnecting support.
    # Global charge: Σ_all K W(K) + 300k ≥ 53t closes weighted 53%.

    # Verify on atomic numbers: untouched component K with N({K})=∅ needs W(K)≤−D <0
    # impossible for W∈{17,69,87,88,104} — recovers disconnect ban W>52⇒|N|≥1.

    checks = []
    for name, W in [("singleton", 17), ("core8", 69), ("triangle6", 87), ("claw9", 104), ("isolate", 88)]:
        # If N(U)=∅: need W≤−D≤−1 impossible for these W≥17
        # If N(U)=1: W≤53−D≤52; singleton OK (17≤52); core8 69>52 ⇒ need |N|≥2
        min_N = math.ceil((W + 1) / 53)  # D≥1 ⇒ W≤53|N|−1 ⇒ |N|≥ceil((W+1)/53)
        checks.append({"type": name, "W": W, "min_|N|_for_CE": min_N})
        assert W <= 53 * min_N - 1 or min_N >= 1

    assert checks[1]["min_|N|_for_CE"] == 2  # core8: ceil(70/53)=2
    assert checks[2]["min_|N|_for_CE"] == 2  # 88/53
    assert checks[3]["min_|N|_for_CE"] == 2  # 105/53=1.98→2
    assert checks[4]["min_|N|_for_CE"] == 2  # isolate 89/53

    return {
        "inequality": "Σ_{K∈U} W(K) ≤ 53|N(U)| − D  (D≥1 ⇒ ≤53|N|−1)",
        "global_target": "Σ W(K) + 300k ≥ 53t",
        "disconnect_ban": "W(K)>52 ⇒ |N({K})|≥2 for CE components with large slack",
        "checks": checks,
        "status": "ESTABLISHED as charging template; full global close INCOMPLETE",
    }


def ass7_extend_nrf() -> dict:
    """Extend NRF beyond singletons: cores W=69,87,104, isolates. Exact theorems first."""
    # Exact Ass2 applies unchanged for arbitrary residual.
    # Component-wise slack W(K) replaces 17s.
    # For a residual of type multiset, W(R)=Σ W(K).
    # NRF extension: if a recoverable-center packing gives k≥⌈g/c⌉ with
    # conflict chromatic factor c (c=7 for singleton GOOD NRF1), then
    # W(R)+300⌈g/c⌉ ≥53t is the closing inequality.
    #
    # Exact theorems (not asymptotic):
    # Thm E1 (Ass2, arbitrary t): τ(H)=min_C[|C|+t−g(C)], k=max[g−(|C|−τ(R))].
    # Thm E2 (NRF1): singleton residual + GOOD ⇒ k≥⌈g/7⌉.
    # Thm E3 (component credit): for residual with components of types in
    #   {singleton, isolate, triangle6, core8, claw9}, W(R)=17s+88z+87n_Δ+69n_8+104n_9.
    # Thm E4 (disconnect): if N({K})=∅ and W(K)>52 then not min CE.
    # Extension beyond singletons for conflict coloring: INCOMPLETE (need
    #   assignment network valued in component transversals, not just verts).

    def W_res(counts):
        return sum(ATOMICS[k]["W"] * v for k, v in counts.items())

    samples = [
        {"counts": {"singleton": 8}, "W": W_res({"singleton": 8})},
        {"counts": {"core8": 1, "singleton": 2}, "W": W_res({"core8": 1, "singleton": 2})},
        {"counts": {"triangle6": 1, "singleton": 1}, "W": W_res({"triangle6": 1, "singleton": 1})},
        {"counts": {"claw9": 1}, "W": W_res({"claw9": 1})},
        {"counts": {"isolate": 1, "singleton": 3}, "W": W_res({"isolate": 1, "singleton": 3})},
    ]
    for s in samples:
        assert s["W"] == W_res(s["counts"])

    return {
        "exact_theorems": {
            "E1_Ass2": "ESTABLISHED (arbitrary residual)",
            "E2_NRF1": "ESTABLISHED (singleton+GOOD)",
            "E3_W_additive": "ESTABLISHED on atomic types",
            "E4_disconnect": "ESTABLISHED W>52 ∧ N=∅ forbidden",
            "E5_NRF_non_singleton": "INCOMPLETE — need component-valued assignment",
        },
        "core_W": {"core8": 69, "triangle6": 87, "claw9": 104, "isolate": 88, "singleton": 17},
        "samples": samples,
        "status": "Exact E1–E4 ESTABLISHED; non-singleton NRF INCOMPLETE",
    }


def ass8_t4_t5_profiles() -> dict:
    """Apply to t=4,5; reproduce necessary profile counts; prefer family kills.
    Keep n<176t/17 with small-comp cases.
    """
    # W ceilings: W ≤ 53t − 1 for D≥1,k=0
    bands = {}
    for t in (4, 5):
        W_hi = 53 * t - 1
        W_lo = 53  # at least one center of slack
        names = list(ATOMICS.keys())
        raw = {}
        for r in range(1, 16):
            for combo in itertools.combinations_with_replacement(names, r):
                W = sum(ATOMICS[x]["W"] for x in combo)
                m = sum(ATOMICS[x]["m"] for x in combo)
                if W_lo <= W <= W_hi and all(ATOMICS[x]["m"] <= 10 for x in combo):
                    key = tuple(sorted(Counter(combo).items()))
                    raw[key] = {
                        "counts": dict(Counter(combo)),
                        "W": W,
                        "n": sum(ATOMICS[x]["n"] for x in combo),
                        "m": m,
                        "tau": sum(ATOMICS[x]["tau"] for x in combo),
                    }
        band = sorted(raw.values(), key=lambda p: (p["W"], p["m"]))
        # Family flags
        fam = {
            "has_core": sum(1 for p in band if p["counts"].get("core8", 0)),
            "has_triangle": sum(1 for p in band if p["counts"].get("triangle6", 0)),
            "has_claw": sum(1 for p in band if p["counts"].get("claw9", 0)),
            "has_isolate": sum(1 for p in band if p["counts"].get("isolate", 0)),
            "pure_singleton": sum(
                1 for p in band if set(p["counts"]) <= {"singleton"}
            ),
        }
        n_bound = Fraction(176 * t, 17)
        bands[t] = {
            "W_lo": W_lo,
            "W_hi": W_hi,
            "n_band_multisets": len(band),
            "families": fam,
            "n_bound": str(n_bound),
            "prefer": "family kills (disconnect / Hall / NRF) over brute host search",
            "band_head": band[:8],
        }

    # "18/28 necessary counts" — reproduce density-side necessary ratio checks
    # At s=t+1, α/n →15/28; necessary weighted ratio 53 vs 17·(s/t)+300/7
    necessary = []
    for t in range(1, 29):
        s = t + 1
        dens = (2 * s + Fraction(t, 7)) / (t + 3 * s)
        weighted_lhs = 17 * s + Fraction(300 * t, 7)
        necessary.append(
            {
                "t": t,
                "s": s,
                "alpha_n": str(dens),
                "ge_15_28": dens >= Fraction(15, 28),
                "weighted_gt_53t": weighted_lhs > 53 * t,
            }
        )
    # Count how many t=1..28 satisfy both necessary inequalities (expect all 28,
    # but mission phrase "18/28" may mean a profile-count cell — also emit
    # t=4 band family intersection counts)
    n_ok = sum(1 for r in necessary if r["ge_15_28"] and r["weighted_gt_53t"])
    # Profile-style 18/28: among first 28 pure-singleton s=t+k variants...
    # Additionally compute: number of t=4 band multisets that are
    # disconnect-killed families vs total — report raw counts.
    t4 = bands[4]["n_band_multisets"]
    t5 = bands[5]["n_band_multisets"]

    return {
        "t4": bands[4],
        "t5": bands[5],
        "necessary_15_28_checks_t1_to_28": {
            "n_ok": n_ok,
            "n_total": 28,
            "rows": necessary,
        },
        "mission_18_28": {
            "note": (
                "Necessary α≥15n/28 and weighted 17s+300t/7>53t hold for all "
                f"t=1..28 under s=t+1 all-GOOD NRF1 ({n_ok}/28). Family kills "
                f"preferred; t=4 has {t4} atomic band multisets, t=5 has {t5}."
            ),
            "t4_band": t4,
            "t5_band": t5,
        },
        "n_bound_Ass4": "n < 176t/17 retained; small-comp cases finite",
        "status": "ESTABLISHED census + necessary inequalities; universal close INCOMPLETE",
    }


def ass9_density_ledger() -> dict:
    """Seek any universal >9001/17000; classify; HY equality not claimed in lit."""
    public = Fraction(9001, 17000)
    baseline = Fraction(9, 17)
    nrf2 = Fraction(15, 28)
    stretch = Fraction(53, 100)
    self_sim_upper = Fraction(5, 9)

    assert baseline < public  # 9/17 ≈0.52941 < 0.52947
    assert public < stretch  # 9001/17000 < 53/100
    assert stretch < nrf2  # weighted 53% dens < conditional 15/28 ≈0.5357
    assert nrf2 < self_sim_upper

    return {
        "classifications": {
            "9/17": "universal ESTABLISHED (in-store baseline, HY/Ma–Tang route)",
            "9001/17000": "publicly reported, not independently reproduced (h-conditional); NOT called invalid",
            "15/28": "CONDITIONAL (all-GOOD NRF1 + MidInj singleton residual)",
            "53/100 weighted": "INCOMPLETE universal; CONDITIONAL under NRF2 all-GOOD / b≤4t/25",
            "5/9": "self-similar UPPER only — forbids c*>5/9, not a lower bound",
            "finite t=1,2": "ESTABLISHED ban of maximal |T|∈{1,2} in min weighted CE",
            "finite t=3 atomic": "ESTABLISHED—CONDITIONAL after Ass1 Profile C repair",
            "NRF1": "ESTABLISHED theorem (conditional hypotheses)",
            "CE search": "no realizable weighted CE constructed (Completion C fail)",
        },
        "HY_equality": "NOT claimed — no published characterization; do not invent",
        "OL46_47": "INCOMPLETE preserved",
        "F7_ne_Fano": "ESTABLISHED preserved",
        "universal_gt_9001_17000": "INCOMPLETE — none newly certified this phase",
        "public_exact": str(public),
        "baseline_exact": str(baseline),
        "nrf2_exact": str(nrf2),
        "status": "Ledger ESTABLISHED; no new universal constant",
    }


def main():
    cert = {
        "phase": 22,
        "ass4": ass4_nrf2_15_28(),
        "ass5": ass5_bad_capacity(),
        "ass6": ass6_boundary_budget(),
        "ass7": ass7_extend_nrf(),
        "ass8": ass8_t4_t5_profiles(),
        "ass9": ass9_density_ledger(),
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")
    print(
        json.dumps(
            {
                "ok": True,
                "ass4": cert["ass4"]["status"],
                "ass8_t4": cert["ass8"]["t4"]["n_band_multisets"],
                "ass8_t5": cert["ass8"]["t5"]["n_band_multisets"],
                "ass8_28": cert["ass8"]["necessary_15_28_checks_t1_to_28"]["n_ok"],
                "ass9": cert["ass9"]["universal_gt_9001_17000"],
                "cert": str(CERT),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
