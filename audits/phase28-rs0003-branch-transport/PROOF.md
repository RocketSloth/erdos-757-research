# Exact four-choice transport and branch substitution

The four previously known nonmatroid center choices are related by explicit symmetries of the saved constraint hypergraph. The 17-point root is fixed pointwise. This transports the literal branch formulas, all costs and the zero-cost obstruction without treating equal numerical tables as a structural proof. A separate conditional substitution statement explains exactly when branch changes preserve relative recovery costs.

## BT1: exact two-state substitution

Let a finite core meet exterior branches only at distinct boundary points v, with disjoint exterior point sets and every constraint assigned to the core or one branch. One global activation S determines all constraints consistently. Let m_v^0(S) be the branch minimum with v banned, and m_v^1(S) its forced-v minimum minus the charge1 for v. Assume both messages finite and unit point costs. For a core cover C,

    cost(C,S)=|C|+sum_v m_v^{1[v in C]}(S).

This follows by restriction/union of covers and counting each boundary point once; minimizing over C is exact. Suppose a core/center/constraint relabeling has already been established and replacement branch messages satisfy

    m'_v^b(S)=m_v^b(S)+c_v for BOTH b=0,1 and EVERY S,

where c_v is independent of b and S. Then every conditional core-cover cost shifts by C0=sum_v c_v, so tau'(S)=tau(S)+C0, including the baseline S=empty. Thus extra'(S)=tau'(S)-tau'(empty)=extra(S), and |S|-extra, all zero-extra clauses and exchange/triple witnesses are preserved. If the full grouped-center partition hypotheses also hold with the same center count, minimizing |T|-|S|+tau(S) gives the same C0 shift of the full minimum. This does not assert that an arbitrary branch replacement meets linearity, degree, arithmetic or prescribed-host hypotheses.

The common-offset statement itself only needs finite two-state messages and disjoint attachment; one-incidence is needed for the earlier SR1 zero/one specialization. In the supplied one-incidence/unit/no-extra-internal-force-or-ban setting, epsilon=m0-m1 remains0/1 and unchanged by common offsets. A degree-two branch can have epsilon2 while STILL satisfying common-offset substitution; we test that distinction explicitly. Infeasible messages are null, not integer infinities.

Unequal offsets for b=0 and b=1 can change the preferred boundary state. A common offset depending on S cancels from relative costs only if its total over all branches is constant in S; per-branch activation-independent constants are a sufficient condition. We do not claim they are necessary. Shared exterior points invalidate independent message addition. Concrete exact controls test these boundaries,including an infeasible singleton.

## BT2: explicit combinatorial maps on the saved host

Use the existing101 named points/61 literal AP-hyperedges. Put A=25,B=26,C=27,D=28. The connector points encode the six pairs of these four nodes:

    13=AB,14=CD,16=AC,17=BD,19=AD,20=BC.

The four permutations are identity, (A D)(B C), (A C)(B D), (A B)(C D). Map connector points by their pair labels. Each center/connector edge has one pendant point among41..52; map that point to the pendant on the mapped center/connector edge. Each such pendant has a completion triple with two degree-one endpoints; map the two endpoints in increasing order. Fix every other point. These rules define full101-point bijections;the complete edge lists and maps are retained and independently checked,not inferred from local pictures.

They form a Klein-four subgroup under composition (verified on every named point). No claim is made that this is the full automorphism group. Each map fixes the17-point root and its eight boundary points pointwise and preserves all61 hyperedges. Applied to saved T8={5,7,10,14,17,20,22,25,29},they give:

|target tid|permutation on25,26,27,28|target T|
|---|---|---|
|5|(25 28)(26 27)|5,7,10,13,16,20,22,28,29|
|6|(25 27)(26 28)|5,7,10,13,17,19,22,27,29|
|7|(25 26)(27 28)|5,7,10,14,16,19,22,26,29|
|8|identity|5,7,10,14,17,20,22,25,29|

These are exactly the four already identified nonmatroid T rows in the pinned45-choice source. That prior classification/circuit census is inherited,not newly established here. We supply the structural transport. The maps are combinatorial automorphisms of the saved AP-hypergraph;no affine coordinate symmetry or new arithmetic realization is asserted. The fixed point set/geometry gate remains the only arithmetic host under discussion.

## BT3: exact activation and formula transport

For every S subset T8,map S to pi(S). Full-edge preservation and pi(T8)=T' imply pi(H-T8)=H-T' and exact preservation of all active attachment pairs. The stored source/target full-edge indices, residual-edge indices,center incidence maps and all512 activation constraints are checked. The source root/branch partition maps to the target partition with the same named root boundary points. Therefore branch messages satisfy m'_{v}(pi(S))=m_v(S),the zero-offset instance of BT1,under x_t -> x_{pi(t)}. This transports all polynomial coefficients/minimal dependencies,not just the sorted numerical cost histogram.

Each target's conditional branch minima are also freshly solved by two separate methods before accepting formula transport. For every2048 (target,S) pair,root parameters,branch K,exact tau/extra/credit,residual and lifted full-host cover witnesses are verified against literal target constraints. All four baselines are26;the actual root activation bits5,10,22,29 are fixed. Under the explicitly checked sorted center orders,the bit permutation happens to be identity;the named maps,not this coincidence,justify equality.

The saved11 forbidden zero-extra sets map exactly to each target's named obstruction sets. Each target has72 zero-extra masks and11 maximal zero masks. The exchange I={7},J={5,10} remains,as do the mapped pairwise-free costly triples and singleton29 extra2. No matroid or global simultaneous-recovery rule follows. Fresh exact branch/root computations and the source cover bijection provide the lower bounds;equal inherited cost arrays alone are not used as a proof of isomorphism.

## BT4: evidence and retained scope

The producer constructs the four maps from center/connector/pendant/completion structure. The independent verifier checks every supplied bijection and edge/activation image,derives connector images directly from incidence neighborhoods,and verifies the entire composition table. Producer shortest-edge cover recurrence differs from verifier include/exclude point search;exact concrete controls are additionally checked by exhaustive named subsets. Both records retain source pins,assertions,exact argv,versions,SHAs,dated exits,raw+LF logs and a fresh pinned geometry replay.

This is four finite saved-host transports plus a conditional size-independent cover-message substitution identity. Prior8192 branch minima/4096 parameter states/128 realized pairs-3968 unrealized/192 signatures,4338 local profiles/512 glued masks/131072 root values,all45-T/23040 inherited costs,fulltau31/originalresidual26/trueT9/W2821/fullledger5642,coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,all signed/degree-two exceptions and failed approaches remain preserved. Both assignments,universal300tau<=88n+53m,global recovery,prescribed extension and sharp5/9 remain open. Conditional proof/finite source evidence/separate AI implementations supplied;distinct scientific/human review and formal certification pending.
