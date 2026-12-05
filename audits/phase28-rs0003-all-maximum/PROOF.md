# All maximum-nine selections: complete finite census and failed invariance

Residual cover number and k depend on WHICH maximum nine-set is chosen.
This happens in every one of the336 shared-CORE8 graphs. The complete
10,170-selection census has tauR25..28 and k3..6, rather than the previous
one-choice tauR26,k4. Every maximum selection still has at least two
isolates; none has an all-positive-L residual. Known optimal31-covers lift
to exact routed certificates with ledger5360=2W for every selection.
These are finite graph results/AI independent checks, pending distinct
review, not universal recovery/density or human/formal/novelty claims.

Inputs: PR40 3a468aea89046e510976427618cefba328831e9b and its six pinned
next-all-maximum sources. The294 realized host graphs and42 prescribed-
source-only exclusions stay separate. Host coordinates and edges do not
change when T changes; prior arithmetic certification is inherited, not
claimed as10,170 new geometric realizations. No old mathematical helper is
imported or executed. All prior controls and artifacts remain unchanged.

## X1: complete maximum-set domain

The degree-three conflict graph joins two degree-three vertices whenever
some H edge contains both. A valid selected set is precisely an independent
set in this graph. Its two components have sizes10 and12/13. The10-vertex
component has maximum4 with exactly5 maximizing sets in every host. The
other component has maximum5 and the following complete distribution:

| vertices | maximum-set count | host count |
|---:|---:|---:|
|12|2|78|
|12|5|32|
|12|8|16|
|13|3|36|
|13|6|72|
|13|9|58|
|13|12|44|

Independence number is additive across disconnected components. A global
maximum must maximize each component separately, and any product of local
maxima is a global maximum. Thus all maximum sets have size9 and the full
domain is the Cartesian product, without symmetry cuts. Per-host global
counts10/15/25/30/40/45/60 occur78/36/32/72/16/58/44 times; total10,170.
The producer uses include/exclude recursion, keeping ALL tied maximizers.
The checker independently enumerates every local vertex subset. Literal
local lists, global nine-sets and product order are retained, with duplicate
checks. The previous canonical PR40 witness occurs in every host's list.

## X2: exact minima through degree-two dual matching

For every maximum T, each degree-three vertex outside T neighbors T, so
H-T has degree at most2. Removing T removes9 vertices and27 distinct edges,
giving nR91,mR33, including isolates. Full tauH31 and W2680 are unchanged:
the old T8 residual has disjoint tree/singleton/CORE8 lower bound31, while
the explicit31-cover of H supplies the upper bound, independently of T.

For any hypergraph K of degree at most2, put a dual vertex at each edge
and join two when a point belongs to both. Then

    tau(K)=m(K)-nu(dual(K)).                         (X2)

To prove the lower bound, assign each edge to a chosen covering point.
Each nonempty group has one or two edges. The two-edge groups form a
matching, so nu>=m-number_of_groups>=m-size_of_cover. For the upper bound,
choose the shared point of every edge in a maximum matching. For each
unmatched dual vertex choose any point in its hyperedge. Two unmatched
vertices cannot be adjacent, since their edge would augment the matching.
The added points are distinct and cannot equal an already selected matching
point (degree<=2). This covers all edges with m-nu points. Isolated H
vertices require no point in an unforced minimum; isolated DUAL vertices
are covered by any point in their nonempty hyperedge.

For forced A, discard every edge hit by A. The remaining edges are still
3-uniform of degree<=2 and contain no forced point. Thus exactly

    tau(K;A)=|A|+m(unhit)-nu(dual(K)[unhit]).         (X2F)

This also charges forced isolated vertices. The producer instead branches
directly on uncovered hyperedges. Its component minimum-cover witnesses
are checked against a separate complete dual-subset matching DP, and every
lifted forced cost is checked by X2F. Components have up to27 vertices but
at most13 edges. No exhaustive27-vertex-cover power-set search is claimed.
Complete vertex-subset enumeration would represent39,150,134,352 subsets;
the matching DP's expanded per-occurrence dual-subset capacity is5,970,396.
Actual catalog table sizes are separately recorded to distinguish sharing
from expanded counts. Numeric signatures are not isomorphism claims.

## X3: selection dependence and preserved full ledger

All255,510 residual-component occurrences retain their source labels,
edges, exact minima and W/gamma/L values, including33,360 isolates. Use
W=88n+53m-300tau, gamma=2W,L=53(n-m)-gamma. The selection census is:

| tauR | k | sum gamma | sum L | selections |
|---:|---:|---:|---:|---:|
|25|3|4514|-1440|3648|
|26|4|3914|-840|4872|
|27|5|3314|-240|1458|
|28|6|2714|360|192|

Per-host tauR spectra are{25,26,27} for52 hosts,{25,26,27,28} for170,
and{26,27} for114. Thus the old single-choice values are not invariant in
ANY host. Complete min/max witness selections are identified per graph.
The maximum achievable k over maximum-T choices is6 in170 hosts and5 in166;
the minimum is3 in222 and4 in114. This is selection optimization within
these finite graphs, not a new bound for arbitrary hosts.

Isolate counts2/3/4/5 occur3390/2460/2400/1920 times. Since every selection
has isolates of L=-123, none is all-positive-L. This does not show weighted
failure: W remains2680. The previous all-positive residual used maximal
T8, which is not maximum in the substituted graphs.

For each known optimal31-cover C, put D=T minus C and choose the least
labeled C endpoint on every D spoke. PR40's elementary lifting identity,
also immediate from the two cover inequalities, gives exact
e_R(A)=|D|-k and saving k. Producer direct forced-cover branching and
independent X2F checks verify every selection. All endpoint choices are
stored. For ALL selections, preserving original t9 and every exact cost,

    sum gamma-106*9+600*(|D|-sum e_K)=5360=2W.

The structural-credit change exactly compensates600 times the change in k.
All components are evaluated exactly, including positive, nonpositive and
isolated ones; no reserve or long cost is silently discarded. Dropping
isolates or transferring old k/t/components would break the identity.
Knowing an optimal full cover remains a hypothesis; this identity is not
a noncircular theorem selecting good pools or proving W>=0 universally.

The294 realized graphs contribute9570 selections; the42 graph-only graphs
contribute600. All tauR25/28 selections belong to realized graphs. The42
remain prescribed-source exclusions, not arbitrary reconstruction failures.

Next is a bounded structural account of the spectra: factor the five
choices in the fixed10-vertex conflict component from the variable CORE8
side, derive exact residual-cover contributions/charge compensation, and
state the scope of any extension beyond this finite family. A matching
numerical pattern or finite DP is not a universal recovery proof. Both
assignments and global300tau<=88n+53m and5/9 remain open; worker/access/
cost/scientific-review/merge boundaries are unchanged.
