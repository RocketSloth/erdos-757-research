---
cursor:
  subagentId: "bc-f04c567e-12e3-5ca8-ba92-1d395dbd16ab"
---

# Phase XIX Ass2 — Deg-2 connector reductions audit

**Lemma:** `theory/lemmas/degree_two_connectors.md`

## Arithmetic

Pairwise nonadj: \(e=3t\), \(G=88r-53t\). Shared: \(o=3t-e\), \(G=88r-53(t+o)\).

| Config | \(G\) | Verdict |
|---|---:|---|
| (1) \(t=2,r\ge1\) | \(\ge-18\) | Not \(G\ge0\); \(D\le18\) |
| (2) \(t=2,r\ge2\) | \(\ge70\) | Forbidden |
| (3) \(t=3,r\ge2\) | \(\ge17\) | Forbidden |
| (4) \(t\ge3,r\ge t-1\) | \(\ge35t-88\) | Forbidden |

Connector ⇒ both edges meet \(D\) ⇒ retainer. Edges through retainers hit centers by definition.

## Forcing enough connectors

**INCOMPLETE.** Matching obstruction (Ass3) limits nonadj networks; direct adjacency evasion open.
