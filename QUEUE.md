# Research queue — active recovery ledger

## Phase XXVIII live assignments (supersedes pre-merge status below)

PR #12 merged; exact launch base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`.

- [RS-0003 / #9](https://github.com/RocketSloth/erdos-757-research/issues/9): latest submitted forced-cover/spoke-forcing batch in [PR #13](https://github.com/RocketSloth/erdos-757-research/pull/13) at `fdbb1a85d33d4f40651deadeeda298c18d7c5d33`; distinct review pending. No new High research claim here.
- [RS-0004 / #10](https://github.com/RocketSloth/erdos-757-research/issues/10): CORE8/tree ranks 0–4 submitted through `79e39f8dc7502ca3a5ec708995ef56ad362a6e38` in [PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15). The [scoped mixed charge](docs/phase-reports/RS-0004_MIXED_CHARGE_HANDOFF.md) consumes, but does not rerun or independently audit, those inputs. Next bounded step: test pair-level coexistence of admissible EXT14 internal/cross patterns. Audit pins and live seat status are tracked in the issue.

Both assignments remain open. No Phase XXIX launch or merge is authorized here.

GitHub issues are the live assignment register. IDs are preserved, including already-used IDs in governance PR #4.
This file supersedes the stale PR #4 queued rows; it does not dispatch workers.

| ID | Precise objective / inputs | Deliverable and acceptance | Dependencies / state / blockers |
|---|---|---|---|
| RS-REC-A | Reconcile every branch/PR/issue/review/check against historical handoff; inputs all SHAs in recovery report. | Timestamped GitHub snapshot, state/claim ledger, stale assignment corrections; no inferred review or merge. | Completed local audit; owner cleared public release; recovery PR submission authorized. |
| RS-REC-B / RS-0001 | Audit PR #6 at 4a56d433fff14453005ee12ee483ad86226b09d6 against P1; tree, forest, FDC scope only. | Source inspection, full replay, independent counts/witness, completeness proof audit, exact hashes. | Reproduced and AI-audited; issue #2 was closed despite submitted/not-closed comment. Original PR1 thread remains open. Human/formal review absent. |
| RS-REC-C / RS-0002 | Audit PR #5 at 14b80c5623412c26cf10b9d00abba878db75ff2d against P2; retain pure-core hypotheses. | Full + combinatorial replay, independent census/4 integer witnesses, matching/density proof audit. | Reproduced and AI-audited; issue #3 was closed despite submitted/not-closed comment. Original PR1 thread remains open. |
| RS-REC-D | Reconcile on existing PR8 3365edd2dda8445b60376f3c76df69041c1fdacd without changing original submissions. | Separate descendant branch/PR, self-contained recovery report, reproducibility artifacts, green applicable CI. | Integration candidate prepared; no merges; current head needs distinct review. |
| RS-0003 (#9) | Mixed-component simultaneous recovery; frozen PR6/5/8 inputs above, final reviewed base SHA to be pinned at launch. | Proof valid for all stated components, or exact falsifying host with hypotheses and τ certificates, or precise unresolved lemma. Must enforce global Hall compatibility, keep 28-point k=0 witness, test nonpositive components, connect credits to weighted inequality. Complete executable verifiers, report, limits, independent adversarial check required. | PREPARED, NOT LAUNCHED. Depends on reviewed XXVII recovery and separate owner launch authorization; no spending authorization. |
| RS-0004 (#10) | EXT14 exact obstruction classification plus specified mixed interfaces; same frozen inputs, final reviewed base pending. | Exhaustive finite domain/method with completeness proof, exact F7/full-host/hereditary stages, realizability witnesses or exact infeasibility evidence, hypotheses for capacity claims; no global inference from pairwise data. Standalone verifier, complete report, independent adversarial check required. | PREPARED, NOT LAUNCHED. Same launch gates; coordinate with RS0003 without circular reliance. |

The initialization proposal assigned EXT14 to RS0003 and mixed recovery to RS0004; already-created issues #9/#10 use the reverse assignment. We preserve the issue IDs and flag the mismatch instead of duplicating or renumbering tasks. The older PR4 meanings of RS0003/4 are retained only in that historical branch, superseded here by live issues. No new IDs reuse reserved RS0005–8.

Research roles: proof development, discovery/falsification, adversarial audit, computation/formal verification. Maximum two concurrent research seats total. This recovery used coordinator + one audit agent; no additional paid workers, Cursor dispatch, scheduling or external contact. Audit roles and shared model/context limits must be disclosed.

RS-REC-E: existing Cursor worker assigned independent clean-checkout review, per docs/cursor-recovery-review-instructions.md. Exact SHA and worker claim must be recorded in the recovery PR; dispatch delivery is not assumed. No Phase XXVIII launch.

RS-REC-F: repair PR12 discussion_r4802070960 on input ead83fe05cdc41caede1dbd791144344720a685d; deliver source-export regression, retained hash gate and updated provenance/docs. Acceptance: all three modes pass without .git; modified source rejected before execution; green CI and independent delta review. Local regression passed; remote/delta review pending. Depends on RS-REC-E for final reconciliation.

RS-REC-G: independently confirm Cursor finding7416556472 on ead83fe05cdc41caede1dbd791144344720a685d, preserve original proof and explicitly qualify TOL2 total-count corollary with F7-freeness. Deliver exact finite counterexample regression and corrected deduction, updated active ledgers/report. Local proof/counterexample checked; independent delta review and CI pending. Depends on RS-REC-E for acceptance; no Phase XXVIII launch.

## Current integration/launch status (supersedes older rows)

RS-REC-E/F/G are complete for corrected mathematical baseline5f7f07687638b1f1117d6eb26e1bfa494f9b3206; independent acceptance and CI are recorded in PR11/12. The owner has now authorized user-directed integration and subsequent Phase XXVIII. RS-0003/#9 and RS-0004/#10 are AUTHORIZED, WAITING FOR PROTECTED MAIN MERGE, not active. docs/phase28-launch-plan.md supplies precise acceptance criteria and worker/model requirements. Main requires a distinct approving reviewer plus three passing checks; the PR author's account cannot supply its own approval. The Lean starter is included solely to satisfy its existing check, not certify research. Exact current head/check/review status is in PR12. Preserve all protection rules and record the eventual main merge SHA before dispatch.
