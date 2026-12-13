# First local ambient zero-rank guard

Unused available center13 doesnot raise the zero-cost rank beyond2 at
type10 availability79. Its conflict with11 forms a second blocked pair alongside
5,8;center21 is individually nonzero. A zero-cost selection can therefore choose
at most one center from each pair and cannot choose21. Literal lower/upper
certificates prove this local guard and the complete32-state slice. A separate
actual triple with all pairs free shows why this pairwise description must not
be assumed elsewhere.

## AR1: conditional disjoint-pair rank guard and complete five-center formula

Let P={x1,x2},B={y1,y2} be disjoint pairs and let z be outside them. On
A=P union B union{z},let f be a normalized,nonnegative,monotone integer excess
function. If f(P),f(B),f({z})>=1,any zero-cost selection excludes z and contains
at most one point from each pair. Thus rZ(A)<=2. A zero-cost cross-pair attainer
gives equality. If all four cross pairs are zero,they are exactly the maximal
zero sets;every allowed smaller set is contained in one of them. This proves
the rank guard from actual conflict/capacity hypotheses.

The following additional hypotheses give a complete cost/credit statement:
f(P union B)>=2, f(A minus{v})<=1 for every v in P union B,and f(A)<=2.
Then for every S subset A:

* f(S)=2 if P union B is contained in S;
* otherwise f(S)=1 if S contains z,P or B;
* otherwise f(S)=0.

For the first class monotonicity and the full upper bound give2. For the second,
the blocker lower bound gives1;some missing free center v places S inside
A minus{v},giving the matching upper. All other sets lie in a zero cross pair.
Consequently Q(A)=3,rZ(A)=2. Q-attainers are exactly A and its four subsets
omitting one free center. Any selection of size<=3 earns at most2:zero selections
have size<=2 and nonzero ones pay at least1. The free quartet pays2;each other
four-set pays1 and the full five-set pays2. The four zero-rank attainers are
the cross pairs. These are conditional statements,not hypotheses for every host.

Here P={5,8},B={11,13},z21,with masks3,12,64 respectively in
T10=(5,8,11,13,16,20,21,28,32). A79 contains all five;the already verified
selected S71 omits13. Its paid witness earns3 while the local ambient guard
gives rank2. Availability permits leaving13 unselected.

## AR2: literal component and forced-point lower certificates

The original residual R has24 components and minimum26. Every component,
including isolates4/22,has a primal cover and an equally large disjoint-edge
packing. For a forced set F,discard edges hit by F;disjoint remaining edges
prove lower |F|+|packing|,matched by a cover. Thirty-eight such primal/packing
certificates prove24 baseline and14 forced minima.

The core on0,1,2,3,6,9,12,15,18 has edges012,036,1-9-12,2-15-18 and minimum3.
Point4 is isolated. Each of7,10,14,17 lies in its own five-point two-edge
component with baseline1;forcing it raises that component minimum to2.
In particular,the14 component has edges27-14-47 and47-83-84. These certificates
show that a global baseline cover omits4,7,10,14,17.

The pairs for centers5,8 include3,4 and6,7. Baseline recovery would force core
points3,6,whose core minimum is4>3. Similarly,11,13 include9,10 and12,14,
forcing9,12,again with core minimum4. Thus f(3),f(12)>=1. For21,the pairs7,30
and10,31 force30,31 in the baseline2 path with edges30-53-54,31-55-56,53-55-100.
Their forced minimum is3,so f(64)>=1.

The free quartet15 needs at least two extra points. A cover at total excess<=1
can contain at most one of4,7,10,14,because these four points lie in distinct
outside components and each requires one extra point there. If none is present,
all core points3,6,9,12 are forced;their core minimum5 costs two extra points.
If one is present,the other three force a triple among3,6,9,12. Each of the four
triple minima is4,one above baseline,in addition to the outside payment already
made. This also costs at least two. The case split exhausts the budget<=1
possibilities,so f(15)>=2. Monotonicity gives f(79)>=2.

Actual baseline covers for masks5,6,9,10 give the four zero cross-pair uppers.
Actual size27 covers for71,75,77,78 give all four one-paid maximal uppers.
The full79 residual cover has size28 and gives the two-paid full upper.
These local bounds establish every AR1 hypothesis and hence all32 costs.
Complete literal residual/full witnesses,demand pairs,source hashes and every
Q/rZ attaining selection are retained and independently checked.

## AR3: availability distinction and actual failed conflict shortcuts

The selected71 residual cover has size27 and misses13's pair12,14. It is still
a valid availability79 witness,because13 remains unselected and is included
in the corresponding full cover. Requiring all available centers instead
selects79 at residual size28. Both choices earn credit3;availability and
selection are different operations. The Q-attainers are71,75,77,78,79,and the
zero-rank attainers are5,6,9,10. There are9 zero selections,21 cost1 selections
and2 cost2 selections in this five-center domain.

Omitting blocker11,13 would incorrectly admit candidate zero selection13,
centers5,11,13. It avoids21 and pair5,8 but has actual cost1. This precise
incomplete-guard failure is saved.

Pairwise incompatibility is sufficient here because all allowed cross pairs
are explicitly free. It is not a general characterization. In the same pinned
host,centers5,11,16(mask21) have pair masks5,17,20,all cost0,but triple cost1.
Baseline recovery would omit4,10,17 and force core3,9,15. Those three miss012
and require core minimum4>3. This is an actual higher-order obstruction,with
eight independently checked comparison minima. A pairwise conflict graph gives
only an upper bound in general;absence of pair conflicts doesnot certify a
joint zero-cost selection.

## AR4: checks, scope and next obligation

The producer constructs matching primal/packing lower certificates and source
upper witnesses;the independent checker uses named vertices and an exact
edge-branch hitting-set recurrence with component splitting. Every cover hits a
chosen edge e,so tau(E)=1+min(tau({d in E:v not in d}):v in e). Forced points are
counted separately after deleting their hit constraints. Assertions and an
unchanged500000-state bound remain enabled. No producer mathematics is imported.

All32 ambient selections and eight higher-order-control selections contain36
distinct freshly recertified minima. All32 ambient availability states and
complete attainers are checked. Nine top-level and34 nested input pins are
validated before parsing. Exact argv/version/source-input-proof SHAs,dated exits
and raw/LF logs are saved. Geometry is inherited from PR87,not freshly rerun;
there is no new arithmetic-realizability claim. Geometry61 AP/maximumT9/fulltau31/
originalresidual26/W2821/fullledger5642 remain unchanged.

This supplies one local ambient domain79 guard. The next domain should retain
an actual higher-order circuit and derive its rank guard from the complete
local conflict family. No general pool/support existence or arbitrary-host
ambient rank theorem is established. Both assignments,global/prescribed recovery,
universal weighted closure and sharp5/9 remain open. Prior297 candidate splits/
179 passes/118 failures,all physical swaps,first kernel/failures,type0 catch-up,
339 transport failures,both cache histories,composite-search failure and PR79
correction/preimage/original finding stay preserved. Coordinator proof/audit is
distinct from assigned High/Medium execution,scientific/human acceptance and
formal certification. No own approval or merge.

Execution summary: {"Q_attainers": [71, 75, 77, 78, 79], "ambient_domain": 79, "ambient_slice_minima": 32, "assignments_complete": false, "availability_states": 32, "cover_candidates": 1574, "distinct_fresh_minima": 36, "forced_queries": 14, "full_selected_cost": 2, "geometry": "Inherited,not rerun", "higher_order_controls": 1, "higher_order_slice_minima": 8, "incomplete_guard_failures": 1, "kind": "summary", "minimal_positive_masks": [3, 12, 64], "optional_credit": 3, "packing_candidates": 131, "physical_components": 24, "primal_packing_certificates": 38, "selected71_cost": 1, "universal_recovery": false, "zero_rank": 2, "zero_rank_attainers": [5, 6, 9, 10]}
Independent exact check: {"ambient_slice_minima": 32, "availability_states": 32, "component_minima": 24, "distinct_fresh_minima": 36, "exact_recurrence_cached_states": 442, "forced_queries": 14, "geometry": "Inherited,not rerun", "higher_order_controls": 1, "higher_order_slice_minima": 8, "incomplete_pair_guard_failures": 1, "kind": "independent_summary", "optional_credit": 3, "primal_packing_certificates": 38, "universal_recovery": false, "zero_rank": 2}

Both isolated record/default replays pass with Python3.12.16/assertions/-I -B/stdlib only.38 primal/packing certificates(24 baseline/14 forced) use1574 primal/131 packing candidates. Separate recurrence442 cached states below500000 freshly recertifies36 distinct minima(32 ambient and8 control occurrences),all32 availability states/complete attainers/circuit list3,12,64/rank2/Q3/fullcost2 versusselected71cost1. A79 guard covers 2 prior ambient occurrences;106 occurrences in99 other domains remain prospective. Geometry inherited,not rerun. Exact argv/version/source-input-proof SHAs/dated exits/raw-LF logs/inspected probe retained. Next higher-order target: {"availability_mask": 87, "maximum_circuit_size": 3, "minimal_positive_cost_masks": [3, 21, 22, 64], "source_occurrences": [{"Q": 3, "availability_mask": 87, "minimal_mask": 67, "rZ": 2, "record_index": 82, "selected_mask": 71, "tid": 10, "unused_available_mask": 16}], "status": "Prospective local higher-order ambient-rank proof,cost-derived inventory only", "tid": 10}. Nine next top-level+34 nested source pins supplied. Both assignments/general rank/support/global recovery remain open.
