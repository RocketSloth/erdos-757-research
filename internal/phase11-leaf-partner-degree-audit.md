---
cursor:
  subagentId: "bc-bfc0e278-a728-53ae-8aa1-15d0bee1a1e5"
---

# Phase XI Ass5 — Size-20 leaf partner degree bounds

**Auditor:** worker `bc-bfc0e278-a728-53ae-8aa1-15d0bee1a1e5`  
**Task:** OL-54  
**Date:** 2026-12-02 (America/Chicago)

**Sources (context; no OPL clone):**
- Ma–Tang, arXiv:2602.23282v2 — Lem 2.4 (\(m\le n-2\)), Lem 2.5 (linear), Lem 5.2 (\(F_7\)-free), Thm 5.3 (HY \(17\tau\le 5n+3m\))
- Store: Phase XI Ass1 conflict-density audit; Phase X T7 / RTC; Phase VIII T5/T6; Ass1 single-pair arithmetic
- Certificate: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/leaf_partner_degree_table.json`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used for verdicts. Exact integer / ceiling arithmetic only.

**Preserved:** OL-46/47 — multi-pair Conjecture B for \(t\ge 2\) and full \(\delta\ge 2\) in every size-minimal CE remain **`INCOMPLETE`**. This audit closes deg-1 at \(n=20\) only; it does **not** claim \(\delta\ge 2\) for all residue-\(2\) sizes.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| L1 | \(n=20\), size-min CE, deg-1 \(x\): \(T_y,T_z\) tight with \(18\) verts / \(\alpha=10\) | **`ESTABLISHED`** |
| L2 | HY on \(T_y\) (resp. \(T_z\)): \(m(T)\ge 16\) | **`ESTABLISHED`** |
| L3 | Edge partition: \(m(H)=m(T_y)+\deg(y)=m(T_z)+\deg(z)\) | **`ESTABLISHED`** |
| L4 | Midpoint cap \(m(H)\le 18\) ⇒ \(\deg(y),\deg(z)\le 2\) | **`ESTABLISHED`** |
| L5 | No two-leaf pendant + blocking ⇒ \(\deg(y),\deg(z)\ge 2\) ⇒ both **exactly** \(2\) | **`ESTABLISHED`** |
| L6 | Single-pair cover (\(r=1\)) banned in size-min CE (re-audited) | **`ESTABLISHED`** |
| L7 | Dual stabbing ⇒ \(r_y,r_z\ge 2\) ⇒ \(\deg(y),\deg(z)\ge 3\) | **`ESTABLISHED`** |
| L8 | L4+L7 contradict ⇒ **no deg-1 at \(n=20\)** | **`ESTABLISHED`** |
| L9 | General \(n=9k+2\): \(\deg(y),\deg(z)\le\lfloor 4k/3\rfloor\) | **`ESTABLISHED`** |
| L10 | Same contradiction for all \(k\) with \(\lfloor 4k/3\rfloor<3\) (i.e. \(k\in\{1,2\}\)) | **`ESTABLISHED`** |
| L11 | Deg-1 ban at residue \(2\) for \(k\ge 3\) (\(n=29,38,\ldots\)) via this budget | **`INCOMPLETE`** (bound allows \(\deg\ge 3\)) |
| L12 | OL-46/47 multi-pair / full \(\delta\ge 2\) | **`PRESERVED`** (`INCOMPLETE`) |

**Bottom line.** At size \(20\), Henning–Yeo on the T7 twin tight cores pins each leaf-partner degree at most \(2\); dual stabbing after single-pair exclusion demands at least \(3\). Deg-1 dies at \(20\) without multi-pair Lemmas A/B. For \(k\ge 3\) the same argument only yields \(\deg\le\lfloor 4k/3\rfloor\), compatible with multi-pair covers — seek other kills; do not inflate OL-46/47.

---

## 0) Setup

\(g(n)=\lceil 5n/9\rceil\). \(H=H(A)\) for a \((4,5)\)-set \(A\): linear, \(F_7\)-free, midpoint-injective (\(m(H)\le n-2\) for \(n\ge 2\)).

Size-minimal CE: \(\alpha(H)=g(n)-1\); every proper nonempty induced AP-subhypergraph obeys \(\alpha\ge g(\cdot)\). Surviving residues \(\{1,2,4,6,8\}\).

**Standing facts used (store-audited; not reopened as theorems):**
- T5: deg-1 only possible at \(n\equiv 2\pmod 9\) (`ESTABLISHED`).
- T6 / Lemma 5: no shared-hub double leaf; no two-leaf pendant (`ESTABLISHED`).
- T7: under deg-1 \(x\) with edge \(\{x,y,z\}\) at \(n=9k+2\), both \(T_y:=H-\{x,y\}\) and \(T_z:=H-\{x,z\}\) are tight: \(\alpha=5k\) on \(9k\) verts (`ESTABLISHED`).
- Ass1 / RTC: \(I=V\setminus\{x,y,z\}\) has \(\|I\|=9k-1\), \(\alpha(I)=5k\); partners essential in \(H-x\); dual stabbing matchings \(M_y,M_z\) of interior opposite pairs (`ESTABLISHED` equivalence).

**HY engine (Ma–Tang Thm 5.3):** for linear \(F_7\)-free \(3\)-uniform \(G\),
\[
17\tau(G)\le 5\|V(G)\|+3m(G).
\]
Induced subgraphs of \(H(A)\) inherit linearity and \(F_7\)-freeness, so HY applies to \(T_y\) and \(T_z\).

---

## 1) Twin cores at \(n=20\) — `ESTABLISHED` (L1)

Here \(k=2\): \(n=20\), \(g(20)=12\), CE \(\alpha=11\).

T7 with \(k=2\): \(T_y\) and \(T_z\) each have \(18\) vertices and \(\alpha=10\) (slack \(0\)). Exact:
\[
g(18)=10,\qquad 9\cdot 10-5\cdot 18=0,\qquad \tau(T_y)=\tau(T_z)=8.
\]

| Claim | Status |
|---|---|
| \(T_y,T_z\) tight \(18/10\) under deg-1 hypothesis | **`ESTABLISHED`** |

---

## 2) HY floor on each twin core — `ESTABLISHED` (L2)

Apply HY to \(T:=T_y\) (symmetrically \(T_z\)):
\[
17\cdot 8=136\le 5\cdot 18+3m(T)=90+3m(T)\implies 3m(T)\ge 46\implies m(T)\ge\Bigl\lceil\frac{46}{3}\Bigr\rceil=16.
\]
Check sharpness: \(5\cdot 18+3\cdot 15=135<136\), so \(m=15\) is impossible; \(m=16\) gives \(138\ge 136\).

| Claim \(m(T_y),m(T_z)\ge 16\) | **`ESTABLISHED`** |
|---|---|

---

## 3) Edge partition — `ESTABLISHED` (L3)

**Claim.** \(m(H)=m(T_y)+\deg(y)=m(T_z)+\deg(z)\).

*Proof.* Vertex set of \(T_y\) is \(I\cup\{z\}\). Edges of \(H\) partition as:
1. edges contained in \(I\cup\{z\}\) — exactly the edges of \(T_y\);
2. edges containing \(y\) — exactly \(\deg(y)\) many.

No other edges: the unique \(x\)-edge is the leaf \(\{x,y,z\}\), which contains \(y\), so it sits in (2). An edge cannot both contain \(y\) and lie in \(T_y\). ∎

(Ass1/linearity also forbids a boundary edge \(\{y,z,w\}\) sharing two vertices with the leaf; all non-leaf \(y\)-edges have opposite pairs in \(I\).)

| Edge partition | **`ESTABLISHED`** |
|---|---|

---

## 4) Partner degree upper bound at \(n=20\) — `ESTABLISHED` (L4)

Ma–Tang Lem 2.4: \(m(H)\le n-2=18\). Combine with §2–§3:
\[
\deg(y)=m(H)-m(T_y)\le 18-16=2.
\]
Symmetrically \(\deg(z)\le 2\).

Moreover Ass1 density (Phase XI Ass1) forces \(m(H)\ge 18\) at a size-20 CE, so \(m(H)=18\) exactly. Then \(\deg(y)=18-m(T_y)\) with \(m(T_y)\ge 16\) still yields \(\deg(y)\le 2\), and equality \(\deg(y)=2\) forces \(m(T_y)=16\) (HY-saturated core).

| \(\deg(y),\deg(z)\le 2\) at \(n=20\) | **`ESTABLISHED`** |
|---|---|

---

## 5) Matching lower bound: no pendant + blocking — `ESTABLISHED` (L5)

- **Two-leaf pendant (Lemma 5):** \(\deg(x)=\deg(y)=1\) on \(\{x,y,z\}\) is forbidden. Hence \(\deg(y)\ge 2\), and symmetrically \(\deg(z)\ge 2\).
- **Blocking / RTC:** every MIS of \(I\) is \(y\)-blocked, so \(y\) has at least one interior edge into \(I\), giving the same \(\deg(y)\ge 2\).

With §4: \(\deg(y)=\deg(z)=2\) exactly under a deg-1 hypothesis at \(n=20\).

| Exact degree \(2\) for both partners | **`ESTABLISHED`** (under deg-1 hyp.) |
|---|---|

---

## 6) Independent re-audit: single-pair exclusion — `ESTABLISHED` (L6)

**Do not inherit prior labels.** Re-derive from size-minimality + stabbing only.

**Lemma (single-pair tax).** Let \(\|I\|=9k-1\), \(\alpha(I)=5k\), and suppose a single opposite pair \(P\subset I\) lies in every MIS of \(I\). Then in a size-minimal CE,
\[
\alpha(I\setminus P)\le 5k-2 < g(9k-3)=5k-1,
\]
contradiction.

*Proof of the upper bound.* Let \(a=5k\). Every MIS of \(I\) contains both points of \(P\), so no independent set of size \(a\) lives in \(I\setminus P\): \(\alpha(I\setminus P)\le a-1\).

Suppose equality \(\alpha(I\setminus P)=a-1\), and let \(J\) be a MIS of \(I\setminus P\). Then \(J\) is independent in \(I\) of size \(a-1\). Since \(\alpha(I)=a\), some vertex of \(I\setminus J\) joins \(J\). Maximality of \(J\) inside \(I\setminus P\) forbids any join from \(I\setminus P\), so the join is a point \(p\in P\). Thus \(J\cup\{p\}\) is a MIS of \(I\) containing only one point of \(P\), contradicting that every MIS contains the full pair. Hence \(\alpha(I\setminus P)\le a-2\).

*Ceiling.* \(|I\setminus P|=9k-3\). Exact identity (verified \(k=1..40\)): \(g(9k-3)=5k-1=a-1\). Size-minimality ⇒ \(\alpha(I\setminus P)\ge g(9k-3)=a-1\), contradicting \(\le a-2\). ∎

**Specialization \(k=2\):** \(|I|=17\), \(a=10\), residual on \(15\) verts has \(g(15)=9\), but single-pair forces \(\alpha\le 8\).

| Single-pair cover banned in size-min CE, all \(k\ge 1\) | **`ESTABLISHED`** (re-audited) |
|---|---|

---

## 7) Dual stabbing ⇒ degree \(\ge 3\) — `ESTABLISHED` (L7)

From RTC / Ass1 (C): \(M_y\) is a matching of interior opposite pairs stabbing every MIS of \(I\), and \(\deg(y)=1+r_y\) (leaf + \(r_y\) interior edges into \(I\); no \(\{y,z,w\}\) by linearity with the leaf).

Single-pair exclusion ⇒ \(r_y\neq 1\). Blocking ⇒ \(r_y\ge 1\). Therefore \(r_y\ge 2\), hence
\[
\deg(y)\ge 1+2=3.
\]
Symmetrically \(\deg(z)\ge 3\).

| Multi-pair cover forced ⇒ partner deg \(\ge 3\) | **`ESTABLISHED`** |
|---|---|

---

## 8) Kill deg-1 at \(n=20\) — `ESTABLISHED` (L8)

Under a size-min CE with deg-1 \(x\) at \(n=20\):
- §4–§5 ⇒ \(\deg(y)=\deg(z)=2\);
- §6–§7 ⇒ \(\deg(y),\deg(z)\ge 3\).

Contradiction. Therefore **no deg-1 vertex exists in a size-minimal CE at \(n=20\)**.

**Route note.** This kill uses HY on T7 cores + midpoint cap + single-pair exclusion + dual stabbing degree count. It does **not** use multi-pair Lemmas A/B (OL-46/47). Those gaps stay open for larger \(k\).

| No deg-1 at \(n=20\) | **`ESTABLISHED`** |
|---|---|

---

## 9) General bound \(\deg\le\lfloor 4k/3\rfloor\) — `ESTABLISHED` (L9)

Let \(n=9k+2\), deg-1 \(x\), partners \(y,z\). T7: each twin core \(T\) has \(9k\) verts, \(\alpha=5k\), \(\tau=4k\).

HY:
\[
17\cdot 4k\le 5\cdot 9k+3m(T)\implies 68k\le 45k+3m(T)\implies m(T)\ge\Bigl\lceil\frac{23k}{3}\Bigr\rceil.
\]
Midpoint cap: \(m(H)\le n-2=9k\). Edge partition:
\[
\deg(y)=m(H)-m(T_y)\le 9k-\Bigl\lceil\frac{23k}{3}\Bigr\rceil.
\]
Exact identity (all \(k\ge 1\)):
\[
9k-\Bigl\lceil\frac{23k}{3}\Bigr\rceil=2k-\Bigl\lceil\frac{2k}{3}\Bigr\rceil=\Bigl\lfloor\frac{4k}{3}\Bigr\rfloor.
\]
Symmetrically \(\deg(z)\le\lfloor 4k/3\rfloor\).

Certificate rows \(k\le 40\): `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/leaf_partner_degree_table.json`. Each row also checks HY sharpness \(17\tau\le 5\cdot 9k+3m_{\min}\) and failure at \(m_{\min}-1\).

| General partner deg upper bound | **`ESTABLISHED`** |
|---|---|

### 9.1 Interaction with dual stabbing / single-pair

| \(k\) | \(n\) | \(\lfloor 4k/3\rfloor\) | vs forced \(\deg\ge 3\) |
|---|---|---|---|
| \(1\) | \(11\) | \(1\) | contradicts even pendant \(\deg\ge 2\) (also HY ambient impossible) |
| \(2\) | \(20\) | \(2\) | contradicts \(\deg\ge 3\) — **kill** (§8) |
| \(3\) | \(29\) | \(4\) | allows \(3\le\deg\le 4\) |
| \(4\) | \(38\) | \(5\) | allows multi-pair |
| \(\ge 3\) | \(9k+2\) | \(\ge 4\) | **no** degree-budget kill |

So the HY+stabbing contradiction closes deg-1 precisely at \(k\in\{1,2\}\). For \(k\ge 3\), preserve \(\deg\le\lfloor 4k/3\rfloor\) and seek alternatives (multi-pair B, anchor rigidity, Ass4 bridges, etc.).

| Deg-1 ban for all residue-\(2\) CE via this budget | **`INCOMPLETE`** |
|---|---|

---

## 10) What this does *not* do

1. Does not prove multi-pair Conjecture B (OL-47 preserved).
2. Does not prove \(\delta\ge 2\) in every size-minimal CE (OL-46 preserved) — open for \(n=29,38,\ldots\).
3. Does not claim \(\deg\le 2\) at those larger sizes; the bound loosens as \(\lfloor 4k/3\rfloor\).
4. Does not depend on OPL formalizations or empty computational search.

---

## 11) Plain-language summary

At size \(20\), a lonely point forces two overlapping “exact \(5/9\)” pieces of size \(18\). Henning–Yeo says each of those pieces needs at least \(16\) conflicts. The whole graph has at most \(18\) midpoints, and every conflict through a partner is *outside* that partner’s exact piece — so each partner can sit in at most \(2\) triples. But the blocker tax cannot be a single triple (that would leave a \(15\)-point subset under the ceiling), so each partner needs at least two interior triples plus the leaf — degree at least \(3\). Two versus three: impossible. Lonely points die at \(20\). At larger awkward sizes the same counting only caps partner degree by \(\lfloor 4k/3\rfloor\), which is big enough for multi-triple taxes, so the general lonely-point ban stays open.

---

## 12) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-leaf-partner-degree-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/leaf_partner_degree_table.json` | \(k\le 40\) bound certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | user-facing Ass5 append |
