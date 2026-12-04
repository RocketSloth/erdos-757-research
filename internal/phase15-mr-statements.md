# Phase XV Ass5 — Exact MR1–MR3 statements (from kickoff)

Let \(H\) have \(p=n-m=2\) and \(G=L(H)\). Use established \(\operatorname{def}(G_{\mathrm{res}})\le\lfloor p_{\mathrm{live}}/2\rfloor\).

## MR1

If \(m\) is odd, deleting any single conflict from \(G\) leaves a graph with a perfect matching.

Proposed proof: after deleting one edge, \(p_{\mathrm{live}}\le 3\), so residual deficiency is at most one. The residual graph has even order, so deficiency must be zero.

## MR2

If \(m\) is even, deleting any two conflicts leaves a graph with a perfect matching unless the residual conflict graph consists of two odd-order connected components.

Proposed proof: \(p_{\mathrm{live}}\le 4\). By Tutte–Berge, a positive deficiency in the even-order residual graph is at least two. For any witness set \(U\): \(\operatorname{def}(G_{\mathrm{res}})\le\lfloor(p_{\mathrm{live}}-|U|)/2\rfloor\). A witness for deficiency two therefore requires \(U=\emptyset\). The residual graph must then have two odd components, and the anchor budget allows no further edge-containing component.

## MR3

If the two deleted conflicts share an original vertex of degree exactly two, the residual \(p_{\mathrm{live}}\le 3\) because that original vertex becomes isolated. The residual graph therefore has a perfect matching when \(m\) is even.

Consequently every conflict-graph adjacency labeled by an original degree-two vertex belongs to some perfect matching in the full conflict graph.
