# A physical same-cost repair: center11 added to5,8,21

The first nontrivial repair in the exact atlas replaces residual point1 by9.
This keeps the paid cost at one while adding center11 to selection5,8,21.
The zero-cost rank and optional credit each increase by one,so the gap stays one.
The proof below derives the complete16-state comparison slice from five local
hypotheses,with literal component/port certificates rather than a full-cube
lookup. This explains one of120 nontrivial repairs;119 remain prospective.

## FK1: conditional free-port extension criterion

Let f be a normalized,nonnegative,monotone integer excess function on four
distinct centers x,y,w,z. Suppose

    f({x,w})=f({y,w})=0,
    f({x,y})>=1, f({z})>=1, f({x,y,w,z})<=1.

Then for every subset S of these four centers,
f(S)=1 precisely when z belongs to S or both x,y belong to S,and otherwise
f(S)=0. Indeed,any subset containing z or x,y has cost at least1 by monotonicity
and at most1 by the full upper hypothesis. Every other subset is contained in
{x,w} or{y,w},so has cost0. This proves the entire formula without separately
assuming every table entry.

With Q(A)=max(|S|-f(S):S subset A) and
rZ(A)=max(|S|:S subset A,f(S)=0),availability M={x,y,z} has Q2,rZ1;
A=M union{w} has Q3,rZ2. The full selections uniquely attain Q in both cases.
At A,the zero-rank attainers are exactly{x,w} and{y,w};at M they are{x} and{y}.
The extension is a same-cost instance of PR89's conditional repair/rank lemma:
d1,a0,|J|1,b1. This criterion is conditional;arbitrary hosts are not asserted
to satisfy its five hypotheses.

Here f(S)=tau(R plus actual activated attachment pairs)-tau(R),so normalization,
nonnegative integer values and monotonicity hold. The actual substitution is
x5,y8,w11,z21,with M mask67 and A mask71 in
T10=(5,8,11,13,16,20,21,28,32).

## FK2: baseline and the two necessary obstruction lower bounds

The literal residual has24 components and baseline26. Each component,including
isolates4 and22,has a primal cover and an equally large disjoint-edge packing.
For each of five forced-point queries,remove constraints already hit by the
forced points. A disjoint packing of remaining edges is disjoint from those
points and proves lower |forced|+|packing|,matched by an explicit cover.

The nine-point core is0,1,2,3,6,9,12,15,18 with edges012,036,1-9-12,2-15-18.
Its baseline is3. Point4 is isolated and cannot occur in a baseline cover.
Point7 lies in the five-point component with edges23-7-36 and36-61-62,minimum1;
forcing7 raises this to2 because edge36-61-62 avoids7. Point10 has analogous
edges24-10-40 and40-69-70,minimum1;forcing10 raises it to2. Thus every global
baseline cover omits4,7,10,by component additivity.

Selecting5,8 at zero cost would force3,6 from pairs3,4 and6,7. The core then
needs at least4:two forced points plus disjoint remaining edges1-9-12 and
2-15-18. Hence f({5,8})>=1. Selecting21 at zero cost forces30,31 from pairs
7,30 and10,31. Their path has edges30-53-54,31-55-56,53-55-100 and baseline2;
forcing30,31 plus the remaining edge53-55-100 needs3. Hence f({21})>=1.
These are local lower certificates,not an inference from paid-center labels.

Actual baseline covers for selections5,11(mask5) and8,11(mask6) supply the two
zero pair upper bounds. Their full literal residual covers are retained and
checked. The full paid upper bound is the repaired cover below. These facts
prove all FK1 hypotheses independently of the inherited cost table.

## FK3: explicit one-point exchange and its compatibility conditions

A general one-point exchange rule is elementary but needs its compatibility
conditions. Given a cover C,remove p in C and add q outside C. Every original
residual edge and old demand formerly hit only at p must contain q;every new
demand must meet C minus{p} or contain q. Then D=(C minus{p}) union{q} is a cover
of all residual/old/new constraints and has the same size. Checking only the
new demands is insufficient.

Here the actual saved C for mask67 has core intersection{1,2,3};the saved D
for mask71 has{2,3,9}. Both have size27. Outside this core they are identical.
The only residual edge losing its old hit when1 is removed is1-9-12,which9
hits. Edge012 retains2 and edge036 retains3;edge2-15-18 retains2. No old demand
contains1. The new center11 demands9,10;22,34;23,37. Only9,10 is missed by C;
adding9 meets it while retaining34 and37 for the other two demands.

All twelve actual demand hits of D are:

| center | first pair/hit | second pair/hit | third pair/hit |
|---|---|---|---|
|5|3,4 at3|23,35 at35|24,38 at38|
|8|6,7 at7|22,33 at33|24,39 at39|
|11|9,10 at9|22,34 at34|23,37 at37|
|21|4,29 at29|7,30 at7|10,31 at31|

Every named hit is asserted to be both an actual endpoint and a member of D.
The sole extra point above the component minima remains in the component
containing7:both C and D contain7 and36 there,versus baseline1. The core stays
at its baseline3,and the path retains31,53. Thus the repair uses a core exchange
without an extra payment or an implicit change elsewhere in the residual.
The exact residual/full source covers and all24 component changes are recorded.

Three failed candidates are retained. With no exchange,C misses9,10. Replacing1
by10 meets that new pair but misses residual edge1-9-12. Replacing1 by12 keeps
the residual covered but still misses9,10. These distinguish physical exchange
compatibility from mere cost equality or a choice of some endpoint.

## FK4: independent checks and precise remaining scope

The producer enumerates literal component primal covers and disjoint packings;
29 certificates prove24 baseline minima and five forced minima. It derives
all16 slice costs from FK1/local lower reasons and checks actual source uppers.
A separate named-edge exact hitting-set recurrence freshly recertifies these
29 minima and all16 complete residual selections,checks all16 availability
states and their complete Q/rZ attainers,and verifies each physical pair hit,
exchange and failed candidate. It imports no producer mathematics. Assertions,
resource bound,exact argv/version/SHAs/dated exits/raw-LF evidence are retained.

Nine top-level and34 nested input pins are checked before parsing. The actual
type0 rank countercontrol is inherited from pinned PR89,not newly recomputed.
All339 failed forced-selection probes and both earlier cache-limit histories
stay preserved in their source artifacts. Geometry is inherited from PR87,
not freshly rerun;there is no new arithmetic-realizability claim. Baseline61 AP
edges/maximumT9/fulltau31/originalresidual26/W2821/fullledger5642 are unchanged.

This supplies one conditional physical repair kernel. The other119 nontrivial
repairs,and general structural rank/repair hypotheses,remain to be explained.
Both assignments,global/prescribed recovery,universal weighted closure and
sharp5/9 remain open. PR79 correction/preimage/original thread preserved.
This is coordinator proof/audit,not assigned High/Medium execution,distinct
scientific/human acceptance or formal certification. No own approval or merge.

Execution summary: {"assignments_complete": false, "availability_states": 16, "base_Q": 2, "base_mask": 67, "base_rZ": 1, "baseline": 26, "cover_candidates": 332, "extended_Q": 3, "extended_mask": 71, "extended_rZ": 2, "failed_candidates": 3, "forced_queries": 5, "fresh_slice_minima": 16, "kind": "summary", "literal_pair_hits": 12, "other_nontrivial_repairs_prospective": 119, "packing_candidates": 97, "payment": 0, "physical_components": 24, "physical_repairs_explained": 1, "primal_packing_certificates": 29, "same_cost_swaps": 1, "universal_recovery": false}
Independent exact check: {"availability_states": 16, "exact_recurrence_cached_states": 263, "failed_candidates": 3, "forced_queries": 5, "fresh_slice_minima": 16, "geometry": "Inherited,not rerun", "kind": "independent_summary", "literal_pair_hits": 12, "other_nontrivial_repairs_prospective": 119, "physical_component_minima": 24, "primal_packing_certificates": 29, "same_cost_swaps": 1, "universal_recovery": false}

Both isolated record/default replays pass with Python3.12.16/assertions/-I -B/stdlib only. The producer uses332 primal cover candidates/97 packing candidates for29 matching lower-upper certificates. Separate recurrence263 cached states below500000 recertifies24 component/five forced/16 full minima. All16 availability states/complete attainers/12 actual pair hits/same-cost swap/three failed candidates checked. Geometry/type0 rank control inherited,not freshly recomputed. Exact argv/version/input-source-proof SHAs/dated exits/raw-LF logs and inspected probes retained. One of120 nontrivial repairs structurally explained;119 prospective. A failed attempt to select a saved composite exchange is preserved;all120 saved witnesses have one added selected center and one-point residual swap. This is metadata,not a physical explanation. Next audit tests a generalized free-block conditional template and its119-key fits/failures with actual labels/costs/compatibility. Nine next top-level+34 nested source pins supplied. Both broader assignments/global recovery remain open.
