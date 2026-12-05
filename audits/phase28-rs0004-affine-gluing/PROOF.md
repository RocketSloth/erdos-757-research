# Explicit integer gluing and an E15 equality family

Classification: scoped mathematical proof supplied with reproducible adversarial
checks; pending distinct review. This is an existing coordinator proof audit,
not human/formal certification or a novelty/priority claim. It supplies no new
universal density bound for Erdős757. Original submitted research is preserved.

## Lemma: deterministic affine separation

Let M be a positive integer and A_0,...,A_(s-1) be finite integer sets contained
in[1,M], with distinct elements within each set. Indexed copies may have equal
values. Put B=4M+6 and

    f_j(x)=B^(2j)(B+x),   S=union_j f_j(A_j).

Then the tagged point map(j,x)->f_j(x) is injective. For two distinct unordered
point pairs E,F, their positive distances in S are different unless E and F
are both internal to the same input block. The AP hypergraph of S is exactly
the disjoint union of the input AP hypergraphs, with the indicated vertex maps.
Furthermore S is a(4,5) set if and only if every A_j is a(4,5) set.

### Integer polynomial separation

Use independent formal variables L_j,T_j and formal points P_(j,x)=T_j+x L_j.
Any difference of two points, or signed difference of two pair differences,
is an integer linear form F=sum_j(alpha_j L_j+beta_j T_j). Its coefficient
l1 norm is at most2(M+1) or4(M+1), respectively: expand its two or four signed
point terms, each of norm1+x<=M+1, and use the triangle inequality. Let C=4M+4.

If F is a nonzero form of norm<=C, substitute L_j=B^(2j),T_j=B^(2j+1).
The result is an integer polynomial P(B) with distinct exponents for every
formal variable and coefficient l1 norm<=C. If d is its greatest nonzero
exponent, the leading coefficient has absolute value at least1. For d>=1,

    |leading term| >= B^d,
    |sum of lower terms| <= C B^(d-1) < B^d,

because B=C+2>C. For d=0 the nonzero constant is already nonzero. Thus F cannot
vanish after this substitution, uniformly in the number of blocks/exponents.
The integer coordinate hypothesis is essential for the leading coefficient
lower bound used here. No finite testing is needed to establish this step.

### Which forms are nonzero

Different-block point collisions have a nonzero T coefficient. Within a block,
f_j has positive nonzero slope, so distinct values stay distinct. All images
are positive integers because B+x>0.

Orient the two distinct unordered pairs arbitrarily, writing signed differences
D_E,D_F. Equality of positive distances implies D_E-sigma D_F=0 for some
sigma in{+1,-1}. Consider pairs not both internal to one block:

1. Two internal pairs in different blocks have differences L_i(x-y) and
   L_j(u-v), with i!=j and both local differences nonzero. Their signed
   comparison is a nonzero form.
2. A cross-block pair compared with an internal pair has a nonzero T term
   from the cross-block pair, absent from the internal difference.
3. For two cross-block pairs, their T coefficient vectors differ up to the
   specified sign unless the unordered pair of blocks is the same. In that
   remaining case, align the two orientations from block i to block j. The
   comparison is L_i(x-u)-L_j(y-v). It can be identically zero only when
   x=u and y=v, which makes the unordered point pairs identical, excluded.

This covers overlapping endpoint pairs too. Every relevant form is therefore
nonzero with norm<=C, so polynomial separation forbids its vanishing. Internal
distance repetitions within one block are allowed and are preserved by its
positive affine map. The lemma does not assert that S is a Sidon set.

### APs and the four-point condition

A mixed-block AP would give equal positive distances on two distinct endpoint
pairs not both internal to the same block. This is forbidden. Internal APs
are preserved in both directions by the affine bijection on each block, proving
the exact AP-hypergraph assertion.

For four points, partition their block multiplicities. If all four are in one
block, their number of different distances is unchanged. In a3+1 split, the
three internal points have at least two different positive distances, while
the three cross distances are distinct and equal to none of the internal ones.
Thus there are at least five. In the2+2,2+1+1 and1+1+1+1 splits, no two distinct
point pairs are both internal to the same block, so all six distances differ.
This proves preservation of(4,5) for every mixed split. Conversely any bad four
points inside an input block remain bad after its affine image. This proves
the iff statement and the lemma. Empty blocks cause no issue.

## Consequence: parameterwise E15 equality at y=z=0

The frozen PR30 arithmetic host supplies the following verified atomic blocks.
Coordinates are restricted to the indicated vertices and translated to start
at1; affine restriction preserves their actual AP graphs. The bare CORE8 block
is the first CORE8 subset of the CORE8-pair block. Reproducible checking of each
atom and its complete minimum covers accompanies this proof.

|Atom|n|m|Selected t / individually obstructed b|tauR|tauH|Residual types|
|---|---:|---:|---:|---:|---:|---|
|A: tree+center|10|7|1|3|4|one rank1 tree|
|B: CORE8 pair+center|17|13|1|6|7|two CORE8s|
|C: EXT14+two centers|16|14|2|5|6|one EXT14|
|D: bare CORE8|8|5|0|3|3|one CORE8|

Let r,a,e be arbitrary nonnegative integers, not all zero. Write a=2p+epsilon,
where p=floor(a/2),epsilon in{0,1}. Take r copies of A,p copies of B,e copies
of C and epsilon copies of D, normalize their positive integer coordinates
under one finite bound M, and apply the proved gluing lemma to this finite
indexed list. The resulting integer(4,5) AP graph is exactly their disjoint
union. Its residual has r rank-one tree components,a CORE8s and e EXT14s.

Linearity, subcubic degree and at most one selected center per edge persist
componentwise. F7 is connected, so an F7 copy would lie in an atomic component,
where it has been excluded. Heredity is also closed under disjoint union: for
a subset S of at least two vertices, write s_1 for the number of singleton
intersections with components, and h for the number of intersections of size
at least two. The component bounds give

    m(S) <= |S|-s_1-2h <= |S|-2.

The last inequality holds if h>=1; otherwise s_1=|S|>=2. Empty intersections
contribute nothing. Every counted endpoint is nonisolated and in an eligible
rank-one tree,CORE8 or EXT14 component. Selected centers keep degree3. The
verified atomic maximality among degree-three selected sets also persists;
D has maximum degree2 and adds no selected center.

For disjoint graphs, every cover restricts to a cover of each component, and
unions of component minima attain the sum. Thus cover numbers add, and a global
minimum residual cover is a product of atomic minimum residual covers. Each
atomic selected center stays individually obstructed. Hence

    t=b=r+p+2e,       y=z=0,
    n=10r+17p+16e+8epsilon,   m=7r+13p+14e+5epsilon,
    tauR=3r+6p+5e+3epsilon,
    tauH=4r+7p+6e+3epsilon,
    k=t-(tauH-tauR)=e.

Therefore b=r+floor(a/2)+2e, exactly the refined/coarse E15 expression when
y=z=0, for every such parameter triple. This supplies an arithmetic equality
family and parameterwise sharpness of that scoped count expression on this
slice. It does not address positive y/z or require connected hosts; the family
is generally disconnected. It does not establish a joint-recovery theorem.

As an additional scope check, weighted slack along the family is

    88n+53m-300tauH=51r+85p+350e+69epsilon > 0.

Thus this family is not a weighted counterexample and gives no universal
numerical-density improvement. All original proof/finite/AI/human/formal review
distinctions remain in force. The universal300tau<=88n+53m inequality, mixed
global recovery and sharp5/9 remain open research obligations.
