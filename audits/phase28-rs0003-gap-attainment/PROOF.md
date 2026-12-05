# Actual integer-host attainment of the225/256 rank-three gap

The sharp leaf-hit probability from PR37 is attained by the actual long
gap, including in connected integer(4,5) hosts whose residual components
are all positive. We give both rank-three templates, with every spoke and
unchosen endpoint specified. The same examples also show why a poor
half-retained route is not a weighted counterexample or an all-pool failure:
other choices give positive certificates, and exact full-host slack stays
positive. This is a finite constructive proof/AI independent checks,
pending distinct review, not a universal density result or human/formal
certification. Previous artifacts remain unchanged.

Inputs: PR37 f4182fb21e9a7e04cc46500d14d46cab37a6beca and its six
next-attainment-input pins; original FC/SF/SL definitions and H1/R1-R3.

## A1: two literal templates and four full hosts

There are seven disjoint blocks B_b=(3b,3b+1,3b+2), b0..6. Allocate
connector incidences to the next unused vertex in each block. Use block
triples(012,034,056) for the star and(012,234,456) for the path/chain.
These expand respectively to connectors(0,3,6),(1,9,12),(2,15,18), and
(0,3,6),(7,9,12),(13,15,18). Each leaf block has two private vertices,
meaning vertices not in a connector. There are six star leaves and five
path leaves. Put the first three ordered leaves in cluster A and the rest
in cluster B. Introduce centers21..24 and25..28 respectively.

Every center in a cluster requests one private vertex in each of its
leaves. On its first,second,third leaf, the four sponsors use the perfect
matchings01|23,02|13,03|12: the first pair requests the smaller private
vertex, the other pair the larger one. Each private vertex has exactly
two requesting sponsors. Every tree spoke is(center,requested vertex,fresh
vertex). The star centers already have three spokes. Each path cluster-B
center has only two tree spokes and gets an additional spoke to two new
vertices; its fixed request is the first new vertex. Those third spokes
are required, not optional missing data.

The bare hosts consequently have n53/m34 (star) and n57/m34 (path), with
t8. Their residual is the21-point tree plus24 or28 isolates. To form the
completed versions, attach a residual triple with two fresh new vertices
to EVERY one of those isolates. This gives n101/m58 and n113/m62. Each
completed residual is the tree plus24 or28 disjoint singleton triples,
so every residual component is positive-L: the rank-three tree has L27,
and a singleton triple has L72. Bare isolates instead have L=-123 and must
not be discarded. The certificates retain literal values,edges,routes,
all labels and all256 selected-center subsets for each of the four hosts.

Selected T is exactly the eight new centers. It is NOT the set of all
degree-three vertices: twelve star private vertices or ten path private
vertices also have host degree3. Each edge meets T at most once, T is
independent, and it is maximal among degree-three vertices since every
outside degree-three vertex shares a spoke with T. The finite checks also
prove T has maximum possible size8: their conflict graphs on20/18 degree-
three vertices have no independent nine-set. F7 is tested at ALL20/18
possible degree-three centers, not just T. The stronger original helper
requiring T to equal all degree-three vertices is therefore inapplicable
and is not imported.

## A2: actual positive integer coordinates and full hypotheses

Start on B0 with values0,1,2. Repeatedly take the first pending block or
connector with exactly one assigned vertex x_old; assign its two new
vertices u=10(max assigned value+1), v=2u-x_old. After all base vertices
are assigned, double their values. Put B=100(max doubled value+1), and
give center21+a the value2B^(a+1), a0..7. On a tree spoke, give its new
other endpoint the integer midpoint of its center and requested vertex.
On a path's additional spoke use u=10(max current value+1),v=2u-center.
On every completion triple rooted at f use the same u,v rule with f in
place of the center. Finally translate every value by1. These are finite
explicit recipes, not an unproved arbitrary-gluing theorem. Full coordinate
lists and exact geometry checks are supplied; the largest has158 digits.

For each host the checker verifies distinct positive integer values, ALL
distinct-index pair sums, every AP triple, exact equality of AP edges with
the advertised graph, and injective AP middles. It verifies linearity,
subcubic degrees, connectedness, the selected-center conditions and full
F7 exclusion. Pair-sum injection plus linearity imply(4,5): a repeated
distance on disjoint pairs would repeat a pair sum; overlapping equal
distances form an AP. Two different AP triples on four vertices would
share at least two vertices, contrary to linearity, so at most one of the
six pairwise distances repeats. Every contained AP has a distinct internal
middle, giving hereditary m(S)<=|S|-2 for |S|>=2. No claim of brute-force
all vertex subsets or four-sets on the101/113-point hosts is made.

A failed recipe control repeats the same sponsor matching on two leaves.
Two centers then share two requested private vertices. Making all their
fresh endpoints midpoints forces a parallelogram among four of those
fresh values; its two pair sums agree and it has fewer than five distances.
This rejects that midpoint construction, not every arithmetic realization
of that graph. A separate missing-third-spoke control leaves four path
centers at degree2 and violates the stated T hypothesis.

## A3: all outcomes attain the actual sharp gap

All fixed requests in the tree are private leaf vertices. Each center hits
every leaf of its cluster. Thus all leaves are hit exactly when at least
one center from EACH four-center cluster is retained. No connector is hit.
If a leaf is unhit, H4 rules out a gap. If all leaves are hit, the star has
full Hall defect2 and short defect1; the path has full defect1 and short0.
The duplicate-request term cancels. Hence, pointwise for all256 subsets,

    Delta=1_(cluster A nonempty AND cluster B nonempty).

At independent half retention the actual gap expectation is therefore
(15/16)^2=225/256. All other residual components use exact cost, so they
create no long gap. Combining these actual hosts with PR37's upper bound
proves sharpness of this CONDITIONAL fixed-route probability cap, including
with empty preload and an all-positive residual. It does not prove every
route/pool has that gap or establish a new weighted bound. Deterministic
preloading retains the separate full initial/long charges of H1.

## A4: exact minima, short costs and routes that certify positive slack

For every tree request set A, the producer computes the exact forced cover
by branching on uncovered edges. The independent checker uses a different
vertex-to-edge-coverage dynamic program covering all vertex-cover choices.
Both compare the exact cost with the full Hall expression and its short
truncation for all256 subsets in each host. Isolate costs are the number
of forced isolates. Singleton-triple costs are max(0,|requests|-1).
The path's third-spoke requests cost one each in bare isolates and zero
in completed singleton triples; none are dropped.

In a bare host every unchosen fresh endpoint has degree1. If a center is
omitted from a cover, its tree spoke can be met at the requested private
vertex without increasing cost: replace its fresh leaf if necessary. On
a third path spoke, either of its two degree-one endpoints can similarly
be replaced by the fixed chosen one. Therefore the full minimum is exactly

    tauH=tauR+8-max_(D subset T)(|D|-total exact fixed-route cost).

All256 states are enumerated, giving maximum saving1 and tauH14 for both
bare hosts, with explicit covers. In a completed host R is a subgraph,
so tauH>=tauR. A minimum tree cover plus EVERY old fresh endpoint covers
H as well, attaining tauR. The minima and weights are exactly

    host          n   m   t  tauR tauH k   W
    bare star     53  34  8   7   14  1  2266
    full star    101  58  8  31   31  8  2662
    bare path     57  34  8   7   14  1  2618
    full path    113  62  8  35   35  8  2730.

Here full means singleton-completed; all four are full hosts. Every cover
and residual decomposition is verified explicitly. The bare endpoint-
domination argument is not applied to the completed endpoints of degree2.

At half retention the full/short expectations and H1 right side are

    bare star: 657/128,1089/256,52037/16
    full star: 657/128,1089/256,-2491/16
    bare path: 1457/256,77/16,115877/32
    full path: 945/256,45/16,27045/32.

Each full-minus-short mean is225/256, with remaining tree credit917/32.
Every original-t,nonpositive,initial and long term is charged once.
The negative half-retention ledger on the completed star is a lower bound
that fails to certify, not W<0. Even its SAME fixed private route has a
deterministic one-center subpool saving1 and ledger1124>0. Choosing instead
the old fresh endpoint on every spoke forces at most one vertex in each
singleton component, so its all-center exact excess is0 and saving8. This
alternative ledger equals2W:5324 for the completed star,5460 for the path.
It realizes the global optimal saving k8 there; the bare fixed-route
subpool realizes k1. No all-route/all-pool failure follows from one bad
half-retained route, and no minimal weighted counterexample is asserted.

## Remaining task

Actual integer-host sharp-gap attainment is supplied. The next bounded
experiment should couple several currently free other endpoints through
ONE shared CORE8 residual, starting with a precisely labeled three-port
injection. Keep graph feasibility, exact port/cover/pool costs and an
arithmetic extension into the prescribed host distinct. The new inputs
name a finite first domain and preserve every artifact and failed shortcut.
Neither a local abstract gluing nor a cutoff establishes that extension.
Both assignments, host-wide certifying-pool existence, universal density
and distinct scientific review remain open. Existing coordinator proof/
audit only; no change to worker/model/access/cost/approval/merge gates.
