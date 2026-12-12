# Two type10 triples use different extra points

In the actual type10 residual,both triples5,8,21 and11,13,21 earn recovery credit2 by spending one extra residual point. Each of the two free centers works alone,but they cannot work together at zero cost. The first triple uses extra7 with its existing path cover;the second uses extra10 after changing the path cover. These are two literal instances of the earlier free-center criterion,with different physical mechanisms. This is conditional proof supplied and exact finite evidence,pending distinct review.

## TT1: complete conditional criterion

Let f be a normalized,nonnegative,monotone integer excess function on subsets of distinct x,y,z. Assume f(x)=f(y)=0,f(xy)>=1,f(z)>=1,and f(xyz)<=1. Monotonicity then gives exactly0,0,0,1,1,1,1,1 at empty,x,y,xy,z,xz,yz,xyz. For availability A,let Q(A)=max over B subset A of |B|-f(B),and rZ(A)=max over zero-cost B subset A of |B|. The full triple alone attains Q2;the two free singletons attain rZ1. Every proper availability has equal Q and rZ:0 at empty and z,1 at x,y and all pairs. Thus this is an inclusion-minimal strict credit-versus-zero-rank gap. All attaining subsets,including proper-availability ties,are explicitly checked.

For residual R plus the incident attachment pairs of recovered B,define f(B)=tau(R plus those pairs)-tau(R). This meets normalization,integrality,nonnegativity and monotonicity. TT2 and TT3 below establish the remaining hypotheses from physical certificates rather than assuming a saved cost table.

## TT2: exact baseline and lower obstructions

The sorted T is5,8,11,13,16,20,21,28,32. Its residual has24 components,including isolated4 and22,and minimum26. Every component record saves its full vertices/edges,a primal minimum cover and an equally large disjoint-edge packing. Such a packing forces one distinct cover vertex per edge,so the certificates prove all component minima directly. The nine-vertex core has edges012,036,1-9-12,2-15-18 and minimum3. Packing036,1-9-12,2-15-18 and cover012 prove this value.

For the first triple(x,y,z)=(5,8,21),a minimum omits isolated4. It also omits7:forcing7 in component7,23,36,61,62 adds one point beyond minimum1 because edge36,61,62 avoids7. Therefore recovering5 and8 for free would require3 from pair3,4 and6 from pair6,7. Two disjoint core edges1,9,12 and2,15,18 avoid both3,6,so forcing them needs at least2+2=4>3. Separate saved size26 witnesses recover5 and8 individually;the pair must cost at least1.

For the second triple(x,y,z)=(11,13,21),a minimum omits10 and14:their respective components10,24,40,69,70 and14,27,47,83,84 have minimum1,but edges40,69,70 and47,83,84 avoid the forced points. A zero-cost cover recovering11 and13 would therefore contain both9 and12 from pairs9,10 and12,14. Two disjoint core edges036 and2,15,18 avoid9,12,so forcing both needs at least4>3. Separate saved size26 witnesses recover11 and13 individually.

For21 in either triple,a zero-excess cover omits7 and10,so pairs7,30 and10,31 would force both30 and31. Their path component30,31,53,54,55,56,100 has minimum2. Edge53,55,100 avoids both forced points,so the forced lower bound is3. Hence f(21)>=1. Five explicit forced queries per triple certify the exclusions and joint obstructions;the isolate query correctly has baseline0,empty packing and forced lower1. The independent recurrence also computes every forced minimum exactly.

## TT3: simultaneous upper witnesses,complete pairs and failed shortcuts

For5,8,21,start from the free5 baseline with core1,2,3 and path31,53. Add7 without changing the path. Before adding7,the only missed triple pairs are6,7 and7,30. The added point hits both,so this size27 cover satisfies all demands and equals the saved source triple witness. It also explains how the existing one-unit cost for recovering5 and8 together can be moved out of their core into the component containing7 while adding21. A path swap is not required for this instance.

For11,13,21,start from the free13 baseline with core0,2,12 and path31,53. Replace that path cover by30,55,which also has size2 and still hits every residual path edge. Only pairs9,10 and10,31 remain missed. Add10;the size27 result equals the saved source triple witness. The pair's one-unit core payment is redirected into the component containing10,also serving21. Literal pair checks are:

| triple | first free center pairs/hits | second free center pairs/hits |21 pairs/hits |
|---|---|---|---|
|5,8,21|3,4 at3;23,35 at35;24,38 at38|6,7 at7;22,33 at33;24,39 at39|4,29 at29;7,30 at7;10,31 at31|
|11,13,21|9,10 at10;22,34 at34;23,37 at37|12,14 at12;25,41 at41;26,44 at44|4,29 at29;7,30 at30;10,31 at10|

Both implementations assert every named hit is an actual endpoint. The first slice is0,1,2,3,64,65,66,67;the second0,4,8,12,64,68,72,76. Each has costs0,0,0,1,1,1,1,1. Sixteen comparison occurrences contain14 distinct minima. At67/76 the sole Q2 attainer is67/76;zero rank1 has attainers1,2 or4,8. Every actual center,activated pair,full constraint hash,tau/cost/credit,residual/full cover and complete availability attaining set is retained. Four same-residual-cost exchanges per triple save exact removed/added physical vertices and credit gains;one exchange can be empty when the earlier saved cover already serves the triple.

Six failed actual covers remain. For67,the prepared free5 baseline misses6,7 and7,30;free8 plus7 misses3,4;the21-only source also misses3,4. For76,free13 plus10 without the path change misses7,30;the free11 baseline with that path change plus10 misses12,14;the21-only source misses9,10 and12,14. Every candidate is still a residual cover,but fails the listed triple demands. This preserves different compatibility requirements instead of imposing the type35 construction on all instances.

## TT4: independent checks and exact scope

The producer forms components by set closure and searches edge subsets for disjoint packings. The verifier uses named union-find,checks every primal/packing/forced record,and separately solves all component,forced and full slice instances with an exact hitting-set recurrence and connected splitting. It imports no producer mathematics. Shared I/O only pins sources and records isolated execution. Assertions,finite resource bounds,exact commands/interpreter/version/source-input-proof SHAs,dated exits,raw/LF hashes,inspected probe and fresh pinned geometry are retained. This supplies exactly two new minimal coalition mechanisms;the remaining six type10 quadruple mechanisms remain prospective.

Prior FT1/ST1 criteria,type0/14/35/39 mechanisms and failures remain preserved. PR79's original endpoint correction at77733a7 remains pending distinct review;this work does not self-resolve its thread. Geometry is the existing H+101,index1/injection013/chart242,with61 AP edges,4082925 quadruples,true maximumT9,tauH31,original saved residual26,W2821/fullledger5642. Only unequal-index pair sums are distinct;the full host is not asserted Sidon. This is coordinator proof/audit,not execution by assigned High/Medium seats,independent human validation or formal certification. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open. No new worker/model/spending,access retry,own approval,automatic merge or later phase.
