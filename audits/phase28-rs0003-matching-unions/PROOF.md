# Degree-scoped matching certificates for minimum-cover unions

Matching gives an exact certificate for the union of all minimum covers when every point of the constraint family has degree at most two. The source also contains degree-three states. We retain them separately and test actual cover values before declaring a shortcut false;violating a sufficient hypothesis alone is not a counterexample.

## MC1. Dependencies and exact matching/cover identity

Use finite nonempty constraints E on a named point set V,unit positive cover costs,and no additional forces/bans. The edge-intersection graph J has one graph vertex per constraint and an edge when two constraints share a point. If every point has degree at most two,then

    tau(E)=|E|-nu(J).

This is the degree-two identity already used in [PR56 AF1–AF2](https://github.com/RocketSloth/erdos-757-research/blob/9eddbf12d80aa8452bc63d8812eb3def48323781/audits/phase28-rs0003-arbitrary-forcing/PROOF.md),with prior standard matching attribution retained there. We restate the elementary argument for audit completeness,no novelty claim. Given a matching,choose one shared point for each matched constraint pair and one arbitrary point for each unmatched constraint. This covers E with at most |E|-|matching| points. Conversely,assign each constraint to one selected point in any cover. Each point receives at most two constraints. The paired assignments form a matching of size at least |E|-|cover|,so |cover|>=|E|-nu(J). This proves equality. Empty E has tau0/nu0;isolated graph vertices represent nonempty unmatched constraints and still cost one. Arbitrary constraint sizes and shared-point twins are allowed;the hypothesis is on the degree of every point,not only the queried point.

## MC2. Union membership and arbitrary queried points (general conditional proof)

For v in V,let B(v) be the set of incident constraint indices,viewed as graph vertices of J. The forced-point deletion identity gives tau(E;v)=1+tau(E minus B(v)),on V minus{v}. Under MC1,the remaining family also has point degree at most two and its intersection graph is J-B(v). Hence

    tau(E;v)-tau(E)=1-|B(v)|+nu(J)-nu(J-B(v)).

By the [PR63 minimum-cover-union criterion](https://github.com/RocketSloth/erdos-757-research/blob/ec0bd1481902b9dfddcf2a2eb558596dfab6c927/audits/phase28-rs0003-minimum-cover-unions/PROOF.md),v belongs to the union U(E) of all minimum covers exactly when this excess is zero. Thus degree0 points are excluded,degree1 points need matching drop0,and degree2 points need matching drop1. B(v) can contain two graph vertices for a shared point;it must not be relabeled as one vertex. The correction1-|B(v)| is essential. For the sole active one-incidence boundary constraint{z}unionD,epsilon1 iff D misses this union,with the inactive-incidence gate and all PR63 hypotheses retained.

## MC3. What remains true without the degree bound

The matching construction above still gives a cover of size at most |E|-nu(J) for any finite nonempty constraint family. It is an upper bound,not necessarily an exact minimum. The constructed points can coincide when a point meets three constraints,which is precisely why the reverse assignment argument fails. Similarly1+(|E|-|B(v)|)-nu(J-B(v)) is a forced-cover upper bound,not automatically an optimum. Subtracting two upper bounds need not give the correct excess or union membership. Actual mismatches must be demonstrated with independently verified generic minima and explicit covers;states outside the sufficient hypothesis are not automatically called counterexamples.

## MC4. Complete finite domain and independent algorithms

Input is PR63's next-matching-union-inputs.json,LF738fc00216075891662b40fa7e2cb0800c76408a9204e1af61752bdc200da000,with six immutable source/proof/code pins. The complete domain is2510 local activation states in380 one-incidence components of the existing source host. Both implementations freshly rebuild E from the named component constraints/global center labels,remove the incident boundary constraint,measure point degrees and construct every J and B(v) map. Exactly1921 states satisfy point degree<=2;589 degree-three states are kept separate. This split is checked from literal E,not inferred from the boundary incidence.

The producer computes maximum matchings by graph-vertex subset recursion:for a chosen vertex,either leave it unmatched or match it to any available neighbor. The independent verifier instead branches on a graph edge,including it and removing its endpoints,or excluding just that edge. Both recurrences exhaust the matching choices and retain one explicit optimal matching. Isolated graph vertices are accounted for in the cover identity even though they do not contribute to the matching. Every saved matching is checked for graph membership and disjoint endpoints;complete recurrences give matching upper bounds. All vertex-deletion graphs and point incidence maps are checked.

On the eligible domain,the matching identity certifies ordinary and forced minima and the complete union,matching every saved point-forcing cost,cover and boundary epsilon from PR63. On the589 higher-degree states,the producer freshly solves generic covers by shortest-uncovered-edge branching;the verifier independently solves them by vertex include/exclude with singleton propagation and tied-optimal-family unions. These generic values check the old minima and expose any actual unsafe matching extrapolation. No mathematical solver is imported between implementations. Only immutable pin/evidence I/O is shared.

Exact counts,scope-qualified successes,unsafe predictions and source counterexamples are in REPORT.md,summary.json and certificates.jsonl. The one-chosen-optimum/intersection countercontrol and the10 excluded connected d2 A/B pieces remain preserved. The previous194560 component/184320 aggregate references and all23040 whole costs remain inherited checked data;this audit does not claim new independent whole-host minimization or a new global recovery theorem.

## MC5. Geometry and claim limits

An unchanged inspected pinned geometry verifier is freshly replayed with dated argv/executable/version/exit/raw+LF source/log hashes. It checks4082925 quadruples,exact61 AP edges,true maximumD3=9,full tau31/original residual26. Coordinates LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 remain fixed. Only5050 unequal-index pair sums are checked;the full host is not asserted Sidon. E is a mixed constraint family inside the existing101-point host,not a new standalone arithmetic host.

All30 d2 tables/two A/B families/failed uniform-A transfer,1280 L1 negative cases,all45-T baseline25..28/k3..6 multiplicities20/16/7/2,saved72 zeros,actual exchange/triple failures,oldR0/R+,every routed/isolate/nonpositive cost,known-optimum dependence,294/42 geometry/9570-600 choices and earlier failures are preserved. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra retain separate statuses. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed extension and sharp5/9 stay open.

Classification: general conditional matching/union identity plus complete finite degree-scoped evidence and separate AI implementations,pending distinct scientific/human/formal review. Existing coordinator proof/audit only;assigned execution unattested,access/dispatch hold unchanged. No extra worker/model/spending,access retry/bypass,own approval,merge or later phase. Finite matching certificates do not exhaust arbitrary hosts or imply independence of simultaneous demands.
