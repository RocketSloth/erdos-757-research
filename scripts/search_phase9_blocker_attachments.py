#!/usr/bin/env python3
"""Phase IX Ass5: targeted search for slack-5 blockers + Ass2 attachment trials.

Exact integer / Fraction arithmetic. Independence from OPL / Erdos checkout.

Searches (priority order):
  1) Ma–Tang 14-point base-set subsets
  2) Self-similar O / two-layer S_1 subsets
  3) Targeted constrained / randomized integer searches

For each candidate with interior profile (a,a-1,a-1,a-1) and slack 9a-5m=5,
test the three Ass2 roles M / R_y / R_z with N&S predicates (Lin, Deg1, WS).

Exit 0 iff certificate written and internal consistency checks pass.
"""
from __future__ import annotations

import hashlib
import json
import random
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Iterable

STORE = Path(__file__).resolve().parents[1]
CERT_PATH = STORE / "data/certificates/phase9-blocker-attachment-search.json"

MA_TANG_BASE = frozenset(
    {0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056}
)
O_GADGET = frozenset({0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269})


def g(n: int) -> int:
    return -(-5 * n // 9)


def is_3ap(a: int | Fraction, b: int | Fraction, c: int | Fraction) -> bool:
    xs = sorted([a, b, c])
    return xs[0] + xs[2] == 2 * xs[1]


def ap_edges(A: Iterable[int | Fraction]) -> list[frozenset]:
    pts = list(A)
    return [frozenset(t) for t in combinations(pts, 3) if is_3ap(*t)]


def weak_sidon(A: Iterable[int | Fraction]) -> bool:
    pts = list(A)
    seen: set = set()
    for i, j in combinations(range(len(pts)), 2):
        s = pts[i] + pts[j]
        if s in seen:
            return False
        seen.add(s)
    return True


def distinct_diffs_4(B: Iterable[int | Fraction]) -> int:
    pts = sorted(B)
    return len({pts[j] - pts[i] for i, j in combinations(range(4), 2)})


def is_45(A: Iterable[int | Fraction]) -> bool:
    pts = list(A)
    if len(set(pts)) != len(pts) or not weak_sidon(pts):
        return False
    if len(pts) < 4:
        return True
    return all(distinct_diffs_4(B) >= 5 for B in combinations(pts, 4))


def sigma2(A: Iterable[int | Fraction]) -> set:
    return {a + b for a, b in combinations(set(A), 2)}


def completions(y, z) -> dict[str, Fraction | int]:
    return {"M": (y + z) / 2, "Ry": 2 * y - z, "Rz": 2 * z - y}


# ---------------------------------------------------------------------------
# Interior profile for boundary S={y,z}
# ---------------------------------------------------------------------------

def independent(set_pts: set, edges: list[frozenset]) -> bool:
    return all(not e.issubset(set_pts) for e in edges)


def interior_profile(V: set, y, z) -> tuple[int, int, int, int] | None:
    """Return (a,b,c,d) as max interior sizes for states 00,10,01,11."""
    if y not in V or z not in V or y == z:
        return None
    I = V - {y, z}
    m = len(I)
    edges = [e for e in ap_edges(V)]  # edges of the piece
    # Precompute: for each subset of I, whether it is independent under each boundary state.
    # 2^m with m<=11 is fine; for larger m use DP / bitsets carefully.
    if m > 12:
        return None  # refuse huge exhaustive profiles in this script
    I_list = sorted(I)
    a = b = c = d = -1
    for mask in range(1 << m):
        J = {I_list[i] for i in range(m) if mask & (1 << i)}
        size = len(J)
        # state 00
        if independent(J, edges):
            a = max(a, size)
        # state 10: include y
        if independent(J | {y}, edges):
            b = max(b, size)
        # state 01: include z
        if independent(J | {z}, edges):
            c = max(c, size)
        # state 11
        if independent(J | {y, z}, edges):
            d = max(d, size)
    if min(a, b, c, d) < 0:
        # empty interior case
        a = max(a, 0)
        b = max(b, 0)
        c = max(c, 0)
        d = max(d, 0)
    return (a, b, c, d)


def is_slack5_blocker(profile: tuple[int, int, int, int], m: int) -> bool:
    a, b, c, d = profile
    return a == b + 1 == c + 1 == d + 1 and (9 * a - 5 * m) == 5


# ---------------------------------------------------------------------------
# Ass2 N&S role checks (exact; mirror verify_phase9_arithmetic_attachment.py)
# ---------------------------------------------------------------------------

def cond_M(A: set, y, z) -> tuple[bool, dict]:
    x = (y + z) / 2
    detail = {
        "role": "M",
        "x": str(x),
        "freshness": x not in A,
        "Lin": (2 * y - z) not in A and (2 * z - y) not in A,
        "Deg1": None,
        "WS": None,
        "fail": [],
    }
    if not detail["freshness"]:
        detail["fail"].append("freshness")
        return False, detail
    if not detail["Lin"]:
        detail["fail"].append("Lin")
    # Deg1 / M2
    deg1_ok = all((2 * p - x) not in A for p in A)
    detail["Deg1"] = deg1_ok
    if not deg1_ok:
        viol = [str(p) for p in A if (2 * p - x) in A]
        detail["Deg1_witness_p"] = viol[:6]
        detail["fail"].append("Deg1")
    ws_ok = sigma2(A).isdisjoint({a + x for a in A})
    detail["WS"] = ws_ok
    if not ws_ok:
        detail["WS_collisions"] = [
            str(s) for s in sorted(sigma2(A) & {a + x for a in A})
        ][:8]
        detail["fail"].append("WS")
    ok = not detail["fail"]
    return ok, detail


def cond_R(A: set, y, z, which: str) -> tuple[bool, dict]:
    assert which in {"y", "z"}
    x = (2 * y - z) if which == "y" else (2 * z - y)
    detail = {
        "role": f"R{which}",
        "x": str(x),
        "freshness": x not in A,
        "Lin_mid": ((y + z) / 2) not in A,
        "Deg1": None,
        "WS": None,
        "MidInj_implied_by_WS": True,
        "fail": [],
    }
    if not detail["freshness"]:
        detail["fail"].append("freshness")
        return False, detail
    if not detail["Lin_mid"]:
        detail["fail"].append("Lin_mid")
    # Deg1
    deg1_ok = True
    if any(p + q == 2 * x for p, q in combinations(A, 2)):
        deg1_ok = False
        detail["Deg1_pair_sum_2x"] = True
    for p in A:
        q = 2 * p - x
        if q == x:
            continue
        if q in A and q != p and frozenset([p, q]) != frozenset([y, z]):
            deg1_ok = False
            detail.setdefault("Deg1_extra", []).append([str(p), str(q)])
    detail["Deg1"] = deg1_ok
    if not deg1_ok:
        detail["fail"].append("Deg1")
    ws_ok = sigma2(A).isdisjoint({a + x for a in A})
    detail["WS"] = ws_ok
    if not ws_ok:
        detail["WS_collisions"] = [
            str(s) for s in sorted(sigma2(A) & {a + x for a in A})
        ][:8]
        detail["fail"].append("WS")
        # classify MidInj / opposite reflection if present
        mid_y_edges = []
        for e in ap_edges(A):
            if which == "y" and y in e:
                others = sorted(e - {y})
                if len(others) == 2 and others[0] + others[1] == 2 * y:
                    mid_y_edges.append([str(t) for t in sorted(e)])
            if which == "z" and z in e:
                others = sorted(e - {z})
                if len(others) == 2 and others[0] + others[1] == 2 * z:
                    mid_y_edges.append([str(t) for t in sorted(e)])
        if mid_y_edges:
            detail["MidInj_blocker_edges"] = mid_y_edges
            detail["fail_mechanism"] = "MidInj=>WS"
        opp = (2 * z - y) if which == "y" else (2 * y - z)
        if opp in A:
            detail["opposite_reflection_in_A"] = str(opp)
            detail["fail_mechanism"] = detail.get("fail_mechanism", "opp_reflection=>WS")
    ok = not detail["fail"]
    return ok, detail


def trial_all_roles(A: set, y, z) -> dict:
    results = {}
    ok_m, d_m = cond_M(A, y, z)
    results["M"] = {"ok": ok_m, **d_m}
    ok_ry, d_ry = cond_R(A, y, z, "y")
    results["Ry"] = {"ok": ok_ry, **d_ry}
    ok_rz, d_rz = cond_R(A, y, z, "z")
    results["Rz"] = {"ok": ok_rz, **d_rz}
    # empirical cross-check
    for role, pred in [("M", ok_m), ("Ry", ok_ry), ("Rz", ok_rz)]:
        x = completions(y, z)[role if role != "Ry" else "Ry"]
        if role == "Rz":
            x = completions(y, z)["Rz"]
        if role == "M":
            x = completions(y, z)["M"]
        emp = False
        if x not in A:
            Ap = set(A) | {x}
            # deg of x
            edges = ap_edges(Ap)
            deg = sum(1 for e in edges if x in e)
            emp = is_45(Ap) and deg == 1 and frozenset([x, y, z]) in edges
        results[role]["empirical_ok"] = emp
        results[role]["ns_matches_emp"] = pred == emp
    return results


# ---------------------------------------------------------------------------
# Search helpers
# ---------------------------------------------------------------------------

def scan_pairs_on_set(
    V: set,
    source: str,
    *,
    require_45: bool = True,
    max_hits: int = 50,
) -> list[dict]:
    """Scan all boundary pairs on fixed V for slack-5 blocker profiles."""
    hits = []
    if require_45 and not is_45(V):
        return hits
    pts = sorted(V)
    for y, z in combinations(pts, 2):
        m = len(V) - 2
        if (9 * g(m) - 5 * m) > 5 and m > 0:
            # even tight a=g(m) may exceed slack 5; still check if a can be larger
            pass
        # necessary: 9a-5m=5 with a>=g(m) integer ⇒ a=(5m+5)/9
        if (5 * m + 5) % 9 != 0:
            continue
        a_target = (5 * m + 5) // 9
        # quick reject: α(V\{y,z}) must equal a_target for blocker; compute full profile
        prof = interior_profile(V, y, z)
        if prof is None:
            continue
        if not is_slack5_blocker(prof, m):
            continue
        # edge-supported relative to boundary: all edges meet interior∪S = V (always for induced)
        # deg of y,z in the piece
        edges = ap_edges(V)
        deg_y = sum(1 for e in edges if y in e)
        deg_z = sum(1 for e in edges if z in e)
        attach = trial_all_roles(set(V), y, z)
        hits.append(
            {
                "source": source,
                "V": [str(p) for p in sorted(V)],
                "n": len(V),
                "y": str(y),
                "z": str(z),
                "m": m,
                "profile_interior": list(prof),
                "slack": 9 * prof[0] - 5 * m,
                "is_45": is_45(V),
                "edges": [sorted(map(str, e)) for e in edges],
                "deg_y": deg_y,
                "deg_z": deg_z,
                "attachments": attach,
                "any_role_ok": any(attach[r]["ok"] for r in ("M", "Ry", "Rz")),
            }
        )
        if len(hits) >= max_hits:
            break
    return hits


def scan_subsets(
    universe: set,
    sizes: Iterable[int],
    source: str,
    *,
    max_hits: int = 40,
) -> tuple[list[dict], dict]:
    """Enumerate subsets of given sizes; scan boundary pairs."""
    hits: list[dict] = []
    stats = {
        "universe_size": len(universe),
        "sizes": list(sizes),
        "subsets_checked": 0,
        "pairs_eligible_diophantine": 0,
        "profiles_computed": 0,
        "blocker_hits": 0,
    }
    U = sorted(universe)
    for n in sizes:
        if n < 4 or n > len(U):
            continue
        for rest in combinations(U, n):
            V = set(rest)
            if not is_45(V):
                continue
            stats["subsets_checked"] += 1
            # diophantine filter on m=n-2
            m = n - 2
            if (5 * m + 5) % 9 != 0:
                continue
            for y, z in combinations(sorted(V), 2):
                stats["pairs_eligible_diophantine"] += 1
                prof = interior_profile(V, y, z)
                stats["profiles_computed"] += 1
                if prof is None or not is_slack5_blocker(prof, m):
                    continue
                stats["blocker_hits"] += 1
                edges = ap_edges(V)
                attach = trial_all_roles(V, y, z)
                hits.append(
                    {
                        "source": source,
                        "V": [str(p) for p in sorted(V)],
                        "n": n,
                        "y": str(y),
                        "z": str(z),
                        "m": m,
                        "profile_interior": list(prof),
                        "slack": 5,
                        "is_45": True,
                        "edges": [sorted(map(str, e)) for e in edges],
                        "deg_y": sum(1 for e in edges if y in e),
                        "deg_z": sum(1 for e in edges if z in e),
                        "attachments": attach,
                        "any_role_ok": any(attach[r]["ok"] for r in ("M", "Ry", "Rz")),
                    }
                )
                if len(hits) >= max_hits:
                    return hits, stats
    return hits, stats


def phi(x: Fraction) -> Fraction:
    return Fraction(101) + Fraction(18, 269) * x


def build_S1() -> set[Fraction]:
    O = {Fraction(p) for p in O_GADGET}
    return O | {phi(p) for p in O}


def targeted_random_search(
    *,
    trials: int = 8000,
    n: int = 10,
    seed: int = 75705,
) -> tuple[list[dict], dict]:
    """Constrained random search for (4,5) n-sets with a slack-5 blocker pair.

    For n=10: m=8, a=5 is the unique Ass1 k=1 target.
    Strategy: sample weak-Sidon-ish integer sets in a bounded window, keep (4,5),
    then scan boundary pairs with the diophantine filter.
    """
    rng = random.Random(seed)
    hits: list[dict] = []
    stats = {
        "trials": trials,
        "n": n,
        "window": [-40, 80],
        "is45_found": 0,
        "blocker_hits": 0,
        "seed": seed,
    }
    m = n - 2
    if (5 * m + 5) % 9 != 0:
        return hits, stats
    lo, hi = stats["window"]
    pool = list(range(lo, hi + 1))
    for t in range(trials):
        # bias: include a designated boundary pair with controlled spacing
        y = rng.choice(pool)
        gap = rng.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 12])
        z = y + gap
        if z > hi:
            continue
        rest_pool = [p for p in pool if p not in (y, z)]
        if len(rest_pool) < m:
            continue
        rest = rng.sample(rest_pool, m)
        V = set(rest) | {y, z}
        if not is_45(V):
            continue
        stats["is45_found"] += 1
        prof = interior_profile(V, y, z)
        if prof is None or not is_slack5_blocker(prof, m):
            # also scan other pairs on this (4,5) set (cheap when rare)
            for y2, z2 in combinations(sorted(V), 2):
                prof2 = interior_profile(V, y2, z2)
                if prof2 is not None and is_slack5_blocker(prof2, m):
                    y, z, prof = y2, z2, prof2
                    break
            else:
                continue
        stats["blocker_hits"] += 1
        edges = ap_edges(V)
        attach = trial_all_roles(V, y, z)
        hits.append(
            {
                "source": "random_constrained",
                "V": [str(p) for p in sorted(V)],
                "n": n,
                "y": str(y),
                "z": str(z),
                "m": m,
                "profile_interior": list(prof),
                "slack": 5,
                "is_45": True,
                "edges": [sorted(map(str, e)) for e in edges],
                "deg_y": sum(1 for e in edges if y in e),
                "deg_z": sum(1 for e in edges if z in e),
                "attachments": attach,
                "any_role_ok": any(attach[r]["ok"] for r in ("M", "Ry", "Rz")),
                "trial_index": t,
            }
        )
        if len(hits) >= 20:
            break
    return hits, stats


def enumerate_small_integer_blockers(
    *,
    n: int = 10,
    lo: int = 0,
    hi: int = 20,
    max_hits: int = 30,
) -> tuple[list[dict], dict]:
    """Exhaustive (4,5) n-subsets of {lo..hi} for slack-5 blockers.

    Window kept small enough for exact enumeration; not an incompatibility proof.
    """
    universe = list(range(lo, hi + 1))
    hits: list[dict] = []
    stats = {
        "n": n,
        "lo": lo,
        "hi": hi,
        "C_universe": len(universe),
        "subsets_45": 0,
        "blocker_hits": 0,
    }
    m = n - 2
    if (5 * m + 5) % 9 != 0:
        return hits, stats
    for comb in combinations(universe, n):
        V = set(comb)
        if not is_45(V):
            continue
        stats["subsets_45"] += 1
        for y, z in combinations(sorted(V), 2):
            prof = interior_profile(V, y, z)
            if prof is None or not is_slack5_blocker(prof, m):
                continue
            stats["blocker_hits"] += 1
            edges = ap_edges(V)
            attach = trial_all_roles(V, y, z)
            hits.append(
                {
                    "source": f"exhaustive_int_[{lo},{hi}]",
                    "V": [str(p) for p in sorted(V)],
                    "n": n,
                    "y": str(y),
                    "z": str(z),
                    "m": m,
                    "profile_interior": list(prof),
                    "slack": 5,
                    "is_45": True,
                    "edges": [sorted(map(str, e)) for e in edges],
                    "deg_y": sum(1 for e in edges if y in e),
                    "deg_z": sum(1 for e in edges if z in e),
                    "attachments": attach,
                    "any_role_ok": any(attach[r]["ok"] for r in ("M", "Ry", "Rz")),
                }
            )
            if len(hits) >= max_hits:
                return hits, stats
    return hits, stats


# ---------------------------------------------------------------------------
# Mechanism aggregation / conjectures support
# ---------------------------------------------------------------------------

def aggregate_failures(hits: list[dict]) -> dict:
    fail_counts = Counter()
    role_ok = Counter()
    mechanism = Counter()
    ns_mismatch = 0
    for h in hits:
        for role in ("M", "Ry", "Rz"):
            att = h["attachments"][role]
            if att["ok"]:
                role_ok[role] += 1
            else:
                for f in att.get("fail", []):
                    fail_counts[f"{role}:{f}"] += 1
                if att.get("fail_mechanism"):
                    mechanism[f"{role}:{att['fail_mechanism']}"] += 1
            if not att.get("ns_matches_emp", True):
                ns_mismatch += 1
    return {
        "num_hits": len(hits),
        "any_role_ok_count": sum(1 for h in hits if h["any_role_ok"]),
        "role_ok": dict(role_ok),
        "fail_clause_counts": dict(fail_counts),
        "named_mechanisms": dict(mechanism),
        "ns_empirical_mismatches": ns_mismatch,
    }


def known_nonblocker_sanity() -> dict:
    """Reconfirm toolkit (6,5,5,5)-total example is NOT interior blocker."""
    V = {243, 246, 249, 272, 286, 323, 400, 528}
    y, z = 249, 400
    prof = interior_profile(V, y, z)
    # totals
    a, b, c, d = prof
    totals = (a, 1 + b, 1 + c, 2 + d)
    return {
        "V": sorted(V),
        "S": [y, z],
        "interior_profile": list(prof),
        "total_profile": list(totals),
        "is_interior_blocker": is_slack5_blocker(prof, len(V) - 2),
        "slack": 9 * prof[0] - 5 * (len(V) - 2),
        "note": "Expected interior (6,4,4,3) / totals (6,5,5,5); not T2 blocker.",
    }


def diophantine_family() -> list[dict]:
    rows = []
    for t in range(1, 8):
        a = 5 * t
        m = 9 * t - 1
        rows.append(
            {
                "t": t,
                "a": a,
                "m": m,
                "n_piece": m + 2,
                "profile": [a, a - 1, a - 1, a - 1],
                "slack": 9 * a - 5 * m,
                "k_Ass1": t,  # matches Ass1 k with |I|=9k-1
            }
        )
    return rows


def main() -> int:
    failures: list[str] = []
    cert: dict = {
        "meta": {
            "assignment": "Phase IX Ass5",
            "arithmetic": "exact int/Fraction",
            "independence": "no OPL / Erdos-757-Research checkout",
            "ass2_ns_source": str(
                STORE / "internal/phase9-arithmetic-attachment-audit.md"
            ),
        },
        "diophantine_slack5_blocker_family": diophantine_family(),
        "sanity_nonblocker_example": known_nonblocker_sanity(),
        "searches": {},
        "hits": [],
    }

    # Sanity on nonblocker
    san = cert["sanity_nonblocker_example"]
    if san["interior_profile"] != [6, 4, 4, 3] or san["is_interior_blocker"]:
        failures.append(f"sanity nonblocker mismatch: {san}")

    # --- 1) Ma–Tang base subsets ---
    # Full base n=14: m=12, (5*12+5)%9=65%9=2 ≠ 0 → impossible slack-5 blocker on full set.
    # Eligible sizes: n=m+2 with m=9t-1 ⇒ n=9t+1. In base: n=10 (t=1).
    mt_hits, mt_stats = scan_subsets(set(MA_TANG_BASE), [10], "ma_tang_base_subsets_n10")
    # Also check n=10 is the only eligible ≤14; for completeness scan n=10 only.
    # Additionally: every size-10 subset pair scan already done.
    # Full-set pair scan for documentation (expect 0 by diophantine):
    full_mt = scan_pairs_on_set(set(MA_TANG_BASE), "ma_tang_base_full", max_hits=5)
    cert["searches"]["ma_tang"] = {
        "stats": mt_stats,
        "full_base_hits": len(full_mt),
        "subset_n10_hits": len(mt_hits),
        "eligible_n_in_base": [10],  # 19>14
    }
    cert["hits"].extend(mt_hits)

    # --- 2) Self-similar O / S1 ---
    o_hits = scan_pairs_on_set(set(O_GADGET), "O_gadget_full", max_hits=20)
    # O size 11: m=9, (5*9+5)%9=50%9=5 ≠ 0 → 0 hits expected
    o_sub_hits, o_sub_stats = scan_subsets(set(O_GADGET), [10], "O_subsets_n10")
    S1 = build_S1()
    # S1 has 11+9=20 points; eligible n=10,19
    s1_int = {int(p) for p in S1 if p.denominator == 1}
    s1_all = set(S1)
    # Fraction-aware: scan integer subset of S1 (the O points) already covered;
    # for n=10 among all S1 points use Fraction profile — restrict to combinations
    # of 10 from the 20 is C(20,10)=184756, feasible but heavy; sample + structured.
    s1_hits: list[dict] = []
    s1_stats = {
        "S1_size": len(S1),
        "integer_points": len(s1_int),
        "structured_boundaries_checked": 0,
        "random_S1_subsets_checked": 0,
        "blocker_hits": 0,
    }
    # Structured: boundary = overlap {101,119} on O itself (already in o_hits)
    # and on φ(O) with boundary {101,119}
    phiO = {phi(Fraction(p)) for p in O_GADGET}
    for label, piece, y, z in [
        ("O_entry", {Fraction(p) for p in O_GADGET}, Fraction(0), Fraction(269)),
        ("O_exit", {Fraction(p) for p in O_GADGET}, Fraction(101), Fraction(119)),
        ("phiO_entry", phiO, phi(Fraction(0)), phi(Fraction(269))),
        ("phiO_exit", phiO, phi(Fraction(101)), phi(Fraction(119))),
        ("O_exit_as_overlap", {Fraction(p) for p in O_GADGET}, Fraction(101), Fraction(119)),
    ]:
        s1_stats["structured_boundaries_checked"] += 1
        V = set(piece)
        if y not in V or z not in V:
            continue
        m = len(V) - 2
        if (5 * m + 5) % 9 != 0:
            continue
        prof = interior_profile(V, y, z)
        if prof is not None and is_slack5_blocker(prof, m):
            s1_stats["blocker_hits"] += 1
            edges = ap_edges(V)
            attach = trial_all_roles(V, y, z)
            s1_hits.append(
                {
                    "source": f"self_similar_{label}",
                    "V": [str(p) for p in sorted(V)],
                    "n": len(V),
                    "y": str(y),
                    "z": str(z),
                    "m": m,
                    "profile_interior": list(prof),
                    "slack": 5,
                    "is_45": is_45(V),
                    "edges": [sorted(map(str, e)) for e in edges],
                    "attachments": attach,
                    "any_role_ok": any(attach[r]["ok"] for r in ("M", "Ry", "Rz")),
                }
            )
    # Random n=10 subsets of S1 (Fraction)
    rng = random.Random(757)
    S1_list = sorted(S1)
    for _ in range(4000):
        comb = rng.sample(S1_list, 10)
        V = set(comb)
        s1_stats["random_S1_subsets_checked"] += 1
        if not is_45(V):
            continue
        m = 8
        for y, z in combinations(sorted(V), 2):
            if (y + z) != (y + z):  # noqa: silly keep types
                pass
            prof = interior_profile(V, y, z)
            if prof is not None and is_slack5_blocker(prof, m):
                s1_stats["blocker_hits"] += 1
                edges = ap_edges(V)
                attach = trial_all_roles(V, y, z)
                s1_hits.append(
                    {
                        "source": "self_similar_S1_random_n10",
                        "V": [str(p) for p in sorted(V)],
                        "n": 10,
                        "y": str(y),
                        "z": str(z),
                        "m": 8,
                        "profile_interior": list(prof),
                        "slack": 5,
                        "is_45": True,
                        "edges": [sorted(map(str, e)) for e in edges],
                        "attachments": attach,
                        "any_role_ok": any(attach[r]["ok"] for r in ("M", "Ry", "Rz")),
                    }
                )
                break
        if len(s1_hits) >= 15:
            break

    cert["searches"]["self_similar"] = {
        "O_full_hits": len(o_hits),
        "O_subset_stats": o_sub_stats,
        "O_subset_hits": len(o_sub_hits),
        "S1_stats": s1_stats,
        "S1_hits": len(s1_hits),
        "O_entry_exit_profiles": {},
    }
    # Record O profiles at entry/exit even when not slack-5 blockers
    for label, y, z in [("entry", 0, 269), ("exit", 101, 119)]:
        prof = interior_profile(set(O_GADGET), y, z)
        cert["searches"]["self_similar"]["O_entry_exit_profiles"][label] = {
            "S": [y, z],
            "profile": list(prof) if prof else None,
            "m": 9,
            "slack": (9 * prof[0] - 5 * 9) if prof else None,
            "is_slack5_blocker": bool(prof and is_slack5_blocker(prof, 9)),
        }

    cert["hits"].extend(o_hits)
    cert["hits"].extend(o_sub_hits)
    cert["hits"].extend(s1_hits)

    # --- 3) Exhaustive small window + constrained random ---
    exh_hits, exh_stats = enumerate_small_integer_blockers(
        n=10, lo=0, hi=18, max_hits=40
    )
    rnd_hits, rnd_stats = targeted_random_search(trials=12000, n=10, seed=75705)
    # denser window around 0..24 with fewer trials already covered by exhaustive up to 18;
    # add exhaustive 0..16 is C(17,10)=19448 — hi=18 → C(19,10)=92378, may be slow but OK.
    cert["searches"]["exhaustive_small"] = exh_stats
    cert["searches"]["random_constrained"] = rnd_stats
    cert["hits"].extend(exh_hits)
    cert["hits"].extend(rnd_hits)

    # Deduplicate hits by (V,y,z)
    uniq = {}
    for h in cert["hits"]:
        key = (tuple(h["V"]), h["y"], h["z"])
        uniq[key] = h
    cert["hits"] = list(uniq.values())
    cert["failure_aggregation"] = aggregate_failures(cert["hits"])

    # Consistency: N&S vs empirical
    if cert["failure_aggregation"]["ns_empirical_mismatches"]:
        failures.append(
            f"N&S/empirical mismatches: {cert['failure_aggregation']['ns_empirical_mismatches']}"
        )

    # Prove-oriented static checks: diophantine + MidInj lemma spot-check
    # MidInj => WS for Role Ry: if A has edge with mid y, then x=2y-z collides
    midinj_checks = 0
    midinj_fail = 0
    for y_i in range(0, 6):
        for z_i in range(0, 6):
            if y_i == z_i:
                continue
            y, z = Fraction(y_i), Fraction(z_i)
            x = 2 * y - z
            for a_i in range(-5, 8):
                a = Fraction(a_i)
                if a in {y, z, x}:
                    continue
                A = {y, z, a, 2 * y - a}
                if len(A) < 4:
                    continue
                midinj_checks += 1
                # WS must fail for Role Ry
                ok, det = cond_R(A, y, z, "y")
                if "WS" not in det.get("fail", []) and x not in A:
                    # only require when freshness holds
                    if det["freshness"] and not ok and "WS" not in det["fail"]:
                        midinj_fail += 1
                    elif det["freshness"] and ok:
                        midinj_fail += 1
    cert["lemma_spotchecks"] = {
        "midinj_implies_ws_checks": midinj_checks,
        "midinj_implies_ws_failures": midinj_fail,
        "diophantine_t1": {"a": 5, "m": 8, "n": 10, "slack": 5},
    }
    if midinj_fail:
        failures.append(f"MidInj=>WS spotcheck failures: {midinj_fail}")

    # Hash of hit identities for certificate stability
    blob = json.dumps(
        [{"V": h["V"], "y": h["y"], "z": h["z"], "profile": h["profile_interior"]} for h in cert["hits"]],
        sort_keys=True,
    )
    cert["hits_sha256"] = hashlib.sha256(blob.encode()).hexdigest()
    cert["summary"] = {
        "total_unique_blocker_hits": len(cert["hits"]),
        "any_attachment_success": cert["failure_aggregation"]["any_role_ok_count"],
        "role_ok": cert["failure_aggregation"]["role_ok"],
        "fail_clause_counts": cert["failure_aggregation"]["fail_clause_counts"],
        "failures": failures,
        "status": "PASS" if not failures else "FAIL",
    }

    CERT_PATH.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(json.dumps(cert["summary"], indent=2))
    print("wrote", CERT_PATH)
    print("unique hits", len(cert["hits"]))
    print("ma_tang", cert["searches"]["ma_tang"])
    print("self_similar profiles", cert["searches"]["self_similar"]["O_entry_exit_profiles"])
    print("exhaustive", exh_stats)
    print("random", rnd_stats)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
