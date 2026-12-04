#!/usr/bin/env python3
"""Phase XV Ass6 — full-star packing / p_live = p+2t+3u−z.

Exact integer / Fraction arithmetic only. No OPL / Erdos-757-Research checkout.

Checks:
  - Edge-disjoint full deg-3/4 stars isolate their centers
  - Extra-isolate count z := n_iso − (t+u) ≥ 0
  - Identity p_live = p + 2t + 3u − z (= p + 3t + 4u − n_iso)
  - Ass3 live bound d_res ≤ ⌊p_live/2⌋ ⇒ Q ≥ ⌈(p+u+z)/2⌉
  - Equality when d_res = ⌊p_live/2⌋
  - p=2 Tutte barrier classification at p_live ≤ 5 (MidInj arithmetic)
  - Named hosts A_base / O / Pasch / SMALL; no universal Q-density claim
"""
from __future__ import annotations

import json
from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase15-ass6-full-star-packing.json"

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


def stars(E, A):
    st = {v: [] for v in A}
    for i, e in enumerate(E):
        for v in e:
            st[v].append(i)
    return st


def alpha_tau(A, E):
    n = len(A)
    idx = {v: i for i, v in enumerate(A)}
    edge_masks = []
    for e in E:
        mask = 0
        for v in e:
            mask |= 1 << idx[v]
        edge_masks.append(mask)
    best = 0
    for s in range(1 << n):
        if all((s & em) != em for em in edge_masks):
            best = max(best, s.bit_count())
    return best, n - best


def ceil_div_2(x: int) -> int:
    """⌈x/2⌉ for integer x (exact)."""
    return -((-x) // 2)


def residual_tutte_witnesses(A, E, remain, p_live):
    """Return (tb, ledger_fail, odd_bound_fail, unique max witnesses)."""
    mr = len(remain)
    E_loc = [E[i] for i in remain]
    adj_loc = conflict_adj(E_loc)
    tb_best = 0
    ledger_fail = 0
    odd_bound_fail = 0
    witnesses = []
    for r in range(mr + 1):
        for U in combinations(range(mr), r):
            rem_v = [i for i in range(mr) if i not in set(U)]
            rem_E = [E_loc[i] for i in rem_v]
            ecomps, _ = hypergraph_edge_components(rem_E, set(A))
            gcomps = components(adj_loc, rem_v)
            if len(ecomps) != len(gcomps):
                ledger_fail += 1
            for verts, edges in ecomps:
                if len(verts) - len(edges) < 2:
                    ledger_fail += 1
            c = len(gcomps)
            if 2 * c > p_live + r:
                ledger_fail += 1
            odd = sum(1 for g in gcomps if len(g) % 2 == 1)
            val = odd - r
            if val > tb_best:
                tb_best = val
                witnesses = []
            if val == tb_best:
                witnesses.append(
                    {
                        "U_size": r,
                        "odd": odd,
                        "c": c,
                        "even": c - odd,
                        "comp_sizes": sorted(len(g) for g in gcomps),
                        "val": val,
                    }
                )
            if val > p_live // 2:
                odd_bound_fail += 1
    uniq = []
    seen = set()
    for w in witnesses:
        key = (w["U_size"], w["odd"], w["c"], tuple(w["comp_sizes"]))
        if key not in seen:
            seen.add(key)
            uniq.append(w)
    return tb_best, ledger_fail, odd_bound_fail, uniq


def midinj_def_configs(p_live: int):
    """All MidInj-legal (U,c,odd,val) with val = ⌊p_live/2⌋ (attaining the Ass3 floor)."""
    floor = p_live // 2
    out = []
    for U in range(0, p_live + 4):
        max_c = (p_live + U) // 2
        for c in range(0, max_c + 1):
            for odd in range(0, c + 1):
                val = odd - U
                if val == floor:
                    out.append({"U": U, "c": c, "odd": odd, "val": val})
    return out


def enumerate_full_star_packings(A, run_tutte_if_plive_le=5):
    """Enumerate edge-disjoint packings of full deg-3/4 stars (exact stars)."""
    E = ap_edges(A)
    n, m = len(A), len(E)
    p = n - m
    alpha, tau = alpha_tau(A, E)
    Q_opt = p + m - 2 * tau
    adj = conflict_adj(E)
    st = stars(E, A)

    cands = []
    for v, eis in st.items():
        d = len(eis)
        if d in (3, 4):
            cands.append((v, frozenset(eis), 3 if d == 3 else 4))

    rows = []

    def search(used_edges, used_centers, packed, start_idx):
        t = sum(1 for _, _, s in packed if s == 3)
        u = sum(1 for _, _, s in packed if s == 4)
        remain = [i for i in range(m) if i not in used_edges]
        remain_set = set(remain)
        adj_res = {i: adj[i] & remain_set for i in remain}
        nu = max_matching_size(adj_res, remain)
        m_res = len(remain)
        d_res = m_res - 2 * nu
        E_res = [E[i] for i in remain]
        live = set().union(*E_res) if E_res else set()
        n_live = len(live)
        n_iso = n - n_live
        centers = [c for c, _, _ in packed]
        C = set(centers)
        isolates = set(A) - live
        centers_isolated = C.issubset(isolates)
        z = n_iso - (t + u)
        p_live = n_live - m_res
        p_live_from_ass4 = p + 3 * t + 4 * u - n_iso
        p_live_fullstar = p + 2 * t + 3 * u - z
        Q = p + t + 2 * u - d_res
        Q_lb = ceil_div_2(p + u + z)
        # Algebraic identity: p+t+2u − ⌊(p+2t+3u−z)/2⌋ = ⌈(p+u+z)/2⌉
        identity_rhs = ceil_div_2(p + u + z)
        identity_lhs = p + t + 2 * u - ((p + 2 * t + 3 * u - z) // 2)
        assert identity_lhs == identity_rhs

        row = {
            "t": t,
            "u": u,
            "centers": centers,
            "m_res": m_res,
            "nu": nu,
            "d_res": d_res,
            "n_live": n_live,
            "n_iso": n_iso,
            "z": z,
            "p_live": p_live,
            "p_live_ass4": p_live_from_ass4,
            "p_live_fullstar": p_live_fullstar,
            "centers_isolated": centers_isolated,
            "formula_ok": p_live == p_live_fullstar == p_live_from_ass4,
            "z_nonneg": z >= 0,
            "Q": Q,
            "Q_lb": Q_lb,
            "Q_ge_lb": Q >= Q_lb,
            "d_res_le_floor_p_live": d_res <= max(0, p_live) // 2,
            "sharp_p_live": d_res == (max(0, p_live) // 2),
            "Q_equals_lb_when_sharp": (not (d_res == (max(0, p_live) // 2)))
            or (Q == Q_lb),
            "charge": t + 2 * u - d_res,
        }

        # Ass2 grouping identity check
        b = nu
        d = d_res
        assert m == 3 * t + 4 * u + 2 * b + d
        k = t + u + b + d
        assert m - 2 * k == t + 2 * u - d_res

        if p_live <= run_tutte_if_plive_le and m_res <= 14:
            tb, lf, of, wit = residual_tutte_witnesses(A, E, remain, p_live)
            row["tutte_berge_res"] = tb
            row["ledger_fail"] = lf
            row["odd_bound_fail"] = of
            row["tb_equals_d_res"] = tb == d_res
            row["tb_witnesses"] = wit

        rows.append(row)

        for j in range(start_idx, len(cands)):
            v, edges, s = cands[j]
            if edges & used_edges or v in used_centers:
                continue
            search(
                used_edges | edges,
                used_centers | {v},
                packed + [(v, edges, s)],
                j + 1,
            )

    search(set(), set(), [], 0)

    empty = next(r for r in rows if r["t"] == 0 and r["u"] == 0)
    best_Q = max(rows, key=lambda r: (r["Q"], r["z"], r["u"]))
    best_z = max(rows, key=lambda r: (r["z"], r["Q_lb"], r["Q"]))
    best_Qlb = max(rows, key=lambda r: (r["Q_lb"], r["z"], r["Q"]))

    return {
        "n": n,
        "m": m,
        "p": p,
        "alpha": alpha,
        "tau": tau,
        "Q_opt": Q_opt,
        "Delta": max((len(eis) for eis in st.values()), default=0),
        "fullstar_cand_count": len(cands),
        "fullstar_cands": [{"center": v, "deg": s} for v, _, s in cands],
        "num_packings": len(rows),
        "empty": empty,
        "best_Q": best_Q,
        "best_z": best_z,
        "best_Qlb": best_Qlb,
        "max_Q": best_Q["Q"],
        "max_z": best_z["z"],
        "max_Qlb": best_Qlb["Q_lb"],
        "recovers_Q_opt": best_Q["Q"] == Q_opt,
        "all_formula_ok": all(r["formula_ok"] for r in rows),
        "all_centers_isolated": all(r["centers_isolated"] for r in rows),
        "all_z_nonneg": all(r["z_nonneg"] for r in rows),
        "all_Q_ge_lb": all(r["Q_ge_lb"] for r in rows),
        "all_d_res_ok": all(r["d_res_le_floor_p_live"] for r in rows),
        "all_sharp_implies_Qeq": all(r["Q_equals_lb_when_sharp"] for r in rows),
        "ledger_fail_total": sum(r.get("ledger_fail", 0) for r in rows),
        "odd_bound_fail_total": sum(r.get("odd_bound_fail", 0) for r in rows),
        "rows": rows,
    }


def p2_barrier_table():
    """MidInj-arithmetic attaining configs for p_live ≤ 5."""
    table = {}
    for p_live in range(0, 6):
        configs = midinj_def_configs(p_live)
        # For def=2 specifically when floor≥2
        floor = p_live // 2
        table[str(p_live)] = {
            "floor_p_live_over_2": floor,
            "attaining_configs": configs,
            "def2_requires_U_empty_only": floor == 2
            and all(c["U"] == 0 for c in configs if c["val"] == 2)
            if floor >= 2
            else None,
            "note": {
                4: "def=2 ⇒ only U=∅, odd=c=2 (Ass5 MR2 shape)",
                5: "def=2 ⇒ U=∅ odd=c=2 OR U=1 odd=c=3 (MidInj allows nonempty U)",
                3: "def=1 ⇒ U=∅ odd=c=1 OR U=1 odd=c=2",
                2: "def=1 ⇒ U=∅ odd=c=1",
            }.get(p_live, ""),
        }
    return table


def threshold_arith():
    return {
        "five_ninths": str(Fraction(5, 9)),
        "c_9001_17000": str(Fraction(9001, 17000)),
        "Qn_for_5_9": str(Fraction(1, 9)),
        "Qn_for_9001": str(Fraction(501, 8500)),
        "identity": (
            "Q = p+t+2u−d_res ≥ p+t+2u−⌊(p+2t+3u−z)/2⌋ = ⌈(p+u+z)/2⌉ "
            "(exact integer identity)"
        ),
        "no_universal_from_conditional": (
            "Existence of a packing with large u+z is host-dependent; "
            "Ass6 does not claim Q≥n/9 universally"
        ),
    }


def slim_row(r):
    keys = [
        "t",
        "u",
        "centers",
        "z",
        "n_iso",
        "n_live",
        "m_res",
        "d_res",
        "p_live",
        "Q",
        "Q_lb",
        "sharp_p_live",
        "centers_isolated",
        "formula_ok",
        "Q_ge_lb",
        "tutte_berge_res",
        "tb_equals_d_res",
        "tb_witnesses",
        "ledger_fail",
        "odd_bound_fail",
    ]
    return {k: r[k] for k in keys if k in r}


def main():
    named = {}
    for name, A in [("A_base", A_BASE), ("O", O), ("Pasch", PASCH), ("SMALL", SMALL)]:
        info = enumerate_full_star_packings(A)
        named[name] = {
            "n": info["n"],
            "m": info["m"],
            "p": info["p"],
            "alpha": info["alpha"],
            "tau": info["tau"],
            "Q_opt": info["Q_opt"],
            "Delta": info["Delta"],
            "fullstar_cand_count": info["fullstar_cand_count"],
            "fullstar_cands": info["fullstar_cands"],
            "num_packings": info["num_packings"],
            "max_Q": info["max_Q"],
            "max_z": info["max_z"],
            "max_Qlb": info["max_Qlb"],
            "recovers_Q_opt": info["recovers_Q_opt"],
            "all_formula_ok": info["all_formula_ok"],
            "all_centers_isolated": info["all_centers_isolated"],
            "all_z_nonneg": info["all_z_nonneg"],
            "all_Q_ge_lb": info["all_Q_ge_lb"],
            "all_d_res_ok": info["all_d_res_ok"],
            "all_sharp_implies_Qeq": info["all_sharp_implies_Qeq"],
            "ledger_fail_total": info["ledger_fail_total"],
            "odd_bound_fail_total": info["odd_bound_fail_total"],
            "empty": slim_row(info["empty"]),
            "best_Q": slim_row(info["best_Q"]),
            "best_z": slim_row(info["best_z"]),
            "best_Qlb": slim_row(info["best_Qlb"]),
            "rows": [slim_row(r) for r in info["rows"]],
        }
        assert info["all_formula_ok"]
        assert info["all_centers_isolated"]
        assert info["all_z_nonneg"]
        assert info["all_Q_ge_lb"]
        assert info["all_d_res_ok"]
        assert info["all_sharp_implies_Qeq"]
        assert info["ledger_fail_total"] == 0
        assert info["odd_bound_fail_total"] == 0

    # Highlighted witnesses
    ab = named["A_base"]
    fullstar = next(r for r in ab["rows"] if r["t"] == 0 and r["u"] == 1)
    two_star_z1 = next(
        r for r in ab["rows"] if r["t"] == 2 and r["u"] == 0 and r["z"] == 1
    )
    o = named["O"]
    o_maxz = o["best_z"]

    claims = {
        "FS.1_centers_isolate": {
            "claim": "Full deg-3/4 star packing ⇒ every packed center is isolated in H_res",
            "status": "ESTABLISHED",
            "note": "Full star removes all incident edges; named hosts: 0 counterexamples",
        },
        "FS.2_p_live_identity": {
            "claim": "p_live = p + 2t + 3u − z with z = n_iso − (t+u)",
            "status": "ESTABLISHED",
            "note": "Equivalent to Ass4 p+3t+4u−n_iso under center isolation",
        },
        "FS.3_Q_lower_bound": {
            "claim": "d_res ≤ ⌊p_live/2⌋ ⇒ Q ≥ ⌈(p+u+z)/2⌉",
            "status": "ESTABLISHED",
            "note": "Exact integer identity; equality when d_res = ⌊p_live/2⌋",
        },
        "FS.4_maximize_z": {
            "claim": "Larger z shrinks p_live and raises the guaranteed ⌈(p+u+z)/2⌉ floor",
            "status": "ESTABLISHED",
            "note": "Moral: prioritize residual isolates / connectivity over raw (t,u)",
        },
        "FS.5_p2_single_deg4": {
            "claim": "p=2, one full deg-4 star ⇒ Q ≥ ⌈(3+z)/2⌉ ≥ 2",
            "status": "ESTABLISHED",
            "note": "A_base u=1,z=0: Q=2=Q_lb sharp (p_live=5,d_res=2)",
        },
        "FS.6_p2_tutte_plive_le5": {
            "claim": "MidInj Tutte configs at p_live≤5 classified; p_live=4 def=2 ⇒ U=∅ only",
            "status": "ESTABLISHED",
            "note": "p_live=5 def=2 also allows MidInj U=1,odd=c=3 (not seen on named seeds)",
        },
        "FS.7_ap_forbid_U1_triple": {
            "claim": "AP arithmetic forbids MidInj U=1 odd=3 at p_live=5 beyond MidInj",
            "status": "INCOMPLETE",
            "note": "Not attained on named seeds; no general AP exclusion proved",
        },
        "FS.8_multi_star": {
            "claim": "Edge-disjoint multi-star packings obey the same identities",
            "status": "ESTABLISHED",
            "note": "A_base t=2 z=1; O t=1 u=1 z=3 both recover Q_opt",
        },
        "FS.9_quantitative_grouping": {
            "claim": "Conditional: packing with given (u,z) ⇒ Q≥⌈(p+u+z)/2⌉ grouping credit",
            "status": "ESTABLISHED",
            "note": "Justified whenever such a packing exists; host-dependent",
        },
        "FS.10_universal_constant": {
            "claim": "Universal Q≥n/9 / Q/n≥501/8500+δ from Ass6 full-star packing alone",
            "status": "INCOMPLETE",
            "note": "Do not claim universal constant from conditional packing",
        },
        "OL-46/47": {
            "claim": "Full δ≥2 / multi-pair B",
            "status": "INCOMPLETE",
            "note": "Preserved; Ass6 independent of OL-46",
        },
    }

    cert = {
        "phase": "XV",
        "assignment": "Ass6",
        "title": "Full-star packing / p_live = p+2t+3u−z",
        "independence": "store Ass3–Ass5 + Ass7 correction only; exact integers; no OPL",
        "claims": claims,
        "exact_arith": threshold_arith(),
        "p2_barrier_midinj_table": p2_barrier_table(),
        "highlighted": {
            "A_base_full_deg4": fullstar,
            "A_base_two_deg3_z1": two_star_z1,
            "O_max_z": o_maxz,
        },
        "named": named,
        "verdicts": {
            "FS.1": "ESTABLISHED",
            "FS.2": "ESTABLISHED",
            "FS.3": "ESTABLISHED",
            "FS.4": "ESTABLISHED",
            "FS.5": "ESTABLISHED",
            "FS.6": "ESTABLISHED",
            "FS.7": "INCOMPLETE",
            "FS.8": "ESTABLISHED",
            "FS.9": "ESTABLISHED",
            "FS.10": "INCOMPLETE",
            "OL-46/47": "INCOMPLETE",
        },
    }

    CERT.parent.mkdir(parents=True, exist_ok=True)
    with open(CERT, "w") as f:
        json.dump(cert, f, indent=2, sort_keys=True)
        f.write("\n")

    summary = {
        "cert": str(CERT),
        "named": {
            name: {
                "n": named[name]["n"],
                "m": named[name]["m"],
                "p": named[name]["p"],
                "packings": named[name]["num_packings"],
                "max_Q": named[name]["max_Q"],
                "max_z": named[name]["max_z"],
                "Q_opt": named[name]["Q_opt"],
                "recovers": named[name]["recovers_Q_opt"],
                "formula_ok": named[name]["all_formula_ok"],
            }
            for name in named
        },
        "verdicts": cert["verdicts"],
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
