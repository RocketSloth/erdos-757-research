#!/usr/bin/env python3
"""Phase XI Ass8.3 — lightweight Plotly viz (Windows-compatible).

Modes:
  structural  — 3D hypergraph layout (topology of mid→endpoint bolts)
  geometric   — exact barycentric embedding (anchors on simplex / line)

Options (Ass8.3):
  --mode {structural,geometric}
  --example {A_base,O,Pasch,small_p3,private_C3}
  --triangles / --no-triangles   draw hyperedges as filled triangles
  --spokes / --no-spokes         draw mid→endpoint segments
  --labels / --no-labels
  --out PATH.html                offline HTML (plotly.js bundled)

Disclaimer: visual patterns are hypotheses, not proofs.
Exact math lives in verify_phase11_ass8_geometry.py + the Ass8 audit.

Do NOT interpret Euclidean lengths in the plot as Sidon / (4,5) distances.
"""
from __future__ import annotations

import argparse
import math
from fractions import Fraction
from pathlib import Path

import plotly.graph_objects as go

from phase11_ass8_geometry_lib import (
    EXAMPLES,
    anchors_of,
    barycentric_weights,
    embed_barycentric,
    line_anchor_positions,
    path_to_anchors,
    simplex_anchor_positions,
)

STORE = Path(__file__).resolve().parents[1]
DEFAULT_OUT = STORE / "media" / "ass8-anchor-viz.html"


def _f(x: Fraction) -> float:
    return float(x)


def structural_layout(verts, edges, anchors):
    """Layered 3D layout: anchors on a circle at z=1; midpoints below by BFS depth."""
    from collections import defaultdict, deque

    succ = defaultdict(set)
    pred = defaultdict(set)
    for a, mid, c in edges:
        succ[mid].add(a)
        succ[mid].add(c)
        pred[a].add(mid)
        pred[c].add(mid)

    A = list(anchors)
    p = max(len(A), 1)
    pos = {}
    for i, a in enumerate(A):
        ang = 2 * math.pi * i / p
        pos[a] = (math.cos(ang), math.sin(ang), 1.0)

    # depth = longest path to an anchor (cap)
    depth = {a: 0 for a in A}
    changed = True
    mids = [m for _, m, _ in edges]
    guard = 0
    while changed and guard < len(verts) + 2:
        changed = False
        guard += 1
        for mid in mids:
            outs = list(succ[mid])
            if not outs:
                continue
            d = 1 + max(depth.get(u, 0) for u in outs)
            if depth.get(mid, -1) != d:
                depth[mid] = d
                changed = True

    # place midpoints on circles by depth
    by_depth = defaultdict(list)
    for mid in mids:
        by_depth[depth.get(mid, 1)].append(mid)
    for d, group in by_depth.items():
        g = len(group)
        z = max(0.0, 1.0 - 0.35 * d)
        r = 0.55 + 0.15 * d
        for i, mid in enumerate(sorted(group, key=str)):
            ang = 2 * math.pi * i / max(g, 1) + 0.2 * d
            pos[mid] = (r * math.cos(ang), r * math.sin(ang), z)

    for v in verts:
        if v not in pos:
            pos[v] = (0.0, 0.0, 0.0)
    return pos


def geometric_layout(verts, edges, anchors, weights):
    if len(anchors) == 2:
        apos = line_anchor_positions(anchors)
        pos1 = embed_barycentric(verts, anchors, weights, apos)
        # place on x-axis in R^3; slight z-jitter unused — keep exact on line
        return {v: (_f(pos1[v][0]), 0.0, 0.0) for v in verts}
    apos = simplex_anchor_positions(anchors)
    pos_hi = embed_barycentric(verts, anchors, weights, apos)
    p = len(anchors)
    # Map standard simplex R^p → R^3 via first three barycentric coords
    # (or equilateral embedding for p=3)
    if p == 3:
        # equilateral triangle in xy-plane
        tri = [
            (0.0, 0.0, 0.0),
            (1.0, 0.0, 0.0),
            (0.5, math.sqrt(3) / 2, 0.0),
        ]
        out = {}
        for v in verts:
            lam = [weights[v][a] for a in anchors]
            x = sum(_f(lam[i]) * tri[i][0] for i in range(3))
            y = sum(_f(lam[i]) * tri[i][1] for i in range(3))
            out[v] = (x, y, 0.0)
        return out
    # p>=4: use first 3 orthonormal directions in affine hyperplane
    out = {}
    for v in verts:
        coords = pos_hi[v]
        # drop last coord (affine dependence) and take first 3
        xs = [_f(c) for c in coords[:3]]
        while len(xs) < 3:
            xs.append(0.0)
        out[v] = (xs[0], xs[1], xs[2])
    return out


def build_figure(
    name: str,
    mode: str,
    triangles: bool,
    spokes: bool,
    labels: bool,
):
    verts, edges = EXAMPLES[name]()
    anchors = anchors_of(verts, edges)
    Aset = set(anchors)
    pta = path_to_anchors(verts, edges, anchors)

    weights = None
    if pta:
        weights = barycentric_weights(verts, edges, anchors)

    if mode == "geometric":
        if not pta:
            raise SystemExit(
                f"example {name!r} has no path-to-anchor; geometric mode needs AR"
            )
        pos = geometric_layout(verts, edges, anchors, weights)
        title = f"Ass8 geometric (exact barycentric) — {name}"
    else:
        pos = structural_layout(verts, edges, anchors)
        title = f"Ass8 structural 3D hypergraph — {name}"

    fig = go.Figure()

    # vertices
    ax = [pos[a][0] for a in anchors]
    ay = [pos[a][1] for a in anchors]
    az = [pos[a][2] for a in anchors]
    fig.add_trace(
        go.Scatter3d(
            x=ax,
            y=ay,
            z=az,
            mode="markers+text" if labels else "markers",
            text=[str(a) for a in anchors] if labels else None,
            textposition="top center",
            name="anchors",
            marker=dict(size=8, symbol="diamond", color="#c45c26"),
        )
    )
    mids = sorted({m for _, m, _ in edges}, key=str)
    mx = [pos[m][0] for m in mids]
    my = [pos[m][1] for m in mids]
    mz = [pos[m][2] for m in mids]
    fig.add_trace(
        go.Scatter3d(
            x=mx,
            y=my,
            z=mz,
            mode="markers+text" if labels else "markers",
            text=[str(m) for m in mids] if labels else None,
            textposition="top center",
            name="midpoints",
            marker=dict(size=5, color="#2f5d8c"),
        )
    )

    if spokes:
        xs, ys, zs = [], [], []
        for a, mid, c in edges:
            for u in (a, c):
                xs += [pos[mid][0], pos[u][0], None]
                ys += [pos[mid][1], pos[u][1], None]
                zs += [pos[mid][2], pos[u][2], None]
        fig.add_trace(
            go.Scatter3d(
                x=xs,
                y=ys,
                z=zs,
                mode="lines",
                name="mid→ends",
                line=dict(color="#888888", width=2),
                hoverinfo="skip",
            )
        )

    if triangles:
        for a, mid, c in edges:
            # mesh3d single triangle
            fig.add_trace(
                go.Mesh3d(
                    x=[pos[a][0], pos[mid][0], pos[c][0]],
                    y=[pos[a][1], pos[mid][1], pos[c][1]],
                    z=[pos[a][2], pos[mid][2], pos[c][2]],
                    i=[0],
                    j=[1],
                    k=[2],
                    opacity=0.18,
                    color="#6b8f71",
                    name=f"edge {a}-{mid}-{c}",
                    showlegend=False,
                    hoverinfo="skip",
                )
            )

    fig.update_layout(
        title=dict(
            text=(
                f"{title}<br><sup>Visual patterns = hypotheses, not proofs. "
                "Do not read Euclidean lengths as Sidon distances.</sup>"
            ),
            font=dict(size=14),
        ),
        scene=dict(
            xaxis_title="x",
            yaxis_title="y",
            zaxis_title="z",
            aspectmode="data",
        ),
        margin=dict(l=0, r=0, t=80, b=0),
        legend=dict(x=0.02, y=0.98),
        annotations=[
            dict(
                text=(
                    f"n={len(verts)} m={len(edges)} p={len(anchors)} "
                    f"path_to_anchor={pta} mode={mode}"
                ),
                showarrow=False,
                xref="paper",
                yref="paper",
                x=0.0,
                y=0.0,
                align="left",
            )
        ],
    )
    return fig


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Ass8 Plotly anchor / AP-hypergraph viz")
    p.add_argument(
        "--mode",
        choices=("structural", "geometric"),
        default="geometric",
        help="structural 3D hypergraph vs exact barycentric geometry",
    )
    p.add_argument(
        "--example",
        choices=sorted(k for k in EXAMPLES if k != "closed_block"),
        default="Pasch",
    )
    p.add_argument("--triangles", dest="triangles", action="store_true", default=True)
    p.add_argument("--no-triangles", dest="triangles", action="store_false")
    p.add_argument("--spokes", dest="spokes", action="store_true", default=True)
    p.add_argument("--no-spokes", dest="spokes", action="store_false")
    p.add_argument("--labels", dest="labels", action="store_true", default=True)
    p.add_argument("--no-labels", dest="labels", action="store_false")
    p.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="output HTML path (plotly offline)",
    )
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    fig = build_figure(
        args.example, args.mode, args.triangles, args.spokes, args.labels
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    # include_plotlyjs=True ⇒ single-file Windows-friendly HTML
    fig.write_html(str(args.out), include_plotlyjs=True, full_html=True)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
