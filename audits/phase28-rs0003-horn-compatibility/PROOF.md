# Conditional joint Horn compatibility and minimum binary-profile cost

Individual center normal forms can be combined into one compatible cover tuple. This note proves an exact least-closure procedure for a fixed binary profile frame,then independently compares it with every physical state and every named-center subset in the42 saved frames. It does not prove arbitrary hosts have such frames.

## HC1 - exact unary Horn translation

Use NF1's Boolean center functions,with x_j indicating the target rather than source cover at component j. The following constraints are equivalent to a center being recovered:

- zero:false (an empty clause);one:no constraint;gain x_S:force every action in S.
- one-loss 1-x:forbid x. With repair term x_S containing x:require x->p for every p in S minus{x}.
- two-loss equality:require x->y and y->x. Two-loss base without extra:forbid x and y.
- two-loss base with extra S meeting only loss x:require y->x and x->p for p in S minus{x}. If S contains both losses:require x<->y and x->p for p in S minus{x,y}.
- three-loss equality:require the directed cycle x->y->z->x.

These follow directly from NF1's truth predicates. In the single-anchor two-loss case,the satisfying alternatives are x=y=0,or x=1 and every other variable of S true;the implications express exactly those alternatives. With both loss variables in S,the losses must agree and their true state requires the remaining S variables. Unit/implication constraints are preserved by nonempty intersections of satisfying action sets. This concerns center truth models,not union-closed reachable prefixes or matroids on selected centers.

## HC2 - least model and exact nonnegative fixed-frame cost

For a selected named-center set S,conjoin all its constraints. Start from the union of forced actions and repeatedly add every consequent of an implication whose antecedent is present. Finite closure C is unique. Every satisfying model contains all forced actions and,inductively,every added action. An empty clause or forbidden action in C therefore proves unsatisfiable. Otherwise C itself satisfies all units and implications,so it is the least satisfying action model and the intersection of all satisfying models.

Let a fixed binary component frame have excess cost c(X)=c0+sum_j d_j[j in X],with every d_j>=0. Every feasible X contains C,so c(X)>=c(C). Thus c(C) is the exact minimum excess in THIS binary frame for simultaneous recovery of S. No statement about arbitrary covers or other component profiles follows. Negative deltas invalidate this inference:with one unconstrained action of delta-1,the least model is empty,cost0,but the optimum uses the action,cost-1. Retain that abstract countercontrol;it is not a physical-host counterexample.

## HC3 - actual covers and maximum credit identity

Use the original HL1 host/center assumptions and literal source/target component covers. If a feasible X recovers S,then D(X) union(T minus S) is a full primal cover of size tau(R)+|T|-|S|+c(X). All additional recovered centers may also be omitted,producing the possibly smaller all-recovered cover with score F(X). Off-domain centers stay retained. Selected-center and actual-all-recovered covers must be recorded separately.

Let c_min(S) be the minimum binary-frame excess for S,or infinity if infeasible. Then
max_S(|S|-c_min(S))=max_X(number of actually recovered named centers at X-c(X)).
For any feasible S its minimum-cost witness recovers at least S,so its selected credit is at most the state maximum. Conversely choose S to be all centers recovered at a maximizing state;its minimum cost is no larger than that state's cost. These two inequalities prove equality. This is an exact representation of fixed-frame credit,not an arbitrary-host weighted bound.

## HC4 - complete physical and independent domains

Process every10752 named-center subset in all42 frames,including constant-zero centers and conflicting pure-loss/gain requirements. Freshly reconstruct100352 physical states,all three residual pairs and actual full covers. Verify source/target deltas are nonnegative. Retain each center's compiled constraints with provenance;each selected case retains forced/forbidden/edge lists,least closure and derivation trace,unsatisfiability witness or exact cost and literal selected/all-recovered primal covers. Save every maximizing named subset and every maximizing state,with target comparison. Recheck existing full paths/counts.

The producer compiles NF forms and uses repeated implication saturation. The independent checker derives strongest valid unary constraints from literal truth models,verifies all compiled constraints on the entire center domain,and exhausts all25690112 physical state/subset comparisons. It obtains feasibility,all-model intersection and exact minimum cost without relying on closure optimality. A separate queue/traversal checks derivation traces. All173 accepted0..4 control forms/complete assignments verify the generic translations,including absent physical equality forms and negative-cost exception. Only evidence pin/execution I/O is shared.

Caps per implementation:14 changed components,1million physical states,20000 selected-center cases,40million independent state/subset comparisons,1million control forms,2million control assignments,1million optional family pairs and100000 optional permutations. A cap must preserve exact remaining/unresolved ranges. Keep assertions,source/proof/input pins,isolated argv/version/timestamps/exits/raw-LF evidence and failure preimages. NF coefficient/classification completeness,geometry/profile minima and original host facts are inherited,not rerun.

Positive H101 slack2821 does not test hard low-slack hosts. Actual disconnected H200 one-global-payment obstruction,type8 nonmatroid control,PR79/PR101 corrections and all earlier failures remain binding. Compatible frames/pools reaching the original weighted threshold under original host/center and any connected-minimal hypotheses remain OPEN. Both assignments/global/prescribed/connected-minimal recovery/universal closure/sharp5/9 stay open. Coordinator proof/computation and separate AI implementation are distinct from assigned High/Medium execution,independent human review,formal certification and latest-push approval. No universal bound is asserted.
