#!/usr/bin/env python3
"""Phase XV Ass4 — quantitative exchange inequalities.

Exact integer / Fraction arithmetic only. No OPL / Erdos-757-Research checkout.

Unconditional (linear 3-uniform, essential min transversal C, P = singleton-private
private-edge system):
  QI.1  Σ_x k_x = 2|P|
  QI.3  e₁ ≥ 2|C| − |P|
  QI.4  e₂ + e₃ ≤ m − 2|C| + |P|
  QI.Δ  Δ≤4 ⇒ k_x ≤ deg(x) ≤ 4

With EX1 established (Ass1 private-edge exchange audit):
  QI.2  Σ_x binom(k_x, 2) ≤ e₂   — ESTABLISHED (was CONDITIONAL pre-Ass1)

EX2 / rigid k_x=4 promoted via Ass2–3 priors. Uniform Q-density remains INCOMPLETE.
"""
from __future__ import annotations

import json
import random
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase15-ass4-exchange-inequalities.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]
SMALL = [0, 2, 3, 6, 10]


def ap_edges(A):
    out = []
    for a, b, c in combinations(A, 3):
        xs = tuple(sorted((a, b, c)))
        if xs[0] + xs[2] == 2 * xs[1]:
            out.append(xs)
    return out


def is_linear(E) -> bool:
    for e, f in combinations(E, 2):
        if len(set(e) & set(f)) > 1:
            return False
    return True


def is_weak_sidon(A) -> bool:
    A = list(A)
    sums = set()
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            s = A[i] + A[j]
            if s in sums:
                return False
            sums.add(s)
    return True


def is_45(A) -> bool:
    A = list(A)
    if len(set(A)) != len(A) or not is_weak_sidon(A):
        return False
    for quad in combinations(A, 4):
        diffs = set()
        q = list(quad)
        for i, a in enumerate(q):
            for b in q[i + 1 :]:
                diffs.add(abs(a - b))
        if len(diffs) < 5:
            return False
    return True


def edge_through(Eid, a, b):
    for e in Eid:
        if a in e and b in e:
            return e
    return None


def essential_min_transversals(Eid, n):
    tau = None
    transversals = []
    for k in range(n + 1):
        for S in combinations(range(n), k):
            Sset = set(S)
            if all(Sset & e for e in Eid):
                tau = k
                transversals.append(Sset)
        if tau is not None:
            break
    essential = [
        T
        for T in transversals
        if all(not all((T - {v}) & e for e in Eid) for v in T)
    ]
    return tau, essential


def degrees(Eid, n):
    deg = [0] * n
    for e in Eid:
        for v in e:
            deg[v] += 1
    return deg


def analyze_transversal(Eid, T, deg):
    """Return QI stats for essential transversal T with singleton-private system P."""
    priv = defaultdict(list)
    e_counts = [0, 0, 0, 0]
    for e in Eid:
        hit = len(e & T)
        e_counts[hit] += 1
        if hit == 1:
            priv[next(iter(e & T))].append(e)
    e1, e2, e3 = e_counts[1], e_counts[2], e_counts[3]
    sing = {o: es[0] for o, es in priv.items() if len(es) == 1}
    P = list(sing.values())
    s = len(P)
    C = len(T)
    assert C == sum(1 for _ in T)

    kx = Counter()
    owners_at = defaultdict(list)
    for o, e in sing.items():
        for x in e - T:
            kx[x] += 1
            owners_at[x].append(o)

    sum_k = sum(kx.values())
    sum_binom = sum(k * (k - 1) // 2 for k in kx.values())
    kmax = max(kx.values()) if kx else 0

    # EX1 empirical: every singleton-private owner pair sharing an outsider
    # has a cd-edge of type e₂.
    ex1_pairs = 0
    ex1_fail = 0
    forced_hits = Counter()
    for x, owns in owners_at.items():
        for a, b in combinations(owns, 2):
            ex1_pairs += 1
            ed = edge_through(Eid, a, b)
            if ed is None:
                ex1_fail += 1
            else:
                forced_hits[len(ed & T)] += 1

    # Δ-bound: k_x ≤ deg(x)
    k_le_deg = all(kx[x] <= deg[x] for x in kx)

    return {
        "tau": C,
        "s": s,
        "e1": e1,
        "e2": e2,
        "e3": e3,
        "sum_k": sum_k,
        "sum_binom": sum_binom,
        "kmax": kmax,
        "qi1": sum_k == 2 * s,
        "qi3": e1 >= 2 * C - s,
        "qi4": e2 + e3 <= (e1 + e2 + e3) - 2 * C + s,
        "qi2": sum_binom <= e2,
        "e1_tight": e1 == 2 * C - s,
        "ex1_pairs": ex1_pairs,
        "ex1_fail": ex1_fail,
        "forced_hits": dict(forced_hits),
        "k_le_deg": k_le_deg,
        "priv_sizes": sorted(len(es) for es in priv.values()),
        "Q": None,  # filled by caller with n,m
    }


def analyze_host(name, A):
    E = ap_edges(A)
    assert is_linear(E), name
    n = len(A)
    m = len(E)
    idx = {v: i for i, v in enumerate(A)}
    Eid = [frozenset(idx[x] for x in e) for e in E]
    deg = degrees(Eid, n)
    Delta = max(deg) if deg else 0
    tau, ess = essential_min_transversals(Eid, n)
    p = n - m
    Q = p + m - 2 * tau
    rows = []
    for T in ess:
        row = analyze_transversal(Eid, T, deg)
        row["Q"] = Q
        assert row["qi1"] and row["qi3"] and row["qi4"] and row["k_le_deg"]
        assert row["ex1_fail"] == 0
        # Under linearity + EX1 empirical, forced edges are type-2 and QI.2 holds
        assert row["qi2"]
        assert all(h == 2 for h in row["forced_hits"])
        if Delta <= 4:
            assert row["kmax"] <= 4
        rows.append(row)

    s_vals = [r["s"] for r in rows]
    return {
        "name": name,
        "n": n,
        "m": m,
        "p": p,
        "tau": tau,
        "alpha": n - tau,
        "Q": Q,
        "Delta": Delta,
        "n_essential_T": len(ess),
        "s_min": min(s_vals),
        "s_max": max(s_vals),
        "kmax_global": max(r["kmax"] for r in rows),
        "e1_tight_count": sum(1 for r in rows if r["e1_tight"]),
        "ex1_pairs_total": sum(r["ex1_pairs"] for r in rows),
        "ex1_fail_total": sum(r["ex1_fail"] for r in rows),
        "qi2_fail_total": sum(1 for r in rows if not r["qi2"]),
        "sample": rows[0],
        "all_qi1_qi3_qi4": True,
        "delta_le_4": Delta <= 4,
    }


def affine_images(seed, muls=range(1, 21), adds=range(0, 30)):
    out = []
    for mul in muls:
        for add in adds:
            A = tuple(sorted(mul * x + add for x in seed))
            if is_45(A) and is_linear(ap_edges(A)):
                out.append(A)
    return out


def random_linear_45(n, seed, want=25, trials=100000):
    rng = random.Random(seed)
    universe = list(range(0, max(100, 8 * n)))
    found = []
    seen = set()
    for _ in range(trials):
        A = tuple(sorted(rng.sample(universe, n)))
        if A in seen:
            continue
        seen.add(A)
        if not is_45(A):
            continue
        E = ap_edges(A)
        if len(E) < 1 or not is_linear(E):
            continue
        found.append(A)
        if len(found) >= want:
            break
    return found


def obstruction_arith():
    """Exact rational obstruction ledger for uniform Q improvement via QI alone."""
    # p=2 CE: m=n-2. QI ⇒ m ≥ (2τ − s) + B with B=Σ binom(k_x,2), Σ k=2s.
    # ⇒ α ≥ (n + 2 + B − s)/2.
    # For α ≥ 5n/9 need B − s ≥ (n − 18)/9.
    # B − s = Σ k(k−2)/2; minimized at all k=1 ⇒ B−s = −s ≥ −τ.
    return {
        "five_ninths_need_B_minus_s": "B - s >= (n-18)/9  (for p=2)",
        "min_B_minus_s_all_k1": "−s",
        "worst_case_s": "s = τ ⇒ B−s = −τ",
        "gap_1_9_vs_501_8500": str(Fraction(1, 9) - Fraction(501, 8500)),
        "S_K_Q_over_n_limit": str(Fraction(1, 9)),
        "uniform_margin_past_9001_17000_needs": str(Fraction(501, 8500)) + " + 2ε",
        "conclusion": (
            "QI+Δ≤4 compatible with all-k_x≤1 configurations (B=0); "
            "no forced linear density above constructions; S_K has Q/n→1/9"
        ),
    }


def multi_vertex_notes():
    """Structural consequences for k_x = r ≥ 2 under EX1 + linearity."""
    return {
        "exchange_T_minus_owners_plus_x": "misses all binom(r,2) cd-edges (cd-edge cannot contain x by linearity vs private edges)",
        "k4_forced_e2": 6,
        "k3_forced_e2": 3,
        "k2_forced_e2": 1,
        "rigid_k4_status": "ESTABLISHED via Ass3 sharp A_15 host (min-CE incompatible)",
    }


def main():
    named = [
        analyze_host("A_base", A_BASE),
        analyze_host("O", O),
        analyze_host("Pasch", PASCH),
        analyze_host("small", SMALL),
    ]

    # Affine images of named seeds (same n as seed)
    affine_hosts = []
    for seed in (A_BASE, O):
        for A in affine_images(seed)[:40]:
            affine_hosts.append(analyze_host("affine", A))
    affine_summary = {
        "n_hosts": len(affine_hosts),
        "all_qi1_qi3_qi4": all(h["all_qi1_qi3_qi4"] for h in affine_hosts),
        "ex1_fail_total": sum(h["ex1_fail_total"] for h in affine_hosts),
        "qi2_fail_total": sum(h["qi2_fail_total"] for h in affine_hosts),
        "kmax_global": max((h["kmax_global"] for h in affine_hosts), default=0),
        "s_ranges": sorted({(h["n"], h["s_min"], h["s_max"]) for h in affine_hosts}),
    }

    random_rows = []
    for n, seed in [(8, 757), (9, 758), (10, 759), (11, 760), (12, 761)]:
        hosts = random_linear_45(n, seed=seed, want=20)
        n_T = 0
        kmax = 0
        ex1_pairs = 0
        ex1_fail = 0
        qi2_fail = 0
        s_min, s_max = None, None
        for A in hosts:
            h = analyze_host(f"rand_n{n}", A)
            n_T += h["n_essential_T"]
            kmax = max(kmax, h["kmax_global"])
            ex1_pairs += h["ex1_pairs_total"]
            ex1_fail += h["ex1_fail_total"]
            qi2_fail += h["qi2_fail_total"]
            s_min = h["s_min"] if s_min is None else min(s_min, h["s_min"])
            s_max = h["s_max"] if s_max is None else max(s_max, h["s_max"])
        random_rows.append(
            {
                "n": n,
                "n_hosts": len(hosts),
                "n_essential_T": n_T,
                "kmax_global": kmax,
                "s_min": s_min,
                "s_max": s_max,
                "ex1_pairs": ex1_pairs,
                "ex1_fail": ex1_fail,
                "qi2_fail": qi2_fail,
            }
        )

    # Dependence: EX1/EX2 audit file (Ass1–3 landed)
    ex_audit = STORE / "internal/phase15-private-edge-exchange-audit.md"
    ex_audit_present = ex_audit.exists()
    if not ex_audit_present:
        raise SystemExit("EX1/EX2 audit missing; QI.2 promotion requires Ass1 prior")

    claims = [
        {
            "id": "QI.1",
            "claim": "Σ_x k_x = 2|P| for singleton-private system P",
            "status": "ESTABLISHED",
        },
        {
            "id": "QI.3",
            "claim": "e₁ ≥ 2|C| − |P|",
            "status": "ESTABLISHED",
        },
        {
            "id": "QI.4",
            "claim": "e₂ + e₃ ≤ m − 2|C| + |P|",
            "status": "ESTABLISHED",
        },
        {
            "id": "QI.Δ",
            "claim": "Δ≤4 ⇒ k_x ≤ deg(x) ≤ 4",
            "status": "ESTABLISHED",
        },
        {
            "id": "QI.2",
            "claim": "Σ binom(k_x,2) ≤ e₂",
            "status": "ESTABLISHED",
            "prior": "EX1 Ass1 ESTABLISHED",
            "finite_check": "0 failures on named + random linear (4,5) hosts",
        },
        {
            "id": "QI.EX2",
            "claim": "EX2 k_x≤4 beyond Δ≤4 band",
            "status": "ESTABLISHED",
            "prior": "Ass2 ESTABLISHED",
            "note": "In Δ≤4 band already implied by QI.Δ",
        },
        {
            "id": "QI.rigid4",
            "claim": "Rigid k_x=4 attained",
            "status": "ESTABLISHED",
            "prior": "Ass3 sharp A_15; min-CE incompatible",
        },
        {
            "id": "QI.Q_uniform",
            "claim": "Uniform Q≥n/9 or Q/n≥501/8500+δ from QI alone",
            "status": "INCOMPLETE",
            "obstruction": "B−s can equal −s (all k_x=1); S_K has Q/n→1/9",
        },
        {
            "id": "OL-46/47",
            "claim": "OL-46/47",
            "status": "INCOMPLETE",
        },
    ]

    cert = {
        "assignment": "Phase XV Ass4",
        "title": "Quantitative exchange inequalities",
        "independence": "store-only; exact integers/Fraction; no OPL",
        "ex1_ex2_audit_present": ex_audit_present,
        "ex1_ex2_audit_path": str(ex_audit),
        "claims": claims,
        "named_hosts": named,
        "affine_images": affine_summary,
        "random_linear_45": random_rows,
        "obstruction_arith": obstruction_arith(),
        "multi_vertex": multi_vertex_notes(),
        "max_min_P": {
            "A_base_s_range": [named[0]["s_min"], named[0]["s_max"]],
            "O_s_range": [named[1]["s_min"], named[1]["s_max"]],
            "Pasch_s_range": [named[2]["s_min"], named[2]["s_max"]],
            "note": "|P|=# singleton-private owners on an essential min transversal",
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2, sort_keys=False) + "\n")
    print(f"wrote {CERT}")
    print("named:", [(h["name"], h["s_min"], h["s_max"], h["kmax_global"], h["Q"]) for h in named])
    print("ex_audit_present:", ex_audit_present)
    print("random:", random_rows)
    return cert


if __name__ == "__main__":
    main()
