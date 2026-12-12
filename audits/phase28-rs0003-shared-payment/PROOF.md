# Two paid centers can share one residual-cover payment

In type14,center21 can share a one-vertex payment with center8 or with center11. In the first pair,the extra residual vertex is7;in the second it is10,with a different minimum cover of a neighboring component. The triple{8,11,21} still costs two extra vertices. Thus two sharing pairs do not give one common payment for all three. This is different from type0's zero-cost catch-up:here every nonempty selected subset has positive cost.

## SP1: exact endpoint routing over physical residual components

Let R be a finite residual hypergraph with vertex-disjoint connected components R_j. Every activated attachment is a pair of residual vertices. For each pair choose one endpoint to force into the cover;write F_j for the union of chosen endpoints in component j,and h_j(F_j) for the minimum size of an R_j-cover containing F_j. Then

tau(R with all activated pairs)=min_endpoint_choices sum_j h_j(F_j).

To prove the lower bound,take any cover of R and the activated pairs and choose one endpoint that it hits from each pair. Its restriction to each component has size at least h_j(F_j). For the upper bound,unite minimum forced covers for any endpoint choices;this covers R and every activated pair. Taking minima proves equality. All endpoints must lie in the residual;component disjointness is essential for adding sizes. This restates the exact constrained-cover routing principle used in the earlier RS0003 work,with a full proof here. It is not a new global credit/density bound. Enumerating endpoint choices is exponential and gives no universal recovery guarantee.

The certificate uses actual vertex/edge components,not the disjoint factors of an abstract center-cost function. It lists every forced-port table and every endpoint choice in this bounded three-center slice. No symmetry quotient is assumed.

## SP2: literal components and complete eight-cost certificate

Type14 has sorted centers[5,8,11,21,25,26,27,28,32]. Removing them leaves24 components with total minimum27. The largest component A has15 vertices and edges012,{12,13,14},{15,16,17},{18,19,20},036,{1,9,12},{2,15,18}. Its five minimum covers all contain0 and12;neither6 nor9 is supported by a minimum. Complete forced-port tables prove h_A(F)=4+|F| for every F subset{6,9}.

Components D7={7,23,36,61,62} and D10={10,24,40,69,70} have unique minima{36} and{40}. Forcing7 or10 respectively raises the minimum from1 to2. Component P={30,31,53,54,55,56,100} has minimum2 and exactly five minimum covers:{30,55},{31,53},{53,55},{53,56},{54,55}. None contains both30 and31. The component containing29 admits the minimum{29,35};isolates4 and22 have minimum0. All other component tables are retained,including ports23,24,33,34,37,39 from the remaining attachment pairs.

The activated pair lists are:

- center8:{6,7},{22,33},{24,39};
- center11:{9,10},{22,34},{23,37};
- center21:{4,29},{7,30},{10,31}.

Every source edge index and actual pair is reconstructed. We enumerate all endpoint routings at masks0,2,4,6,8,10,12,14,for a total(1+8)^3=729 labeled orientations. The complete physical component forced-port tables and SP1 re-certify all eight exact global minima. A separate exact hitting-set recurrence independently checks the full constraints at every mask;saved residual/full covers attain the minima.

Writing a,b,c for recovery of8,11,21 respectively,the exact excess cost is a+b when c=0,and max(1,a+b) when c=1. In mask order0,2,4,6,8,10,12,14,the costs are[0,1,1,2,1,1,1,2]. These formulas are for this slice,not arbitrary selected centers or arbitrary hosts.

There is also a short lower-bound explanation. Center8 requires6 or7,both unsupported at baseline;center11 similarly requires9 or10. If both are selected,orient these two pairs in all four ways. The additive A-port costs and the disjoint D7/D10 budgets force total excess at least2 regardless of routing. Center21 alone cannot be recovered at zero excess:minimum D7/D10 covers omit7/10,so its pairs force both30 and31 in a minimum of P,which is impossible. Monotonicity gives the one-unit lower bound for either sharing pair. These bounds,plus actual attaining covers,prove the displayed cost table. The full routing census additionally checks every other pair constraint.

## SP3: actual shared-payment covers and the triple control

The saved center21 cover pays for7 in D7:it contains{7,36} there and{31,53} in P,with A at its minimum. Exactly the same residual cover also recovers8,since7 hits{6,7},33 hits{22,33},and39 hits{24,39}. Thus masks8 and10 have identical residual covers of size28;the latter full cover omits one additional center and gains credit1.

For{11,21},pay for10 in D10 and choose{30,55} in P. Then10 hits both11's{9,10} and21's{10,31};30 hits21's{7,30}. The rest of the checked outside cover supplies29,34 and37 for the other pairs. From the saved center21 cover,replace{7,31,53} by{10,30,55}. The residual cover size stays28. From the center11-only cover,the replacement is{9,31,53} to{10,30,55},moving the payment out of A. Similarly,from the center8-only cover replace6 by7. All exact remove/add sets,per-component budgets,activated constraints and full covers are checked.

For the triple,the saved cover adds9 to the{8,21} cover and has size29. The two-unit lower bound for{8,11} proves that no one-payment triple exists. Q at the three-center availability is1,with attaining selections{8,21},{11,21},and the full triple;zero-family rank is0,with only the empty zero-cost selection. This is an actual countercontrol to inferring a common payment from the two sharing pairs. Summing individual costs is also false:each sharing pair has cost1 rather than2.

The two paid pairs have different literal endpoint routings. No residual automorphism or geometric identification between the two contexts is claimed from their equal cost tables. The fixed labels and full constraints remain essential.

## SP4: independent checks and scope

The producer uses exhaustive component cover masks and exact endpoint routing;the verifier reconstructs components by union-find,enumerates named forced covers by cardinality,checks all729 routings and independently solves all eight full hitting-set instances. Mathematical code is separate;common I/O only pins inputs and records evidence. Exact argv/interpreter/Python versions,assertions,source-input-proof SHAs,dated exits,raw/LF hashes,an inspected exploratory probe/replay and fresh pinned geometry are retained.

This supplies component explanations for type14's two minimal paid pairs;the other14 previously unexplained minimal coalitions remain prospective. The type0 CM1-CM4 mechanism,all16 newly recertified type0 slice minima/68 saved-cover checks/three exchanges and prior factor/envelope/gap/rank/raw-failure/minimum/classification records are preserved. Geometry remains exact61 AP edges/maximumT9/fulltau31/originalresidual26/coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb/W2821/ledger5642. Existing coordinator proof/audit is distinct from assigned High/Medium execution and scientific/human/formal acceptance. Both assignments,global recovery,prescribed extension,universal300tau<=88n+53m and sharp5/9 remain open.
