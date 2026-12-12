# Exact coupled-factor minima and a conditional repair/rank criterion

All680 selections in the five specified coupled-factor domains now have fresh
exact minima and explicit source covers. This includes580 minima that the atlas
previously inherited and100 repeated union controls. The356 bounded extension
occurrences are reproduced. Every one of the342 persistent gaps has an explicit
repair witness that extends its original minimal paid selection;14 type0 cases
lose the gap by zero-rank catch-up. This is a finite classification and a
conditional criterion,not a general host recovery theorem.

## EM1: exact domain, constraints and complete algorithms

The input at PR88 2dcc2eef6b6ef4e09b3ee18bdffd34d1f56fab50 is
audits/phase28-rs0003-mechanism-atlas/next-extension-recertification-inputs.json.
Check its nine top-level and34 nested pins before parsing source certificates.
The original coupled factors have128,256,8,256,32 states for types0,10,14,35,39.
Outside coordinates are off. Their680 labeled selection keys are distinct;
the100 previously recertified union keys and580 specified remaining keys
partition this exact domain. Full-cube classification and general factorization
are inherited,not extended to unlisted factors or arbitrary hosts.

For each selection S construct residual edges plus every actual incident pair.
Remove duplicate/superset constraints,split the incidence components,and verify
actual source covers of each component and the whole residual/full host. Record
T labels,selected centers,baseline,tau,cost,credit,canonical constraint hash and
literal covers. Isolated points omitted by the constraint reduction do not
contribute to a cover minimum. Source vertices,full edges and geometry are pinned;
arithmetic geometry is inherited,not freshly rerun.

The producer uses binary vertex branching. For any vertex v of a nonempty family
E,a minimum cover either contains v or excludes v. Thus
tau(E)=min(1+tau({e in E:v not in e}),tau({e minus{v}:e in E})).
An empty edge makes the exclusion branch infeasible;sentinel1000 exceeds every
possible finite optimum on this101-vertex source. Choose a highest-incidence
vertex with deterministic ties. Force singleton constraints and split incidence
components at every recursive node,which preserve exactness:every singleton
point is mandatory and disjoint component cover minima add. A separate checker represents named vertices,
uses union-find components,and branches instead on an edge e:
tau(E)=1+min(tau({d in E:v not in d}):v in e).
Every cover hits e,so one branch applies;adding the chosen vertex proves the
matching upper bound. Both recurrences strictly reduce vertices/constraints,
cache exact values,retain assertions and enforce a500000-cache-state bound.
No producer mathematics is imported by the checker. Explicit saved primal covers
and independently reproduced exact lower values certify all680 minima.

## EM2: general conditional repair/rank lemma

Let R be any finite residual hypergraph and let each center have a finite family
of attachment constraints. Put tau0=tau(R),f(S)=tau(R plus demands(S))-tau0,
c(S)=|S|-f(S),Q(A)=max(c(S):S subset A),and
rZ(A)=max(|S|:S subset A,f(S)=0). These excess costs are nonnegative,integer,
normalized and monotone. No arithmetic realization is assumed in this lemma.

Let M be an inclusion-minimal availability with gap d=Q(M)-rZ(M)>0.
Then M is the unique Q-attaining selection at M. Indeed,any proper attaining
S would give Q(S)>=c(S)=Q(M)>rZ(M)>=rZ(S),contradicting minimality.
In particular,c(M)=Q(M).

Let U be disjoint from M,A=M union U,and let C be any minimum residual cover
for demands(M),of size tau0+f(M). Suppose a separately justified zero-rank
bound rZ(A)<=rZ(M)+b is available. Suppose J subset U has an actual residual
cover D for demands(M union J) with |D|<=|C|+a. Then

    Q(A)-rZ(A) >= d+|J|-a-b.

Proof:selection M union J is permitted in A and D gives
f(M union J)<=f(M)+a. Hence its credit is at least Q(M)+|J|-a.
Subtract the assumed zero-rank upper bound. In particular,a+b<=|J|+d-1
certifies a positive integer gap. C and D may differ by exchanges;D need not
contain C or be minimum. Only literal feasibility and its size bound are needed.
For any U,monotonicity gives0<=rZ(A)-rZ(M)<=|U|,but the sharper certified b
is essential when repairs consume some of the added-center budget.

This is a size-independent conditional lemma. Its hypotheses are not asserted
for every host. Finite evaluation of b is not a general rank theorem.

## EM3: finite repair certificates and the necessary rank hypothesis

For each of the356 source extension occurrences recompute Q,rZ and all attaining
selections from fresh minima. Check all4701 saved attainer witness occurrences
and339 failed stronger forced-selection transports from the previous atlas.
Availability and selecting every available center are different operations.

Choose among selections containing M and contained in A one of maximum credit,
breaking ties by fewest added centers and then smallest mask. Put J=S minus M,
a=f(S)-f(M),b=rZ(A)-rZ(M). Record its actual D,the old C,the add/remove exchange
and the conditional lower bound. Every one of the342 gap1 occurrences satisfies
a+b<=|J|,so has a literal certificate of EM2 in this finite domain. The14 other
occurrences are type0 gap disappearances. This proves finite witness existence
within the specified domain;it doesnot derive the repairs or rank bound from
general component structure.

The rank hypothesis cannot be omitted. At actual type0 M14,A15,the old selection
M remains feasible with J empty and a=0,yet Q stays2 while rZ increases1 to2.
Ignoring b would falsely infer a persistent gap. Its actual source cover,new
zero attainers and exact minima are retained as a countercontrol.

## Remaining obligation

The next bounded task is to decompose the342 actual repair exchanges into the
physical components of each original residual,retain each activated pair and
explicit payment/rank certificate,and test a proposed finite family of local
repair kernels. Seek a sufficient structural criterion for the repair/rank
hypotheses or an exact failed criterion,without assuming that equal costs imply
the same physical witness. The numerical EM2 test by itself leaves the general
structural rank bound and prescribed/global extension unresolved.

All prior mechanisms/failures and corrected PR79 proof/preimage/original review
thread are preserved. Both assignments,global recovery,universal300tau<=88n+53m,
and sharp5/9 remain open. This is coordinator proof/audit,not assigned High/Medium
execution,independent scientific/human acceptance or formal certification.

## Preserved resource-limit attempt

The initial binary recurrence reached its500000-cache-state assertion before
completion. Attempt1 stdout/stderr/manifest and original producer/proof/I-O
preimages are retained. The refined implementation forces singleton constraints
and splits components at each node without raising the bound or weakening
assertions. Only successful subsequent record/default replays certify results.

Execution summary: {"assignments_complete": false, "attainer_witnesses": 4701, "component_occurrences": 9127, "conditional_repair_certificates": 342, "exact_recurrence_cached_states": 11770, "extension_gap_histogram": {"0": 14, "1": 342}, "extension_occurrences": 356, "forced_selection_transport_failures": 339, "fresh_domain_minima": 680, "kind": "summary", "new_minima": 580, "payment_histogram": {"0": 342}, "rank_hypothesis_countercontrols": 1, "repair_margin_histogram": {"0": 342}, "union_controls": 100, "universal_recovery": false}
Independent exact check: {"attainer_witnesses": 4701, "component_occurrences": 9127, "conditional_repair_certificates": 342, "edge_recurrence_cached_states": 4950, "extension_gap_histogram": {"0": 14, "1": 342}, "extension_occurrences": 356, "forced_selection_transport_failures": 339, "fresh_minima": 680, "geometry": "Inherited,not rerun", "kind": "independent_summary", "new_minima": 580, "payment_histogram": {"0": 342}, "rank_countercontrols": 1, "union_controls": 100, "universal_recovery": false}

Both record/default replays pass with Python3.12.16/assertions/-I -B/stdlib only. The producer uses11770 cached states;the separate edge-branch checker uses4950,both below unchanged500000 bounds. Exactly9127 canonical component occurrences/680 full minima are certified;580 are new,100 controls. All342 persistent extension occurrences have payment0 and added-selection size equal to zero-rank increase,so the conditional gap lower bound is exactly1. There are120 nontrivial selected extensions and222 cases retaining the original selection. All356 envelopes/complete attainers/4701 witness occurrences/339 failed forced-selection probes and14 rank catch-ups reproduced. Initial producer/independent500000-cache failures,source preimages,dated manifests/logs are preserved;no bound/assertion relaxed. Geometry inherited from PR87,not rerun. First next physical repair: {"Q": 3, "added_selection": 4, "conditional_gap_lower": 1, "mask": 71, "minimal_mask": 67, "monotone_best_selection": 71, "payment": 0, "rZ": 2, "record_index": 878, "residual_add": [9], "residual_remove": [1], "tid": 10, "zero_rank_increase": 1}. Nine next pins and34 nested pins retained. Finite exact certification and a conditional lemma do not close either assignment or arbitrary-host recovery.
