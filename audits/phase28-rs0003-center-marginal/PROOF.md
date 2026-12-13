# Center/pair mixed marginals and minimal action prerequisites

The previous audit found that every action,once safe,stays safe in42 fixed cover-changing cubes. This audit asks whether the stronger nonnegative mixed-marginal criterion explains those guards,and records exact minimal prerequisites. A failed stronger criterion does not undo the previously verified safe scheduling theorem.

## CM1 - exact physical pair and center identity

Use HL1's original host/center assumptions. Each residual component j has one fixed source and one target cover,with excess costs c_j0,c_j1;an action changes that component once. For each named center t retain its THREE actual residual pairs P_tq. At X subset B,the residual cover D(X) is the union of chosen component covers. Its pair-hit predicate h_tq(X) is the OR over components of whether their chosen cover meets P_tq. The recovered-center indicator is r_t(X)=product over q=1,2,3 of h_tq(X). Off-domain centers are retained.

Set F(X)=sum_t r_t(X)-sum_j c_j(X),where c_j(X)=c_j0+(c_j1-c_j0)[j in X]. Then D(X) union(T minus recovered centers) is a literal full cover of size tau(R)+|T|-F(X),not a newly computed minimum. For j absent from X,Delta_j F(X)=sum_t(r_t(X+j)-r_t(X))-(c_j1-c_j0). For distinct j,k absent from X,

Delta_k Delta_j F(X)=F(X+j+k)-F(X+j)-F(X+k)+F(X)
=sum_t(r_t(X+j+k)-r_t(X+j)-r_t(X+k)+r_t(X)).

The component-cost terms cancel exactly. This identity uses actual three-pair conjunctions and literal component covers,not unions of individually possible supports or independence assumptions.

## CM2 - conditional nonnegative-square criterion

Suppose every unordered two-action square in the full cube has nonnegative mixed difference. Chaining one-bit additions shows Delta_j F(X)<=Delta_j F(Y) whenever X subset Y and j is absent from Y. Hence g_j(X)=[Delta_j F(X)>=0] is upward closed. The same increasing-marginal condition implies supermodularity:F(A)+F(C)<=F(A union C)+F(A intersection C). To see this,add A minus C in a fixed order to A intersection C and to C;each increment in the latter telescoping sum is at least the corresponding increment in the former. Conversely,supermodularity applied to X+j and X+k gives each nonnegative square. Thus the complete square test is exact for score supermodularity and is sufficient for guard positivity.

This sufficient condition need not follow from guard positivity. The abstract score [F(empty),F({0}),F({1}),F({0,1})]=[0,1,1,1] has every action guard true in both contexts,but mixed difference -1. This control is not a physical-host counterexample. For physical cubes failing a square,retain their previously checked guards/full paths;do not infer loss of reachability. AR1-AR2 accessible/union-closed prefixes and any-enabled-action completion still require positive guards and separately established full-target reachability. No square criterion proves an arbitrary host has a suitable target.

## CM3 - exact minimal enabling contexts

For an upward Boolean guard g_j on the action-absent cube,let M_j be all inclusion-minimal true contexts. Then g_j(X) iff some M in M_j satisfies M subset X. If g_j(X) is true,finite deletion reaches a minimal true subset;the converse follows from upward closure. Minimality is equivalent to g_j(M) and every immediate one-element deletion being false:if a smaller true subset existed,upward closure would make an immediate deletion true. Distinct minimal contexts form an antichain. An empty family represents constant false;the family containing the empty context represents constant true. These positive clauses describe action readiness,not a matroid on recovered centers.

## CM4 - complete finite domain and evidence

Use exactly all42 raw mappings and source/target cubes from HL3/AR4. Rebuild every actual state/full cover and three-pair score. Exhaust every unordered pair j<k and every context with j,k absent:1513984 squares. Compute the complete signed value table and center contribution vector at every square;save every negative square with its context,total,per-center vector and four-state reachability mask. Pinned compact state rows and exact profiles reconstruct all four covers. Additionally show the first negative square for each failed action pair with full point covers and exact pair/center losses/gains on its four directed sides. Contexts are not restricted to reachable prefixes. Extract all minimal enabling contexts for every460 guard and verify their positive-DNF against all575488 complete truths,including constant cases. Recheck all42 full paths and exact order counts by subset DP.

The producer uses vertex/pair bitmasks and forward DP. The independent checker uses whole vertex sets and predecessor DP;it separately regenerates all state scores,square signs/center identities/negative records/physical witnesses,minimal contexts and complete truth equivalence. Only evidence pin/execution I/O is shared. All square values are retained,not just failures. Optional family-pair/permutation enumeration is0 unless explicitly recorded.

Caps per implementation:14 changed components,1million states/DP states,10million unordered squares,20million guard truths and2million scanned prime candidates. Exceeding a cap must retain the exact unresolved domain/remaining ranges. Keep assertions,isolated exact commands/versions/source/proof/input pins,timestamps/exits/raw-LF evidence and failed preimages. Geometry,profile completeness and arbitrary-cover minima are inherited,not searched again.

All42 cubes belong to positive-slack H101 (W2821). Arbitrary-host compatible cost-accounted pools reaching ceil((300tau(R)+300|T|-88n-53m)/300) under the original host/center and any connected-minimal assumptions remain OPEN. Actual disconnected H200 already obstructs universal one-global-payment saturation. Preserve type8 nonmatroid control,PR79 endpoint and PR101 narrative corrections and every earlier failure. Both assignments/global/prescribed/connected-minimal recovery/universal closure/sharp5/9 stay open. This is coordinator proof/computation and separate AI implementation,not assigned High/Medium execution,independent human review,formal certification or latest-push approval. No universal bound is asserted.
