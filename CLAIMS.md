# Claims register — Phase XXVII recovery

Active classifications below supersede conflicting historical labels; original reports are preserved.
Evidence revision: PR #8 `3365edd2dda8445b60376f3c76df69041c1fdacd`, using exact PR #6/#5 sources.
Audit context: Codex coordinator plus one inherited-context audit agent. This is AI auditing,
with independent code implementations where specified, not independent human review or formal verification.

Phase XXVIII candidate claims RS-0004-E1–E4 are classified and scoped in the
[EXT14 handoff](docs/phase-reports/RS-0004_INITIAL_HANDOFF.md).
The cap requires exactly the stated endpoint component family; RS-C0014's
unrestricted mixed obligations remain open.
RS-0004-E5–E6 cover the [extended Hall interface and the isolated-endpoint sharp example](docs/phase-reports/RS-0004_EXTENDED_INTERFACES_HANDOFF.md);
they do not extend the cap of two to the larger tree interfaces.
RS-0004-E7 [adds the rank-two tree only](docs/phase-reports/RS-0004_RANK2_HANDOFF.md),
by excluding all admissible EXT14–rank-two cross obstructions.
RS-0004-E8–E10 [add the rank-three and rank-four trees](docs/phase-reports/RS-0004_HIGHER_RANK_HANDOFF.md):
finite labeled cross classifications and the consequent scoped EXT14 cap of two,
pending independent review. This does not cover isolated endpoints or joint recovery.
RS-0004-E11 is the finite [CORE8 low-rank check](docs/phase-reports/RS-0004_CORE_TREE_LOW_RANKS_HANDOFF.md):
no mixed cross obstructions at ranks zero and one.
RS-0004-E12 is the finite [CORE8 rank-two check](docs/phase-reports/RS-0004_CORE_TREE_RANK2_HANDOFF.md):
no mixed cross obstructions among 917,508 labeled cross triples; 64
tree-internal rows pass combinatorial filters but were not tested
arithmetically in the new hosts. Higher ranks, isolated endpoints and
joint recovery remain outside scope.
RS-0004-E13 is the finite [CORE8 rank-three check](docs/phase-reports/RS-0004_CORE_TREE_RANK3_HANDOFF.md):
no mixed cross obstructions among 4,497,534 labeled cross triples
for either representative; internal arithmetic is not covered.
RS-0004-E14 is the finite [CORE8 rank-four check](docs/phase-reports/RS-0004_CORE_TREE_RANK4_HANDOFF.md):
no mixed cross obstructions among 15,185,418 labeled cross triples per
representative, before filtering. Internal arithmetic, mixed charging
and joint recovery are outside scope.
RS-0004-E15 is the conditional [mixed individual-obstruction charge](docs/phase-reports/RS-0004_MIXED_CHARGE_HANDOFF.md).
It uses the nonisolated endpoint family, exact finite inputs, and corrected TOL2;
the composite proof and latest finite inputs still need distinct review.
No global shared-cover conclusion follows.
The [EXT14 pair handoff](docs/phase-reports/RS-0004_EXT14_PAIRS_HANDOFF.md)
records E16 (finite: 16 internal/cross survivors per other-component type)
and E17 (conditional on E15's scope and one-center inputs: each EXT14
touches at most one cross obstruction, so \(y+2z\le e\)).
No mixed two-center arithmetic realization is claimed.

| ID | Statement and exact scope | Classification / audit outcome |
|---|---|---|
| RS-C0001 | Every real (4,5)-set has a Sidon subset of density at least 9/17. | General mathematical proof in external literature; historically reproduced by project; primary statement/derivation checked this recovery, not a new full audit of Henning–Yeo. |
| RS-C0002 | Public 9001/17000 lower bound. | General mathematical proof (publicly reported classification only); not independently reproduced here. Neither verified nor refuted by this audit. |
| RS-C0003 | Universal 300τ≤88n+53m. | Conjectural / outstanding proof obligation. |
| RS-C0004 | Sharp constant equals 5/9. | Conjectural; no solution claimed. |
| RS-C0005 | Exactly ten connected linear 3-uniform Δ≤2 positive-L types: eight saturated trees (including one-edge singleton), CORE8, EXT14. | Finite computational result with general reduction using Haxell–Scott; AI-audited. Original complete non-tree search replayed; independent tree census/necessary rows reproduced. |
| RS-C0006 | Centered CORE8 exclusions/leftovers are 6/9 and 12/22; full-host F7 are 10/5 and 20/14; hereditary+F7 leftovers 0/4. | Finite computational result; two implementations agree. The single-induced-edge recognition rule is refuted/superseded. |
| RS-C0007 | Pure CORE8 α≥252n/475. | Conditional theorem; AI-audited proof and exact algebra. Requires linear subcubic 3-uniform host, degree-three T with every edge meeting T at most once, pure CORE8 H−T, hereditary m(S)≤|S|−2 for |S|≥2, n>0, m≤n. |
| RS-C0008 | Saturated tree rank 0–4 counts 1/1/1/2/3. | Finite computational result; independently reproduced, supported by general dual/incidence equivalence proof. Ordinary-tree-only exhaustion is refuted. |
| RS-C0009 | Missing rank-four witness (27,13,9,365,12), connected 28-point host t=1,k=0,W=312. | Finite computational result; exact hitting-set and integer AP/(4,5) checks independently reproduced. No weighted counterexample or minimal-counterexample status. |
| RS-C0010 | TCP1/2; tree/one-edge-singleton forest TOL1. | General mathematical proofs with finite claw lemma, AI-audited within stated tree/forest scope. F7-free condition needed for the post-F7 conclusion. |
| RS-C0011 | At most one obstructed selected center localized per tree connector, with all endpoints in the tree/one-edge-singleton forest. | Conditional theorem: degree-three selected centers with each edge meeting the selected set at most once, linear subcubic host, and hereditary bound, or connectedness plus global m≤n−2. Global-count-only disconnected version refuted. |
| RS-C0012 | Individually obstructed centers pair CORE8 components in a matching. | Conditional theorem; AI-audited using exact finite lemma, linearity, Δ≤3, independent degree-three centers and hereditary bound. |
| RS-C0013 | Four surviving two-core-plus-center hosts have integer (4,5) realizations, all consuming vertex 4 in both cores. | Finite computational result; original rational search replayed; all four output certificates independently checked. No prescribed global extension claim. |
| RS-C0014 | Mixed GOL1, EXT14 localization/capacity, mixed simultaneous recovery, global χ≤8/291 estimate. | Conjectural / open. Prior ESTABLISHED labels are superseded for active use. Pairwise compatibility is insufficient. |
| RS-C0015 | 15/28 and 17/32 conditional densities and older CSR1/NRF claims. | Conditional theorem (source-reported classification); not re-audited in this recovery; not universal. |
| RS-C0016 | Self-similar upper construction supports 5/9. | General mathematical proof (source-reported construction only); not independently re-audited here. Does not prove a matching lower bound. |
| RS-C0017 | ΣL=53p+2D+600k. | General mathematical identity for independent degree-three T with edges meeting T at most once; direct substitution audited. No extra isolate subtraction. |

No claim in this recovery receives the classification Independently human-reviewed result or Formally verified result.
Full assumptions, proof texts, code, counters and evidence: audits/recovery-2026-12-04/PHASE_XXVII_COMPLETE_REPORT.md.

| RS-C0018 | Total number of obstructed centers with endpoints in the tree/singleton forest is at most its connector count. | Unqualified statement refuted/superseded by F7. Conditional theorem only with explicit F7-free host plus all independent degree-three-center, linear/subcubic, tree-forest endpoint and hereditary-or-connected/global assumptions in docs/tol2-scope-correction.md. Localized-only RS-C0011 survives. Independent delta review requested; no human/formal validation. |
