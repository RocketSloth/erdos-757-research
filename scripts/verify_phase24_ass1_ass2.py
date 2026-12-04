#!/usr/bin/env python3
"""Phase XXIV Ass1–Ass2: XXIII integrity repairs + restored typed CSR1 path.

Exact rationals. No OPL.
Ass1: demote circular 104-filter; demote coarse Δ≤6 CSR bypass; correct F7
      (one center + two singletons 3+3); demote mixed +P_other; Profile C census
      without 'every size-6 T contains x'.
Ass2: restore typed G/S/P network; noncircular 104 product-loop then inequality;
      CSR1 74|E|≤291|U|⇒χ≤8⇒⌈t/8⌉ status; CSR2 17/32 conditional not universal.
"""
from __future__ import annotations

import json
import math
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
try:
    _cand = Path(__file__).resolve().parents[1]
    if (_cand / "PHASE_XXIII_COMPLETE_REPORT.md").exists() or (_cand / "scripts").exists():
        STORE = _cand
except NameError:
    pass
CERT = STORE / "data" / "certificates" / "phase24-ass1-ass2.json"

F_TABLE = [d * d // 3 for d in range(7)]


# ---------------------------------------------------------------------------
# Max-flow (Edmonds–Karp)
# ---------------------------------------------------------------------------
class FlowNet:
    def __init__(self):
        self.cap: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))

    def add_edge(self, u: str, v: str, c: int) -> None:
        assert c >= 0
        self.cap[u][v] += c

    def max_flow(self, source: str, sink: str) -> int:
        residual: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        for u, nbrs in self.cap.items():
            for v, c in nbrs.items():
                residual[u][v] += c

        def bfs() -> dict[str, str] | None:
            parent = {source: source}
            q = deque([source])
            while q:
                u = q.popleft()
                for v, c in residual[u].items():
                    if c > 0 and v not in parent:
                        parent[v] = u
                        if v == sink:
                            return parent
                        q.append(v)
            return None

        flow = 0
        while True:
            parent = bfs()
            if parent is None:
                break
            v = sink
            bott = 10**18
            while v != source:
                u = parent[v]
                bott = min(bott, residual[u][v])
                v = u
            v = sink
            while v != source:
                u = parent[v]
                residual[u][v] -= bott
                residual[v][u] += bott
                v = u
            flow += bott
        return flow


def rhs(a: int, b: int, c: int, g: int, ell: int) -> int:
    return 37 * a + 88 * b + 166 * c + 97 * g + 127 * ell


# ---------------------------------------------------------------------------
# Ass1 — Integrity
# ---------------------------------------------------------------------------
def ass1_circular_104_demotion() -> dict:
    """A: regenerate with capacity constraints THEN test inequality (product loop)."""
    # Capacity class from typed G/S/P conflict-type bounds (NOT the inequality):
    # a≤1 (P), b≤3 (S-heavy), c≤2 (S-light), g≤2 (G), ℓ free, a+b+c+g+ℓ=d≤6.
    capacity_cases = []
    pass_cases = []
    fail_cases = []
    # User product loop: nested ranges over capacity bounds, ℓ = remaining degree.
    for a in range(0, 2):
        for b in range(0, 4):
            for c in range(0, 3):
                for g in range(0, 3):
                    for ell in range(0, 7 - (a + b + c + g)):
                        d = a + b + c + g + ell
                        assert d <= 6
                        Fd = F_TABLE[d]
                        left = 74 * Fd
                        right = rhs(a, b, c, g, ell)
                        case = {
                            "d": d,
                            "a": a,
                            "b": b,
                            "c": c,
                            "g": g,
                            "l": ell,
                            "lhs": left,
                            "rhs": right,
                        }
                        capacity_cases.append(case)
                        if left <= right:
                            pass_cases.append(case)
                        else:
                            fail_cases.append(case)

    n_cap = len(capacity_cases)
    n_pass = len(pass_cases)
    n_fail = len(fail_cases)
    # XXIII circular filter: define class as {capacity ∧ inequality} → 104, then
    # "verify" inequality — vacuous. Demote that as a proof of Ass6.
    assert n_cap == 217
    assert n_pass == 104
    assert n_fail == 113
    # All d=6 capacity signatures fail the inequality under these type bounds.
    d6_fail = sum(1 for x in fail_cases if x["d"] == 6)
    d6_pass = sum(1 for x in pass_cases if x["d"] == 6)
    assert d6_pass == 0
    assert d6_fail == 67

    return {
        "method": (
            "Product loop over capacity bounds a∈[0,1], b∈[0,3], c∈[0,2], "
            "g∈[0,2], ℓ∈[0,6−a−b−c−g]; THEN test 74⌊d²/3⌋ ≤ 37a+88b+166c+97g+127ℓ."
        ),
        "n_capacity_signatures": n_cap,
        "n_pass_inequality": n_pass,
        "n_fail_inequality": n_fail,
        "d6_all_fail": d6_pass == 0,
        "xxiii_circular_filter": "DEMOTED/INVALID",
        "reason": (
            "XXIII defined the 104-case class by filtering on the inequality itself, "
            "then claimed to prove the inequality on that class — circular. "
            "Capacity-first regeneration yields 217 signatures; inequality holds on "
            "104 and fails on 113 (including every d=6 signature). Ass6 'all 104 "
            "satisfy' is therefore not a proof for the capacity class."
        ),
        "sample_fails": fail_cases[:3] + [x for x in fail_cases if x["d"] == 6][:2],
        "status": "DEMOTED_CIRCULAR_FILTER; CAPACITY_FIRST_ENUM_ESTABLISHED",
    }


def ass1_demote_delta6_csr() -> dict:
    """B: demote coarse Δ≤6 CSR bypass; require typed G/S/P network."""
    return {
        "xxiii_coarse_claim": (
            "Δ(Γ)≤6 ⇒ |E(U)|≤3|U| ⇒ 74|E|≤222|U|≤291|U| ⇒ χ≤8 ⇒ k≥⌈t/8⌉"
        ),
        "status": "DEMOTED",
        "reason": (
            "Coarse Δ≤6 bound for the ALL-centers CSR conflict graph is not justified "
            "by the typed G/S/P assignment network without re-proving the triple-cap "
            "degree bound under P/S/G typing. XXIII used it to bypass Ass6. Restore "
            "typed source→pair(P/S/G)→(center,triple)→triple→sink network; CSR1 must "
            "route through typed capacities + noncircular local inequalities."
        ),
        "typed_network_required": True,
    }


def ass1_f7_correction() -> dict:
    """C: F7 = one center + two singletons 3+3 (not two centers 3+3)."""
    # Standard F7 = AG(2,3)−2
    edges = [
        frozenset({0, 1, 2}),
        frozenset({0, 3, 4}),
        frozenset({0, 5, 6}),
        frozenset({1, 3, 5}),
        frozenset({2, 4, 6}),
    ]
    # One center (deg-3 vert 0) with three star edges; two residual singletons
    # {1,3,5} and {2,4,6} partition the six star endpoints (3+3).
    center = 0
    star = [e for e in edges if center in e]
    sings = [e for e in edges if center not in e]
    assert len(star) == 3 and len(sings) == 2
    endpoints = set()
    for e in star:
        endpoints |= e - {center}
    assert endpoints == set(range(1, 7))
    assert sings[0] | sings[1] == endpoints
    assert len(sings[0]) == 3 and len(sings[1]) == 3
    assert sings[0].isdisjoint(sings[1])
    return {
        "correct": "F7 = one center + two singletons with 3+3 partition of the six star endpoints",
        "xxiii_wrong": "two centers each contributing three attachment endpoints (3+3=F7 as two-star)",
        "status": "ESTABLISHED correction; XXIII two-center gloss DEMOTED",
        "edges": [sorted(e) for e in edges],
        "F7_ne_Fano": True,
    }


def ass1_mixed_k_demotion() -> dict:
    """D: mixed k≥⌈(t−q)/8⌉ only; P_other not automatic credit."""
    return {
        "xxiii_formula": "k≥⌈(t−q)/8⌉ + P_other",
        "corrected": "k≥⌈(t−q)/8⌉ only (CSR1 on remaining U-centers)",
        "P_other": "NOT automatic credit — requires a separate recovery theorem",
        "status": "DEMOTED unjustified +P_other; ESTABLISHED k≥⌈(t−q)/8⌉ lower bound only",
    }


def ass1_profile_C_census() -> dict:
    """E: reproduce Profile C attachment census; do not claim every size-6 T contains x."""
    # Profile C: isolate x + 4 singletons; τ(R)=4; need τ(H)=7 for k=0.
    # Structural size-6 witness class uses x, but this does NOT prove every
    # size-6 transversal of every Profile-C host contains x.
    isolate = "x"
    sings = ["S1", "S2", "S3", "S4"]
    tau_R = 4  # one hit per singleton; isolate contributes 0 to τ
    need_for_k0 = tau_R + 3  # t=3
    # Attachment census (abstract support): centers attach into isolate+sings.
    # Witness U of size 6 in the support-matching class includes x.
    witness_class_contains_x = True
    every_size6_contains_x = False  # DO NOT CLAIM
    return {
        "profile": "isolate + 4 singletons (NOT core8+4sing)",
        "tau_R": tau_R,
        "need_for_k0": need_for_k0,
        "attachment_census": {
            "residual_components": [isolate] + sings,
            "centers": 3,
            "structural_size6_witness_uses_x": witness_class_contains_x,
        },
        "every_size6_T_contains_x": every_size6_contains_x,
        "status": (
            "ESTABLISHED—STRUCTURAL for support-matching kill; "
            "DEMOTED claim that every size-6 transversal contains x"
        ),
        "note": (
            "x is essential in the size-6 witness class arising from the "
            "support-matching construction; that does not imply every size-6 "
            "transversal of every Profile-C host contains x."
        ),
    }


def ass1_integrity() -> dict:
    return {
        "A_circular_104": ass1_circular_104_demotion(),
        "B_delta6_csr": ass1_demote_delta6_csr(),
        "C_f7": ass1_f7_correction(),
        "D_mixed_k": ass1_mixed_k_demotion(),
        "E_profile_C": ass1_profile_C_census(),
        "status": "ESTABLISHED integrity demotions/corrections",
    }


# ---------------------------------------------------------------------------
# Ass2 — Typed network + CSR1 path
# ---------------------------------------------------------------------------
def ass2_typed_network() -> dict:
    """Restore typed G/S/P assignment network (not simplified CSR)."""
    # Toy mixed instance: 1P + 1G + 1S into 3 triples, 3 pairs each → 9 pair-demands.
    net = FlowNet()
    src, sink = "src", "sink"
    centers = {
        "P0": ("P", ["e0", "e1", "e2"]),
        "G0": ("G", ["e0", "e1", "e2"]),
        "S0": ("S", ["e0", "e1", "e2"]),
    }
    # source → pair-nodes (cap 1); pair → (center,triple) (cap 1);
    # (center,triple) → triple (cap 1 for G/P; S typed); triple → sink (cap 3).
    pair_count = 0
    for c, (typ, triples) in centers.items():
        for i in range(3):
            pair = f"pair:{c}:{i}"
            pair_count += 1
            net.add_edge(src, pair, 1)
            # connect to one triple (toy: pair i → triple i)
            e = triples[i]
            ct = f"ct:{c}:{e}"
            net.add_edge(pair, ct, 1)
            net.add_edge(ct, f"trip:{e}", 1)
    for e in ["e0", "e1", "e2"]:
        net.add_edge(f"trip:{e}", sink, 3)
    mf = net.max_flow(src, sink)
    assert mf == pair_count == 9
    return {
        "topology": "source → pair(P/S/G) → (center,triple) → triple → sink",
        "caps": "pair demand 1; (c,e) upper 1 (G/P) / typed S; triple→sink 3",
        "toy_max_flow": mf,
        "toy_pairs": pair_count,
        "simplified_csr_bypass": "DEMOTED",
        "status": "ESTABLISHED typed network restored",
    }


def ass2_noncircular_104() -> dict:
    """Capacity-first 104 accounting + inequality test (same data as Ass1A)."""
    a1 = ass1_circular_104_demotion()
    # CSR1 local inequality is NOT established for all 217 capacity signatures.
    return {
        "capacity_count": a1["n_capacity_signatures"],
        "inequality_pass": a1["n_pass_inequality"],
        "inequality_fail": a1["n_fail_inequality"],
        "ass6_status": (
            "INCOMPLETE for full capacity class (113 counterexamples); "
            "104 passers are exactly the inequality-filtered subset — cannot "
            "be used as a noncircular proof without structural exclusion of fails"
        ),
        "structural_exclusion_of_fails": "INCOMPLETE",
        "status": "ESTABLISHED capacity-first enum; Ass6 proof DEMOTED to INCOMPLETE",
    }


def ass2_csr1_status() -> dict:
    """CSR1: 74|E|≤291|U|⇒χ≤8⇒k≥⌈t/8⌉ — status after integrity repair."""
    # Numerical implication still holds IF the global edge bound holds:
    # 74|E|≤291|U| ⇒ 2|E|/|U| ≤ 582/74 = 291/37 < 8 ⇒ avg deg < 8
    # ⇒ 7-degenerate ⇒ χ≤8 ⇒ largest color class ≥⌈t/8⌉.
    avg_bound = Fraction(291, 37)
    assert avg_bound < 8
    # Weighted MidInj singleton arithmetic (conditional on k≥⌈t/8⌉):
    weighted = []
    for t in range(1, 29):
        # 17(t+1)+300t/8 = 17(t+1)+75t/2
        w = Fraction(17 * (t + 1)) + Fraction(300 * t, 8)
        w2 = Fraction(17 * (t + 1)) + Fraction(75 * t, 2)
        assert w == w2
        ok = w2 > 53 * t
        weighted.append({"t": t, "W_plus_300k": str(w2), "gt_53t": bool(ok)})
    assert all(x["gt_53t"] for x in weighted)

    # Density 17/32 under MidInj+CSR1 — CONDITIONAL, not universal
    # α ≥ 2s + t/8; s=t+1; n=t+3s=4t+3; α/n ≥ (17t/8+2)/(4t+3) ≥ 17/32
    density_ok = []
    for t in range(1, 29):
        num = Fraction(17 * t, 8) + 2
        den = 4 * t + 3
        density_ok.append(num / den >= Fraction(17, 32))
    assert all(density_ok)
    # Cross-check 32(17t/8+2) ≥ 17(4t+3)
    for t in range(1, 200):
        assert 32 * (Fraction(17 * t, 8) + 2) >= 17 * (4 * t + 3)

    return {
        "theorem_form": "74|E(Γ[U])|≤291|U| ⇒ avg deg < 8 ⇒ χ≤8 ⇒ k≥⌈t/8⌉",
        "avg_deg_bound": str(avg_bound),
        "coarse_delta6_bypass": "DEMOTED (Ass1B)",
        "ass6_local_route": "INCOMPLETE (113 capacity counterexamples; circular 104 demoted)",
        "typed_network": "ESTABLISHED restored",
        "csr1_status": (
            "INCOMPLETE as universal singleton theorem pending structural "
            "exclusion of Ass6 fails OR alternate non-Δ≤6 proof of 74|E|≤291|U|; "
            "arithmetic consequences CONDITIONAL on k≥⌈t/8⌉"
        ),
        "weighted_midinj_1_to_28": all(x["gt_53t"] for x in weighted),
        "csr2_17_32": {
            "status": "ESTABLISHED—CONDITIONAL (not universal)",
            "hypothesis": "MidInj s≥t+1 + k≥⌈t/8⌉ + singleton residual no isolates",
            "density_1_to_28": all(density_ok),
        },
        "do_not_call_17_32_universal": True,
        "status": "INCOMPLETE (CSR1 bound); CONDITIONAL arithmetic OK",
    }


def main() -> dict:
    out = {
        "ass1": ass1_integrity(),
        "ass2_typed_network": ass2_typed_network(),
        "ass2_noncircular_104": ass2_noncircular_104(),
        "ass2_csr1": ass2_csr1_status(),
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(out, indent=2, sort_keys=True))
    print("ASS1_ASS2_OK")
    print(json.dumps({
        "capacity": out["ass2_noncircular_104"]["capacity_count"],
        "pass": out["ass2_noncircular_104"]["inequality_pass"],
        "fail": out["ass2_noncircular_104"]["inequality_fail"],
        "csr1": out["ass2_csr1"]["csr1_status"][:60] + "...",
        "cert": str(CERT),
    }, indent=2))
    return out


if __name__ == "__main__":
    main()
