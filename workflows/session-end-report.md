# Session-end report

**When to use:** At the end of every research phase or any turn that closes a batch of audits, proofs, or packaging work on Erdős #757 (and similarly for later Project work).

**Desired result:**
1. **Primary:** a completely self-contained `PHASE_[ROMAN]_COMPLETE_REPORT.md` at the Project store root (e.g. `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PHASE_XXIII_COMPLETE_REPORT.md`), embedding full proofs, HS statements, enumeration data, **complete runnable Python verifiers** (not kernels/stubs), network constructions, failed arguments, corrections, irreducible problem, and numerical ledger — enough that ChatGPT with only that file could reproduce arguments and gaps. Include an explicit self-audit checklist section. From Phase XXII onward, include all mandated user section count for that phase (Phase XXIII: **35** sections).
2. **Supplement:** a user-facing `docs/*-session-report.md` that inventories everything done in that session (paths, verdicts, open items).

**Steps:**
1. Write or update `PHASE_[ROMAN]_COMPLETE_REPORT.md` at the store root with all mandatory embedded content; optionally copy/link under `docs/`.
2. Identify or create the phase session report under the Project store `docs/` (e.g. `docs/phase22-session-report.md`) as inventory supplement.
3. Append an **End-of-session inventory** section listing: each assignment/claim with verdict, store paths (audits, certs, scripts, writeups), workspace promotions if any, and remaining open items.
4. Correct any earlier section that became stale (e.g. “awaiting audit” after a remount ESTABLISHED).
5. Update `preferences.md` only when adding lasting process rules; update `PROOF_DEPENDENCIES.md`, `RESEARCH_STATUS.md`, `RESEARCH_LOG.md`, `HUMAN_QUESTIONS.md` for math status.
6. Link the COMPLETE_REPORT (and session report) from chat when telling the user the session batch is done; **tell the user to hand the COMPLETE_REPORT to ChatGPT**.
7. Tell workers that close mathematical batches to produce the COMPLETE_REPORT before they finish.
8. Confirm embed: extract the report’s Python fences and ensure they are complete executables (census numbers assert).

**Exceptions:** Pure tracker bookkeeping or a one-line clarification with no new math does not need a new COMPLETE_REPORT or inventory; if any audit/verdict/path changed, update both as appropriate.

**Checks:** COMPLETE_REPORT exists at the absolute store path and passes the “ChatGPT with only this file” audit; session report exists; inventory covers every claim closed that session; verifiers are full executables.
