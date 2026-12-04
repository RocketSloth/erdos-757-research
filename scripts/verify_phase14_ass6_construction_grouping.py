#!/usr/bin/env python3
"""Verify Phase XIV Ass6 construction-grouping census certificate.

Exact Fraction / integer checks against the JSON cert + light recomputation
on named seeds. No OPL checkout.
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase14-ass6-construction-grouping.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]


def ap_edges(A):
    out = []
    for a, b, c in combinations(A, 3):
        xs = tuple(sorted((a, b, c)))
        if xs[0] + xs[2] == 2 * xs[1]:
            out.append(xs)
    return out


def phi(x: Fraction) -> Fraction:
    return Fraction(101) + Fraction(18) * Fraction(x) / Fraction(269)


def S_K(K: int):
    pts = {Fraction(v) for v in O}
    cur = {Fraction(v) for v in O}
    for _ in range(K):
        cur = {phi(x) for x in cur}
        pts |= cur
    return sorted(pts)


def main():
    cert = json.loads(CERT.read_text())
    assert cert["ass"] == 6
    assert cert["preserved"] == "OL-46/47 INCOMPLETE"
    assert cert["verdicts"]["OL_46_47"] == "INCOMPLETE"

    # Threshold identities
    assert Fraction(9001, 17000) - Fraction(1, 2) == Fraction(501, 17000)
    assert 2 * Fraction(501, 17000) == Fraction(501, 8500)

    # Summary rows: α = (n+Q)/2, Q = 2α - n, def ≤ ⌊p/2⌋
    for row in cert["summary"]:
        n, a, Q, p, m = row["n"], row["alpha"], row["Q"], row["p"], row["m"]
        assert n - m == p
        assert Q == 2 * a - n
        assert (n + Q) % 2 == 0 and (n + Q) // 2 == a
        assert row["deficiency"] <= p // 2
        assert row["deficiency"] == m - 2 * row["nu_G"]
        g = (row["t"], row["u"], row["b"], row["d"])
        assert 3 * g[0] + 4 * g[1] + 2 * g[2] + g[3] == m
        assert g[0] + g[1] + g[2] + g[3] == n - a  # k = τ
        assert Q == p + g[0] + 2 * g[1] - g[3]
        assert row["slack_9a5n"] == 9 * a - 5 * n
        assert Fraction(Q, n) == Fraction(row["Q_over_n"])
        assert Fraction(a, n) == Fraction(row["alpha_over_n"])

    # Self-similar closed forms
    ss = cert["self_similar"]
    assert ss["net_Q_credit_per_9_vertices"] == 1
    assert ss["formula_Q"] == "3+K"
    for r in ss["rows"]:
        K = r["K"]
        assert r["n"] == 11 + 9 * K
        assert r["m"] == 9 * (K + 1)
        assert r["p"] == 2
        assert r["alpha"] == 7 + 5 * K
        assert r["tau"] == 4 * (K + 1)
        assert r["Q"] == 3 + K
        assert r["deficiency"] == r["m"] % 2
        g = r["optimal_grouping"]
        assert (g["t"], g["u"], g["b"], g["d"]) == (0, K + 1, 2 * (K + 1), K + 1)
        # Live rebuild size
        pts = S_K(K)
        assert len(pts) == r["n"]
        assert len(ap_edges(pts)) == r["m"]

    # Named seed spot checks vs raw AP counts
    by = {h["name"]: h for h in cert["hosts"]}
    assert len(ap_edges(A_BASE)) == by["A_base"]["m"] == 12
    assert len(ap_edges(O)) == by["O"]["m"] == 9
    assert by["A_base"]["Q"] == 2 and by["A_base"]["edge_critical_twin"]["fully_critical"]
    assert by["O"]["Q"] == 3
    assert by["O"]["edge_critical_twin"]["core_Q"] == 3  # Q invariant under deletion
    assert by["Pasch"]["Q"] == 2 and by["Pasch"]["deficiency"] == 0

    # Scaled join density
    j = by["A_base_scaled_join_3A_D5000"]
    assert j["n"] == 28 and j["Q"] == 4 and Fraction(j["Q"], j["n"]) == Fraction(1, 7)

    # No forced singletons on seeds that ran the search
    for name in ["A_base", "O", "Pasch", "SMALL", "S_0", "near_miss_n9_alpha6"]:
        sw = by[name]["singleton_witnesses"]
        assert sw is not None
        assert sw["forced_singleton_edges"] == []

    # Approaches 5/9
    for K in range(0, 4):
        Qn = Fraction(3 + K, 11 + 9 * K)
        assert Qn > Fraction(1, 9) or (K == 0 and Qn > Fraction(1, 9))
        assert Qn > Fraction(1, 9)
    assert Fraction(3 + 1000, 11 + 9 * 1000) > Fraction(1, 9)

    print(json.dumps({"ok": True, "cert": str(CERT), "verdicts": cert["verdicts"]}, indent=2))


if __name__ == "__main__":
    main()
