# Conditional zero/one weighted-core normalization

The exterior pieces can change the price of selecting a boundary point. When each exterior piece has at most one constraint touching that point, its saving is exactly zero or one. The remaining calculation is an ordinary cover problem on the core after free boundary points are selected. This is a conditional reduction, not a universal description of arithmetic hosts.

## WN1. A finite one-incidence lemma (general)

Let E be a finite family of nonempty constraints on V, with unit cover costs. Fix z in V. Assume there are no additional forced or banned vertices, and at most one constraint contains z; any such constraint contains a point other than z. Let F_b be the minimum cover cardinality with z banned (b=0) or forced (b=1). Both values are finite: V minus {z} meets every constraint, and V is a forced cover. Put m_0=F_0 and m_1=F_1-1, counting only exterior selections in m_1. Then

    -1 <= delta=m_1-m_0 <= 0.

To obtain a forced cover from a banned optimum, add z; hence F_1<=F_0+1 and m_1<=m_0. Remove z from a forced optimum. At most one constraint can become uncovered; if necessary add one of its other points. This yields a banned cover of size at most F_1=m_1+1, proving m_0<=m_1+1. With no incident constraint no addition is necessary, and delta=0. Integrality gives delta in {-1,0}. More generally d incident constraints give -d<=delta<=0 by adding at most one point for each uncovered constraint.

## WN2. Conditional core identity (general)

Let a finite core V_0 have constraints E_0(S). For each boundary point z in B subset V_0, let an exterior V_z meet V_0 exactly at z. Different exteriors are disjoint, every global constraint lies in exactly one indicated piece, and there are no cross-piece constraints or additional forces/bans. Activation S is fixed globally, including when one center activates constraints in multiple pieces. Assume WN1 in every active exterior. With its m_z(b), write epsilon_z=m_z(0)-m_z(1) in {0,1} and K=sum_z m_z(0). Exact restriction and union of covers give

    tau(S) = min_{C covers E_0(S)} [ |C| + sum_z m_z(1_{z in C}) ]
           = K + g_a(epsilon),

where g is the minimum core cover weight, internal weights are 1, boundary weights are 1-epsilon, and a is the core projection of the same S. A forced exterior cover includes z, and m_z(1)=F_1-1 subtracts its duplicate charge exactly once. Infeasible profiles cannot be treated as finite; WN1's assumptions ensure they do not arise in this normalization. The identity itself is an explicit specialization of the earlier exact profile gluing in [PR59](https://github.com/RocketSloth/erdos-757-research/blob/d2788ee51fa12564d6dcab897d7cbdf9ec71b177/audits/phase28-rs0003-articulation-profiles/PROOF.md), AP2. No novelty or exhaustive literature claim is made.

Let Z={z:epsilon_z=1}. All weights are nonnegative and the points of Z cost zero. Adding every point in Z to any cover preserves feasibility and cost. The edges already hit by Z may therefore be deleted; every other edge is disjoint from Z and has only unit-cost vertices. Consequently

    g_a(epsilon) = tau({ e in E_0(a) : e intersect Z is empty }).

The right side is an ordinary unit-cost cover minimum. Its points can be restricted to V_0 minus Z. This deletion formula is proved under these hypotheses, not inferred by interchanging separate minima.

## WN3. Literal finite verification

Source is PR59 d2788ee51fa12564d6dcab897d7cbdf9ec71b177 and its source-pinned next-weighted-core-inputs.json (LF8c41c8d4466797d3c05507245d05977bb4f9c9265cf44f970c8f8574af1141a5). Six inherited source pins are checked before computation. The core has 17 points {0,1,2,3,4,6,9,11,12,23,32,35,37,95,96,97,98}, boundary {2,4,6,11,12,23,37,98}, and direct center support {5,10,22,29}.

Two implementations reconstruct exterior pieces from the literal potential constraints: connected components after removing the core, and separate searches from each boundary point without passing through other core points. The eight exteriors partition all 75 exterior points, contain no cross-constraints, meet the core only at their named boundary and each have exactly one potential incident constraint there. Actual activation gives zero or one incident constraint.

The producer enumerates every one of 2^17 core subsets and determines all exact boundary/activation profile minima. It evaluates every one of 16x256=4096 abstract activation/saving states by minimizing these complete tables. The separate verifier instead includes all zero-weight boundary points, deletes hit edges and solves the remaining unweighted problem by vertex include/exclude recursion with infeasibility and singleton propagation. Neither mathematical solver is imported by the other. A shared module handles only pin checking, subprocesses and evidence I/O.

For all 512 actual activation masks, the producer solves both forced/banned exterior minima by shortest-edge branching. The verifier reconstructs the branches afresh and uses its different vertex recursion. Every conditional cover, m value, slope, K, epsilon, root activation and reconstructed cost is checked against PR59's independently verified messages and PR58's saved-T costs. Explicit combined residual and lifted full covers accompany all cases. All abstract states have cover upper bounds and exhaustive-search lower bounds; abstract saving vectors are not claimed to be realizable arithmetic exterior vectors. Root boundary membership is evaluated with the joint activation-dependent constraints; intersecting individually optimal boundary masks remains insufficient.

## WN4. Failed extensions and controls

The two-incidence exterior constraints {z,u},{z,v} give F_0=2,F_1=1,delta=-2. The effective core weight of z is -1, so a zero/one-only formula without the one-incidence hypothesis fails. If the core has no constraints, selecting z is still beneficial: normalized g=-1, while ordinary edge deletion would give 0. Negative-weight extensions must retain beneficial redundant or isolated selections. All these are auxiliary constraint examples, not asserted arithmetic hosts.

A singleton constraint {z} has banned optimum infinity, forced optimum 1. If {z,u} is present but u is additionally banned, the same infeasibility occurs. These controls explain the nonempty-alternative and no-extra-bans assumptions. Infinity is represented explicitly, never subtracted or counted as a large finite cost.

The saved source obstruction {5,10,17}, exchange I={7},J={5,10}, and the individually shared boundary masks 69/197 for 7/10 remain in the source evidence. Normalization does not make individually free center choices jointly free. Omitted-center credit |S| is counted once globally.

## WN5. Geometry, classification and open work

An inspected unchanged pinned geometry verifier is freshly replayed, with exact executable/version/commands/source and input SHAs, dated exit and raw/LF stdout/stderr manifests. It checks 4,082,925 quadruples, exactly61 AP edges, true maximum D3=9, full tau31 and original residual26. The existing coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb, W2821/full ledger5642 and saved T are unchanged. Only 5,050 unequal-index pair sums are checked; the full host is not asserted Sidon. The core is a mixed-constraint piece inside this existing101-point host, not a new arithmetic host.

All45 maximum-T baseline25..28/k3..6 variation, original294/42 geometry/9570-600 choices, oldR0/R+, every routed/isolate/nonpositive cost, known-optimum dependence, earlier failures, historical9/17, unreproduced9001/17000, conditional252/475 and conditional Lean algebra retain their scopes. Both assignments, universal300tau<=88n+53m, arbitrary-host/global mixed recovery, prescribed extension and sharp5/9 remain open. No template exhaustion follows.

Classification: general conditional normalization proof plus finite saved-T exact verification and separate AI implementations, supplied for distinct scientific/human/formal review. Existing coordinator proof/audit only; assigned worker execution is not asserted. No access retry, new worker/model/spending, own approval, merge or later phase. Next analyze whether the actual normalized states admit a useful size-independent inequality under explicit hypotheses; finite response tables alone cannot establish that.
