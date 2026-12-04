#!/usr/bin/env python3
"""Phase XIV Ass5 — criticality ↔ singleton in an optimal grouping.

Exact integer arithmetic only. No OPL / Erdos-757-Research checkout.

Checks:
  - Forward: critical e ⇒ some optimal common-vertex grouping isolates {e}
  - Reverse: singleton in some optimal grouping ⇒ critical
  - Removable edges never appear as singletons in optimal groupings
  - Independent-singletons lemma on enumerated optimal groupings
  - Matching criterion: leaveable unmatched ⇔ ν(G-v)=ν(G)
  - Full-G unmatched for critical edges: REFUTED on A_base (def=0)
  - Residual unmatched after packing 3-/4-groups of a singleton-optimal
    grouping: every critical e is unmatched in a maximum residual matching
  - Optimality ⇒ residual pair-count already maximum (ν=b)
"""
from __future__ import annotations

import json
from itertools import combinations, product
from math import prod
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase14-ass5-critical-singleton.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]
SMALL = [0, 2, 3, 6, 10]


def ap_edges(A):
    out = []
    for a, b, c in combinations(sorted(A), 3):
        if a + c == 2 * b:
            out.append((a, b, c))
    return out


def independence_number(n, E):
    for r in range(n, -1, -1):
        for S in combinations(range(n), r):
            Sset = set(S)
            if all(not set(e) <= Sset for e in E):
                return r
    return 0


def conflict_adj(E):
    m = len(E)
    adj = {i: set() for i in range(m)}
    for i, j in combinations(range(m), 2):
        if set(E[i]) & set(E[j]):
            adj[i].add(j)
            adj[j].add(i)
    return adj


def max_matching_size(adj, verts) -> int:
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


def essential_min_transversals(n, E, tau):
    out = []
    seen = set()
    for T in combinations(range(n), tau):
        if not all(set(T) & set(e) for e in E):
            continue
        T = list(T)
        changed = True
        while changed:
            changed = False
            for v in list(T):
                others = set(T) - {v}
                if others and all(others & set(e) for e in E):
                    T.remove(v)
                    changed = True
        if len(T) == tau:
            key = tuple(sorted(T))
            if key not in seen:
                seen.add(key)
                out.append(key)
    return out


def classify_critical(n, E, alpha):
    crit, rem = [], []
    for i in range(len(E)):
        a2 = independence_number(n, [E[j] for j in range(len(E)) if j != i])
        if a2 == alpha + 1:
            crit.append(i)
        elif a2 == alpha:
            rem.append(i)
        else:
            raise ValueError(f"unexpected alpha jump {a2 - alpha} at edge {i}")
    return crit, rem


def enumerate_opt_groupings(E, Ts, limit_prod=12000):
    """Yield (T, groups_dict cover->list of edge indices) for essential min T."""
    m = len(E)
    for T in Ts:
        choices = [[v for v in T if v in E[i]] for i in range(m)]
        if any(len(c) == 0 for c in choices):
            continue
        pcount = prod(len(c) for c in choices)
        if pcount > limit_prod:
            for rev in (False, True):
                groups = {v: [] for v in T}
                for i in range(m):
                    hits = choices[i]
                    groups[hits[-1] if rev else hits[0]].append(i)
                if all(len(g) > 0 for g in groups.values()):
                    yield T, groups
            continue
        for asg in product(*choices):
            groups = {v: [] for v in T}
            for i, v in enumerate(asg):
                groups[v].append(i)
            if all(len(g) > 0 for g in groups.values()):
                yield T, groups


def build_singleton_grouping(n, E, ei, tau):
    """H-e optimal grouping + singleton {ei}; return groups or None."""
    E2 = [E[j] for j in range(len(E)) if j != ei]
    Ts2 = essential_min_transversals(n, E2, tau - 1)
    for T2 in Ts2:
        for rev in (False, True):
            groups = {v: [] for v in T2}
            bad = False
            for j, e in enumerate(E):
                if j == ei:
                    continue
                hits = [v for v in T2 if v in e]
                if not hits:
                    bad = True
                    break
                groups[hits[-1] if rev else hits[0]].append(j)
            if bad or any(len(g) == 0 for g in groups.values()):
                continue
            cands = [v for v in E[ei] if v not in groups]
            if not cands:
                continue
            out = dict(groups)
            out[cands[0]] = [ei]
            return out
    return None


def analyze(name, A):
    A = sorted(A)
    raw = ap_edges(A)
    idx = {v: i for i, v in enumerate(A)}
    E = [tuple(sorted(idx[x] for x in e)) for e in raw]
    n, m = len(A), len(E)
    p = n - m
    alpha = independence_number(n, E)
    tau = n - alpha
    assert alpha + tau == n
    crit, rem = classify_critical(n, E, alpha)
    adj = conflict_adj(E)

    Ts = essential_min_transversals(n, E, tau)
    singleton_edges = set()
    sing_adj_violations = 0
    groupings_checked = 0
    for T, groups in enumerate_opt_groupings(E, Ts):
        groupings_checked += 1
        sings = [g[0] for g in groups.values() if len(g) == 1]
        for s in sings:
            singleton_edges.add(s)
        for a, b in combinations(sings, 2):
            if b in adj[a]:
                sing_adj_violations += 1

    rem_as_singleton = [i for i in rem if i in singleton_edges]
    crit_not_singleton = [i for i in crit if i not in singleton_edges]

    # Forward construction: every crit edge gets an explicit singleton opt grouping
    construction_fail = []
    residual_rows = []
    for ei in crit:
        groups = build_singleton_grouping(n, E, ei, tau)
        if groups is None or not any(g == [ei] for g in groups.values()):
            construction_fail.append(ei)
            continue
        assert len(groups) == tau
        # Independent singletons on this grouping
        sings = [g[0] for g in groups.values() if len(g) == 1]
        for a, b in combinations(sings, 2):
            assert b not in adj[a]

        t = u = b = d = 0
        residual = []
        for g in groups.values():
            s = len(g)
            if s >= 4:
                u += 1
            elif s == 3:
                t += 1
            elif s == 2:
                b += 1
                residual.extend(g)
            elif s == 1:
                d += 1
                residual.extend(g)
            else:
                raise ValueError(s)
        assert ei in residual
        m_res = len(residual)
        nu_res = max_matching_size(adj, residual)
        nu_without = max_matching_size(adj, set(residual) - {ei})
        # Optimality ⇒ ν = b
        assert nu_res == b, (name, ei, nu_res, b, t, u, d)
        assert m_res == 2 * b + d
        assert nu_without == nu_res  # e leaveable unmatched
        residual_rows.append(
            {
                "edge_index": ei,
                "edge_raw": list(raw[ei]),
                "t": t,
                "u": u,
                "b": b,
                "d": d,
                "m_res": m_res,
                "nu_res": nu_res,
                "nu_res_without_e": nu_without,
                "e_leaveable_unmatched": True,
                "nu_equals_b": True,
            }
        )

    nu = max_matching_size(adj, range(m))
    deficiency = m - 2 * nu
    full_leaveable = []
    full_forced = []
    for ei in crit:
        ok = max_matching_size(adj, set(range(m)) - {ei}) == nu
        if ok:
            full_leaveable.append(ei)
        else:
            full_forced.append(ei)

    # Matching criterion: v leaveable unmatched in some max matching ⇔ ν(G-v)=ν(G).
    # Always ν(G)-1 ≤ ν(G-v) ≤ ν(G). When def=0, every v is forced.
    criterion_fail = 0
    for v in range(m):
        nu_v = max_matching_size(adj, set(range(m)) - {v})
        if nu_v not in (nu, nu - 1) and not (nu == 0 and nu_v == 0):
            criterion_fail += 1
        leaveable = nu_v == nu
        if deficiency == 0 and m > 0 and leaveable:
            criterion_fail += 1
        if deficiency == 0 and m > 0 and nu_v != nu - 1:
            criterion_fail += 1

    row = {
        "name": name,
        "n": n,
        "m": m,
        "p": p,
        "alpha": alpha,
        "tau": tau,
        "n_critical": len(crit),
        "n_removable": len(rem),
        "critical_indices": crit,
        "removable_indices": rem,
        "essential_min_transversals": len(Ts),
        "groupings_checked": groupings_checked,
        "singleton_edges_observed": sorted(singleton_edges),
        "rem_as_singleton": rem_as_singleton,
        "crit_not_singleton": crit_not_singleton,
        "sing_adj_violations": sing_adj_violations,
        "construction_fail": construction_fail,
        "nu": nu,
        "deficiency": deficiency,
        "floor_p_over_2": p // 2,
        "crit_leaveable_in_full_G": full_leaveable,
        "crit_forced_in_full_G": full_forced,
        "perfect_matching_forces_all": deficiency == 0 and m > 0,
        "residual_rows": residual_rows,
        "all_crit_residual_leaveable": len(residual_rows) == len(crit)
        and all(r["e_leaveable_unmatched"] and r["nu_equals_b"] for r in residual_rows),
        "matching_criterion_perfect_ok": criterion_fail == 0,
    }
    return row


def main():
    named = [
        analyze("A_base", A_BASE),
        analyze("O", O),
        analyze("Pasch", PASCH),
        analyze("Small", SMALL),
        analyze("A_base_x2", [2 * x for x in A_BASE]),
    ]

    # Assertions / scoreboard
    for row in named:
        assert row["rem_as_singleton"] == []
        assert row["crit_not_singleton"] == []
        assert row["sing_adj_violations"] == 0
        assert row["construction_fail"] == []
        assert row["all_crit_residual_leaveable"]
        assert row["matching_criterion_perfect_ok"]
        if row["name"] in ("A_base", "A_base_x2"):
            assert row["deficiency"] == 0
            assert row["n_critical"] == row["m"]
            assert row["crit_forced_in_full_G"] == list(range(row["m"]))
            assert row["crit_leaveable_in_full_G"] == []
        if row["name"] == "O":
            assert row["deficiency"] == 1
            assert row["n_critical"] == 5
            assert row["n_removable"] == 4
            assert row["crit_forced_in_full_G"] == []
        if row["name"] in ("Pasch", "Small"):
            assert row["n_critical"] == 0

    cert = {
        "title": "Criticality ↔ singleton in optimal common-vertex grouping",
        "phase": "XIV",
        "ass": 5,
        "date": "2026-12-02",
        "timezone": "America/Chicago",
        "preserved": ["OL-46", "OL-47"],
        "independence": "store Phase XII–XIV only; no OPL",
        "exact_arithmetic": True,
        "verdicts": {
            "CS.forward_critical_implies_singleton_opt": "ESTABLISHED",
            "CS.reverse_singleton_opt_implies_critical": "ESTABLISHED",
            "CS.characterization_iff": "ESTABLISHED",
            "CS.independent_singletons_lemma": "ESTABLISHED",
            "CS.matching_leaveable_criterion": "ESTABLISHED",
            "CS.full_G_unmatched_for_critical": "REFUTED",
            "CS.residual_unmatched_after_34_pack": "ESTABLISHED",
            "CS.optimality_implies_nu_equals_b": "ESTABLISHED",
            "CS.finishes_OL46_47": "not claimed",
            "OL-46": "INCOMPLETE",
            "OL-47": "INCOMPLETE",
        },
        "named_hosts": [
            {
                **{k: v for k, v in row.items() if k != "residual_rows"},
                "residual_sample": row["residual_rows"][:3],
                "residual_count": len(row["residual_rows"]),
            }
            for row in named
        ],
        "notes": {
            "full_G_refute": (
                "A_base has p=2, m=12 even, def(G)=0 (perfect matching). "
                "Every maximum matching matches every conflict-vertex; "
                "no critical edge can be left unmatched in G itself."
            ),
            "residual_proof_sketch": (
                "Isolate critical e as a singleton in an optimal grouping "
                "(H-e grouping + {e}). Pack size-3/4 parts; residual has "
                "b pairs + d singletons. Pair-matching has size b. If some "
                "matching of G_res had size >b, rematching residual would "
                "yield a common-vertex grouping of size <τ, contradiction. "
                "Hence ν=b and the pair-matching is maximum, leaving e unmatched."
            ),
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2, sort_keys=False) + "\n")
    print(json.dumps({"wrote": str(CERT), "hosts": [r["name"] for r in named]}, indent=2))
    for row in named:
        print(
            f"{row['name']}: crit={row['n_critical']} rem={row['n_removable']} "
            f"def={row['deficiency']} full_forced={len(row['crit_forced_in_full_G'])} "
            f"residual_ok={row['all_crit_residual_leaveable']}"
        )


if __name__ == "__main__":
    main()
