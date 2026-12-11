# Why exactly288 one-spoke choices are free, all on the q side

The asymmetry comes from two specific boundary mechanisms. One variable
pattern is free only for the fifth fixed-branch choice, giving96 cases.
A different pattern is free for the first four fixed choices when the
sole remaining core edge avoids29, giving192. Every p-only choice has
a closed saturated component and costs1. This supplies a conditional
template proof of the288/0 split, not unrestricted recovery or a new
universal bound. AI proof/separate checks, pending distinct review; no
human/formal validation, novelty or new geometric-realization claim.

Inputs: PR48 f5146f14f5fc4da8594887de6c94d8baf33d6de2 and its six pinned
next-one-spoke-exposure sources. Use the original100-point hosts and
residuals before adding(53,55,100). The literal template and private-pair
completion labels are those of PR48 S2. Both assignments/global questions
and worker/access/cost/review/merge boundaries remain unchanged.

## E1: a general private-pendant exposure criterion

For a linear degree-at-most2 hypergraph,let J be its edge-intersection
graph. A cover point covers at most two edges,so assigning edges to cover
points yields a matching and tau=m-nu(J). Conversely a maximum matching
plus one point per unmatched edge supplies a cover of that size. Isolated
hypergraph points have zero minimum-cover cost,not an omitted ledger charge.

Let a private leaf u belong to completion edge A,whose only dual neighbor
is spoke P. Put E=J minus vertices A,P. A maximum matching can always
contain AP:replace any edge incident with P by AP,or add AP if P is free.
Thus nu(J)=1+nu(E). Also

 nu(J-A)=max(nu(E),1+max_{x neighbor of P in E} nu(E-x)).

The second alternative is absent for an empty neighbor set. Forcing u
covers A and gives extra nu(J)-nu(J-A). Therefore u is free exactly when
some exterior neighbor x satisfies nu(E-x)=nu(E). Only the component of
E containing x matters;all other matching numbers cancel. Retain its
other vertices,including isolates after x is deleted. This is a general
conditional local identity,not a statement that every recovery host has
such a completion/spoke structure.

## E2: eight variable patterns exhaust one-spoke nine-sets

Use PR48's fixed-group cap4 and the variable tree group's analogous
cap4. The latter's only four-sets are all centers21..24 or a center and
its three opposite leaves. They leave at most one eligible core port
(zero for all centers or center23's four-set). A smaller tree set adds
at most two core ports,by the five-core-edge incidence count. Hence the
variable contribution is at most5. A selected nine-set therefore has
four fixed and five variable points. Independent enumeration of all8192
variable subsets with the core-port cap2 verifies this small lemma.

Exactly one spoke requires21 absent and exactly one of7,10 selected.
The eight possible variable five-sets and their local behavior are:

| name | variable selected set | behavior |
|---|---|---|
|P-A|8,10,23,29,32|isolated completion/spoke pair|
|P-B|5,8,10,29,32|closed saturated chain|
|Q-A|4,7,11,24,35|isolated pair|
|Q-B|5,7,11,29,32|closed saturated chain|
|Q-C|7,11,24,29,32|isolated pair|
|Q-D|7,11,24,29,35|isolated pair|
|Q-E|7,11,24,32,35|remaining-core-edge switch|
|Q-F|7,22,24,29,35|fixed-branch switch|

Actual core conflicts can remove rows but cannot create another one.
The fixed five choices are the four center/opposite-leaf sets and all
centers25..28. In the first four,all three fixed block triples disappear;
in the fifth they remain and all fixed spokes disappear. This is the
literal boundary distinction;conflict separation alone does not prove
minimum-cover additivity.

## E3: explicit exterior graphs certify every marginal

For an isolated pair,E has no neighbor of P,so extra1. For P-B/Q-B,
the relevant exterior is a three-node path S0-S1-S2,with one private
completion node Li attached to each Si. The boundary is S0. Pairing each
Si with Li is perfect,so deleting S0 drops nu from3 to2:extra1.
These are closed components,independent of the core/fixed choice.

For Q-F name the exterior nodes by their literal hyperedges:

 X=(9,10,11),Y=(23,11,37),Z=(37,63,64),D=(1,9,12),
 C=(0,1,2),G=(0,3,6),B=(3,4,5),H=(2,15,18).

Their dual edges are XY,YZ,XD,DC,CG,GB,CH;the boundary neighbor is X.
The first four fixed choices give exactly this eight-node graph. Matching
YZ,XD,CH,GB is perfect,so deleting X lowers nu4 to3. The fifth adds
F0=(12,13,14) at D and F1=(15,16,17),F2=(18,19,20) at H. Now the
matching YZ,DF0,GB,HF1 avoids X and has size4. Vertex cover{Y,D,G,H}
has size4,so X is exposable and the leaf is free.

For Q-E the base exterior dual path/branches are

 N-B-G-C, C-D, C-H,

where N=(21,4,29),B=(3,4,5),and C,D,G,H are as above. The boundary
neighbor is N. Selecting degree2 core ports32,35 removes four distinct
core edges,leaving exactly one edge K. It adds a pendant dual node at N
if29 belongs to K;otherwise that core edge is a separate component.
The fifth fixed choice again adds DF0,HF1,HF2. Complete matching and
vertex-cover witnesses certify the following values,with isolates kept:

| fixed choice |29 in K|nu(E)|nu(E-N)|leaf extra|
|---|---|---:|---:|---:|
|first four|no|2|2|0|
|first four|yes|3|2|1|
|fifth|no|4|3|1|
|fifth|yes|4|3|1|

For example,the first row has matching BG,CD and vertex cover{B,C};
after deleting N,use matching BG,CD and cover{G,C}. For the last row
use matching NK,BG,DF0,HF1 and cover{N,G,D,H};after deleting N,use
BG,DF0,HF1 and cover{G,D,H}. Every row's witnesses are supplied. All
named exterior graphs are derived from literal edge deletions and checked
against actual connected components in every source occurrence.

## E4: the288 count and preserved scope

In literal CORE8,seven points have degree2 and one degree1. Among the
21 pairs of degree2 points,13 share a core edge:four edges contain
three such points and one contains two. Linearity prevents double counting.
Thus there are8 unordered/16 ordered independent degree2 pairs.
Every two-core-port row has16*6=96 eligible labeled injections. Q-A has
7*7*6=294,requiring only port35 to have degree2. Each has five fixed
choices. These give4830 one-spoke selections in all336 labeled injections.

Q-F contributes96 free choices from its fifth fixed row. For Q-E,each
ordered pair32,35 leaves six possible points for port29;exactly three
lie outside the remaining three-point core edge. Thus48 injections times
four fixed rows give192. Total free288,all q-only;costly4542 consist
of960 p-only and3582 q-only. Finite checks recover every count and all
actual forced minima. The two mechanisms are96+192,with their distinct
boundary/core hypotheses stated explicitly.

The inherited5148/3582/960/480 root profiles,9690/480 baseline changes,
full true-t9 ledger5642 and every routed/isolate/nonpositive cost remain
unchanged,including known-optimal31-cover dependence. Source294 realized
hosts/9570 total choices and42 graph-only/600 are inherited,not new
coordinate trials. The disconnected two-path countercontrol and earlier
closed17-point proof remain. No arbitrary-host template exhaustion,
unrestricted pool theorem,global weighted bound or solution is claimed.
