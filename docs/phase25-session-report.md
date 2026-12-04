# Phase XXV session report — Independent Erdős #757 (Rocket Sloth)

**Date:** 2026-12-03 (America/Chicago)  
**Primary handoff:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PHASE_XXV_COMPLETE_REPORT.md`  
**Worker:** `bc-15f98315-6b38-569e-bffc-05d95d454270`  
**Independence:** no OPL; exact rationals.

## Verdicts

| Assignment | Verdict |
|---|---|
| Ass1 verbatim 104-case | `ESTABLISHED` (104 pass, 4 tight); XXIV 217-demotion `INVALID` |
| Ass2 CSR1 restored | `ESTABLISHED` (no Δ≤6 shortcut); CSR2 `17/32` conditional |
| Ass3 CORE8 + matching + 252/475 | censuses `ESTABLISHED`; matching `ESTABLISHED—STRUCTURAL`; density `ESTABLISHED—CONDITIONAL` |
| Ass4 L_K identity | `ESTABLISHED`; isolate \(L=-123\) |
| Ass5 m≥16 cutoff | `ESTABLISHED` via HS(5) |
| Ass6 7 signatures + 9 degree_rows | `ESTABLISHED—COMPUTATIONAL` |
| Ass7 FDC1 ≤10 | `ESTABLISHED—STRUCTURAL` (realizability may shrink) |
| Ass8 charging | `ESTABLISHED—FRAMEWORK`; universal close `INCOMPLETE` |
| Ass9 mixed | `ESTABLISHED—FRAMEWORK` |
| Ass10 density quest | `INCOMPLETE` (no new universal >9001/17000) |

## Paths

- `PHASE_XXV_COMPLETE_REPORT.md` (store root + `docs/` copy)
- `scripts/verify_phase25_ass1_ass2.py`
- `scripts/verify_phase25_ass3_core8.py`
- `scripts/verify_phase25_ass4_ass10.py`
- `data/certificates/phase25-ass1-ass2.json`
- `data/certificates/phase25-ass3-core8.json`
- `data/certificates/phase25-ass4-ass10.json`

## Completion

**Tier D only.** Strongest new theorem: CORE8 matching ⇒ conditional \(\alpha\ge252n/475\). Unconditional baseline still \(9/17\).

## Open items

1. Close L-charging on all FDC1 shapes unconditionally.
2. Cull r=3,4 tree shapes under AP-realizability.
3. Extend matching bottleneck beyond core-only.
4. Unconditional constant \(>9/17\).
5. OL-46/47 still `INCOMPLETE`.

## Integrity notes

- Profiles \(2/6/18/28\) and Profile C: not independently reproduced this phase.
- Do not call \(17/32\) or \(252/475\) universal.
- Public \(9001/17000\) = publicly reported, not independently reproduced.
- F7≠Fano; OL-46/47 preserved.

**Instruct user:** hand `PHASE_XXV_COMPLETE_REPORT.md` to ChatGPT.
