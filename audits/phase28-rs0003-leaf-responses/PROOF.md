# A retained edge changes480 of10170 maximum-selection residual minima

The leaf coupling survives every maximum selection, but its effect is
selection dependent. It raises the residual minimum by1 for480 choices
and by0 for9690 choices. Canonical26/4 is correct for the supplied choices;
it is not the spectrum of all choices. This finite result and the general
single-edge response identity below do not supply unrestricted recovery,
a new density bound, independent human review or formal certification.

Inputs are the six pins in PR45's next-all-maximum-response-inputs.json
at5d3c21ddfa92b45b16ca16ba355b4df2b95fca88. Every host starts from literal
case.original_edges and adds(53,55,100). All prior failures remain.

## F1: exact fresh-edge response for arbitrary finite hypergraphs

Let R be a finite hypergraph, u,v distinct existing vertices, and w fresh.
Write e_R(A)=min{|C|: C covers R and A is contained in C}-tau(R).
Then, with the old vertices retained,

    tau(R + {u,v,w})-tau(R)=min(1,e_R({u}),e_R({v})).

For an upper bound choose an old minimum cover plus w, or an old optimum
subject to u, or one subject to v. Conversely every new cover either
contains w (its other vertices cover R), or contains u or v and covers R.
This proves equality without a degree, connectivity or arithmetic assumption.
The increment is0 or1. It is1 exactly when neither endpoint belongs to any
old minimum cover. This is an individually forced-cost criterion, distinct
from the canonical component's joint-root30/31 excess in PR45.

## F2: private-point matching sensitivity

For a linear 3-uniform degree-at-most2 residual, form its edge-intersection
graph J: vertices are hyperedges, and a shared point gives an edge of J.
Then tau(R)=m(R)-nu(J), including isolated hypergraph points at zero cost.
A maximum matching selects shared points to cover disjoint pairs of edges;
one arbitrary point per unmatched hyperedge gives a cover of size m-nu.
Conversely assign every hyperedge to one selected cover point. A point
receiving two edges produces a matching pair, since each edge is assigned
once and a point has degree at most2. If q pairs occur, the cover has at
least m-q points and q<=nu. This proves the reverse bound.

If u is private to hyperedge a, forcing u gives

    e_R({u})=nu(J)-nu(J-a) in {0,1}.

Indeed delete a after choosing u and apply the same identity to the
remaining hypergraph. Thus u is free exactly when some maximum matching
leaves a uncovered. In this finite domain both53/55 remain private for
every selection; this is checked, not extrapolated from canonical choices.
Adding the fresh edge adds a dual vertex adjacent to the two old completion
edges. Actual full new minima are independently computed; the response
formula alone is not used as a substitute for that computation.

## F3: complete unchanged maximum domain and fresh residuals

The added edge has no degree-three point. Endpoints53/55 change degree1
to2, and new100 has degree1. D3 and its conflict graph are unchanged.
For every336 host, the two connected conflict components are rebuilt.
Producer include/exclude recursion and independent complete local power
sets verify every local maximum list and their full Cartesian product.
There are exactly10170 maximum nine-sets, with no symmetry cut. Every one
retains the added edge and gives nR92,mR34,maximum degree2.

All old and new residual components, including isolates, have literal
catalog entries and exact minima. Producer hyperedge branching and a
separate full dual-subset matching DP agree on actual minima. Neither
implementation imports a prior mathematical helper. Old reference values
and new canonical26/4 choices are rechecked. Component-cover powersets are
not claimed executed; the new largest component has31 vertices/15 edges.

Forced endpoint profiles (e53,e55) occur(0,0):5148,(0,1):3582,
(1,0):960,(1,1):480. Hence unchanged9690,raised480. The transition counts
are25->25:3264,25->26:384,26->26:4776,26->27:96,27->27:1458,
28->28:192. New tauR counts are25:3264,26:5160,27:1554,28:192;
k=tauR-22 ranges3..6. Each host's set of attainable minima remains the
same as before, even though480 particular choices change. Set equality
does not imply choicewise equality. All336 hosts still have varying minima.

## F4: full costs, geometry and limits

PR45's explicit full31-cover and its lower-bound proof remain pinned.
Every new residual's exact gamma=2(88nR+53mR-300tauR),
L=600tauR-123nR-159mR and k satisfy

    gamma - 106*9 + 600*k = 5642 = 2*2821.

The fixed full-cover lift chooses D=T minus that31-cover and the least
cover endpoint on each spoke. Exact forced residual costs, including
every isolate and nonpositive component, give |D|-extra=k. No designated
long rank-three/four charge is used; full actual costs replace estimates.
This certificate uses the known optimum; it is not a noncircular pool
existence theorem. Old/new gamma differ by282-600*increment, and L by
-282+600*increment. Keeping old gamma when k rises would be wrong.

Geometry belongs to hosts, not choices of T. Inherit294 realized hosts
with9570 selections, versus42 graph-only hosts with600 selections.
No new coordinate trials or10170 independent realizations are claimed.
PR45's294 positive fixed-source midpoint extensions and588 reflected
bad-four exclusions stay separate, as does PR44's absorbed-edge failure.
No fixed-chart exclusion forbids arbitrary reconstruction. Both assignments,
unrestricted recovery, universal300tau<=88n+53m and5/9 remain open.
