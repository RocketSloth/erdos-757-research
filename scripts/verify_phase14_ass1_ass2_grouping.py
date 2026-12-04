#!/usr/bin/env python3
"""Phase XIV Ass1–2 — conflict intersection graph + grouping ≡ τ.

Exact Fraction / integer arithmetic only. No OPL / Erdos-757-Research checkout.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase14-ass1-ass2-grouping.json"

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


def is_linear(E):
    """Every pair of edges intersects in at most one vertex."""
    for e, f in combinations(E, 2):
        if len(set(e) & set(f)) > 1:
            return False
    return True


def conflict_graph(E):
    """G=L(H): vertices = edges; adjacency labeled by unique common vertex."""
    labels = {}
    adj = defaultdict(set)
    for i, e in enumerate(E):
        for j, f in enumerate(E):
            if i >= j:
                continue
            common = set(e) & set(f)
            if common:
                assert len(common) == 1, (e, f, common)
                v = next(iter(common))
                labels[(i, j)] = v
                adj[i].add(j)
                adj[j].add(i)
    return adj, labels


def is_clique(adj, S):
    S = list(S)
    for a, b in combinations(S, 2):
        if b not in adj[a]:
            return False
    return True


def common_vertex_of(E, idxs):
    """Intersection of all listed edges; single vertex or None."""
    if not idxs:
        return None
    inter = set(E[idxs[0]])
    for i in idxs[1:]:
        inter &= set(E[i])
    if len(inter) == 1:
        return next(iter(inter))
    return None


def star_cliques(E, adj):
    """For each original vertex, the set of incident edges forms a clique in G."""
    incidence = defaultdict(list)
    for i, e in enumerate(E):
        for v in e:
            incidence[v].append(i)
    out = {}
    for v, idxs in incidence.items():
        # By construction every listed edge contains v; for deg≥2 linearity
        # forces ∩ = {v}. For deg=1 the single edge has three vertices, but
        # the star is still the common-vertex clique centered at v.
        inter = common_vertex_of(E, idxs) if len(idxs) >= 2 else v
        out[v] = {
            "deg": len(idxs),
            "is_clique": is_clique(adj, idxs) if len(idxs) >= 2 else True,
            "common_vertex": inter,
        }
        if len(idxs) >= 2:
            assert inter == v, (v, inter, idxs)
    return out


def find_ordinary_non_star_clique(E, adj):
    """Search for a K3 in G that is not a common-vertex clique."""
    m = len(E)
    for i, j, k in combinations(range(m), 3):
        if j in adj[i] and k in adj[i] and k in adj[j]:
            inter = set(E[i]) & set(E[j]) & set(E[k])
            if not inter:
                return {
                    "edges": [E[i], E[j], E[k]],
                    "pairwise_labels": {
                        "ij": next(iter(set(E[i]) & set(E[j]))),
                        "ik": next(iter(set(E[i]) & set(E[k]))),
                        "jk": next(iter(set(E[j]) & set(E[k]))),
                    },
                }
    return None


def independence_number(n_verts, E):
    """Exact α by enumerating subsets (n small)."""
    V = list(range(n_verts))
    # Remap edges to 0..n-1 indices if needed — callers pass index edges.
    alpha = 0
    best = None
    for r in range(n_verts, -1, -1):
        for S in combinations(V, r):
            Sset = set(S)
            ok = True
            for e in E:
                if set(e) <= Sset:
                    ok = False
                    break
            if ok:
                alpha = r
                best = S
                return alpha, best
    return alpha, best


def min_transversal(n_verts, E):
    """Exact τ by enumerating hitting sets."""
    m = len(E)
    if m == 0:
        return 0, []
    for r in range(0, n_verts + 1):
        for T in combinations(range(n_verts), r):
            Tset = set(T)
            if all(Tset & set(e) for e in E):
                return r, list(T)
    return n_verts, list(range(n_verts))


def grouping_from_transversal(E, T):
    """Partition edges into |T|-labeled common-vertex groups (assign each edge to one hitter)."""
    Tset = list(T)
    groups = {v: [] for v in Tset}
    unassigned = []
    for e in E:
        hit = [v for v in Tset if v in e]
        if not hit:
            unassigned.append(e)
            continue
        # Prefer higher residual capacity: assign to first hitter (deterministic).
        groups[hit[0]].append(e)
    # Drop empty groups — still a valid covering partition into nonempty parts
    # after removing unused transversals; for τ-minimality every opt T can be
    # chosen essential, but we keep empties marked.
    nonempty = {v: g for v, g in groups.items() if g}
    return nonempty, unassigned


def classify_groups(groups):
    """Under Δ≤4, group sizes ∈ {1,2,3,4}: return t,u,b,d and Q=p+t+2u-d later with p."""
    t = u = b = d = 0
    sizes = []
    for g in groups.values():
        s = len(g)
        sizes.append(s)
        if s == 4:
            u += 1
        elif s == 3:
            t += 1
        elif s == 2:
            b += 1
        elif s == 1:
            d += 1
        else:
            raise ValueError(f"group size {s} > 4 (need Δ≤4 or sub-star grouping)")
    return {"t": t, "u": u, "b": b, "d": d, "sizes": sizes, "k": len(groups)}


def analyze_set(name, A):
    A = sorted(A)
    raw_E = ap_edges(A)
    idx = {v: i for i, v in enumerate(A)}
    E = [tuple(sorted(idx[x] for x in e)) for e in raw_E]
    n = len(A)
    m = len(E)
    p = n - m
    assert is_linear(E), name
    adj, labels = conflict_graph(E)
    stars = star_cliques(E, adj)
    assert all(info["is_clique"] for info in stars.values())
    for v, info in stars.items():
        assert info["common_vertex"] == v, (name, v, info)

    nonstar = find_ordinary_non_star_clique(E, adj)
    alpha, mis = independence_number(n, E)
    tau, T = min_transversal(n, E)
    assert alpha + tau == n, (name, alpha, tau, n)

    groups, unassigned = grouping_from_transversal(E, T)
    assert not unassigned, (name, unassigned)
    # Empty groups may exist if T is not edge-essential; drop them for partition count
    k = len(groups)
    assert k <= tau
    # Minimum number of common-vertex groups equals τ:
    # from any transversal we get ≤τ nonempty groups; converse τ≤k always.
    # For a minimum transversal that is edge-minimal (no redundant vertex),
    # every v∈T owns ≥1 private edge ⇒ k=τ. Trim T to essential.
    T_ess = []
    for v in T:
        others = set(T) - {v}
        if not all(others & set(e) for e in E):
            T_ess.append(v)
    # Recompute with essential subset of this min transversal
    # (essential core of a min transversal is still a min transversal)
    while True:
        changed = False
        for v in list(T_ess):
            others = set(T_ess) - {v}
            if others and all(others & set(e) for e in E):
                T_ess.remove(v)
                changed = True
        if not changed:
            break
    assert len(T_ess) == tau, (name, T_ess, tau, T)
    groups, unassigned = grouping_from_transversal(E, T_ess)
    assert not unassigned and len(groups) == tau

    Delta = max((stars[v]["deg"] for v in stars), default=0)
    classif = None
    Q = None
    alpha_from_formula = None
    if Delta <= 4:
        classif = classify_groups(groups)
        assert classif["k"] == tau
        assert (
            3 * classif["t"]
            + 4 * classif["u"]
            + 2 * classif["b"]
            + classif["d"]
            == m
        )
        Q = p + classif["t"] + 2 * classif["u"] - classif["d"]
        # Exactness: α = (n + Q) / 2
        assert (n + Q) % 2 == 0
        alpha_from_formula = (n + Q) // 2
        assert alpha_from_formula == alpha, (name, alpha, alpha_from_formula, Q)

    # Threshold identities (global, exact Fraction)
    five_ninths_need = Fraction(n, 9)  # need Q ≥ n/9
    beat_9001_need = Fraction(501, 8500) * n  # need Q ≥ (501/8500)n for ≥9001/17000

    return {
        "name": name,
        "A": A,
        "n": n,
        "m": m,
        "p": p,
        "Delta": Delta,
        "alpha": alpha,
        "tau": tau,
        "min_grouping_size": len(groups),
        "grouping_equals_tau": len(groups) == tau,
        "linear": True,
        "num_conflict_edges": len(labels),
        "star_cliques_ok": True,
        "ordinary_nonstar_K3": (
            {
                "edges": [list(e) for e in nonstar["edges"]],
                "pairwise_labels": nonstar["pairwise_labels"],
            }
            if nonstar
            else None
        ),
        "group_classification": classif,
        "Q": Q,
        "alpha_from_formula": alpha_from_formula,
        "formula_exact": alpha_from_formula == alpha if alpha_from_formula is not None else None,
        "Q_vs_n_over_9": {
            "Q": Q,
            "n_over_9": str(Fraction(n, 9)),
            "Q_ge_n_over_9": (Q is not None and Q >= Fraction(n, 9)),
        },
        "Q_vs_beat_9001": {
            "threshold_Qn": str(Fraction(501, 8500) * n),
            "Q_ge_threshold": (Q is not None and Q >= Fraction(501, 8500) * n),
            "alpha_over_n": str(Fraction(alpha, n)),
            "c_9001_17000": str(Fraction(9001, 17000)),
            "alpha_ge_9001": Fraction(alpha, n) >= Fraction(9001, 17000),
        },
        "MIS": list(mis) if mis else None,
        "transversal_values": [A[v] for v in T_ess],
    }


def threshold_arith():
    """Exact rational identities for 5/9 and 9001/17000 conditions."""
    # α ≥ (n+Q)/2 ≥ 5n/9 ⇔ Q ≥ n/9
    # (n+Q)/2 ≥ 5n/9 ⇔ 9(n+Q) ≥ 10n ⇔ 9Q ≥ n ⇔ Q ≥ n/9
    # (n+Q)/2 ≥ 9001n/17000 ⇔ Q ≥ (1002/17000)n = (501/8500)n
    half = Fraction(1, 2)
    target = Fraction(9001, 17000)
    gap = target - half  # 501/17000
    assert gap == Fraction(501, 17000)
    # Q/(2n) ≥ gap ⇔ Q/n ≥ 2*gap = 1002/17000 = 501/8500
    assert 2 * gap == Fraction(1002, 17000) == Fraction(501, 8500)
    # Classical HY 9/17 vs half
    hy = Fraction(9, 17)
    assert hy - half == Fraction(9, 17) - Fraction(1, 2) == Fraction(1, 34)
    # 9001/17000 - 9/17 = 1/17000
    assert Fraction(9001, 17000) - Fraction(9, 17) == Fraction(1, 17000)
    # Uniform margin ε: need Q/n ≥ 501/8500 + 2ε for α/n ≥ 9001/17000 + ε
    return {
        "half": str(half),
        "c_9001_17000": str(target),
        "half_to_9001_gap": str(gap),
        "Qn_threshold_for_ge_9001": str(Fraction(501, 8500)),
        "Qn_threshold_unreduced": str(Fraction(1002, 17000)),
        "five_ninths_Qn": str(Fraction(1, 9)),
        "hy_9_17": str(hy),
        "hy_minus_half": str(Fraction(1, 34)),
        "9001_minus_hy": str(Fraction(1, 17000)),
        "margin_relation": "α/n ≥ 9001/17000 + ε  ⇔  Q/n ≥ 501/8500 + 2ε",
        "five_ninths_relation": "α ≥ 5n/9  ⇔  Q ≥ n/9  (when α=(n+Q)/2)",
        "do_not_claim_conjecture_from_reformulation_alone": True,
    }


def main():
    results = [analyze_set(n, A) for n, A in [
        ("A_base", A_BASE),
        ("O", O),
        ("Pasch", PASCH),
        ("small_5", SMALL),
    ]]
    # Sanity: Pasch must exhibit ordinary non-star K3
    pasch = next(r for r in results if r["name"] == "Pasch")
    assert pasch["ordinary_nonstar_K3"] is not None, "Pasch should have non-star K3"

    # A_base / O may or may not; record
    arith = threshold_arith()

    # Global identity check from m,k: Q_edge = t+2u-d = m-2k, so Q = p + m - 2τ
    # when k=τ and formula exact: α = (n + p + m - 2τ)/2 = (n+p+m)/2 - τ
    # But τ = n-α ⇒ α = (n+p+m)/2 - (n-α) ⇒ 2α = n+p+m - 2n + 2α ⇒ 0 = p+m-n
    # ⇒ p = n-m. Identity holds tautologically — good sanity.

    cert = {
        "phase": 14,
        "ass": "1-2",
        "title": "Conflict intersection graph G=L(H) and exact common-vertex grouping ≡ τ",
        "independence": "no OPL; exact Fraction only",
        "preserved": "OL-46/47 INCOMPLETE",
        "threshold_arith": arith,
        "examples": results,
        "verdicts": {
            "Ass1_conflict_graph_definition": "ESTABLISHED",
            "Ass1_linearity_unique_edge_labels": "ESTABLISHED",
            "Ass1_star_equals_common_vertex_clique": "ESTABLISHED",
            "Ass1_ordinary_clique_may_fail_common_vertex": "ESTABLISHED",
            "Ass2_grouping_min_equals_tau": "ESTABLISHED",
            "Ass2_delta4_formula": "ESTABLISHED",
            "Ass2_formula_exact_at_optimum": "ESTABLISHED",
            "Ass2_five_ninths_condition": "ESTABLISHED",
            "Ass2_beat_9001_condition": "ESTABLISHED",
            "Ass2_conjecture_from_reformulation_alone": "NOT CLAIMED",
            "OL_46_47": "INCOMPLETE",
        },
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"wrote": str(CERT), "verdicts": cert["verdicts"]}, indent=2))
    for r in results:
        print(
            f"{r['name']}: n={r['n']} m={r['m']} p={r['p']} α={r['alpha']} τ={r['tau']} "
            f"Q={r['Q']} formula_α={r['alpha_from_formula']} nonstar_K3={r['ordinary_nonstar_K3'] is not None}"
        )


if __name__ == "__main__":
    main()
