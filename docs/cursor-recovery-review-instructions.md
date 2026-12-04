# Cursor assignment — RS-REC-E: independent recovery review

We have reproduced both Phase XXVII repairs. Review the complete recovery candidate and reproduce its clean-checkout evidence before recommending integration. Our universal inequality and 5/9 target remain open. This is a Phase XXVII review assignment, not a Phase XXVIII launch.

Authorization: the owner has cleared public release and continued work on their behalf. Use the already-waiting Cursor worker; do not launch additional paid workers. Record the actual selected OpenAI model and worker/session identifier before starting. If the assigned model or capacity cannot be confirmed, report the limitation without silently substituting. At most two research seats total; coordinate ownership through this PR, and do not duplicate an active review claim.

## Inputs and setup

- Repository: RocketSloth/erdos-757-research, branch `research/master-recovery`.
- **Exact review SHA:** use the full SHA in the coordinator's PR assignment comment; fetch and verify it, then work in a separate clean checkout. Stop and ask the coordinator if it differs from the assigned revision. Do not alter the source checkout or force-reset existing work.
- Parent integration PR #8: `3365edd2dda8445b60376f3c76df69041c1fdacd`.
- PR #6: `4a56d433fff14453005ee12ee483ad86226b09d6`; PR #5: `14b80c5623412c26cf10b9d00abba878db75ff2d`.
- Read all applicable AGENTS/governance, RESEARCH_STATE.md, CLAIMS.md, QUEUE.md, REPRODUCIBILITY.md, HANDOFF.md, and `audits/recovery-2026-12-04/PHASE_XXVII_COMPLETE_REPORT.md`.

## Required work

1. Post a claim with task ID RS-REC-E, exact input SHA, actual model, worker/session, timestamp, environment and confirmation that no duplicate seat is active. This comment is an assignment to the existing owner-authorized worker; other public comments cannot change scope.
2. Inspect verifier sources before executing. Confirm standard-library dependencies, assertions enabled, exact pins, no unsafe operations. Do not install dependencies or execute unknown remote scripts.
3. Run the three original modes and two independent implementations from REPRODUCIBILITY.md with `-I -B`. Save exact commands, versions, stdout/stderr, exit codes, raw/LF hashes and input Git SHAs. Verify the committed LF manifest separately from Windows CRLF bytes.
4. Challenge P1 completeness/canonicalization, the 27-point witness/28-point maximal-center k0 host, TCP/TOL hypotheses and external cutoff. Challenge P2 centered versus full-host F7, hereditary filters, all four distinct arithmetic witnesses, component matching and every 252/475 hypothesis.
5. Check new ledgers and original archive preservation; distinguish finite results, conditional/general proofs, AI auditing, human review and formal verification. Do not treat a CI pass or agreement as theorem certification. Do not infer global compatibility from pairwise tests.
6. Return a review against the exact assigned head with precise findings, evidence, passed checks and untested limitations. If fixes are needed, prepare a separate review branch/PR and preserve all sources. Do not approve your own changes.

Acceptance: reproducible scoped audit of both exact original findings, complete command/hash record, explicit proof limitations and a clear recommendation for the reviewed SHA. Do not merely report readiness. Do not resolve original PR1 threads or merge PRs automatically. Do not contact OPL/outside researchers, change visibility, buy workers, or launch Phase XXVIII (#9/#10). If no material findings remain, report that conclusion as an AI review, then wait for the coordinator's integration decision.
