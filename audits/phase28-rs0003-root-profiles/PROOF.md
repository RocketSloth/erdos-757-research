# Joint root cost survives5148 choices, not all10170

The old roots30/31 are jointly free in every old residual. After adding
the retained leaf edge, their forced profile has four possible forms.
Only5148 choices have the canonical pure joint cost[0,0,0,1]. Another
4542 have one costly root and additive joint cost;480 have both roots
jointly free after the baseline minimum rises. The latter are precisely
the previously identified480 increases. A local coupling does not supply
an all-choice obstruction or an unrestricted recovery/density theorem.

Inputs: six pins in PR46's next-root-response-inputs.json at
9a12e60659cc4dd48b39436aa85d9c741cec9bad. Labels30,31,53,55 are those
of original100-point hosts. Fresh100 is used once in(53,55,100).
All finite computations and conditional proofs remain AI-audited, pending
distinct review; no human/formal validation, novelty or new geometry claim.

## P1: exact forced-profile update, including the baseline shift

Let R be a finite hypergraph with a finite minimum cover, u,v distinct old
vertices, w fresh, and R+=R plus edge{u,v,w}. For an old-vertex subset A,
let e(A)=tau_R(A)-tau(R), where tau_R(A) forces every point of A into the
cover. Let delta=tau(R+)-tau(R)=min(1,e(u),e(v)). Then

    e_plus(A)=min(1+e(A),e(A union {u}),e(A union {v}))-delta.

Every cover of R+ containing A covers the added edge using w, u or v.
The best sizes in these three alternatives are respectively1+tau_R(A),
tau_R(A union {u}) and tau_R(A union {v}). Conversely each alternative
gives a cover. Subtract tau(R)+delta to obtain the formula. A may contain
u or v, but cannot contain fresh w in this stated version. Empty A must
give0. Dropping delta fails that control whenever the old minimum rises.
No degree, connectivity or geometry assumption is needed for P1.

## P2: private-leaf replacement and a conditional two-bit reduction

Suppose u is private to an old edge containing root r. If r belongs to A
and u does not, then e(A union {u})=e(A)+1. Forcing u adds a point covering
only an edge already covered by r. Removing u from any such forced cover
proves the lower bound; adding u to an optimum subject to A proves upper.

Now take distinct roots r,s and private leaves u,v, on distinct completion
edges containing r,s respectively. Put a=e(u),b=e(v), each in{0,1}.
Assume explicitly

    e({r,s})=0,
    e({r,v})=b, and e({s,u})=a.

These conditional hypotheses mean both roots are jointly free, and an
opposite root is still free when a leaf is forced. They are independently
checked for all finite choices here; they are not assumed for arbitrary
hosts. P1 and private-leaf replacement then give the root profile

    (e_plus(empty),e_plus(r),e_plus(s),e_plus({r,s}))
      = (0,b-delta,a-delta,1-delta), delta=a*b.

For example, when both roots are forced, both leaf alternatives and the
fresh-point alternative have old excess1. For one root, its own private
leaf costs1 and the opposite leaf has excess a or b by hypothesis. These
observations prove the formula. The pure joint defect is1 exactly when
a=b=0; otherwise it is0. When a=b=1, the new minimum's rise pays the
joint root constraint. This is a conditional local theorem, not an
unrestricted pool existence or credit theorem.

## P3: complete finite profiles and preserved failure controls

The full10170 maximum nine-set domain is inherited from pinned PR46's
complete local products. Every host/selection/order/injection and literal
old/new component decomposition is rechecked, including root survival,
private leaf edges, degree-at-most2 residuals and retained added edge.
No set is removed by symmetry or by geometric status.

All old root profiles are[0,0,0,0]. The new profiles, in the order
empty,30,31,both, are

| leaf marginals a,b | new root profile | choices |
|---|---|---:|
|0,0|0,0,0,1|5148|
|0,1|0,1,0,1|3582|
|1,0|0,0,1,1|960|
|1,1|0,0,0,0|480|

The first row has genuine joint nonadditivity. The middle rows have an
individual obstruction and additive joint cost. The last row has no root
obstruction after the baseline shift. All four types have inherited
realized witnesses. Source42 graph-only hosts contribute400 first-row
and200 second-row choices; no new arithmetic trials are claimed.

The producer solves every local forced-cover problem by hyperedge branching
and supplies explicit covers. Independent complete dual matching tables
check actual old/new forced minima without using the update formula as a
substitute. Every old four-port subset and new root subset is checked.
P2's hypotheses hold throughout. The full16-entry old profile additionally
has exactly four finite types; a uniform structural explanation of that
entire table is reserved for the next bounded task.

Applying canonical joint increment1 to every old profile fails5022 choices.
Omitting delta fails1920 root-profile entries (480 times4), including the
empty constraint. These are preserved exact countercontrols, not failed
arithmetic hosts or universal recovery counterexamples.

A separate graph-only control shows P2's hypotheses do not force the
entire finite old four-port table. Take disjoint two-edge paths
{0,1,2},{2,3,4} and{5,6,7},{7,8,9}, with roots2,7 and private leaves0,5.
The old minimum is2;both roots are jointly free and each opposite root
remains free with a leaf. Both leaf marginals are1,but forcing both leaves
costs2 rather than the finite family's1. Adding fresh10/edge{0,5,10}
raises the minimum to3 and P2 still gives a free root pair. Independent
enumeration of all1024 old/2048 new vertex subsets verifies this control.
It is disconnected and graph-only,with no arithmetic or advertised-host
counterexample claim. The full finite table needs additional structure.

## P4: costs, scope and what remains open

All703 old/new labeled components and all245820 new occurrences retain
isolates and nonpositive costs. Exact forced full-cover lift and true-t9
ledger5642=2W are rechecked, with tauH31 and W2821 inherited from the pinned
full-host proof. Known-optimal-cover dependence remains conditional.
The9690 unchanged/480 raised minima, source294 realized hosts/9570 choices
versus42 graph-only/600 choices, and all older failures stay distinct.
Neither root nonadditivity nor a free root pair proves arbitrary pool
existence. Both assignments, global recovery, universal300tau<=88n+53m
and5/9 remain open. Worker/access/cost/review/merge boundaries are unchanged.
