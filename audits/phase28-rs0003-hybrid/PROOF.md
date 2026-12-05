# Hybrid fixed-route ledger and deterministic preload reserves

We can combine centers chosen for certain with independently sampled centers,
provided every already-requested endpoint and every initial long cost remains
in the accounting. A deterministic preload can consume the entire rank-three
reserve: the old half-probability bound cannot simply be reused. An existing
246-point integer host demonstrates this failure. This is a scoped proof and
AI computational audit, pending distinct review, not a new universal bound,
human/formal certification or a solution of Erdős757.

Inputs are PR35 at6cede1f31a7c81c63b5a7c7cff5b58382ec8db17 and its
six pinned source/control files in next-hybrid-ledger-inputs.json. We retain
the FC/SF/SL definitions at research1d760097 and the separate PR19 audit.
Previous artifacts and failures remain unchanged.

## H1: the exact hybrid certificate

Let H be finite, subcubic and3-uniform. T consists of degree-three centers,
each edge meeting T at most once. Set t=|T|, R=H-T including isolates,
k=t-(tau(H)-tau(R)), W=88n+53m-300tau. For a residual component K put
e_K(A)=tau(K;A)-tau(K) and gamma_K=2W(K). Fix disjoint sets D0,U inside T
and one endpoint outside T on each of their spokes, before sampling. D0
is always retained; independently retain a in U with probability p_a in[0,1].
Let A0_K be D0's endpoint union and A_K(D) the random union. A center's
requests can meet several components. Neither components nor their costs
are assumed independent.

For each outcome, minimum residual covers containing A0_K union A_K(D),
together with T minus (D0 union D), cover every edge of H. Therefore

    k >= |D0|+|D|-sum_K e_K(A0_K union A_K(D)).             (H1a)

The vertex/edge decomposition and definition of k give the exact identity

    2W(H)=sum_K gamma_K-106t+600k.                         (H1b)

On designated rank-three/four saturated trees use the existing SF1 short
cost c_K; on every other component keep c_K=e_K, including all nonpositive
components and isolates. Define the FULL, unshifted long expectation

    pi_K=E[e_K(A0_K union A_K(D))-c_K(A0_K union A_K(D))].

Taking expectations in(H1a) and substituting(H1b) proves

    2W(H) >= sum_K(gamma_K-600pi_K)-106t
      +600[|D0|+sum_(a in U)p_a
                  -sum_K E c_K(A0_K union A_K(D))].       (H1c)

This keeps original t even for a small pool. It charges each component's
structural credit, short/exact cost and long cost once. No positivity of a
component is used. Deterministic selection is not independent retention
at p<=1/2; it must not be smuggled into that hypothesis.

## H2: normalize the incremental cost without losing the preload

Write c0_K=c_K(A0_K) and d_K(B)=c_K(A0_K union B)-c0_K. Both exact forced
costs and the existing short cost are monotone with single-vertex marginals
in[0,1], so d_K has those properties and d_K(empty)=0. This follows directly
by applying the original marginal inequality to A0_K union B; it does not
require the preload to be free. Strip paid requests: R_(a,K)=P_(a,K) minus
A0_K. Empty local R groups are omitted, without removing their centers from
the global saving sum. Then exactly

    E c_K(A0_K union A_K(D))=c0_K+E d_K(union_(a in D) R_(a,K)).

The SL1 envelope applies to this normalized d: put i_a=d(R_a),
s_a=|R_a|-i_a, j_ab=max(0,min(s_a,s_b)-|R_a intersection R_b|). Then

    E c_K <= c0_K+sum_a p_a i_a+sum_(a<b) p_a p_b j_ab.

For completeness, choose in a nonempty retained set a sponsor of largest
s_a. Start with its group. Each other group b adds at most
|R_b minus R_a|=i_b+s_b-|R_b intersection R_a|<=i_b+j_ab points; unit
marginals bound their extra cost. Add the remaining nonnegative pair terms.
Average the resulting pointwise inequality. Components designated exact
in(H1c), particularly nonpositive components, may instead be evaluated by
their full union distribution. None of this subtracts e(A0)-c(A0) from pi:
the initial long gap is still charged in full.

## H3: exact singleton expectation with arbitrary preloading

For one triple on vertices0,1,2, e(A)=|A|-1_(A nonempty). For fixed A0 and
nonempty random sponsor groups P_a,

    E e(A0 union A(D))
      =sum_v[1-1_(v not in A0) product_(a:v in P_a)(1-p_a)]
        -1+1_(A0 empty) product_a(1-p_a).                 (H3)

Each summand is the probability v is requested. The union is empty exactly
when A0 is empty and every sponsor is absent. Empty products are1, so this
also covers no sponsors and no preload. Independence is required for the
products; the underlying indicator identity holds for every distribution.
If A0 is nonempty the formula is |A0|-1 plus the hit probabilities of its
unpaid vertices. Thus the initial cost max(0,|A0|-1) cannot be discarded.

The declared LOCAL capacity domain records deterministic spoke incidence
counts d0_v in{0,1,2}, with A0 their support, and multiplicities0..2 of all
seven nonempty random groups. Reject whenever d0_v plus the number of
random incidences at v exceeds2. There are27*2187=59049 candidate pairs,
461 admitted and58588 rejected. Every admitted multiset has at most six
random sponsors. All2899 retained sponsor subsets and3688 exact rational
probability controls are checked, including uniform0,1/8,1/3,1/2,1 and three
unequal vectors per pattern. Deterministic sponsor identities are not encoded;
the atlas supplies neither global |D0| nor full-host/arithmetic realizability.

## H4: the three rank-three reserve cases

Keep the original saturated block/connector tree and short projection
definition. The full-minus-short gap Delta is0 or1 at ranks3/4. One proof
uses the two rank-three and three rank-four labeled templates in the pinned
classification: each nonshort three-connector set can lose one connector to
become short; for all four connectors, deleting connector0 is short in each
of the three rank-four templates. Deletion lowers the Hall defect by at most
one. The exact forced-cost/Hall identity and duplicate term are unchanged.

At rank three, a hit connector leaves at most two eligible connectors, all
short. A gap thus requires no hit connector. It also requires every leaf
block hit: from all three connectors, drop the unique connector of an unhit
leaf; the removed unhit neighbor offsets its loss, giving a short competitor
of at least the same defect. Consequently:

1. If A0 is empty in this component and all random p_a<=1/2, the original
   SL2 argument applies unchanged: pi<=57/64 and gamma-600pi>=173/8.
   Its at least five leaf sponsor sets have size<=4, each sponsor occurs in
   at most three. A set of size<=3 gives hit probability<=7/8; otherwise
   among any five four-element sets a pair intersects in<=2, since the ten
   pair intersections sum to<=sum_a binom(d(a),2)<=sum_a d(a)=20.
   Both sets are hit with probability<=1-2/16+1/64=57/64. Couple p_a up to
   one half for these increasing leaf-hit events, not for Delta itself.
2. If A0 hits any connector, Delta=0 for EVERY outcome, so pi=0 and the
   whole gamma=556 remains, with c(A0) still paid separately.
3. A private-vertex preload without a hit connector has no such inherited
   57/64 bound. Evaluate pi exactly or keep the safe pi<=1, giving only
   gamma-600pi>=-44. The actual host below attains pi=1 for this fixed route.

At rank four, any preload retains pointwise Delta<=1, hence the safe
gamma-600pi>=730-600=130 needs no retention-probability restriction. The
finite checks enumerate every reachable block/connector hit state of both
rank-three templates, the actual chain labeling and all three rank-four
templates; the written arguments, not sample probabilities, prove the cases.

## H5: actual integer-host negative controls

Use the original rank-three chain on21 vertices, blocks(3b,3b+1,3b+2) for
b0..6 and connectors(0,3,6),(7,9,12),(13,15,18). Its private leaf roots are
(2,5,11,17,20). Glue the pinned46-point spoke gadget to each root, identifying
its label9. Its seed values/edges are retained, with two private arms per
local center5,6,7; full integer coordinates are in the certificate. Choose
the row endpoints9,0,4 respectively, and the smaller endpoint on each
private spoke. D0 consists of the five mapped local center5 vertices. Their
main-chain preload is all five roots and hits no connector. The remaining
ten centers request no main-chain vertex. Hence its Hall defect is1, short
defect0 and pi=1 for every independent choice of the remaining centers,
including p=0 or1/2. With no preload and all fifteen centers random at one
half the same route has pi=(1/2)^5=1/32. The hypotheses, not the host, changed.

The full host has(n,m,t,tauR,tauH,k,W)=(246,125,15,77,78,14,4873).
The independent certificate check verifies distinct integer coordinates,
all30135 distinct pair sums, exact125 AP edges with distinct middles,
linearity, subcubic degrees, connectedness, T exactly the degree-three
vertices and full F7 exclusion. Pair-sum injection AND linearity imply(4,5): two
different equal-distance pairs on four points either are disjoint, violating
pair-sum injection, or overlap into an AP. Two AP triples on four points
would intersect in at least two vertices, contrary to linearity. Hence at
most one distance repetition is possible among the six pairs, and there
are at least five distances. Also every
contained AP has a different nonextreme middle, proving hereditary
m(S)<=|S|-2 for |S|>=2. These are sufficient exact geometry arguments,
not a claim that all four-point or all vertex subsets were brute forced.

For exact minima, each gadget's six private arms has two disjoint terminal
triples: it needs exactly two outside-seed points, attainable by taking
both spoke endpoints regardless of the seed-center choices. Enumerating
all1024 subsets of the ten-point seed gives outside-root contributions15
when root absent and14 when present. Removing centers leaves two seed
triples and twelve private triples, contribution14 in either root state.
Enumerating all32 exact root-presence patterns in the chain and summing
these contributions gives tauR77,tauH78. Explicit covers are also supplied.

The remaining70 residual components are single triples; every route requests
at most one of their vertices, so every one has zero excess. For all1024
hybrid outcomes the total exact cost is1 and short cost0. The resulting
expected saving is4+10p for uniform remaining-center probability p. Taking
all15 centers deterministically gives saving14 and the exact H1c ledger
2W=9746. If one wrongly drops the initial long gap, its claimed ledger is
10346>9746. This is an actual-host counterexample to that accounting rule,
not W<0, a minimal weighted counterexample or a new density bound.

Two smaller controls retain initial costs explicitly. In a singleton,
A0={0,1}, random P={2},p1/2 gives full mean3/2, initial1 and incremental1/2.
In the nonpositive two-edge component012,034, A0={1}, random P={3},p1/2
gives full mean1, initial1 and incremental0; its L=-333. Dropping either
initial charge undercounts. The inherited28-point t1,k0 regression remains.

## Remaining task

This certifies any specified fixed hybrid pool and its routes; it does not
prove that every admissible host has a pool with nonnegative ledger. The
next target is to account for private-preload risk while selecting pools:
derive a sound component budget or adaptive choice rule, and test it on
these exact controls and full-host cases. Reusing57/64 without its hypotheses,
discarding nonpositive/initial charges, or inferring global feasibility from
the local atlas remains invalid. Both assignments and distinct review stay
open; no scientific, approval, merge, model, capacity or spending gate moved.
