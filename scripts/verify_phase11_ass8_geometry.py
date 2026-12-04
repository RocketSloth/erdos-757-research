#!/usr/bin/env python3
"""Phase XI Ass8.4 — exact certificates for barycentric / geometric representation.

Independence: Fraction arithmetic only; no OPL / Erdos-757-Research checkout.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

from phase11_ass8_geometry_lib import (
    EXAMPLES,
    anchors_of,
    barycentric_weights,
    check_convex_combo,
    closed_midpoint_block,
    embed_barycentric,
    line_anchor_positions,
    midpoint_eqs_on_points,
    midpoint_eqs_on_weights,
    path_to_anchors,
    private_c3,
    project_1d,
    simplex_anchor_positions,
    vector_sum_identity,
)

STORE = Path(__file__).resolve().parents[1]
CERT = STORE / "data" / "certificates" / "phase11-ass8-geometry.json"


def analyze_example(name: str):
    verts, edges = EXAMPLES[name]()
    anchors = anchors_of(verts, edges)
    pta = path_to_anchors(verts, edges, anchors)
    rec = {
        "name": name,
        "n": len(verts),
        "m": len(edges),
        "p": len(anchors),
        "anchors": [str(a) for a in anchors],
        "path_to_anchor": pta,
    }
    if not pta:
        rec["convex_combo"] = "N/A (no unique AR extension)"
        rec["unique_extension"] = False
        # Attempting barycentric_weights should fail (underdetermined)
        try:
            barycentric_weights(verts, edges, anchors)
            rec["unexpected_unique"] = True
        except ValueError as e:
            rec["unique_extension"] = False
            rec["extension_error"] = str(e)
            rec["unexpected_unique"] = False
        return rec

    weights = barycentric_weights(verts, edges, anchors)
    fails = check_convex_combo(verts, edges, anchors, weights)
    mid_w = midpoint_eqs_on_weights(edges, anchors, weights)
    if len(anchors) == 2:
        apos = line_anchor_positions(anchors)
    else:
        apos = simplex_anchor_positions(anchors)
    pos = embed_barycentric(verts, anchors, weights, apos)
    mid_g = midpoint_eqs_on_points(edges, pos)

    # 1D projection: for p=2 use identity; for p>=3 project via sum of coords * anchor labels if numeric
    direction = tuple(Fraction(1 if i == 0 else 0) for i in range(len(next(iter(apos.values())))))
    if len(anchors) == 2:
        direction = (Fraction(1),)
    else:
        # generic direction that separates simplex: (1,2,4,...,2^{p-1})
        direction = tuple(Fraction(2**i) for i in range(len(anchors)))
    proj = project_1d(pos, direction)
    # projected values must satisfy midpoint eqs
    proj_mid_ok = all(
        2 * proj[mid] == proj[a] + proj[c] for a, mid, c in edges
    )
    # projection equals the harmonic extension of projected anchors
    from phase11_ass8_geometry_lib import solve_anchors

    anch_proj = {a: proj[a] for a in anchors}
    ext = solve_anchors(verts, edges, anch_proj)
    proj_matches = all(ext[v] == proj[v] for v in verts)

    rec.update(
        unique_extension=True,
        convex_combo_failures=fails,
        convex_combo_ok=(len(fails) == 0),
        midpoint_weight_failures=mid_w,
        midpoint_weights_ok=(len(mid_w) == 0),
        midpoint_geom_failures=mid_g,
        midpoint_geom_ok=(len(mid_g) == 0),
        projection_midpoint_ok=proj_mid_ok,
        projection_matches_extension=proj_matches,
        all_weights_nonneg=all(
            weights[v][a] >= 0 for v in verts for a in anchors
        ),
        weight_sample={
            str(v): {str(a): str(weights[v][a]) for a in anchors} for v in list(verts)[:6]
        },
    )
    return rec


def test_private_c3_vector_sum():
    verts, edges = private_c3()
    anchors = anchors_of(verts, edges)
    weights = barycentric_weights(verts, edges, anchors)
    forced = vector_sum_identity(weights, anchors, "b", "d", "c", "f")
    apos = simplex_anchor_positions(anchors)
    pos = embed_barycentric(verts, anchors, weights, apos)
    # vector equality in R^p
    vec_eq = all(
        pos["b"][d] + pos["d"][d] == pos["c"][d] + pos["f"][d]
        for d in range(len(anchors))
    )
    # Euclidean distances are NOT the #757 invariant — record a witness that
    # Euclidean equality can diverge from additive 1D structure under a bad metric read.
    # Here: vector-sum collision is the correct forbidden form.
    return {
        "name": "private_C3_vector_sum",
        "forced_weight_2sum_b_d__c_f": forced,
        "forced_vector_2sum_in_embedding": vec_eq,
        "note": "Forbidden form is linear vector-sum equality; do not replace with Euclidean distances",
        "ok": forced and vec_eq,
    }


def test_closed_block_refutes_bare_claim():
    verts, edges = closed_midpoint_block()
    anchors = anchors_of(verts, edges)
    pta = path_to_anchors(verts, edges, anchors)
    assert not pta
    try:
        barycentric_weights(verts, edges, anchors)
        unique = True
        err = None
    except ValueError as e:
        unique = False
        err = str(e)
    return {
        "name": "closed_block_no_path",
        "path_to_anchor": pta,
        "unique_barycentric_extension": unique,
        "error": err,
        "verdict": "convex-combo claim requires path-to-anchor / AR; bare injective μ insufficient",
        "ok": (not pta) and (not unique),
    }


def test_no_euclidean_replacement():
    """Methodology lock: Sidon/(4,5) live in 1D additive structure / projections, not ||·||_2."""
    verts, edges = EXAMPLES["Pasch"]()
    anchors = anchors_of(verts, edges)
    weights = barycentric_weights(verts, edges, anchors)
    # Embed on the line (p=2) then as a bent polyline in R^2 with same 1D labels on x-axis
    apos = line_anchor_positions(anchors)
    pos1 = embed_barycentric(verts, anchors, weights, apos)
    # Lift to R^2 with y = x*(1-x) — Euclidean distances change; additive midpoints on x preserved
    pos2 = {v: (pos1[v][0], pos1[v][0] * (1 - pos1[v][0])) for v in verts}
    mid_x_ok = all(
        2 * pos2[m][0] == pos2[a][0] + pos2[c][0] for a, m, c in edges
    )
    # Euclidean midpoint generally fails in R^2 for the lifted points
    def euc_mid(u, v):
        return tuple((u[d] + v[d]) / 2 for d in range(2))

    euc_mid_all = all(
        euc_mid(pos2[a], pos2[c]) == pos2[m] for a, m, c in edges
    )
    return {
        "name": "no_euclidean_replacement",
        "x_projection_midpoints_ok": mid_x_ok,
        "euclidean_midpoints_in_lift": euc_mid_all,
        "ok": mid_x_ok and (not euc_mid_all),
        "note": "1D projection preserves AP midpoints; Euclidean geometry in the lift does not",
    }


def main():
    results = {
        "date": "2026-12-02",
        "independence": "exact Fraction arithmetic; no OPL checkout",
        "preserved": ["OL-46", "OL-47"],
        "disclaimer": "Visual patterns from Plotly are hypotheses, not proofs",
        "examples": [],
        "special": [],
    }
    all_ok = True
    for name in ("A_base", "O", "Pasch", "small_p3", "private_C3"):
        rec = analyze_example(name)
        results["examples"].append(rec)
        if rec.get("path_to_anchor"):
            ok = (
                rec["convex_combo_ok"]
                and rec["midpoint_weights_ok"]
                and rec["midpoint_geom_ok"]
                and rec["projection_midpoint_ok"]
                and rec["projection_matches_extension"]
                and rec["all_weights_nonneg"]
            )
            rec["ass8_4_ok"] = ok
            all_ok = all_ok and ok
        else:
            rec["ass8_4_ok"] = False
            all_ok = False

    for special in (
        test_private_c3_vector_sum(),
        test_closed_block_refutes_bare_claim(),
        test_no_euclidean_replacement(),
    ):
        results["special"].append(special)
        all_ok = all_ok and special["ok"]

    results["ok"] = all_ok
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({"ok": all_ok, "cert": str(CERT)}, indent=2))
    # also print a short scoreboard
    for rec in results["examples"]:
        print(
            f"  {rec['name']}: pta={rec['path_to_anchor']} "
            f"convex={rec.get('convex_combo_ok')} mid={rec.get('midpoint_geom_ok')} "
            f"proj={rec.get('projection_matches_extension')}"
        )
    for s in results["special"]:
        print(f"  special {s['name']}: ok={s['ok']}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
