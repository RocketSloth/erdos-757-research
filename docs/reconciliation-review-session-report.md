# Phase XXVII reconciliation review — December 4, 2026

We found and repaired a real clean-checkout defect while clearing the reconciliation review. The replay harness required historical PR commits that are not ancestors of the recovery branch. It now verifies normalized source bytes directly against the same pinned SHA-256 values, so source exports and shallow checkouts can reproduce the evidence without fetching unrelated objects. Historical source revision IDs remain attribution; the manifest explicitly labels them as declared provenance rather than a newly checked Git-object lookup.

Task RS-REC-F addresses PR12 discussion_r4802070960. The new regression exports only the three needed scripts into a temporary directory with no .git, runs all three modes and checks their historical output digests, then adds controlled modified source and proves the harness rejects it before execution. Python3.12.16, assertions enabled, -I -B; exit0. The original verifier sources, proof reports and mathematical results are unchanged. CI now runs this regression.

Artifacts: scripts/reproduce_phase27_recovery.py, scripts/test_recovery_replay_portability.py, REPRODUCIBILITY.md, audits/recovery-2026-12-04/PHASE_XXVII_COMPLETE_REPORT.md and its updated artifact inventory. The combined report explicitly supersedes its earlier harness description while retaining the earlier replay logs as historical evidence.

The prior independent Cursor audit RS-REC-E targets ead83fe05cdc41caede1dbd791144344720a685d. Its completion and a review of this small harness delta must be recorded before marking reconciliation accepted. No human/formal certification, new universal bound, automatic merge or Phase XXVIII launch is claimed by the code fix.

## RS-REC-G — TOL2 total-count supersession

The preserved original TOL2 last-sentence corollary counting all obstructed tree-forest centers needs explicit F7-freeness. Linear/subcubic/hereditary or connected/global-count assumptions alone do not imply it: F7 with center0 leaves two singleton triples and zero connectors but one obstruction. The localized-only connector-capacity theorem remains unchanged. The corrected total-count corollary, exact counterexample and proof are in docs/tol2-scope-correction.md. Original submissions are preserved as historical text; use this explicit supersession. No mixed or universal theorem follows.
