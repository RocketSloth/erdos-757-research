# Actual covers explain why the type0 gap disappears

The new available center4 does not repair the original paid selection {7,11,13}. It lets us choose a different zero-cost pair,{4,11} or{4,13}. Each pair gives the same credit2 as the old paid triple. The reason is a concrete exchange in a nine-vertex residual tree, together with a second component where a one-unit payment changes which attachment ports can be covered.

## CM1: component budgets and a conditional exchange lemma

Let a residual hypergraph R have vertex-disjoint connected components R_j. Every residual cover C restricts to a cover C_j of each component,so |C|-tau(R)=sum_j(|C_j|-tau(R_j)),with each summand nonnegative. Internal added pair constraints can only increase the minimum on the components or unions of components containing their vertices. Lower bounds from vertex-disjoint such regions add. This follows by restriction and summation;it does not apply to overlapping regions. The abstract pairs{3,4},{3,5} cost one vertex together,not two separate payments. The checked control explicitly refutes dropping disjointness.

If a fixed outside cover D and a minimum cover M of one component cover all residual edges and all pair constraints for selected recovered centers A,and another minimum cover M' covers the constraints for A union{x} with the same D,then (D union M') union(T minus(A union{x})) is a full cover with one fewer vertex than (D union M) union(T minus A). The proof checks residual edges inside/outside the component and each center-incident edge: centers outside the recovered set cover their own incident edges;recovered centers require their residual pairs hit. Equal local cover sizes make the recovery cost zero. This is a conditional exchange lemma,not a guarantee that such M' exists for arbitrary hosts.

Availability S is only the domain within which a recovered selection A subset S may be chosen. It is distinct from A and from cover vertices. Optional credit maximizes |A|-f(A),where f(A) is the exact extra residual-cover cost;zero-family rank only allows f(A)=0.

## CM2: literal residual components and exact lower bounds

The actual type0 centers in sorted index order are [4,7,11,13,16,20,24,28,35]. The residual has24 connected components,including isolated5 and23. Exhaustive local enumeration independently certifies every component minimum and every minimum cover;their sum is26. The largest component has nine vertices. In particular:

- A={0,1,2,3,6,9,12,15,18},edges012,036,{1,9,12},{2,15,18},has minimum3 and19 minimum covers. The three spoke edges are disjoint,so every minimum chooses exactly one point from each,with at least one of0,1,2 to hit012. No minimum contains both9 and12,or both3 and6.
- B={10,21,30,31,53,54,55,56,100},edges{10,21,31},{30,53,54},{31,55,56},{53,55,100},has unique minimum{31,53}. Adding the internal pair{21,30},activated by center7,makes its minimum3. This is freshly enumerated,not inferred from a single saved cover.
- D={8,22,33,57,58},edges{8,22,33},{33,57,58},has unique minimum{33};E={14,27,47,83,84} similarly has unique minimum{47}. Neither8 nor14 is supported by a minimum of its component. Isolate5 is absent from every minimum residual cover.

All activated pairs for centers4,7,11,13 are retained with literal full-edge indices. Among them,4 requires{3,5};7 requires{6,8} and{21,30};11 requires{9,10};13 requires{12,14}. Other pairs are checked against every supplied full witness;none are silently discarded from feasibility verification.

For the four-center slice write a,b,c,d for recovery of4,7,11,13. The exact cost is

f(a,b,c,d)=b(1+a)+(1-b)cd.

Here is a complete lower-bound proof. The baseline26 always applies. If b=1,the internal B pair forces one extra. If also a=1,the disjoint region U=A union D union{5} must hit{3,5} and{6,8};its unconstrained baseline is4,whereas its constrained minimum is5,with25 minimum covers. Thus a second extra is forced on a region disjoint from B. These local minima are independently checked by complete bounded subset enumeration. If b=0 and c=d=1,a zero-extra cover would have to use B's unique minimum(no10),E's unique minimum(no14),and therefore both9 and12 in a minimum of A,which is impossible. This forces at least one extra. No further lower bound is needed when b=0 and cd=0. Saved feasible covers attain every stated lower bound,independently re-certifying all16 slice minima26+f. Minima outside this slice remain inherited unless separately proved.

## CM3: the paid exchange and zero-cost catch-up

The saved cover for recovered{11,13}(mask12) uses A-cover{0,2,9,12} of size4 and B-cover{31,53} of size2. Recovering7 as well(mask14) changes these to A-cover{2,6,12} of size3 and B-cover{10,30,55} of size3. All other residual-cover vertices stay fixed. The payment moves from A to B:covering10 in B releases the need for9 in A,while6 covers7's core pair. The total residual cover remains27,so the new recovered center gains one unit of credit at zero marginal cost. Exact remove/add sets and every actual pair/full-edge check are recorded.

At availability14={7,11,13},the only Q-attainer is the whole triple,cost1/credit2. Zero-cost maximum selections are{11} and{13},rank1. Once4 is available(mask15),the two zero-cost rank2 selections are{4,11}(mask5) and{4,13}(mask9). From the saved cover for{11},replace0 by3 in A:{0,2,9} becomes{2,3,9};from the cover for{13},the same exchange changes{0,2,12} to{2,3,12}. The outside cover stays fixed and hits all additional pairs for4. Each full cover exchanges center4 for residual vertex3 at equal residual cost26. This instantiates CM1 twice.

Direct enumeration of the16 recertified costs gives Q14=Q15=2,rZ14=1,rZ15=2. All Q/rZ attainers at both availabilities,actual center labels,activated pair constraints,source hashes,tau,cost,credit,residual/full witnesses are preserved. Recovering all four available centers instead has f15=2;this is an explicit control against confusing availability with the selected optimum. The gap disappears by choosing a different selection,not by making the original triple zero-cost.

## CM4: limits, other coalitions and reproducibility

All17 minimal representative coalitions from the pinned factor audit have sole Q-attainer equal to the full coalition,cost1,credit|S|-1,and zero rank|S|-2. Their paid and zero attainers' saved residual/full covers are checked with actual labels/constraints. The literal CM2–CM3 mechanism is verified for type0's coalition14. The other16 do not have this literal four-center context;this neither supplies their component explanation nor rules out an isomorphic or more general port mechanism. No generalization from cost signatures to arithmetic components is made. Their exact checked witnesses and this remaining explanation gap form the next bounded input.

Both implementations inspect the same immutable inputs but share no mathematical code:bit-mask exhaustive local enumeration/explicit component budgets versus named subsets/cardinality enumeration/component reconstruction. They independently check the lower-bound conditions,all16 slice optima,exchanges and all relevant saved covers. Exact argv/interpreter versions,assertions,source-input-proof SHAs,dated exits,raw/LF logs and fresh pinned geometry are retained. Probe sources and recorded replays are preserved.

Prior1764 factor entries/65 factors/8192 envelopes/4322 strict-gap attainer checks/17 minimal coalitions/36864 representative transitions/45 transports/103680 edges/56 labeled minima/96 disappearing edges remain in their pinned artifacts,as do all raw-credit failures,rank classifications and full31-versus-zero-only32 for four other types. Geometry remains exact61 AP edges/maximumT9/fulltau31/originalresidual26/coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb/W2821/ledger5642. Existing coordinator proof/audit is distinct from assigned High/Medium execution,human/scientific review and formal certification. Both assignments,global recovery,prescribed extension,universal300tau<=88n+53m and sharp5/9 remain open.
