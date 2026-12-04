#!/usr/bin/env python3
"""Exact verifier for Phase IX Ass2 arithmetic leaf-attachment lemmas.

Recomputes / checks:
  - trichotomy of leaf completions for y != z
  - mutual exclusion / 4-term AP obstruction among the three completions
  - M1 redundancy: weak Sidon of A => unique pair summing to y+z
  - N&S predicates for roles M / R_y / R_z vs empirical (4,5)+deg1 success
  - independence witnesses (Lin / Deg1 / WS separating examples)
  - MidInj and opposite-reflection implied by WS on Role R_*

Exit code 0 iff all checks pass.
"""
from __future__ import annotations

import json
from itertools import combinations
from fractions import Fraction
from pathlib import Path
from typing import Iterable


def g(n: int) -> int:
    return -(-5 * n // 9)  # ceil via ints


def is_3ap(a: Fraction, b: Fraction, c: Fraction) -> bool:
    xs = sorted([a, b, c])
    return xs[0] + xs[2] == 2 * xs[1]


def ap_edges(A: Iterable[Fraction]) -> list[frozenset[Fraction]]:
    pts = list(A)
    return [frozenset(t) for t in combinations(pts, 3) if is_3ap(*t)]


def weak_sidon(A: Iterable[Fraction]) -> bool:
    pts = list(A)
    seen: set[Fraction] = set()
    for i, j in combinations(range(len(pts)), 2):
        s = pts[i] + pts[j]
        if s in seen:
            return False
        seen.add(s)
    return True


def distinct_diffs_4(B: Iterable[Fraction]) -> int:
    pts = sorted(B)
    return len({pts[j] - pts[i] for i, j in combinations(range(4), 2)})


def is_45(A: Iterable[Fraction]) -> bool:
    pts = list(A)
    if len(set(pts)) != len(pts) or not weak_sidon(pts):
        return False
    return all(distinct_diffs_4(B) >= 5 for B in combinations(pts, 4))


def sigma2(A: Iterable[Fraction]) -> set[Fraction]:
    return {a + b for a, b in combinations(set(A), 2)}


def completions(y: Fraction, z: Fraction) -> dict[str, Fraction]:
    return {
        "M": (y + z) / 2,
        "Ry": 2 * y - z,
        "Rz": 2 * z - y,
    }


def deg_of(A: Iterable[Fraction], x: Fraction) -> int:
    return sum(1 for e in ap_edges(A) if x in e)


# ---------------------------------------------------------------------------
# Predicates (normalized statements, exact Fraction arithmetic)
# ---------------------------------------------------------------------------

def cond_M(A: set[Fraction], y: Fraction, z: Fraction) -> bool:
    """N&S for Role M, assuming A is already (4,5) and x not in A."""
    x = (y + z) / 2
    if x in A:
        return False
    # Lin: neither reflection in A (else old edge on {y,z})
    if (2 * y - z) in A or (2 * z - y) in A:
        return False
    # Deg1 / no end-mid unintended AP (M1 automatic from weak Sidon of A)
    if any((2 * p - x) in A for p in A):
        return False
    # Weak Sidon extension
    if not sigma2(A).isdisjoint({a + x for a in A}):
        return False
    return True


def cond_R(A: set[Fraction], y: Fraction, z: Fraction, which: str) -> bool:
    """N&S for Role R_y or R_z, assuming A is already (4,5) and x not in A."""
    assert which in {"y", "z"}
    x = (2 * y - z) if which == "y" else (2 * z - y)
    if x in A:
        return False
    # Lin residual: midpoint of {y,z} must not already lie in A
    # (opposite reflection + MidInj are implied by WS below)
    if (y + z) / 2 in A:
        return False
    # Deg1
    if any(p + q == 2 * x for p, q in combinations(A, 2)):
        return False
    for p in A:
        q = 2 * p - x
        if q == x:
            continue
        if q in A and q != p and frozenset([p, q]) != frozenset([y, z]):
            return False
    # Weak Sidon extension (also kills MidInj failure and opposite reflection)
    if not sigma2(A).isdisjoint({a + x for a in A}):
        return False
    return True


def empirical_ok(A: set[Fraction], y: Fraction, z: Fraction, x: Fraction) -> bool:
    if x in A:
        return False
    Ap = set(A) | {x}
    return (
        is_45(Ap)
        and deg_of(Ap, x) == 1
        and frozenset([x, y, z]) in ap_edges(Ap)
    )


def main() -> int:
    failures: list[str] = []
    cert: dict = {"checks": {}, "witnesses": {}}

    # --- Trichotomy ---
    tri_fail = 0
    for y_i in range(-9, 10):
        for z_i in range(-9, 10):
            if y_i == z_i:
                continue
            y, z = Fraction(y_i), Fraction(z_i)
            comps = completions(y, z)
            vals = set(comps.values())
            if len(vals) != 3:
                tri_fail += 1
            for x in vals:
                if not is_3ap(x, y, z):
                    tri_fail += 1
            # completeness on a window
            for x_i in range(-30, 31):
                x = Fraction(x_i)
                if x in {y, z}:
                    continue
                if is_3ap(x, y, z) and x not in vals:
                    tri_fail += 1
    if tri_fail:
        failures.append(f"trichotomy failures: {tri_fail}")
    cert["checks"]["trichotomy_pairs"] = 19 * 18
    cert["checks"]["trichotomy_failures"] = tri_fail

    # --- Mutual exclusion / 4-term AP ---
    y, z = Fraction(0), Fraction(2)
    m, ry, rz = completions(y, z).values()
    four = {ry, y, z, rz}
    if distinct_diffs_4(four) != 3:
        failures.append(f"4AP diffs expected 3 got {distinct_diffs_4(four)}")
    # any two distinct completions + {y,z} destroy (4,5)
    excl_ok = True
    for a, b in combinations([m, ry, rz], 2):
        S = {y, z, a, b}
        if is_45(S):
            excl_ok = False
            failures.append(f"mutual exclusion failed on {S}")
    cert["checks"]["mutual_exclusion_45"] = excl_ok
    cert["witnesses"]["four_term_AP"] = {
        "points": [str(p) for p in sorted(four)],
        "distinct_positive_diffs": distinct_diffs_4(four),
    }

    # --- M1 redundancy from weak Sidon ---
    m1_redundant = True
    for n in range(3, 7):
        univ = [Fraction(i) for i in range(-6, 9) if i not in (0, 1)]
        for rest in combinations(univ, n - 2):
            A = set(rest) | {Fraction(0), Fraction(1)}
            if not weak_sidon(A):
                continue
            # unique pair summing to 0+1=1
            pairs = [(p, q) for p, q in combinations(A, 2) if p + q == 1]
            if pairs != [(Fraction(0), Fraction(1))] and pairs != [
                (Fraction(1), Fraction(0))
            ]:
                # combinations yields sorted order by iteration; accept only {0,1}
                if not (len(pairs) == 1 and set(pairs[0]) == {0, 1}):
                    m1_redundant = False
                    failures.append(f"M1 redundancy fail on {sorted(A)}")
                    break
        if not m1_redundant:
            break
    cert["checks"]["M1_implied_by_weak_Sidon"] = m1_redundant

    # --- N&S equivalence on grid y=0,z=2 ---
    y, z = Fraction(0), Fraction(2)
    univ = [Fraction(i) for i in range(-10, 13) if i not in (0, 2)]
    ns_mismatch = {"M": 0, "Ry": 0, "Rz": 0}
    ns_pos = {"M": 0, "Ry": 0, "Rz": 0}
    ns_checked = 0
    for n in range(4, 7):
        for rest in combinations(univ, n - 2):
            A = set(rest) | {y, z}
            if not is_45(A):
                continue
            ns_checked += 1
            tests = [
                ("M", (y + z) / 2, lambda S: cond_M(S, y, z)),
                ("Ry", 2 * y - z, lambda S: cond_R(S, y, z, "y")),
                ("Rz", 2 * z - y, lambda S: cond_R(S, y, z, "z")),
            ]
            for role, x, pred_fn in tests:
                pred = pred_fn(A)
                emp = empirical_ok(A, y, z, x)
                if pred != emp:
                    ns_mismatch[role] += 1
                    if sum(ns_mismatch.values()) <= 5:
                        failures.append(
                            f"N&S mismatch {role} A={sorted(A)} pred={pred} emp={emp}"
                        )
                elif emp:
                    ns_pos[role] += 1
    if any(ns_mismatch.values()):
        failures.append(f"N&S mismatches: {ns_mismatch}")
    cert["checks"]["ns_grid_checked_45_sets"] = ns_checked
    cert["checks"]["ns_mismatch"] = ns_mismatch
    cert["checks"]["ns_positive"] = ns_pos

    # Also normalized {0,1} Role M with Fraction midpoint (Lin-only failures expected)
    y1, z1 = Fraction(0), Fraction(1)
    univ1 = [Fraction(i) for i in range(-6, 9) if i not in (0, 1)]
    mm = 0
    pos1 = 0
    for n in range(4, 7):
        for rest in combinations(univ1, n - 2):
            A = set(rest) | {y1, z1}
            if not is_45(A):
                continue
            x = (y1 + z1) / 2
            pred = cond_M(A, y1, z1)
            emp = empirical_ok(A, y1, z1, x)
            if pred != emp:
                mm += 1
            elif emp:
                pos1 += 1
    if mm:
        failures.append(f"Role M on {{0,1}} mismatches: {mm}")
    cert["checks"]["roleM_unit_interval_mismatches"] = mm
    cert["checks"]["roleM_unit_interval_positives"] = pos1

    # --- Separating witnesses ---
    # Role M: M2 fail, WS hold, Lin hold, still (4,5) on A and A+, but deg=2
    A_m2 = {Fraction(-11), Fraction(-5), Fraction(0), Fraction(2)}
    x_m = Fraction(1)
    wit_m2 = {
        "A": [str(p) for p in sorted(A_m2)],
        "role": "M",
        "x": str(x_m),
        "A_is_45": is_45(A_m2),
        "Lin": (-2 not in A_m2) and (4 not in A_m2),
        "WS_ext": sigma2(A_m2).isdisjoint({a + x_m for a in A_m2}),
        "M2": all((2 * p - x_m) not in A_m2 for p in A_m2),
        "Ap_is_45": is_45(A_m2 | {x_m}),
        "deg": deg_of(A_m2 | {x_m}, x_m),
    }
    if not (
        wit_m2["A_is_45"]
        and wit_m2["Lin"]
        and wit_m2["WS_ext"]
        and (not wit_m2["M2"])
        and wit_m2["Ap_is_45"]
        and wit_m2["deg"] == 2
    ):
        failures.append(f"M2 witness broken: {wit_m2}")
    cert["witnesses"]["roleM_deg1_vs_45"] = wit_m2

    # Role M: WS fail, M2 hold
    A_ws = {Fraction(-12), Fraction(-11), Fraction(0), Fraction(2)}
    wit_ws = {
        "A": [str(p) for p in sorted(A_ws)],
        "A_is_45": is_45(A_ws),
        "Lin": True,
        "M2": all((2 * p - 1) not in A_ws for p in A_ws),
        "WS_ext": sigma2(A_ws).isdisjoint({a + 1 for a in A_ws}),
        "collision": [str(s) for s in sorted(sigma2(A_ws) & {a + 1 for a in A_ws})],
        "Ap_is_45": is_45(A_ws | {Fraction(1)}),
    }
    if not (
        wit_ws["A_is_45"]
        and wit_ws["M2"]
        and (not wit_ws["WS_ext"])
        and (not wit_ws["Ap_is_45"])
    ):
        failures.append(f"WS witness broken: {wit_ws}")
    cert["witnesses"]["roleM_WS_vs_deg1"] = wit_ws

    # Role M: Lin fail only path on {0,1} grid — A contains reflection
    A_lin = {Fraction(-1), Fraction(0), Fraction(1), Fraction(4)}
    wit_lin = {
        "A": [str(p) for p in sorted(A_lin)],
        "A_is_45": is_45(A_lin),
        "pred": cond_M(A_lin, Fraction(0), Fraction(1)),
        "emp": empirical_ok(A_lin, Fraction(0), Fraction(1), Fraction(1, 2)),
        "reason": "contains Ry=-1; old edge {-1,0,1} shares {0,1} with midpoint leaf",
    }
    if not wit_lin["A_is_45"] or wit_lin["pred"] or wit_lin["emp"]:
        failures.append(f"Lin witness broken: {wit_lin}")
    cert["witnesses"]["roleM_linearity"] = wit_lin

    # Role Ry: Deg1 fail, WS+Lin hold, Ap still (4,5) with deg 2
    A_rd = {Fraction(0), Fraction(2), Fraction(3), Fraction(8)}
    x_ry = Fraction(-2)
    wit_rd = {
        "A": [str(p) for p in sorted(A_rd)],
        "x": str(x_ry),
        "A_is_45": is_45(A_rd),
        "pred": cond_R(A_rd, y, z, "y"),
        "Ap_is_45": is_45(A_rd | {x_ry}),
        "deg": deg_of(A_rd | {x_ry}, x_ry),
        "edges_through_x": [
            sorted(map(str, e)) for e in ap_edges(A_rd | {x_ry}) if x_ry in e
        ],
    }
    if not (
        wit_rd["A_is_45"]
        and (not wit_rd["pred"])
        and wit_rd["Ap_is_45"]
        and wit_rd["deg"] == 2
    ):
        failures.append(f"Role Ry Deg1 witness broken: {wit_rd}")
    cert["witnesses"]["roleRy_deg1_vs_45"] = wit_rd

    # MidInj failure => WS failure on A+ for Role Ry
    A_mi = {Fraction(-3), Fraction(0), Fraction(2), Fraction(3)}
    Ap_mi = A_mi | {Fraction(-2)}
    wit_mi = {
        "A": [str(p) for p in sorted(A_mi)],
        "A_is_45": is_45(A_mi),
        "blocker_edge_mid_y": ["-3", "0", "3"],
        "Ap_weak_sidon": weak_sidon(Ap_mi),
        "sum_collision": "(-2)+2 = (-3)+3 = 0",
    }
    if not wit_mi["A_is_45"] or wit_mi["Ap_weak_sidon"]:
        failures.append(f"MidInj=>WS witness broken: {wit_mi}")
    cert["witnesses"]["roleRy_MidInj_implies_WS"] = wit_mi

    # Positive examples for each role (A already (4,5); verified on this grid)
    positives = {
        "M": {Fraction(-10), Fraction(-7), Fraction(0), Fraction(2)},  # attach 1
        "Ry": {Fraction(-10), Fraction(-9), Fraction(0), Fraction(2)},  # attach -2
        "Rz": {Fraction(-10), Fraction(0), Fraction(2), Fraction(5)},  # attach 4
    }
    pos_cert = {}
    for role, A in positives.items():
        if role == "M":
            x = Fraction(1)
            pred = cond_M(A, y, z)
        elif role == "Ry":
            x = Fraction(-2)
            pred = cond_R(A, y, z, "y")
        else:
            x = Fraction(4)
            pred = cond_R(A, y, z, "z")
        emp = empirical_ok(A, y, z, x)
        pos_cert[role] = {
            "A": [str(p) for p in sorted(A)],
            "x": str(x),
            "pred": pred,
            "emp": emp,
            "Ap": [str(p) for p in sorted(A | {x})],
            "edges": [sorted(map(str, e)) for e in ap_edges(A | {x})],
        }
        if not (pred and emp):
            failures.append(f"positive example failed for {role}: {pos_cert[role]}")
    cert["witnesses"]["positives"] = pos_cert

    # Affine invariance: φ(t)=t/2 maps (y,z)=(0,2)→(0,1), Role M x=1→1/2
    A_src = {Fraction(-10), Fraction(-7), Fraction(0), Fraction(2)}
    A_aff = {p / 2 for p in A_src}
    pred_aff = cond_M(A_aff, Fraction(0), Fraction(1))
    emp_aff = empirical_ok(A_aff, Fraction(0), Fraction(1), Fraction(1, 2))
    if not (pred_aff and emp_aff and is_45(A_aff)):
        failures.append(
            f"affine image of Role M positive failed pred={pred_aff} emp={emp_aff}"
        )
    cert["checks"]["affine_normalization_roleM"] = pred_aff and emp_aff

    cert["summary"] = {
        "failures": len(failures),
        "failure_messages": failures,
        "status": "PASS" if not failures else "FAIL",
    }

    out = Path(
        str(Path(__file__).resolve().parents[1]) + "/data/certificates/"
        "phase9-arithmetic-attachment.json"
    )
    out.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(json.dumps(cert["summary"], indent=2))
    if failures:
        for f in failures:
            print("FAIL:", f)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
