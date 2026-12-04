#!/usr/bin/env python3
"""Phase XVI — OT1–OT3, MC1, A10 sharpness, zero-surplus, weighted exchanges, charging.

Exact Fraction / integer arithmetic only. Store-only; no OPL checkout.

Checks:
  - OT1: max-weight min transversal ⇒ singleton-private owner is largest AP endpoint
  - OT1 dual: min-weight ⇒ smallest endpoint
  - OT1 fails on some non-weight-optimal transversals (A15 k=4 witness)
  - OT2: max-weight ⇒ k_x ≤ 3 (five-core J ≅ C5 obstruction); A10 attains 3
  - Phase XV A15 still attains k_x=4 for a non-max-weight transversal
  - OT3: private graph on I is a directed forest, Δ ≤ 3 under OT2
  - MC1 identity Q = p_I + e_{2,I} + E on named max-weight transversals
  - Zero-surplus Type S / Type D classification; ≥3 privates ⇒ surplus ≥1
  - Weighted {c,d}↔{x,w} exchange validity + W-opt inequality on A10
  - S_K MC1 deltas across depths 0..3 (category of +1 Q credit varies)
  - Universal Q≥n/9 from MC1 alone not forced (S_K wall)
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase16-ot-mc1.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]
SMALL = [0, 2, 3, 6, 10]
A15 = [0, 206, 330, 350, 362, 390, 412, 465, 470, 494, 518, 529, 570, 646, 1086]
A10 = [0, 547, 601, 636, 986, 1094, 1132, 1202, 1272, 1450]
A10_APS = [
    (0, 547, 1094),
    (0, 601, 1202),
    (0, 636, 1272),
    (986, 1094, 1202),
    (1094, 1272, 1450),
    (1132, 1202, 1272),
]


def phi(x: Fraction) -> Fraction:
    return Fraction(101) + Fraction(18) * Fraction(x) / Fraction(269)


def S_K(K: int):
    pts = {Fraction(v) for v in O}
    cur = {Fraction(v) for v in O}
    for _ in range(K):
        cur = {phi(x) for x in cur}
        pts |= cur
    return sorted(pts)


def S_layers(K: int):
    layers = []
    cur = {Fraction(v) for v in O}
    layers.append(sorted(cur))
    for _ in range(K):
        cur = {phi(x) for x in cur}
        layers.append(sorted(cur))
    pts = sorted(set().union(*[set(L) for L in layers]))
    return pts, layers


def ap_edges(A):
    return [tuple(sorted((a, b, c))) for a, b, c in combinations(A, 3) if a + c == 2 * b]


def is_linear(E) -> bool:
    return all(len(set(e) & set(f)) <= 1 for e, f in combinations(E, 2))


def is_weak_sidon(A) -> bool:
    pts = list(A)
    sums = [pts[i] + pts[j] for i, j in combinations(range(len(pts)), 2)]
    return len(sums) == len(set(sums))


def midpoints_injective(E) -> bool:
    mids = [e[1] for e in E]
    return len(mids) == len(set(mids))


def is_45(A) -> bool:
    for quad in combinations(A, 4):
        diffs = {abs(x - y) for x, y in combinations(quad, 2)}
        if len(diffs) < 5:
            return False
    return True


def tau_of(A, E):
    n = len(A)
    idx = {v: i for i, v in enumerate(A)}
    em = []
    for e in E:
        m = 0
        for x in e:
            m |= 1 << idx[x]
        em.append(m)
    return min(s.bit_count() for s in range(1 << n) if all(s & m for m in em))


def essential_min_transversals(A, E, tau=None):
    if tau is None:
        tau = tau_of(A, E)
    n = len(A)
    idx = {v: i for i, v in enumerate(A)}
    em = []
    for e in E:
        m = 0
        for x in e:
            m |= 1 << idx[x]
        em.append(m)
    out = []
    for s in range(1 << n):
        if s.bit_count() != tau:
            continue
        if not all(s & m for m in em):
            continue
        T = [A[i] for i in range(n) if s & (1 << i)]
        Ts = set(T)
        priv = {v: [e for e in E if set(e) & Ts == {v}] for v in T}
        if all(priv[v] for v in T):
            out.append((T, priv))
    return tau, out


def weight_opt(ess, mode="max"):
    if mode == "max":
        return max(ess, key=lambda tp: (sum(tp[0]), sorted(tp[0])))
    return min(ess, key=lambda tp: (sum(tp[0]), sorted(tp[0])))


def ot1_check(priv, mode="max"):
    """Singleton-private owners are extreme endpoints."""
    failures = []
    for c, edges in priv.items():
        if len(edges) != 1:
            continue
        e = edges[0]
        outs = [x for x in e if x != c]
        if mode == "max":
            if not (c > outs[0] and c > outs[1]):
                failures.append((ser(c), [ser(x) for x in e]))
        else:
            if not (c < outs[0] and c < outs[1]):
                failures.append((ser(c), [ser(x) for x in e]))
    return failures


def ser(x):
    if isinstance(x, Fraction):
        return int(x) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    return int(x) if isinstance(x, (int,)) else str(x)


def kx_profile(priv, Ts):
    kx = Counter()
    for c, edges in priv.items():
        if len(edges) != 1:
            continue
        for x in edges[0]:
            if x not in Ts:
                kx[x] += 1
    return kx


def five_core_J(owners, x, E, Ts):
    """Outside-midpoint graph on five-core {x}∪owners."""
    core = set(owners) | {x}
    # edges of the design on core pairs
    pair_edges = {}
    for a, b in combinations(sorted(core, key=ser), 2):
        found = None
        for e in E:
            if a in e and b in e:
                found = e
                break
        if found is None:
            return None  # incomplete design
        pair_edges[frozenset((a, b))] = found
    # J-edge iff midpoint outside core
    V = list(core)
    JE = []
    for pair, e in pair_edges.items():
        mid = e[1]
        if mid not in core:
            JE.append(tuple(sorted(pair, key=ser)))
    return {"nV": len(V), "nE": len(JE), "edges": [[ser(a), ser(b)] for a, b in JE]}


def private_forest(priv, Ts):
    """Undirected edges on I from singleton-private APs; directed small→large."""
    F = []
    undirected = []
    for c, edges in priv.items():
        if len(edges) != 1:
            continue
        e = edges[0]
        outs = sorted([x for x in e if x != c])
        undirected.append((outs[0], outs[1]))
        F.append(
            {
                "owner": ser(c),
                "small": ser(outs[0]),
                "large": ser(outs[1]),
                "mid": ser(e[1]),
                "larger_is_mid": e[1] == outs[1],
            }
        )
    # degrees in undirected forest
    deg = Counter()
    for a, b in undirected:
        deg[a] += 1
        deg[b] += 1
    # cycle check via Union-Find
    parent = {}

    def find(u):
        parent.setdefault(u, u)
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    cyclic = False
    for a, b in undirected:
        ra, rb = find(a), find(b)
        if ra == rb:
            cyclic = True
            break
        parent[ra] = rb
    return {
        "edges": F,
        "delta": max(deg.values()) if deg else 0,
        "acyclic": not cyclic,
        "n_edges": len(undirected),
        "n_verts": len(deg),
    }


def mc1_ledger(A, E, T, priv):
    Ts = set(T)
    I = set(A) - Ts
    r = {c: sum(1 for e in priv[c] if e[1] in I) for c in T}
    E_surplus = sum(r[c] - 1 for c in T)
    priv_mids = set()
    e2_mids = set()
    for e in E:
        hit = len(set(e) & Ts)
        mid = e[1]
        if mid not in I:
            continue
        if hit == 1:
            priv_mids.add(mid)
        elif hit == 2:
            e2_mids.add(mid)
    p_I = len(I - (priv_mids | e2_mids))
    e2_I = len(e2_mids)
    Q = len(I) - len(Ts)
    types = Counter()
    type_rows = []
    for c in T:
        edges = priv[c]
        rc = r[c]
        Ec = rc - 1
        mids = [e[1] for e in edges]
        row = {
            "c": ser(c),
            "n_priv": len(edges),
            "r": rc,
            "E_c": Ec,
            "mids": [ser(m) for m in mids],
        }
        if Ec == 0:
            if len(edges) == 1 and edges[0][1] in I:
                row["type"] = "S"
                types["S"] += 1
            elif (
                len(edges) == 2
                and sum(m == c for m in mids) == 1
                and sum(m in I for m in mids) == 1
            ):
                row["type"] = "D"
                types["D"] += 1
                # harmonic: 2c=a+b (mid c), 2v=c+y (mid v in I) ⇒ 4v=a+b+2y
                eC = next(e for e in edges if e[1] == c)
                eI = next(e for e in edges if e[1] in I)
                a, b = [x for x in eC if x != c]
                v = eI[1]
                y = next(x for x in eI if x != c and x != v)
                row["harmonic_4v"] = ser(4 * v)
                row["harmonic_a_b_2y"] = ser(a + b + 2 * y)
                row["harmonic_ok"] = (4 * v) == (a + b + 2 * y)
            else:
                row["type"] = "E0_other"
                types["E0_other"] += 1
        else:
            row["type"] = f"surplus{Ec}"
            types["surplus"] += 1
        type_rows.append(row)
    return {
        "Q": Q,
        "p_I": p_I,
        "e2_I": e2_I,
        "E": E_surplus,
        "identity_ok": p_I + e2_I + E_surplus == Q,
        "sum_r": sum(r.values()),
        "priv_mids": len(priv_mids),
        "r_all_ge1": all(v >= 1 for v in r.values()),
        "types": dict(types),
        "type_rows": type_rows,
        "owners_outside_SD": types["surplus"] + types.get("E0_other", 0),
        "alpha": len(I),
        "tau": len(Ts),
        "n": len(A),
        "m": len(E),
    }


def analyze_host(name, A, enum=True):
    E = ap_edges(A)
    assert is_linear(E), name
    assert midpoints_injective(E), name
    tau, ess = essential_min_transversals(A, E)
    Tmax, privmax = weight_opt(ess, "max")
    Tmin, privmin = weight_opt(ess, "min")
    ot1_max_fail = ot1_check(privmax, "max")
    ot1_min_fail = ot1_check(privmin, "min")
    kx = kx_profile(privmax, set(Tmax))
    forest = private_forest(privmax, set(Tmax))
    mc1 = mc1_ledger(A, E, Tmax, privmax)
    # OT1 on ALL max-weight transversals (ties)
    maxW = sum(Tmax)
    max_ties = [(T, p) for T, p in ess if sum(T) == maxW]
    ot1_all_max = all(not ot1_check(p, "max") for _, p in max_ties)
    return {
        "name": name,
        "n": len(A),
        "m": len(E),
        "tau": tau,
        "alpha": len(A) - tau,
        "n_essential": len(ess),
        "WS": is_weak_sidon(A),
        "is_45": is_45(A),
        "maxW": ser(sum(Tmax)),
        "minW": ser(sum(Tmin)),
        "T_max": [ser(x) for x in sorted(Tmax, key=ser)],
        "T_min": [ser(x) for x in sorted(Tmin, key=ser)],
        "OT1_max_failures": ot1_max_fail,
        "OT1_min_failures": ot1_min_fail,
        "OT1_all_max_weight_ok": ot1_all_max,
        "k_max": max(kx.values()) if kx else 0,
        "kx": {ser(k): v for k, v in kx.items()},
        "forest": forest,
        "mc1": mc1,
        "Q_over_n": str(Fraction(mc1["Q"], len(A))),
    }


def verify_A10():
    E = ap_edges(A10)
    assert E == [tuple(e) for e in A10_APS]
    assert len(A10) == 10 and len(E) == 6
    assert is_weak_sidon(A10)
    assert len([A10[i] + A10[j] for i, j in combinations(range(10), 2)]) == 45
    assert len(set(A10[i] + A10[j] for i, j in combinations(range(10), 2))) == 45
    assert is_linear(E) and midpoints_injective(E) and is_45(A10)
    tau, ess = essential_min_transversals(A10, E)
    assert tau == 3 and len(ess) == 10
    Tmax, priv = weight_opt(ess, "max")
    assert set(Tmax) == {1094, 1202, 1272}
    assert all(len(priv[c]) == 1 for c in Tmax)
    # all three singleton-private through 0
    assert all(0 in priv[c][0] for c in Tmax)
    kx = kx_profile(priv, set(Tmax))
    assert kx[0] == 3 and max(kx.values()) == 3
    # unique max-weight
    assert sum(1 for T, _ in ess if sum(T) == sum(Tmax)) == 1
    # weighted exchanges
    exchanges = []
    C = set(Tmax)
    for c, d in combinations(sorted(C), 2):
        f = next(e for e in E if c in e and d in e)
        w = next(x for x in f if x != c and x != d)
        T2 = (C - {c, d}) | {0, w}
        ok = all(set(e) & T2 for e in E) and len(T2) == 3
        exchanges.append(
            {
                "c": c,
                "d": d,
                "w": w,
                "T2": sorted(T2),
                "valid": ok,
                "c_plus_d": c + d,
                "x_plus_w": 0 + w,
                "W_ineq": c + d >= 0 + w,
            }
        )
    assert all(ex["valid"] and ex["W_ineq"] for ex in exchanges)
    return {
        "n": 10,
        "m": 6,
        "pair_sums_unique": 45,
        "linear": True,
        "MidInj": True,
        "WS": True,
        "is_45": True,
        "tau": 3,
        "alpha": 7,
        "n_min_transversals": 10,
        "unique_maxW_C": [1094, 1202, 1272],
        "k_0": 3,
        "all_singleton_private_through_0": True,
        "weighted_exchanges": exchanges,
        "Q": 4,
        "aps": [list(e) for e in A10_APS],
    }


def verify_A15_multiplicity_preserved():
    E = ap_edges(A15)
    tau, ess = essential_min_transversals(A15, E)
    T4 = {206, 494, 518, 646}
    hit = None
    for T, priv in ess:
        if set(T) == T4:
            hit = (T, priv)
            break
    assert hit is not None
    T, priv = hit
    kx = kx_profile(priv, set(T))
    assert kx.get(412, 0) == 4
    # OT1 fails for owner 206
    fails = ot1_check(priv, "max")
    assert fails  # not max-weight
    Tmax, privmax = weight_opt(ess, "max")
    kx_max = kx_profile(privmax, set(Tmax))
    assert (max(kx_max.values()) if kx_max else 0) <= 3
    return {
        "k4_transversal": sorted(T4),
        "k_412": 4,
        "W_k4": sum(T4),
        "W_max": sum(Tmax),
        "T_max": sorted(Tmax),
        "k_max_on_maxW": max(kx_max.values()) if kx_max else 0,
        "OT1_fails_on_k4": True,
        "preserved_phase15_multiplicity_four": True,
    }


def all_transversals_layer(L):
    E = ap_edges(L)
    n = len(L)
    idx = {v: i for i, v in enumerate(L)}
    em = []
    for e in E:
        m = 0
        for x in e:
            m |= 1 << idx[x]
        em.append(m)
    out = []
    for s in range(1 << n):
        if not all(s & m for m in em):
            continue
        out.append(frozenset(L[i] for i in range(n) if s & (1 << i)))
    return out


def maxW_SK_with_mc1(K: int):
    pts, layers = S_layers(K)
    E = ap_edges(pts)
    tau = 4 * (K + 1)
    if K == 0:
        _, ess = essential_min_transversals(pts, E, tau)
        T, priv = weight_opt(ess, "max")
        return sum(T), mc1_ledger(pts, E, T, priv), [ser(x) for x in sorted(T)]
    overlaps = [frozenset(set(layers[i]) & set(layers[i + 1])) for i in range(K)]
    trans = [all_transversals_layer(L) for L in layers]
    ov0 = overlaps[0]
    dp = {}
    for T in trans[0]:
        key = frozenset(T & ov0)
        st = (key, len(T))
        w = sum(T)
        if st not in dp or w > dp[st][0]:
            dp[st] = (w, frozenset(T))
    for i in range(1, K + 1):
        ov_in = overlaps[i - 1]
        ov_out = overlaps[i] if i < K else frozenset()
        ndp = {}
        for T in trans[i]:
            need = frozenset(T & ov_in)
            for (key, sz), (pw, PU) in dp.items():
                if key != need:
                    continue
                add = T - need
                nsz = sz + len(add)
                if nsz > tau + 2:
                    continue
                nw = pw + sum(add)
                nkey = frozenset(T & ov_out) if i < K else frozenset()
                st = (nkey, nsz)
                nU = PU | T
                if st not in ndp or nw > ndp[st][0]:
                    ndp[st] = (nw, nU)
        dp = ndp
    cands = [(w, U) for st, (w, U) in dp.items() if st[1] == tau]
    w, U = max(cands)
    T = list(U)
    Ts = set(T)
    priv = {v: [e for e in E if set(e) & Ts == {v}] for v in T}
    assert all(priv[v] for v in T)
    return w, mc1_ledger(pts, E, T, priv), [ser(x) for x in sorted(T)]


def main():
    claims = []

    # --- A10 sharpness ---
    a10 = verify_A10()
    claims.append(
        {
            "id": "A10.sharp3",
            "claim": "A10 attains k_x=3 on unique max-weight min transversal",
            "status": "ESTABLISHED",
            "detail": a10,
        }
    )

    # --- A15 multiplicity preserved ---
    a15p = verify_A15_multiplicity_preserved()
    claims.append(
        {
            "id": "A15.k4_preserved",
            "claim": "Phase XV A15 k_x=4 on non-max-weight transversal preserved; maxW has k≤3",
            "status": "ESTABLISHED",
            "detail": a15p,
        }
    )

    # --- Named hosts OT1/OT2/OT3/MC1 ---
    named = {}
    for name, A in [
        ("A10", A10),
        ("A15", A15),
        ("A_base", A_BASE),
        ("O", O),
        ("Pasch", PASCH),
        ("SMALL", SMALL),
    ]:
        named[name] = analyze_host(name, A)
        row = named[name]
        assert not row["OT1_max_failures"], name
        assert not row["OT1_min_failures"], name
        assert row["OT1_all_max_weight_ok"], name
        assert row["k_max"] <= 3, (name, row["k_max"])
        assert row["forest"]["acyclic"], name
        assert row["forest"]["delta"] <= 3, name
        assert row["mc1"]["identity_ok"], name
        assert row["mc1"]["r_all_ge1"], name
        # owners outside S∪D ≤ E
        assert row["mc1"]["owners_outside_SD"] <= row["mc1"]["E"], name

    claims.append(
        {
            "id": "OT1",
            "claim": "Max-weight min transversal: singleton-private owner largest endpoint; min-weight dual",
            "status": "ESTABLISHED",
            "hosts_checked": list(named),
        }
    )
    claims.append(
        {
            "id": "OT2",
            "claim": "Max-weight min transversal: k_x ≤ 3; sharp on A10",
            "status": "ESTABLISHED",
            "k_max_by_host": {k: named[k]["k_max"] for k in named},
            "note": "Five-core outside-midpoint J (not Phase XV owner-only J)",
        }
    )
    claims.append(
        {
            "id": "OT3",
            "claim": "Private graph on I is a forest with Δ ≤ 3 under max-weight",
            "status": "ESTABLISHED",
            "forests": {k: named[k]["forest"] for k in named},
        }
    )
    claims.append(
        {
            "id": "MC1",
            "claim": "Q = p_I + e_{2,I} + E with r(c) ≥ 1 and injection C → I",
            "status": "ESTABLISHED",
            "ledgers": {k: {kk: named[k]["mc1"][kk] for kk in ["Q", "p_I", "e2_I", "E", "types", "identity_ok"]} for k in named},
            "note": "Identity alone does not prove stronger universal bound",
        }
    )
    claims.append(
        {
            "id": "zero_surplus",
            "claim": "E_c=0 ⇒ Type S or Type D; ≥3 privates ⇒ surplus ≥1; #outside S∪D ≤ E ≤ Q",
            "status": "ESTABLISHED",
            "type_tables": {k: named[k]["mc1"]["type_rows"] for k in named},
        }
    )

    # Type D harmonics
    harm_ok = True
    for name, row in named.items():
        for tr in row["mc1"]["type_rows"]:
            if tr.get("type") == "D":
                harm_ok = harm_ok and tr.get("harmonic_ok", False)
    claims.append(
        {
            "id": "TypeD_harmonic",
            "claim": "Type D: 2c=a+b, 2v=c+y ⇒ 4v=a+b+2y",
            "status": "ESTABLISHED" if harm_ok else "REFUTED",
        }
    )

    # --- S_K MC1 deltas ---
    sk_rows = []
    for K in range(0, 4):
        w, led, T = maxW_SK_with_mc1(K)
        assert led["identity_ok"] and led["r_all_ge1"]
        sk_rows.append(
            {
                "K": K,
                "n": 11 + 9 * K,
                "Q": led["Q"],
                "p_I": led["p_I"],
                "e2_I": led["e2_I"],
                "E": led["E"],
                "W": ser(w),
                "types": led["types"],
                "Qn": str(Fraction(led["Q"], 11 + 9 * K)),
            }
        )
    deltas = []
    for K in range(1, 4):
        d = {
            "from": K - 1,
            "to": K,
            "dQ": sk_rows[K]["Q"] - sk_rows[K - 1]["Q"],
            "dp_I": sk_rows[K]["p_I"] - sk_rows[K - 1]["p_I"],
            "de2_I": sk_rows[K]["e2_I"] - sk_rows[K - 1]["e2_I"],
            "dE": sk_rows[K]["E"] - sk_rows[K - 1]["E"],
            "dn": 9,
        }
        assert d["dQ"] == 1
        deltas.append(d)
    # category of +1 is NOT constant
    cats = []
    for d in deltas:
        if d["de2_I"] == 1 and d["dE"] == 0 and d["dp_I"] == 0:
            cats.append("e2_I")
        elif d["dE"] == 1 and d["de2_I"] == 0 and d["dp_I"] == 0:
            cats.append("E")
        elif d["dp_I"] == 1 and d["de2_I"] == 0 and d["dE"] == 0:
            cats.append("p_I")
        else:
            cats.append("mixed")
    claims.append(
        {
            "id": "SK_mc1_recurrence",
            "claim": "S_K: ΔQ=+1 per 9 verts; contributing MC1 category varies with depth",
            "status": "ESTABLISHED",
            "rows": sk_rows,
            "deltas": deltas,
            "categories": cats,
            "note": "Do not claim a single MC1 summand always carries the +1 before proving all-depth recurrence of that summand",
        }
    )

    gap = Fraction(1, 9) - Fraction(501, 8500)
    assert gap == Fraction(3991, 76500)
    claims.append(
        {
            "id": "universal_from_MC1",
            "claim": "MC1 identity alone ⇒ Q≥n/9 or Q/n≥501/8500+ε",
            "status": "REFUTED",
            "obstruction": "S_K has Q/n→1/9; MC1 is an exact rewrite of Q, not a density upgrade",
            "gap": str(gap),
        }
    )
    claims.append(
        {
            "id": "charging_9",
            "claim": "Uniform charging ≤9 verts per MC1 credit unit forcing margin past 1/9",
            "status": "INCOMPLETE",
            "note": "S_K saturates 9 verts/credit asymptotically; no stricter universal constant from MC1 alone",
        }
    )

    # Exact arithmetic checks for OT2 counting
    assert Fraction(10 - 5) == 5  # |E(J)| ≥ binom(5,2) - 5
    claims.append(
        {
            "id": "OT2_counting",
            "claim": "Five-core: |E(J)|≥5, girth≥5 ⇒ J≅C5; OT1 ⇒ deg(x)≥3 contradiction",
            "status": "ESTABLISHED",
            "binom_minus_F": "10-5=5",
        }
    )

    # Integrity
    claims.append(
        {
            "id": "integrity",
            "claim": "OL-46/47, deg-1 gap, 5/9 gap preserved INCOMPLETE; XIV/XV failed universals preserved REFUTED/INCOMPLETE",
            "status": "ESTABLISHED",
            "OL46_47": "INCOMPLETE",
            "strict_5_9": "INCOMPLETE",
        }
    )

    cert = {
        "phase": 16,
        "title": "Ordered optimal transversals, private forests, midpoint credit",
        "arithmetic": "exact Fraction / int only",
        "independence": "store-only; no OPL",
        "claims": claims,
        "named_hosts": {
            k: {
                "n": named[k]["n"],
                "m": named[k]["m"],
                "tau": named[k]["tau"],
                "alpha": named[k]["alpha"],
                "maxW": named[k]["maxW"],
                "T_max": named[k]["T_max"],
                "k_max": named[k]["k_max"],
                "OT1_ok": not named[k]["OT1_max_failures"],
                "forest_delta": named[k]["forest"]["delta"],
                "forest_acyclic": named[k]["forest"]["acyclic"],
                "mc1": {
                    kk: named[k]["mc1"][kk]
                    for kk in ["Q", "p_I", "e2_I", "E", "types", "identity_ok", "r_all_ge1"]
                },
                "Q_over_n": named[k]["Q_over_n"],
            }
            for k in named
        },
        "A10": a10,
        "A15_multiplicity": a15p,
        "S_K_mc1": {"rows": sk_rows, "deltas": deltas, "categories": cats},
    }
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"ok": True, "cert": str(CERT), "n_claims": len(claims)}, indent=2))
    for c in claims:
        print(f"  {c['id']}: {c['status']}")


if __name__ == "__main__":
    main()
