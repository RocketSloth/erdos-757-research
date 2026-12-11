# Joint leaf cost survives arbitrary boundary gluing in this template

For the literal source template, forcing BOTH private leaves53 and55
costs the maximum of forcing either alone, even after replacing the right
branch by ANY branch sharing only12,15,18. This is a conditional structural
theorem: a missing spoke leaves a standalone completion, while two present
spokes force a closed17-point component. It is NOT a rule for arbitrary
cover graphs. Two small auxiliary graphs below give the strict failures
(a,b,c)=(0,0,1) and(1,1,2). No arithmetic/full-host extension, universal
recovery/density, human/formal validation or novelty claim is made.

This is existing coordinator proof/AI audit, pending distinct review.
The full finite source domain has10170 maximum-T9 choices over336 labeled
100-point hosts:9570 choices in294 realized hosts and600 in42 graph-only
hosts. Six inputs are pinned at PR50
4f8156230a3a22b228e5991321fd3ce6d9de26cb. No coordinate trial is added.

## J1: general four-state gluing and the exact interaction test

Let A,B have disjoint edges and vertex intersection exactly Z, with
u,v in A outside Z. For L in{empty,u,v,both}, define a_L(S) as the minimum
A-cover containing L and meeting Z EXACTLY in S. Define b(S) similarly
for B. Infeasible exact patterns have infinity. If a common finite pattern
exists, restriction and union of covers prove

    M_L = tau(A union B;L) = min_S(a_L(S)+b(S)-|S|).        (J1)

Put m=M_empty, w(S)=a_empty(S)+b(S)-|S|-m and
d_L(S)=a_L(S)-a_empty(S) on common feasible patterns. Adding L preserves
the exact boundary pattern, so0<=d_L(S)<=|L|. Then

    e_L=M_L-m=min_S(w(S)+d_L(S)).                         (J1b)

Thus c=e_both equals max(a=e_u,b=e_v) exactly when some common feasible S
has w(S)+d_both(S)<=max(a,b). This is a general exact criterion, not a
claim that the separate minima have a common minimizing pattern. Always
max(a,b)<=c<=min(a+1,b+1); with a,b in{0,1}, strict excess is possible
only as(a,b,c)=(0,0,1) or(1,1,2). Both are attained in J4.

## J2: conditional template theorem for every right branch

Start with the literal55-edge base from the source: seven block triples,
three connectors,24 spokes of centers21..28, and21 singleton completion
triples. Add a five-edge core on29,32,35,95..99 of maximum degree2, with
no other base incidence on its internal points. Let T be an independent
degree-three nine-set: each edge meets T at most once. The source336
CORE8 injections meet these hypotheses; the statement does not assert
that they exhaust other hosts/cores. Form the old residual before adding
(53,55,100). Cut W=12..20 union25..28 union41..52 union71..94 as in PR50;
the left piece A includes the two crossing edges(1,9,12),(2,15,18), and
Z={12,15,18}. Keep all residual vertices, including isolates.

Let P=(21,7,30),Q=(21,10,31), with completions
U=(30,53,54),V=(31,55,56). Set p,q to their residual presence bits.
The completion triples ALWAYS survive: their points have degree at most2
in the original host and cannot belong to T. Only P meets U elsewhere,
and only Q meets V elsewhere; neither completion meets Z.

If p=0, U is a standalone triple. Replacing its cover point by53 costs
nothing in every exact boundary pattern, even when55 is forced. Hence
a_u=a_empty and a_both=a_v pointwise. If q=0, similarly a_v=a_empty and
a_both=a_u. These equalities survive J1 for EVERY feasible b; they imply
c=max(a,b). This includes p=q=0.

If p=q=1, T avoids21,7,10. Its fixed side consists of the six ports
13,14,16,17,19,20 and centers25..28 and has size at most4. With no chosen
center, at most one port per block pair gives at most3. One center leaves
three available ports, giving at most4. Two centers forbid five ports,
giving at most3; three forbid all six, giving at most3; four give4.
Other degree-three choices are the remaining tree points
4,5,8,11,22,23,24 and core ports29,32,35. A chosen core port has core
degree2; independence and five core edges allow at most two such ports.

For each subset X of those seven tree points, test independence in the
literal base and let h(X) be the available core ports. The score bound is
|X|+min(2,|h(X)|). The COMPLETE128-row certificate groups its maxima by
chosen-center mask22,23,24 as

    mask:       000 001 010 011 100 101 110 111
    max score:    5   3   4   3   4   4   4   4.

The ONLY tree subset with score5 is{5,8,11}, with available ports29,32.
Since T has9 points and the fixed side has at most4, equality is forced:
its variable part is{5,8,11,29,32}. Substituting these five deletions into
the literal base leaves the component containing21 EXACTLY

    U,V,P,Q,(23,7,36),(36,61,62),(24,10,40),(40,69,70).     (J2g)

It has17 vertices and no point of Z, so replacing B cannot touch it.
Its four forced minima are(4,5,5,5). For the unforced lower bound use
the four disjoint completion edges. With53 forced, the disjoint remaining
edges P,V,(36,61,62),(40,69,70) give another four points; the55 case is
symmetric. With both forced, P,(36,61,62),(40,69,70) give three more.
Attaining covers are respectively
{30,31,36,40}, {53,31,7,36,40}, {30,55,10,36,40},
{53,55,21,36,40}. Thus all three nonempty forced rows equal the unforced
row plus1 pointwise, and J1 gives a=b=c=1 for every branch.

This proves c=max(a,b) under the stated literal-template/nine-set
hypotheses for ANY glued branch meeting A only in Z. The newly glued
graph is not asserted to preserve the original maximumT9, degree bound,
arithmetic realization or full-host cost ledger. Those remain source
properties. We did not interchange min and max on arbitrary arrays.

## J3: complete finite four-by-eight profiles

The cut has49/45 residual vertices and18/15 edges, sharing exactly Z;
the union has91 vertices/33 edges. All10170 choices are rebuilt from the
actual degree-three conflict graph, including full local maximum-set
enumeration with no symmetry/geometry cut. There are720 distinct literal
left pieces and five right pieces. Each left has four rows of eight
exact boundary profiles, with explicit covers; right pieces have eight.
This is23080 exact forced/banned constraints. A separate checker uses
degree2 edge-intersection matching lower bounds after deleting forced
edges and banned points; singleton/two-point edges and isolates are kept.
An empty edge is infeasible. No old mathematical helper is imported.

Order S by bits12,15,18, least significant first. Subtract the SAME
k=min a_empty from every row, storing k explicitly in each catalog.
The720 catalogs have NINE normalized four-row types. Put

    G=(0,0,0,0,0,0,1,1), H=(0,0,0,1,0,1,1,2),
    C=(0,1,1,2,1,2,2,3), D=(1,1,1,2,1,2,2,3).

X+1 means add1 to all entries. Row order is empty,53,55,both.

|type|four rows|source occurrences|
|---|---|---:|
|0|G,G,G,G|3420|
|1|G,G,G+1,G+1|2430|
|2|H,H,H,H|1440|
|3|H,H,H+1,H+1|720|
|4|C,C,D,D|480|
|5|G,G,H,H|240|
|6|G,G+1,G,G+1|480|
|7|G,G+1,G+1,G+1|480|
|8|H,H+1,H,H+1|480|

All source table entries are feasible. Arbitrary b may include infinity;
the all-infinite b has no cover and is excluded. All65535 remaining
numeric vectors in{infinity,0,1,2}^8 are checked against all nine types
(589815 controls). These auxiliary arrays need not be realizable.
The all-branch theorem is J2, not a finite inference.

The actual first four right rows have b(S)=12+|S|; the fifth has b(S)=15.
These are freshly verified from literal triples and witnesses. Gluing
recovers old leaf excesses(0,0,0,0),(0,0,1,1),(0,1,0,1),(0,1,1,1)
in counts5148,3582,960,480. Presence states(p,q)=(0,0),(0,1),(1,0),(1,1)
have counts4860,3870,960,480. All three J2 factorization cases are checked
on the actual literal components and every boundary pattern.

## J4: failed unrestricted rule, with literal auxiliary controls

The three-edge path

    (53,12,101),(12,15,102),(55,15,103)

has tau2. Covers{53,15} and{55,12} show either leaf is free. Both leaves
miss the middle edge, so the joint minimum is3: (a,b,c)=(0,0,1).
The two disjoint two-edge paths

    (101,102,103),(102,104,53),
    (105,106,107),(106,108,55)

have tau2 but forced minima3,3,4: (a,b,c)=(1,1,2). In either example use
the empty right graph on Z, with b(S)=|S|. Both controls are linear
3-uniform degree2 hypergraphs and have full exact boundary witnesses and
independent minima. They refute an unrestricted joint=max claim; neither
is a new arithmetic or admissible full-host extension. The earlier
closed17-point/two-path controls are preserved, not superseded.

## J5: fresh old/new root controls and unchanged costs

For every source selection the independent implementation freshly checks
the four old forced leaf minima, the old root subsets30/31 (all free),
and the four actual root minima after adding(53,55,100). Its delta is
min(1,a,b), with9690 unchanged residual minima and480 raised by1. The
new root profile is(0,b-delta,a-delta,1-delta), reproducing the old source
counts5148,3582,960,480. These are actual graph computations, not just
substitutions of inherited tables. The original maximumT9, every routed/
isolate/nonpositive/full cost and ledger5642, known-optimal full31-cover
dependence and294/42 geometry scope remain unchanged and clearly
separate from the auxiliary branches. The full earlier16-entry four-port
tables remain inherited. Both assignments/global questions stay open.
