---
cursor:
  subagentId: "bc-47f50672-83c3-544d-875a-17d6ebbd3f50"
---

# Phase XVII Ass9 — Public baseline audit

**Auditor:** worker `bc-47f50672-83c3-544d-875a-17d6ebbd3f50`  
**Date:** 2026-12-02 (America/Chicago)

**Sources fetched this phase (no OPL clone):**
- `https://teorth.github.io/optimizationproblems/constants/5b.html`
- `https://ar5iv.labs.arxiv.org/html/2602.23282v2` (Ma–Tang)
- Henning–Yeo abstract via DOI `10.1007/s00373-021-02285-x` (publisher/portal pages)

---

## Layman

The public scoreboard lists 9/17 from Ma–Tang’s use of Henning–Yeo, a starred 9001/17000 from a Lean reweighting, and a starred 5/9 upper bound from the self-similar tower. The “F7” forbidden shape in that literature is the affine plane of order 3 with two points deleted — not the Fano plane. The reweighting’s extra parameter \(h\) is still not defined on the public constants page.

---

## teorth `5b.html`

| Bound | Role | Notes |
|---|---|---|
| \(9/17\) | lower | [MT26] via HY |
| \(9001/17000\)* | lower | OPL26 reweighting \(17000\tau\le 4009n+3990m+983h\); Lean `nine001_le_sSup` |
| \(5/9\)* | upper | self-similar \(S_K\); Lean `sSup_le_five_ninths` |
| \(4/7\) | upper | [MT26] \(A_{\mathrm{base}}\) |

**\(h\)-blocker:** the page states the inequality and Lean pointer but **does not define** \(h\). Status remains `INCOMPLETE` (unchanged from Phase XIII/XIV).

## Ma–Tang arXiv:2602.23282v2

- Thm 5.3: \(17\tau\le 5n+3m\) for 3-uniform linear \(F_7\)-free hypergraphs (citing Henning–Yeo Thm 7).
- \(F_7\) edges: \(\{0,1,2\},\{0,3,4\},\{0,5,6\},\{1,3,5\},\{2,4,6\}\) — five edges, seven vertices.
- Lemmas: weak Sidon ⇒ \(h=\alpha\); linearity; MidInj \(m\le n-2\); \(F_7\)-free (via Gyárfás–Lehel).

## Henning–Yeo DOI 10.1007/s00373-021-02285-x

Abstract: if \(H\) has no subhypergraph isomorphic to AG(2,3) with two vertices deleted, then \(17\tau\le 5n+3m\). That forbidden configuration is Ma–Tang’s \(F_7\).

## F7 vs Fano

| Object | Structure | Role |
|---|---|---|
| \(F_7\) (Ma–Tang / HY input) | AG(2,3) − 2 vertices; 7 verts, 5 edges | Forbidden for HY theorem |
| Fano plane PG(2,2) | 7 verts, 7 lines | **Different**; not the HY hypothesis |

## Self-similar credit (correct statement)

\(S_K\) shows \(c_*\le 5/9\). It does **not** refute a lower bound of \(5/9\); it only forbids any universal density **strictly larger** than \(5/9\).

## Attribution summary

- Classical \(9/17\): Henning–Yeo + Ma–Tang MidInj chain.
- Starred \(9001/17000\): OPL reweighting (not re-derived here).
- Upper \(5/9\): EPD26 construction / OPL26 Lean; store has all-\(K\) weak Sidon / grouping census independently.

| Public quotes accurate | **ESTABLISHED** |
|---|---|
| \(h\) defined | **INCOMPLETE** |
| F7 ≠ Fano documented | **ESTABLISHED** |
