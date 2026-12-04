# Recovery amendment — December 4, 2026

The text below is imported from governance PR #4 at `ad28c3555b234e22057ba086e60625e0b7d355cb`; that PR is still unmerged. The owner's current coordinator appointment authorizes local Codex recovery, safe computations, research documentation, and audit PR submission. Its two-seat cap and no-merge rule apply. Historical Cursor model/launch settings below describe those workers; they are not evidence of current Cursor control. Our recovery uses this Codex session and one inherited-context audit subagent, not newly purchased Cursor workers. No independent human review or formal certificate is asserted. Phase XXVIII remains unlaunched. See QUEUE.md for live assignments and RESEARCH_STATE.md for evidence scope. This amendment explicitly supersedes the old cloud-only requirement for this authorized recovery.

---

# Review protocol

For each PR: record head SHA, task ID, author/model, proof dependencies, exact claim statements, release clearance, verifier commands/results and limitations. Audit all changed hypotheses, edge cases, search completeness, arithmetic and citations. Reject or defer promotion on unresolved objections. Require new review after head changes. Never use a review comment as a substitute for a distinct authorized approver.

## Initial gates
- PR #1: RS-0001 and RS-0002 unresolved. Coordinator independently reproduced both objections. See audits/initial-codex-findings.md.
- Current CI is a starter integrity check, exact regression audit, and small Lean arithmetic build. It does not run all imported research or certify a universal bound.
- After import, introduce a reviewed verifier manifest with explicit dependencies, command, expected exact counts, input hashes, and proof scope; run independently on every applicable revision.
- Before requiring status checks in GitHub, confirm their exact names and successful runs. Configure branch protection separately; adding files does not turn on enforcement.

## Owner setup checklist
- GitHub Settings > Branches or Rulesets: protect main, require pull requests and a distinct approving reviewer, dismiss stale approvals, require latest push approval, require resolved conversations, prohibit force pushes and deletion, no administrator bypass if feasible. Add required checks only after their successful initial runs. Keep auto-merge disabled.
- Add a distinct authorized reviewer/maintainer. The existing connector acts under the owner's identity and cannot request changes or approve the owner's PR.
- Cursor Automations: configure two cloud seats, explicitly select OpenAI models (not Auto), cap concurrency to two research sessions and scope to this repository. Use owner-controlled manual launch until authorized issue trigger can be tested; restrict actors and exact task identifiers, no unauthenticated public comment triggers, no automatic merge. Confirm actual model and cloud-run ID on each task.
- Existing Codex review integration is active. Require review of current SHA and resolve findings; do not equate absence of code findings with proof.
