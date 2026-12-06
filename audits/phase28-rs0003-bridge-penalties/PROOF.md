# Bridge penalties from forced pairs, private twins and matching sensitivity

The proposed six-term bridge-penalty formula is correct and simplifies to
just TWO forced pairs. In all2034 source interfaces,ports1/2 are private
twins and port9 lies in a different component. Their complete forced-cost
tables have only three types. The two-edge penalty is0/1/2 for96/528/1410
columns. We prove the conditional identities and explain the costs through
component separation and maximum-matching sensitivity,not merely a census.
General conditional proof plus finite AI independent checks,pending distinct
review; no unrestricted recovery/density,human/formal or novelty claim.

Input: PR42 77bf3e14a168d081db6e210b3130a7f093d64fe9 and six pinned next
sources. All49 Q vertices,including auxiliary boundary isolates,are kept.
The294 realized host graphs/42 prescribed-source-only exclusions are
unchanged; no new host geometry is asserted by reselecting a cover.

## J1: exact two-crossing-edge formula, without an optimum full host

Let Q be any finite hypergraph with distinct ports u,v,w. Add three private
vertices z0,z1,z2 and edges{u,w,z0},{v,z1,z2},obtaining A. Write
e(S)=tau(Q;S)-tau(Q),where forced points may be accompanied by other ports.
Then exactly

    tau(A)=min(tau(Q;{u,v}),tau(Q;{w,v})),
    d=tau(A)-tau(Q)=min(e({u,v}),e({w,v})).          (J1)

Either forced cover covers the two added edges,proving the upper bound.
For the reverse bound,take any A-cover. Replace selected private z0 by u
if needed,and replace any selected z1/z2 by v if needed. These changes
cannot uncover a Q edge,because the z vertices are private,and do not
increase size. Remove all z vertices. The resulting cover contains v and
at least one of u,w. Hence it satisfies one of the forced pairs.

One can alternatively cover both added edges privately,cover one privately
and force an external port,or force both external ports. This gives the
proposed six-term expression

    min(2,1+e(u),1+e(w),1+e(v),e(u,v),e(w,v)).      (J1b)

It equals J1: a single forced-point marginal is at most1,so the pair terms
are no larger than any competing singleton-plus1 or2 term. These identities
need neither degree bounds nor a known optimal full H cover. They do use
tau(Q) and forced Q minima; they are local cover identities,not universal
certifying-pool existence or W>=0 statements.

## J2: private-twin factorization and its necessary separation hypothesis

In every source Q,ports1/2 have degree1 and belong to the same single edge
(0,1,2). Port9 lies in a DIFFERENT connected component. Put
s=e(1)=e(2) and t=e(9). Both are0 or1. Equality of the twin singleton
costs follows by interchanging their labels. A cover forced to contain
both twins can drop one and still cover that unique edge,so exactly
e(1,2)=s+1. Component additivity gives e(2,9)=e(1,9)=s+t. Therefore the
whole three-port forced table is

    e(S)=g(S intersect{1,2})+t*1_(9 in S),
    g(empty)=0,g(one twin)=s,g(both twins)=s+1.

J1 specializes to d=min(s+1,s+t)=s+t,since t<=1. This factorization needs
the stated component separation. It is not inferred from disconnected
degree-three conflict components,which failed for the full matrices.

A graph-only negative control has Q edges(0,1,2),(0,9,10) and the same two
private crossing edges as J1. Q is connected,linear,degree2,tau1. Each of
2 and9 has singleton extra1,but their joint extra is1 rather than2.
J1 gives d1 and tau(A)2. Thus dropping separation overestimates this penalty.
The8-point four-edge control is checked by complete vertex-cover subsets;
no arithmetic(4,5) realization or global research counterexample is claimed.

## J3: matching sensitivity explains each private-port cost

For a degree-at-most-two hypergraph K,let D be its edge-intersection dual.
The proved cover identity tau(K)=m-nu(D) applies. If x is a private point
of edge f,forcing x hits only f. Thus

    e_K(x)=nu(D)-nu(D minus f),                       (J3)

which is0 or1. It is1 precisely when every maximum matching covers dual
vertex f; otherwise a maximum matching leaves f uncovered. This equivalence
follows directly by comparing maximum matching sizes,not a trial cutoff.
For an isolated point the forced extra is1 and must not be discarded.

For every column we retain literal components of ports2 and9,the root
edge,component minima and the root-deleted dual minimum. Separate matching
DP verifies J3 against direct forced-cover branching. Port9 is isolated in
1938 columns (all penalties1/2); in the other96 its component has11 vertices
and its private root has matching sensitivity0. The port2 component is
distinct in all2034 columns. This supplies a structural explanation of the
full table,not an assumed universal prohibition on the missing(s,t)=(1,0).
That pair simply does not occur in this finite domain.

## J4: complete2034-column classification and preserved scopes

Use bit order(1,2,9),with forced subsets0..7,not exact port-presence bans.

| (s,t) | forced extras0..7 | columns | realized-host columns | d |
|---|---|---:|---:|---:|
| (0,0) |0,0,0,1,0,0,0,1|96|96|0|
| (0,1) |0,0,0,1,1,1,1,2|528|528|1|
| (1,1) |0,1,1,2,1,2,2,3|1410|1290|2|

All16272 forced minima have explicit covers,independent component matching
checks and24408 single-point marginal controls. The1914 realized-host
columns and120 graph-only-host columns are inherited from the294/42 split;
42 exclusions remain prescribed-source-only,not reconstruction impossibility.
Realized case1 columns5/3/0 witness penalties0/1/2 respectively.

Case1/column5 also shows two individually free twins with joint excess1;
choosing that pair alone overstates the actual bridge penalty0. The other
forced pair(2,9) has a genuine minimum cover. This wrong fixed-pair rule
overstates d on96 columns. On528 columns,the sum e(1)+e(2)=0 incorrectly
predicts d0 while the actual d is1; the missing port9 must be paid. Near-
minimum forced covers of sizesq+d,not just individually compatible minima,
are explicit. These failures do not refute J1 or the weighted conjecture.

Auxiliary Q has49 vertices/16 edges and boundary12,15,18 isolated. A adds
back the crossing edges on the SAME vertex set. Neither is the full H or R.
Inherited full optimal cover31,originalt9 and all initial/nonpositive/isolate/
short/exact/long charges remain; full ledger sum gamma-954+600k=5360=2W
is unchanged. A local exact penalty formula does not remove the known-full-
optimum hypothesis from previous global lifted certificates.

Next is a controlled FULL-host coupling: add a fresh vertex100 and edge
(2,9,100) to each source H,then recheck graph/arithmetic hypotheses,ALL
degree-three centers and a freshly selected maximum T. Do not keep t9 or
assume the auxiliary Q coupling remains in the maximum-T residual. Counts,
new covers and integer extensions are prospective. Both assignments,global
recovery,300tau<=88n+53m and5/9 stay open; worker/access/cost/review/merge
boundaries unchanged. No original mathematical helper is imported/executed.
