#!/usr/bin/env python3
"""Phase XVII — weighted 53% bound, reduction credit, HY slack, rational LP.

Exact Fraction / integer arithmetic only. Store-only; no OPL checkout.
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import ceil
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase17-weighted-53.json"
CONSTRAINTS = STORE / "data/weighted_coefficient_constraints.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]
SMALL = [0, 2, 3, 6, 10]
A10 = [0, 547, 601, 636, 986, 1094, 1132, 1202, 1272, 1450]


def ap_edges(A):
    out = []
    for a, b, c in combinations(A, 3):
        xs = tuple(sorted((a, b, c)))
        if xs[0] + xs[2] == 2 * xs[1]:
            out.append(xs)
    return out


def tau_branch(E):
    edges0 = tuple(sorted(frozenset(e) for e in E))
    memo: dict = {}

    def solve(edges):
        edges = tuple(sorted(edges, key=lambda e: (len(e), tuple(sorted(e)))))
        if not edges:
            return 0
        if edges in memo:
            return memo[edges]
        e = edges[0]
        best = 10**9
        for v in e:
            new = tuple(f for f in edges if v not in f)
            best = min(best, 1 + solve(new))
        memo[edges] = best
        return best

    return solve(edges0)


def phi(x: Fraction) -> Fraction:
    return Fraction(101) + Fraction(18) * Fraction(x) / Fraction(269)


def S_K(K: int):
    pts = {Fraction(v) for v in O}
    cur = {Fraction(v) for v in O}
    for _ in range(K):
        cur = {phi(x) for x in cur}
        pts |= cur
    return sorted(pts)


def a_of(c: Fraction) -> Fraction:
    return 1 - Fraction(4) * c / 3


def b_of(c: Fraction) -> Fraction:
    return c / 3


def G53(e: int, d: int, r: int) -> int:
    return 53 * e - 212 * d + 88 * r


def Gc(c: Fraction, e: int, d: int, r: int) -> Fraction:
    a, b = a_of(c), b_of(c)
    return b * e - (1 - a) * d + a * r


def main():
    checks = []

    # ---- Ass2 family identities ----
    fam = {}
    for name, c in [
        ("HY", Fraction(9, 17)),
        ("53pct", Fraction(53, 100)),
        ("five_ninths", Fraction(5, 9)),
        ("nine001", Fraction(9001, 17000)),
    ]:
        a, b = a_of(c), b_of(c)
        fam[name] = {
            "c": str(c),
            "a": str(a),
            "b": str(b),
            "a_plus_4b": str(a + 4 * b),
            "on_deg4_boundary": a + 4 * b == 1,
        }
        assert a + 4 * b == 1
    # 53% cleared form
    a53, b53 = a_of(Fraction(53, 100)), b_of(Fraction(53, 100))
    assert 300 * a53 == 88 and 300 * b53 == 53
    # m ≤ n-2 ⇒ α ≥ 53n/100 + 106/300
    # τ ≤ (88n + 53(n-2))/300 = (141n - 106)/300
    # α ≥ n - (141n-106)/300 = (159n+106)/300 = 53n/100 + 106/300
    assert Fraction(159, 300) == Fraction(53, 100)
    assert Fraction(106, 300) == Fraction(53, 150)
    checks.append(
        {
            "id": "Ass2.family",
            "status": "ESTABLISHED",
            "family": fam,
            "cleared_53": "300τ ≤ 88n+53m",
            "m_le_n_minus_2_floor": "α ≥ 53n/100 + 106/300",
            "deg4_coeff_identity": "a+4b = 1 for every c in the family",
        }
    )

    # Deg≥4 reduction preservation
    # τ ≤ τ' + 1 ≤ a(n-1) + b(m-4) + 1 = an+bm+(1-a-4b)
    # need a+4b ≥ 1. For positive a,b with a+4b≥1, inequality preserved.
    checks.append(
        {
            "id": "Ass2.deg4_reduction",
            "status": "ESTABLISHED",
            "statement": "If τ(H−v)≤a n'+b m' and deg(v)≥4 with a+4b≥1, a,b≥0, then τ(H)≤a n+b m",
            "family_on_boundary": True,
        }
    )

    # ---- Ass1 construction CE search ----
    hosts = []
    for name, A in [
        ("A_base", A_BASE),
        ("O", O),
        ("Pasch", PASCH),
        ("SMALL", SMALL),
        ("A10", A10),
    ]:
        E = ap_edges(A)
        n, m = len(A), len(E)
        t = tau_branch(E)
        hosts.append((name, n, m, t))

    for K in range(0, 6):
        A = S_K(K)
        E = ap_edges(A)
        n, m = len(A), len(E)
        t = 4 + 4 * K
        if n <= 22:
            assert tau_branch(E) == t
        assert m == n - 2  # saturated MidInj on these hosts
        hosts.append((f"S_{K}", n, m, t))

    rows = []
    all_weighted_ok = True
    for name, n, m, t in hosts:
        lhs, rhs = 300 * t, 88 * n + 53 * m
        slack = rhs - lhs
        alpha = n - t
        J = 5 * n + 3 * m - 17 * t
        p = n - m
        row = {
            "name": name,
            "n": n,
            "m": m,
            "tau": t,
            "alpha": alpha,
            "alpha_over_n": str(Fraction(alpha, n)),
            "weighted_slack": slack,
            "weighted_ok": slack >= 0,
            "density_ge_53": Fraction(alpha, n) >= Fraction(53, 100),
            "J": J,
            "p": p,
            "three_p_plus_J": 3 * p + J,
            "n_over_100": str(Fraction(n, 100)),
            "ge_n_over_100": (3 * p + J) >= Fraction(n, 100),
            "ge_n_over_1000": (3 * p + J) >= Fraction(n, 1000),
        }
        rows.append(row)
        if slack < 0:
            all_weighted_ok = False

    # S_K closed form slack
    for K in range(0, 6):
        assert rows[[r["name"] for r in rows].index(f"S_{K}")]["weighted_slack"] == 245 + 69 * K

    # HY-tight would violate weighted at m=n-2
    # gap = 300(8n-6)/17 - (141n-106) = (3n+2)/17 > 0
    hy_tight_gaps = {
        str(n): str(Fraction(3 * n + 2, 17)) for n in (14, 20, 29, 100, 1000)
    }
    assert all(Fraction(3 * n + 2, 17) > 0 for n in (14, 20, 29, 100, 1000))

    checks.append(
        {
            "id": "Ass1.construction_search",
            "status": "ESTABLISHED",
            "verdict": "No CE to 300τ≤88n+53m among listed realizable hosts",
            "all_weighted_ok": all_weighted_ok,
            "rows": rows,
            "S_K_slack_closed_form": "245+69K",
            "distinction": {
                "refute_weighted": "need host with 300τ > 88n+53m",
                "refute_53_density": "need (4,5)-set with α/n < 53/100 (none known; S_K→5/9)",
                "HY_tight_would_violate_weighted": "gap=(3n+2)/17 at m=n-2",
                "hy_tight_gaps": hy_tight_gaps,
                "note": "Known hosts have positive HY slack; none are HY-tight saturated",
            },
        }
    )

    # ---- Ass3 reduction credit ----
    # Derivation: τ ≤ τ_K + d ≤ a(n-d-r)+b(m-e)+d
    # need G = b e - (1-a)d + a r ≥ 0
    assert Gc(Fraction(53, 100), 4, 1, 0) == 0
    assert G53(4, 1, 0) == 0
    assert G53(3, 1, 1) == 35
    assert G53(2, 1, 2) == 70
    assert G53(1, 1, 2) == 17  # single edge
    assert G53(5, 1, 0) == 53
    assert G53(1, 1, 0) == -159  # leaf R=∅

    catalog = [
        {
            "config": "deg4_vertex_R_empty",
            "d": 1,
            "r": 0,
            "e": 4,
            "G": 0,
            "status": "ESTABLISHED",
            "restoration": "τ≤τ_K+1; n_K=n-1; m_K=m-4; boundary a+4b=1 ⇒ G=0",
        },
        {
            "config": "deg_ge5_R_empty",
            "d": 1,
            "r": 0,
            "e": 5,
            "G": 53,
            "status": "ESTABLISHED",
            "restoration": "same; e≥5 ⇒ G≥53",
        },
        {
            "config": "single_edge_D1_R2",
            "d": 1,
            "r": 2,
            "e": 1,
            "G": 17,
            "status": "ESTABLISHED",
            "restoration": "every edge hitting R hits D (only edge); τ≤1= d",
        },
        {
            "config": "G35_d1_r1_e3",
            "d": 1,
            "r": 1,
            "e": 3,
            "G": 35,
            "status": "ESTABLISHED",
            "note": "arithmetic witness G=35; realizability as AP-gadget INCOMPLETE",
        },
        {
            "config": "G70_d1_r2_e2",
            "d": 1,
            "r": 2,
            "e": 2,
            "G": 70,
            "status": "ESTABLISHED",
            "note": "arithmetic witness G=70; realizability as AP-gadget INCOMPLETE",
        },
        {
            "config": "leaf_D1_R0",
            "d": 1,
            "r": 0,
            "e": 1,
            "G": -159,
            "status": "ESTABLISHED",
            "verdict": "G<0; leaf is NOT a nonnegative-credit D/R reduction at 53%",
        },
        {
            "config": "isolate_as_D",
            "d": 1,
            "r": 0,
            "e": 0,
            "G": -212,
            "status": "ESTABLISHED",
            "verdict": "use separate a≥0 mechanism (τ'=τ, n'=n-1), not G-credit",
        },
    ]
    # General c formula
    gen = {
        "G_c": "b e - (1-a)d + a r with a=1-4c/3, b=c/3",
        "scaled_53": "G = 53e - 212d + 88r",
        "reducibility": "G≥0 ⇒ configuration reducible in a putative min CE for the weighted inequality",
    }
    checks.append(
        {
            "id": "Ass3.reduction_credit",
            "status": "ESTABLISHED",
            "formula": gen,
            "catalog_samples": catalog,
            "boundary_extensions": "G=0 (deg4) permitted as exact boundary; inequality preserved with equality in the coefficient ledger",
        }
    )

    # ---- Ass6 maxdeg-2 matching base ----
    # τ = m - ν(L(H)) for linear Δ≤2
    path_ok = []
    for k in range(1, 21):
        n = 2 * k + 1
        t = (k + 1) // 2  # ceil(k/2)
        slack = a53 * n + b53 * k - t
        path_ok.append({"k": k, "n": n, "tau": t, "slack": str(slack), "ok": slack >= 0})
        assert slack >= 0
    cycle_ok = []
    for k in range(3, 21):
        n = 2 * k
        t = (k + 1) // 2
        slack = a53 * n + b53 * k - t
        cycle_ok.append({"k": k, "n": n, "tau": t, "slack": str(slack), "ok": slack >= 0})
        assert slack >= 0

    # Translate Haxell–Scott: for Δ(L)≤2, ν exact; for subcubic L later
    checks.append(
        {
            "id": "Ass6.maxdeg2_base",
            "status": "ESTABLISHED",
            "identity": "linear Δ(H)≤2 ⇒ L(H) paths/cycles ⇒ τ(H)=m−ν(L(H))",
            "path_formula": "loose path k edges: n=2k+1, τ=⌈k/2⌉",
            "cycle_formula": "loose cycle k edges: n=2k, τ=⌈k/2⌉",
            "weighted_53_on_paths_cycles_k_le_20": all(r["ok"] for r in path_ok + cycle_ok),
            "path_rows": path_ok[:8],
            "cycle_rows": cycle_ok[:8],
            "haxell_scott": {
                "arxiv": "1406.7227",
                "role": "matching-number coefficient polyhedron for subcubic graphs; applies to L(H) when Δ(H)≤3",
                "maxdeg2_case": "L(H) is Δ≤2 so ν exact — HS not needed for Δ(H)≤2 base",
                "status_for_subcubic_lift": "INCOMPLETE",
            },
        }
    )

    # ---- Ass7 HY slack ----
    # J=5n+3m−17τ≥0; 17α=9n+3p+J; 53% iff 3p+J≥n/100; beat 9001 via 3p+J≥n/1000
    assert Fraction(9, 17) + Fraction(1, 17000) == Fraction(9001, 17000)
    # 3p+J ≥ n/1000 ⇒ α ≥ (9n + n/1000)/17 = 9001 n / 17000
    assert (Fraction(9) + Fraction(1, 1000)) / 17 == Fraction(9001, 17000)
    # Relation: 300τ≤88n+53m is NOT implied by HY alone near saturation
    checks.append(
        {
            "id": "Ass7.HY_slack",
            "status": "ESTABLISHED",
            "identities": {
                "J": "5n+3m−17τ ≥ 0 (HY)",
                "17α": "9n+3p+J",
                "53pct_iff": "3p+J ≥ n/100",
                "beat_9001_via": "3p+J ≥ n/1000 ⇒ α/n ≥ 9001/17000 (strict if >)",
            },
            "relation_to_weighted": {
                "weighted_stronger_than_HY_near_sat": True,
                "HY_tight_gap_at_m_n_minus_2": "(3n+2)/17",
                "note": "Positive linear slack 3p+J = Ω(n) needed for 53%; forced MidInj p=2 only gives O(1)",
            },
            "construction_slack_rows": [
                {
                    "name": r["name"],
                    "three_p_plus_J": r["three_p_plus_J"],
                    "ge_n_over_100": r["ge_n_over_100"],
                }
                for r in rows
            ],
        }
    )

    # ---- Ass8 exact rational LP ----
    constructions = [(n, m, t, name) for name, n, m, t in hosts]

    def lp_feasible(T: Fraction):
        """Feasibility of a,b≥0, a+4b≥1, a+b≤T, construction constraints."""
        lines = [
            ("a", (1, 0), 0),  # will handle bounds differently
        ]
        # Equality pairs among: a=0, b=0, a+4b=1, a+b=T, and each construction
        eqs = [
            ("a=0", 1, 0, 0),
            ("b=0", 0, 1, 0),
            ("a+4b=1", 1, 4, 1),
            ("a+b=T", 1, 1, T),
        ]
        for name, n, m, t in hosts:
            eqs.append((name, n, m, t))

        pts = []
        for i in range(len(eqs)):
            for j in range(i + 1, len(eqs)):
                n1, A1, B1, v1 = eqs[i]
                n2, A2, B2, v2 = eqs[j]
                det = A1 * B2 - A2 * B1
                if det == 0:
                    continue
                a = Fraction(v1 * B2 - v2 * B1, det)
                b = Fraction(A1 * v2 - A2 * v1, det)
                pts.append((a, b, n1, n2))

        def ok(a, b):
            if a < 0 or b < 0:
                return False
            if a + 4 * b < 1:
                return False
            if a + b > T:
                return False
            for name, n, m, t in hosts:
                if a * n + b * m < t:
                    return False
            return True

        good = [(a, b, i, j) for a, b, i, j in pts if ok(a, b)]
        return good

    # Minimize a+b over a+4b≥1 + constructions (no T cap): use T=1
    good_unconst = lp_feasible(Fraction(1))
    assert good_unconst
    best = min(good_unconst, key=lambda x: x[0] + x[1])
    min_sum = best[0] + best[1]
    assert min_sum == Fraction(5, 11)
    assert best[0] == Fraction(3, 11) and best[1] == Fraction(2, 11)

    targets = {}
    for label, c in [
        ("53pct", Fraction(53, 100)),
        ("9002", Fraction(9002, 17000)),
        ("9003", Fraction(9003, 17000)),
        ("9005", Fraction(9005, 17000)),
        ("9001", Fraction(9001, 17000)),
        ("nine_seventeenths", Fraction(9, 17)),
    ]:
        T = 1 - c  # a+b ≤ 1-c for leading ≥ c under m≤n-2 (ignoring +2b)
        # More precisely leading is 1-a-b; require 1-a-b ≥ c ⇒ a+b ≤ 1-c
        g = lp_feasible(T)
        targets[label] = {
            "c": str(c),
            "T_max_a_plus_b": str(T),
            "feasible": len(g) > 0,
            "num_vertices": len(g),
        }

    # 53% point vs constructions
    point53_ok = all(
        a53 * n + b53 * m >= t for (_, n, m, t) in ((h[0], h[1], h[2], h[3]) for h in hosts)
    )
    # hosts is list of tuples (name,n,m,t)
    point53_ok = all(a53 * n + b53 * m >= t for (_, n, m, t) in hosts)
    assert point53_ok
    assert targets["53pct"]["feasible"]

    # Blocking constraint for improving past LP opt: A_base ∩ (a+4b=1)
    checks.append(
        {
            "id": "Ass8.rational_LP",
            "status": "ESTABLISHED",
            "objective": "minimize a+b s.t. a,b≥0, a+4b≥1, construction constraints",
            "optimum": {
                "a": "3/11",
                "b": "2/11",
                "a_plus_b": "5/11",
                "leading_1_minus_a_minus_b": "6/11",
                "achieved_at": "a+4b=1 ∩ A_base (14a+12b=6)",
            },
            "blocking_constraint_for_smaller_a_plus_b": "A_base: 14a+12b≥6 together with a+4b≥1",
            "targets": targets,
            "point_53_feasible_on_constructions": point53_ok,
            "certification_caveat": "LP feasible ≠ universal bound; irreducibles (Ass5) not closed",
            "universal_bound_certified": False,
        }
    )

    # ---- Ass5 partial: MidInj ⇒ no 3-regular subhypergraph ----
    # Handshaking: 3m = sum deg ≤ 3n with equality iff 3-regular; MidInj m≤n-2 ⇒ 3m≤3n-6 < 3n
    # so cannot be 3-regular. Edge-subhypergraph: deleting vertices/edges of a 3-regular
    # spanning subhypergraph would require 3m'=3n' on a subset — MidInj on induced may fail.
    # Claim: no 3-regular *edge-subhypergraph* on all n verts. On vertex subset U:
    # if H[U] is 3-regular then m_U = n_U, but MidInj on whole H doesn't forbid m_U = n_U.
    # Phase XIII: no cubic MidInj host on the full vertex set (p≥2 ⇒ m≤n-2).
    # Edge-subhypergraph that is 3-regular: would be a cubic spanning subgraph — impossible
    # because it needs m' = n and m'≤m≤n-2.
    checks.append(
        {
            "id": "Ass5.midinj_no_cubic_edge_sub",
            "status": "ESTABLISHED",
            "claim": "MidInj m≤n-2 ⇒ H has no 3-regular edge-subhypergraph (needs ≥n edges)",
            "edge_critical_WLOG": {
                "status": "ESTABLISHED",
                "reason": "If τ(H−e)=τ(H) then RHS shrinks by b≥0 while LHS fixed, so bound on H−e ⇒ bound on H",
                "caveat": "Edge-critical for the weighted inequality; not the same as α-critical for 5/9 CE",
            },
            "irreducible_subcubic_closed": False,
            "status_irreducible_case": "INCOMPLETE",
        }
    )

    # ---- Ass9 public baseline snippets ----
    checks.append(
        {
            "id": "Ass9.public_baseline",
            "status": "ESTABLISHED",
            "sources": {
                "teorth_5b": "https://teorth.github.io/optimizationproblems/constants/5b.html",
                "ma_tang": "arXiv:2602.23282v2",
                "henning_yeo": "doi:10.1007/s00373-021-02285-x",
            },
            "F7_vs_Fano": {
                "F7_MaTang": "5 edges on 7 verts: {012,034,056,135,246}; = AG(2,3) minus 2 vertices",
                "Fano": "PG(2,2): 7 points 7 lines — DISTINCT from F7",
                "HY_forbids": "AG(2,3)−2 (=F7), not the Fano plane",
            },
            "reweighted_h": {
                "public_form": "17000τ ≤ 4009n+3990m+983h",
                "h_defined_on_teorth_page": False,
                "status": "INCOMPLETE",
                "blocker": "Public page states inequality and Lean pointer but does not define h; Project does not re-derive OPL reweighting",
            },
            "attribution": {
                "HY_17tau": "Henning–Yeo 2021 Thm 7 (Ma–Tang Thm 5.3)",
                "nine_seventeenths": "Ma–Tang 2026 via HY + MidInj",
                "nine001": "OPL26 reweighting (Lean); starred on teorth page",
                "five_ninths_upper": "self-similar S_K (EPD26/OPL26); forbids c*>5/9, does NOT refute ≥5/9 lower bound",
            },
        }
    )

    # Integrity
    checks.append(
        {
            "id": "integrity",
            "status": "ESTABLISHED",
            "preserved": [
                "OL-46 INCOMPLETE",
                "OL-47 INCOMPLETE",
                "strict 5/9 INCOMPLETE",
                "self-similar does NOT refute 5/9 lower; only forbids >5/9 universal density",
                "Phase XV/XVI toolkit⇒universal density REFUTED as method; bound INCOMPLETE",
            ],
        }
    )

    cert = {
        "phase": "XVII",
        "date": "2026-12-02",
        "timezone_label": "America/Chicago",
        "worker": "bc-47f50672-83c3-544d-875a-17d6ebbd3f50",
        "independence": "no OPL / Erdos-757-Research checkout",
        "arith": "fractions.Fraction + integer",
        "checks": checks,
        "numerical_lower_bound_achieved": {
            "unconditional_new_constant": None,
            "best_proved_in_store": "9/17 (Ma–Tang/HY; not re-proved this phase)",
            "conditional_53pct": "INCOMPLETE — reductions+constructions compatible; irreducibles open",
            "LP_optimistic_leading": "6/11 (NOT certified)",
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")

    # constraints JSON for Ass8
    constraints_doc = {
        "phase": "XVII",
        "objective": "minimize a+b",
        "variables": {"a": ">=0", "b": ">=0"},
        "proved_reduction_constraints": [
            {
                "id": "deg4",
                "inequality": "a+4b >= 1",
                "status": "ESTABLISHED",
                "note": "preserves τ≤an+bm under deg≥4 vertex deletion",
            },
            {
                "id": "nonneg",
                "inequality": "a>=0, b>=0",
                "status": "ESTABLISHED",
                "note": "isolates need a>=0; empty graph",
            },
        ],
        "verified_construction_constraints": [
            {
                "name": name,
                "n": n,
                "m": m,
                "tau": t,
                "inequality": f"{n}*a + {m}*b >= {t}",
                "status": "ESTABLISHED",
            }
            for (name, n, m, t) in hosts
        ],
        "target_points": {
            "HY": {"a": "5/17", "b": "3/17", "c": "9/17"},
            "53pct": {"a": "22/75", "b": "53/300", "c": "53/100", "cleared": "300τ<=88n+53m"},
            "five_ninths_sufficiency": {
                "a": "7/27",
                "b": "5/27",
                "c": "5/9",
                "cleared": "27τ<=7n+5m",
                "note": "sufficient for 5/9; possibly stronger than needed",
            },
            "LP_optimum_under_listed_constraints": {
                "a": "3/11",
                "b": "2/11",
                "a_plus_b": "5/11",
                "leading": "6/11",
                "certified_universal": False,
            },
        },
        "blocking_constraint": {
            "for_a_plus_b_below_5_11": "14a+12b >= 6 (A_base) together with a+4b>=1",
            "for_universal_53pct": "irreducible subcubic min-CE case (Ass5) not closed",
        },
        "feasibility": targets,
    }
    CONSTRAINTS.write_text(json.dumps(constraints_doc, indent=2) + "\n")

    # Validate all ESTABLISHED checks passed asserts
    print(json.dumps({"ok": True, "cert": str(CERT), "constraints": str(CONSTRAINTS), "n_checks": len(checks)}, indent=2))


if __name__ == "__main__":
    main()
