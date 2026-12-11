# Conditional signed core reduction across all maximum-center choices

The saved17-point core does not represent every maximum-center choice. Some choices have more than one exterior constraint at a core boundary point. We retain those incidences and the resulting negative boundary prices. A signed version of the deletion identity still gives an exact conditional reduction; it does not establish a universal recovery bound.

## AC1. Finite exterior slopes

Use the finite unit-cover definitions and exact profile gluing of [PR60 WN1–WN2](https://github.com/RocketSloth/erdos-757-research/blob/060e2a3164bbad56dcf2799d1af2e518221301d9/audits/phase28-rs0003-weighted-core/PROOF.md), which acknowledges PR59 AP2. Each exterior meets the core exactly at its named point z; exteriors for distinct boundary points are otherwise disjoint. Multiple connected exterior components meeting the same z are grouped before subtracting the duplicate cost of z once. All constraints belong to exactly one piece. The global activation S is fixed consistently in every piece.

Assume finite nonempty constraints, unit point costs, no additional forced/banned points, and that every active constraint containing z has another point. Write d_z(S) for the number of such constraints. Both forced/banned optima F_z(1),F_z(0) are finite. Let m_z(0)=F_z(0),m_z(1)=F_z(1)-1 and epsilon_z=m_z(0)-m_z(1). Adding z to a banned optimum proves epsilon_z>=0. Removing z from a forced optimum and adding at most one other point per newly uncovered constraint proves epsilon_z<=d_z(S). This is the general d-incidence form already stated in PR60 WN1; no new novelty claim is made.

## AC2. Signed deletion identity (general conditional proof)

Set K(S)=sum_z m_z(0). Restricting and uniting consistent covers gives

    tau(S)=K(S)+min_{C covers E_core(S)} [ |C|-sum_{z in C}epsilon_z ].

Thus internal points have weight1 and boundary points weight1-epsilon_z. The earlier binary-only reduction requires epsilon_z<=1; it cannot silently be imposed when d_z>1.

Let Z={z:epsilon_z>=1} and L=sum_z max(epsilon_z-1,0). Every point of Z has nonpositive weight. Adding all of Z to any feasible cover preserves feasibility and cannot increase its weight. Their total weight is -L. Every edge not hit by Z is disjoint from Z and has only unit-cost points. Therefore

    tau(S) = K(S)-L(S)+tau({ e in E_core(S): e intersect Z(S) is empty }).

The last minimum is an ordinary unit-cover problem on the remaining core points. For one inequality, take an optimal residual unit cover and adjoin Z, then the matching conditional exterior covers. For the other, adjoin Z to any weighted optimum and restrict it to the surviving constraints. Negative points must be included even if they are isolated after deletion or redundant for hitting constraints. This identity holds under the explicit finite piece/constraint/activation hypotheses; arbitrary-host decomposition into small cores is not established. Omitted-center credit is counted once after full recombination.

## AC3. Complete finite domain and independent implementations

Input is PR60's next-all-T-core-inputs.json, LF cdd52c335d4d4775a07cde9206058a56fbde487a0f0f5b11ebf0cb41c4769dd3, with six immutable source/proof/code pins. The domain is all45 actual maximum9-center choices in the existing arithmetic H+101/index1/injection013/chart242, and all512 global activation masks for each. The independent checker reconstructs the entire maximum-center inventory from the exact full-host degree-three conflict graph, not just the saved labels.

The producer reconstructs primal constraint blocks by recursively removing actual cut points. The checker independently uses DFS lowlink blocks and verifies the bag/cut-point tree and unique ownership of every residual triple and literal attachment pair. Both choose the lexicographically first sorted vertex tuple among largest bags. Primal biconnectivity alone does not imply two distinct internal constraints: one triple creates a triangle. Potential exterior incidences are measured from literal constraints. Larger incidence and repeated components at the same boundary point are retained.

For every actual S, the producer computes forced/banned exterior minima by shortest-edge branching, builds the complete signed message/weight maps and uses AC2's unit-cover deletion. The independent verifier uses a separate vertex include/exclude recursion with singleton propagation. It solves the signed core problem directly by weighted branching, including beneficial negative isolated points even when no constraints remain; it does not use the producer's signed-deletion function or import its solver. Every conditional cover, message, active incidence, K/L, unit minimum, signed minimum, combined residual cover and lifted full cover is checked. All23040 exact values must match the inherited PR58 tables, with each T's own baseline.

The algorithms are exact: shortest-edge branching exhausts the possible selected point in an uncovered edge; vertex branching exhausts inclusion/exclusion of the chosen available point, propagates mandatory singleton points, and handles an empty constraint as infeasible. A constraint-free signed state still selects every negative available point. Explicit covers give upper bounds and exhaustive recursion gives matching lower bounds. Sharing is limited to immutable pin/evidence I/O. Counts, exact counterexamples and failed binary transfers are in REPORT.md,summary.json and certificates.jsonl; all domains are finite and no cutoff is used.

## AC4. Controls, geometry and claim limits

Auxiliary constraints {z,u},{z,v} have m0=2,m1=0,epsilon=2 and effective core weight-1. With an empty core the exact signed value is-1; unsigned deletion would incorrectly return0. Singleton {z} and an added ban on u in {z,u} give banned infeasibility and remain outside AC1's hypotheses. No infinity arithmetic is performed. These controls have no arithmetic realization claim. Actual negative-weight cases are extracted from the already-realized source host only after fresh geometry verification.

The unchanged inspected pinned geometry replay retains dated commands/executable/version/exit/raw+LF sources and logs and rechecks4,082,925 quadruples,exact61 AP edges,true maximumD3=9,full tau31 and original residual26. Coordinates LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 remain fixed. Only5050 unequal-index pair sums are tested;the full host is not asserted Sidon. The different cores are mixed-constraint pieces inside this one host,not new arithmetic hosts.

All45-T baseline25..28/k3..6 multiplicities20/16/7/2,72 saved-T zero masks,actual exchange/triple failures,oldR0/R+,every routed/isolate/nonpositive cost,known-optimum dependence,294/42 geometry/9570-600 choices and earlier failures are preserved. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra retain separate statuses. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed extension and sharp5/9 stay open.

Classification: general conditional signed identity plus finite all45-T exact evidence and separate AI implementations,pending distinct scientific/human/formal review. Existing coordinator proof/audit only;assigned execution unattested,access/dispatch hold unchanged. No extra worker/model/spending,access retry/bypass,own approval,merge or later phase. Next isolate literal actual d=2 messages and determine which structural hypotheses prevent or permit epsilon=2;do not assume all topological failures force negative values or that finite roots exhaust arbitrary hosts.
