---
cursor:
  subagentId: "bc-47f50672-83c3-544d-875a-17d6ebbd3f50"
---

# Phase XVII Ass4 — Reduction credit catalog audit

**Auditor:** worker `bc-47f50672-83c3-544d-875a-17d6ebbd3f50`  
**Date:** 2026-12-02 (America/Chicago)

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/reduction_credit_catalog.md`  
**Cert:** `data/certificates/phase17-weighted-53.json` (Ass3 catalog samples)

---

## Layman

A checklist of small bolt patterns: which ones you can safely cut out of a counterexample while keeping the 53% budget honest. High-degree cuts are settled; several low-degree cuts still need an arithmetic realization check before they can be used as hammers.

---

## Audited examples

| Example | \(d,r,e\) | \(G\) | Status |
|---|---|---:|---|
| Deg 4, \(R=\emptyset\) | 1,0,4 | 0 | **ESTABLISHED** |
| Deg ≥5 | 1,0,≥5 | ≥53 | **ESTABLISHED** |
| \(G\ge 35\) witness | 1,1,3 | 35 | **ESTABLISHED** (arith); AP-gadget **INCOMPLETE** |
| \(G\ge 70\) witness | 1,2,2 | 70 | **ESTABLISHED** (arith); AP-gadget **INCOMPLETE** |
| Single edge | 1,2,1 | 17 | **ESTABLISHED** |
| Leaf \(R=\emptyset\) | 1,0,1 | −159 | **ESTABLISHED** (not reducible via \(G\)) |

## Open configs (listed for continuation)

Isolates (separate \(a\ge 0\)), leaves with retainer, adjacent deg-3, shared deg-2 neighbors, loose paths/cycles (handled globally by Ass6), Pasch as a *reduction* (host OK), source SCCs / separators / gadgets from Phase XII — not yet scored with \(G\).

## Restoration proof template

1. Verify every edge meeting \(R\) meets \(D\).  
2. Conclude \(\tau(H)\le\tau(K)+d\).  
3. Compute \(e\), evaluate \(G\).  
4. If \(G\ge 0\) and \(K\) obeys the weighted inequality, so does \(H\).

| Catalog completeness for all maxdeg-≤3 linear AP patterns | **INCOMPLETE** |
|---|---|
