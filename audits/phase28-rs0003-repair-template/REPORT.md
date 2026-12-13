# A generalized free-block template and all119 remaining repair checks

Every remaining saved nontrivial one-point repair fits the following conditional
template. All119 physical exchanges are checked with their literal residual,
old-demand and new-demand constraints. There are297 candidate choices of the
distinguished paid center:179 pass and118 fail explicit hypotheses. The finite
classification doesnot assert that arbitrary hosts or larger availabilities
satisfy the template or its ambient rank guard.

## RT1: complete conditional template for m>=1

Let X be a nonempty finite set of m centers and let z,w be distinct centers
outside X. Let f be a normalized,nonnegative,monotone integer excess function
on N=X union{z,w}. Suppose:

1. f(Y union{w})=0 for every proper subset Y of X,including the empty subset;
2. f(X)>=1 and f({z})>=1;
3. f(N)<=1.

Then f(S)=1 exactly when z belongs to S or X is contained in S;otherwise f(S)=0.
Indeed,the first class has cost at least1 by monotonicity and at most1 by the
full upper bound. A set in the other class is contained in
(S intersect X) union{w},where S intersect X is proper in X,so its cost is0.
This proves the formula for every subset without a separate full-table premise.

Put Q(A)=max(|S|-f(S):S subset A) and
rZ(A)=max(|S|:S subset A,f(S)=0). For M=X union{z},Q(M)=m,rZ(M)=m-1.
For N=M union{w},Q(N)=m+1,rZ(N)=m. In both cases the full selection uniquely
attains Q. Zero-rank attainers at M are all X minus one element;at N they are
those sets with w adjoined. The gap remains1 while one selected center is added
at the same excess cost1. For m1,this is two individually paid centers sharing
one payment,with a free added center;zero rank rises0 to1. For m2 it recovers
the four-center FK1 criterion. The statement also holds for larger m,although
the119 remaining actual instances here only use m1 and m2.

For completeness,the gap within N is positive exactly when M is contained in
the availability. If A misses an element of X,its whole free part
(A intersect X) union(A intersect{w}) is zero-cost,while adjoining z costs1 and
adds at most one credit;thus Q(A)=rZ(A). If A contains X but omits z,both the
zero rank and Q are m-1+indicator(w in A). If A contains M,the preceding rank
and full-selection calculation gives gap1,with or without w.

Actual excess functions tau(R plus activated demands)-tau(R) satisfy the general
normalization,monotonicity,integrality and nonnegativity assumptions. The other
hypotheses require proof or exact certificates;they do not follow from the word
"repair" or from equal costs of two saved witnesses.

## RT2: finite domain and all candidate hypotheses

Use exactly119 remaining keys from PR90's next-repair-obligations.json,excluding
the previously explained type10/67Ã¢â€ â€™71 control. Verify nine top-level then34
nested input hashes before parsing or execution. For each original minimal M,
actual added selected center w and chosen S=M union{w},try every z in M and
X=M minus{z}. Retain every proper-Y cost query,all three other cost bounds,
the actual labels and every failed hypothesis,without symmetry or uniqueness
assumptions. Passing candidates are checked against the entire selection slice.

The119 cases comprise60 m1 and59 m2 repairs. Each m1 case admits both choices
of the paid distinguished center;each m2 case admits one. Hence179 candidate
splits pass. The other118 splits fail recorded exact hypotheses;there are no
unclassified keys. This certifies fits of a conditional template on a finite
domain,not automatic physical support in a new host.

The recorded availability A may strictly contain selected S. The template
applies to S. Recompute complete Q/rZ envelopes of A from PR89's fully
recertified costs,and check that their values equal the selected-slice values.
These ambient minima are inherited,not freshly recomputed here. An arbitrary
larger availability needs its own zero-rank guard:if rZ(A)<=m and S is permitted,
the paid witness gives Q(A)>=m+1 and gap at least1. No such general ambient guard
is established by the finite matching observations.

## RT3: literal one-point compatibility for every saved exchange

For a saved old cover C and D=(C minus{p}) union{q},every residual edge or old
demand losing its last old hit must contain q. Every new demand must meet
C minus{p} or contain q. These conditions and p in C,q outside C prove literal
feasibility and equal size,by direct inspection of every constraint.

For each of119 saved exchanges retain C,D,p,q,the exact critical residual edges,
critical old demand pairs,new demand pairs missed by C,and actual endpoint hits
in D. Check original component memberships independently. Reconstruct both
residual/full source witnesses and every selected center label. Failure of C to
hit a new pair is recorded separately from successful exchanged D. Availability
doesnot itself activate all attachment pairs.

These are physical finite certificates in the pinned hosts. They do not give
a size-independent reason that a compatible point q exists or that the ambient
zero rank remains bounded in an arbitrary host. The next task isolates an
actual ambient rank guard and seeks local conflict/lower certificates for it.

## RT4: independent exact checks and preserved scope

The producer checks all candidate queries against the fully recertified source
and explicit original upper covers. A separate named-set checker freshly
recertifies the distinct union of selected-slice minima by an exact edge-branch
hitting-set recurrence,with independent component splitting and an unchanged
500000-state bound. Any cover hits a chosen edge e,so branching on each v in e
gives tau(E)=1+min(tau({d in E:v not in d}):v in e),with empty-family value0.
The independent program then checks every hypothesis/failure/formula/rank,
physical critical edge,pair hit and source witness. It imports no producer
mathematics. Assertions,exact argv/version/source/proof/input SHAs,dated exits
and raw/LF hashes are retained.

Geometry and the type0 rank catch-up control are inherited,not freshly rerun.
The first physical kernel/three failures,339 forced-selection transport failures,
both earlier cache-limit attempts,unsuccessful composite-target search and PR79
correction/preimage/original review finding remain preserved. Source61 AP edges,
maximumT9,fulltau31,originalresidual26,W2821/fullledger5642 are unchanged.

The generalized theorem is conditional,and all119 finite hypotheses and physical
checks are supplied. General local support/existence and ambient rank proofs
remain open,as do both assignments,global/prescribed recovery,universal weighted
closure and sharp5/9. This is coordinator proof/audit,not assigned High/Medium
execution,distinct scientific/human acceptance or formal certification.

Execution summary: {"ambient_minima": "Inherited PR89,not freshly recomputed", "assignments_complete": false, "candidate_splits": 297, "failed_splits": 118, "geometry": "Inherited,not rerun", "kind": "summary", "m_histogram": {"1": 60, "2": 59}, "no_exchange_failures": 119, "passing_splits": 179, "physical_same_component_histogram": {"True": 119}, "remaining_repairs_audited": 119, "repair_fit_histogram": {"1": 59, "2": 60}, "selection_slice_union_minima": 78, "template_exceptions": [], "universal_recovery": false}
Independent exact check: {"ambient_minima": "Inherited PR89", "candidate_splits": 297, "exact_recurrence_cached_states": 845, "failed_splits": 118, "fit_histogram": {"1": 59, "2": 60}, "fresh_union_minima": 78, "geometry": "Inherited,not rerun", "kind": "independent_summary", "no_exchange_failures": 119, "passing_splits": 179, "physical_same_component_histogram": {"True": 119}, "remaining_repairs": 119, "universal_recovery": false}

Both isolated record/default replays pass with Python3.12.16/assertions/-I -B/stdlib only. Exactly78 distinct selection-slice minima freshly recertified in845 cached recurrence states below500000;ambient minima inherited from PR89. All119 remaining audit occurrences/297 complete candidates/179 passing splits/118 failed splits/zero exceptions checked. There are60 m1 and59 m2 cases;all119 exchanges stay in the same actual residual component and119 unchanged old covers miss a new demand. The119 occurrences represent 12 distinct selected physical swaps;108 availabilities contain unused centers outside S. Source masks,labels,critical edges/old demands/new pairs/actual hits/full witnesses and every failed hypothesis retained. Geometry/type0 rank control inherited,not rerun. Next first local ambient rank target: {"Q": 3, "availability_mask": 79, "input_status": "Prospective local ambient-rank proof;cost-derived inventory,not structural lower certificates", "minimal_mask": 67, "minimal_positive_cost_masks": [3, 12, 64], "rZ": 2, "record_index": 80, "selected_mask": 71, "tid": 10, "unused_available_mask": 8, "zero_rank_attainers": [5, 6, 9, 10]}. Nine next top-level+34 nested source pins supplied. General support/rank/prescribed-host extension and both broader assignments remain open.
