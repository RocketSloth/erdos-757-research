# Forced and banned cover envelopes

For a finite family of constraints, mandatory choices can be removed after paying for them, and forbidden choices can be erased from every unsatisfied constraint. An erased constraint with no points means failure, not success. This reduction makes the previous exact matching envelope apply to every feasible boundary profile, including profiles with singleton constraints and duplicated shrunk constraints.

## FB1: exact preprocessing

Let V be a finite named point set, H a finite indexed list of subsets of V, and R,A subsets of V. A feasible cover C satisfies R subset C subset V, C intersect A empty, and C meets every indexed constraint. Unit cost is |C|. Empty families, isolated points, twin points, repeated constraints and empty constraints are allowed. Let tau(H;R,A) be the minimum unit cost, or infeasible if no such C exists. In computations infeasible is null, never a numerical infinity.

If R intersects A, the state is infeasible. Otherwise delete constraints hit by R. For each remaining constraint e, form e minus A. If one is empty, the state is infeasible: no allowed choice can hit its original e. Conversely, if all are nonempty, put W=V minus (R union A) and let K be their exact distinct sets. Each surviving e avoided R, so its shrink is a subset of W. Choosing all W shows feasibility. Retain a map from every original indexed constraint to either its canonical shrunk constraint or the hit-by-R marker; canonical duplicates do not create extra obligations.

The maps C -> C minus R and D -> R union D are inverse between feasible covers C of H with these restrictions and covers D of K on W. Indeed deleted constraints are hit by R; each remaining constraint meets an allowed C exactly when its shrink meets C minus R. The sets R and D are disjoint. Thus for feasible states

    tau(H;R,A) = |R| + tau(K).

Forced isolated points still cost one; banned or free isolated points require no choice. The identity also covers K empty, whose minimum is zero, distinct from K containing the empty constraint, which is infeasible. Shrinking can create singleton constraints or duplicates; both must be treated before recomputing degrees.

## FB2: exact higher-degree matching envelope

For the nonempty constraints of K let m=|K|, J be the full intersection graph on these m distinct indexed constraints, Q the points of degree at least three in K, and B(F) the constraints hit by F. Then

    tau(H;R,A) = |R| + min over F subset Q of
                 (|F| + m - |B(F)| - nu(J-B(F))).

Here nu is maximum matching size. For completeness, every candidate has a cover of size at most its displayed expression: select F, select an intersection point for each matched pair of untouched constraints, and one point for each unmatched untouched constraint. Conversely take a minimum cover D of K and F=D intersect Q. Assign every constraint untouched by F to one selected point of D minus F. Such a point has degree at most two in K, so groups have size at most two. The groups of size two form a matching in J-B(F). If u untouched constraints are assigned among s used selected points, their two-groups number u-s, so nu >= u-s and the candidate is at most |F|+s <= |D|. Combining the two inequalities proves equality. At a minimizing candidate, its constructed cover must attain the expression, or it would contradict minimality. No assumption that the entire residual has degree at most two is used. Q is recomputed after deletion, shrinking and exact deduplication. The enumeration is potentially exponential in |Q|; no polynomial algorithm is claimed.

## FB3: saved root and finite completeness

The source is the immutable articulation certificate pinned by next-forced-banned-envelope-inputs.json. Its root has 17 named points, eight boundary points and four global center activation bits. For each of 16 activations, use all seven literal residual triples plus the literal attachment pairs whose center is activated. For each of 256 boundary masks, selected boundary points are R, every other boundary point is A, and internal points are free. Costs include R. Source covers must meet every active constraint and have exactly this boundary intersection. These are local conditional profiles in the existing 101-point source host, not new standalone arithmetic hosts or extra center-recovery credits.

The adversarial domain has every labeled simple 2/3-constraint family on n=0,1,2,3,4 points and every ternary forced/banned/free assignment. There are sum_n 2^(binom(n,2)+binom(n,3)) = 1044 families and sum_n 2^(binom(n,2)+binom(n,3))*3^n = 83398 cases. Producer uses family/ternary integers and exhaustive named cover masks; verifier uses recursive edge inclusion/exclusion and recursive three-state assignments plus a separate include/exclude cover solver. Named isolates remain in the original case even when its residual edge family is reused exactly. The family reuse is equality, not graph isomorphism. Explicit controls add overlap, an original empty constraint, a banned singleton, an empty family with a forced isolate, duplicated shrinks, and the high-degree common-point example.

Separate implementations check all maps, feasible witnesses, maximum matching lower-bound calculations, every F candidate, exact costs and source saved values/covers. These are AI implementations, not independent human review or formal certification. The general finite unit-cover proof is supplied for distinct scientific review; finite source agreement does not prove global recovery, the universal weighted inequality, prescribed arithmetic extension or the 5/9 target. Prior unbanned source counts, gap repairs, global costs, arithmetic geometry, numerical ledgers and failed approaches remain unchanged and separately scoped.
