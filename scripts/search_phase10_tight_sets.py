#!/usr/bin/env python3
"""Ass5: search induced (4,5) subsets with exact 9α = 5|T| (tight 5/9).

Order: Ma–Tang A_base, self-similar O+φ layers, documented extremals,
targeted realizability probes. No large unrestricted random search.

Exact integer / Fraction arithmetic. Independence from OPL / Erdos checkout.
Empty search ≠ impossibility.
"""
from __future__ import annotations

import hashlib
import json
import time
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import ceil, comb
from pathlib import Path

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data/certificates/phase10-tight-set-search.json"

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
# Terminal indices in O order:
# entry (0,269) = indices 0,10; exit (101,119) = indices 5,7
O_ENTRY = (0, 10)
O_EXIT = (5, 7)
PHI_A = Fraction(18, 269)
PHI_B = 101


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
        diffs = {b[j] - b[i] for i, j in combinations(range(4), 2)}
        if len(diffs) < 5:
            return False
    return True


def bit_alpha_mis(S):
    """Exact α and all MIS via 2^n enumeration."""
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


def alpha_mitm(S):
    """Exact α via signature MITM on cross-edge constraints."""
    S = list(S)
    n = len(S)
    if n == 0:
        return 0
    if n <= 22:
        a, _ = bit_alpha_mis(S)
        return a

    idx = {v: i for i, v in enumerate(S)}
    edges = []
    for e in ap_edges(S):
        bits = 0
        for v in e:
            bits |= 1 << idx[v]
        edges.append(bits)

    mid = n // 2
    Lmask = (1 << mid) - 1
    Rcount = n - mid

    left_edges, right_edges, cross = [], [], []
    for bits in edges:
        lb = bits & Lmask
        rb = bits >> mid
        if rb == 0:
            left_edges.append(lb)
        elif lb == 0:
            right_edges.append(rb)
        else:
            cross.append((lb, rb))

    # Cap: if too many cross edges, fall back to layer-unaware BB on verts
    if len(cross) > 20:
        return alpha_bb_vertex(S, edges)

    left_best: dict[int, int] = defaultdict(lambda: -10**9)
    for lm in range(1 << mid):
        if any((lm & e) == e for e in left_edges):
            continue
        sig = 0
        for i, (lb, _) in enumerate(cross):
            if (lm & lb) == lb:
                sig |= 1 << i
        pc = lm.bit_count()
        if pc > left_best[sig]:
            left_best[sig] = pc

    right_best: dict[int, int] = defaultdict(lambda: -10**9)
    for rm in range(1 << Rcount):
        if any((rm & e) == e for e in right_edges):
            continue
        kill = 0
        for i, (_, rb) in enumerate(cross):
            if (rm & rb) == rb:
                kill |= 1 << i
        pc = rm.bit_count()
        if pc > right_best[kill]:
            right_best[kill] = pc

    best = 0
    r_items = list(right_best.items())
    for s, lp in left_best.items():
        for k, rp in r_items:
            if s & k == 0 and lp + rp > best:
                best = lp + rp
    return best


def alpha_bb_vertex(S, edges=None):
    """Branch-and-bound: exclude a vertex from a living edge."""
    S = list(S)
    n = len(S)
    if edges is None:
        idx = {v: i for i, v in enumerate(S)}
        edges = []
        for e in ap_edges(S):
            bits = 0
            for v in e:
                bits |= 1 << idx[v]
            edges.append(bits)

    # Order edges by size for faster hits
    best = [0]
    # Lower bound: greedy
    greedy_avail = (1 << n) - 1
    greed = 0
    # take vertices that don't complete edges: scan
    for v in range(n):
        bit = 1 << v
        if not (greedy_avail & bit):
            continue
        trial = greed  # noqa — use set accumulation
        pass
    # simple lower: empty
    best[0] = 0

    def rec(avail: int, taken: int):
        if taken + avail.bit_count() <= best[0]:
            return
        ebits = None
        for bits in edges:
            if bits & ~avail == 0:
                ebits = bits
                break
        if ebits is None:
            if taken + avail.bit_count() > best[0]:
                best[0] = taken + avail.bit_count()
            return
        # Branch: drop each vertex of the edge (union of solutions)
        # To reduce overlap, use ordered partition: drop v0; keep v0 drop v1; keep v0 v1 drop v2
        verts = []
        m = ebits
        while m:
            lsb = m & -m
            verts.append(lsb.bit_length() - 1)
            m ^= lsb
        forced_keep_mask = 0
        for j, v in enumerate(verts):
            # drop v, with previous verts of edge forced present
            # forced present: remove them from avail and add to taken, also kill conflicts
            base = avail
            tadd = 0
            ok = True
            for u in verts[:j]:
                ubit = 1 << u
                if not (base & ubit):
                    ok = False
                    break
                base &= ~ubit
                tadd += 1
                # kill partners that complete an edge with u among remaining
                for bits in edges:
                    if bits & ubit and (bits & ~((1 << u) | base | forced_keep_mask)) == 0:
                        # other two bits relative to current knowledge
                        others = bits ^ ubit
                        # if one other is already taken (not in base and not ubit), forbid the last
                        in_taken_side = others & ~base & ~ubit
                        in_avail = others & base
                        if in_taken_side.bit_count() == 1 and in_avail.bit_count() == 1:
                            base &= ~in_avail
                        elif in_taken_side.bit_count() == 2:
                            ok = False
                            break
                if not ok:
                    break
            if not ok:
                continue
            vbit = 1 << v
            if base & vbit:
                rec(base & ~vbit, taken + tadd)
            # for next iteration force-keep v — handled by verts[:j+1]

    rec((1 << n) - 1, 0)
    return best[0]


def alpha_of(S):
    S = list(S)
    if len(S) <= 22:
        a, _ = bit_alpha_mis(S)
        return a
    return alpha_mitm(S)


def phi(x):
    return PHI_B + PHI_A * x


def build_layers(K: int):
    """Return list of layers L_0..L_K as lists of Fractions (each len 11)."""
    layers = []
    cur = [Fraction(v) for v in O]
    layers.append(list(cur))
    for _ in range(K):
        cur = [phi(x) for x in cur]
        layers.append(list(cur))
    return layers


def build_S(K: int):
    seen = {}
    for Li in build_layers(K):
        for x in Li:
            seen[x] = True
    return sorted(seen.keys())


def slack(alpha, n):
    return 9 * alpha - 5 * n


# --- Gadget DP for self-similar induced subsets via deletions ---

O_EDGES = [
    (0, 49, 98),
    (49, 75, 101),
    (49, 83, 117),
    (49, 159, 269),
    (75, 98, 121),
    (75, 117, 159),
    (83, 101, 119),
    (83, 121, 159),
    (117, 119, 121),
]


_GADGET_CACHE: dict[frozenset, list] = {}
_O_E_IDX = None


def gadget_I_add(forbidden_idx: set[int]):
    """Local I_add table for O with some vertex indices forbidden (deleted).

    I_add[s_in][s_out] = max |ind set| consistent with entry/exit states,
    minus |s_in| (entry not double-counted). None if state impossible.
    """
    global _O_E_IDX
    key = frozenset(forbidden_idx)
    if key in _GADGET_CACHE:
        return _GADGET_CACHE[key]

    def state_bits(s):
        return ((s & 1) != 0, (s & 2) != 0)

    if _O_E_IDX is None:
        idx = {v: i for i, v in enumerate(O)}
        _O_E_IDX = [(idx[a], idx[b], idx[c]) for a, b, c in O_EDGES]
    e_idx = _O_E_IDX
    entry = O_ENTRY
    exit_ = O_EXIT

    table = [[None for _ in range(4)] for _ in range(4)]
    force_off = 0
    for i in forbidden_idx:
        force_off |= 1 << i

    for s_in in range(4):
        in_bits = state_bits(s_in)
        bad_in = any(b and ti in forbidden_idx for b, ti in zip(in_bits, entry))
        if bad_in:
            continue
        for s_out in range(4):
            out_bits = state_bits(s_out)
            bad_out = any(b and ti in forbidden_idx for b, ti in zip(out_bits, exit_))
            if bad_out:
                continue
            force_on = 0
            force_off2 = force_off
            for b, ti in zip(in_bits, entry):
                if b:
                    force_on |= 1 << ti
                else:
                    force_off2 |= 1 << ti
            for b, ti in zip(out_bits, exit_):
                if b:
                    force_on |= 1 << ti
                else:
                    force_off2 |= 1 << ti
            if force_on & force_off2:
                continue
            best = -10**9
            free = [i for i in range(11) if not ((force_on | force_off2) >> i & 1)]
            F = len(free)
            in_pc = bin(s_in).count("1")
            for sub in range(1 << F):
                mask = force_on
                for j, vi in enumerate(free):
                    if sub >> j & 1:
                        mask |= 1 << vi
                ok = True
                for a, b, c in e_idx:
                    if (mask >> a & 1) and (mask >> b & 1) and (mask >> c & 1):
                        ok = False
                        break
                if not ok:
                    continue
                pc = mask.bit_count() - in_pc
                if pc > best:
                    best = pc
            if best > -10**9:
                table[s_in][s_out] = best
    _GADGET_CACHE[key] = table
    return table


def alpha_SK_with_deletions(K: int, deleted_global: set):
    """α of S_K minus deleted points, using gadget DP.

    deleted_global: set of Fraction coordinates removed.
    """
    layers = build_layers(K)
    # For each layer, which O-indices are deleted (present in that layer's coords)
    tables = []
    for Li in layers:
        forb = set()
        for i, x in enumerate(Li):
            if x in deleted_global:
                forb.add(i)
        tables.append(gadget_I_add(forb))

    # DP over chain
    # dp[i][s] = max ind in first i layers with exit state s (absolute count)
    NEG = -10**9
    dp = [{s: NEG for s in range(4)} for _ in range(K + 2)]
    # First layer: free entry
    for s_out in range(4):
        best = NEG
        for s_in in range(4):
            add = tables[0][s_in][s_out]
            if add is None:
                continue
            val = add + bin(s_in).count("1")
            if val > best:
                best = val
        dp[1][s_out] = best

    for i in range(1, K + 1):
        for s_out in range(4):
            best = NEG
            for s_in in range(4):
                if dp[i][s_in] <= NEG // 2:
                    continue
                add = tables[i][s_in][s_out]
                if add is None:
                    continue
                # overlap: entry of layer i = exit of layer i-1 = s_in; add already minus |s_in|
                val = dp[i][s_in] + add
                if val > best:
                    best = val
            dp[i + 1][s_out] = best

    return max(dp[K + 1].values())


def fibonacci(n):
    a, b = 1, 1
    out = []
    while len(out) < n:
        out.append(a)
        a, b = b, a + b
    return out


def search_all_size_k(universe, k, label, max_enum=2_000_000, parent_is_45=False):
    """Enumerate k-subsets. If parent_is_45, skip per-subset (4,5) tests (hereditary)."""
    U = list(universe)
    n = len(U)
    c = comb(n, k)
    results = {
        "universe": label,
        "universe_n": n,
        "k": k,
        "binom": c,
        "enumerated": False,
        "checked_45": 0,
        "alpha_hist": {},
        "tight_hits": [],
        "min_alpha": None,
        "max_alpha": None,
        "min_slack": None,
        "parent_is_45": parent_is_45,
    }
    if k % 9 != 0:
        results["skip_reason"] = "k not multiple of 9"
        return results
    if c > max_enum:
        results["skip_reason"] = f"binom={c} > max_enum={max_enum}"
        return results
    results["enumerated"] = True
    target = 5 * (k // 9)
    t0 = time.time()
    for subset in combinations(U, k):
        if not parent_is_45 and not is_45(subset):
            continue
        results["checked_45"] += 1
        al = alpha_of(subset)
        results["alpha_hist"][str(al)] = results["alpha_hist"].get(str(al), 0) + 1
        sl = slack(al, k)
        if results["min_alpha"] is None or al < results["min_alpha"]:
            results["min_alpha"] = al
        if results["max_alpha"] is None or al > results["max_alpha"]:
            results["max_alpha"] = al
        if results["min_slack"] is None or sl < results["min_slack"]:
            results["min_slack"] = sl
        if al == target:
            edges = [tuple(sorted(map(str, e))) for e in ap_edges(subset)]
            hit = {
                "coords": [str(x) for x in sorted(subset)],
                "alpha": al,
                "slack": sl,
                "edges": edges,
            }
            if k <= 18:
                _, mis = bit_alpha_mis(subset)
                hit["mis_count"] = len(mis)
            results["tight_hits"].append(hit)
    results["seconds"] = round(time.time() - t0, 3)
    return results


def delete_r_search_SK(K, target_n, label, verify_parent_45=True):
    """Delete r points from S_K; α via gadget DP. Subsets inherit (4,5) from S_K."""
    SK = build_S(K)
    r = len(SK) - target_n
    assert r >= 0
    c = comb(len(SK), r)
    results = {
        "universe": label,
        "universe_n": len(SK),
        "k": target_n,
        "delete_r": r,
        "binom": c,
        "enumerated": True,
        "checked_45": 0,
        "alpha_hist": {},
        "tight_hits": [],
        "min_alpha": None,
        "max_alpha": None,
        "min_slack": None,
        "method": "gadget_DP_alpha; (4,5) hereditary from S_K",
    }
    target = 5 * (target_n // 9)
    t0 = time.time()
    full_a = alpha_SK_with_deletions(K, set())
    expect = 7 + 5 * K
    results["dp_full_alpha"] = full_a
    results["dp_full_ok"] = full_a == expect
    if verify_parent_45:
        # S0/S1 already checked elsewhere; for large K use bit-exact weak check only if n small
        if len(SK) <= 29:
            results["parent_is_45"] = is_45(SK)
        else:
            # Prefer known small-K certificates; still verify weak Sidon + sample
            results["parent_is_45"] = is_45(SK)
        if not results["parent_is_45"]:
            results["enumerated"] = False
            results["skip_reason"] = "parent S_K failed (4,5)"
            return results
    else:
        results["parent_is_45"] = "assumed"

    for drop in combinations(SK, r):
        deleted = set(drop)
        results["checked_45"] += 1  # hereditary
        al = alpha_SK_with_deletions(K, deleted)
        results["alpha_hist"][str(al)] = results["alpha_hist"].get(str(al), 0) + 1
        sl = slack(al, target_n)
        if results["min_alpha"] is None or al < results["min_alpha"]:
            results["min_alpha"] = al
        if results["max_alpha"] is None or al > results["max_alpha"]:
            results["max_alpha"] = al
        if results["min_slack"] is None or sl < results["min_slack"]:
            results["min_slack"] = sl
        if al == target:
            T = [x for x in SK if x not in deleted]
            edges = [tuple(sorted(map(str, e))) for e in ap_edges(T)]
            hit = {
                "coords": [str(x) for x in sorted(T)],
                "alpha": al,
                "slack": sl,
                "edges": edges,
                "deleted": [str(x) for x in drop],
            }
            results["tight_hits"].append(hit)
    results["seconds"] = round(time.time() - t0, 3)
    return results


def targeted_realizability_size9():
    probes = []
    for drop in combinations(O, 2):
        T = [x for x in O if x not in drop]
        al = alpha_of(T)
        probes.append(
            {
                "tag": f"O_minus_{drop}",
                "n": 9,
                "is_45": is_45(T),
                "alpha": al,
                "tight": is_45(T) and al == 5,
                "slack": slack(al, 9) if is_45(T) else None,
                "m_edges": len(ap_edges(T)),
            }
        )
    # Midpoint-augmentation from a 5-point Sidon seed
    base_sidon = [0, 1, 4, 10, 18]
    pairs = list(combinations(base_sidon, 2))
    added_trials = []
    tight_aug = []
    for chosen in combinations(range(len(pairs)), 4):
        pts = set(base_sidon)
        ok = True
        for ci in chosen:
            a, c = pairs[ci]
            if (a + c) % 2:
                ok = False
                break
            mid = (a + c) // 2
            if mid in pts:
                ok = False
                break
            pts.add(mid)
        if not ok or len(pts) != 9:
            continue
        T = sorted(pts)
        if not is_45(T):
            continue
        al = alpha_of(T)
        rec = {"coords": T, "alpha": al, "tight": al == 5, "edges": len(ap_edges(T))}
        added_trials.append(rec)
        if al == 5:
            tight_aug.append(rec)
    # Also try base [0,2,6,12,20] etc. a few more Sidon seeds
    seeds = [
        [0, 1, 4, 10, 18],
        [0, 1, 4, 9, 15],
        [0, 2, 6, 10, 17],
        [0, 1, 3, 7, 12],
        [0, 1, 4, 6, 13],
    ]
    seed_stats = []
    for seed in seeds:
        pairs = list(combinations(seed, 2))
        n45 = 0
        n_tight = 0
        min_a = None
        for chosen in combinations(range(len(pairs)), 4):
            pts = set(seed)
            ok = True
            for ci in chosen:
                a, c = pairs[ci]
                if (a + c) % 2:
                    ok = False
                    break
                mid = (a + c) // 2
                if mid in pts:
                    ok = False
                    break
                pts.add(mid)
            if not ok or len(pts) != 9:
                continue
            T = sorted(pts)
            if not is_45(T):
                continue
            n45 += 1
            al = alpha_of(T)
            if min_a is None or al < min_a:
                min_a = al
            if al == 5:
                n_tight += 1
                tight_aug.append({"coords": T, "alpha": 5, "seed": seed})
        seed_stats.append(
            {"seed": seed, "n45": n45, "n_tight": n_tight, "min_alpha": min_a}
        )
    return {
        "O_delete2": probes,
        "O_delete2_tight_count": sum(1 for p in probes if p.get("tight")),
        "O_delete2_min_alpha_among_45": min(
            (p["alpha"] for p in probes if p["is_45"]), default=None
        ),
        "midpoint_augmentation_seed_stats": seed_stats,
        "midpoint_tight_hits": tight_aug,
    }


def main():
    t_start = time.time()
    report = {
        "assignment": "phase10-ass5-tight-set-search",
        "note": "Empty search ≠ impossibility. Exact arithmetic. No OPL dependency.",
        "targets": {"sizes": [9, 18, 27, 36], "equality": "9*alpha == 5*|T|"},
        "constructions": {},
        "searches": [],
        "tight_found": [],
        "strengthened_obs": {},
    }

    # Sanity: DP vs closed form / bit alpha on S0,S1
    for K in range(0, 5):
        SK = build_S(K)
        closed = 7 + 5 * K
        dp_a = alpha_SK_with_deletions(K, set())
        entry = {
            "n": len(SK),
            "alpha_closed": closed,
            "alpha_dp": dp_a,
            "dp_matches_closed": dp_a == closed,
            "slack_9a_5n": slack(closed, len(SK)),
            "ratio": f"{closed}/{len(SK)}",
        }
        if len(SK) <= 20:
            bit_a, _ = bit_alpha_mis(SK)
            entry["alpha_bit"] = bit_a
            entry["bit_matches"] = bit_a == closed
            entry["is_45"] = is_45(SK)
        else:
            # (4,5) on large S_K: check (expensive for 47); do up to S3=38
            if len(SK) <= 38:
                entry["is_45"] = is_45(SK)
            else:
                entry["is_45"] = "skipped_n>38"
        report["constructions"][f"S_{K}"] = entry

    ab_al, _ = bit_alpha_mis(A_BASE)
    report["constructions"]["A_base"] = {
        "n": 14,
        "alpha": ab_al,
        "slack_9a_5n": slack(ab_al, 14),
        "is_45": is_45(A_BASE),
        "m_edges": len(ap_edges(A_BASE)),
        "ordinary_g": g(14),
        "floor_plus_1": (5 * 14) // 9 + 1,
    }

    fib_notes = []
    for n in [9, 14, 18, 20, 27]:
        F = fibonacci(n)
        fib_notes.append(
            {
                "n": n,
                "is_45": is_45(F),
                "alpha": alpha_of(F) if n <= 22 else None,
                "note": "GL95 Fib upper-bound example; not (4,5) under Ma–Tang definition here",
            }
        )
    report["constructions"]["fibonacci_probe"] = fib_notes

    print("=== size 9: O delete 2 ===", flush=True)
    report["searches"].append(
        search_all_size_k(O, 9, "O", max_enum=1000, parent_is_45=True)
    )

    print("=== size 9: A_base ===", flush=True)
    report["searches"].append(
        search_all_size_k(A_BASE, 9, "A_base", max_enum=500_000, parent_is_45=True)
    )

    print("=== size 9: S_1 ===", flush=True)
    S1 = build_S(1)
    report["searches"].append(
        search_all_size_k(S1, 9, "S_1", max_enum=200_000, parent_is_45=True)
    )

    print("=== size 9: per-layer in S_2 ===", flush=True)
    layer_hits = []
    for Li_idx, Li in enumerate(build_layers(2)):
        layer_hits.append(
            search_all_size_k(
                Li, 9, f"S2_layer{Li_idx}", max_enum=1000, parent_is_45=True
            )
        )
    report["searches"].append({"structured_per_layer_size9": layer_hits})

    print("=== size 18: S_1 delete 2 (DP) ===", flush=True)
    report["searches"].append(
        delete_r_search_SK(1, 18, "S_1_del2", verify_parent_45=False)
    )

    print("=== size 18: two-layer windows ===", flush=True)
    two_layer = []
    for i in range(0, 3):
        La = build_layers(i + 1)[i]
        Lb = build_layers(i + 1)[i + 1]
        U = sorted(set(La) | set(Lb))
        assert len(U) == 20
        two_layer.append(
            search_all_size_k(
                U, 18, f"layers_{i}_{i+1}", max_enum=1000, parent_is_45=True
            )
        )
    report["searches"].append({"two_layer_del2_size18": two_layer})

    print("=== size 18: nonadjacent L0+L2 nine+nine ===", flush=True)
    # Non-adjacent layers: no cross edges ⇒ α(A9 ∪ B9) = α(A9)+α(B9).
    # Affine copies of O: α-histogram identical to O-delete-2.
    t0 = time.time()
    layer9_hist = {}
    for drop in combinations(O, 2):
        T = [x for x in O if x not in drop]
        al = alpha_of(T)
        layer9_hist[al] = layer9_hist.get(al, 0) + 1
    min_layer9 = min(layer9_hist)
    # Convolution of two identical histograms
    hist18 = {}
    for a, ca in layer9_hist.items():
        for b, cb in layer9_hist.items():
            hist18[str(a + b)] = hist18.get(str(a + b), 0) + ca * cb
    min_a18 = 2 * min_layer9
    report["searches"].append(
        {
            "nonadjacent_9plus9": {
                "method": "α-additivity (no cross-layer edges) + O-delete-2 hist",
                "layer9_alpha_hist": {str(k): v for k, v in layer9_hist.items()},
                "checked_45": sum(layer9_hist.values()) ** 2,
                "alpha_hist": hist18,
                "min_alpha": min_a18,
                "min_slack": slack(min_a18, 18),
                "tight_hits": [],
                "tight_impossible_reason": (
                    f"min α(layer9)={min_layer9} ⇒ min α(9+9)={min_a18} > 10"
                    if min_a18 > 10
                    else None
                ),
                "seconds": round(time.time() - t0, 3),
            }
        }
    )

    print("=== size 27: S_2 delete 2 (DP) ===", flush=True)
    report["searches"].append(
        delete_r_search_SK(2, 27, "S_2_del2", verify_parent_45=False)
    )

    print("=== size 36: S_3 delete 2 (DP) ===", flush=True)
    # Verify S_3 once (n=38)
    print("  verifying is_45(S_3)...", flush=True)
    S3 = build_S(3)
    s3_45 = is_45(S3)
    report["constructions"]["S_3"]["is_45"] = s3_45
    print("  S_3 is_45 =", s3_45, flush=True)
    report["searches"].append(
        delete_r_search_SK(3, 36, "S_3_del2", verify_parent_45=False)
    )

    print("=== size 54: S_5 delete 2 (DP, bonus) ===", flush=True)
    report["searches"].append(
        delete_r_search_SK(5, 54, "S_5_del2_bonus", verify_parent_45=False)
    )

    print("=== targeted realizability size 9 ===", flush=True)
    report["targeted_realizability_size9"] = targeted_realizability_size9()

    # Collect tight hits
    def walk(obj):
        if isinstance(obj, dict):
            if obj.get("tight_hits"):
                for h in obj["tight_hits"]:
                    report["tight_found"].append(h)
            if obj.get("tight") is True and obj.get("coords"):
                report["tight_found"].append(obj)
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for x in obj:
                walk(x)

    walk(report["searches"])
    walk(report.get("targeted_realizability_size9", {}))

    obs = []
    for name, c in report["constructions"].items():
        if not isinstance(c, dict):
            continue
        a = c.get("alpha", c.get("alpha_closed"))
        n = c.get("n")
        if a is None or n is None:
            continue
        obs.append(
            {
                "name": name,
                "n": n,
                "alpha": a,
                "slack": slack(a, n),
                "ordinary_g": g(n),
                "meets_ordinary": a >= g(n),
                "strict_9a_gt_5n": slack(a, n) > 0,
                "floor_plus_1": (5 * n) // 9 + 1,
                "meets_strengthened_floor": a >= (5 * n) // 9 + 1,
            }
        )
    report["strengthened_obs"]["construction_table"] = obs
    report["strengthened_obs"]["equivalence_note"] = (
        "9α>5n ⟺ α ≥ ⌊5n/9⌋+1. Differs from α≥⌈5n/9⌉ iff n≡0 (mod 9), "
        "where it requires α ≥ 5n/9 + 1 (no exact-tight residue-0 sets)."
    )

    # Summarize search mins
    search_summary = []
    for s in report["searches"]:
        if not isinstance(s, dict):
            continue
        if "universe" in s:
            search_summary.append(
                {
                    "universe": s.get("universe"),
                    "k": s.get("k"),
                    "binom": s.get("binom"),
                    "enumerated": s.get("enumerated"),
                    "checked_45": s.get("checked_45"),
                    "alpha_hist": s.get("alpha_hist"),
                    "min_alpha": s.get("min_alpha"),
                    "min_slack": s.get("min_slack"),
                    "n_tight": len(s.get("tight_hits") or []),
                    "seconds": s.get("seconds"),
                    "dp_full_ok": s.get("dp_full_ok"),
                }
            )
    report["search_summary"] = search_summary

    report["summary"] = {
        "tight_sets_found": len(report["tight_found"]),
        "verdict_ass5": (
            "FOUND" if report["tight_found"] else "NOT_FOUND_IN_SEARCHED_FAMILIES"
        ),
        "seconds": round(time.time() - t_start, 3),
    }

    blob = json.dumps(
        {"verdict": report["summary"]["verdict_ass5"], "summary": search_summary},
        sort_keys=True,
        default=str,
    )
    report["certificate_sha256"] = hashlib.sha256(blob.encode()).hexdigest()

    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(report, indent=2, default=str))
    print(json.dumps(report["summary"], indent=2))
    print("search_summary:", json.dumps(search_summary, indent=2, default=str))
    print("certificate:", CERT)
    print("sha256:", report["certificate_sha256"])
    return report


if __name__ == "__main__":
    main()
