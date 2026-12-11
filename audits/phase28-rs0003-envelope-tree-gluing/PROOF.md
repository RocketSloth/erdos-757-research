# Exact envelope-certified tree gluing

The local matching envelopes can be joined to reproduce the entire saved residual cover problem. Shared points must have one consistent chosen/unchosen state, and their repeated local charges must be removed exactly once. This supplies an exact cover certificate, not extra recovery credit or a new density bound.

## TG1: consistent local covers and cost

Let a finite named point set V be the union of bags V_i. Assign each indexed constraint to exactly one bag containing it. Constraints may be repeated, singleton or empty; a bag with an empty active constraint has no feasible cover. Each point v has multiplicity d_v equal to the number of bags containing it. Shared points have d_v>1 and form each bag's boundary. Every point, including isolates, occurs in some bag. Fix one global activation assignment S; this determines every active bag constraint. A center appearing in several supports has the same global bit in all bags.

For each bag and exact boundary membership b, let p_i(S,b) be its minimum unit cover cardinality, INCLUDING all selected boundary points, with all other boundary points banned; infeasible is a distinct state, not an integer. Internal points are free unless separately specified. FB1/FB2 supplies p_i by correct forced/banned preprocessing followed by the exact high-degree matching envelope. Shrunk duplicate constraints keep their original maps. Degrees and high-point sets are recomputed in the actual distinct residual.

There is a bijection between global covers C of the active constraint family and families of local covers C_i with consistent shared-point states, by restriction C_i=C intersect V_i and union C=union_i C_i. Internal points appear once and shared points appear d_v times, so

    |C| = sum_i |C_i| - sum_{v shared} (d_v-1) b_v.

Consequently the exact global minimum is

    min over globally consistent boundary bits b of
        [sum_i p_i(S,b restricted to boundary_i)
         - sum_{v shared} (d_v-1)b_v],

omitting assignments with any infeasible local profile. The lower bound follows by restricting any global cover. For the upper bound, choose a local minimum for each finite profile; consistency ensures their union restricts to those same local covers. Thus the formula is exact. This consistency identity holds even with cycles; the tree recurrence below additionally requires acyclicity.

## TG2: finite forest message recurrence

Form the bipartite incidence graph with one node per bag and one node per shared point, joining a bag to each shared point it contains. Assume this graph is a forest. Root each component at a bag. Put c_v(b)=-(d_v-1)b. A bag-to-parent-point message minimizes p_i(S,b_i) plus all child point-to-bag messages, subject to its parent boundary bit. A point-to-parent-bag message is c_v(b) plus the sum of child bag-to-point messages at the SAME bit. An infeasible child makes that candidate infeasible. Sum finite root minima across components; an infeasible component makes the full state infeasible.

Proof is induction from leaves: removing a parent edge separates the forest into disjoint subtrees. Their only common choice is the fixed parent bit. Every bag profile and every correction c_v occurs once, so conditional minimization is precisely TG1. Backtracking gives local optimal covers with consistent shared states; their union attains the root value. A bag with no shared points is a one-node component; an unconstrained isolated point may sit in its own bag with local minimum zero. All sums and minima operate on integers only after feasibility checks. Negative correction messages are legitimate finite values. An empty active constraint remains infeasible; an empty family has minimum zero.

This is the elementary exact tree factorization of a finite minimum-sum problem, not a claim of novelty. Enumeration in a large bag may still be exponential; no polynomial-time, cyclic-tree, universal recovery or density claim follows. A cyclic incidence graph cannot be processed by dropping an edge and forgetting equality of the remaining copies. The explicit three-bag triangle control is rejected by the tree validator; TG1 can still be checked by full consistent enumeration there.

## TG3: activation and center cost are global

For the saved independent center set T, let S be the omitted centers (their attachment pairs are active), R=H-T and tau_S the exact residual-plus-active-pair cover minimum. The constructed full-host cover is a residual cover union (T minus S), of size |T|-|S|+tau_S. Relative to source base tau(R)=26, extra=tau_S-26 and credit=|S|-extra. Each omitted center contributes once globally, even if it occurs in several bag supports; one must not add separate center credits per bag. Feasible full-host witnesses are checked against every literal full edge. The known full minimum31 is preserved and separately geometry-certified, not inferred from an unproved recovery theorem.

## TG4: finite scope and audit completeness

The source is the pinned saved-T articulation certificate on the existing 101-point arithmetic host, T={5,7,10,14,17,20,22,25,29}. Reconstruct all full/residual/attachment point-edge maps and the 46 bags/37 shared points. Every potential constraint has a unique bag owner and the 83-node incidence graph has82 edges and is connected. There are exactly4338 local activation/boundary profiles,3802 feasible/536 infeasible,including4096 root profiles. Each is freshly envelope-certified with a separate raw-constraint cover check and independent graph matching calculation. No old profile cost is used as a new lower bound.

All512 global9-bit masks are rebuilt. Producer recursive tree messages and verifier independent leaf-factor elimination yield exact minima and full witnesses. They agree with the old saved costs,root incoming two-state messages and131072 root boundary values; shared charges and global center bits are explicitly checked. This is one saved T, not a fresh whole-host computation of the inherited45-T/23040 cost table. Auxiliary controls cover shared-charge subtraction,infeasible singleton/empty edge,disconnected forest/isolates,and cyclic rejection. Existing counterexamples,geometry,ledger and known-optimum qualifications remain binding.

Classification: self-contained finite unit-cover gluing proof supplied,finite saved-source evidence and separate AI implementations. Distinct mathematical/human review and formal certification are pending. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed arithmetic extension and sharp5/9 remain open.
