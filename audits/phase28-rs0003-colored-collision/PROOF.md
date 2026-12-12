# Equal cost arrays can conceal different selected-center models

The two saved choices T34 and T44 have exactly the same 512 ordered activation costs, yet no automorphism of their common hypergraph carries one selected set to the other. The obstruction is visible near a single degree-one point. This is a finite structural result about the existing host, with a general invariant proof; it does not settle a recovery or density conjecture.

## CC1: a general invariant

Let H=(V,E) be a finite simple hypergraph, d(v)=|{e in E:v in e}|, and

P(H)={v:d(v)=3 and some e containing v contains a distinct u with d(u)=1}.

A hypergraph isomorphism f:V→V' induces a bijection of incident edges at v and f(v), hence d(f(v))=d(v). It also preserves membership of two distinct vertices in a common edge. Therefore f(P(H))=P(H'). If f also carries the distinguished set T onto T', it restricts to a bijection between T∩P(H) and T'∩P(H'). In particular, unequal cardinalities prohibit any such colored isomorphism. This argument quantifies over every bijection; no search limit or enumeration of an automorphism group is involved. The converse is not asserted.

## CC2: the pinned finite obstruction

Use the literal 101-point, 61-edge hypergraph in the pinned all-maximum-cubes source, with vertex labels 0 through 100. Direct incidence counting and a separate bipartite incidence-graph construction both yield P(H)={29}. The incident edge indices and literal edges at 29 are

- 10: [21,4,29],
- 55: [29,32,95],
- 59: [29,98,99].

Vertex 99 has degree one. The certificate records every vertex's degree, all qualifying incident edges and the full edge list, so uniqueness is checked over all 101 vertices. Thus every automorphism of H fixes 29.

T34={7,22,24,25,26,27,28,29,35}; T44={11,21,24,25,26,27,28,32,35}. Their intersections with P(H) are {29} and the empty set. CC1 proves that (H,T34) and (H,T44) are not isomorphic as hypergraphs with a distinguished selected set. The uncolored host is the same H in both models. No claim about the complete automorphism group or affine coordinate symmetries is needed.

## CC3: preserving the equal-cost comparison

The two implementations separately reconstruct both literal residuals and all attachment maps, then all 512 activation systems per model. They verify each saved residual and full cover, canonical inclusion-minimal constraint fingerprint, cost=τ−28, credit=|S|−cost, baseline 28 and k=6. The 512 paired τ/cost/credit arrays are equal. Exact minimum values are inherited from the pinned earlier lower/upper-bound certificates, not re-optimized here. Fingerprints and upper witnesses alone would not prove optimality.

It follows that equality of the ordered activation-cost function does not imply colored-hypergraph isomorphism, even for two maximum selected sets in this one host. Prior 18 exhibited-subgroup orbits and 17 ordered cost signatures remain different classifications. This obstruction settles the previously open T34/T44 full colored-isomorphism question only. It neither determines the full orbit partition of all 45 choices nor creates a new arithmetic host.

## CC4: controls and scope

Reversing all 101 vertex labels transports P and both selected counts exactly, testing label invariance. A separate 2-uniform control compares a six-cycle with two disjoint triangles: both have P empty, but their component counts are one and two, so they are not isomorphic. This demonstrates why equal P counts alone cannot certify isomorphism. These controls are graph-only and are not claimed as arithmetic hosts.

Fresh pinned geometry, assertions, exact commands, source/proof hashes, interpreter versions, timestamps, exits and raw/LF output hashes accompany both runs. The original coordinate hash, maximum T=9, full τ=31, original residual τ=26, W=2821 and ledger 5642 are preserved. Existing coordinator proof/audit and separate AI implementations are distinct from independent human review and formal certification. Both assignments and universal recovery/weighted density/sharp 5/9 remain open.
