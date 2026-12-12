# Exact higher-order interactions and additive factors of recovery costs

Every one of the 16 recovery-function types needs a cubic or higher term: each already disagrees with its quadratic truncation on an explicitly named three-center subset. Exact maximum interaction degrees range from 3 to 8. The complete signed coefficient tables also identify the finest independent additive factors, separating free centers from coupled centers. This explains the existing finite data; it does not supply a recovery or density theorem for arbitrary hosts.

## MI1: integer subset inversion

For an integer-valued function f on subsets of a finite index set N, put

mu(A)=sum_{B subset A} (-1)^(|A|−|B|) f(B).

Then f(S)=sum_{A subset S} mu(A). Indeed, after interchanging the finite sums, the coefficient of f(B) is sum_{B subset A subset S} (-1)^(|A|−|B|), which is 1 when B=S and 0 otherwise: choose an element of S−B and pair terms differing by that element. The same cancellation proves uniqueness of the coefficient table. These are exactly the coefficients of the unique multilinear Boolean-cube expansion, with monomial product_{i in A} x_i. The empty coefficient is f(empty); it must not be silently dropped.

The producer computes these coefficients by successive single-index differences. After processing a set P of indices, the entry at A is the alternating sum over subsets of A∩P of the corresponding removed-index evaluations. After all indices, this is the displayed formula. Inverse single-index sums restore f. The checker instead computes the displayed inclusion-exclusion sums directly over named subsets.

## MI2: the finest normalized additive partition

Given a partition P of N, a representation f(S)=f(empty)+sum_{B in P} g_B(S∩B), g_B(empty)=0, exists if and only if every nonzero coefficient mu(A), |A|≥2, lies wholly in one block. Necessity follows by uniqueness: a function supported on a single block has no coefficient using an index outside that block, by the same cancellation. For sufficiency define g_B(U)=sum_{empty≠A subset U} mu(A). Every nonempty nonzero term belongs to one block, so the terms reconstruct f.

Join any two indices lying together in a nonzero support of size at least two. The connected components of this interaction graph form the unique finest admissible partition. Each support lies in one component, while every admissible partition must contain all edges and hence all components within its blocks. Include all indices, even isolated ones. A singleton with zero linear coefficient is free; a singleton with a nonzero linear coefficient is a nonzero modular cost. Components of size at least two are genuinely coupled. The normalized factor is unique and equals f(U)−f(empty) for U within that block.

## MI3: labels, truncation and signs

If a permutation p satisfies f(S)=h(p(S)), substitution in MI1 gives mu_f(A)=mu_h(p(A)). Thus the full coefficient table and additive factors transport through the certified nine-index maps. Cardinality is preserved, so reconstructing costs also reconstructs credit |S|−f(S). An abstract function permutation remains distinct from a hypergraph or coordinate map.

The unique quadratic truncation retains only coefficients of size at most two. Any higher nonzero coefficient rules out an exact quadratic representation, by uniqueness; a direct differing subset evaluation is an explicit failure witness. Likewise all nonzero mixed coefficients rule out a fully modular representation. Negative coefficients must be retained. Their individual signs do not alone decide monotonicity, submodularity or recovery inequalities: those compare full function values.

## MI4: exact finite census and controls

Use the 16 representatives and all 45 function maps at pinned PR73, with all 23,040 source costs/credits. Exact minimum lower bounds/covers, the maximum-T census and the 18-host/17-ordered/16-function classifications remain inherited. Both implementations reconstruct all 45 literal residual/attachment maps and source cost/credit arithmetic; this is not a new optimization or a fresh audit of every saved cover.

The 16 coefficient vectors have 8,192 entries, of which 707 are nonzero: 386 positive and 321 negative. There are 55 nonzero linear terms and 652 mixed terms. Degree histogram: 3:3, 4:4, 6:2, 7:5, 8:2. All 16 have a smallest-cardinality quadratic failure of size three; the certificate gives the first such mask in increasing (cardinality, integer mask) order and checks all earlier masks. Additive components comprise 48 singletons, one pair, two triples, three blocks of size four, two of size five, six of size seven and three of size eight. Of the 48 singleton occurrences, 47 are free and one is a nonzero modular variable. There are 17 coupled-factor occurrences across the 16 functions. These are occurrences per representative, not distinct arithmetic components or hosts.

All 8,192 representative costs/credits reconstruct from the signed coefficients and normalized factors. Through all 45 pinned maps, 23,040 coefficient entries and 23,040 cost/credit entries are transported and checked against independently transformed target functions. Existing source geometry and all prior failures remain fixed.

Controls include a nonzero constant with two modular variables, a coupled pair and a free variable; a triple-only function whose quadratic truncation misses its three-index value; and |S| versus 2|S|, showing that equal zero families omit positive costs. The rank-one function min(1,|S|) on three indices has negative pair coefficients and a positive triple coefficient, while direct value tests verify monotonicity and submodularity. These are abstract functions, not arithmetic recovery examples.

Assertions, fresh pinned geometry, exact commands/interpreter versions, source/proof/input hashes, dated exits and raw/LF logs accompany recorded/default replays and the inspected exploratory replay. The ledger stays maximum T=9, full tau=31, original residual tau=26, W=2821 and 5642 with the original coordinate hash. Existing coordinator proof/audit and separate AI implementations are distinct from scientific/human review and formal certification, which remain pending. Both assignments, global recovery, universal 300tau≤88n+53m and sharp 5/9 stay open.
