# Four possible root responses replace a canonical-only joint cost

The pure joint root cost[0,0,0,1] holds for5148 maximum selections,not
all10170. Another3582/960 choices have profiles[0,1,0,1]/[0,0,1,1],
and480 have[0,0,0,0] after their minimum rises. Every old root pair is
jointly free. This complete finite result and conditional structural
reduction do not prove unrestricted recovery/density or a universal bound.
AI independent implementations,pending distinct review;no human/formal,
novelty or new geometric-realization claim.

[PROOF.md](PROOF.md) supplies P1-P4. Six inputs are pinned at PR46
9a12e60659cc4dd48b39436aa85d9c741cec9bad. Domain completeness is inherited
from its complete maximum lists/products;this audit freshly rechecks every
selection/order/label/injection/component mapping without omitting cases.

## General identity and conditional explanation

For an old-vertex constraint A and fresh edge(u,v,w),
e_plus(A)=min(1+e_old(A),e_old(Au),e_old(Av))-delta. This is a general
cover partition proof. Private-leaf redundancy,old jointly free roots
and opposite-root/leaf cross-free conditions imply the conditional table
(0,b-delta,a-delta,1-delta),where a=e_old(u),b=e_old(v),delta=a*b.
Every finite instance satisfies those exact hypotheses. No claim removes
the cross-free or jointly-free assumptions for arbitrary hosts.

| endpoint marginals a,b | new roots(empty,30,31,both) | choices |
|---|---|---:|
|0,0|0,0,0,1|5148|
|0,1|0,1,0,1|3582|
|1,0|0,0,1,1|960|
|1,1|0,0,0,0|480|

The old root profile is0000 throughout. Root joint defect is1 for5148
choices and0 for5022. All four new profiles have inherited realized
witnesses. First realized witnesses are case1/choice0,case1/choice10,
case12/choice15 andcase12/choice25 respectively. The last is exactly the
earlier25->26 selection. Graph-only hosts contribute400 pure-joint and200
single-root cases;realized hosts contribute4748/3382/960/480 by table row.

All162720 old four-port and40680 new-root forced constraints are checked.
A703-component labeled catalog has11248 projected local forced entries,
with explicit optimal covers. Producer hyperedge branching and independent
complete dual matching tables (289872 states) agree on actual forced minima;
the update formula is checked afterward. All245820 new component occurrences
and true-t9 full ledger5642 retain isolates/nonpositive/initial costs.
Known-optimal31-cover dependence remains conditional. No new large vertex
cover powerset enumeration is claimed.

## Exact failed shortcuts and a separate graph-only control

Canonical joint increment applied everywhere fails5022 choices. Omitting
the delta shift fails1920 entries,including empty A. Baseline increases
can pay the new joint constraint;root cost cannot be compared without
subtracting the correct old/new minima.

Two disjoint two-edge paths give a separate graph-only control with
roots2/7 and private leaves0/5. It satisfies P2,with both leaf marginals1,
but their joint old extra is2 rather than this finite family's1. Adding
fresh10/edge(0,5,10) gives tau3 and free roots,as P2 predicts. Independent
all1024 old/2048 new subsets check this control. It is disconnected,with
no arithmetic or advertised-full-host counterexample claim. P2 does not
force the entire16-entry finite table;additional structure is necessary.

## Reproduction and next structural task

Inspected Python3.12.16 stdlib,assertions enabled,isolated exact runs:

```bash
python3 -I -B scripts/construct_rs0003_root_profiles.py
python3 -I -B scripts/verify_rs0003_root_profiles.py
```

First --record captures/default golden replays retain source/input/proof/
executable/version/argv/exit/raw+LF evidence and refuse overwrite. I/O-only
harness adapts prior inspected code;no mathematical helper is imported.
Proof/three-source-pinned CI retains seventeen inherited workflows;exact
head results are on the review PR. All prior failed approaches remain.

Next derive a uniform structural explanation of the entire old four-port
table for this fixed host/max-selection family,particularly why joint
leaf extra=max(a,b). That additional reduction is finite evidence here,
not yet a general theorem. Preserve the graph-only countercontrol and
exact scope. Six pinned sources/acceptance are in
next-four-port-structure-inputs.json. Both assignments/global questions and worker/access/cost/
scientific-review/merge boundaries remain unchanged.
