# Exact singleton short loss and its fixed-pool ledger

For a residual component consisting of one triple, the extra cover cost of
the union of routed requests has a closed expectation formula. It preserves
all higher-order sponsor effects and can replace the coarse quadratic term
for that component in the existing fixed-pool ledger. A complete local atlas
checks the capacity domain. These local patterns are not asserted to be
realizable full arithmetic hosts, and the argument does not choose a good
pool or prove a universal density bound.

Classification: scoped mathematical proof supplied with finite independent
code checks/AI audit, pending distinct review. No human/formal certification,
novelty or priority is asserted. This continues the FC/SL framework at
source1d760097, independently audited in PR19, without changing its claims.

## S1: exact expectation, including unequal probabilities

Let K have vertices{0,1,2} and its single triple edge. For A subset V(K),

    e_K(A)=tau(K;A)-tau(K)=max(0,|A|-1).

Indeed tau(K)=1; a nonempty forced set is itself a cover, whereas an empty
forced set needs one point. Let s distinct sponsors have fixed nonempty
request groups P_a subset V(K). Groups may be equal, but sponsors remain
distinct. Retain sponsors independently, with probabilities p_a in[0,1].
Let A(D) be the union of the groups of retained sponsors and N=|D|. Then

    Phi_K = E e_K(A(D))
      = sum_v [1-product_(a:v in P_a)(1-p_a)]
        -1+product_a(1-p_a).

Proof: e_K(A)=|A|-1_(A nonempty). The probability that v is requested is
one minus the probability that all its sponsors are absent. Since every
group is nonempty, A is empty exactly when no sponsor is retained. Sum
these indicator expectations. Empty products are1, so s=0 gives Phi_K=0.
The identity needs no capacity bound. Independence is needed for the product
expressions; independence between different residual components is not used.

For uniform p, write d_v=number of sponsors requesting v. Then

    Phi_K(p)=sum_v[1-(1-p)^d_v]-1+(1-p)^s.

In a subcubic host a singleton vertex has one residual incident edge and
at most two incident spokes, so d_v<=2. Put L=sum_a |P_a|=sum_v d_v and
n2=number of vertices with d_v=2. Under this capacity hypothesis,

    Phi_K(p)=L p-n2 p^2-1+(1-p)^s.                     (1)

Repeated requests for one vertex are charged only once in the union.

## S2: exact gap from the SL1 quadratic envelope

Use precisely the SL1 individual/exposure definitions on these fixed groups.
Since each group is nonempty, i_a=|P_a|-1 and its slack |P_a|-i_a=1. Hence

    I=L-s,    j_ab=1_(P_a and P_b disjoint),    J=sum_(a<b) j_ab.

Assume d_v<=2. For arbitrary independent p_a define

    h_ab=max(0,|P_a intersection P_b|-1),
    g(N)=binom(N,2)-N+1_(N>=1).

The exact envelope gap is

    sum_a p_a i_a + sum_(a<b) p_a p_b j_ab - Phi_K
      = sum_(a<b) h_ab p_a p_b + E g(N) >= 0.          (2)

To prove it, at a vertex requested by two sponsors the difference between
its summed request marginals and its hit probability is exactly p_a p_b;
at a vertex with at most one sponsor it is zero. Thus the total such
difference is sum_(a<b)|P_a intersection P_b| p_a p_b. After subtracting
the individual '-1' terms and including the disjoint-pair terms, each pair
has coefficient |intersection|+1_(disjoint)=1+h_ab. The remaining expression
is E[binom(N,2)-N+1_(N>=1)], proving (2). For N=0,1,2 this function is0;
for N>=3 it equals(N-1)(N-2)/2>=0. This proves the inequality without
assuming pairwise costs determine the union cost.

For uniform p let alpha=sum h_ab. Each repeated vertex contributes to one
sponsor-pair intersection, so alpha=n2-number_of_intersecting_sponsor_pairs.
Equivalently alpha=J+n2-binom(s,2). Therefore

    pI+p^2J-Phi_K(p)=alpha p^2+Q_s(p),
    Q_s(p)=1-sp+binom(s,2)p^2-(1-p)^s=E g(N)>=0.       (3)

This exposes the higher-order correction exactly. For three sponsors with
groups{0},{1},{2}, Phi=3p^2-p^3, while pI+p^2J=3p^2. The cubic term cannot
be replaced by a polynomial of degree at most two. At half retention the
exact cost is5/8 and the envelope is3/4, a gap1/8. For two sponsors both
requesting{0,1}, Phi=2p-p^2 versus envelope2p; their extra overlap contributes
alpha=1. Two requests for the same single vertex cost0, whereas requests
for different single vertices have expected excess p^2.

The independent-retention hypothesis is essential: for groups{0},{1}, if
both sponsors are retained together with probability1/2 and otherwise both
are absent, the marginals are1/2 but actual excess is1/2, versus the
independent-product value1/4. This is a probability-model counterexample,
not a full-host or universal-bound counterexample.

Capacity is essential to(1)–(3): three sponsors all requesting{0} have true
cost and quadratic gap0. At half retention the putative capacity-two gap
decomposition would instead contain E g(N)=1/8. S1's product identity still
holds. This out-of-domain control is retained; it is not a subcubic host.

## S3: sharp envelope over the local capacity domain

Consider all multisets of nonempty groups on three labeled vertices, with
every d_v<=2. Each of the seven possible groups has multiplicity at most2.
There are at most six request incidences and at most six sponsors. Include
the empty pattern. The feasible pairs(s,L) are(0,0) and

    1<=s<=6,    s<=L<=min(3s,6).

There are19 such pairs. Since L=d1+2n2 and d1+n2<=3,

    n2>=max(0,L-3).

For every feasible(s,L), equality is attainable within this local domain.
If L<=3, start with one group of L different vertices and split it into s
nonempty groups. If L=4,5,6, start with two groups respectively

    ({0,1,2},{0}), ({0,1,2},{0,1}), ({0,1,2},{0,1,2}).

They have degree patterns(2,1,1),(2,2,1),(2,2,2). Split groups into nonempty
parts until there are s groups. Each split preserves all d_v and is possible
until s=L. Because L>3 implies s>=2, this covers the full stated range.
All groups remain nonempty subsets and no vertex load exceeds2.

Consequently, for every uniform p in[0,1], the exact maximum expected excess
among local capacity patterns with fixed(s,L) is

    Phi_max(s,L;p)=L p-max(0,L-3)p^2-1+(1-p)^s.       (4)

The same witness works for all p. For p>0 the maximizers are precisely the
patterns attaining the minimum n2; at p=0 all costs vanish. This is sharp
in the declared abstract local domain, not a claim that the maximizing
patterns extend to full hosts with all degree/F7/hereditary/AP hypotheses.

## S4: substitution in the existing mixed fixed-pool ledger

Let H be finite, subcubic and3-uniform; T is a selected set of degree-three centers,
with each edge meeting T at most once. Put t=|T|,R=H-T, including isolates,
k=t-(tau(H)-tau(R)), and W(H)=88n+53m-300tau(H). For each residual component
let gamma_K=2W(K). Fix a candidate pool U0 subset T and one endpoint of each
of its three spokes, before retention. The groups P_(a,K) are the distinct
requests of a in K; empty groups are not sponsors of K. Independently retain
centers with probabilities p_a, and use their unchanged fixed routes.

For each outcome, residual covers containing its endpoint unions, together
with the centers not retained, cover H. Thus

    k >= |D|-sum_K e_K(A_K(D)).

Also n_H=sum n_K+t,m_H=sum m_K+3t and tau(H)=tau(R)+t-k give exactly

    2W(H)=sum_K gamma_K-106t+600k.

Let S be the singleton-triple residual components and O the others. On the
designated rank-three/four trees use the existing short cost c_K and write
pi_K=E(e_K-c_K). Elsewhere in O keep c_K=e_K and pi_K=0, including every
nonpositive component. A singleton has c=e,pi=0 and gamma=34. Taking
expectations and substituting S1 gives the conditional fixed-pool bound

    2W(H) >= 34|S|+sum_(K in O)(gamma_K-600pi_K)-106t
        +600[sum_(a in U0)p_a-sum_(K in S)Phi_K
                             -sum_(K in O)E c_K(A_K(D))].             (5)

Each structural credit, long increment and short/exact cost is counted once.
Centers may sponsor several components, so their component costs can be
dependent; linearity of expectation is enough. Formula(5) uses actual pi_K
and remains an inequality for every fixed route/pool. Existing57/64 and173/8
rank-three reserve substitutions retain their separate p_a<=1/2 hypotheses;
this result does not enlarge their probability range. Uniform p can use
(1) exactly, or(4) as a safe local upper bound if only(s,L) is known.

A nonnegative right side certifies W(H)>=0 for that particular pool. No
existence of a certifying pool for every host, no omitted nonpositive costs,
and no mixed chi<=8/291, universal weighted inequality or new density bound
is supplied. The28-point t1,k0 regression and all former scope limitations
remain in force. Both Phase XXVIII assignments and distinct review stay open.
