# Fixed-pool ledger: interval failure and alignment-sensitive retention

The pinned seven-singleton/six-center count relaxation cannot be certified
by retaining all six candidates at one common probability in[0,1/2], even
using the exact singleton cost. A two-cell rational polynomial certificate
proves this for the entire interval. Allowing different probabilities exposes
information the local atlas did not specify: which sponsors share vertices
in different components. That alignment changes the optimal ledger value.

Classification: scoped proof supplied with exact finite certificates and
independent code/AI checks, pending distinct review. The objects here are
abstract fixed-request/count models, not certified full arithmetic hosts.
No universal weighted counterexample, density improvement, human/formal
certification, novelty or priority is asserted.

## L1: the exact pinned uniform ledger is strictly negative

The PR34 input specifies seven singleton-triple residual components and six
original selected centers/candidates. Each of the same six candidates has
one fixed request in each of three components; in each such component the
six requests are paired, two per vertex (atlas pattern1998). Four components
have no requests. Unchosen spoke endpoints, full hyperedges, all hereditary
conditions and AP coordinates are unspecified. Only this abstract model is
being audited. Its hypothetical n27,m25 counts are not a realization.

Each singleton has gamma=34. Keep original t=6 throughout. For independent
uniform retention p, PR34's exact singleton formula gives

    Phi6(p)=6p-3p^2-1+(1-p)^6,
    B(p)=34*7-106*6+600[6p-3Phi6(p)]
        =-398+1800f(p),
    f(p)=1-4p+3p^2-(1-p)^6.

Thus B has ascending power coefficients
[-398,3600,-21600,36000,-27000,10800,-1800]. Relative sponsor pairing between
components does not affect this uniform expectation. Put g(p)=1/8-f(p).

For p=a+(b-a)u, express g in degree6 Bernstein form

    g(a+(b-a)u)=sum_(j=0)^6 beta_j binom(6,j)u^j(1-u)^(6-j).

On u in[0,1] these basis functions are nonnegative and sum to1, so g is at
least min beta_j. Exact coefficients on two cells are:

|[a,b]|beta_0,...,beta_6|minimum|
|---|---|---|
|[0,1/4]|1/8,1/24,1/120,3/320,127/3840,217/3072,473/4096|1/120|
|[1/4,1/2]|473/4096,985/6144,3263/15360,679/2560,1207/3840,137/384,25/64|473/4096|

The two cells cover exactly[0,1/2]. Re-expansion verifies the polynomial
identity on each cell. Hence g>=1/120 everywhere, so f<=7/60 and

    B(p)<=-398+1800*(7/60)=-188<0    for all p in[0,1/2].

This is an exact interval certificate, not sampling, a numerical root
approximation or an assertion of the tight maximum. It also proves the
weaker requested f<=1/8 and B<=-173.

The initial single-cell Bernstein representation on[0,1/2] had coefficients
[1/8,-1/24,-1/120,1/10,53/240,31/96,25/64]. Its negative coefficients only
made that certificate inconclusive; they did not refute positivity of g.
That failed coarse certificate is preserved beside the successful split.
A deliberately shifted polynomial g-1/4 has value-1/8 at0 and is retained
as a negative control against treating arbitrary coefficients as a proof.

## L2: specify alignment before optimizing unequal retention

In one requested component, partition the six sponsor labels0–5 into the
three pairs sharing its vertices. This is a perfect matching M on six
labels. Permuting the component's vertex labels does not change its cost.
There are15 perfect matchings. Relabeling sponsors simultaneously can make
the first component's matching M0={(0,1),(2,3),(4,5)}. The other two
matchings then vary over all15*15=225 ordered choices, without a further
symmetry quotient. This covers every original alignment up to the explicit
simultaneous sponsor relabeling; it is not a count of isomorphism classes.

The PR34 uniform model did not specify this cross-component alignment.
The following box optimization treats all such alignments, separately from
the alignment-independent uniform result L1. It does not assume independently
permuted local sponsor lists describe the same global probability assignment.

## L3: exact optimization over probabilities in[0,1/2]^6

Fix an alignment(M0,M1,M2). Retain sponsors independently with arbitrary
probabilities p_a in[0,1/2], using their unchanged fixed requests. Let

    B_M(p)=34*7-106*6+600[sum_a p_a-sum_(i=0)^2 Phi_i(p)].

This function is affine in each individual probability when the others are
fixed: every outcome probability is a product with each variable appearing
at most once. Replacing one coordinate by an endpoint can never decrease
the maximum. Repeating proves that the maximum on the entire cube is
attained at a corner p_a in{0,1/2}. A zero coordinate removes that candidate
from the retained pool; original t remains6 in the structural ledger.

At a corner let U be the active labels,k=|U|, and let h_i(U) count matching
edges of M_i with both endpoints in U. The singleton formula gives

    Phi_i=k/2-h_i/4-1+2^(-k),
    saving(U)=sum_a p_a-sum_i Phi_i
             =3-k+(h_0+h_1+h_2)/4-3*2^(-k).

This includes k=0, giving0. For k=1 the saving is1/2. For k=2 it is
(1+m_e)/4, where m_e is the number of the three matchings containing that
pair. For k=3,4,5,6 the saving is at most respectively

    3/8, 5/16, -19/32, -51/64.

Indeed every matching has at most one internal edge for k3 and two for k4;
it has exactly two for k5 and three for k6. These inequalities follow by
substitution and are strictly below1/2. Let m=max_e m_e, which lies in{1,2,3}.
The optimal pair therefore attains the global cube optimum, proving

    max B_M=-398+600*(1+m)/4
            = -98 if m1, 52 if m2, 202 if m3.

This is an exact theorem about these fixed abstract requests and this
probability box. A maximizing vector takes the most-repeated pair at1/2
and the other four probabilities0. In the normalized finite domain,
independent complete checks find32,168,25 alignments of types m1,m2,m3.
All14,400 cube corners are retained/verified, with maximizing subsets.

Thus the uniform six-candidate retention fails in every alignment, while
some alignments admit a positive two-candidate ledger. In type m1 no vector
in the specified box certifies this fixed-request relaxation. The local
pattern/marginal loads alone cannot decide the optimized ledger: the three
components have the same local pattern1998 throughout, but their shared
sponsor alignment changes the result. This is not a contradiction of the
exact local formula; it identifies required global routing information.

## Scope of the obstruction and the next question

The fixed-route ledger is a lower bound on2W(H) only if an actual host has
the required structure. A negative lower bound does not show W(H)<0.
No complete H, AP realization, F7-free/hereditary certificate or choice of
unchosen endpoints is supplied here. Type m1 failure also does not rule
out another routing, other probability range, a changed candidate pool with
different requests, or a general recovery method. All original nonpositive
costs, original t, tree long increments and scientific review gates remain.

The next useful bounded task is to test the genuinely undecided host step:
construct or exclude a specified type-m1 incidence model under complete
linearity/degree/F7/hereditary filters, then actual arithmetic or explicitly
scoped exclusions, and compare alternative routes if a full host is found.
Counts, local atlas compatibility and an optimization obstruction alone
cannot settle that step or any universal inequality. Both assignments and
the numerical ledger remain open/unchanged.
