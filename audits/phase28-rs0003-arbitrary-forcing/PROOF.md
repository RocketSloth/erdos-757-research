# Arbitrary forced residual points and grouped demands

Forcing a point shared by two edges can cover both at once; forcing two private twins can pay twice for hitting just one edge. The private-point deletion loss therefore needs an exact correction when arbitrary points are allowed. The corrected formula is elementary and applies to every forced set under point degree at most two. Grouped demands require a separate minimum over choices; forcing every available endpoint can overcharge even a six-point example.

## Source and classification

Existing coordinator bounded proof/audit,Phase XXVIII RS0003,not assigned-seat execution. Base1e03497641001ccde595aa82e0ada159cb1c9d53 supplies `audits/phase28-rs0003-positive-cost/next-arbitrary-forcing-inputs.json`,LF6d42db775518c0fc92f67b598e3b710f5ab5950fab465a7b7858874dce1a260e. All six immutable input pins are checked in evidence I/O. AF1–AF3 are self-contained general elementary identities with hypotheses;AF4 is complete finite evidence. These are supplied for distinct scientific review,not independent human review or formal certification. No novelty claim.

## AF1. Forced-cover deletion (general)

Let H=(V,E) be a finite hypergraph with nonempty edges,and F subset V. Write tau(H;F) for the smallest cover cardinality among covers containing F,and B(F)={e in E:e intersects F}. Delete the hit edges B(F) and the already chosen points F;call the remaining hypergraph H_F. Then

    tau(H;F)=|F|+tau(H_F).

A cover containing F restricts outside F to a cover of every untouched edge,so its size is at least the right side. Conversely adjoining F to a minimum cover of H_F covers every original edge. This works for arbitrary degrees,edge sizes,isolates,twins and every forced-set size. It is not a conclusion about an unspecified routed-center demand.

## AF2. Corrected matching identity (general for degree<=2)

Assume every point has degree at most two. Let J be the edge-intersection graph of H,with a graph vertex for each hyperedge;use B(F) for the corresponding graph-vertex subset as well. The degree-two cover identity tau(H)=m-nu(J),proved in pinned PR54/55,is retained with its nonempty-edge hypothesis. H_F has m-|B(F)| edges and intersection graph J-B(F). Thus AF1 gives

    tau(H;F)-tau(H)=|F|-|B(F)|+nu(J)-nu(J-B(F)).

The correction is |F|-|B(F)|. It is zero for one private point from each of distinct edges,which recovers the earlier private-point law. It is positive for redundant private-twin forcing and isolated forced points,and can be negative when one point hits two edges. The final excess is always nonnegative;the matching loss alone is not the excess for arbitrary F. No new external matching theorem is used:the self-contained degree-two cover reduction is already pinned,with standard matching attribution preserved in PR54/55.

Literal controls: H with edges {0,1,2},{0,3,4} has tau1. For F={0},B has size2,matching loss1 and correction-1,so excess0. For a one-edge H={0,1,2},forcing twins F={1,2} has loss0,correction1 and excess1. An isolated forced point has B empty and excess1. These are incidence controls,not asserted arithmetic/full-source hosts. PR55's private-point nullity bounds must not be reused by relabeling arbitrary point sets as graph-vertex sets.

## AF3. Grouped OR-demands are a choice envelope (general)

Let Gamma be a finite family of nonempty subsets of V,and let tau(H;Gamma) minimize cover size subject to meeting each group. For every choice function x selecting one member x(G) of each G in Gamma,set F_x={x(G):G in Gamma};repeated choices are counted once. Then

    tau(H;Gamma)=min_x tau(H;F_x).

A feasible grouped cover contains at least one such F_x;conversely every cover containing some F_x meets all groups. This exact minimum is not the cost of forcing the union of all groups,nor the sum of costs of individual groups. Empty Gamma means the unique empty choice. The identity gives no polynomial algorithm or compatibility guarantee;choices may couple components.

The saved residual control is H with disjoint triples {0,1,2},{3,4,5},tau2,and four pair groups {0,3},{0,4},{1,3},{1,4}. Every proper subfamily has a size2 cover;all four require size3. For a proper subfamily at least one of the four groups is absent:take one point from {0,1} and one from {3,4} whose uniquely missed pair is that absent group. For all four,any size2 cover must take one point per residual triple;points2 or5 cannot help the groups,and choosing one point from each of {0,1}/{3,4} always misses its complementary group. Three points suffice. Forcing the full group union {0,1,3,4} instead requires4 points. All16 subfamily minima and witnesses are independently checked. This is an auxiliary residual-constraint example,not an original-source center-extension/arithmetic/maximumT9 or ledger claim.

## AF4. Complete finite domain and independent checks

All679 literal original source component catalogs are preserved. On actual vertices,including isolates,we check every forced set of size0,1,2:29136 cases. The largest catalog has27 points. The producer uses direct uncovered-edge cover branching and saves explicit covers,hit-edge maps,correction,excess and matching-loss values derived from residual cover minima. The separate verifier rebuilds edge-intersection matching tables independently and checks the exact minima,each explicit cover and every map/count. All6045 earlier private empty/single/pair entries are recovered exactly. Complete excess/correction/forced-degree histograms and the count of failures of the uncorrected shortcut are saved in the checked summary.

Small adversarial controls exhaust every labeled linear3-uniform point-degree<=2 hypergraph on0..6 vertices,including isolated points and empty edge sets,with every forced set of size<=2. Completeness:3m<=2n limits m to floor(2n/3);the producer enumerates all triple combinations up to that cap and filters degree/linearity. The separate verifier uses binary include/exclude traversal with degree/linearity pruning to reconstruct the complete labeled domain,then brute-forces all point covers as well as checking matching minima. No symmetry quotient or arithmetic filter is used. Numerical counts are in certificates/summary. Only immutable-pin/evidence I/O is shared;no earlier mathematical helper is imported.

## AF5. Limits and precise next task

Original source1d760097bc64a31928a030d7f1025eeaa0657998,336 hosts/10170 maximumT9 choices,9570 selections on294 realized hosts versus600 on42 graph-only hosts remain inherited. New computations are component-incidence computations;no new geometry or coordinates are claimed. OldR0/augmentedR+,all previous triple/four-circuit failures,private nullity mismatch,every routed/isolate/nonpositive cost,known-optimum dependence,original maximumT9 and fullledger5642 remain preserved. The universal300tau<=88n+53m,mixed global recovery,prescribed extension,sharp5/9 and both assignments stay open. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra keep their earlier statuses;RS0004 refined E15 family proof is unchanged.

Next use grouped constraints directly on one existing pinned arithmetic H+101-point host,index1/injection013/chart242,and its saved T={5,7,10,14,17,20,22,25,29}. For all512 omitted-center subsets S of T,build each incident attachment-pair demand literally and compute its minimum residual cover without forcing their unions. Check the exact full-host recovery identity and all costs against true maximumT9,tauH31,tauR+26,k4/W2821/fullledger5642. This finite nine-center cube is prospective;it cannot prove host-wide recovery or the universal inequality. Adding grouped constraints can raise point degrees above two,so matching deletion alone cannot certify their minima. Independent exact cover methods are required by the next-input acceptance criteria.
