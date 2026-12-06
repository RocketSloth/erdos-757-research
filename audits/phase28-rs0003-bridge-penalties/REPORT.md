# Exact bridge penalties: two forced pairs and three source profiles

The proposed six-term penalty formula holds and simplifies to
d=min(e_Q({1,2}),e_Q({9,2})). In all2034 source interfaces,ports1/2 are
private twins in one component and9 lies in another. Their forced costs
therefore factor,with d=s+t. The complete table has three types and
penalties0/1/2 for96/528/1410 columns. We prove conditional identities and
matching-sensitivity criteria,with a complete finite independent audit.
Pending distinct review; no unrestricted recovery/density,human/formal or
novelty claim. Both assignments remain open.

[PROOF.md](PROOF.md) supplies J1-J4 and exact hypotheses. The general
two-private-edge lemma requires private new boundary vertices and distinct
external ports; it does not need degree2 or a known optimal full-host
cover. Twin factorization additionally requires the stated disjoint port
components. Matching sensitivity requires degree at most2. None of these
local cover identities proves W>=0 or global certifying-pool existence.
Source PR42 77bf3e14a168d081db6e210b3130a7f093d64fe9 and six pinned inputs.
For the application,J1 treats the recorded isolated Z as private boundary
points. Removing or padding these isolates changes none of the forced
minima on1,2,9; all49 vertices remain in the recorded auxiliary graphs.

## Complete table and structural evidence

Bit order(1,2,9),forced subsets0..7; these are not exact-presence bans.

| (s,t) | extras | all columns | realized-host columns | d |
|---|---|---:|---:|---:|
|0,0|0,0,0,1,0,0,0,1|96|96|0|
|0,1|0,0,0,1,1,1,1,2|528|528|1|
|1,1|0,1,1,2,1,2,2,3|1410|1290|2|

All16272 minima have explicit covers;24408 single-point marginals and
4068 port-component records are checked. Private-point extra equals
nu(dual)-nu(dual minus its edge),explaining root matching essentiality.
Port9 is isolated in1938 columns; the other96 have an11-point component
and zero matching sensitivity. The full2034 interfaces retain49 vertices/
16 edges and auxiliary boundary isolates. All Q vertices remain recorded.

The independent implementation uses complete component matching DP:
670 cached labeled tables/21338 states. It imports no producer,submitted
or prior mathematical helper. Producer direct hyperedge branching checks
all forced minima and actual augmented-A minima separately. Known d=a-q
agrees with both the six-term and two-pair identities in every column.

Realized case1 columns5/3/0 supply actual inherited penalty0/1/2 witnesses.
The fixed twin pair has excess1 even when each twin is individually free;
using only that pair overstates d on96 columns. Summing just the two twin
singleton costs underpredicts d on528 columns,where port9 must be paid.
Explicit q+d near-minimum covers give actual augmented covers.

A connected linear degree2 graph-only control,Q edges012 and{0,9,10},
has e(2)=e(9)=1 but joint e(2,9)=1,so separation cannot be omitted. Full
cover enumeration checks32 Q subsets and256 augmented8-point subsets.
No arithmetic realization or weighted counterexample is asserted for it.

The1914 realized-host and120 graph-only-host columns inherit the294/42
host split; no new geometry/reconstruction exclusion. Q/A are auxiliary
cover graphs. Originalt9,known full optimum31,all initial/nonpositive/
isolate/short/exact/long charges and full ledger5360 remain unchanged.
Previous matrix/invariance/omission/arithmetic controls stay intact.

## Reproduction and next controlled full-host test

Inspected Python3.12.16 stdlib,assertions enabled,isolated processes:

```bash
python3 -I -B scripts/construct_rs0003_bridge_penalties.py
python3 -I -B scripts/verify_rs0003_bridge_penalties.py
```

First --record captures and both default golden replays pass with exit0
and empty stderr. Manifests retain source/input/proof/executable/version/
argv/exit/raw+LF hashes; --record refuses overwrite. New proof/three-script
pinned CI retains thirteen inherited workflows; exact-head hosted results
are recorded on the review PR.

Next: add fresh point100 and edge(2,9,100) to the FULL source H,not merely
Q. Recheck graph hypotheses,arithmetic charts and maximum selected centers;
old t9/counts/ledgers cannot be assumed. The336 graph additions and882
three-orientation trials on294 chosen source realizations are prospective.
next-coupled-port-edge-inputs.json pins six sources and exact scope. A
nonpositive new coordinate is distinct from real-geometry failure; preserve
fixed source versus common translation/scaling. No new coupling verdict
is supplied here. Worker/access/cost/review/merge boundaries unchanged.
