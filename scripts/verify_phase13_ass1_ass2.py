#!/usr/bin/env python3
"""Phase XIII Ass1–2 certificates: edge-deletion realizability examples.

Exact Fraction arithmetic only. No OPL checkout.
Emits/checks data/certificates/phase13-ass1-ass2.json
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT_PATH = STORE / "data" / "certificates" / "phase13-ass1-ass2.json"


def F(*args) -> Fraction:
    if len(args) == 1 and isinstance(args[0], Fraction):
        return args[0]
    return Fraction(*args)


def is_weak_sidon(vals: list[Fraction]) -> bool:
    seen: set[Fraction] = set()
    for i, j in combinations(range(len(vals)), 2):
        s = vals[i] + vals[j]
        if s in seen:
            return False
        seen.add(s)
    return True


def ap_triples(vals: list[Fraction]) -> list[tuple[Fraction, Fraction, Fraction]]:
    out = []
    for a, b, c in combinations(sorted(vals), 3):
        if a + c == 2 * b:
            out.append((a, b, c))
    return out


def n_dists(quad: tuple[Fraction, ...]) -> int:
    q = sorted(quad)
    return len({q[j] - q[i] for i in range(4) for j in range(i + 1, 4)})


def is_45(vals: list[Fraction]) -> tuple[bool, str]:
    if len(set(vals)) != len(vals):
        return False, "not injective"
    if not is_weak_sidon(vals):
        return False, "weak Sidon fail"
    for quad in combinations(vals, 4):
        if n_dists(quad) < 5:
            return False, f"4-set dists<5: {quad}"
    E = ap_triples(vals)
    for e1, e2 in combinations(E, 2):
        if len(set(e1) & set(e2)) >= 2:
            return False, f"non-linear {e1} {e2}"
    return True, "ok"


def rank_frac(rows: list[list[Fraction]]) -> int:
    A = [row[:] for row in rows]
    r = 0
    nrows, ncols = len(A), (len(A[0]) if A else 0)
    for c in range(ncols):
        piv = next((i for i in range(r, nrows) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1, 1) / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def matrix_for_edges(V: list[int], edges: list[tuple[int, int, int]]) -> list[list[Fraction]]:
    idx = {v: i for i, v in enumerate(V)}
    M = [[Fraction(0)] * len(V) for _ in edges]
    for r, (a, m, c) in enumerate(edges):
        M[r][idx[a]] = 1
        M[r][idx[c]] = 1
        M[r][idx[m]] = -2
    return M


def extend_pasch3(a0: Fraction, a7: Fraction, a14: Fraction) -> dict[int, Fraction]:
    """Harmonic extension for Pasch minus edge {0,7,14}; free anchors 0,7,14."""
    x4 = (Fraction(2, 7)) * (a7 + a14 / 2 + 2 * a0)
    x8 = 2 * x4 - a0
    x9 = (x4 + a14) / 2
    return {0: a0, 4: x4, 7: a7, 8: x8, 9: x9, 14: a14}


def sfrac(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


def build_cert() -> dict:
    # Example Ass1: delete AP {0,1,2} from A={0,1,2,5,9}
    A = [F(0), F(1), F(2), F(5), F(9)]
    Ap = [F(1, 10), F(1), F(2), F(5), F(9)]
    ok_A, why_A = is_45(A)
    ok_Ap, why_Ap = is_45(Ap)
    assert ok_A and ok_Ap, (why_A, why_Ap)
    assert ap_triples(A) == [(F(0), F(1), F(2)), (F(1), F(5), F(9))]
    assert ap_triples(Ap) == [(F(1), F(5), F(9))]
    assert sorted(Ap) == Ap  # order preserved vs sorted labels

    # Pasch delete {0,7,14}
    V = [0, 4, 7, 8, 9, 14]
    edges_full = [(7, 8, 9), (0, 4, 8), (4, 9, 14), (0, 7, 14)]
    edges3 = edges_full[:3]
    rk_full = rank_frac(matrix_for_edges(V, edges_full))
    rk3 = rank_frac(matrix_for_edges(V, edges3))
    assert rk_full == 4 and rk3 == 3

    orig = extend_pasch3(F(0), F(7), F(14))
    assert all(orig[v] == F(v) for v in V)
    pert = extend_pasch3(F(1, 10), F(7), F(14))
    order_o = sorted(V, key=lambda v: orig[v])
    order_p = sorted(V, key=lambda v: pert[v])
    assert order_o == order_p == V
    assert pert[0] + pert[14] != 2 * pert[7]
    assert pert[7] + pert[9] == 2 * pert[8]
    assert pert[0] + pert[8] == 2 * pert[4]
    assert pert[4] + pert[14] == 2 * pert[9]
    pvals = [pert[v] for v in V]
    ok_p, why_p = is_45(pvals)
    assert ok_p, why_p
    assert ap_triples(pvals) == [
        (pert[0], pert[4], pert[8]),
        (pert[4], pert[9], pert[14]),
        (pert[7], pert[8], pert[9]),
    ]

    return {
        "phase": 13,
        "ass": "1-2",
        "arith": "fractions.Fraction",
        "opl": False,
        "example_delete_01_2": {
            "A": [sfrac(x) for x in A],
            "Ap": [sfrac(x) for x in Ap],
            "A_aps": [["0", "1", "2"], ["1", "5", "9"]],
            "Ap_aps": [["1", "5", "9"]],
            "A_is_45": True,
            "Ap_is_45": True,
            "same_sorted_order": True,
        },
        "pasch_delete_0_7_14": {
            "V": V,
            "kept_edges": [["7", "8", "9"], ["0", "4", "8"], ["4", "9", "14"]],
            "deleted_edge": ["0", "7", "14"],
            "rank_full": rk_full,
            "rank_kept": rk3,
            "pert": {str(k): sfrac(v) for k, v in pert.items()},
            "same_order": True,
            "is_45": True,
            "deleted_ap_broken": True,
        },
        "claims": {
            "ED.1_edge_deletion_realizability": "ESTABLISHED",
            "ED.2_same_order_nearby_rational": "ESTABLISHED",
            "ED.3_example_A_to_Ap": "ESTABLISHED",
            "CR.1_realizable_edge_critical_reduction": "ESTABLISHED",
            "OL46_47": "PRESERVED_INCOMPLETE",
        },
    }


def main() -> int:
    cert = build_cert()
    CERT_PATH.parent.mkdir(parents=True, exist_ok=True)
    if "--write" in sys.argv or not CERT_PATH.exists():
        CERT_PATH.write_text(json.dumps(cert, indent=2) + "\n")
        print(f"wrote {CERT_PATH}")
    else:
        old = json.loads(CERT_PATH.read_text())
        # re-build and compare claim keys / example strings
        if old.get("example_delete_01_2") != cert["example_delete_01_2"]:
            print("MISMATCH example_delete_01_2", file=sys.stderr)
            return 1
        if old.get("pasch_delete_0_7_14") != cert["pasch_delete_0_7_14"]:
            print("MISMATCH pasch_delete_0_7_14", file=sys.stderr)
            return 1
        print("OK: certificate matches recomputation")
    print("ED.1–ED.3 / CR.1 spot checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
