# Conditional positive-action systems and literal readiness obstructions

A cover-changing recipe may have a valid order even when some orders destroy credit. This note separates a useful conditional scheduling theorem from the task of finding a recipe on an arbitrary host. The finite audit checks every action in all42 larger-factor cubes, including the33 previously failed sufficient criteria.

## AR1 - positive guards and reachable prefixes

Let B be a finite action set. An action j not in X is enabled exactly when a Boolean guard g_j(X) is true, with X a subset of B minus {j}. A word of distinct actions is legal when each guard is true at its preceding prefix. Let F be the family of sets obtainable by legal words. Assume each g_j is upward closed on its entire action-absent cube: X subset Y and g_j(X) imply g_j(Y).

The empty set lies in F. Every nonempty member has a removable last action, so F is accessible. If A,C lie in F, take a legal word for C and append to a legal word for A each action of that word not already in A. At an appended action j, its original preceding prefix in C is a subset of the current set, and neither contains j. Upward closure therefore enables j. This constructs a legal word for A union C, proving union closure. The same argument works from any reachable starting set A, not just the empty set. These are properties of action prefixes, not of the recovered center sets.

## AR2 - completion requires separately established reachability

If B itself lies in F, fix a legal full word. The AR1 append construction extends any reachable A to B. If A is proper, the first remaining action of that word is enabled. Thus there is no proper terminal reachable set, and every policy that keeps choosing an enabled unused action terminates at B in at most |B| steps. No fairness assumption is needed because actions are used once.

It is essential to establish B in F separately. Even all guards being positive and all g_j(B minus {j}) being true do not suffice. For B={0,1}, take g_0(X)=[1 in X] and g_1(X)=[0 in X]. Both are upward and true at the largest context, but neither action is initially enabled. This is realized by the abstract integer score f(empty)=1,f({0})=f({1})=0,f(B)=1 using g_j(X)=[f(X+j)>=f(X)]. This abstract deadlock is not asserted to be a physical-host counterexample.

## AR3 - conditional literal cover lift

Under HL1's pinned original host/center assumptions, fix one actual source and one actual target local cover per residual component. Actions switch a component once. At X, reconstruct the residual cover D(X), recover a named center only when all THREE actual residual pairs are hit, and retain every off-domain center. Let f(X)=number recovered minus total local excess. Then D(X) union(T minus recovered) is a full cover with size tau(R)+|T|-f(X). Define the actual readiness guard g_j(X)=[f(X+j)>=f(X)]. Legal words are exactly score-nondecreasing one-pass cover schedules. If every such guard is upward on its whole cube and a full schedule is separately checked, AR1-AR2 apply. A negative guard-superset witness refutes this sufficient structural hypothesis, not existence of a different schedule or the weighted inequality.

## AR4 - complete bounded domain and obstruction witnesses

Retain the pinned42 raw mappings and all42 distinct source/target cubes from HL3. All local source/target covers, boundary projections and costs are exact pinned profiles. Reconstruct every actual state and its full cover, then every action guard on every action-absent context, including contexts not reached by a legal prefix. Test every one-bit context extension; these tests suffice for upward closure by chaining one-bit additions. No symmetry restriction or favorable-case filter is allowed.

For each failed upward test save [X,Y,enabled delta,disabled delta,reachable X,reachable Y,reachable X+j,reachable Y+j], with j recorded by the enclosing action. Full guard truth tables and pinned state/profile records reconstruct all four physical covers. Additionally display the first violation per failed action with all four full point-set covers and exact lost/gained pair/center masks for both transitions. Reachability labels come from exact nondecreasing-path subset DP. All violations remain recorded even if their contexts are unreachable. For qualifying cubes, AR1-AR2 give accessibility/union closure/completion after independent guard and full-path checks; no quadratic family-pair enumeration is claimed.

The producer rebuilds bitmask covers and uses forward DP. The independent checker rebuilds whole vertex sets and uses predecessor DP, independently regenerating every guard, one-bit test, violation, reachability label and displayed physical witness. Only pin/execution/evidence I/O is shared. The abstract deadlock control is separately verified by exhaustive legal prefixes.

Caps per implementation:14 changed components,1million states,20million directed guard truths,20million one-bit upward tests,1million DP states,1million optional family-pair tests and100000 optional permutations. A capped domain must be explicitly unresolved with remaining ranges. Exact source/proof/input pins, assertions, isolated argv/version/timestamps/exits and raw/LF evidence are retained. Optional pair/permutation domains need not be enumerated: the conditional proof and exact DP are distinct evidence.

Geometry, arbitrary-cover minima and profile completeness are inherited, not freshly searched. H101 has positive weighted slack2821 and does not settle low-slack compatibility. The actual disconnected H200 obstruction to universal one-global-payment saturation, original type8 nonmatroid control and PR79/PR101 corrections remain binding. Arbitrary-host compatible cost-accounted recovery reaching ceil((300tau(R)+300|T|-88n-53m)/300), both assignments, global/prescribed/connected-minimal recovery, universal closure and sharp5/9 stay open. Coordinator proof/independent AI implementation is distinct from assigned High/Medium execution, independent human review, formal certification and latest-push approval. No universal bound is claimed.
