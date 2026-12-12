# Symbolic one-incidence messages and the saved-root zero-cost criterion

The saved host's exterior branches have particularly simple messages. They turn the 17-point root into a unit-cover problem after selecting some zero-cost boundary points. This gives an exact explanation of all72 zero-extra center sets in this one host, including its known failures of pairwise and exchange rules. It is not a universal recovery or density theorem.

## SR1: conditional one-incidence normalization

Use a finite unit-cover core V0 and exterior branches V_v meeting it only in distinct boundary points v. Exterior point sets are disjoint; every constraint belongs to the core or one branch. One global activation assignment determines every active constraint consistently. Assume no extra forced/banned internal points, at most one active branch constraint containing v, and finite conditional minima in both boundary states. Let F0 be the branch minimum with v banned and F1 the minimum with v forced, INCLUDING v. Put m0=F0,m1=F1-1,epsilon=m0-m1.

Adding v to a banned optimum proves F1<=F0+1. From any forced optimum, remove v. If its sole incident constraint is then uncovered, add one other point of that constraint; such an available point exists because F0 is finite. This produces a banned cover of size at most F1, so F0<=F1. Hence epsilon=1+F0-F1 is0 or1. If v has no incident constraint, F1=F0+1 and epsilon=0. A forced singleton may make F0 infeasible; then this finite identity does not apply. Two incident constraints can yield epsilon=2,as the explicit two-pair control shows. Keep the earlier signed/negative-weight normalization distinct.

For a core cover C, exact independent branch gluing gives cost |C|+sum_v m_{1[v in C]}. With K=sum m0,this equals K+sum_{u in C}w_u,where boundary weight w_v=1-epsilon_v and internal weight1. Let Z={v:epsilon_v=1}. Adding all Z never raises cost and can only hit constraints. Thus the exact global minimum is

    K + rho(a,Z),
    rho(a,Z)=tau({e in E_root(a):e intersect Z is empty}).

Here tau is an ordinary unit-cover minimum on positive-weight points; every remaining edge avoids Z. The forward and reverse maps choose Z freely,cover the remaining constraints,and attach optimum conditional branch covers. Costs of selected boundary points are excluded from m1 and paid in the core exactly once. Center omission credit is a separate GLOBAL calculation,not a private-point weight or a per-branch reward. This specializes the earlier conditional zero/one core normalization;no novelty claim is made.

## SR2: literal saved-branch formulas

Let x_t be the global omitted-center bit for t in T={5,7,10,14,17,20,22,25,29}. The saved root has boundary2,4,6,11,12,23,37,98 and root activation support5,10,22,29. Its seven residual triples and active attachment pairs are literal pinned source constraints. Rebuilding the exterior partition after removing the root gives eight disjoint branch exteriors,each with exactly one potential constraint through its boundary point. Their exact messages are:

|v|m0|m1|epsilon|
|---|---|---|---|
|2|9+x17*x20|8+x17+x20|(1-x17)*(1-x20)|
|4|2+x7*x10+x29-x7*x10*x29|2+x7*x10|x29*(1-x7*x10)|
|6|4+x7|4|x7|
|11|1|1|0|
|12|4+x14|4|x14|
|23|1|1|0|
|37|1|0|1|
|98|x29|0|x29|

Thus K=22+x17*x20+x14+x7+x7*x10+2*x29-x7*x10*x29. Each formula is an exact identity on all512 global Boolean masks for these literal finite branches. Complete exact conditional cover witnesses and separate raw-constraint minima establish the tables;unique multilinear Boolean interpolation gives the displayed polynomials. Minimal dependency supports are the union of variables in the nonzero monomials,and direct bit-flip witnesses certify each indispensable variable. Structural activation supports may be larger than functional dependency supports. These are fixed-template formulas,not claims about arbitrary branches.

## SR3: complete root parameter table and actual zero-extra clause

Independently enumerate all16 root activations and all256 boundary zero-point subsets Z,including combinations not realized by this host. For each,delete constraints hit by Z,retain original maps,and certify rho with the exact high-point matching envelope. For completeness,if Q is the residual degree>=3 point set,m its number of distinct nonempty constraints,J their intersection graph,then

    tau=min_{F subset Q} [|F|+m-|B(F)|-nu(J-B(F))].

Each candidate covers matched untouched constraint pairs by intersection points and remaining constraints individually. Conversely split a minimum cover into selected Q points F and selected degree<=2 points;assign untouched constraints to the latter. Two-constraint groups form a matching,proving the reverse inequality. Residual degrees are recomputed;the whole residual need not have degree<=2. Enumeration can be exponential. A separate weighted include/exclude search on original root constraints checks rho without assuming selection of every Z point.

For the actual512 center masks,extra=K+rho-26 and credit=|S|-extra. The exact zero-extra condition is that S contain NONE of these11 minimal forbidden sets:

    {29}; {5,7},{7,10},{10,14},{17,20};
    {5,10,q},{5,14,q},{7,14,q} for q=17 or20.

All11 sets have positive extra,all their proper subsets have zero extra,and every positive-extra source mask contains one. Monotonicity follows because activating additional omitted centers only adds attachment constraints. This proves the clause over every subset of the specified9-center set. It has exactly72 satisfying masks. Bits22 and25 are absent from the ZERO-EXTRA predicate;this does not assert independence of every positive cost from those bits. The baseline offset26 and K are retained;zero private-point weight is not zero center cost.

The old exchange witness I={7},J={5,10} remains:both are zero-extra and |I|<|J|,but I union{5} and I union{10} cost extra1. The triple{5,10,17} has zero-extra singles/pairs but extra1 jointly. The singleton{29} itself has extra2. Thus neither a matroid rule nor pairwise compatibility closes simultaneous recovery. Auxiliary degree-two and infeasible-singleton controls delimit SR1;they are not arithmetic-source counterexamples.

## SR4: audit classification and retained boundaries

The finite audit rebuilds branch/edge/activation maps from immutable source before computing8192 conditional branch minima,4096 root parameter cases and512 full-host witnesses. Producer shortest-edge covers/vertex matching/Mobius transform differ from verifier original-constraint weighted include/exclude/graph-edge matching/direct inclusion-exclusion interpolation. Exact source pins,commands,versions,SHAs,dated exits,raw+LF logs and fresh geometry remain attached. Actual versus unrealized parameter states are distinct. Prior4338 local profiles/536 infeasible/512 glued masks/131072 root values,all45-T/23040 inherited costs,31/26/T9/W2821/fullledger5642,all negative-weight exceptions and failed approaches remain unchanged.

Classification: conditional finite unit-cover proof and exact literal-template identities supplied,finite source/parameter evidence,separate AI implementations. Distinct scientific/human review and formal certification are pending. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed arithmetic extension and sharp5/9 remain open. No new universal bound or solved-conjecture claim.
