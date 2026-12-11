# Why the complete four-port table has only two free parameters

The finite table now has a structural explanation. Private completion
pairs make the roots jointly free; if both connector spokes survive, a
size-nine selected set forces one fixed pattern and an isolated17-point
component. That component pays the two costly leaves together for one
extra point. If a spoke is absent, its completion is a separate triple.
These facts prove the entire16-entry table for the stated template.
This conditional template theorem is not unrestricted recovery or a new
universal density bound. AI proof/checks, pending distinct review; no human,
formal, novelty or new geometric-realization claim.

Source: PR47 bc0692dd193b6a57ce32278a79e08d33920f96dc and six pinned
next-four-port-structure inputs. Original100-point hosts are used here,
before adding(53,55,100). All earlier failures and controls remain.

## S1: private completion pairs reduce sixteen values to three

Suppose distinct completion triples are {r,u,u'} and {s,v,v'}, with both
u,u' private to the first and v,v' private to the second. Every cover can
be changed to contain r,s without increasing size: replace a selected
private point on each completion by its root. This also preserves any
forced points outside that completion's private pair. Thus roots are
jointly free, and an opposite root remains free with a forced leaf.
Forcing a root and its own private leaf costs exactly one extra, since
the leaf is then redundant. Applying these replacements and removing
redundant forced leaves gives, with ports(r,s,u,v) in least-bit order,

 [0,0,0,0,a,1,a,1,b,b,1,1,c,1+b,1+a,2],

where a=e(u),b=e(v),c=e({u,v}). Always a,b in{0,1} and
max(a,b)<=c<=a+b. For example, at mask13 force r,u,v: removing redundant
u reduces the problem to forcing r,v; replacing its opposite completion
point by r shows that remaining extra is b. This proves value1+b.
S1 is general under the private-pair hypotheses. Those hypotheses alone
do not imply c=max(a,b): PR47's disconnected two-path control has a=b=1,
c=2. We retain that countercontrol and require additional structure below.

## S2: the literal template and a forced selection pattern

The fixed55 edges are constructed as follows. Seven block triples are
{3i,3i+1,3i+2},0<=i<7, with connectors(0,3,6),(1,9,12),(2,15,18).
Centers21..28 have tree-port triples

 21:4,7,10; 22:4,8,11; 23:5,7,11; 24:5,8,10;
 25:13,16,19; 26:13,17,20; 27:14,16,20; 28:14,17,19.

Their three spokes use roots29..52 in this order. Every root except
29,32,35 has a disjoint completion triple, whose private pairs are53..94
in increasing root order. Append five core triples on{29,32,35,95..99},
with core maximum degree2. This last condition, not a cover table, is the
only core structure needed for this theorem. Actual CORE8 injections fit.

Let T consist of nine degree-three vertices, with every edge meeting T
at most once. All possible selected points lie in the two ten-point tree
groups plus C subset{29,32,35}. Each selected core port belongs to two of
the five core edges, all disjoint among selected ports, so2|T intersect C|
<=5 and at most two core ports are selected.

The fixed tree group(13,14,16,17,19,20,25,26,27,28) contributes at most4:
with0/1/2/3/4 centers selected, at most3/3/1/0/0 leaves are available.
Two centers agree on one block and disagree on two; three centers block
every leaf. Its only four-sets are all four centers or one center with
its three opposite leaves. This is an explicit local bound, not an
assumed additive minimum-cover decomposition.

Put p=(21,7,30),q=(21,10,31). If both survive deletion of T, then
21,7,10 are absent from T. The remaining variable tree points are
L={4,5,8,11},B={22,23,24}. For a selected center subset S of B, maximize
|S|+|X|+min(2,number of unblocked core ports) over compatible X subset L.
The eight maxima, in center-mask order(empty,22,23,22+23,24,22+24,
23+24,22+23+24), are

                5,3,4,3,4,4,4,4.

The unique value5 uses X={5,8,11}, S empty, and core ports29,32.
This small table follows from4 adjacent to5 and blocking29/32,5 blocking
35,22 blocking4/8/11/32,23 blocking5/11/35,and24 blocking5/8.
All128 choices of S,X and an independent full1024-subset check on the
ten remaining variable points are provided. The fixed group contributes
at most4, so a nine-set needs variable contribution at least5. Therefore

        T intersect variable vertices = {5,8,11,29,32}.

Additional core conflicts can remove this possibility but cannot create
another one. No assumption about realizability or the fixed branch's
cover number is used. Source maxima satisfy the stated nine-set contract.

## S3: the closed component supplies the missing joint-leaf relation

The forced pattern deletes every connection out of the following edges:

 (30,53,54),(31,55,56),(21,7,30),(21,10,31),
 (23,7,36),(36,61,62),(24,10,40),(40,69,70).

They form one closed17-point component. For example, the other21 spoke
is deleted by29; the7/10 blocks by8/11; the other23/24 spokes by5/8/11.
No core edge touches its points. Closure is checked in every occurrence.
The four completion triples are disjoint and the four roots30,31,36,40
cover all eight edges, so tau=4.

Forcing53 needs at least5 points: after its completion is covered, the
four disjoint edges p,(31,55,56),(36,61,62),(40,69,70) still need four
other points. The cover{53,21,31,36,40} attains5. The symmetric argument
forces55 at cost5. Forcing both leaves needs at least5, using the three
disjoint remaining edges p,(36,61,62),(40,69,70); the cover
{53,55,21,36,40} attains5. Thus a=b=c=1. Full independent enumeration
of all131072 subsets of the17 points checks every forced-port minimum.

If p is absent, its completion is a separate triple, hence a=0 and
c=b by disjoint additivity. If q is absent, b=0 and c=a. Combining with
the both-present case proves c=max(a,b), and S1 gives the full target
table, uniformly for this literal template and every admissible nine-set.
The theorem allows any five-edge degree2 core on the specified support;
it does not assert this template exhausts arbitrary recovery hosts.

## S4: finite verification, costs and remaining scope

All336 source hosts fit the template. All10170 maximum choices are
rebuilt from complete local lists/products; the independent checker
re-enumerates all local subsets. The spoke states occur: neither4860,
exactly one4830,both480. Both-spoke choices have the proved closed
component and a=b=1. One-spoke choices include288 with a=b=0 and4542
with one costly leaf. Every one of162720 old forced constraints matches
the structural prediction and separate actual minimum-cover computation.

The new root profiles5148/3582/960/480 and9690/480 baseline changes follow
as before through PR47's shift-corrected formula; no new geometry is
claimed. Its full true-t9 ledger5642, all routed/isolate/nonpositive costs
and known-optimal31-cover dependence are inherited unchanged. This local
old-profile audit does not remove that global dependence. Both assignments,
unrestricted recovery, universal300tau<=88n+53m and5/9 remain open.
