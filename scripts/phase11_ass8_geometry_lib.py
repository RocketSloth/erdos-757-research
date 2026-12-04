#!/usr/bin/env python3
"""Phase XI Ass8 — barycentric / geometric representation library.

Exact Fraction arithmetic only. No OPL / Erdos-757-Research checkout.
Windows-compatible (pathlib; no shell-specific paths).
"""
from __future__ import annotations

from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations
from typing import Dict, Iterable, List, Sequence, Tuple

Edge = Tuple[object, object, object]  # (a, mid, c)


def ap_edges(A: Sequence) -> List[Edge]:
    out: List[Edge] = []
    for a, b, c in combinations(A, 3):
        xs = sorted([a, b, c])
        if xs[0] + xs[2] == 2 * xs[1]:
            out.append((xs[0], xs[1], xs[2]))
    return out


def anchors_of(verts: Sequence, edges: Sequence[Edge]):
    mids = {m for _, m, _ in edges}
    return sorted(set(verts) - mids, key=lambda v: (str(type(v)), str(v)))


def digraph_successors(edges: Sequence[Edge]):
    succ = defaultdict(set)
    for a, mid, c in edges:
        succ[mid].add(a)
        succ[mid].add(c)
    return succ


def reachable_from(start, succ, anchors) -> set:
    A = set(anchors)
    seen = {start}
    q = deque([start])
    hit = set()
    while q:
        u = q.popleft()
        if u in A:
            hit.add(u)
            continue
        for w in succ[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return hit


def path_to_anchors(verts, edges, anchors) -> bool:
    succ = digraph_successors(edges)
    A = set(anchors)
    for mid in {m for _, m, _ in edges}:
        if not reachable_from(mid, succ, A):
            return False
    return True


def solve_anchors(verts, edges, anchor_vals: Dict):
    """Unique harmonic extension of anchor values (Ass2/Ass4)."""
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


def barycentric_weights(verts, edges, anchors) -> Dict[object, Dict[object, Fraction]]:
    """λ[v][a] = weight of anchor a at vertex v (unique under AR)."""
    weights = {v: {} for v in verts}
    for a in anchors:
        aval = {b: Fraction(1 if b == a else 0) for b in anchors}
        ext = solve_anchors(verts, edges, aval)
        for v in verts:
            weights[v][a] = ext[v]
    return weights


def reachable_anchor_support(verts, edges, anchors, weights):
    """Return (reachable_anchors[v], numerical_support[v])."""
    succ = digraph_successors(edges)
    A = set(anchors)
    reach = {}
    for v in verts:
        if v in A:
            reach[v] = {v}
        else:
            reach[v] = reachable_from(v, succ, A)
    numerical = {v: {a for a in anchors if weights[v][a] != 0} for v in verts}
    return reach, numerical


def check_convex_combo(verts, edges, anchors, weights):
    """Return list of failure strings; empty ⇒ all dependent verts are convex combos of reachable anchors."""
    succ = digraph_successors(edges)
    A = set(anchors)
    fails = []
    for v in verts:
        wsum = sum(weights[v][a] for a in anchors)
        if wsum != 1:
            fails.append(f"{v}: weight sum {wsum} != 1")
        for a in anchors:
            lam = weights[v][a]
            if lam < 0:
                fails.append(f"{v}: negative weight on {a}: {lam}")
        if v in A:
            for a in anchors:
                expect = Fraction(1 if a == v else 0)
                if weights[v][a] != expect:
                    fails.append(f"anchor {v}: bad Dirac ({weights[v]})")
            continue
        reach = reachable_from(v, succ, A)
        for a in anchors:
            if a not in reach and weights[v][a] != 0:
                fails.append(f"{v}: nonzero weight on unreachable anchor {a}")
            if a in reach and weights[v][a] < 0:
                fails.append(f"{v}: negative on reachable {a}")
        # convex combo of reachable: nonneg + sum 1 already; zeros off support
        if sum(weights[v][a] for a in reach) != 1:
            fails.append(f"{v}: reachable-support weights sum != 1")
    return fails


def midpoint_eqs_on_weights(edges, anchors, weights) -> List[str]:
    fails = []
    for a, mid, c in edges:
        for anc in anchors:
            if 2 * weights[mid][anc] != weights[a][anc] + weights[c][anc]:
                fails.append(
                    f"edge ({a},{mid},{c}) anc {anc}: "
                    f"2*{weights[mid][anc]} != {weights[a][anc]}+{weights[c][anc]}"
                )
    return fails


def embed_barycentric(
    verts, anchors, weights, anchor_positions: Dict[object, Tuple[Fraction, ...]]
) -> Dict[object, Tuple[Fraction, ...]]:
    """Place each vertex at Σ λ_v(a) P_a (exact Fraction coords)."""
    dim = len(next(iter(anchor_positions.values())))
    out = {}
    for v in verts:
        coords = [Fraction(0)] * dim
        for a in anchors:
            lam = weights[v][a]
            pa = anchor_positions[a]
            for d in range(dim):
                coords[d] += lam * pa[d]
        out[v] = tuple(coords)
    return out


def midpoint_eqs_on_points(edges, positions) -> List[str]:
    fails = []
    for a, mid, c in edges:
        pa, pm, pc = positions[a], positions[mid], positions[c]
        for d in range(len(pa)):
            if 2 * pm[d] != pa[d] + pc[d]:
                fails.append(f"geom midpoint fail ({a},{mid},{c}) dim {d}")
    return fails


def simplex_anchor_positions(anchors) -> Dict[object, Tuple[Fraction, ...]]:
    """Standard simplex in R^{p}: e_i basis (affinely independent in hyperplane sum=1)."""
    p = len(anchors)
    out = {}
    for i, a in enumerate(anchors):
        coords = [Fraction(0)] * p
        coords[i] = Fraction(1)
        out[a] = tuple(coords)
    return out


def line_anchor_positions(anchors) -> Dict[object, Tuple[Fraction, ...]]:
    """p=2: place anchors at 0 and 1 on R^1."""
    assert len(anchors) == 2
    a0, a1 = anchors
    return {a0: (Fraction(0),), a1: (Fraction(1),)}


def project_1d(positions, direction: Tuple[Fraction, ...]) -> Dict[object, Fraction]:
    """Linear projection ⟨x, direction⟩ — recovers 1D midpoint labels. Never Euclidean."""
    out = {}
    for v, coords in positions.items():
        assert len(coords) == len(direction)
        out[v] = sum(coords[i] * direction[i] for i in range(len(direction)))
    return out


def vector_sum_identity(weights, anchors, p, q, r, s) -> bool:
    """True iff λ_p+λ_q = λ_r+λ_s componentwise (forced 2-sum)."""
    return all(
        weights[p][a] + weights[q][a] == weights[r][a] + weights[s][a]
        for a in anchors
    )


# --- catalog examples ---

A_BASE = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
PASCH = [0, 4, 7, 8, 9, 14]
SMALL_P3 = [0, 2, 3, 6, 10]


def private_c3():
    verts = ["a", "b", "c", "d", "e", "f"]
    edges = [("a", "b", "c"), ("c", "d", "e"), ("e", "f", "a")]
    return verts, edges


def closed_midpoint_block():
    """Injective μ, no path-to-anchor: 4 verts all midpoints of a K_4^- style block + external anchor.

    Four vertices w,x,y,z with edges making each a midpoint of some triple — classic deficient block.
    Plus disjoint anchor u. Path-to-anchor fails for the block.
    """
    # Midpoint-only C4 orientation that is closed: use 4 edges on {w,x,y,z}
    # Edges: {w,x,y} mid x; {x,y,z} mid y; {y,z,w} mid z; {z,w,x} mid w — each is midpoint.
    verts = ["u", "w", "x", "y", "z"]
    edges = [("w", "x", "y"), ("x", "y", "z"), ("y", "z", "w"), ("z", "w", "x")]
    return verts, edges


EXAMPLES = {
    "A_base": lambda: (A_BASE, ap_edges(A_BASE)),
    "O": lambda: (O, ap_edges(O)),
    "Pasch": lambda: (PASCH, ap_edges(PASCH)),
    "small_p3": lambda: (SMALL_P3, ap_edges(SMALL_P3)),
    "private_C3": private_c3,
    "closed_block": closed_midpoint_block,
}
