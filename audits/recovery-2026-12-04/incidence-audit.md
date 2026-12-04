# Phase XXVII recovery: incidence-tree audit

We reproduced the repaired tree census and independently checked the missing example. The earlier generator really did omit a valid 27-point type; the corrected generator includes it. Its 28-point arithmetic host has positive weighted slack, so it is not a counterexample to the weighted conjecture. Within the stated tree/forest scope, the exact P1 deficiency is repaired. The original PR #1 remains unchanged and its review finding remains unresolved there. Mixed-component recovery is still open.

Date: 2026-12-04, America/Chicago. Task: recovery audit of RS-0001, not a new Phase XXVIII assignment. Auditor: second Codex research seat in a shared-context AI session. This is an AI audit and an independently implemented computational reproduction; it is neither human review nor formal verification. Prior contributions are the RS-0001 submission and the PR #8 reconciliation, not new discoveries by this audit.

## Inputs and source inspection

- PR #6: `4a56d433fff14453005ee12ee483ad86226b09d6`.
- PR #8: `3365edd2dda8445b60376f3c76df69041c1fdacd`.
- Parent research import: `beae4e55a0bcb5107363b73f07a03e35c8df2340`.
- Governance read for context: `ad28c3555b234e22057ba086e60625e0b7d355cb`.
- Original finding: https://github.com/RocketSloth/erdos-757-research/pull/1#discussion_r4794071960.
- Read root AGENTS, README, CONTRIBUTING, RESEARCH_STATUS, complete submitted verifier, proof sections of PHASE_XXVII_COMPLETE_REPORT, and PR #4 governance instructions. Current owner authorization permits safe local execution and two active research seats despite old cloud-only workflow wording.

The entire `scripts/verify_rs0001_incidence_trees.py` source was inspected before execution. It imports only Python standard-library collections, functools, itertools, and sys; it has no file writes, network calls, subprocesses, package installation, dynamic evaluation, or external input dependencies. All enumeration and arithmetic are exact. The main function rejects optimized execution. Python 3.9+ is needed for functools.cache; this run used 3.12.16.

`git diff` between PR #6 and PR #8 reports no changes in this script. SHA-256 of its exact Git blob at either SHA is `e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0`. The checked-out Windows CRLF bytes hash to `8dd5f9dad1a697b45027938d3d29ce36033cd18c1522e8089e6437ee0fbc2d33`; replacing CRLF with LF recovers the exact submitted hash. This is a line-ending difference, not an unrecorded mathematical source change.

## Mathematical completeness pass

For a connected linear 3-uniform hypergraph of maximum vertex degree two, its dual intersection graph is connected, simple and subcubic, reconstructs the hypergraph, and satisfies `n=3m-|E(G)|` and `tau=m-nu(G)`. The matching/cover argument in the submission is valid: assign each edge to a chosen transversal point for the converse, and group assignments in pairs. Degree at most two is essential here.

For a saturated tree with `m=3r+1, tau=2r+1`, its dual has `3r` edges and matching number `r`. The tree matching/vertex-cover equality follows by the stated leaf-neighbor induction. A size-r vertex cover must contain only degree-three vertices and count every edge exactly once; hence it and its complement are the two color classes. This gives precisely r degree-three connectors and 2r+1 blocks, with distinct slots within each block. Slot permutations introduce no additional isomorphism types. Thus the incidence-tree representation does not assume a private leaf at every connector.

Rooting at a block makes a deepest connector have two leaf-block children. Deleting that connector and those leaves proves the recursive generator exhaustive. The colored rooted-tree code, minimized over block roots, is a complete isomorphism invariant in this tree domain. Neither cycles nor non-tree duals are passed through this symmetry reduction. The independent direct enumeration below uses a different enumeration and quotient.

The missing rank-four type has connector triples on block indices `012,034,156,278`. Its first connector has no leaf block. Exactly three rank-four types occur, rather than the two admitted by the old ordinary-tree construction.

For the global finite cutoff, Haxell–Scott Theorem 3 was separately checked against the primary paper by the coordinator. Its fifth inequality yields `9 tau <= 2n+2m+1`; consequently

`L=600 tau-123n-159m <= (31n-77m+200)/3 <= 77-5m`.

Connectedness gives `n<=2m+1`, so `m>=16` implies `L<0`. Isolated vertices have negative L; one triple has L=72. All five matching bounds, integer parity, connectedness and simple-graph constraints leave exactly the nine reported degree/matching rows for `2<=m<=15`. Thus the size cutoff is an external-theorem-dependent general deduction, not an inference from the finite search alone. Primary source: https://arxiv.org/pdf/1406.7227, Theorem 3, page 3 (v2).

The six tree rows are exactly the saturation cases. For the other three rows, the source recursively enumerates every ordered-degree graph once by fixing all later neighbors of each vertex. It cannot drop a valid graph: each graph determines one such series of choices, and a zero available-neighbor set simply rejects an unsatisfiable positive residual degree. Connectedness and exact matching are then checked. Quotienting by every permutation within degree classes covers precisely all possible isomorphisms. The full original run reproduced the matching histograms: CORE8 `{2:6}`; excluded eight-edge row `{4:3360}`; EXT14 degree row `{3:180,4:1620}`. Only CORE8 and EXT14 contribute positive classes. Together with eight trees including the single triple, the count is ten connected positive-L types under the hypotheses.

## Adversarial proof pass

The arithmetic extension argument was checked separately. With old nonnegative coordinates bounded by M, the new coordinates `t` and `2t-a`, where `t=10(M+1)`, separate all coefficients in any pair-sum or progression equality. Pair sums use coefficient totals 0,1,2,3 uniquely; a new AP must use one old point, t, and 2t-a, and its old endpoint is forced to a. This preserves weak Sidon and creates exactly the intended AP edge. Linear AP hypergraphs and weak Sidon imply the (4,5) condition because two APs on four points would share two vertices, and an equal distance on disjoint pairs gives an equal distinct-pair sum.

TCP is a general Hall argument for this tree/forest class: a nonempty connector set X has `|N(X)|=2|X|+c(X)`. After at most three prescribed blocks, every Hall set of size at least two still has enough free blocks. A singleton connector fails exactly when its three blocks are prescribed and none of their choices hit it. Larger prescriptions require the full matching criterion; pairwise compatibility alone is insufficient.

TOL1's distinct-block assignment uses the three free, disjoint attachment pairs of a center. Failure of Hall for the pairs means all endpoints occupy the same two blocks, producing exactly the five-edge F7. Otherwise an obstructed assignment must miss a connector on its three chosen blocks. Replacing any pair endpoint outside those blocks would preserve two blocks but force a different failed connector sharing two blocks, a forbidden 4-cycle. This validates localization in the tree forest, not in CORE8/EXT14 mixtures. The direct finite F7 recognition uses both disjoint residual side edges.

TOL2 requires selected centers to be independent in the co-AP graph (in particular, no edge contains two selected centers) and degree three, in a linear subcubic host. Two centers localized to a claw use all 12 available incidences. Their 11 points support at least ten edges, contradicting hereditary `m(S)<=|S|-2`; alternatively, connectedness makes that closed saturated component the whole host and the global count suffices. A bare global count on a disconnected host does not suffice. The source preserves and reproduces the explicit counterexample, including 232 F7-free pairings versus 48 containing F7. The local/hereditary qualification is substantive and must not be dropped in integration.

No new proof defect was found in these scoped statements. This pass did not prove mixed GOL1, simultaneous recovery, or occurrence inside a minimal weighted counterexample.

## Reproduction and independent checks

Working directory:
`<local recovery checkout>`.

Interpreter:
`C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1204-27-0_26.1204.27.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe`.

Version: `3.12.16 (main, Oct 26 2026, 14:10:56) [MSC v.1944 64 bit (AMD64)]`; platform `Windows-11-10.0.26300-SP0`; `sys.flags.optimize=0`, `sys.flags.isolated=1`. No dependencies installed; no random inputs or seeds.

Commands, with the interpreter above represented by `$Python`:

```powershell
& $Python -I -B scripts/verify_rs0001_incidence_trees.py
& $Python -I -B scripts/independent_phase27_incidence.py
```

Both commands exited 0. Full stdout is preserved in `rs0001.stdout.txt` and `independent-incidence.stdout.txt`, with no stderr observed. The original run ends `FDC TOTAL 10` and `RS-0001 PASS`. It reproduces the tree MT/free-pairs/triple-pairings/obstruction/F7/survivor rows:

| Rank/type | Exact row |
|---|---|
| 0 | 3/0/0/0/0/0 |
| 1 | 19/24/372/44/12/32 |
| 2 | 115/84/38492/112/48/64 |
| 3, first | 675/180/512880/204/108/96 |
| 3, second | 691/180/512884/204/108/96 |
| 4, first | 4035/312/3119360/320/192/128 |
| 4, second | 4147/312/3119364/320/192/128 |
| 4, missing type | 4115/312/3119364/320/192/128 |

The independent script never imports or executes submission functions. It enumerates every r-element subset of possible triples on 2r+1 labeled blocks, uses union-find to detect cycles, and rejects degrees above three. Because each of r accepted triples merges three distinct components, the final 2r+1 blocks are connected. It canonicalizes by all r! connector permutations and sorted block-neighborhood signatures, independently of the rooted-tree code. Exact results:

| Rank | Isomorphism types | Labeled eligible trees | Class multiplicities |
|---|---:|---:|---|
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |
| 2 | 1 | 15 | 15 |
| 3 | 2 | 735 | 105,630 |
| 4 | 3 | 75600 | 7560,22680,45360 |

An independently coded exact hitting-set recursion, rather than dual matching, finds tau=9 on the 27-point witness (41 cached subproblems) and tau=10 on the 28-point host (133). Checking the published integer coordinates directly finds exactly 13/16 intended AP edges, verifies weak Sidon, and exhausts all 17,550/20,475 four-subsets for the (4,5) condition. The tuples are `(27,13,9,365,12)` and `(28,16,10,312,12)` in `(n,m,tau,W,L)` order. Independently checking host degrees gives precisely the degree-three vertices `0,1,4,7,27`; each of the other four shares an edge with 27, so the independent co-AP center set `{27}` is maximal. Deleting its three incident edges leaves the entire 27-point witness, with no residual isolates, and `k=1-(10-9)=0`. These explicit checks were added after the first successful independent run and the updated script was rerun successfully, exit 0. The independent integer row scan reproduces all nine Haxell–Scott necessary rows.

Independent source SHA-256: `f6d80010ecdb5d48d49a013fd7919434ba5d1e554e71604733ffec0432293a6d`.

Original stdout raw Windows SHA-256: `1c4c2ead1f6fce107ef5e7ababce5ffca87fb759c371ea50eff45e7be9312147`; LF-normalized: `8c39478ffd08c0e3dab8e3c963708a4fb7968d9314772d863684e53a77e1b035`.

Independent stdout raw Windows SHA-256: `7ceca88414f2e594f94476a6d4243df6cc167ac97ad2e3a2e0dc7f580270dbdb`; LF-normalized: `3e54c84644c5b426d9cb4cf184b9169a4a4e653616ce41932b93a39baf366aab`.

## Classification and integration decision

- Original ordinary-tree completeness: **Refuted or superseded result**.
- Rank 0–4 incidence-tree census and exact witnesses: **Finite computational result**, independently implemented and **AI-audited result**.
- General TREE/TCP/TOL arguments under their retained hypotheses: **General mathematical proof**, with an AI audit; not human-reviewed or formally verified.
- Ten-type connected positive-L classification: external Haxell–Scott general reduction plus **Finite computational result**, AI-audited. Source theorem remains an explicit dependency.
- General arithmetic tree realization: constructive **General mathematical proof**, AI-audited; finite integer checks validate the displayed instances.
- Global-count-only disconnected TOL2: **Refuted or superseded result**.
- Universal `300 tau <= 88n+53m`, mixed GOL1, mixed recovery and sharp 5/9: **Conjectural/open**, not proved by this audit.

Recommendation: integrate the existing PR #6/PR #8 repair with precise scope and archive pointers. Preserve the original finding and original script, make supersession explicit, and do not mark the PR #1 thread resolved solely because the candidate passed. No owner action is needed for further authorized recovery checks. Phase XXVIII launch still requires its separate authorization.
