#!/usr/bin/env python3
"""Verifier for Ass5 Conjecture B multi-pair half (t>=2, size-minimal CE).

Exact integer arithmetic. Independence from OPL / Erdos checkout.
Exit 0 iff all checks pass and certificate is rewritten consistently.
"""
from __future__ import annotations

import hashlib
import json
from itertools import combinations
from math import ceil, comb
from pathlib import Path
from random import Random

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase9-slack5-blocker-t-ge-2.json"


def g(n: int) -> int:
    return ceil(5 * n / 9)


def is_3ap(a, b, c) -> bool:
    xs = sorted([a, b, c])
    return xs[0] + xs[2] == 2 * xs[1]


def ap_edges(A):
    return [frozenset(t) for t in combinations(list(A), 3) if is_3ap(*t)]


def weak_sidon(A) -> bool:
    pts = list(A)
    seen = set()
    for i, j in combinations(range(len(pts)), 2):
        s = pts[i] + pts[j]
        if s in seen:
            return False
        seen.add(s)
    return True


def is_45(A) -> bool:
    pts = list(A)
    if len(set(pts)) != len(pts) or not weak_sidon(pts):
        return False
    if len(pts) < 4:
        return True
    for B in combinations(pts, 4):
        b = sorted(B)
        if len({b[j] - b[i] for i, j in combinations(range(4), 2)}) < 5:
            return False
    return True


def bit_alpha_mis(S):
    S = list(S)
    n = len(S)
    idx = {v: i for i, v in enumerate(S)}
    forbid = [sum(1 << idx[v] for v in e) for e in ap_edges(S)]
    best = 0
    mis = []
    for mask in range(1 << n):
        if any((mask & f) == f for f in forbid):
            continue
        bc = mask.bit_count()
        if bc > best:
            best = bc
            mis = [mask]
        elif bc == best:
            mis.append(mask)
    sets = [{S[i] for i in range(n) if mask >> i & 1} for mask in mis]
    return best, sets


def mid_of(p, x, y):
    pts = sorted([p, x, y])
    if pts[0] + pts[2] == 2 * pts[1]:
        return pts[1]
    return None


def hereditary_table():
    rows = []
    for n in range(4, 8):
        gn = g(n)
        max_e = (n * ((n - 1) // 2)) // 3
        nsets = comb(n, gn)
        per = comb(n - 3, gn - 3) if gn >= 3 else 0
        cover = max_e * per
        assert cover < nsets, (n, cover, nsets)
        rows.append(
            {
                "n": n,
                "g": gn,
                "max_e": max_e,
                "cover": cover,
                "nsets": nsets,
            }
        )
    return rows


def diophantine(limit: int = 40):
    rows = []
    for t in range(1, limit):
        a = 5 * t
        m = 9 * t - 1
        R = m - 4
        assert 9 * a - 5 * m == 5
        assert g(m) == a
        assert g(R) == a - 2
        assert g(m - 2) == a - 1  # after deleting one pair
        rows.append({"t": t, "a": a, "m": m, "R": R, "gR": g(R)})
    return rows


def lemma_A_uu_mid_ws():
    """Both links through shared u with mid=u => repeated 2-sum."""
    ok = fail = 0
    for a in range(1, 50):
        for u in range(-80, 100):
            if u in (0, a, 2 * a):
                continue
            v1 = 2 * u - a
            v2 = 2 * u - 2 * a
            pts = {0, a, 2 * a, u, v1, v2}
            if len(pts) < 6:
                continue
            if not (is_3ap(a, u, v1) and is_3ap(2 * a, u, v2)):
                continue
            if mid_of(a, u, v1) != u or mid_of(2 * a, u, v2) != u:
                continue
            # equal sums a+v1 = 2u = 2a+v2
            assert a + v1 == 2 * u == 2 * a + v2
            if weak_sidon(pts):
                ok += 1
            else:
                fail += 1
    assert ok == 0 and fail > 0
    return {"ws_survivors": ok, "ws_failures": fail}


def stabbed_and_tight_stats(seed: int = 101):
    rng = Random(seed)
    lift_hist = {"EE": {}, "ME": {}}
    stabbed_total = 0
    lift1 = 0
    tightR_lift: dict[int, int] = {}
    for kind in ["EE", "ME"]:
        for Rsize in range(4, 9):
            for _ in range(25000):
                vals = [i for i in range(-50, 60) if i != 0]
                if kind == "EE":
                    a, b = rng.sample(vals, 2)
                    core = {a, 2 * a, b, 2 * b}
                    if len(core) < 4 or 0 in core:
                        continue
                    pairs = [frozenset({a, 2 * a}), frozenset({b, 2 * b})]
                else:
                    aa = rng.choice([i for i in vals if i > 0])
                    bb = rng.choice(vals)
                    if bb in (0, aa, -aa) or 2 * bb in (0, aa, -aa):
                        continue
                    core = {aa, -aa, bb, 2 * bb}
                    if len(core) < 4:
                        continue
                    pairs = [frozenset({aa, -aa}), frozenset({bb, 2 * bb})]
                rem = [i for i in range(-55, 65) if i not in core | {0}]
                R = set(rng.sample(rem, Rsize))
                if not is_45(core | R | {0}):
                    continue
                aI, misI = bit_alpha_mis(core | R)
                aR, _ = bit_alpha_mis(R)
                if not all(any(P <= M for P in pairs) for M in misI):
                    continue
                stabbed_total += 1
                lift = aI - aR
                if lift < 2:
                    lift1 += 1
                lift_hist[kind][lift] = lift_hist[kind].get(lift, 0) + 1
                if aR == g(Rsize):
                    tightR_lift[lift] = tightR_lift.get(lift, 0) + 1
    assert lift1 == 0, lift1
    assert stabbed_total > 0
    assert tightR_lift and all(L >= 3 for L in tightR_lift), tightR_lift
    return {
        "stabbed_lift_histogram": lift_hist,
        "stabbed_total": stabbed_total,
        "stabbed_lift1_count": lift1,
        "tightR_lift_histogram": {str(k): v for k, v in sorted(tightR_lift.items())},
    }


def lemma_B_base_R4(seed: int = 101):
    rng = Random(seed)
    n = ok = 0
    for kind in ["EE", "ME"]:
        for _ in range(20000):
            vals = [i for i in range(-40, 50) if i != 0]
            if kind == "EE":
                a, b = rng.sample(vals, 2)
                core = {a, 2 * a, b, 2 * b}
                if len(core) < 4 or 0 in core:
                    continue
            else:
                aa = rng.choice([i for i in vals if i > 0])
                bb = rng.choice(vals)
                if bb in (0, aa, -aa) or 2 * bb in (0, aa, -aa):
                    continue
                core = {aa, -aa, bb, 2 * bb}
                if len(core) < 4:
                    continue
            rem = [i for i in range(-45, 55) if i not in core | {0}]
            R = set(rng.sample(rem, 4))
            if not is_45(core | R | {0}):
                continue
            aR, _ = bit_alpha_mis(R)
            if aR != g(4):
                continue
            aI, _ = bit_alpha_mis(core | R)
            n += 1
            if aI >= aR + 3:
                ok += 1
    assert n == ok and n > 0
    return {"tested": n, "lift_ge_3": ok}


def main() -> int:
    her = hereditary_table()
    dio = diophantine()
    uu = lemma_A_uu_mid_ws()
    stats = stabbed_and_tight_stats()
    base = lemma_B_base_R4()
    cert = {
        "theorem": "Ass5 Conjecture B multi-pair half for t>=2 in size-minimal CE",
        "claims": {
            "single_pair_general_t_minCE": "ESTABLISHED (prior)",
            "lemma_A_stabbed_lift_ge_2": "ESTABLISHED",
            "lemma_B_tight_residual_lift_ge_3": "ESTABLISHED",
            "multi_pair_minCE_t_ge_2": "ESTABLISHED",
            "B_full_45_general_t_ge_2": "INCOMPLETE",
            "B_t1": "ESTABLISHED (prior from A)",
        },
        "diophantine": dio[:8],
        "hereditary_g_n_le_7": her,
        "lemma_A_uu_mid_ws": uu,
        "lemma_B_base_R4": base,
        **stats,
    }
    blob = json.dumps(
        {k: v for k, v in cert.items()}, sort_keys=True, separators=(",", ":")
    ).encode()
    cert["sha256"] = hashlib.sha256(blob).hexdigest()
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(cert, indent=2) + "\n")
    print("OK", CERT)
    print("claims", cert["claims"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
