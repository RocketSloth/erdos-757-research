# erdos-757-research

Independent research into [Erdős Problem #757](https://www.erdosproblems.com/757) (Sidon / difference-set density for (4,5)-sets), maintained by Rocket Sloth.

This repository is **independent of Open Problems Lab (OPL)**. Work uses **exact rational arithmetic** only. It is a research workspace, not a claim that the 5/9 conjecture is proved.

## Problem (plain English)

Erdős #757 asks for the largest guaranteed density of a Sidon-type subset inside a (4,5)-set: how many points you can keep so that every positive pairwise distance appears at most once, under the (4,5) hypothesis. The conjectured sharp constant is \(5/9\).

## Current numerical status

| Item | Value | Status |
| --- | --- | --- |
| Independently reproduced unconditional bound (this project) | \(9/17\) | Established in-store |
| Public starred lower bound | \(9001/17000\) | Publicly reported; **not independently reproduced** here — do not call it invalid |
| Conditional densities \(17/32\), \(252/475\), etc. | — | **Not universal** — do not cite them as unconditional |
| Target | \(5/9\) | Open research target |

See [`RESEARCH_STATUS.md`](RESEARCH_STATUS.md) and [`PROOF_DEPENDENCIES.md`](PROOF_DEPENDENCIES.md) for the full ledger. Open mathematical questions for humans: [`HUMAN_QUESTIONS.md`](HUMAN_QUESTIONS.md).

## Primary handoffs (`PHASE_*_COMPLETE_REPORT.md`)

Self-contained phase reports live at the **repository root** (ChatGPT-style handoffs). Latest:

- [`PHASE_XXVI_COMPLETE_REPORT.md`](PHASE_XXVI_COMPLETE_REPORT.md) — integrity (verbatim Appendix A 104-case), TCP/TOL/ECP/GOL, Ass9–Ass10; no new universal bound

Earlier complete reports: `PHASE_XX_COMPLETE_REPORT.md` … `PHASE_XXV_COMPLETE_REPORT.md`.

Session inventories (supplements) are under [`docs/`](docs/) as `phase*-session-report.md`.

## How to run verifiers

Requires Python 3 (stdlib only for the core integrity checks; no third-party math stack required for Phase XXVI integrity).

From the repository root:

```bash
# Active Phase XXVII corrections. Assertions required; do not pass -O.
python3 -I -B scripts/verify_rs0001_incidence_trees.py
python3 -I -B scripts/audit_rs0002_core8.py
python3 -I -B scripts/audit_rs0002_core8.py --combinatorial-only

# Archived Phase XXVI integrity + TCP/TOL (historical certificate; not the active tree census)
python3 scripts/verify_phase26_integrity_tcp_tol.py

# Archived Phase XXVI ECP/GOL / recovery identity (mixed GOL1 is not re-established)
python3 scripts/verify_phase26_ecp_gol_recovery.py

# Archived earlier phases (examples). The CORE8 script below uses the superseded shortcut.
python3 scripts/verify_phase25_ass1_ass2.py
python3 scripts/verify_phase25_ass3_core8.py
```

Most verifiers write or refresh JSON under `data/certificates/` using paths relative to the repo root (`Path(__file__).resolve().parents[1]`). They assert exact rational identities and finite censuses; a clean exit (and printed PASS / ESTABLISHED summaries) means the check succeeded.

Optional geometry HTML under `media/` may need Plotly if you regenerate visualizations (`scripts/plotly_ass8_anchor_viz.py`); the numerical verifiers do not require that.

## Repository layout

| Path | Contents |
| --- | --- |
| `PHASE_*_COMPLETE_REPORT.md` | Primary phase handoffs (root) |
| `scripts/` | Executable exact verifiers and related tools |
| `data/` | Certificates and tables (JSON) |
| `docs/` | Session reports and phase-report template |
| `theory/lemmas/`, `theory/conjectures/` | Statement files |
| `internal/` | Research notes, audits, failed-argument writeups |
| `media/` | Optional structural / geometric HTML visualizations |
| `workflows/`, `preferences.md` | Collaboration process |
| `proofs/`, `audits/`, `counterexamples/`, `experiments/`, `references/`, `verifiers/` | Scaffold directories (verifiers live in `scripts/`) |

## Collaboration notes

- Follow [`CONTRIBUTING.md`](CONTRIBUTING.md) for claim labels, exact arithmetic, and review.
- Agent / assistant conventions: [`AGENTS.md`](AGENTS.md).
- Do not treat conditional densities (\(17/32\), \(252/475\), …) as universal.
- Do not depend on OPL sources for proofs claimed here.
- **Licensing is TBD.** No software or documentation license is selected yet (see also `CONTRIBUTING.md`). Do not invent a license claim.

## Publication policy

This repository is public. Only material cleared for public release should be committed. Cite prior work, distinguish evidence from proof, retain corrections, and do not claim priority without independent verification.

## Master recovery handoff

The Phase XXVII recovery audit, exact evidence and current classifications are in [RESEARCH_STATE.md](RESEARCH_STATE.md), [CLAIMS.md](CLAIMS.md), [QUEUE.md](QUEUE.md), [REPRODUCIBILITY.md](REPRODUCIBILITY.md), and the [self-contained MASTER RESEARCH RECOVERY REPORT](audits/recovery-2026-12-04/PHASE_XXVII_COMPLETE_REPORT.md). Start a fresh session with [HANDOFF.md](HANDOFF.md). Original phase submissions remain unchanged; mixed GOL1/EXT14/recovery are open.

## Phase XXVIII and unattended coordination

[December5 autonomy checkpoint](docs/phase28-autonomy-reconfirmation-session-report.md): the existing hourly coordinator is active and updated to continue bounded work and maintain GitHub handoffs without routine owner prompts. All 183 listed Actions runs at 23 current open PR heads passed at the snapshot. Separate Cursor workers remain unverified; existing coordinator work continues under the documented access hold.

PR12 integrated the corrected recovery baseline. Current state: [RESEARCH_STATE.md](RESEARCH_STATE.md), [QUEUE.md](QUEUE.md), [HANDOFF.md](HANDOFF.md). RS0003 source proofs have a separate AI audit in PR19; the singleton exact-loss proof/atlas (PR34), exact interval/alignment audit (PR35), hybrid preload proof/actual-host accounting controls (PR36), remaining-leaf reserve proof/sharp abstract cap (PR37), actual integer-host gap attainment (PR38), shared-CORE8 exit classification (PR39), maximum-nine residual/cover lifting audit (PR40), complete all-maximum-choice audit (PR41), structural boundary-matrix proof (PR42), forced-port bridge classification (PR43), full-host coupled-edge audit (PR44), retained leaf-coupling proof (PR45), complete all-maximum leaf-response audit (PR46), joint-root profile proof/census (PR47), structural four-port proof (PR48), one-spoke exposure proof (PR49), exact boundary-profile response proof/audit (PR50), joint two-leaf boundary theorem/audit (PR51), private-completion-leaf triple/zero-cost criterion (PR52), broader private-edge census/arithmetic triple obstruction (PR53), complete zero-cost families/general exchange proof/four-point circuits (PR54), sharp private-point positive-cost/nullity comparison (PR55), arbitrary-point forcing/grouped-choice identities (PR56), actual arithmetic grouped-recovery cube/exchange failure (PR57), complete all-maximum-center grouped cubes (PR58), conditional articulation profiles/local obstruction explanation (PR59), conditional zero/one weighted-core normalization/exact response audit (PR60), all-maximum-center signed core reduction/actual negative-weight obstruction (PR61), complete double-incidence branch profiles/two six-point identities (PR62), one-incidence minimum-cover-union criterion/complete component audit (PR63), degree-scoped matching/union certificates (PR64), exact finite higher-degree forcing envelope/pair-gap correction (PR65), forced/banned cover profiles (PR66), envelope-certified local profiles/exact tree gluing (PR67), symbolic branch/root zero-cost criterion (PR68), four-choice structural transport/branch substitution (PR69), all45-T subgroup orbits/labeled cube transport (PR70), equal-cost selected-model nonisomorphism (PR71), complete full colored T-orbit classification (PR72), exact16-type recovery-function quotient (PR73), signed interaction/finest additive-factor audit (PR74), complete cost-credit marginal/square classification (PR75), optional-credit/zero-family-rank comparison with actual paid advantages (PR76), factorization/minimal coalitions/complete gap transitions (PR77), the actual type0 cover mechanism/recertified slice minima (PR78), actual type14 shared payments/physical port routing (PR79), a common physical paid-pair kernel across three residuals (PR80), a dual paid10 kernel with checked path swaps (PR81), the first free-center paid triple (PR82), two sibling triples completing its finite family (PR83), the two type10 triple mechanisms (PR84), a conditional free-block criterion with two quadruple mechanisms (PR85), two sibling quadruples with a retained failed physical transport (PR86), the final two representative quadruples with a proposed source inventory (PR87), a combined17-mechanism consistency audit with100 fresh minima/356 bounded extensions (PR88), exact certification of680 factor selections with342 conditional same-cost repairs (PR89), the first physical core-exchange kernel with16 fresh minima (PR90), a generalized conditional template with119 finite checks/78 fresh minima (PR91), the first local ambient rank guard with36 fresh minima/higher-order control (PR92), a higher-order ambient guard with32 fresh minima (PR93), a uniform type10 zero-support/rank proof with256 fresh minima (PR94), a uniform type35 zero-support/rank proof with complete core-cover classification (PR95), exact component-support composition with a five-factor680-state audit (PR96), exact costed supports/first paid layer (PR97), conditional budget convolution/a literal two-copy graph payment obstruction (PR98), its exact arithmetic realization with maximum/hereditary certificates (PR99), conditional profile witnesses with60 exact derandomizations/52 retained shortfalls (PR100), exact listed profile-exchange/local-trap audits (PR101), complete small profile landscapes/shortest neutral escapes (PR102), signed prefix-credit/all-order audits (PR103), failed fixed-precedence fits/exact positive readiness guards (PR104), conditional one-paid activation/completion/order-count proof and controls (PR105), complete42-case larger-factor literal lifts with failed hypotheses and actual paths (PR106), conditional positive-action completion with all460 guards/all42 cubes checked (PR107), exact center/pair mixed criterion with42 supermodular cubes/535 minimal guard groups (PR108), exact signed interactions/inversion for42 cubes/336 centers (PR109), complete Boolean positive-interaction normal forms/count with all336 physical centers matched (PR110), and conditional Horn simultaneous compatibility/minimum binary-profile cost for10752 cases (PR111) are supplied, pending distinct review. Host-wide pool existence stays open. RS0004 finite interfaces and scoped equality-family proofs through PR33 remain under distinct review. Assigned desktop execution is currently unattested; the local coordinator continues authorized proof/audit work. An hourly local Codex coordination heartbeat follows [the autonomy contract](docs/AUTONOMOUS_COORDINATION.md); check live GitHub claims rather than treating this snapshot as perpetual running status. No universal result is asserted.

P2 correction and current evidence: PR79 P2 review at initial5e75c9a correctly identified two wrong written hitting endpoints. Corrected head77733a7f25733edcb303cc2f3f31f8bc9a13f8e5 uses39 for{24,39} and37 for{23,37},with explicit actual-witness assertions. Initial proof/records and all50 initial checks are preserved;corrected record/default replays and all50 latest-head workflows pass with identical mathematical output hashes. Current proof LF8c7eb20021b33890d9f17a76cc93c7b96c461d963e716ac22baa0b04156f7c0a;current evidence/next input live in audits/phase28-rs0003-shared-payment-corrected. Same-run geometry copied byte-for-byte with original timestamps,no second execution claimed. Initial review finding is not self-resolved;distinct review of the correction and scientific/human/formal acceptance remain pending. No own approval or merge.
