# Two more free blocks share a payment with center21

For the actual type10 residual,quadruples8,13,16,21 and5,11,20,21 satisfy every hypothesis of the earlier QD1 criterion. All three pairs among their free centers work at baseline cost,but their full free block does not. A compatible extra7 or10 recovers the whole quadruple and earns credit3,while the largest zero-cost selection has size2. Literal witnesses and exact lower certificates are supplied separately for both instances. This is finite evidence and conditional proof supplied,pending distinct scientific review.

## SQ1: complete conditional criterion and its application

Let X contain m>=2 distinct centers,z be outside X,and f be a normalized,nonnegative,monotone integer function on subsets of X union{z}. Assume f(B)=0 for every proper B subset X,f(X)>=1,f({z})>=1,and f(X union{z})<=1. Monotonicity gives f(B)=0 exactly for proper B subset X,and1 otherwise. For Q(A)=max over B subset A of |B|-f(B),and rZ(A)=max over zero-cost B subset A of |B|,full availability has Q=m,attained only by X union{z},and rZ=m-1,attained by all m subsets obtained by removing one member of X. Every proper availability has Q=rZ:for A proper subset X it is|A|,for A=X it is m-1,and for A=Y union{z} with Y proper subset X it is|Y|. Therefore the full set is an inclusion-minimal strict gap. This repeats the full conditional QD1 argument;it does not assert arbitrary hosts meet its hypotheses.

Here f(B)=tau(R plus all actual incident attachment pairs of recovered B)-tau(R). This is normalized,nonnegative,integer and monotone. We check the other hypotheses for(X,z)=({8,13,16},21) at90 and({5,11,20},21) at101,using literal primal covers and lower bounds below. No core automorphism or relabeling of another upper witness is assumed.

## SQ2: baseline and the three-way lower obstruction

T10 is5,8,11,13,16,20,21,28,32. Its residual has24 components,including isolates4 and22,and minimum26. Each component record gives its exact vertices/edges,a primal cover and a disjoint-edge packing of equal size;distinct packing edges require distinct cover points. The minima add to26. The nine-vertex core has edges012,036,1-9-12,2-15-18,minimum3,cover012 and three-edge packing036,1-9-12,2-15-18.

For90,a minimum omits7,14 and17. Their five-vertex components each have minimum1,but an avoiding edge36,61,62;47,83,84;or45,79,80 forces a second point if the respective vertex is included. Thus recovering8,13,16 at zero excess would require6,12,15 from pairs6,7;12,14;15,17. Those three core points miss edge012,so at least4 points are needed in a component of minimum3. For101,a minimum omits isolated4 and unsupported10,19;the latter components' avoiding edges are40,69,70 and43,75,76. Zero-cost recovery of5,11,20 would require3,9,18 from pairs3,4;9,10;18,19,again missing012 and forcing4>3. In both cases,all three free pairs nevertheless have explicit independent baseline witnesses. Pairwise support does not establish triple support.

For21,baseline covers omit7 and10,so pairs7,30 and10,31 force30 and31 together. Their path component30,31,53,54,55,56,100 has minimum2;edge53,55,100 avoids both forced points and gives lower3. Hence f({21})>=1. Six forced queries per model certify every unsupported alternative,joint core triple and path pair. All12 queries save physical edges/packing source indices and forced lower values;the separate exact recurrence verifies each forced minimum. The isolate4 query retains baseline0 and forced lower1.

## SQ3: compatible upper covers,complete attainers and exchanges

At90,start from the free13,16 witness with core0,12,15 and path31,53. It has size26 and misses exactly6,7 and7,30 among the12 activated demands. Add7 without changing the path. At101,start from the free5,20 witness with core1,3,18 and path31,53;replace its path by30,55,which preserves size2 and residual feasibility. Only9,10 and10,31 remain missed;add10. Both resulting size27 covers equal the saved source quadruple covers. Every actual pair/hit is:

| availability | first free center | second free center | third free center |21 |
|---|---|---|---|---|
|90:8,13,16,21|6,7 at7;22,33 at33;24,39 at39|12,14 at12;25,41 at41;26,44 at44|15,17 at15;25,42 at42;27,48 at48|4,29 at29;7,30 at7;10,31 at31|
|101:5,11,20,21|3,4 at3;23,35 at35;24,38 at38|9,10 at10;22,34 at34;23,37 at37|18,19 at18;26,46 at46;27,49 at49|4,29 at29;7,30 at30;10,31 at10|

Every hit is checked as an actual endpoint by both mathematical implementations. The90 zero-cost masks are0,2,8,10,16,18,24;the101 zero-cost masks0,1,4,5,32,33,36. Every other mask in each16-state slice costs1. Thus each ordered cost list is0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1. Thirty-two comparison occurrences contain30 distinct recertified minima. At90/101 only the full quadruple attains Q3;zero rank2 has attainers10,18,24 or5,33,36. All32 availability occurrences retain complete attaining selections,including ties and every proper availability's zero gap. Actual center labels,attachment/full constraints,source hashes,tau/cost/credit,residual/full covers and16 same-cost saved-cover exchanges are retained.

## SQ4: failed transport,independence and limits

Six actual shortcuts fail. At90,the prepared baseline without7 misses6,7 and7,30;the free8,16 baseline plus7 misses12,14;the21-only source misses12,14 and15,17. At101,adding10 without the path swap misses7,30;using the free11,20 baseline with that swap plus10 misses3,4;the21-only source misses3,4;9,10;18,19. Every candidate remains a residual cover.

The earlier86 alternate paid10 cover is separately pinned in the input certificate. Rebuilding it from free8,16 plus the path swap and10 reproduces that source cover exactly. It has size27 and satisfies every86 demand,but it misses90's12,14 pair. The same residual,cardinality and conditional cost shape do not make this particular physical witness transferable. This is one retained failed transport in addition to the six failed candidates;it does not refute QD1 or classify all optimal covers/paid points. No alternate success is inferred for90 from the86 result.

The producer builds components by set closure and enumerates edge subsets for primal/disjoint-edge certificates. The verifier uses named union-find,checks every physical record and solves all component,forced and full slice minima via a separate exact hitting-set recurrence with connected splitting. It imports no producer mathematics. Shared I/O only pins sources and records execution. Assertions,explicit resource bounds,exact argv/interpreter/version/source-input-proof SHAs,dated exits,raw/LF logs,inspected probe and fresh pinned geometry are retained. Earlier initial probe syntax-failure artifacts remain preserved;no new execution of that historical failure is claimed.

This supplies exactly two more minimal coalition mechanisms;102 and106 remain prospective. All earlier mechanisms/failures and PR79's original endpoint correction remain preserved without self-resolving its review thread. Geometry remains H+101,index1/injection013/chart242,61 AP edges,4082925 quadruples,true maximumT9,tauH31,original saved residual26,W2821/fullledger5642. Only unequal-index pair sums are distinct;the full host is not asserted Sidon. Existing-coordinator proof/audit is distinct from assigned High/Medium execution,independent scientific/human review and formal certification. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open. No access retry,new worker/model/spending,own approval,automatic merge or later phase.
