---
cursor:
  subagentId: "bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637"
---

# Phase XVIII Ass3 — DRC1 audit

**Auditor:** worker `bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637`  
**Date:** 2026-12-02 (America/Chicago)  
**Lemma:** `theory/lemmas/deletion_resilient_criticality.md`  
**Depends on:** Phase XIII Thm ED; Ass2 deficit; Phase XVII minimality

## Layman

After popping a triple-point off a minimal budget-breaker, every leftover bolt is load-bearing — otherwise you could unscrew a free bolt and build a smaller breaker.

## Audit

1. **Joint removability \(\Rightarrow\) fewer-edge CE.** If \(F\) jointly removable in \(H-v\), delete \(F\) from \(H\) (keep \(v\)): \(\tau\) does not increase beyond \(\tau(H)\), RHS drops by \(53|F|\), so \(D\) rises by \(\ge 53|F|\). Same \(n\), smaller \(m\) — contradicts min CE. Edge-deletion realizability (XIII ED) restores a realizable AP-host.
2. **Edge-criticality of \(H-v\).** Equivalent to no nonempty jointly removable set.
3. **No isolates in \(H-v\):** isolate deletion frees 88 of slack; residual slack \(\le 52<88\).
4. **No component slack \(>52\):** additivity.
5. **\(\tau(H-v-f)=\tau-2\) for \(f\not\ni v\):** from (2) + \(\tau(H-v)=\tau-1\).
6. **Sidon witnesses:** complement of min transversal of \(H-v-f\) is Sidon of size \(\alpha(H-v)+1\) containing all three verts of \(f\).
7. **Caveat preserved:** not every edge-critical host has DRC; claim is only for \(H-v\) inside a min weighted CE.

## Large-host incompatibility

Combined with Ass5 (no \(\Delta\le 2\) \(m\ge 2\) residual component) and Ass6 (\(G\ge 0\) cuts), DRC1 severely restricts residuals. Full incompatibility with all large MidInj subcubic hosts: **INCOMPLETE** (closure gate).

## Verdicts

| Claim | Status |
|---|---|
| DRC1 | **ESTABLISHED** |
| Corollaries (isolates, slack, \(\tau-2\), Sidon) | **ESTABLISHED** |
| Universal closure via DRC1 alone | **INCOMPLETE** |
