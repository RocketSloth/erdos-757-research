# Arithmetic equality for the refined scoped E15 count

For every feasible choice of the five count parameters below, verified small
integer blocks can be placed far apart so that the E15 obstruction-count
expression is attained. This includes positive CORE8–EXT14 and EXT14–EXT14
terms simultaneously. The resulting hosts are generally disconnected. Their
exact recovery credit is computed, but no lower bound for arbitrary hosts or
new density bound follows.

Classification: scoped mathematical proof supplied, with finite atomic
certificates and separate AI audit; pending distinct review. No novelty,
priority, independent human review or formal certification is asserted.

## Statement and domain

Let r,a,e,y,z be nonnegative integers satisfying

    a >= y,    e >= y+2z,    r+a+e > 0.

There is a finite positive integer (4,5) set whose exact AP hypergraph H is
linear, subcubic, F7-free and satisfies m(S)<=|S|-2 for every |S|>=2. It has
an independent maximal set T of degree-three centers, every edge meets T in
at most one vertex, and R=H-T consists of r rank-one saturated trees, a CORE8s
and e EXT14s. All endpoints are nonisolated. Every center in T is individually
obstructed relative to the minimum covers of R. There are exactly y
CORE8–EXT14 centers and z EXT14–EXT14 centers, in the original E15/E17 sense.

Write p=floor((a-y)/2), epsilon=(a-y) mod2, and q=e-y-2z. Then

    b=t=|T|=r+p+2e-z,
    n=10r+17p+16q+24y+31z+8epsilon,
    m= 7r+13p+14q+19y+25z+5epsilon,
    tau(R)=3r+6p+5q+8y+10z+3epsilon,
    tau(H)=4r+7p+6q+9y+12z+3epsilon,
    k=t-(tau(H)-tau(R))=q+y+z=e-z.

Consequently b=r+floor((a-y)/2)+2e-z: the scoped E15 obstruction-count
expression is attained for every parameter choice in this domain. This is an
existence/equality statement for this constructed family, not a new proof of
E15's upper bound on all hosts. The hypotheses and review status of that
separately audited conditional upper bound remain in force.

## Six verified atoms

Use CORE8 edges012,234,145,356,067 and EXT14 obtained by adding
789,{8,10,11},{9,12,13}. The rank-one tree has edges036,012,345,678.
Selected centers in the following rows have exactly the listed pairs.

|Atom|n|m|t=b|tauR|tauH|r|a|e|y|z|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|A: tree plus center|10|7|1|3|4|1|0|0|0|0|
|B: CORE8 pair plus center|17|13|1|6|7|0|2|0|0|0|
|C: EXT14 plus two centers|16|14|2|5|6|0|0|1|0|0|
|D: bare CORE8|8|5|0|3|3|0|1|0|0|0|
|F: internal EXT14 / crossing CORE8 center (IC)|24|19|2|8|9|0|1|1|1|0|
|G: internal / crossing / internal EXT14 centers (I-E-I)|31|25|3|10|12|0|0|2|0|1|

A–D are the literal verified PR31 atoms. Their source is the PR30 integer
host, restricted to the indicated components and normalized by translation.
F is PR20 IC record0: EXT14 on0–13, CORE8 on14–21, center22 with pairs
{0,8},{10,12},{11,13}, and center23 with pairs{4,6},{7,21},{14,18}.
G is PR32 triple record3531, raw source rows[28,28,56]: two EXT14s on0–13
and14–27, center28 with pairs{0,8},{10,12},{11,13}, center29 with pairs
{14,22},{24,26},{25,27}, and center30 with pairs{4,6},{7,21},{18,20}.

For each atom, the separate checker directly verifies integer geometry,
exact AP graph, every four-point subset, F7/linearity/subcubic/hereditary
hypotheses, eligible maximality of T, all residual component types and all
individual obstructions. It enumerates complete residual minimum-cover
families and computes full-host minima by exact uncovered-edge recursion,
returning explicit minimum covers. These are finite atomic premises with
complete reproducible certificates, not unproved uniform search assumptions.
The atoms and their integer coordinates are included in construction.jsonl.

## Deterministic affine gluing, with the uniform argument

Translate each atom to lie in[1,M] for a common positive integer M. For any
finite indexed list of copies put B=4M+6 and map a local coordinate x in copy j
to B^(2j)(B+x). This is the supplied PR31 gluing lemma, whose exact proof
bytes are pinned and retained. Its arbitrary-number-of-blocks argument is:

Use formal coordinates P_(j,x)=T_j+x L_j. A point difference or signed
comparison of two pair differences has integer coefficient l1 norm at most
C=4M+4. Unless the compared unordered point pairs are identical or both
internal to the same block, the comparison is a nonzero formal linear form.
For two internal pairs in different blocks, nonzero L coefficients occur in
different blocks. For cross versus internal pairs a nonzero T coefficient
remains. For two cross pairs, their T coefficient vectors differ up to sign
unless their block pairs coincide; align those orientations, leaving
L_i(x-u)-L_j(v-w), zero identically only for identical point pairs. This also
covers shared endpoints. Point collisions across blocks have nonzero T terms;
within a block the positive affine slope preserves distinctness.

Substitute L_j=B^(2j),T_j=B^(2j+1). Every formal variable gets a distinct
exponent. A nonzero resulting integer polynomial has a leading coefficient
of absolute value at least1. If its greatest exponent d is positive, its
leading term has absolute value at least B^d, while all lower terms together
have absolute value at most C B^(d-1)<B^d. A nonzero constant also remains
nonzero. Thus no proper point/distance comparison vanishes, for every finite
list and every integer M. Internal distance equalities are preserved.

A mixed AP would violate this proper-distance separation. Internal APs are
preserved by the affine maps, so the exact AP graph is the disjoint union.
For four points in one copy the original condition persists. For a3+1 split,
the internal three supply at least two different distances and the three
cross distances are distinct from each other and the internal ones. For
2+2,2+1+1,1+1+1+1 splits all six distances differ. Thus the union is(4,5).
Conversely a bad local four stays bad. All image coordinates are positive
integers. This proves the needed gluing statement uniformly; the finite
examples below are checks of the argument's application, not its proof.

## Multiplicities, hypotheses and cover numbers

Take r copies of A, p copies of B, q copies of C, epsilon copies of D,
y copies of F and z copies of G, and apply this gluing construction. All
multiplicities are nonnegative integers. The strict positivity r+a+e>0
ensures at least one nonempty atom. Residual counts add to

    rank-one trees = r,
    CORE8s = 2p+epsilon+y = a,
    EXT14s = q+y+2z = e.

Only F supplies CORE8–EXT14 centers and only G supplies EXT14–EXT14 centers,
one each per copy, giving exactly the requested y,z. All other centers are
the original tree, CORE8-pair or internal EXT14 types. The atomic degrees,
linearity, independent degree-three centers, at-most-one-center-per-edge,
nonisolated endpoints and maximality among eligible degree-three centers
persist under disjoint union; bare D has maximum degree2. F7 is connected,
so cannot span atoms and is absent. For any vertex subset S with |S|>=2,
write s1 for singleton intersections with atoms and h for intersections of
size at least2. Atomic heredity gives m(S)<=|S|-s1-2h<=|S|-2; the last step
uses h>=1 or else s1=|S|>=2. Hence all host hypotheses hold.

Every cover of a disjoint union restricts to a cover of each atom and unions
of atomic minimum covers attain the sum. Minimum residual covers are exactly
products of atomic minima. Therefore an atomic individually obstructed center
remains individually obstructed globally: its attachment pairs cannot all be
hit by a global minimum residual cover. Thus every selected center is counted
and no additional selected center appears.

Adding the atomic rows gives t=b=r+p+2q+2y+3z=r+p+2e-z, and precisely the
n,m,tauR,tauH formulas in the statement. Subtraction yields
k=q+y+z=e-z. This completes the constructed-family proof.

As a scope check its weighted slack is

    88n+53m-300tauH = 51r+85p+350q+419y+453z+69epsilon > 0.

Every coefficient is positive and at least one multiplicity is nonzero.
These hosts therefore supply no weighted counterexample or universal
numerical improvement. Arbitrary prescribed-coordinate extension,
parameterwise connected sharpness, mixed/global recovery, the universal
weighted inequality and sharp5/9 remain separate open obligations.
