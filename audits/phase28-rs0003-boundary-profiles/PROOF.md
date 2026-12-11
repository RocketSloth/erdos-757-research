# A branch changes leaf cost through its complete boundary profile

Three left profile types explain the special Q-E/Q-F choices against ANY
branch meeting the left piece only at12,15,18. Knowing only the branch's
minimum cover size loses necessary information: two auxiliary branches
both have minimum15 but give opposite leaf responses. The general gluing
and marginal theorem below is proved without degree or arithmetic
assumptions. The three literal left profile tables are exact finite
certificates for the pinned source domain, checked by separate algorithms.
No arbitrary branch is asserted to extend to an arithmetic/admissible full
host. AI proof/audit pending distinct review; no human/formal validation,
unrestricted recovery, new numerical bound or novelty claim.

## B1: exact gluing and a minimum-attainment criterion

Let edge-disjoint hypergraphs A,B have vertex intersection exactly Z.
Let u belong to A outside Z. Define a(S) as the minimum A-cover whose
intersection with Z is exactly S; let a1(S) additionally require u.
Let b(S) be the corresponding exact B profile. An infeasible pattern is
infinity, never zero. Assume at least one common feasible pattern.
Restriction and union of covers give, respectively, both inequalities in

    tau(A union B) = min_S(a(S)+b(S)-|S|),
    tau(A union B;u) = min_S(a1(S)+b(S)-|S|).       (B1)

For each feasible a(S), adding u shows a(S)<=a1(S)<=a(S)+1. Thus the
marginal is0 exactly when at least one minimizing pattern of the first
expression has a1(S)=a(S); otherwise it is1. Indeed a zero-cost minimizing
pattern gives equality. If all minimizers cost1, every other integral
pattern was already at least1 above the old minimum, so the forced minimum
is exactly1 above it. A disconnected extra component of B adds the same
constant to all finite b(S) and cannot change this response. No assumption
that different conflict components separate residual covers is used.

## B2: literal cut and the three finite left tables

Use PR49 d4bd16ef9eabd93733000e9a380987cfd2b9743c and its pinned
next-boundary-profile-inputs.json. The100-point original hosts have60
edges. W=12..20 union25..28 union41..52 union71..94 has49 vertices and27
edges. The only edges crossing W are(1,9,12),(2,15,18). B is the edges
contained in W. A has all other edges and vertices(V minus W) union Z,
Z={12,15,18}; A has54 vertices/33 edges. A maximum selection T has four
fixed points in W and five variable points outside W; each removes12/15
edges respectively. The residual pieces have45/49 vertices,15/18 edges,
and intersection exactly Z; their union has91 vertices/33 edges. Vertex
sets are retained when removing edges. The two crossing edges survive.
Z is isolated on the first four right branches but never globally.

Order boundary patterns by the three bits12,15,18, least significant
first: empty,12,15,12+15,18,12+18,15+18,all. The normalized profiles below
subtract the SAME k=min_S a(S) from both a and a1, with u=55.

|left type|k|a-k|a1-k|occurrences|
|---|---:|---|---|---:|
|F (Q-F)|13|0,1,1,2,1,2,2,3|1,1,1,2,1,2,2,3|480|
|E0 (Q-E, remaining core avoids29)|14|0,0,0,0,0,0,1,1|0,0,0,1,0,1,1,2|240|
|E1 (Q-E, remaining core contains29)|13|0,0,0,1,0,1,1,2|1,1,1,2,1,2,2,3|240|

These tables have no infeasible entries. certificates.jsonl contains all26
literal left catalogs, their49 retained vertices/18 edges and16 explicit
exact-pattern covers each; all960 source occurrences map to one catalog.
All336 ordered CORE8 injections are retained; Q-E and Q-F each occur480
times (96 injections times five fixed rows). This is a finite template
table, not an exhaustion of arbitrary hosts or cores.

For the finite lower bounds, after forcing F and banning D, discard edges
met by F and remove D from the other edges. An empty edge is infeasible.
Otherwise remaining point degrees are at most2. The cover number is
|F|+m-nu(J), where J is the remaining edge-intersection graph. Assigning
covered edges to chosen points yields a matching lower bound; a maximum
matching plus one point per unmatched edge gives the upper bound. This
argument also holds for shrunken singleton/two-point edges. Isolated
vertices remain present and cost nothing unless forced. The independent
verifier computes complete matching tables on each connected J component,
while the producer branches directly on uncovered hyperedges. Exact
witnesses check attainability under every forced and banned pattern.

## B3: response to an arbitrary branch profile

Suppose a literal left piece has one of the tables above, and an arbitrary
branch has an exact profile b with at least one finite entry. Infinity is
allowed. Substitution in B1 gives the following complete conditional rule:

* F: cost1 iff b(empty) is strictly below every nonempty b(S); otherwise0.
* E1: cost1 for every branch profile.
* E0: put G=min(b0,b1-1,b2-1,b4-1,b6-1) and
  H=min(b3-2,b5-2,b7-2). Cost1 iff H<G; otherwise0.

For F, a-k=|S|, so unforced minimizers are exactly minimizers of b and only
the empty pattern costs1. For E1 every pattern costs1. For E0, zero-cost
patterns are0,1,2,4,6 and the others3,5,7 cost1; subtracting |S| gives G/H.
These substitutions prove the rule for all feasible branch profiles,
independently of the finite numeric control domain used by the verifier.

## B4: actual branches recover96+192

The first four fixed rows each leave12 disjoint completion triples and
three spokes covered by their completion roots, with Z isolated inside B.
The12 disjoint triples give the lower bound; adding exactly S gives
b(S)=12+|S|. The fifth row leaves three block triples and12 completion
triples, all disjoint, so b(S)=15: choose the forced boundary point or a
private block point as needed. Thus all40 right patterns have direct
matching lower bounds and explicit cover witnesses, freshly checked.

F costs1 on the first four rows and0 on the fifth, giving96 free choices.
E0 costs0 on the first four rows (G=H=12), and1 on the fifth
(H=13<G=14). E1 always costs1. Exactly48 Q-E injections have the remaining
edge avoid29, giving48*4=192 free. Together288 of960 special choices are
free and672 costly; the other3870 one-spoke choices retain their PR49
classification, giving4542 costly and no free p-only choices overall.

## B5: controls and preserved limits

Add three disjoint triples on101..109 to a first-row branch. Its minimum
is15 and exact profile15+|S|. The fifth branch also has minimum15 and
profile15. Gluing either to the SAME F left piece gives costs1/0; gluing
to the SAME E0 left piece gives0/1. Literal auxiliary graph minima are
checked independently. These controls refute the shortcut that the scalar
branch minimum suffices. They are auxiliary cover graphs, not new integer
(4,5) constructions or admissible100-point host extensions.

A boundary-only edge Z has profile(infinity,1,1,2,1,2,2,3); this explicitly
tests infeasibility. Additionally all65535 nonempty-feasible numeric
vectors in{infinity,0,1,2}^8 are checked against all three closed rules
(196605 controls). These numeric vectors need not be realizable profiles;
the all-profile proof is B1/B3, not a finite inference.

The original10170 maximum-T9 domain, 294 realized/42 graph-only source
scope, earlier four-port/root tables, closed17-point and two-path controls,
new-edge full costs and ledger5642 are inherited unchanged. Actual old
residual minima and forced55 minima are freshly checked on all960 cases;
all original costs and known-optimal full-cover dependence are not removed.
No new arithmetic trial, actual assigned High/Medium run, human/formal
review, merge, model/capacity attestation or universal recovery is claimed.
