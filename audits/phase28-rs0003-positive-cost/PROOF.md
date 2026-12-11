# Positive private-point costs versus zero-family nullity

The free-choice matroid records which private points can be forced at no extra cover cost. It does not give the full cost as its nullity. There is nonetheless an exact interpretation of nullity using maximum matchings, and a sharp factor-two comparison with actual excess. This supplies a bounded local accounting tool; arbitrary omitted-center demands still need their own analysis.

## Input and classification

Existing coordinator proof/audit for RS0003, not assigned-seat execution. PR54 base 2f8f9ddf40091e8d46256c1f6f7f42def79df42a supplies `audits/phase28-rs0003-zero-cost-families/next-positive-cost-inputs.json`, LF765eaa3401b855008ee2586c0512f53f6e6938223053fe3dde962d8cd4c3baf9. All six input pins are checked before recording/replay. General graph statements P1–P3 below have self-contained proofs; the finite audit and separate AI computation are evidence of their implementation, not a substitute for proof, independent human review or formal certification. No novelty claim.

The zero-family matching-matroid identification and its standard Edmonds–Fulkerson attribution are in pinned PR54 PROOF.md. The augmenting-path principle is classical: Claude Berge, *Two Theorems in Graph Theory*, PNAS 43(9),842–844 (1957), DOI10.1073/pnas.43.9.842, Theorem1 on page843. [NAS article archived by NLM](https://pmc.ncbi.nlm.nih.gov/articles/PMC534337/); [primary-paper scan hosted by University of Michigan](https://web.eecs.umich.edu/~pettie/matching/Berge-matching-observations.pdf). Bibliographic metadata and the primary Theorem1 text were checked December11,2026. No paper is redistributed. We prove the needed consequence directly below.

## P1. Exact saturation interpretation (general)

Let J be any finite simple graph, E any eligible subset of its vertices and A a subset of E. Put nu=nu(J), e(A)=nu-nu(J-A), and

    r(A)=max{|B|: B subset A and nu(J-B)=nu},
    q(A)=|A|-r(A).

By PR54, r is rank in the restriction of the dual matching matroid. The identity here needs only the displayed maximum definition:

    q(A) = min{|A intersect V(M)|: M a maximum matching of J}.

Indeed the vertices of A left unmatched by a maximum matching form a zero-cost subset of A, so their number is at most r(A). Conversely a zero-cost subset B of size r(A) is avoided by some maximum matching, which then saturates at most |A|-r(A) vertices of A. Both inequalities give equality. Isolates, empty A, empty eligible ground and empty graph are allowed.

## P2. Sharp comparison (general)

For the same J,E,A,

    ceil(q(A)/2) <= e(A) <= q(A).

Upper bound: choose a maximum matching M attaining P1. Remove every edge incident with A. At most q(A) edges are removed, since M covers exactly q(A) vertices of A. The remaining matching lies in J-A and has at least nu-q(A) edges. Hence e(A)<=q(A).

Lower bound: begin with a maximum matching L of J-A, viewed as a matching in J. If it is not maximum in J, compare with a larger matching N. The symmetric difference is a disjoint union of alternating paths/cycles; because N has more edges, one path has one more N-edge and has both endpoints unmatched by L. Toggling it increases |L| by one, retains every previously saturated vertex, and saturates exactly two new vertices. Repeat until maximum in J. This uses exactly e(A) augmentations. Initially no vertex of A is saturated, so at most 2e(A) are saturated at the end. P1 gives q(A)<=2e(A), as required. This argument does not rely on greedy finding of augmenting paths or finite graph enumeration.

Both bounds are sharp already on J=K2. For A one endpoint, (e,q)=(1,1). For A both endpoints, (e,q)=(1,2). Disjoint copies scale these examples to every positive e. Under the private-point interpretation these are realized by the auxiliary linear 3-uniform two-edge hypergraph {0,1,2},{0,3,4}, with eligible private representatives1,3. Its singletons cost1 and its pair costs1, while pair nullity is2. It is an incidence control, not a new arithmetic host or a source-ledger claim.

## P3. Cover interpretation and limits (general under explicit hypotheses)

For a finite hypergraph H with nonempty edges and point degree at most two, choose one private point from each eligible edge. J is its edge-intersection graph and D(A) is the set of edge-vertices selected by the forced representatives A. The pinned PR53/54 identity gives

    tau(H; A)-tau(H) = nu(J)-nu(J-D(A)).

Therefore P1/P2 apply to the actual cover excess, with q computed on D(A). Distinct edges and private points are necessary for this displayed specialization. Twin private points are not separate matroid elements. A nonprivate point can hit two hyperedges; arbitrary grouped center demands are not a fixed private-point forcing set. Their costs do not follow by relabeling |A| or q. No cover additivity or recovery credit across an unverified host decomposition is asserted.

## P4. Complete finite audit

The finite domain is all20384 forced subsets in the679 literal source component catalogs, including every empty subset. The producer independently re-solves each forced cover by uncovered-edge branching, recomputes maximum zero subsets and rank, and saves explicit covers and maximum free subsets. The separate verifier rebuilds intersection graphs and uses cardinality/weighted matching dynamic programming: it maximizes matching size, then minimizes the number of selected edge-vertices saturated. Every explicit maximum matching is checked, along with P1, both bound slacks, all costs, ranks and free-subset witnesses. No mathematical helper is shared; only immutable-pin/evidence I/O is common.

All9721 old entries of size at most3 are retained. The9346 source-local excess/nullity mismatches and all circuits of sizes1/2/3/4 (667/986/87/4) are recovered. The complete (selected cardinality,excess,nullity) histogram and extremal values are in the checked summary. Positive cost=nullity remains refuted; neither bound is a proposal inferred from finite data.

Adversarial controls exhaust all1100 simple labeled graphs on n=0,1,2,3,4,5 vertices with all33867 vertex subsets; isolates are retained and no symmetry cut is used. The producer enumerates every matching. The separate verifier uses its graph DP and separately reconstructs the zero-family rank. Both sharp K2 controls and their actual maximum matching witnesses are saved. These controls need no arithmetic or degree restrictions because P1/P2 are graph statements.

## P5. Preserved scope and next obligation

Source original1d760097bc64a31928a030d7f1025eeaa0657998,336 hosts/10170 maximumT9 selections,9570 selections on294 realized hosts versus600 on42 graph-only hosts remain fixed. This audit's new computations are component-incidence computations; no new geometry,coordinates or source-wide recovery is claimed. The prior arithmetic chart242/index1 pin, oldR0/augmentedR+,every historical routed/isolate/nonpositive cost,known-optimum dependence,trueT9 and fullledger5642 remain inherited. The existing triple/four-circuit controls and all failed approaches remain preserved.

The universal300tau<=88n+53m, mixed global recovery, prescribed-center extension and sharp5/9 remain open. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra retain their statuses. RS0004 refined E15 equality-family proof is unchanged and does not close global recovery. No own approval,merge,new worker/spending or later phase.

Next remove the private-point hypothesis explicitly: for arbitrary forced residual points F, let B(F) be the hyperedges hit by F. Investigate the exact candidate excess |F|-|B(F)|+nu(J)-nu(J-B(F)) under degree<=2, checking every local singleton/pair with separate covers and matching. Save twin/degree2 controls and distinguish fixed forced points from grouped OR-demands of omitted centers. This is prospective, with exact pins/acceptance criteria in the next-input file; it is not yet used for original-host recovery.
