---
cursor:
  subagentId: "bc-47f50672-83c3-544d-875a-17d6ebbd3f50"
---

# Phase XVII Ass5 — Irreducible subcubic min CE

**Auditor:** worker `bc-47f50672-83c3-544d-875a-17d6ebbd3f50`  
**Date:** 2026-12-02 (America/Chicago)

**Lemma:** `theory/lemmas/subcubic_reduction.md`

---

## Layman

After chopping every high-degree and nonnegative-credit piece, whatever is left is a degree-≤3 bolt system with no unused points. It cannot be perfectly cubic. We did not finish proving that every leftover still contains a cuttable pattern.

---

## Established setup

- \(\Delta\le 3\), no isolates, no \(G\ge 0\) reductions, edge-critical for the weighted inequality.
- MidInj ⇒ no 3-regular edge-subhypergraph (needs \(\ge n\) edges; have \(\le n-2\)).
- Edge-critical claim audited: “preserves \(\tau\), shrinks RHS” = redundant-edge WLOG only.

## Incomplete closure

Seeking unavoidable reducible patterns via MidInj, weak Sidon, linearity, orientations, OT/MC1 — **not closed this phase**. \(\Delta\le 2\) components are cleared by Ass6; the mixed deg-2/3 irreducible core remains.

| Irreducible subcubic case closed | **INCOMPLETE** |
|---|---|
| Weighted 53% universal | **INCOMPLETE** |
