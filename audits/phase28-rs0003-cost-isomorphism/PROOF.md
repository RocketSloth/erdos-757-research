# Sixteen recovery-function types, eighteen colored host types

The 45 saved nine-center recovery functions fall into exactly 16 types when their center labels may be permuted. This is coarser than both the 17 ordered cost arrays and the 18 full colored-hypergraph classes. Two pairs of different host classes merge: representatives 4/28 and 34/44. The first requires an actual relabeling of the nine indices. This is a finite classification of existing data, not a recovery or density theorem for arbitrary hosts.

## CI1: equivalence and necessary invariants

For a function f on subsets of {0,...,m−1}, an index permutation p induces p(S)={p(i):i∈S}. It is a bijection on all 2^m subsets and preserves cardinality. Functions f and g are equivalent under p exactly when f(S)=g(p(S)) for every S. For a mask s, the target mask is the sum of 2^p(i) over its selected indices. The inverse permutation proves symmetry; composition proves transitivity. If credit is |S|−f(S), the same equality preserves credit.

Define the histogram h_f(k,c)=|{S:|S|=k,f(S)=c}|. Any function equivalence bijects each such level, so h_f=h_g is necessary. Similarly the center profile h_f,i(k,c) restricted to i∈S must equal h_g,p(i)(k,c). A differing histogram certifies inequivalence under every permutation. Equal histograms alone are not sufficient in general.

To construct positive witnesses, the producer assigns source indices in order, restricts targets by the necessary center profiles, uses distinct targets, and rejects a partial assignment if any subset of assigned indices has the wrong cost. Every rejection is a necessary obstruction, and any full solution is checked on all subsets. The separate checker uses a different construction: partition indices by their profiles, enumerate permutations inside matching target profile classes, combine those permutations, and check all entries. These are finite searches with at most m! bijections. No negative conclusion in this data requires a search: all inequivalent representative pairs have differing histograms.

## CI2: complete finite quotient

Use the pinned 45 literal T choices and 23,040 saved activation cases of the existing 101-point/61-edge host. Their exact minimum lower bounds and the maximum-T census are inherited. Both implementations rebuild every residual and attachment map and check saved cover feasibility, costs f=τ−baseline, and credits. Such feasibility checks are not new optimality proofs.

The 18 full colored-host representatives from the pinned FC certificate are 0,4,5,9,10,14,15,19,20,21,28,29,30,34,35,39,40,44. Their cardinality/cost histograms have exactly 16 classes. Among their 153 unordered pairs, 151 have an explicit first histogram cell with differing counts. The two remaining pairs have explicit complete equivalences:

- 4→28: p=[7,0,1,2,3,4,5,6,8], mapping source index i to p[i].
- 34→44: p=[0,1,2,3,4,5,6,7,8].

All 512 paired costs and credits are verified for each. The 4/28 ordered arrays differ before relabeling, so ordered equality is strictly finer than permutation equivalence in this catalog. Full colored-host classes 4/28 and 34/44 remain distinct; an abstract function permutation is not a hypergraph map.

Across all 45 models the quotient has five classes of size one, two of size two, and nine of size four. Every class has a literal representative and an explicit nine-index permutation/512-mask map to each member. All 990 unordered model pairs are classified: 56 equivalent and 934 inequivalent. This is complete because unequal histograms exclude equivalence and the displayed maps prove equivalence for every equal-histogram class here. We do not assume histogram completeness in other problems. Each class map retains source/target baselines and verifies all paired τ offsets separately; equivalence is defined for extra costs, not absolute τ. In this catalog equivalent functions also have equal baseline and k, as checked, not assumed in the search.

## CI3: controls and scientific limits

An auxiliary two-index weighted function has arrays [0,1,2,3] and [0,2,1,3] after swapping indices; identity comparison fails while p=[1,0] succeeds. Functions |S| and 2|S| have the same zero family but are inequivalent: positive costs matter. Two six-index functions taking value one exactly on the edge-pairs of C6 and of two disjoint triangles have equal cardinality/cost histograms, yet cannot be equivalent because the positive pair-support graphs have one versus two components. These are abstract set-function controls, not arithmetic-host or actual recovery-cost claims.

Fresh pinned geometry, assertions, exact argv/interpreter versions, source/proof/input hashes, dated exits and raw/LF logs accompany recorded/default replays. The initial inspected exploration and a dated replay are preserved. The geometry/numerical ledger stays T=9, full τ=31, original residual τ=26, W=2821 and 5642, with the original coordinate hash. Prior 18 full host classes, 17 ordered signatures, all cost/profile/transport qualifications and failures remain. Existing coordinator proof/audit and separate AI implementations are distinct from scientific/human review or formal certification, which remain pending. Both assignments and universal recovery/300τ≤88n+53m/sharp 5/9 stay open.
