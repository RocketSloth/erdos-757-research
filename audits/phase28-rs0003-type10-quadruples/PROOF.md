# A paid center extends a pairwise-free block

The actual type10 quadruples5,11,16,21 and8,11,16,21 each earn credit3 with one extra residual point. Among their three free centers,every pair works for free but all three do not. The paid center21 lets that higher-order obstruction share one extra point. This supplies a correctly stated four-center mechanism instead of assuming the earlier triple criterion extends automatically. The conditional proof and finite evidence remain pending distinct scientific review.

## QD1: conditional free-block criterion

Let X be a set of m>=2 distinct centers,z outside X,and f a normalized,nonnegative,monotone integer function on subsets of X union{z}. Suppose every proper subset of X has excess0,f(X)>=1,f({z})>=1,and f(X union{z})<=1. Monotonicity gives f(B)=0 precisely for proper B subset X,and f(B)=1 otherwise. This establishes the whole cost table from the stated hypotheses.

Define Q(A)=max over B subset A of |B|-f(B),and rZ(A)=max over zero-cost B subset A of |B|. At full availability,Q=m,attained only by X union{z};rZ=m-1,attained by all m subsets X minus one center. For A subset X proper,Q=rZ=|A|. At A=X,Q=rZ=m-1. If A=Y union{z} with Y proper subset X,Q=rZ=|Y|:choosing Y gives this value,and any selection containing z pays1. Hence every proper availability has no gap,the full set has gap1,and it is inclusion-minimal. These are sufficient conditional hypotheses,not an assertion that arbitrary hosts or arbitrary routed demand functions satisfy them. FT1 is the m=2 case;the present physical instances use m=3.

For a fixed residual R,let f(B)=tau(R plus all literal attachment pairs for B)-tau(R). Normalization,integrality,nonnegativity and monotonicity follow directly. QD2 supplies the lower obstructions,QD3 the free-pair covers and simultaneous upper witnesses,thereby checking all remaining hypotheses.

## QD2: exact residual and higher-order lower bounds

T10 is5,8,11,13,16,20,21,28,32. Its residual has24 components,including isolated4 and22,and minimum26. Every component is saved with all vertices/edges,a primal cover and a disjoint-edge packing of equal size. Distinct packing edges force distinct cover points,so their sizes prove the component minima directly;their sum is26. The nine-vertex core has edges012,036,1-9-12,2-15-18,minimum3,cover012 and packing036,1-9-12,2-15-18.

For85,let X={5,11,16}. A baseline minimum omits isolated4 and unsupported10,17. The components containing10 and17 have minimum1,but the edges40,69,70 and45,79,80 avoid those forced points and require a second cover point. A zero-cost cover recovering all of X would therefore need3,9,15 from pairs3,4;9,10;15,17. These three forced core points miss edge012,so require at least4>3. This is a genuine three-way incompatibility:all three free pairs have separately checked baseline covers. For86,let X={8,11,16}. Unsupported7,10,17 similarly force6,9,15,which also miss012 and require4>3. No joint support is inferred from individual or pairwise support.

For21,baseline covers omit7 and10. Forcing either in its five-vertex component costs an extra point,certified by the disjoint avoiding edge36,61,62 or40,69,70. Thus recovering21 at zero excess would force30 and31 from pairs7,30 and10,31. Their path component30,31,53,54,55,56,100 has minimum2,but edge53,55,100 avoids both forced points and gives lower3. Consequently f({21})>=1. Six forced queries for85 and five for86 save the full physical components,packings/source indices,forced sets and lower values;all are also solved independently with unit forcing constraints. The isolated4 query has baseline0,empty packing and forced lower1.

## QD3: compatible upper covers and exact tables

For85,start with the zero-cost5,16 witness:core1,3,15,path31,53. Replace the path cover by30,55,still of size2. The resulting baseline M has size26 and misses precisely pairs9,10 and10,31 among all12 demands. M union{10} has size27,hits every demand and equals the saved85 residual witness. For86,start with the zero-cost11,16 witness:core0,9,15,path31,53. Without a path change,M misses precisely6,7 and7,30. Add7;this size27 cover equals the saved86 witness. The two complete endpoint maps are:

| availability | first center pairs/hits |11 pairs/hits |16 pairs/hits |21 pairs/hits |
|---|---|---|---|---|
|85:5,11,16,21|3,4 at3;23,35 at35;24,38 at38|9,10 at10;22,34 at34;23,37 at37|15,17 at15;25,42 at42;27,48 at48|4,29 at29;7,30 at30;10,31 at10|
|86:8,11,16,21|6,7 at7;22,33 at33;24,39 at39|9,10 at9;22,34 at34;23,37 at37|15,17 at15;25,42 at42;27,48 at48|4,29 at29;7,30 at7;10,31 at31|

Both implementations assert every named hit is an endpoint. For85,the zero-cost masks are0,1,4,5,16,17,20;for86,0,2,4,6,16,18,20. All other masks in the respective16-state slices cost1. Thus each ordered cost list is0,0,0,0,0,0,0,1,1,1,1,1,1,1,1. Thirty-two comparison occurrences contain24 distinct recertified minima. At85/86 only the full quadruple attains Q3;zero rank2 has attaining masks5,17,20 or6,18,20. Every proper availability and all its attaining selections are checked,including ties. Literal full constraints,source hashes,tau/cost/credit,residual/full-host witnesses and all centers are retained. Eight same-residual-cost exchanges per quadruple save exact removed/added vertices and credit gains;empty exchanges remain valid when a saved source cover already serves the full availability.

An additional compatible upper witness for86 uses the free8,16 baseline with core1,6,15,changes path31,53 to30,55,and adds10. It also has size27 and hits all12 demands. The exact exchange from the saved paid7 cover and every alternate pair hit are recorded. This supplies an alternative construction,not a classification of all optimal residual covers or all possible paid points.

Six failed actual covers remain. At85,adding10 without the path swap misses7,30;using the free11,16 baseline with that swap and10 misses3,4;the21-only source misses3,4;9,10;15,17. At86,the prepared baseline without7 misses6,7 and7,30;free8,16 plus7 misses9,10;the21-only source misses9,10 and15,17. Each is still a residual cover. These controls prevent conflating compatible pair support,an arbitrary baseline and a simultaneous full witness.

## QD4: independent verification and limits

The producer builds components by set closure and searches edge subsets for explicit disjoint packings. The verifier rebuilds components by named union-find,checks every physical primal/packing/forcing record,and solves all component,forced and full slice minima with a separate exact hitting-set recurrence and connected splitting. It imports no producer mathematics. Shared I/O only validates pins and records isolated execution. Assertions and explicit resource bounds remain enabled;exact argv/interpreter/version/source-input-proof SHAs,dated exits,raw/LF logs,inspected probe and fresh pinned geometry are retained. The initial probe syntax failure is preserved and separately replayed as a syntax failure;the corrected probe and mathematical runs are distinct records. It supplies no scientific counterexample.

Exactly two additional minimal coalition mechanisms are supplied. The remaining four type10 quadruples90,101,102,106 are prospective. Earlier mechanisms/failures and PR79's original P2 endpoint correction remain preserved without self-resolving its review thread. Geometry stays H+101,index1/injection013/chart242,61 AP edges,4082925 quadruples,true maximumT9,tauH31,original saved residual26,W2821/fullledger5642. Only unequal-index pair sums are distinct;the full host is not asserted Sidon. This is existing-coordinator proof/audit,not assigned High/Medium execution,independent human review or formal certification. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open. No new worker/model/spending,access retry,own approval,automatic merge or later phase.
