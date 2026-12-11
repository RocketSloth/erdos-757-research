# Completion-leaf triples have no higher-order zero-cost obstruction here

In the complete pinned100-point source family, every triple of the21
chosen private completion leaves whose pairs are all free is jointly
free. The reason is finite and specific: each residual component has at
most two individually free completion leaves, and those two are jointly
costly. This gives an exact partition rule for zero-cost subsets of ANY
size within these21 representatives. It does not prove pairwise
sufficiency for unrestricted recovery or for other residual points.
A nine-point auxiliary dual-claw gives three pairwise-free leaves that
are jointly costly, refuting such an unrestricted shortcut.

This is a general private-edge matching deletion identity, a general
conditional component lemma, and a complete finite source census/AI
separate implementation, pending distinct review. No human/formal
validation, universal recovery/density, novelty or new geometry claim.
Inputs are six pins at PR51
187a4d1aa813d7db717c685f58b7636a4a2eaa49. All10170 original T9 choices
over336 hosts are included:9570 choices in294 inherited realized hosts,
600 in42 graph-only hosts. No new coordinate trial or arithmetic exclusion.

## L1: distinct private-edge deletion identity

Let R be a hypergraph with nonempty edges and maximum point degree2;
let J be its edge-intersection graph, with one graph vertex per edge of R.
Assign each edge to a point of a cover. Every cover point gets at most two
edges; the pairs assigned to points form a matching. Conversely a maximum
matching supplies one common point per matched pair and one point per
unmatched edge. Thus tau(R)=m-nu(J).

For each chosen edge i select one PRIVATE point u_i (degree1), and let
A index distinct chosen edges. Forcing those points hits exactly their
|A| edges and no others. Delete those edges, keeping EVERY vertex and
every remaining edge-intersection vertex, including new isolates. Then

    tau(R;{u_i:i in A}) = |A| + tau(R minus E_A)
                        = m - nu(J minus A),
    e(A) = nu(J) - nu(J minus A).                    (L1)

The private points become isolated after edge deletion and are counted
explicitly as |A|, not silently dropped. Other isolates have zero cover
cost. This identity needs distinct edges and private points. Choosing
both private twins of one edge or a point of degree0/2 is outside its
stated domain. In particular e(A)>=0 and is monotone under inclusion.

## L2: component localization and a conditional partition rule

Let the eligible private representatives be partitioned by connected
components C of R. Exact cover costs add:

    e(A)=sum_C e_C(A intersection C).                (L2)

If all three pairs of a triple A have cost0, every singleton has cost0.
If A spans at least two components, each local part has size at most2,
and its cost is0 by the pair/singleton hypotheses. Hence any pairwise-free
but costly triple must lie wholly inside ONE component. This is a general
component lemma, not a statement that arbitrary triples are free.

Suppose more strongly that each component has at most two individually
free eligible representatives and, when it has two, that pair is costly.
Then an eligible subset of ANY size is free exactly when it contains no
individually costly representative and takes at most ONE free point per
component. Necessity follows from monotonicity; sufficiency follows from
L2 and individually free local singletons. This proves the conditional
partition rule without checking all2^21 subsets separately.

If a component has n_C free representatives (0,1,2 here), its zero-cost
subset polynomial is1+n_C*x. The full zero-cost polynomial is their
product; maximum free pool size is the number of components with n_C>0.
With n1 one-point groups and n2 two-point groups, the number of size-k
free pools is sum_j binom(n2,j)*2^j*binom(n1,k-j), and the total is
2^n1*3^n2. These conclusions apply only when the stated component
conditions have been established for the particular eligible domain.

## L3: exact finite domain and the complete component certificate

The representative leaves are53,55,...,93, one per singleton completion
triple rooted at29..52 excluding29,32,35. All21 edges survive every source
T9 because their points have original degree at most2; no point can enter
the degree-three selection. Each representative still has degree1. The
other private twin of each completion is equivalent for forcing that
single edge, but choosing two twins simultaneously is not counted here.

Every source residual is rebuilt from the literal60 edges after deleting
T, with91 retained vertices/33 edges. Their complete component atlas has
679 labeled catalogs, including isolates. All local private subsets of
size at most3 have explicit cover witnesses and independent matching
lower bounds:834 exact local forced constraints. The largest eligible
component has four completion leaves. Component counts by(eligible,free)
are

    (0,0):592, (1,0):51, (1,1):24,
    (2,0):3, (2,1):2, (2,2):3, (4,0):4.

Thus no component has three individually free eligible leaves. The only
two-free catalogs are62 (leaves55,63),70 and72 (leaves57,61); each pair
costs1. These are literal COMPONENT conditions, not globally forbidden
leaf pairs independent of T. The same labels in separate components can
be compatible. All three catalog maps and exact witnesses are retained.
Consequently L2 proves the zero-cost partition rule for every subset of
the21 source completion representatives, and excludes any higher-than-
pair minimal zero-cost obstruction IN THIS FINITE SOURCE DOMAIN.

The producer branches on uncovered hyperedges and multiplies truncated
component subset polynomials to degree3. It separately multiplies local
pairwise-compatibility polynomials. Exact source maps and multiplicities
give every labelled global count. The independent implementation computes
full matching tables and deletion costs, then explicitly enumerates all
21 singles,210 pairs and1330 triples for each DISTINCT VERIFIED full
leaf-response signature. Identical signatures mean equality of all local
cost functions needed by the census, not an assumed graph/arithmetic
symmetry. Every one of10170 source choices is checked against its literal
component map and counted with its actual multiplicity/geometry category.

## L4: complete labelled census

|subset size|cost0|cost1|cost2|cost3|total occurrences|
|---|---:|---:|---:|---:|---:|
|1|165366|48204|0|0|213570|
|2|1274598|764076|97026|0|2135700|
|3|6198018|5709132|1516470|102480|13526100|

Of the13526100 source/triple occurrences,7318290 contain an individually
costly leaf;9792 have free singletons but a costly pair;6198018 are
pairwise-free and jointly free; ZERO are pairwise-free and jointly costly.
The complete per-choice counts, all-cardinality zero-cost polynomials,
maximum free pool sizes, component profiles and exact maps are preserved.
No source triple obstruction was found, so no new arithmetic counterexample
is claimed. Existing294/42 geometry statuses are inherited unchanged.

## L5: an auxiliary dual-claw refutes unrestricted pairwise sufficiency

Take R with edges(0,1,2),(0,53,54),(1,55,56),(2,57,58). This is a linear
3-uniform degree2 hypergraph on nine points. Its dual is a three-leaf
claw. tau=3: the three disjoint pendant edges give a lower bound and
{0,1,2} attains it. Any one or two of53,55,57 can replace the corresponding
root choices while a remaining root still hits the central edge. Thus
all singletons/pairs cost0. All three forced leaves miss the central edge,
so the joint minimum is4 and its cost1. All eight forced subsets have
explicit covers and independent exact minima. This is an auxiliary cover
control, not an arithmetic/source-host extension or a numerical-bound
counterexample. It violates L2's at-most-two-free component hypothesis.

## L6: inherited controls and remaining scientific limits

The new component calculations recover the old53/55 excess counts
5148/3582/960/480 exactly. Source baseline9690/480,root profiles,originalt9,
all routed/isolate/nonpositive/full costs and ledger5642 remain inherited
unchanged. The known-optimal full31-cover dependence is retained. Prior
four-port/closed17-point/two-path controls and failed approaches remain.
Fresh computations concern these old residual private completion leaves;
they do not remove costs for other vertices or arbitrary routed demands.
No new full-host geometry, arbitrary extension or universal Helly/recovery
theorem follows. The next audit broadens to all residual degree1 edge
representatives to test the boundary of this finite completion-only rule.
Both assignments/global questions and distinct scientific review stay open.
