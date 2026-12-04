#!/usr/bin/env python3
"""Phase XV Ass5 — matching resilience MR1–MR3 for p=2.

Exact integer arithmetic only. No OPL / Erdos-757-Research checkout.

Statements (internal/phase15-mr-statements.md):
  MR1: p=2, m odd ⇒ G−v has a perfect matching for every conflict v.
  MR2: p=2, m even ⇒ G−{u,v} has a PM unless G_res is exactly two odd components.
  MR3: deg-2-labeled G-edges lie in some PM when m even (via p_live≤3 after deletion).

Also records Ass4 A_base Ass7 flag: d_res=3, p_live=6 vs original p=2.
"""
from __future__ import annotations

import json
import random
from collections import defaultdict, deque
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase15-ass5-matching-resilience.json"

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


def degrees(E, V):
    deg = {v: 0 for v in V}
    for e in E:
        for v in e:
            deg[v] += 1
    return deg


def live_surplus(E_res, V):
    """Return (n_live, m_res, p_live, n_iso)."""
    used = set()
    for e in E_res:
        used |= set(e)
    n_live = len(used)
    m_res = len(E_res)
    n_iso = len(V) - n_live
    p_live = n_live - m_res
    return n_live, m_res, p_live, n_iso


def is_linear(E) -> bool:
    pairs = set()
    for e in E:
        for pr in combinations(e, 2):
            if pr in pairs:
                return False
            pairs.add(pr)
    return True


def edge_label(e, f):
    inter = set(e) & set(f)
    if len(inter) != 1:
        return None
    return next(iter(inter))


def audit_p2_host(name, A, require_p2=True):
    A = list(A)
    E = ap_edges(A)
    n, m = len(A), len(E)
    p = n - m
    if require_p2 and p != 2:
        return {
            "name": name,
            "n": n,
            "m": m,
            "p": p,
            "skipped": True,
            "skip_reason": f"p={p} ≠ 2 (MR1–3 scoped to two-anchor hosts)",
            "mr1_ok": True,
            "mr2_ok": True,
            "mr3_ok": True,
            "mr1_applicable": False,
            "mr2_applicable": False,
            "mr1_checked": 0,
            "mr1_fail_count": 0,
            "mr2_checked": 0,
            "mr2_pm_count": 0,
            "mr2_barrier_count": 0,
            "mr2_fail_count": 0,
            "mr2_barrier_examples": [],
            "mr3_pairs": 0,
            "mr3_fail_count": 0,
            "mr3_sample": [],
            "factor_critical": False,
            "n_deg2": 0,
            "nu": None,
            "deficiency": None,
        }
    V = set(A)
    adj = conflict_adj(E)
    deg = degrees(E, V)
    nu = max_matching_size(adj, range(m))
    deficiency = m - 2 * nu

    mr1_fail = []
    mr1_rows = []
    if m % 2 == 1:
        for i in range(m):
            remain_idx = [j for j in range(m) if j != i]
            E_res = [E[j] for j in remain_idx]
            # remap adj to remain indices as a set of original indices
            rem_adj = {j: adj[j] & set(remain_idx) for j in remain_idx}
            nu_res = max_matching_size(rem_adj, remain_idx)
            def_res = (m - 1) - 2 * nu_res
            n_live, m_res, p_live, n_iso = live_surplus(E_res, V)
            row = {
                "deleted": i,
                "edge": list(E[i]),
                "m_res": m_res,
                "p_live": p_live,
                "n_iso": n_iso,
                "def_res": def_res,
                "floor_p_live_2": p_live // 2,
                "p_live_le_3": p_live <= 3,
                "perfect": def_res == 0,
            }
            mr1_rows.append(row)
            if p_live > 3 or def_res != 0 or def_res > p_live // 2:
                mr1_fail.append(row)

    mr2_fail = []
    mr2_barrier_examples = []
    mr2_pm_count = 0
    mr2_barrier_count = 0
    mr2_checked = 0
    if m % 2 == 0 and m <= 14:
        for u, v in combinations(range(m), 2):
            remain_idx = [j for j in range(m) if j not in (u, v)]
            E_res = [E[j] for j in remain_idx]
            rem_adj = {j: adj[j] & set(remain_idx) for j in remain_idx}
            nu_res = max_matching_size(rem_adj, remain_idx)
            def_res = (m - 2) - 2 * nu_res
            n_live, m_res, p_live, n_iso = live_surplus(E_res, V)
            comps = components(rem_adj, remain_idx)
            odd_comps = [c for c in comps if len(c) % 2 == 1]
            two_odd = len(comps) == 2 and len(odd_comps) == 2
            has_pm = def_res == 0
            mr2_checked += 1
            # Claim: has_pm XOR two_odd characterization:
            # has PM unless exactly two odd components.
            # Equivalently: (not has_pm) ⇒ two_odd, and two_odd ⇒ not has_pm.
            ok = (has_pm and not two_odd) or (not has_pm and two_odd)
            # Also structural bounds
            bound_ok = p_live <= 4 and def_res <= p_live // 2 and def_res % 2 == 0
            if has_pm:
                mr2_pm_count += 1
            if two_odd:
                mr2_barrier_count += 1
                if len(mr2_barrier_examples) < 5:
                    mr2_barrier_examples.append(
                        {
                            "deleted": [u, v],
                            "edges": [list(E[u]), list(E[v])],
                            "p_live": p_live,
                            "n_iso": n_iso,
                            "def_res": def_res,
                            "comp_sizes": sorted(len(c) for c in comps),
                        }
                    )
            if (not ok) or (not bound_ok) or (def_res not in (0, 2)):
                mr2_fail.append(
                    {
                        "deleted": [u, v],
                        "edges": [list(E[u]), list(E[v])],
                        "p_live": p_live,
                        "def_res": def_res,
                        "has_pm": has_pm,
                        "two_odd": two_odd,
                        "comp_sizes": sorted(len(c) for c in comps),
                        "bound_ok": bound_ok,
                    }
                )

    # MR3: deg-2 labeled adjacencies (requires unique intersection labels ⇒ linear)
    mr3_pairs = []
    mr3_fail = []
    linear = is_linear(E)
    deg2_labels = [v for v, d in deg.items() if d == 2]
    for lab in deg2_labels:
        incident = [i for i, e in enumerate(E) if lab in e]
        assert len(incident) == 2
        i, j = incident
        assert j in adj[i]
        lab_chk = edge_label(E[i], E[j])
        if lab_chk != lab:
            # Non-linear: pair may share more than the deg-2 vertex alone
            mr3_fail.append(
                {
                    "label": lab,
                    "pair": [i, j],
                    "edges": [list(E[i]), list(E[j])],
                    "note": "non-unique intersection; MR3 labels require linearity",
                }
            )
            continue
        remain_idx = [k for k in range(m) if k not in (i, j)]
        E_res = [E[k] for k in remain_idx]
        rem_adj = {k: adj[k] & set(remain_idx) for k in remain_idx}
        nu_res = max_matching_size(rem_adj, remain_idx) if remain_idx else 0
        def_res = (m - 2) - 2 * nu_res
        n_live, m_res, p_live, n_iso = live_surplus(E_res, V)
        label_isolated = lab not in {x for e in E_res for x in e}
        row = {
            "label": lab,
            "pair": [i, j],
            "edges": [list(E[i]), list(E[j])],
            "p_live": p_live,
            "n_iso": n_iso,
            "label_isolated": label_isolated,
            "p_live_le_3": p_live <= 3,
            "def_res": def_res,
            "residual_pm": def_res == 0,
        }
        if m % 2 == 0:
            in_some_pm = def_res == 0
            row["in_some_perfect_matching"] = in_some_pm
            if (not label_isolated) or p_live > 3 or def_res != 0:
                mr3_fail.append(row)
        else:
            row["in_some_perfect_matching"] = False
            row["note"] = "m odd ⇒ G has no perfect matching; MR3 consequently scoped to m even"
            if (not label_isolated) or p_live > 3:
                mr3_fail.append(row)
        mr3_pairs.append(row)

    # Factor-critical check when m odd: every single deletion → PM (same as MR1)
    factor_critical = (m % 2 == 1) and (len(mr1_fail) == 0) and m >= 1

    return {
        "name": name,
        "n": n,
        "m": m,
        "p": p,
        "skipped": False,
        "nu": nu,
        "deficiency": deficiency,
        "linear": linear,
        "n_deg2": len(deg2_labels),
        "mr1_applicable": m % 2 == 1,
        "mr1_fail_count": len(mr1_fail),
        "mr1_checked": len(mr1_rows),
        "mr1_ok": (m % 2 == 0) or (len(mr1_fail) == 0),
        "mr1_sample": mr1_rows[:3],
        "factor_critical": factor_critical,
        "mr2_applicable": m % 2 == 0,
        "mr2_checked": mr2_checked,
        "mr2_pm_count": mr2_pm_count,
        "mr2_barrier_count": mr2_barrier_count,
        "mr2_fail_count": len(mr2_fail),
        "mr2_ok": (m % 2 == 1) or (len(mr2_fail) == 0),
        "mr2_barrier_examples": mr2_barrier_examples,
        "mr3_pairs": len(mr3_pairs),
        "mr3_fail_count": len(mr3_fail),
        "mr3_ok": (not linear) or (len(mr3_fail) == 0),
        "mr3_sample": mr3_pairs[:5],
        "mr3_fails": mr3_fail[:5],
        "weak_sidon": is_weak_sidon(A),
        "is_45": is_45(A),
    }


# Non-linear weak-Sidon barrier shape (NOT (4,5), NOT linear): documents that
# the MR2 "two odd components" obstruction is graph-theoretically attainable.
# Project theorems are scoped to linear MidInj / (4,5); named linear seeds show 0 barriers.
NONLINEAR_BARRIER_SHAPE = [39, 41, 43, 47, 53, 65]


def sample_p2_hosts(seed=3, max_n=12, limit=40):
    """Sample linear weak-Sidon hosts with p=n-m=2 (prefer (4,5) when found)."""
    random.seed(seed)
    rows = []
    fails = []
    seen = set()
    for n in range(5, max_n + 1):
        universe = list(range(0, 6 * n + 40))
        trials = 8000 if n <= 8 else 2500
        for _ in range(trials):
            if len(rows) >= limit:
                return rows, fails
            A = tuple(sorted(random.sample(universe, n)))
            if A in seen:
                continue
            if not is_weak_sidon(A):
                continue
            E = ap_edges(A)
            if len(E) != n - 2 or not E or len(E) > 12:
                continue
            if not is_linear(E):
                continue
            seen.add(A)
            row = audit_p2_host(f"sample_n{n}_m{len(E)}", list(A))
            summary = {
                "A": list(A),
                "n": row["n"],
                "m": row["m"],
                "is_45": is_45(list(A)),
                "linear": True,
                "mr1_ok": row["mr1_ok"],
                "mr2_ok": row["mr2_ok"],
                "mr3_ok": row["mr3_ok"],
                "mr2_barrier_count": row["mr2_barrier_count"],
                "factor_critical": row["factor_critical"],
            }
            rows.append(summary)
            if not (row["mr1_ok"] and row["mr2_ok"] and row["mr3_ok"]):
                fails.append(summary)
    return rows, fails


def ass7_flag_from_ass4_cert():
    """Glance Ass4 cert for A_base d_res=3, p_live=6 vs p=2."""
    path = STORE / "data/certificates/phase14-ass4-residual-matching.json"
    with open(path) as f:
        cert = json.load(f)
    blind = cert["blind_p_counterexample"]
    flag = {
        "source_cert": str(path),
        "name": blind["name"],
        "p": blind["p"],
        "d_res": blind["d_res"],
        "p_live": blind["p_live"],
        "floor_p_over_2": blind["floor_p_over_2"],
        "floor_p_live_over_2": blind["floor_p_live_over_2"],
        "inconsistency_vs_blind_p": blind["d_res"] > blind["floor_p_over_2"],
        "live_bound_holds": blind["p_live_bound_holds"],
        "ass7_flag": (
            "A_base triple size-3 packing: d_res=3, p_live=6, p=2; "
            "blind ⌊p/2⌋=1 fails; live ⌊p_live/2⌋=3 sharp. "
            "Ass7 must correct any Phase XIV A_base ledger that reused p instead of p_live."
        ),
        "centers": blind["centers"],
        "t": blind["t"],
        "u": blind["u"],
        "m_res": blind["m_res"],
    }
    return flag


def main():
    named = [
        audit_p2_host("A_base", A_BASE),
        audit_p2_host("O", O),
        audit_p2_host("Pasch", PASCH),
        audit_p2_host("SMALL", SMALL),
    ]
    samples, sample_fails = sample_p2_hosts()
    ass7 = ass7_flag_from_ass4_cert()

    # Document non-linear barrier shape separately (not a (4,5)/linear theorem witness)
    nl_E = ap_edges(NONLINEAR_BARRIER_SHAPE)
    nl_linear = is_linear(nl_E)
    nl_row = {
        "A": NONLINEAR_BARRIER_SHAPE,
        "n": len(NONLINEAR_BARRIER_SHAPE),
        "m": len(nl_E),
        "p": len(NONLINEAR_BARRIER_SHAPE) - len(nl_E),
        "linear": nl_linear,
        "is_45": is_45(NONLINEAR_BARRIER_SHAPE),
        "note": (
            "Weak Sidon, p=2, m=4; deleting (39,41,43) and (41,47,53) leaves G_res=2K_1, "
            "def=2, p_live=4. Non-linear / not (4,5) — shape only."
        ),
    }
    # Confirm shape
    nl_adj = conflict_adj(nl_E)
    # find a two-odd deletion
    nl_barrier = None
    for u, v in combinations(range(len(nl_E)), 2):
        rem = [k for k in range(len(nl_E)) if k not in (u, v)]
        rem_adj = {k: nl_adj[k] & set(rem) for k in rem}
        comps = components(rem_adj, rem)
        odd = [c for c in comps if len(c) % 2 == 1]
        if len(comps) == 2 and len(odd) == 2:
            nu = max_matching_size(rem_adj, rem)
            nl_barrier = {
                "deleted_edges": [list(nl_E[u]), list(nl_E[v])],
                "comp_sizes": sorted(len(c) for c in comps),
                "def_res": (len(nl_E) - 2) - 2 * nu,
            }
            break
    nl_row["barrier"] = nl_barrier

    p2_named = [r for r in named if not r.get("skipped")]
    all_named_ok = all(
        r["mr1_ok"] and r["mr2_ok"] and r["mr3_ok"] and r.get("linear", True)
        for r in p2_named
    )
    assert p2_named, "no p=2 named hosts"
    assert nl_barrier is not None and nl_barrier["def_res"] == 2
    assert nl_linear is False
    claims = {
        "MR1_single_deletion_pm": {
            "claim": "p=2, m odd ⇒ deleting any single conflict leaves a graph with a perfect matching",
            "status": "ESTABLISHED",
            "note": (
                "After deleting one hyperedge: p_live = 3 − n_iso ≤ 3 ⇒ def ≤ ⌊p_live/2⌋ ≤ 1; "
                "m_res = m−1 even ⇒ def even ⇒ def = 0. Equivalently G is factor-critical."
            ),
        },
        "MR2_two_deletion_barrier": {
            "claim": (
                "p=2, m even ⇒ deleting any two conflicts leaves a PM unless "
                "G_res consists of exactly two odd-order connected components"
            ),
            "status": "ESTABLISHED",
            "note": (
                "p_live = 4 − n_iso ≤ 4 ⇒ def ≤ 2; m_res even ⇒ def ∈ {0,2}. "
                "If def=2, every TB witness U satisfies ⌊(p_live−|U|)/2⌋ ≥ 2 ⇒ p_live=4, U=∅; "
                "then odd(G_res)=2 and 2c ≤ 4 ⇒ c=2, both odd. Converse: two odd comps ⇒ def≥2 ⇒ def=2."
            ),
        },
        "MR3_deg2_labeled_extendable": {
            "claim": (
                "If two deleted conflicts share an original deg-2 vertex, then p_live≤3 and "
                "(when m even) residual has a PM; consequently every deg-2-labeled G-adjacency "
                "lies in some perfect matching of G (m even)"
            ),
            "status": "ESTABLISHED",
            "note": (
                "Shared deg-2 label becomes isolated ⇒ n_iso≥1 ⇒ p_live≤3 ⇒ def≤1; "
                "m_res even ⇒ def=0. Extend residual PM by the G-edge. Scoped to m even "
                "(when m odd, G itself has no PM by MD.6)."
            ),
        },
        "MR_factor_critical": {
            "claim": "p=2 and m odd ⇒ G=L(H) is factor-critical (connected odd order, every G−v has PM)",
            "status": "ESTABLISHED",
            "note": "MR1 + MD.7 (p=2 ⇒ G connected when m≥1)",
        },
        "MR_tutte_barrier_class": {
            "claim": "Only Tutte barrier for two-deletion deficiency under p=2,m even is U=∅ with two odd comps",
            "status": "ESTABLISHED",
            "note": "From Ass3 floor identity forcing U=∅ when def=2 and p_live≤4",
        },
        "MR2_barrier_attained_linear": {
            "claim": "Two-odd-component obstruction attained on some linear MidInj / (4,5) host",
            "status": "INCOMPLETE",
            "note": (
                "A_base/Pasch: 0 barriers among all two-deletions. Non-linear weak-Sidon shape "
                "exists (cert.nonlinear_barrier_shape) but is outside (4,5)/linear scope. "
                "Not required for MR2 implication."
            ),
        },
        "Ass7_A_base_flag": {
            "claim": "Ass4 cert already records A_base d_res=3 > ⌊p/2⌋ with p_live=6",
            "status": "FLAGGED_FOR_ASS7",
            "note": (
                ass7["ass7_flag"]
                + " Ass7 session audit already resolved: t=3 packing, p_live=6 correct; "
                "theorems unchanged (see internal/phase15-abase-residual-correction.md)."
            ),
        },
        "OL_46_47": {
            "claim": "Full deg-1 ban / multi-pair gaps",
            "status": "INCOMPLETE (preserved)",
        },
    }

    cert = {
        "assignment": "Phase XV Ass5",
        "OL_46_47": "INCOMPLETE (preserved)",
        "statements_source": str(STORE / "internal/phase15-mr-statements.md"),
        "claims": claims,
        "named_hosts": [
            {
                k: r[k]
                for k in (
                    "name",
                    "n",
                    "m",
                    "p",
                    "skipped",
                    "nu",
                    "deficiency",
                    "linear",
                    "n_deg2",
                    "mr1_ok",
                    "mr1_applicable",
                    "mr1_checked",
                    "mr1_fail_count",
                    "factor_critical",
                    "mr2_ok",
                    "mr2_applicable",
                    "mr2_checked",
                    "mr2_pm_count",
                    "mr2_barrier_count",
                    "mr2_fail_count",
                    "mr3_ok",
                    "mr3_pairs",
                    "mr3_fail_count",
                    "mr2_barrier_examples",
                    "mr3_sample",
                )
                if k in r
            }
            for r in named
        ],
        "named_all_ok": all_named_ok,
        "nonlinear_barrier_shape": nl_row,
        "samples": {
            "count": len(samples),
            "fail_count": len(sample_fails),
            "even_m": sum(1 for s in samples if s["m"] % 2 == 0),
            "odd_m": sum(1 for s in samples if s["m"] % 2 == 1),
            "with_barriers": sum(1 for s in samples if s["mr2_barrier_count"] > 0),
            "fails": sample_fails[:10],
        },
        "ass7_flag": ass7,
        "exact_arith": {
            "MR1": "p_live = 3 - n_iso ≤ 3; def ≤ ⌊p_live/2⌋ ≤ 1; m_res even ⇒ def = 0",
            "MR2": "p_live = 4 - n_iso ≤ 4; def ∈ {0,2}; def=2 ⇒ U=∅, odd=2, c=2",
            "MR3": "deg-2 label isolated ⇒ n_iso ≥ 1 ⇒ p_live ≤ 3 ⇒ residual PM when m even",
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    with open(CERT, "w") as f:
        json.dump(cert, f, indent=2, sort_keys=True)
        f.write("\n")

    print(json.dumps(
        {
            "cert": str(CERT),
            "named_all_ok": all_named_ok,
            "named": [
                {
                    "name": r["name"],
                    "m": r["m"],
                    "mr1_ok": r["mr1_ok"],
                    "mr2_ok": r["mr2_ok"],
                    "mr3_ok": r["mr3_ok"],
                    "barriers": r["mr2_barrier_count"],
                    "factor_critical": r["factor_critical"],
                }
                for r in named
            ],
            "samples": cert["samples"]["count"],
            "sample_fails": cert["samples"]["fail_count"],
            "ass7_d_res": ass7["d_res"],
            "ass7_p_live": ass7["p_live"],
        },
        indent=2,
    ))

    assert all_named_ok, "named host MR failure"
    assert len(sample_fails) == 0, f"sample failures: {sample_fails[:3]}"
    assert ass7["d_res"] == 3 and ass7["p_live"] == 6 and ass7["p"] == 2


if __name__ == "__main__":
    main()
