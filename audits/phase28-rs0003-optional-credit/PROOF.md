# Optional credit can exceed the rank of zero-cost recoveries

Allowing a positive recovery cost can buy strictly more net credit than any zero-cost subset. This occurs in five of the 16 saved function types; four have the advantage even on the full nine-center set. Their best zero-only full-cover construction uses 32 vertices, while the existing optimum has 31. These are finite counterexamples to a zero-cost-only shortcut, not to the universal weighted inequality or the density conjecture.

## OC1: the optional-subset envelope

Let f be a nonnegative monotone integer function on subsets of N, with f(empty)=0. Put q(A)=|A|−f(A), Q(S)=max_{A subset S}q(A), and rZ(S)=max{|A|:A subset S,f(A)=0}.

Q is integer, normalized and monotone, with 0≤Q(S)≤|S|. The empty candidate proves the lower bound, nonnegative f proves the upper bound, and enlarging S only adds candidates. If i is outside S, any candidate A within S+i either avoids i or is B+i with B within S. In the latter case q(B+i)≤q(B)+1 by monotonicity of f. Hence Q(S)≤Q(S+i)≤Q(S)+1. Thus every increment is 0 or 1. The zero family is hereditary: if f(A)=0 then nonnegativity/monotonicity force f(B)=0 for B⊆A. Its subset rank rZ has the same normalized/monotone/unit-increment properties. Every zero-cost candidate contributes q(A)=|A|, so Q≥rZ.

Both Q(S)=|S| and rZ(S)=|S| hold exactly when f(S)=0. For Q, equality forces an attaining A with |S|=|A|−f(A)≤|A|≤|S|, hence A=S and f(S)=0. If Q(S)>rZ(S), EVERY Q-attainer has positive cost: a zero-cost attainer would already contribute that cardinality to rZ. Neither equality Q=rZ nor submodularity follows from the envelope bounds.

The producer performs a maximum-subset transform, retaining a smallest-integer-mask attainer on ties. After processing indices P, each entry maximizes over subsets obtained by deleting only processed indices; induction proves the update from S and S−i. After all indices this is the required maximum, with the stated deterministic tie convention. The checker enumerates every candidate subset directly. All attaining masks for each strict representative gap are retained with their actual costs and credits. Canonical minimum-mask attainers are label conventions; their images under a permutation remain valid attainers but need not remain canonical.

## OC2: when a normalized envelope is a matroid rank

For any normalized monotone integer R with increments in {0,1}, if R is submodular then I={A:R(A)=|A|} is a matroid and R is its rank. To see heredity, R(I)≤R(J)+|I−J| for J⊆I gives R(J)≥|J|, while the unit bound gives the reverse inequality. For augmentation, suppose I,J are independent with |I|<|J| and no i in J−I augments I. Every such marginal at I is zero. Submodularity gives diminishing returns, so adding all of J−I still adds zero, contradicting R(I∪J)≥R(J)>R(I). Finally a maximal independent I inside S has zero marginal for every remaining element; diminishing returns implies R(S)=R(I)=|I|. Thus R is the rank of I.

Conversely matroid rank is submodular. Extend a basis I of A∩B to a basis J of A, then extend J to a basis K of A∪B. No added element lies in A, since J is already maximal there and dependence persists in supersets. Thus K−J⊆B−A, and I∪(K−J) is an independent subset of B. Consequently rank(A∩B)+rank(A∪B)−rank(A)≤rank(B). Basis extension and equal basis sizes follow from augmentation in the finite matroid axioms.

Since Q and rZ have the same independent sets, namely the exact zero family, Q is submodular if and only if Q=rZ and that zero family is a matroid. One direction uses the preceding rank characterization and uniqueness of the rank of that family; the other uses matroid-rank submodularity. Likewise rZ is submodular exactly when the hereditary zero family is a matroid. The computations test submodularity explicitly, rather than assume the rank interpretation.

## OC3: full-host meaning and exact finite census

For the source independent center set T, every full edge meets T at most once. A cover omitting A⊆T has a residual part hitting all residual edges and every attachment pair activated by A. Conversely any cover of those active residual constraints, together with T−A, covers the host. Therefore

tau(H)=min_A (|T|−|A|+tau_active(A))=|T|+tau(R)−Q(T),

so Q(T)=k=|T|−(tau(H)−tau(R)). This is a cover-partition identity, not a new lower bound. Here |T|=9, tau(H)=31 and baselines 25–28 give k=3–6. A zero-only selection has best cover size 9+baseline−rZ(T).

Among the 16 representatives, Q=rZ identically for 11 types. Strict gaps occur in types 0,10,14,35,39, at respectively 8,148,192,184,192 masks: 724 of 8192 entries, all of size-one gap. Full-set strict gaps occur in 10,14,35,39; type 0 has only restricted-set gaps. Across all 45 labeled choices this gives 14 gap models, 1744 strict entries, and 10 full-set gap models. All 45 full values Q(T)=k are checked.

Q is submodular in 10 types (27 labeled models); rZ is submodular in 15 types (41 models). Thus Q is a matroid rank for those 10 types, while rZ is a matroid rank for 15. Type 5 has Q=rZ but a nonmatroid zero family, agreeing with the earlier exchange failures at choices 5–8. The five strict-gap types have matroid zero families yet non-submodular Q. These facts preserve rather than contradict the earlier failure of monotonicity and submodularity for RAW q.

Every entry has a canonical attaining subset. Each strict representative gap retains ALL Q/rZ attainers and their costs/credits; the first and full-set gaps additionally include explicit selected-center labels and saved residual/full-cover witnesses. Witness feasibility is freshly checked; exact minimum lower bounds, the maximum-T census and the older classification results remain inherited. The smallest witnesses are chosen in increasing (cardinality, integer mask) order. Separate maximum-subset and direct-enumeration implementations check all 8192 representative entries, all 314928 representative inclusion pairs in the independent scan, 73728 squares per function family, and all 45 transports/23040 entries. Independent all-ordered-subset-pair tests corroborate submodularity for both Q and rZ.

## OC4: controls, provenance and limits

Abstract controls include zero cost, modular cost, a rank-one cost producing a strict paid advantage, and a hereditary nonmatroid zero family with Q=rZ. They test bounds, canonical ties, strict gaps and the separate matroid criterion; they are not new arithmetic hosts. A nonzero constant is outside the normalized hypotheses and is explicitly rejected. The actual source raw q and every negative marginal remain unchanged.

Assertions, fresh pinned geometry, exact argv/interpreter versions, source/proof/input hashes, dated exits and raw/LF logs accompany recorded/default replays and the inspected exploratory replay. The ledger stays maximum T=9, full tau=31, original residual tau=26, W=2821 and 5642, with the original coordinate hash. Prior costs/credits/classifications/failed approaches remain preserved. Existing coordinator proof/audit and separate AI implementations are distinct from scientific/human review and formal certification, which remain pending. Both assignments, arbitrary-host simultaneous recovery, universal300tau≤88n+53m and sharp5/9 remain open.
