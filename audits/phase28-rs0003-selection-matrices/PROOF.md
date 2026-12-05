# Structural maximum-choice matrices and a three-vertex boundary formula

The two conflict components do not give an additive residual-cover matrix.
Exactly222 of336 matrices have nonzero mixed differences,all on realized
hosts. We explain the entire matrix through a fixed branch and TWO crossing
edges: the first four rows are12+a_j and the fifth is15+q_j,where a_j is
the exterior cover number and q_j is its cover number after deleting those
two edges. Thus d_j=a_j-q_j is0,1 or2. This is a proved conditional boundary
formula plus a complete finite audit, pending distinct review, not universal
pool recovery/density,human/formal certification or a novelty claim.

Inputs: PR41 5a9bc8eac3d891db0585a407c52438c48ac97caf and its six pinned
next-selection-matrix sources. The graphs and coordinates are unchanged.
The294 realized graphs and42 prescribed-source-only exclusions remain
distinct. No old mathematical helper is imported or executed.

## Y1: a general exact boundary-gluing identity

Let A and B have disjoint edge sets and vertex intersection exactly Z.
For S subset Z, let f_A(S),f_B(S) be minimum cover sizes with the cover's
intersection with Z EXACTLY S (forced S and banned Z minus S). Then

    tau(A union B)=min_S [f_A(S)+f_B(S)-|S|].          (Y1)

Restricting a full cover gives the lower bound; gluing two exact-pattern
covers gives the upper bound. Infeasible patterns have value infinity,
not zero. This statement requires no independence between choices or
components, no uniformity and no degree assumption.

Suppose a branch B0 has boundary-isolated Z and an internal minimum b,
so f_B0(S)=b+|S|. Suppose a different branch B1 has constant profile c.
Then tau(A union B0)=b+tau(A),and

    tau(A union B1)=c+min_S(f_A(S)-|S|).              (Y1b)

If Z occurs in A only on crossing edges E*,put Q=A minus E*,retaining all
vertices. Every cover of A minus its boundary covers Q,so the last minimum
is at least tau(Q). Conversely a minimum Q-cover can avoid its isolated Z;
add ALL Z to cover E*,when each edge in E* meets Z. This proves equality.
Hence the second expression is exactly c+tau(Q). This is a size-independent
conditional identity for the stated boundary profiles, not for arbitrary
disconnected conflict components or unrestricted recovery hosts.

## Y2: the literal fixed branch and all eight boundary profiles

In the336 source graphs cut edges E*={(1,9,12),(2,15,18)}. The component
containing13 has49 vertices W; the other has51. W consists of12..20,
25..28,41..52 and71..94. It contains the three block triples
(12,13,14),(15,16,17),(18,19,20),the12 spokes of centers25..28,and
their12 disjoint singleton completions rooted at41..52:27 edges total.
Put Z={12,15,18}. B=H[W] and A=H minus B's edges,with vertex set
(V minus W) union Z,have only Z in common. A has54 vertices and33 edges.
The crossing edges are its only edges incident with Z.

The five fixed maximum choices, in source local-list order, are
(14,17,20,25),(14,16,19,26),(13,17,19,27),(13,16,20,28),and
(25,26,27,28). They remove four vertices and12 distinct B edges each.
For the first four choices all three block edges disappear; the branch
residual consists of12 disjoint completion triples and three surviving
spokes,plus the three boundary isolates. Choosing the12 completion roots
covers every remaining spoke. These triples give a matching lower bound,
so all eight exact profiles are12+|S|. All off-boundary vertices have
positive degree; only the boundary is isolated inside this branch.

For the fifth choice all spokes disappear and the branch residual is the
three block triples plus12 completion triples,all disjoint. Each boundary
vertex belongs to one block. A block can be covered by its boundary point
when forced,or a private point when that boundary is banned. Thus every
exact profile is15,with no isolates. Explicit lower-bound triples and
exact-pattern covers are retained for all40 profiles. This structural
argument explains equality of the first four rows without inferring an
unproved arithmetic automorphism.

Every variable local maximum contains5 vertices outside W and avoids all
points in E*. Thus A_j=A minus its incident edges has49 vertices/18 edges;
Q_j deletes the two surviving crossing edges and has16 edges. The fixed
branch residual has45 vertices/15 edges. Gluing along three vertices gives
nR91,mR33 for every row/column. The crossing edges ensure Z is never a
global isolate. All global isolates are outside W and depend only on j.

## Y3: the complete matrix formula and failed additive shortcut

Define a_j=tau(A_j),q_j=tau(Q_j),d_j=a_j-q_j. Removing two edges lowers
cover number by at most2; adding points for those edges proves
0<=d_j<=2. Y1/Y2 give,for fixed rows i=0..4,

    M_ij=12+a_j                    if i<4,
    M_4j=15+q_j=12+a_j+3-d_j.       (Y3)

All2034 variable columns have the following(a,q,d) distribution:
(13,11,2):384,(13,12,1):432,(13,13,0):96,
(14,12,2):1026,(14,13,1):96.
The source column0 has d0=2 in all336 hosts. Consequently the mixed
difference M_ij-M_i0-M_0j+M_00 is0 for i<4 and2-d_j for i4.
Across10170 cells its values0/1/2 occur9546/528/96 times. Exactly114
matrices are additive;126 have mixed values{0,1},96 have{0,1,2}.
All222 nonadditive matrices are among the294 realized hosts; the114
additive ones contain72 realized and all42 graph-only hosts.

Case1, injection(0,1,3),is an inherited realized host. Row0 is
[26,26,26,25,25,25,25,25,26],row4 is
[27,27,27,27,27,28,27,27,28]. At row4/column3 the mixed difference
is1,and at row4/column5 it is2. Literal selections,side graphs,profile
covers and exact matching/cover witnesses are supplied. These refute the
additive shortcut even with disconnected conflict components; they do not
refute the new boundary formula or a universal weighted inequality.

For each entry k=M-22,sum gamma=19514-600M and sum L=600M-16440.
Their mixed differences are respectively Delta,-600Delta,+600Delta.
Isolate mixed differences are0. The full ledger has mixed difference0
and always equals sum gamma-954+600k=5360=2W. Originalt9,all component/
initial/nonpositive/isolate costs and the known optimal31-cover hypothesis
remain. A conditional boundary formula does not remove that optimum
hypothesis or prove universal good-pool existence/W>=0.

The producer uses direct hyperedge branching for all side profiles and
full residual controls. The checker uses separately implemented dual
matching on every component. Forced/banned profiles first delete hit
edges and banned points from remaining edges; every remaining edge must
be nonempty. The degree-at-most-two matching proof in PR41 uses only
nonempty edges,so applies to these rank1/2/3 remainders too. Independent
exact profiles,min-plus gluing,full labeled residual partitions and prior
catalog minima validate all10170 entries and all charges. No old solver
is executed or imported. All cut/row/count/profile conditions are checked,
not extrapolated from the two numerical witness cells.

Next: derive the two-crossing-edge penalty from Q's exact forced-port
costs on1,2,9,including joint and near-minimum covers. Classify all2034
interfaces and state any composition lemma with every hypothesis explicit.
Preserve these nonadditive witnesses and optimal-cover dependence; no
such forced-port classification is supplied here. Both
assignments,global recovery,300tau<=88n+53m and5/9 stay open. Existing
coordinator only; worker/access/cost/scientific-review/merge gates unchanged.
