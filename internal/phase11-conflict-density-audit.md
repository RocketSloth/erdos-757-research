---
cursor:
  subagentId: "bc-3730f859-2ed9-52c5-9c2e-38daa32a67e7"
---

# Phase XI Ass1 — Conflict-density / HY audit

**Auditor:** worker `bc-3730f859-2ed9-52c5-9c2e-38daa32a67e7`  
**Task:** OL-52  
**Date:** 2026-12-02 (America/Chicago)

**Sources (context only; no OPL clone):**
- Ma–Tang, arXiv:2602.23282v2 HTML — Lemmas 2.3–2.5, Lemma 5.2, Theorem 5.3
- Prior OP-Labs store notes on size-minimal CE residues / slack (for \(S_{\mathrm{CE}}\) only)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact integer / ceiling arithmetic only.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**. This audit does **not** claim \(\delta\ge 2\).

**Certificate table:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/conflict_density_table.json`

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## 0) Ma–Tang context (correct numbering)

| Tag | Statement (Ma–Tang) | Role here |
|---|---|---|
| Lem 2.3 | Weak Sidon ⇒ Sidon subsets = AP-free; \(h(A)=\alpha(H)\) | \(\alpha+\tau=n\) bridge |
| Lem 2.4 | Weak Sidon, \(n\ge 2\): midpoint map injective ⇒ \(m\le n-2\) | edge cap |
| Lem 2.5 | \((4,5)\) ⇒ \(H\) linear | HY hypothesis |
| Lem 5.2 | \((4,5)\) ⇒ \(H\) is \(F_7\)-free | HY hypothesis |
| Thm 5.3 | 3-uniform linear \(F_7\)-free ⇒ \(17\tau\le 5n+3m\) | HY engine |

(Note: an older store reduction note swapped the numbers of Lemmas 2.4 and 2.5 relative to arXiv HTML; this audit uses the HTML numbering above.)

---

## 1) Slack / transversal identities

For any hypergraph on \(n\) vertices with independence number \(\alpha\) and transversal number \(\tau\),
\[
\alpha+\tau=n.
\]
Define slack
\[
S:=9\alpha-5n.
\]
Then
\[
\tau=\frac{4n-S}{9},
\]
exactly as integers: \(4n-S=4n-(9\alpha-5n)=9n-9\alpha=9\tau\).

**Size-minimal CE** for \(g(n)=\lceil 5n/9\rceil\): jump residues \(n\bmod 9\in\{1,2,4,6,8\}\), and
\[
\alpha=g(n)-1,\qquad S=S_{\mathrm{CE}}(n)
\]
with residue-constant values

| \(n\bmod 9\) | 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| \(S_{\mathrm{CE}}\) | \(-5\) | \(-1\) | \(-2\) | \(-3\) | \(-4\) |

(Formula: \(S_{\mathrm{CE}}=9c(r)-9-5r\) with \(c(r)=\lceil 5r/9\rceil\).)

| Identity \(\tau=(4n-S)/9\) | **`ESTABLISHED`** |
|---|---|
| \(S_{\mathrm{CE}}\) table on jump residues | **`ESTABLISHED`** |

---

## 2) Derivation: HY + \(\tau=(4n-S)/9\) ⇒ \(27m\ge 23n-17S\)

Assume Henning–Yeo / Ma–Tang Thm 5.3:
\[
17\tau\le 5n+3m.
\]
Substitute \(\tau=(4n-S)/9\):
\[
17\cdot\frac{4n-S}{9}\le 5n+3m.
\]
Multiply by 9:
\[
17(4n-S)\le 45n+27m \implies 68n-17S\le 45n+27m \implies 27m\ge 23n-17S.
\]
Equivalently, before ceiling,
\[
m\ge\frac{17\tau-5n}{3}=\frac{23n-17S}{27}.
\]
Hence the exact integer floor
\[
m\ge\Bigl\lceil\frac{23n-17S}{27}\Bigr\rceil.
\]

| Claim \(27m\ge 23n-17S\) from HY+\(\tau=(4n-S)/9\) | **`ESTABLISHED`** |
|---|---|

---

## 3) Sufficiency band (no \(S\))

From HY alone: \(\tau\le(5n+3m)/17\), so \(\alpha\ge n-(5n+3m)/17=(12n-3m)/17\).

**Claim A.** If \(27m\le 23n\), then \(\alpha\ge 5n/9\).

*Proof.* \(27m\le 23n\Leftrightarrow 5n+3m\le 68n/9\Leftrightarrow(5n+3m)/17\le 4n/9\).  
Thus \(\tau\le(5n+3m)/17\le 4n/9\), hence \(\alpha=n-\tau\ge 5n/9\). ∎

**Claim B.** If \(27m<23n\), then \(\alpha>5n/9\).

*Proof.* Same chain with a strict inequality. ∎

| \(27m\le 23n\Rightarrow\alpha\ge 5n/9\) | **`ESTABLISHED`** |
|---|---|
| \(27m<23n\Rightarrow\alpha>5n/9\) | **`ESTABLISHED`** |

**Scope warning.** These are *sparse-regime* implications. The midpoint worst case \(m=n-2\) satisfies \(27(n-2)\le 23n\) iff \(n\le 13.5\). Among jump residues, the cap is sparse enough for Claim A only at
\[
n\in\{1,2,4,6,8,10,11,13\}
\]
(and Claim B’s strict form on the same list, since equality \(27(n-2)=23n\) never hits an integer jump residue). For \(n\ge 15\), \(m=n-2\) already violates \(27m\le 23n\), so Claims A–B do **not** recover \(\alpha\ge 5n/9\) from the midpoint cap alone (consistent with Ma–Tang’s \(9/17\) path, which uses \(m\le n-2\) differently).

---

## 4) Minimal-CE edge floors vs \(m\le n-2\)

For a size-minimal CE at jump residue \(n\), set \(S=S_{\mathrm{CE}}\) and
\[
m_{\min}(n):=\Bigl\lceil\frac{23n-17S_{\mathrm{CE}}}{27}\Bigr\rceil.
\]
HY + CE transversal force \(m\ge m_{\min}(n)\). Ma–Tang Lemma 2.4 forces \(m\le n-2\) (for \(n\ge 2\)).

**Necessary ≠ sufficient.** Meeting \(m\ge m_{\min}\) is required for HY to tolerate the CE value of \(\tau\); it does **not** produce a counterexample, forbid deg-1 structure, or finish any OL-46/47 gap.

### 4.1 Exact classification for all jump residues \(n\le 500\)

Computed with exact integer `ceil` (certificate JSON). Counts:

| Class | Criterion | Count (\(n\le 500\)) | List |
|---|---|---|---|
| Impossible | \(m_{\min}>n-2\) | 14 | \(1,2,4,6,8,10,11,13,15,17,19,24,26,28\) |
| Need \(\ge n-2\) | \(m_{\min}=n-2\) | 4 | \(20,22,35,37\) |
| Need \(\ge n-3\) | \(m_{\min}=n-3\) | 4 | \(29,31,33,46\) |
| Need \(\ge n-4\) | \(m_{\min}=n-4\) | 3 | \(40,42,44\) |
| Looser | \(m_{\min}\le n-5\) | 253 | all other jump \(n\le 500\) |

At every listed \(n\), the certificate also checks the tight HY threshold:
\[
17\tau_{\mathrm{CE}}\le 5n+3m_{\min},\qquad 17\tau_{\mathrm{CE}}>5n+3(m_{\min}-1)
\]
(when \(m_{\min}\ge 1\)).

### 4.2 Verdicts from the floor table

| Statement | Status |
|---|---|
| HY+\(m\le n-2\) forbids any CE with \(\alpha\le g(n)-1\) at the 14 “impossible” sizes | **`ESTABLISHED`** (for \((4,5)\)-sets, via Lem 2.4–2.5 + 5.2 + Thm 5.3) |
| Size \(20\): any size-min CE needs \(m=n-2\) exactly (midpoint-saturated) | **`ESTABLISHED`** as **necessary**; existence **`INCOMPLETE`** |
| Same forced saturation at \(22,35,37\) | **`ESTABLISHED`** necessary / existence **`INCOMPLETE`** |
| Sizes needing \(\ge n-3\): \(29,31,33,46\) | **`ESTABLISHED`** necessary floors |
| Sizes needing \(\ge n-4\): \(40,42,44\) | **`ESTABLISHED`** necessary floors |
| \(m\ge m_{\min}\) sufficient for a CE | **`REFUTED`** as a claim (necessary only) |
| Density floors finish residue-2 deg-1 / OL-46/47 | **not claimed**; OL-46/47 **preserved** |

### 4.3 Highlights

- **\(n=11\):** \(m_{\min}=10>9=n-2\) — HY alone kills a CE at 11 (independent of the deg-1 geometry package).
- **\(n=20\):** \(\tau=9\), \(S=-1\), \(m_{\min}=18=n-2\). Check: \(17\cdot 9=153\le 5\cdot 20+3\cdot 18=154\), and fails at \(m=17\). So a size-20 CE must use **every** eligible midpoint.
- **\(n=24,26,28\):** last impossible triple (gap \(-1\)); next survivors in those residue lanes pick up one edge of slack under the cap.
- Asymptotically \(m_{\min}/n\to 23/27<1\), so for large \(n\) the HY+CE floor sits strictly below \(n-4\); density alone stops eliminating large CE sizes.

---

## 5) What this does *not* do

1. Does not prove \(\alpha\ge\lceil 5n/9\rceil\) in general (only sparse-regime Claims A–B, plus size-by-size CE impossibilities where \(m_{\min}>n-2\)).
2. Does not ban deg-1 vertices in surviving CE sizes (OL-46/47 preserved). At \(n=20\), forced \(m=n-2\) is compatible with leaves.
3. Does not upgrade “need \(\ge n-2\) edges” into existence or nonexistence of a CE.
4. Does not depend on OPL formalizations.

---

## 6) Lay summary of the engineering claim

Henning–Yeo turns the number of AP-conflicts into a budget on how large a hitting set must be. For a would-be counterexample the hitting set is oversized, so the budget demands a high conflict count. Comparing that demand to the absolute midpoint cap \(m\le n-2\) either (i) kills the size outright, or (ii) forces the graph to sit on a known edge floor (\(n-2\), \(n-3\), or \(n-4\)). Hitting the floor is required; it is not a construction.

---

## 7) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/conflict_density_table.json` | full \(n\le 500\) certificate rows |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | user-facing Ass1 append |
