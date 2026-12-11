# One-incidence savings and the union of all minimum covers

A single chosen minimum cover cannot decide whether an extra demand is free:another optimum may meet it. The correct object is the union of every minimum cover. We prove this conditional criterion and check the complete one-incidence component domain of the existing source host,without applying it to the connected double-incidence branches.

## MU1. Exact conditional criterion (general)

Let V be a finite set of exterior points,z a distinct boundary point,and E0 a finite family of nonempty constraints on V. All point costs are1,and there are no additional forced/banned points. Suppose the only active constraint containing z is {z} union D,where D is a nonempty subset of V. Let F0,F1 be the minimum cover sizes with z banned/forced,respectively,and m0=F0,m1=F1-1. Then

    m1=tau(E0),
    m0=tau(E0 union {D}),
    epsilon=m0-m1 in {0,1}.

Forcing z satisfies its incident constraint and costs exactly1,leaving E0. Banning z leaves the additional constraint D. Adding a constraint cannot lower a minimum,while adjoining any point of D to an E0 optimum raises its size by at most1. Thus the difference is0 or1. If there is no active incident constraint,both exterior costs equal tau(E0) and epsilon=0;the test below must be gated by actual incidence.

Let M(E0) be the family of all minimum covers on the named exterior point set,and U(E0)=union_{C in M(E0)} C. Then

    epsilon=0 iff some minimum cover of E0 meets D
              iff U(E0) intersects D,
    epsilon=1 iff every minimum cover of E0 avoids D
              iff U(E0) is disjoint from D.

Indeed,epsilon0 means a cover of size tau(E0) also meets D;conversely any such minimum cover meets all constraints of E0 union{D}. The union equivalence uses existence of a point in D belonging to at least one optimum. It does not require all points of D to occur together in an optimum. This is an elementary criterion under explicit hypotheses,not a universal simultaneous-recovery theorem or novelty claim.

## MU2. Forced-point certificate for the union (general)

For v in V,let tau(E0;v) be the minimum among covers containing v. Then

    v in U(E0) iff tau(E0;v)=tau(E0),
    tau(E0;v)=1+tau({e in E0:v not in e},on V minus {v}).

The first equivalence is the definition of membership in some optimum. The second follows by restricting a forced cover outside v and adjoining v to an optimum of the untouched constraints. This is the singleton case of the forced-cover deletion identity already proved in [PR56 AF1](https://github.com/RocketSloth/erdos-757-research/blob/9eddbf12d80aa8452bc63d8812eb3def48323781/audits/phase28-rs0003-arbitrary-forcing/PROOF.md). No degree restriction is needed for MU1/MU2. An isolated exterior point has forced cost tau(E0)+1 and is not in U;for an empty E0 the unique minimum cover is empty. Unit positive costs are essential to these formulations.

## MU3. Quantifier countercontrol and infeasibility

For E0={{u,v}},D={u},both {u} and {v} are minimum covers. The chosen optimum{v} misses D,but another optimum meets D,so epsilon0. The union is {u,v},whereas the intersection of all optima is empty. Neither one chosen optimum nor that intersection can replace the union in MU1. This is an auxiliary unit-constraint control,not an asserted arithmetic/source-host realization.

For a singleton incident constraint{z},D is empty and banning z is infeasible. Likewise an extra ban on every point of D may cause infeasibility. Such states remain outside MU1's alternative/no-extra-ban hypotheses;infinity is explicit and is never subtracted as a finite number.

## MU4. Complete finite domain and independent methods

Input is PR62's next-minimum-cover-union-inputs.json,LFfde8f552d519be4f9982d460acd4241d1ae48976d3de325da1ba4a8505569a22,with six immutable pins. The root inventory,actual full host and inherited signed-core minima are explicit dependencies from PR61/62. We freshly rebuild every connected exterior component from original residual triples/literal attachment pairs in the pinned setup records. Components after deleting the core and independent boundary-rooted searches with an exterior connectivity traversal agree on the complete domain. Each component is classified by its exact potential incidence at its boundary. Only incidence1 components use MU1;the10 connected six-point incidence2 pieces remain excluded with their labels retained.

Every complete local activation mask is checked,including when the potential incident constraint is inactive. The producer uses shortest-uncovered-edge branching for ordinary minima and one forced-point optimum for every exterior point,to compute U by MU2. It saves each forced cost/cover,U,E0,D,actual incidence,m0/m1,covers and epsilon. The independent verifier uses vertex include/exclude with singleton propagation;on tied optimal branches it unions the points occurring in both optimal families. This computes the union of all optima directly,without using the producer's forced-point criterion to construct it. The verifier also checks every saved forced-point cost and cover separately. No mathematical helper is imported between implementations.

Exactness follows by exhausting a selected point of an uncovered edge or both membership choices of a vertex. A tied vertex recursion keeps both families' unions,while a strictly inferior branch is discarded. Singleton points are mandatory;empty constraint sets have unique empty minimum and empty union;empty constraints are infeasible. Explicit covers give upper bounds and complete recursions give matching lower bounds. Isolated points are tested in the forced-point domain even when no solver edge contains them.

For all global activation masks,the new component messages are recombined at their common boundary with its charge removed once. All one-incidence message references and every affected aggregate message are checked against PR61. Replacing them while retaining the independently verified connected d2 profiles/unit-core minima reconciles all23040 costs and builds explicit residual/lifted covers. This is source reconciliation using inherited core minima,not a new independent solution of every whole-host lower bound. Global center bits and the omitted-center credit remain shared and counted once. All inherited exact whole-host verifiers stay in CI.

## MU5. Geometry and claim limits

An unchanged inspected pinned geometry verifier is freshly replayed with dated argv/executable/version/exit/raw+LF source/log hashes. It checks4082925 quadruples,exact61 AP edges,true maximumD3=9,full tau31/original residual26. Coordinates LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 remain fixed. Only5050 unequal-index pair sums are checked;the full host is not asserted Sidon. These are mixed exterior constraint pieces inside the already-realized101-point host,not new standalone arithmetic hosts.

All30 d2 tables/520 activation rows/two nonisomorphic A/B families and failed uniform-A transfer,1280 L1 negative cases,all45-T baseline25..28/k3..6 multiplicities20/16/7/2,saved72 zeros,actual exchange/triple failures,oldR0/R+,every routed/isolate/nonpositive cost,known-optimum dependence,294/42 geometry/9570-600 choices and older failures are preserved. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra retain separate statuses. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed extension and sharp5/9 stay open.

Classification: general conditional union/forced-point criterion plus complete finite source-component evidence and separate AI implementations,pending distinct scientific/human/formal review. Existing coordinator proof/audit only;assigned execution unattested,access/dispatch hold unchanged. No extra worker/model/spending,access retry/bypass,own approval,merge or later phase. No arbitrary-host template exhaustion or independence of simultaneous demands follows from U alone.
