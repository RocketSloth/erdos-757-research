#!/usr/bin/env python3
"""Phase XIV Ass3 — anchor-controlled matching deficiency of G=L(H).

Exact integer arithmetic only. No OPL / Erdos-757-Research checkout.

Checks:
  - Tutte–Berge deficiency == m - 2ν(G) on named seeds
  - def(G) ≤ floor(p/2) with p = n - m
  - proof ledger: for every U, each edge-component has n_i - m_i ≥ 2,
    2c(G-U) ≤ p+|U|, and odd(G-U)-|U| ≤ floor(p/2)
  - p=2 consequences: parity perfect/near-perfect matching; no cut-vertex split
  - abstract MidInj (Fano) shows realizability is essential for the component bound
"""
from __future__ import annotations

import json
import random
from collections import defaultdict, deque
from itertools import combinations, product
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase14-ass3-matching-deficiency.json"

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


def conflict_adj(E):
    m = len(E)
    adj = {i: set() for i in range(m)}
    for i, j in combinations(range(m), 2):
        if set(E[i]) & set(E[j]):
            adj[i].add(j)
            adj[j].add(i)
    return adj


def components(adj, verts):
    rem = set(verts)
    comps = []
    while rem:
        s = rem.pop()
        q = deque([s])
        comp = {s}
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v in rem:
                    rem.remove(v)
                    comp.add(v)
                    q.append(v)
        comps.append(frozenset(comp))
    return comps


def max_matching_size(adj, verts) -> int:
    """Maximum matching via lowest-bit subset DP (n ≤ 20)."""
    V = list(verts)
    n = len(V)
    if n == 0:
        return 0
    if n > 20:
        raise ValueError(f"matching DP too large: n={n}")
    idx = {v: i for i, v in enumerate(V)}
    neigh = [[] for _ in range(n)]
    for v in V:
        for w in adj[v]:
            if w in idx and idx[w] > idx[v]:
                neigh[idx[v]].append(idx[w])
    N = 1 << n
    dp = [0] * N
    for mask in range(N):
        if mask.bit_count() < 2:
            continue
        v = (mask & -mask).bit_length() - 1
        best = dp[mask ^ (1 << v)]
        for w in neigh[v]:
            if mask & (1 << w):
                best = max(best, 1 + dp[mask ^ (1 << v) ^ (1 << w)])
        dp[mask] = best
    return dp[N - 1]


def hypergraph_edge_components(E, Vset):
    """Return (edge-containing components as (verts, edges), isolates)."""
    if not E:
        return [], list(Vset)
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for e in E:
        el = list(e)
        for i in range(1, len(el)):
            union(el[0], el[i])

    buckets = defaultdict(list)
    used = set()
    for e in E:
        root = find(next(iter(e)))
        buckets[root].append(e)
        used |= set(e)

    ecomps = []
    for elist in buckets.values():
        uniq = []
        seen = set()
        for e in elist:
            if e not in seen:
                seen.add(e)
                uniq.append(e)
        verts = set()
        for e in uniq:
            verts |= set(e)
        ecomps.append((frozenset(verts), uniq))
    isolates = [v for v in Vset if v not in used]
    return ecomps, isolates


def audit_instance(name, A, E=None, require_45=True):
    A = list(A)
    if E is None:
        E = ap_edges(A)
    n, m = len(A), len(E)
    p = n - m
    adj = conflict_adj(E)
    nu = max_matching_size(adj, range(m))
    deficiency = m - 2 * nu

    # Tutte–Berge + proof ledger over all U
    tb_best = 0
    ledger_fail = 0
    odd_bound_fail = 0
    for r in range(m + 1):
        for U in combinations(range(m), r):
            Uset = set(U)
            remain_E = [E[i] for i in range(m) if i not in Uset]
            remain_v = [i for i in range(m) if i not in Uset]
            ecomps, isolates = hypergraph_edge_components(remain_E, set(A))
            gcomps = components(adj, remain_v)
            if len(ecomps) != len(gcomps):
                ledger_fail += 1
            sizes_h = sorted(len(ec[1]) for ec in ecomps)
            sizes_g = sorted(len(gc) for gc in gcomps)
            if sizes_h != sizes_g:
                ledger_fail += 1
            for verts, edges in ecomps:
                if len(verts) - len(edges) < 2:
                    ledger_fail += 1
            c = len(gcomps)
            if 2 * c > p + r:
                ledger_fail += 1
            odd = sum(1 for gc in gcomps if len(gc) % 2 == 1)
            val = odd - r
            if val > tb_best:
                tb_best = val
            if val > p // 2:
                odd_bound_fail += 1

    cut_split = False
    if p == 2 and m >= 1:
        for u in range(m):
            remain = [i for i in range(m) if i != u]
            if len(components(adj, remain)) >= 2:
                cut_split = True
                break

    parity_ok = True
    if p == 2:
        if m % 2 == 0:
            parity_ok = deficiency == 0
        else:
            parity_ok = deficiency == 1

    row = {
        "name": name,
        "n": n,
        "m": m,
        "p": p,
        "nu": nu,
        "deficiency": deficiency,
        "tutte_berge": tb_best,
        "floor_p_over_2": p // 2,
        "def_le_bound": deficiency <= p // 2,
        "tb_equals_def": tb_best == deficiency,
        "ledger_fail": ledger_fail,
        "odd_bound_fail": odd_bound_fail,
        "cut_split": cut_split,
        "parity_ok": parity_ok,
        "is_45": is_45(A) if require_45 else None,
        "weak_sidon": is_weak_sidon(A),
    }
    return row


def fano_abstract():
    """Fano plane as linear MidInj abstract (not AP-realizable)."""
    # Standard Fano lines on {0..6}
    E = [
        (0, 1, 2),
        (0, 3, 4),
        (0, 5, 6),
        (1, 3, 5),
        (1, 4, 6),
        (2, 3, 6),
        (2, 4, 5),
    ]
    # one injective midpoint assignment (not geometrically realizable)
    mids = (0, 3, 5, 1, 4, 6, 2)
    assert len(set(mids)) == 7
    n, m = 7, 7
    p = n - m  # 0
    adj = conflict_adj(E)
    nu = max_matching_size(adj, range(m))
    deficiency = m - 2 * nu
    ecomps, _ = hypergraph_edge_components(E, set(range(n)))
    comp_bounds = [len(v) - len(e) for v, e in ecomps]
    return {
        "name": "Fano_abstract_MidInj",
        "n": n,
        "m": m,
        "p": p,
        "nu": nu,
        "deficiency": deficiency,
        "floor_p_over_2": p // 2,
        "def_le_bound": deficiency <= p // 2,
        "component_n_minus_m": comp_bounds,
        "component_bound_holds": all(x >= 2 for x in comp_bounds),
        "mids": list(mids),
        "note": "Abstract MidInj with p=0; component bound n_i-m_i>=2 fails; deficiency 1 > floor(0/2).",
    }


def sample_45(seed=0, max_n=11):
    random.seed(seed)
    rows = []
    counterexamples = []
    for n in range(4, max_n + 1):
        universe = list(range(0, 3 * n + 8))
        trials = 220 if n <= 8 else 100
        for _ in range(trials):
            A = sorted(random.sample(universe, n))
            if not is_45(A):
                continue
            E = ap_edges(A)
            if not E or len(E) > 18:
                continue
            row = audit_instance(f"sample_n{n}", A)
            rows.append(
                {
                    "n": row["n"],
                    "m": row["m"],
                    "p": row["p"],
                    "deficiency": row["deficiency"],
                    "bound": row["floor_p_over_2"],
                    "ok": row["def_le_bound"],
                    "ledger_fail": row["ledger_fail"],
                    "odd_bound_fail": row["odd_bound_fail"],
                }
            )
            if (not row["def_le_bound"]) or row["ledger_fail"] or row["odd_bound_fail"]:
                counterexamples.append({"A": A, **rows[-1]})
    return rows, counterexamples


def main():
    named = [
        audit_instance("A_base", A_BASE),
        audit_instance("O", O),
        audit_instance("Pasch", PASCH),
        audit_instance("SMALL", SMALL),
    ]
    fano = fano_abstract()
    samples, cex = sample_45()

    claims = {
        "MD.1_component_midpoint_cap": {
            "claim": "For realizable MidInj H, every edge-containing component of H-U has n_i-m_i >= 2",
            "status": "ESTABLISHED",
            "note": "Geometric min/max under injective realization; equivalently hereditary weak Sidon m(H[V_i]) <= n_i-2",
        },
        "MD.2_line_graph_components": {
            "claim": "Components of G-U = L(H-U) biject with edge-containing components of H-U",
            "status": "ESTABLISHED",
            "note": "Standard for uniform hypergraphs; isolates of H-U absent from G",
        },
        "MD.3_two_c_budget": {
            "claim": "2c(G-U) <= p+|U|",
            "status": "ESTABLISHED",
            "note": "sum (n_i-m_i) = p+|U| >= 2c + n_iso",
        },
        "MD.4_tutte_odd_bound": {
            "claim": "odd(G-U)-|U| <= floor(p/2)",
            "status": "ESTABLISHED",
            "note": "odd <= c <= floor((p+|U|)/2) => odd-|U| <= floor((p-|U|)/2) <= floor(p/2)",
        },
        "MD.5_deficiency": {
            "claim": "def(G)=m-2ν(G) <= floor(p/2) for realizable MidInj AP-hypergraphs",
            "status": "ESTABLISHED",
            "note": "Tutte–Berge + MD.4",
        },
        "MD.6_p2_parity": {
            "claim": "p=2 => perfect matching in G if m even; deficiency 1 if m odd",
            "status": "ESTABLISHED",
            "note": "def <= 1 and def ≡ m (mod 2)",
        },
        "MD.7_p2_no_cut_split": {
            "claim": "p=2 => deleting one conflict cannot split G into two nonempty components",
            "status": "ESTABLISHED",
            "note": "2c <= p+1 = 3 => c <= 1",
        },
        "MD.8_isolates": {
            "claim": "Isolated original vertices are absent from G and only help the budget",
            "status": "ESTABLISHED",
        },
        "MD.9_abstract_without_realization": {
            "claim": "Injective μ alone (no realization) => component bound / deficiency",
            "status": "REFUTED",
            "note": "Fano MidInj: p=0, n-m component bound fails, deficiency 1 > 0",
        },
        "MD.10_finishes_OL46": {
            "claim": "Matching deficiency finishes OL-46/47 / full deg-1 ban / strict 5/9",
            "status": "not claimed",
        },
        "MD.11_literature_novelty": {
            "claim": "Deep novelty beyond Tutte–Berge + MidInj packaging",
            "status": "INCOMPLETE",
            "note": "Do not assert first discovery; Tutte–Berge classical; MidInj cap from Ma–Tang / Phase XI",
        },
    }

    assert all(r["def_le_bound"] and r["tb_equals_def"] and r["ledger_fail"] == 0 and r["odd_bound_fail"] == 0 for r in named)
    assert all(r["parity_ok"] for r in named if r["p"] == 2)
    assert all(not r["cut_split"] for r in named if r["p"] == 2)
    assert fano["component_bound_holds"] is False
    assert fano["def_le_bound"] is False
    assert len(cex) == 0
    assert all(s["ok"] and s["ledger_fail"] == 0 and s["odd_bound_fail"] == 0 for s in samples)

    cert = {
        "assignment": "Phase XIV Ass3",
        "title": "Anchor-controlled matching deficiency of G=L(H)",
        "independence": "no OPL / Erdos-757-Research checkout; exact integers only",
        "named_instances": named,
        "fano_abstract_counterexample_to_bare_MidInj": fano,
        "random_45_sample": {
            "count": len(samples),
            "counterexamples": len(cex),
            "seed": 0,
            "max_n": 11,
        },
        "claims": claims,
        "OL_46_47": "INCOMPLETE (preserved)",
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"cert": str(CERT), "named": named, "fano": fano, "samples": len(samples), "cex": len(cex)}, indent=2))


if __name__ == "__main__":
    main()
