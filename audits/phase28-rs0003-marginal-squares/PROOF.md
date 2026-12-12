# Complete marginal and square tests of recovery costs and credits

All 16 saved recovery-cost types are monotone. Every one of their credit functions has a negative marginal, and every cost and credit function is neither submodular nor supermodular. Exact smallest witnesses are supplied, including their original selected-center labels. These are finite conclusions about the existing host; they do not settle a universal recovery or density inequality.

## MS1: complete local criteria

For i outside S define d_i f(S)=f(S+i)−f(S). For distinct i,j outside S define

D_ij f(S)=f(S+i+j)−f(S+i)−f(S+j)+f(S).

A finite set function is monotone exactly when all first differences are nonnegative: necessity is immediate, and sufficiency follows by adding the elements of any set difference one at a time.

It is submodular, meaning f(A)+f(B)≥f(A∪B)+f(A∩B) for all A,B, exactly when every D_ij is nonpositive. Necessity follows by choosing A=S+i,B=S+j. For sufficiency, nonpositive squares imply d_i f(U)≥d_i f(V) for U⊆V with i outside V: add the elements of V−U one by one, and telescope the squares. Let C=A∩B and add the elements of A−B in the same order to C and to B. Comparing and summing those marginals gives f(A)−f(C)≥f(A∪B)−f(B), the desired inequality. Reversing signs proves the supermodular criterion.

For credit q(S)=|S|−f(S), d_i q=1−d_i f and D_ij q=−D_ij f. Thus credit is monotone exactly when every cost marginal is at most one; credit submodularity and supermodularity are cost supermodularity and submodularity respectively. Credit marginals may be negative, and are retained. A matroid rank is necessarily monotone, since an independent subset of A is still available within a containing set B. Therefore any displayed negative credit marginal rules out that interpretation of the raw credit function.

## MS2: exact factor reconciliation

Use the certified additive decomposition f(S)=constant+sum_B g_B(S∩B). A first difference at an index in B is exactly the corresponding first difference of g_B. A square with both indices in B is the corresponding square of g_B; a square crossing different blocks is zero. Thus the global monotonicity/submodularity/supermodularity properties hold exactly when they hold in every factor, for cost and credit separately.

For n global indices and a block of size b, each local first or within-block square occurs 2^(n−b) times among global bases. There are [binom(n,2)−sum_B binom(b,2)]*2^(n−2) cross-block squares, all zero. The certificate reconciles the complete signed histograms by these multiplicities and verifies the individual global values. Singleton/free factors are included, not silently discarded. This uses the previously certified factors, not an inference from individual signed multilinear coefficients.

## MS3: exact finite domain and independent tests

Each nine-index function has 9*2^8=2304 first differences and binom(9,2)*2^7=4608 squares. All 16 types give 36,864 first differences and 73,728 squares. The producer stores complete ordered cost/credit arrays and histograms. Ordering is increasing (base cardinality, base integer mask, index or index pair). Each first violation in this order records every involved cost and credit, the masks, indices and actual selected-center labels. A first-difference witness has two values; a square witness has four.

The independent implementation reconstructs local differences using named subsets and separately checks all 512^2 ordered subset pairs per representative: 4,194,304 global submodularity/supermodularity comparisons, including 314,928 comparable pairs A⊆B for monotonicity. It records complete global-slack histograms and checks the classifications against the local criteria. The pair slack is f(A)+f(B)−f(A∪B)−f(A∩B); its sign is the reverse of the local square in the corresponding two-index instance.

All 16 costs have no negative first difference. Every type has a cost marginal greater than one, and squares of both signs. Hence every credit fails monotonicity and both cost and credit fail submodularity and supermodularity. These statements are independently verified rather than inferred from the earlier signed coefficients. They do not imply that optional-subset credit envelopes or zero-family ranks have the same properties.

A certified center permutation sends (S,i) to (p(S),p(i)) and a square to (p(S),{p(i),p(j)}). Recheck all 45 maps, 103,680 first-difference images and 207,360 square images. Canonical target arrays are reconstructed from pinned source costs before their fingerprints are compared. The image of a first source witness need not be the first target witness; only preservation of a valid violation is required. Abstract function maps remain different from hypergraph or arithmetic maps.

## MS4: provenance, controls and limits

All 45 literal residual/attachment models and source cost-credit arithmetic are rebuilt. Exact source minima/covers, the maximum-T census, 18 full host classes, 17 ordered signatures, 16 function types and the earlier signed factor certificate remain inherited. This is not a fresh optimization or cover-by-cover audit. The 707 signed terms, all 16 three-center quadratic failures and all prior failure histories remain preserved.

Abstract controls include a rank-one cost min(1,|S|), a triple-only cost, a modular cost and a one-index cost two. They check submodular/supermodular/modular cases and a negative credit marginal without asserting that they are new arithmetic hosts. Both implementations check controls independently.

Assertions, fresh pinned geometry, exact commands/interpreter versions, source/proof/input hashes, dated exits and raw/LF logs accompany recorded/default replays and the inspected exploratory replay. The ledger stays maximum T=9, full tau=31, original residual tau=26, W=2821 and 5642 with the original coordinate hash. Existing coordinator proof/audit and separate AI implementations are distinct from scientific/human review and formal certification, which remain pending. Both assignments, global recovery, universal300tau≤88n+53m and sharp5/9 stay open.
