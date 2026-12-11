# Complete private-point zero-cost families

For these residual graphs, choosing several individually free points can still cost an extra cover point. The complete family of choices that cost nothing has a standard matroid structure. This gives an exact language for compatibility, but does not make positive cover cost equal matroid nullity or solve simultaneous recovery. The finite source has minimal obstructions of size four as well as the previously recorded triples: checking every triple is insufficient.

## Source and scope

Existing coordinator proof/audit, Phase XXVIII RS0003; no assigned-seat execution or new search. The input at PR53 commit 794c646fdd5dae1c322c9e1e71a82d8f5e899f12 is `audits/phase28-rs0003-all-private-edges/next-zero-cost-families-inputs.json`, LF SHA256 ce47ed41787106b6ef99e991842701eb2b0a4621377d643ff1f0ed0351564929. Its six pins are checked by evidence I/O. Original source 1d760097bc64a31928a030d7f1025eeaa0657998, 336 hosts, 10170 maximum-T9 selections: 9570 selections on 294 realized hosts; 600 on 42 graph-only hosts. No geometry is inferred for graph-only cases.

The standard matching matroid on graph vertices is attributed to Jack Edmonds and D. R. Fulkerson, *Transversals and Matroid Partition*, Journal of Research NBS B 69B(3), 147–153 (1965), DOI 10.6028/jres.069B.016. [Publisher PDF](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf); [NIST bibliographic confirmation](https://nvlpubs.nist.gov/nistpubs/sp958-lide/html/140-144.html). Publisher-indexed Section 1 (page 147), defining graph-node sets saturated by matchings, was checked on December 11, 2026. The direct PDF parser was unavailable; no full-paper or novelty audit is claimed. The self-contained exchange argument below does not depend on an inaccessible proof.

## Z1. Private forcing is matching deletion (general)

Let H be a finite hypergraph with nonempty edges and point degree at most two. J has one vertex per edge of H, adjacent when those edges share a point. Then tau(H)=m(H)-nu(J): a matched adjacent pair can be covered by one shared point and every unmatched edge by any point. Conversely a cover can be reduced to a set of points each responsible for one or two previously uncovered edges; the disjoint responsible pairs give a matching of size at least m-|C|. Isolated points do not affect the argument. In this audit H is also linear and 3-uniform.

For each eligible edge choose exactly one private point, and let A be a subset of these representatives. They lie on distinct edges. Forcing A costs |A| plus the minimum cover of the untouched edges. If D(A) is the corresponding vertex set of J, the exact excess is

    e(A) = nu(J) - nu(J-D(A)).

This is the PR53 deletion law, with its distinct-edge/private-point hypotheses retained. Private twins are alternative names for the same edge, not independent extra elements. The source representative is the least private point of each eligible edge.

## Z2. Zero-cost sets form a matroid (general, standard structure)

For any finite graph J, let F consist of vertex sets A avoided by some maximum matching. Equivalently nu(J-A)=nu(J). Restrict the ground set to any eligible vertex subset E. F contains the empty set and is hereditary. We prove independent-set exchange directly.

Let I,K in F, |I|<|K|. Take maximum matchings M avoiding I and N avoiding K. If M already avoids a j in K minus I, then I+j is free. Otherwise each such j is matched by M and unmatched by N, so is an endpoint of an alternating path in M symmetric-difference N. There is no odd alternating path: it would augment one of the two maximum matchings. Thus each path is even and has its other endpoint x unmatched by M and matched by N. Distinct j give distinct paths and distinct x. If x belongs to I, it lies in I minus K, because N avoids K. Since |K minus I|>|I minus K|, at least one of these paths ends outside I. Toggle M along it. Cardinality is unchanged; j becomes unmatched and only x becomes newly matched. The resulting maximum matching avoids I+j. This proves exchange for every finite graph, independently of the finite census.

Identification: the matching matroid has sets saturable by a matching as independent sets. Any matching can be augmented to a maximum one while retaining every already saturated vertex. Consequently its bases are the vertex sets saturated by maximum matchings. Their complements are the bases of its dual. F is the independent-set family of that dual, restricted to E. Here vertices of J stand for hyperedges of H. This is an application of the standard matching matroid, not a new matroid theorem. A circuit is precisely an inclusion-minimal positive-cost private-point set; its excess is one by the deletion law and minimality. The direct sum over residual components gives the source zero-cost family.

## Z3. Exhaustive finite families and products

The producer uses direct uncovered-edge cover branching. The separate verifier uses maximum-matching dynamic programming on edge-intersection graphs and checks each explicit cover. Only immutable-pin/evidence I/O is shared. All 679 literal component catalogs are retained, with at most nine eligible representatives. Every one of their 20384 subsets is evaluated. All 9721 PR53 entries of size at most three agree. Heredity and all 3398 ordered independent-set exchange pairs with smaller first size are checked, with witness digests. Rank on every subset, every maximal free set, every minimal costly set, and all generating functions are saved.

Local circuit counts by size 1,2,3,4 are 667,986,87,4. The four size-four circuits occur in two catalogs (62 and 72); these are four labeled circuits, not four distinct catalogs. Source-weighted counts are 108540,14436,8472,384. No larger circuit occurs in this finite domain. This is not a bound on circuit size in arbitrary residual graphs.

For each of the 10170 actual source selections, the zero polynomial is the product of its component polynomials. The aggregate number of labeled (source selection, free subset) pairs is 22672834560, including the 10170 empty choices. This is not a number of distinct geometric configurations, minimum covers, or recovery credits. Source rank 17/19/21/23 occurs 3648/4872/1458/192 times. The sum of source basis counts is 49200. Full per-cardinality coefficients are in the certificate summary. Restriction to the old 21 completion-edge domain recovers exactly 1612185600 pairs and all PR53 low-order counts; the PR52 completion-only criterion remains valid.

## Z4. A four-point source circuit, and inherited geometry

Source index 1, injection (0,1,3), choice 29, chart 242 has

    T = {7,22,24,25,26,27,28,29,35}.

In its actual old residual R0, catalog 62 contains the size-four circuit {13,16,19,55}. Every proper subset has zero excess; the full set has excess one. The certificate saves all 16 whole-R0 covers and the verifier proves every forced minimum by matching. The source index and chart are the same existing positive-integer host whose geometry was freshly certified in PR53: its coordinate LF hash is 30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb. No new coordinates are asserted. The prior independent verifier is replayed separately, retaining its full geometry/AP/all-four-set checks and log. The new computation checks the new T and all 16 minima on the actual source incidence. The source already contains the PR53 triple circuit {3,9,15} for another T, also retained exactly. Neither local circuit changes the source weighted ledger.

The augmented graph R+ also has the historical {53,55,100} edge, and must not be confused with R0. This certificate's full families and four-circuit covers describe R0. Original maximum T9, every old cost, root response, true-t dependence, known-optimum assumption and full ledger 5642 remain inherited and explicitly retained. No general recovery charge follows from the count of private choices.

## Z5. Failed positive-cost identification

Matroid rank/nullity describes the free family, not the entire cover-cost function. The linear 3-uniform auxiliary H with edges {0,1,2} and {0,3,4} has tau=1. For private representatives 1 and 3, excesses for empty/singletons/pair are 0,1,1,1. Both elements are loops of the zero-cost matroid; pair nullity is two while excess is one. The producer and separate verifier check this control exactly. Among the 20384 source local subsets, 9346 likewise have excess different from nullity. The auxiliary control is an incidence example, with no new arithmetic or original-source ledger attached.

## Limits and next input

These are a general private-point zero-cost structure proof and a complete finite source audit, supplied for distinct scientific review. Separate AI-authored computation is not independent human review or formal certification. The universal inequality 300 tau <= 88 n + 53 m, mixed global recovery, prescribed-center extension and sharp 5/9 remain open. The historical 9/17 reproduction, unreproduced 9001/17000, conditional 252/475 and conditional Lean algebra keep their earlier statuses. RS0004 refined E15 equality-family proof is unchanged; its global recovery remains open. Next isolate the positive-cost/nullity relation, first by falsification and complete exact comparison, then a self-contained proof if justified. Do not infer costs for arbitrary routed-center demands from private-point matroid ranks.
