# A higher-order local ambient rank guard

Availability87 keeps zero-cost rank2 even though center16 is available outside
selected71. Here a pairwise conflict graph alone is insufficient:free triples
5,11,16 and8,11,16 are blocked although all their pairs are free. Literal local
lower/upper certificates establish the complete conflict family,rank and
32-state cost formula. The proof is conditional on stated local hypotheses;
it doesnot establish a general ambient rank theorem.

## HR1: conditional higher-order guard and complete local formula

Let four free-center labels be x1,x2,y,w,and let z be distinct. Let f be a
normalized,nonnegative,monotone integer excess function on their five-set A.
Suppose the following selections have cost at least1:

    {x1,x2}, {x1,y,w}, {x2,y,w}, {z}.

Suppose every pair among x1,x2,y,w except{x1,x2} has cost0. Every zero selection
excludes z. Each three-set of the four free centers contains either the blocked
pair or one of the two blocked triples;thus zero rank is at most2. The five
zero pair witnesses attain2,and they are exactly the maximal zero selections.
Smaller allowed sets are contained in one of them. This proves the local rank
guard from the full conflict hypergraph,not from a graph independence claim.

Add the hypotheses f({x1,x2,y,w})>=2,f(A minus{v})<=1 for each free center v,
and f(A)<=2. Then f(S)=2 when S contains all four free centers;otherwise it is1
when S contains one of the four listed circuits,and0 otherwise. The first class
uses monotonicity and the full upper;the positive second class has a blocker
lower and is contained in a maximal one-paid four-set;the remaining sets lie
in free pair witnesses. Consequently Q(A)=3,rZ(A)=2,with Q-attainers A and the
four sets omitting one free center. This is a complete conditional statement.

The actual substitution is x1=5,x2=8,y11,w16,z21 in
T10=(5,8,11,13,16,20,21,28,32). A87 has positive circuits3,21,22,64 and
zero-rank attainers5,6,17,18,20. The selected paid set71 omits16 and earns3.
Availability permits retaining that selection when16 is made available.

## HR2: physical forcing and exact lower/upper certificates

The residual R has24 components,baseline26. Every component minimum has a
primal cover and matching disjoint-edge packing,including isolates4/22.
Forcing a set F has lower |F| plus a disjoint packing of constraints not hit by
F,matched by an explicit cover. There are35 such certificates:24 baseline and
11 forced minima.

The core on0,1,2,3,6,9,12,15,18 has edges012,036,1-9-12,2-15-18 and baseline3.
Point4 is isolated. Points7,10,17 lie in distinct five-point components of
baseline1;forcing any of them costs at least one extra point. Therefore all
global baseline covers omit4,7,10,17. Centers5,8,11,16 require respectively
3,4;6,7;9,10;15,17. At zero cost they force core points3,6,9,15.

Pair5,8 forces3,6,with core minimum4>3. Triple5,11,16 forces3,9,15;triple8,11,16
forces6,9,15. Each forced triple misses012 and requires core minimum4>3.
This proves all three free-center blockers. Center21's pairs7,30 and10,31
force30,31 in a baseline2 path with edges30-53-54,31-55-56,53-55-100. Their
forced minimum3 proves the individually positive21 blocker.

The free quartet23 costs at least2. Under a proposed total excess<=1,at most
one of4,7,10,17 can be present:they lie in distinct outside components,each
charging one extra point. If none is present,the forced core3,6,9,15 has
minimum5,already two extra points. If one is present,the other three forced
core points have minimum4,in addition to that outside payment. All four such
triple minima are explicitly certified. Thus every budget<=1 case fails.

Actual baseline covers for5,6,17,18,20 give all five free pair uppers. Actual
size27 covers for71,83,85,86 give the maximal one-paid uppers;the full87 cover
has size28 and gives the two-paid upper. These facts prove every HR1 hypothesis
and its complete32-state formula,without assuming a whole cost table as proof.

## HR3: physical distinctions and failed shortcuts

The full availability87 has Q3,rZ2. Its Q-attainers are71,83,85,86,87;the first
four select four centers at excess1,the full five-set selects all at excess2.
The five zero-rank attainers select allowed pairs at excess0. There are10 zero,
20 cost1 and2 cost2 selections. Selected71's cover misses16's pair15,17 but
remains a valid availability87 witness because16 is left unselected and remains
in its corresponding full cover.

Both actual triples21(5,11,16) and22(8,11,16) have all three pairs at cost0 but
triple cost1. Their exact physical forcing/upper witnesses are preserved. A
pairwise graph with only edge5,8 permits these triples;its independence bound
is not an attained zero rank. The higher-order circuit lower proofs are needed.

The previous A79 blocker11,13 cannot be transferred to11,16 by relabeling:
the actual pair11,16(mask20) is free and has a saved baseline witness. This
records failure of the proposed transferred hypothesis,not failure of AR1.
Literal labels and complete source constraints remain binding.

## HR4: verification, scope and next structural step

The producer supplies primal/packing lower proofs and literal source uppers.
A separate named-vertex exact recurrence freshly recertifies all35 local
minima and32 full residual selection minima,checks every32 availability states
and all attainers/circuits/failures. Branching on a required edge e is complete:
tau(E)=1+min(tau({d in E:v not in d}):v in e). Component minima add,and forced
vertices are counted before branching on unhit constraints. Assertions and an
unchanged500000-state bound remain enabled;no producer mathematics is imported.

Nine top-level and34 nested pins are checked before parsing. Exact argv/version/
source-input-proof SHAs,dated exits/raw-LF logs and inspected probe are retained.
Geometry is inherited from PR87,not freshly rerun. Geometry61 AP/maximumT9/
fulltau31/originalresidual26/W2821/fullledger5642 remain unchanged. Earlier A79
guard and all candidate/physical/transport/cache/composite-search/PR79 correction,
preimage and original finding histories stay preserved.

This supplies one higher-order domain87 guard. A useful next bounded step is
to prove or falsify a uniform type10 zero-support/rank reduction through the
nine-point core and compatible outside minimum covers,then audit all named
coupled-factor availabilities. The observed three pairs of forced core leaves
suggest a precise candidate,which remains prospective until its outside-port
compatibility and paid-center exclusions are proved. No universal host/pool
support or rank claim follows from this local source.

Both assignments,global/prescribed recovery,universal weighted closure and
sharp5/9 remain open. This is coordinator proof/audit,not assigned High/Medium
execution,distinct scientific/human acceptance or formal certification.
No own approval or merge.

Execution summary: {"Q_attainers": [71, 83, 85, 86, 87], "ambient_domain": 87, "assignments_complete": false, "availability_states": 32, "cover_candidates": 1114, "forced_queries": 11, "fresh_minima": 32, "full_selected_cost": 2, "geometry": "Inherited,not rerun", "inapplicable_pair_blockers": 1, "kind": "summary", "minimal_positive_masks": [3, 21, 22, 64], "optional_credit": 3, "packing_candidates": 113, "pairwise_zero_failures": 2, "physical_components": 24, "primal_packing_certificates": 35, "selected71_cost": 1, "universal_recovery": false, "zero_rank": 2, "zero_rank_attainers": [5, 6, 17, 18, 20]}
Independent exact check: {"availability_states": 32, "component_minima": 24, "exact_recurrence_cached_states": 416, "forced_queries": 11, "fresh_minima": 32, "geometry": "Inherited,not rerun", "inapplicable_pair_blockers": 1, "kind": "independent_summary", "optional_credit": 3, "pairwise_zero_failures": 2, "primal_packing_certificates": 35, "universal_recovery": false, "zero_rank": 2}

Both isolated record/default replays pass with Python3.12.16/assertions/-I -B/stdlib only.35 primal/packing certificates(24 baseline/11 forced) use1114 primal/113 packing candidates;separate recurrence416 states below500000 freshly certifies32 full minima/all32 availability states/complete circuits/attainers. Rank2/Q3/full87cost2 versus selected71cost1 verified. Two actual all-pairs-free/triple-cost1 failures and inapplicable11,16 pair transfer retained. Geometry inherited,not rerun. Current A87 proof covers1 prior ambient occurrence;105 occurrences in98 other domains remain prospective. Next uniform core candidate:256 inherited type10 comparisons,zero selections19,zero mismatches0,rank mismatches0. A matching finite table is not the requested structural outside-compatibility/exclusion proof. Exact argv/version/source-input-proof SHAs/dated exits/raw-LF logs/inspected probe and9+34 next pins retained. Both assignments/general recovery remain open.
