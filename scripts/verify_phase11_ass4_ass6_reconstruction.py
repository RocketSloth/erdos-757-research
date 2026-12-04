#!/usr/bin/env python3
"""Phase XI Ass4/Ass6 — exact arithmetic reconstruction + two-anchor rigidity.

Exact Fraction linear algebra only. No OPL / Erdos-757-Research checkout.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase11-ass4-ass6-reconstruction.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]
SMALL_P3 = [0, 2, 3, 6, 10]


def ap_edges(A):
    out = []
    for a, b, c in combinations(A, 3):
        xs = sorted([a, b, c])
        if xs[0] + xs[2] == 2 * xs[1]:
            out.append((xs[0], xs[1], xs[2]))
    return out


def rank_M(verts, edges) -> int:
    V = list(verts)
    n = len(V)
    idx = {v: i for i, v in enumerate(V)}
    m = len(edges)
    R = [[Fraction(0) for _ in range(n)] for _ in range(m)]
    for ei, (a, mid, c) in enumerate(edges):
        R[ei][idx[a]] += 1
        R[ei][idx[c]] += 1
        R[ei][idx[mid]] -= 2
    r = 0
    for col in range(n):
        piv = next((i for i in range(r, m) if R[i][col] != 0), None)
        if piv is None:
            continue
        R[r], R[piv] = R[piv], R[r]
        pv = R[r][col]
        R[r] = [x / pv for x in R[r]]
        for i in range(m):
            if i != r and R[i][col] != 0:
                fac = R[i][col]
                R[i] = [R[i][j] - fac * R[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def solve_anchors(verts, edges, anchor_vals):
    V = list(verts)
    free = [v for v in V if v not in anchor_vals]
    m = len(edges)
    f = len(free)
    fidx = {v: i for i, v in enumerate(free)}
    R = [[Fraction(0) for _ in range(f + 1)] for _ in range(m)]
    for ei, (a, mid, c) in enumerate(edges):
        for coef, v in ((1, a), (-2, mid), (1, c)):
            if v in anchor_vals:
                R[ei][f] -= coef * Fraction(anchor_vals[v])
            else:
                R[ei][fidx[v]] += coef
    r = 0
    pivots = {}
    for col in range(f):
        piv = next((i for i in range(r, m) if R[i][col] != 0), None)
        if piv is None:
            continue
        R[r], R[piv] = R[piv], R[r]
        pv = R[r][col]
        R[r] = [x / pv for x in R[r]]
        for i in range(m):
            if i != r and R[i][col] != 0:
                fac = R[i][col]
                R[i] = [R[i][j] - fac * R[r][j] for j in range(f + 1)]
        pivots[col] = r
        r += 1
        if r == m:
            break
    for i in range(r, m):
        if R[i][f] != 0:
            raise ValueError("inconsistent system")
    if len(pivots) != f:
        missing = [free[c] for c in range(f) if c not in pivots]
        raise ValueError(f"underdetermined: {missing}")
    sol = {k: Fraction(v) for k, v in anchor_vals.items()}
    for col, prow in pivots.items():
        sol[free[col]] = R[prow][f]
    return sol


def barycentric_basis(verts, edges, anchors):
    out = []
    for ai in anchors:
        aval = {a: Fraction(1 if a == ai else 0) for a in anchors}
        out.append(solve_anchors(verts, edges, aval))
    return out


def path_to_anchors(verts, edges, anchors) -> bool:
    succ = defaultdict(set)
    for a, mid, c in edges:
        succ[mid].add(a)
        succ[mid].add(c)
    A = set(anchors)
    for mid in {m for _, m, _ in edges}:
        seen = {mid}
        q = [mid]
        ok = False
        while q:
            u = q.pop()
            if u in A:
                ok = True
                break
            for w in succ[u]:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
        if not ok:
            return False
    return True


def weak_sidon_vals(vals) -> bool:
    pts = list(vals)
    seen = set()
    for i, j in combinations(range(len(pts)), 2):
        s = pts[i] + pts[j]
        if s in seen:
            return False
        seen.add(s)
    return True


def is_45_vals(vals) -> bool:
    pts = list(vals)
    if len(set(pts)) != len(pts) or not weak_sidon_vals(pts):
        return False
    for B in combinations(pts, 4):
        b = sorted(B)
        diffs = {b[j] - b[i] for i, j in combinations(range(4), 2)}
        if len(diffs) < 5:
            return False
    return True


def linear_H(edges) -> bool:
    pc = Counter()
    for a, mid, c in edges:
        for u, v in combinations([a, mid, c], 2):
            pc[frozenset([u, v])] += 1
    return all(c <= 1 for c in pc.values())


def unintended_aps(verts, edges, x):
    E = {frozenset([a, mid, c]) for a, mid, c in edges}
    extra = []
    for a, b, c in combinations(verts, 3):
        xs = sorted([x[a], x[b], x[c]])
        if xs[0] + xs[2] == 2 * xs[1] and frozenset([a, b, c]) not in E:
            extra.append((a, b, c))
    return extra


def forced_2sums_on_x(verts, x):
    out = []
    for p, q, r, s in combinations(verts, 4):
        for (a, b), (c, d) in (
            ((p, q), (r, s)),
            ((p, r), (q, s)),
            ((p, s), (q, r)),
        ):
            if x[a] + x[b] == x[c] + x[d]:
                out.append(((a, b), (c, d)))
    return out


def in_W_via_MT(verts, edges, form_dict) -> bool:
    """Membership of form in rowspan(M) by solving M^T λ = form over Q."""
    V = list(verts)
    n = len(V)
    idx = {u: i for i, u in enumerate(V)}
    m = len(edges)
    Aug = [[Fraction(0) for _ in range(m + 1)] for _ in range(n)]
    for ei, (a, mid, c) in enumerate(edges):
        Aug[idx[a]][ei] = 1
        Aug[idx[c]][ei] = 1
        Aug[idx[mid]][ei] = -2
    for u, coef in form_dict.items():
        Aug[idx[u]][m] = Fraction(coef)
    r = 0
    for col in range(m):
        piv = next((i for i in range(r, n) if Aug[i][col] != 0), None)
        if piv is None:
            continue
        Aug[r], Aug[piv] = Aug[piv], Aug[r]
        pv = Aug[r][col]
        Aug[r] = [x / pv for x in Aug[r]]
        for i in range(n):
            if i != r and Aug[i][col] != 0:
                fac = Aug[i][col]
                Aug[i] = [Aug[i][j] - fac * Aug[r][j] for j in range(m + 1)]
        r += 1
    for i in range(r, n):
        if Aug[i][m] != 0:
            return False
    return True


def analyze_realized(name, A):
    edges = ap_edges(A)
    mids = [m for _, m, _ in edges]
    assert len(mids) == len(set(mids)), "non-injective midpoints"
    anchors = sorted(set(A) - set(mids))
    p = len(anchors)
    rk = rank_M(A, edges)
    base = dict(
        name=name,
        n=len(A),
        m=len(edges),
        p=p,
        rank=rk,
        anchors=anchors,
        path_to_anchor=path_to_anchors(A, edges, anchors),
        rank_eq_m=(rk == len(edges)),
    )
    if p == 2:
        a0, a1 = anchors
        norm = solve_anchors(A, edges, {a0: Fraction(0), a1: Fraction(1)})
        scale = Fraction(a1 - a0)
        affine_ok = all(norm[v] == Fraction(v - a0) / scale for v in A)
        distinct = len(set(norm.values())) == len(norm)
        between = all(
            min(norm[a], norm[c]) < norm[m] < max(norm[a], norm[c])
            for a, m, c in edges
        )
        vals = list(norm.values())
        extra = unintended_aps(A, edges, norm)
        f2 = forced_2sums_on_x(A, norm)
        base.update(
            affine_ok=affine_ok,
            distinct=distinct,
            betweenness=between,
            weak_sidon=weak_sidon_vals(vals),
            is_45=is_45_vals(vals),
            linear=linear_H(edges),
            unintended_aps=len(extra),
            forced_2sums_on_norm=len(f2),
            interior_in_01=all(0 < norm[v] < 1 for v in A if v not in anchors),
            minmax_are_anchors=(min(A) in anchors and max(A) in anchors),
            normalized_weights={str(v): str(norm[v]) for v in sorted(A)},
        )
    else:
        basis = barycentric_basis(A, edges, anchors)
        wsum_ok = all(sum(basis[i][v] for i in range(p)) == 1 for v in A)
        recon_ok = all(
            sum(basis[i][v] * Fraction(anchors[i]) for i in range(p)) == Fraction(v)
            for v in A
        )
        collisions = [
            (u, v)
            for u, v in combinations(A, 2)
            if all(basis[i][u] == basis[i][v] for i in range(p))
        ]
        twosums = []
        for pts in combinations(A, 4):
            p1, q, r, s = pts
            for (a, b), (c, d) in (
                ((p1, q), (r, s)),
                ((p1, r), (q, s)),
                ((p1, s), (q, r)),
            ):
                if all(
                    basis[i][a] + basis[i][b] == basis[i][c] + basis[i][d]
                    for i in range(p)
                ):
                    twosums.append(((a, b), (c, d)))
        base.update(
            barycentric_sum1=wsum_ok,
            reconstructs_from_anchors=recon_ok,
            forced_collisions=len(collisions),
            forced_2sums=len(twosums),
        )
    return base


def abstract_private_c3_plus_edge():
    verts = ["a", "b", "c", "d", "e", "f"]
    edges = [("a", "b", "c"), ("c", "d", "e"), ("e", "f", "a"), ("b", "c", "d")]
    anchors = sorted(set(verts) - {m for _, m, _ in edges})
    norm = solve_anchors(verts, edges, {anchors[0]: Fraction(0), anchors[1]: Fraction(1)})
    return dict(
        name="private_C3_plus_edge",
        n=6,
        m=4,
        p=2,
        rank=rank_M(verts, edges),
        anchors=anchors,
        path_to_anchor=path_to_anchors(verts, edges, anchors),
        distinct=len(set(norm.values())) == len(norm),
        forced_2sums=len(forced_2sums_on_x(verts, norm)),
        collision_pairs=[(u, v) for u, v in combinations(verts, 2) if norm[u] == norm[v]],
        norm={k: str(v) for k, v in norm.items()},
        verdict="no_injective_realization",
    )


def abstract_private_c3():
    verts = ["a", "b", "c", "d", "e", "f"]
    edges = [("a", "b", "c"), ("c", "d", "e"), ("e", "f", "a")]
    anchors = sorted(set(verts) - {m for _, m, _ in edges})
    basis = barycentric_basis(verts, edges, anchors)
    sigma_zero = all(b["b"] + b["d"] - b["c"] - b["f"] == 0 for b in basis)
    weights = {
        v: [str(basis[i][v]) for i in range(len(anchors))] for v in verts
    }
    return dict(
        name="private_C3",
        n=6,
        m=3,
        p=3,
        rank=rank_M(verts, edges),
        anchors=anchors,
        path_to_anchor=path_to_anchors(verts, edges, anchors),
        forced_2sum_b_d__c_f=sigma_zero,
        barycentric_weights=weights,
        verdict="no_weak_Sidon_realization",
    )


def p2_form_membership_certificate(A):
    """For p=2: φ(1)=0 forms lie in W iff they vanish on the normalized realization."""
    edges = ap_edges(A)
    anchors = sorted(set(A) - {m for _, m, _ in edges})
    assert len(anchors) == 2
    a0, a1 = anchors
    norm = solve_anchors(A, edges, {a0: Fraction(0), a1: Fraction(1)})
    checks = 0
    disagreements = 0
    for a, b, c in combinations(A, 3):
        form = {v: Fraction(0) for v in A}
        form[a] += 1
        form[c] += 1
        form[b] -= 2
        assert sum(form.values()) == 0
        val = sum(form[v] * norm[v] for v in A)
        iw = in_W_via_MT(A, edges, form)
        if iw != (val == 0):
            disagreements += 1
        checks += 1
    for p, q, r, s in combinations(A, 4):
        for (a, b), (c, d) in (
            ((p, q), (r, s)),
            ((p, r), (q, s)),
            ((p, s), (q, r)),
        ):
            form = {v: Fraction(0) for v in A}
            form[a] += 1
            form[b] += 1
            form[c] -= 1
            form[d] -= 1
            val = sum(form[v] * norm[v] for v in A)
            iw = in_W_via_MT(A, edges, form)
            if iw != (val == 0):
                disagreements += 1
            checks += 1
    return dict(
        set_name="A_base",
        n_checks=checks,
        disagreements=disagreements,
        all_agree=(disagreements == 0),
    )


def conv(o):
    if isinstance(o, Fraction):
        return str(o)
    if isinstance(o, dict):
        return {str(k): conv(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [conv(x) for x in o]
    return o


def main():
    realized = [
        analyze_realized("A_base", A_BASE),
        analyze_realized("O", O),
        analyze_realized("Pasch", PASCH),
        analyze_realized("small_p3", SMALL_P3),
    ]
    abstract = [abstract_private_c3_plus_edge(), abstract_private_c3()]
    form_cert = p2_form_membership_certificate(A_BASE)

    # Assertions for CI-style verify
    for r in realized:
        assert r["path_to_anchor"]
        assert r["rank_eq_m"]
        if r["p"] == 2:
            assert r["affine_ok"]
            assert r["distinct"]
            assert r["betweenness"]
            assert r["weak_sidon"]
            assert r["is_45"]
            assert r["linear"]
            assert r["unintended_aps"] == 0
            assert r["forced_2sums_on_norm"] == 0
            assert r["interior_in_01"]
            assert r["minmax_are_anchors"]
        else:
            assert r["barycentric_sum1"]
            assert r["reconstructs_from_anchors"]
            assert r["forced_collisions"] == 0

    assert abstract[0]["path_to_anchor"] and not abstract[0]["distinct"]
    assert abstract[1]["forced_2sum_b_d__c_f"]
    assert form_cert["all_agree"]

    cert = dict(
        date="2026-12-02",
        independence="exact Fraction arithmetic; no OPL checkout",
        preserved=["OL-46", "OL-47"],
        realized_examples=realized,
        abstract_unrealizable=abstract,
        p2_form_membership_via_norm=form_cert,
    )
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(conv(cert), indent=2) + "\n")
    print(f"OK wrote {CERT}")
    print(
        "summary:",
        {
            r["name"]: {
                k: r[k]
                for k in (
                    "n",
                    "m",
                    "p",
                    "distinct",
                    "is_45",
                    "minmax_are_anchors",
                    "forced_collisions",
                )
                if k in r
            }
            for r in realized
        },
    )


if __name__ == "__main__":
    main()
