# Factorization explains paid-credit coalitions and their disappearing gaps

All paid-credit advantages in the existing 16 types come from five of the 17 coupled-factor occurrences. Four types have an upward-closed gap family, described by their minimal coalitions. Type 0 is different: its gap disappears when another available center is added. Complete factor tables and all one-index transitions explain this distinction without changing the earlier paid/zero attainers or raw-credit failures.

## PF1: exact factorization and its hypotheses

Suppose N is partitioned into blocks B and f(S)=sum_B g_B(S∩B), with every g_B(empty)=0 and g_B nonnegative. Then raw credit is the sum of local credits |A∩B|−g_B(A∩B). Choices of A∩B within S∩B are independent Cartesian factors, so maximizing that sum gives Q(S)=sum_B Q_B(S∩B). This maximum factorization itself does not need nonnegativity.

For the zero family, nonnegativity is essential: f(A)=0 exactly when every g_B(A∩B)=0. Therefore maximizing the cardinality of zero-cost A separates as rZ(S)=sum_B rZ_B(S∩B). The gap G=Q−rZ is consequently the sum of local gaps G_B≥0. A gap exists exactly when some factor has a gap, and local integer gaps add. None of this asserts that the gap is monotone as S grows.

Every global Q-attainer is a union of local Q-attainers, and conversely; the same holds for rZ-attainers. Canonical minimum-mask ties also factor: with increasing local index orders, embedding a local mask into its block preserves numeric order, and the disjoint global masks add. Minimizing their sum over independent local optimum choices minimizes each summand. The certificate checks the full Cartesian attainer families against every previously recorded strict representative gap, not just one example.

For the actual certified factors, each g_B is the normalized projection f(U)−f(empty) within B. Its nonnegativity is checked directly from the table; negative multilinear coefficients do not mean negative factor costs. Free variables contribute Q=rZ=one when available; the single nonzero modular occurrence contributes Q=rZ=zero. These are finite function occurrences, not new arithmetic components or private-point pools.

## PF2: minimal coalitions and complete transitions

An inclusion-minimal gap coalition S has G(S)>0 and no proper subset with positive gap. Since G need not be monotone, testing only immediate deletions is not generally sufficient; all proper subsets are checked. Every gap set contains some minimal one by finite descent. The converse, that every superset of a minimal gap is a gap, needs monotonicity and is tested rather than assumed.

Both Q and rZ have increments in {0,1}, so a one-index gap increment is in {-1,0,1}. Checking every edge (S,i) with i outside S is complete for all inclusion changes, by telescoping. In this catalog gaps themselves are 0 or 1, giving four transition categories 0→0,0→1,1→0,1→1. A gap family is upward closed exactly when no 1→0 edge occurs. For an upward-closed finite family its minimal coalitions give the exact predicate: a set is a gap if and only if it contains one of them.

## PF3: exact finite explanation

The 65 factor occurrences have 1764 local table entries, including 48 singleton and 17 coupled occurrences. Exactly five coupled factors have local gaps: types 0,10,14,35,39, with block sizes 7,8,3,8,5 and local gap counts 2,74,3,92,12. Lifting through the other indices gives respectively 8,148,192,184,192 root gaps, totaling the previously certified 724. Their full-factor gaps are 0,1,1,1,1, explaining the four full-gap types without a new host construction.

There are 17 minimal representative coalitions: five pairs, six triples and six quadruples. The complete 36864 representative transitions are 32912 of 0→0,1364 of 0→1,24 of 1→0,and2564 of 1→1. Only type 0 has disappearance edges. Types 10,14,35,39 are upward closed and their minimal antichains reconstruct every gap exactly.

In the sorted nine-index order for type 0, the exact gap condition is that indices {1,2,3} are present and {0,4,5} absent; indices {6,7,8} are unrestricted. Every one of the 512 masks is checked. Thus the first disappearance is mask14→15,adding index0: (Q,rZ) changes from (2,1) to (2,2). The paid optimum stays the same while zero-only rank catches up. The record gives the actual center label added and all paid/zero attainers on both sides. The minimal gap at14 is therefore not an upward-closed obstruction. Its eight gap masks give exactly24 disappearance edges.

All8192 representative Q/rZ values and canonical attainers reconstruct from factors. Through all45 certified maps,23040 entries and103680 one-index edges are checked. The labeled census has1744 gap entries,56 minimal coalitions and96 disappearance edges;only the four labeled models in the type0 class have disappearance. Source maps preserve inclusion-minimal coalitions and transition signs, while lexicographically first witnesses need not map to first witnesses.

## PF4: countercontrol and scientific scope

The normalized signed factors g_0=[0,-1] and g_1=[0,1] have sum f=[0,-1,1,0]. The full pair has total cost zero and zero-family rank2,although each factor's nonempty cost is nonzero and the sum of local zero ranks is0. This explicitly refutes dropping the nonnegativity hypothesis for zero-rank factorization. The example is outside the nonnegative-cost hypotheses and is only an abstract control. Maximum-credit factorization still holds there,as PF1 predicts.

Positive product controls test normalized nonnegative factors and free/modular indices. Actual strict-gap attainer families additionally test Cartesian ties and paid gaps. All previous strict-gap attainers/costs/credits,128 saved-cover checks and raw negative credit marginals are retained in their pinned artifacts. This audit rechecks literal models and cost arithmetic but inherits the exact source minima,maximum-T census and earlier rank/cover proofs.

The auxiliary factor certificate is hash-checked before reading,along with the six current input pins. Separate transform/product and direct-enumeration/named-subset implementations retain exact argv/interpreter versions,assertions,dated exits and raw/LF hashes;fresh pinned geometry and recorded/default replays pass. Geometry remains maximumT9/fulltau31/originalresidual26/exact61 AP edges/W2821/ledger5642 with the original coordinate hash. Existing coordinator proof/audit and separate AI implementations are distinct from scientific/human review or formal certification,which remain pending. Both assignments,arbitrary-host recovery,universal300tau≤88n+53m and sharp5/9 stay open.
