# Remaining-leaf reserves and an exact four-leaf optimization

The rank-three reserve can be bounded after deterministic preloading by
counting its still-unrequested leaf blocks. The previously proposed coarse
bounds hold. In fact the abstract leaf-hit relaxation has exact maxima
1,15/16,225/256 for respectively zero,one-to-three,four-to-six remaining
leaves. The last value improves the safe rank-three credit to917/32 when
at least four leaves remain. This does not choose a good pool in every host
or prove the universal weighted inequality. Proof supplied with a complete
finite optimization and separate exact AI checks, pending distinct review;
no human/formal certification, novelty or density claim.

Inputs are PR36 b24b5311a6bcc1bbf12fec8339e8f18caf47826e and the six
pinned files in its next-leaf-reserve-inputs.json. Its hybrid ledger H1-H5,
actual246-point preload counterexample and original FC/SF/SL scopes remain.

## R1: reduction to a finite leaf-hit probability model

Fix the deterministic center set D0 and every route before independent
retention of the remaining candidate centers at probabilities p_a<=1/2.
In the rank-three saturated residual tree K, let A0 be D0's requests.
If A0 hits a connector, every eligible connector subset is short, so the
full-minus-short gap Delta is0 for every outcome, as in H4.

Otherwise a gap requires all the tree's leaf blocks hit and no connector
hit. Let m be the number of leaf blocks not already hit by A0. A rank-three
tree has five or six leaves, so0<=m<=6. For each remaining leaf B let F_B
be its random candidate sponsors that request one of its two private
vertices. A gap implies each F_B is hit. There are at most four sponsors
in F_B: each private vertex has residual degree1 and at most two additional
host spoke incidences. A sponsor occurs in at most three leaf sets because
it has three spokes. Multiple requests by one sponsor in a leaf still count
as one membership. No independence between leaf-hit events is assumed.

Let E be the event all m sets are hit. It is increasing in individual
retention indicators. Coupling every independent p_a to1/2 by the same
uniform variable gives

    pi=Pr(Delta=1)<=Pr_p(E)<=Pr_(1/2)(E).

This couples E, not the possibly nonmonotone gap event. Deterministic
sponsors have already been removed into A0; they are not treated as p<=1/2
random sponsors. Empty F_B gives pi=0; m0 gives the vacuous upper bound1.

The abstract model records each random sponsor by its nonempty subset P
of the m leaf labels. Its size is<=3. Multiplicities are nonnegative integers,
each leaf load<=4, and the total number of nonempty sponsors is<=4m. This
forgets unchosen endpoints, connector hits, F7/hereditary/arithmetic and
other components. Every actual route maps into it; its extremizers need
not be realizable hosts or actual gap extremizers.

For an UPPER bound we may saturate every leaf load to4 by adjoining fresh
independent half-retained sponsors, each requesting only that leaf. This
keeps all sponsor membership sizes<=3 and can only increase E. This is an
extension of the probability relaxation, not an instruction to add centers
or spokes to an actual host. It justifies saturation without assuming full
hosts can realize it. Empty sponsor neighborhoods can be discarded.

## R2: exact abstract maxima for m0..6

For1<=m<=3 the event is contained in hitting any one leaf's at most four
sponsors, so its probability is<=15/16. Four sponsors each in all m sets
attain15/16 in the abstract domain. For m0 the empty model attains1.

For m4, write n_P for the number of sponsors of each nonempty proper
subset P of{0,1,2,3}. These are exactly14 types, since size4 is forbidden
and every other nonempty subset has size<=3. Under saturation,

    sum_(P contains v)n_P=4 (v0..3), 0<=n_P<=4.

There are exactly3217 labeled multiplicity vectors. No symmetry cut is
used. A complete enumeration assigns the four size-three multiplicities,
then the six size-two multiplicities, each in0..the minimum remaining
capacity of its incident leaves. The four singleton multiplicities are
then forced to be the remaining capacities. Conversely every feasible
vector appears once by this construction, proving domain completeness.

For each S subset{0,1,2,3}, let u(S)=sum_(P intersects S)n_P. Independent
half retention makes the event that all leaves in S are missed have
probability2^(-u(S)). Inclusion-exclusion therefore gives exactly

    q(n)=sum_(S subset{0,1,2,3})(-1)^|S| 2^(-u(S)).

There are at most16 sponsors. Thus the common-denominator integer

    Q(n)=65536*q(n)=sum_S(-1)^|S| 2^(16-u(S))

uses no rounding. The full3217-row certificate computes every Q and
verifies Q<=57600. It attains57600 in exactly seven rows, precisely the
unordered bipartitions of the four labels into two nonempty parts: four
sponsors request one part and four other sponsors request its complement.
Every part has size<=3; the two sponsor clusters are disjoint. Hence

    max q=57600/65536=225/256.

The independent checker proves the domain size by multiplying fourteen
truncated geometric factors in four leaf-degree variables, also tracking
the number of sponsors. The coefficient of x0^4*x1^4*x2^4*x3^4 is3217.
It checks that all3217 supplied vectors are distinct and feasible; equality
with the independently counted domain proves none are missing. It computes
probabilities and their full uniform-p polynomials by a different union/
retained-size dynamic program. Its states represent all4522560 Bernoulli
subsets across the3217 profiles; it does not loop over every subset.
Exact polynomial/probability controls are finite checks, not sampling used
to infer a continuous maximum. Coupling proves the full independent
half-probability box bound.

For m5 or6, restrict to ANY four leaf sets. Each sponsor still occurs in
at most three of them, and the restricted all-hit event contains E. After
the same justified saturation, the four-leaf bound gives q<=225/256.
It is attained in the abstract m5/6 models by two independent clusters
of four sponsors: every sponsor in a cluster requests its same three
leaves, and the other cluster requests the remaining two or three leaves.
For m4 use a3+1 partition. In each case E means both four-sponsor clusters
are nonempty, with probability(15/16)^2. Only the m4 extremizers are fully
classified here; no classification of all m5/6 extremizers is asserted.

This proves the exact abstract table

    m             0       1,2,3        4,5,6
    max Pr(E)     1       15/16        225/256.

The prospective coarse57/64 bound for m4..6 is valid but weaker, since
225/256<228/256=57/64. None of these abstract attainment statements supplies
an actual integer host attaining that gap probability.

## R3: substitution into the unchanged hybrid certificate

For rank three gamma=556. Charge the full unshifted pi, as in H1, once.
Without a preloaded connector, the safe remaining structural credit is

    m0: -44;   m1..3: -13/2;   m4..6: 917/32.

A preloaded connector gives the full556 credit (pi0). If any remaining
leaf has at most three random sponsors, the separate single-leaf bound
pi<=7/8 gives credit>=31, regardless of m>=1; an empty leaf set gives pi0.
For an empty preload m is5 or6, improving the former173/8 safe reserve to
917/32 for this fixed-pool setup. The old bound remains true, not refuted.

The H1 certificate still pays c(A0) and the expected incremental short/exact
cost, keeps original t, and preserves every nonpositive component and long
charge. The m1..3 lower credit is negative and is not silently replaced by
zero. The actual246-point five-root preload has m0 and pi1, so the-44 case
cannot simply be discarded; its all-center ledger is9746, not10346.
Rank-four's separate130 bound is unchanged. This probability refinement
does not imply host-wide good-pool existence or a new density constant.

## Negative controls and remaining obligation

Four identical sponsors requesting ALL FOUR leaves have q15/16>225/256,
but violate the three-spoke membership bound. Two clusters with five
sponsors each have q(31/32)^2>225/256, but violate leaf capacity4. Two valid
four-sponsor clusters retained independently at p3/4 have
q(255/256)^2>225/256, outside the half-retention box. Finally, choosing
exactly two of four sponsors uniformly in each cluster gives36 equiprobable
outcomes, every marginal1/2 and q1: independence is essential. These are
probability-model controls, not actual-host counterexamples.

The next question is whether the abstract225/256 leaf-hit maximum is
attained by the ACTUAL rank-three gap in a full admissible host, and in an
integer(4,5) realization. A proposed eight-center/two-cluster construction,
including label maps, unchosen endpoints and private-vertex capacity,
must be checked separately. Graph-only feasibility, arithmetic realization,
gap probability and exact full-host minima are distinct obligations. No
cutoff or abstract sponsor pattern settles them, and no unrestricted pool
failure follows. Both assignments and independent scientific review remain
open; no model/capacity/access/spending/approval/merge gate changed.
