#!/usr/bin/env python3
"""Exact verifier: residue-2 Ass4 bridge-existence certificates (Phase IX Ass4 follow-up).

Re-checks:
  1) delete-5/restore-3 ceiling gap = 0 on n≡2 (mod 9);
  2) embedded AP witnesses have two matching leaves, partners deg≥2, and
     no Ass4-eligible w (or no cross-leaf deg-2 bridge), as claimed.
Does not reopen the abstract (R,D) hit-condition theorem.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations
import json
import sys
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/residue2-ass4-bridge-existence.json"


def g(n: int) -> int:
    return (5 * n + 8) // 9


def ap_edges(A):
    S = set(A)
    return [[x, y, z] for x, y, z in combinations(sorted(S), 3) if x + z == 2 * y]


def structure(A):
    edges = ap_edges(A)
    deg = defaultdict(int)
    ve = defaultdict(list)
    for e in edges:
        for v in e:
            deg[v] += 1
            ve[v].append(tuple(e))
    return edges, deg, ve


def ass4_eligible_maps(A, x1, P1, x2, P2, deg, ve):
    out = {}
    for D in [
        (P1[0], P2[0]),
        (P1[0], P2[1]),
        (P1[1], P2[0]),
        (P1[1], P2[1]),
    ]:
        Dset = set(D)
        elig = []
        cross_deg2 = []
        for w in set(A) - {x1, x2} - Dset:
            ew = ve[w]
            if not ew or not all(Dset.intersection(e) for e in ew):
                continue
            elig.append(w)
            if deg[w] == 2:
                singles = []
                for e in ew:
                    hit = set(e).intersection(Dset)
                    if len(hit) == 1:
                        singles.append(next(iter(hit)))
                if set(singles) == Dset:
                    cross_deg2.append(w)
        out[str(sorted(D))] = {
            "eligible_w": sorted(elig),
            "cross_deg2": sorted(cross_deg2),
        }
    return out


def main() -> int:
    cert = json.loads(CERT.read_text())
    failures = []

    # 1) Arithmetic
    gap_fail = 0
    for k in range(1, 200):
        n = 9 * k + 2
        if g(n) - (g(n - 5) + 3) != 0:
            gap_fail += 1
        if g(n) - (g(n - 5) + 2) != 1:
            gap_fail += 1
    if gap_fail != 0:
        failures.append(f"gap_fail={gap_fail}")

    # 2) Witnesses
    by_id = {w["id"]: w for w in cert["witnesses"]}

    for wid in ("W1_no_ass4_no_cross", "W2_no_ass4_no_cross"):
        w = by_id[wid]
        A = w["A"]
        edges, deg, ve = structure(A)
        x1, x2 = w["leaves"]
        P1, P2 = w["partner_pairs"]
        if deg[x1] != 1 or deg[x2] != 1:
            failures.append(f"{wid}: leaf degree")
        if any(deg[v] < 2 for v in P1 + P2):
            failures.append(f"{wid}: partner deg<2")
        # leaf edges disjoint
        e1 = [e for e in edges if x1 in e][0]
        e2 = [e for e in edges if x2 in e][0]
        if set(e1).intersection(e2):
            failures.append(f"{wid}: leaf edges intersect")
        st = ass4_eligible_maps(A, x1, P1, x2, P2, deg, ve)
        if any(v["eligible_w"] for v in st.values()):
            failures.append(f"{wid}: unexpectedly Ass4-eligible")
        cross = [
            e
            for e in edges
            if set(P1).intersection(e) and set(P2).intersection(e)
        ]
        if cross:
            failures.append(f"{wid}: unexpected cross partner edge {cross}")

    w3 = by_id["W3_disjoint_closed_nbhds_but_sibling_ass4"]
    A = w3["A"]
    edges, deg, ve = structure(A)
    x1, x2 = w3["leaves"]
    P1, P2 = w3["partner_pairs"]
    C1, C2 = map(set, w3["closed_partner_neighborhoods"])
    if not C1.isdisjoint(C2):
        failures.append("W3: closed neighborhoods not disjoint")
    st = ass4_eligible_maps(A, x1, P1, x2, P2, deg, ve)
    if not any(v["eligible_w"] for v in st.values()):
        failures.append("W3: expected some Ass4-eligible sibling-type w")
    if any(v["cross_deg2"] for v in st.values()):
        failures.append("W3: unexpected cross-leaf deg-2 bridge")

    w3b = by_id["W3_no_cross_leaf_deg2_bridge"]
    if w3b.get("cross_leaf_deg2_bridges_found"):
        failures.append("W3b: certificate lists cross bridges")

    out = {
        "ok": not failures,
        "gap_fail": gap_fail,
        "failures": failures,
        "census_surviving": cert["census_bounded"]["counts"].get(
            "surviving_two_matching_leaves"
        ),
        "census_no_ass4": cert["census_bounded"]["counts"].get(
            "no_ass4_eligible_w"
        ),
    }
    print(json.dumps(out, indent=2))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
