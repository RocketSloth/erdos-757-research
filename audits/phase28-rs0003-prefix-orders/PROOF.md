# Exact target-prefix scores and component-order certificates

A neutral escape depends on the order of its physical cover changes. This audit lists every order for nine nearest improving endpoints, including the orders that first lose credit. It gives an exact conditional chain-count criterion, not an existence theorem for arbitrary hosts.

## PC1 - signed physical prefix accounting

Use a finite hypergraph H and degree-three centers T with every edge meeting T at most once, residual components R_j, named subset A, and literal cover profiles with exact excess c_jp over tau(R_j). Let p0 be a source tuple and q a fixed target tuple, differing on B={b0,...,b(r-1)}. For X subset B use target profiles exactly on X. For each of the THREE actual pairs P_ti define h0_ti=sum_j 1[D_j,p0_j intersects P_ti] and signed change d_jti=1[D_j,q_j intersects P_ti]-1[D_j,p0_j intersects P_ti].
Then h_ti(X)=h0_ti+sum_{j in X} d_jti, and c(X)=sum_j c_j,p0_j+sum_{j in X}(c_j,q_j-c_j,p0_j).
These are literal component contributions; an old hit can be lost. The fully recovered centers are S(X)={t in A:all three h_ti(X)>0}, so
F(X)=|S(X)|-c(X).
The residual cover and retained centers T minus S(X) form a full cover of size tau(R)+|T|-F(X). For adding j, Delta F=number of newly recovered centers minus number of lost recovered centers minus the signed cost change. Endpoint support unions or a pairwise-center graph cannot replace the three-pair test.

## PC2 - exact Boolean-chain criterion and independent count

An order of the r differing components changes each one exactly once and corresponds bijectively to a maximal chain from empty to B in the Boolean lattice. It is stepwise nondecreasing iff every chain edge has F(X union{j})>=F(X). It stays above the starting score b iff every visited vertex has F(X)>=b. These conditions are defined separately.

For either edge predicate e(Y,X), set D(empty)=1 and
D(X)=sum_{j in X} D(X minus{j}) 1[e(X minus{j},X)].
For stepwise monotonicity use e(Y,X)=[F(X)>=F(Y)]. For the starting-threshold criterion use e(Y,X)=[F(X)>=b]. Induct on |X|: every valid order reaching X has a unique last j and valid predecessor, and every counted predecessor extends once. Thus D(B) counts exactly the valid one-pass orders. It is positive iff such an order exists. This criterion assumes explicit scores, not a matroid, Hall condition, compact arbitrary-host tables or universal order existence.

For a nearest strictly improving target of Hamming radius r, every proper prefix subset differs in fewer than r components, hence cannot have F>b by the previously verified minimal-radius property. A threshold-respecting maximal chain therefore has all proper scores exactly b and final score>b, so it is stepwise nondecreasing. Conversely a nondecreasing chain remains above b. Counts coincide under this hypothesis; arbitrary non-nearest endpoints need not satisfy it.

## PC3 - complete finite domain and physical evidence

Use precisely the nine nearest target endpoints pinned by NL: two supports of size5 and seven of size4. Exhaust every 2^r subset state, every r*2^(r-1) directed cube edge and every r! permutation. Totals are176 states,384 cube edges,408 orders and1872 permutation-prefix checks. Retain all source/target component covers, actual endpoint pairs, signed gained/lost hits and costs, every literal residual/full cover and all selected centers. For each order retain its full prefix sequence and the first declining/threshold-violating prefix if any. A representative valid order, if one exists, identifies actual free preparation, paid recovery and final completion; it does not silently discard other invalid orders.

The producer evaluates signed component-pair contributions and exhausts permutations. The independent checker forms whole literal vertex covers, recomputes every pair/cost/edge and uses subset dynamic programming/backtracking to count and enumerate valid orders. Shared code supplies only immutable pins, isolated subprocess execution and evidence I/O.

## PC4 - scope and limits

Resource bounds:10000 states,10000 orders and100000 prefix checks; assertions enabled. Preserve precise boundaries if capped. This domain is fully specified before computation. Minima/profile completeness, original geometry and the earlier minimal-radius theorem inherit pinned PS/NL/EX audits; none are freshly rerun. These named-domain cover witnesses retain every off-domain center and do not determine a new arbitrary-cover minimum or low-slack theorem.

All prior CE shortfalls, EX traps, NL paths and PR79/PR101 corrections remain. Both PhaseXXVIII assignments, arbitrary-host weighted/global/prescribed/connected-minimal closure and sharp5/9 are open. Coordinator proof/computation/independent AI implementation is distinct from assigned High/Medium desktop execution, mathematical human review, formal certification and latest-push approval. No universal prefix-order or neutral-connectivity existence is asserted.
