# Two sibling type35 free-center paid triples

# Two sibling triples share the same extra point

In the already pinned type35 residual,centers16 and20 each behave like the earlier center13:each can be recovered for free on its own,but cannot be recovered for free together with11. Adding21 lets each triple share one extra point10. The two new literal checks complete a three-member finite family. This is proof pending distinct audit and exact finite evidence,not a statement about arbitrary hosts.

## ST1: conditional criterion,with all hypotheses

Let f be a nonnegative,normalized,monotone integer excess function on subsets of three distinct centers x,y,z. Suppose f(x)=f(y)=0,f(xy)>=1,f(z)>=1,and f(xyz)<=1. Monotonicity and integrality imply costs in order empty,x,y,xy,z,xz,yz,xyz equal0,0,0,1,1,1,1,1. Define Q(A)=max over B subset A of |B|-f(B),and rZ(A)=max over zero-cost B subset A of |B|. At the full triple Q=2,attained only by xyz,and rZ=1,attained by x,y. Every proper availability has Q=rZ:empty0,singletons x,y1,z0,and every pair1. Full attainers,including ties on proper availabilities,are explicitly enumerated in certificates.jsonl. Removing any center removes this gap,so the triple is minimal for this optional-credit-versus-zero-rank obstruction. This conclusion uses every stated hypothesis;individual recoverability alone is insufficient.

For a residual edge family R,define f(B)=tau(R plus all incident attachment pairs of B)-tau(R). This satisfies the stated normalization,integrality,nonnegativity and monotonicity. The following literal lower/upper certificates establish the remaining hypotheses separately for each sibling.

## ST2: literal lower obstructions

T35 is8,11,13,16,20,21,28,32,35. The residual has24 connected components,including isolates,and minimum25. Each component record gives every vertex/edge,a minimum cover and a same-cardinality disjoint-edge packing. Pairwise disjoint edges require different cover vertices,so these are exact lower certificates without reliance on matching formulas or imported minima. Their sum proves25. The19vertex core is0,1,2,3,4,5,6,9,10,12,15,18,24,38,40,65,66,69,70,with minimum5.

For (y,p,a)=(16,15,17) or(20,18,19),a minimum cannot contain10:forcing10 in this core leaves five disjoint edges avoiding10,so requires at least6. Nor can a minimum contain a:its five-vertex residual component has minimum1,and an edge avoiding a forces a second point. These components are17,26,45,79,80 or19,25,43,75,76,respectively. Thus recovering both11 and y without excess would require9 from pair9,10 and p from pair p,a. In the core,four disjoint edges avoiding both9,p give a forced lower bound2+4=6>5. Explicit packings and source edge indices for each query are retained;no core automorphism is assumed. This proves f(11,y)>=1.

Likewise forcing7 raises its component minimum1 to2. With10 also unsupported at baseline,recovering21 requires30 and31 from pairs7,30 and10,31. In component30,31,53,54,55,56,100,the baseline is2;the edge53,55,100 avoids both forced vertices,so the forced lower bound is3. Hence f(21)>=1. All ten forced queries are also independently solved with unit forcing constraints,not inferred from a finite table alone.

## ST3: simultaneous upper covers and actual labels

Free11 and free y have separately checked size25 residual witnesses. Starting from the saved free-y witness,replace path points31,53 by30,55;both path covers have size2 and every residual edge remains hit. The resulting prepared cover still has size25 and contains core port p. It misses precisely pairs9,10 and10,31 among the nine demands of11,y,21. Add10. The resulting cover has size26,agrees exactly with the saved triple witness,and hits all nine demands as follows:

| y | pairs for11 | hits | pairs for y | hits | pairs for21 | hits |
|---|---|---|---|---|---|---|
|16|9,10;22,34;23,37|10;34;37|15,17;25,42;27,48|15;42;48|4,29;7,30;10,31|29;30;10|
|20|9,10;22,34;23,37|10;34;37|18,19;26,46;27,49|18;46;49|4,29;7,30;10,31|29;30;10|

Every named hit is asserted to be an actual endpoint by both mathematical implementations. Literal full edges,residual constraints,actual center selections,source constraint hashes,tau/cost/credit,full covers and all attainers are retained. Slices are0,2,8,10,32,34,40,42 and0,2,16,18,32,34,48,50,each with costs0,0,0,1,1,1,1,1. These16 comparison occurrences contain12 distinct minima,8 distinct entries beyond the earlier triple38 slice. At42/50 the triple is the sole Q2 attainer;the rZ1 attainers are2,8 or2,16. Four exact same-cost exchanges per sibling record added/removed physical vertices and credit gains.

Three failed actual covers per sibling are preserved:adding10 without the path swap misses7,30;using the wrong free11 baseline with that swap misses p,a;the z-only cover misses9,10 and p,a. Each remains a residual cover but fails the activated triple constraints. These controls show why compatibility of the entire witness matters.

## ST4: finite family,independence and limits

Together with the pinned earlier triple38,this supplies the three literal instances(y,p,a)=(13,12,14),(16,15,17),(20,18,19). Each satisfies ST1 under x=11,z=21,using its own literal component/packing/primal checks;there is no assumption of a symmetry or arbitrary parameter extension. The producer builds components by set closure and enumerates disjoint-edge packings. The separate verifier rebuilds them by named union-find,checks every physical certificate,and solves all component/forcing/full slice minima using an exact hitting-set recurrence with connected splitting. No mathematical producer code is imported by the verifier;shared I/O only validates pins and records evidence. Assertions and the explicit finite resource bound remain enabled.

Fresh source-pinned geometry,isolated record/default replays,versions/exact commands/SHAs/dated exits/raw and LF logs are retained. This contributes exactly two additional minimal coalition mechanisms;the remaining eight representative mechanisms are prospective. Prior FT1-FT4,paid-pair and type14 triple controls,type0 catch-up and all failed approaches remain preserved. PR79's original P2 endpoint correction remains pending distinct review;this work does not self-resolve it.

This is existing-coordinator proof/audit,not execution by the unattested assigned High/Medium seats. Geometry is the existing H+101,index1/injection013/chart242:61 AP edges,4082925 quadruples,true maximumT9,tauH31,original saved residual26,W2821/full ledger5642. The full host is not asserted Sidon;only unequal-index pair sums are distinct. Finite evidence,conditional proof,AI audit,independent human review and formal certification remain distinct. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open. No automatic merge,own approval,access retry,new worker/model/spending or later phase is authorized by this artifact.


Execution summary: {"W": 2821, "availability_occurrences": 16, "comparison_occurrences": 16, "component_occurrences": 48, "distinct_recertified_minima": 12, "edge_subset_candidates": 1916, "exact_exchanges": 8, "family_scope": "three checked literal instances of FT1;no core automorphism or arbitrary-host assertion", "finite_family_core_ports": [12, 15, 18], "finite_family_free_centers": [13, 16, 20], "forced_queries": 10, "full_ledger": 5642, "full_tau": 31, "kind": "combined_summary", "maximumT": 9, "new_distinct_minima": 8, "new_minimal_coalition_mechanisms": 2, "other_component_explanations_open": 8, "packing_certificates": 58, "retained_failed_covers": 6, "siblings": 2}

Independent methods: [{"algorithm": "named union-find/primal-packing proof checker/separate exact hitting-set recurrence", "availability_states": 8, "component_minima": 24, "exact_recurrence_cache": {"currsize": 188, "hits": 411, "maxsize": null, "misses": 188}, "failed_candidates_checked": 3, "forced_queries": 5, "full_slice_minima": 8, "kind": "independent_method", "literal_records_checked": 25}, {"algorithm": "named union-find/primal-packing proof checker/separate exact hitting-set recurrence", "availability_states": 8, "component_minima": 24, "exact_recurrence_cache": {"currsize": 222, "hits": 534, "maxsize": null, "misses": 222}, "failed_candidates_checked": 3, "forced_queries": 5, "full_slice_minima": 8, "kind": "independent_method", "literal_records_checked": 25}]

Both isolated record/default replays and fresh pinned geometry passed. Base181e44b652f4dffaa127e8c099d9dee09b243e47;Python3.12.16,assertions,-I -B,stdlib only. Exact commands/versions/source-input-proof SHAs/dated exits/raw+LF hashes and inspected probe retained. Existing clean checkout reused on new branch,preserving old branch/artifacts. Known100-attachment cap nonblocking;GitHub persistent record. Next two type10 triples67,76 are prospective with six pinned sources;remaining six quadruples stay prospective.
