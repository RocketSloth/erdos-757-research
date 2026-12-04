---
cursor:
  subagentId: "bc-3dfdb08c-b750-5d32-890d-e8e43d91f534"
---

# Phase XIII Ass6 — Source-component packing audit

**Auditor:** worker `bc-3dfdb08c-b750-5d32-890d-e8e43d91f534`  
**Task:** OL-66 (Ass6)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- Digraph \(D\) / Ass6–7: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-source-threecycle-audit.md`
- Larger SCCs / Ass8: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-larger-scc-reductions.md`
- Deletion-restoration budget: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md`
- Combined potential: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md`
- Edge-critical twins: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-edge-deletion-realizability-audit.md`

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass6-packing.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass6_packing.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact integer / ceiling arithmetic only.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Phase XII already forbids tiny source midpoint-knots (directed 3-cycles and 4-cycles) on sizes \(n\equiv 1,6,8\pmod 9\). Ass6 asks what happens when several such knots sit in the same minimal counterexample and **share hinges** on the outside.

The Phase IX deletion-restoration machine turns that into arithmetic: delete a cover \(D\) of every bolt through a restore set \(R\), put \(R\) back into a Sidon set of the leftover, and check the tax \(4|R|-5|D|\) against the global slack account \(S_{\mathrm{CE}}\). Spotlight tax:
\[
4\cdot 4-5\cdot 3=1.
\]
That is exactly “restore four midpoints of a source \(C_4\), delete its three distinct external partners.” Budget \(+1\) overdraws every CE residue (even the hardest \(S=-1\) at residue \(2\)), and the ceiling identity \(g(n-7)+4=g(n)\) makes the kill exact — **whenever that compressed-boundary \(C_4\) is present**.

Same story for two source \(C_3\)s that share two or more partners: budget \(\ge +4\), kills all residues. Disjoint packs, or a lone source \(C_3\), do **not** kill residues \(\{2,4\}\). Uncompressed source \(C_4\) with four distinct partners only adds a residue-\(1\) kill on top of Ass8’s isolation ban; \(\{2,4\}\) stay open for that cut.

Packing therefore strengthens the **compressed-boundary** filter, but does **not** force every min CE to carry such an overlap, and does **not** raise the unconditional Sidon floor past existing HY / potential work. Lonely-point / multi-pair gaps stay open.

---

## 1) Setup

Digraph \(D\): midpoint \(\to\) its two endpoints (Phase XII Ass6 Facts 1–6, **`ESTABLISHED`**). Source midpoint-SCC \(C\): the only edges meeting \(C\) are \(\{e_v:v\in C\}\).

Size-minimal CE: \(n\bmod 9\in\{1,2,4,6,8\}\), \(\alpha=g(n)-1\),
\[
S_{\mathrm{CE}}\in\{-5,-1,-2,-3,-4\}
\]
on those residues (Phase IX / XI; recomputed in cert).

**Phase IX Ass3 (reuse).** If \(R\cap D=\emptyset\) and every edge meeting \(R\) also meets \(D\), then
\[
\alpha(H)\ge g(n-|R|-|D|)+|R|,
\]
hence the necessary budget test
\[
4|R|-5|D|\;\le\; S_{\mathrm{CE}}.
\]
Exact kill ⇔ \(g(n-r-d)+r\ge g(n)\).

**Already banned (Phase XII).** Source directed \(C_3\) and source directed \(C_4\) (isolation / essential-partner) on \(\{1,6,8\}\). Probe residues \(\{2,4\}\) open for those cuts.

---

## 2) Partner-hitting restoration for a source directed cycle

### Lemma P1 — hit-condition via external partners — `ESTABLISHED`

Let \(C=\{X_0,\dots,X_{k-1}\}\) be a source SCC that is a directed \(k\)-cycle with external partners \(A_0,\dots,A_{k-1}\) and edges
\[
e_i=\{X_i,X_{i+1},A_i\}
\]
(indices mod \(k\)). Let \(P=\{A_0,\dots,A_{k-1}\}\) (set of **distinct** partners). Take
\[
R:=C,\qquad D:=P.
\]
Every edge meeting \(R\) is some \(e_i\) (Fact 6), and \(e_i\cap D\ni A_i\). Hence the Phase IX hit-condition holds, and
\[
\alpha(H)\;\ge\; g\bigl(n-k-|P|\bigr)+k.
\]

### Lemma P2 — partner lower bound and budget — `ESTABLISHED`

Linearity forces adjacent partners distinct, so the partner-conflict graph contains \(C_k\) and
\[
|P|\;\ge\;\chi(C_k)=\begin{cases}2&k\text{ even},\\3&k\text{ odd}.\end{cases}
\]
Also \(|P|\le k\). The restoration budget is
\[
B(k,|P|)=4k-5|P|.
\]
Fewer distinct partners (boundary compression) **raises** the budget.

| \(k\) | \(|P|_{\min}\) | \(B(k,|P|_{\min})\) | \(B(k,k)\) |
|---:|---:|---:|---:|
| 3 | 3 | \(-3\) | \(-3\) |
| 4 | 2 | \(+6\) | \(-4\) |
| 5 | 3 | \(+5\) | \(-5\) |
| 6 | 2 | \(+14\) | \(-6\) |

---

## 3) Spotlight budget \(4\cdot 4-5\cdot 3=1\)

### Theorem P3 — \((r,d)=(4,3)\) kills every CE residue — `ESTABLISHED`

For \(r=4\), \(d=3\):
- fractional tax \(B=+1>S_{\mathrm{CE}}\) on all of \(\{1,2,4,6,8\}\);
- exact identity (certified, \(200\) values per residue class)
  \[
  g(n-7)+4=g(n)\qquad\text{for all }n\not\equiv 0\pmod 9
  \]
  (and \(g(n-7)+4=g(n)+1\) when \(n\equiv 0\)).

Hence any justified \((R,D)\) of size \((4,3)\) forbids a size-minimal CE on **every** jump residue, including residue \(2\).

### Corollary P4 — source \(C_4\) with \(|P|\le 3\) — `ESTABLISHED`

A source directed \(C_4\) with \(2\) or \(3\) distinct partners realises P1 with \((r,d)=(4,|P|)\). Budgets \(+6\) or \(+1\); both exact-kill all CE residues (cert: gaps \(\le 0\) everywhere). Combinatorial types exist:
- \(|P|=2\): alternating partners \(A,B,A,B\) (linearity OK; nonadjacent edges share a partner);
- \(|P|=3\): pattern \(A,B,A,C\) with adjacent partners distinct.

**Strengthening vs Ass8.** Ass8’s isolation cut banned source \(C_4\) only on \(\{1,6,8\}\). Partner-compressed restoration bans the same knots on \(\{2,4\}\) as well — **when** \(|P|\le 3\).

### Probe P5 — uncompressed source \(C_4\) (\(|P|=4\)) — `INCOMPLETE` on \(\{2,4\}\)

With four distinct partners, \((r,d)=(4,4)\), budget \(-4\):
- fractionally survives \(\{2,4,6,8\}\); exact gaps \(+1\) there (no kill);
- kills residue \(1\) (budget \(-4>S=-5\), gap \(0\)).

Ass8 isolation still bans \(|P|=4\) source \(C_4\) on \(\{1,6,8\}\). **Remaining open pocket for source directed \(C_4\):** uncompressed \(|P|=4\) at \(n\equiv 2,4\pmod 9\).

---

## 4) Packing several source components with shared boundaries

Source midpoint-SCCs are vertex-disjoint. Their **external partner sets** may overlap.

### Lemma P6 — two source \(C_3\)s — `ESTABLISHED` (catalog)

Let \(C,C'\) be distinct source directed \(3\)-cycles with partner sets \(P,P'\), and set \(R=C\cup C'\), \(D=P\cup P'\). Hit-condition holds by Fact 6 on each component. Write \(s=|P\cap P'|\) (shared partners). Then \(|D|=6-s\) and budget \(4\cdot 6-5(6-s)=5s-6\):

| Shared partners \(s\) | \((r,d)\) | budget | Exact kill on CE residues |
|---:|---|---:|---|
| \(0\) (disjoint) | \((6,6)\) | \(-6\) | **none** |
| \(1\) | \((6,5)\) | \(-1\) | \(\{1,4,6,8\}\); **misses \(2\)** (gap \(+1\)) |
| \(2\) | \((6,4)\) | \(+4\) | **all** incl. \(\{2,4\}\) |
| \(3\) | \((6,3)\) | \(+9\) | **all** |

Linearity permits \(s\in\{1,2,3\}\) with midpoints disjoint and partners outside both SCCs (edges meet in a single shared partner). Both condensations remain sources.

**On \(\{1,6,8\}\):** each individual source \(C_3\) is already impossible (Ass7), so the pack is vacuous there.

**On \(\{2,4\}\):** a single source \(C_3\) survives Ass7; disjoint packs and \(s=1\) packs do not kill residue \(2\); \(s\ge 2\) would kill — presence not forced.

### Lemma P7 — singleton source midpoints are leaves — `ESTABLISHED`

A source SCC of size \(1\) inside \(\mathrm{im}\,\mu\) has no incoming arc, hence is not an endpoint of any other edge, hence has degree \(1\). Packing those is pack-T5: budget \(-t\), never kills residue \(2\) (Phase IX).

### Forced overlap? — `INCOMPLETE` / `REFUTED` as automatic

Nothing in the condensation DAG, Ass7 essential-partner ledger, or Ass8 isolation forces two surviving source \(C_3\)s on residue \(2\) to share two partners, nor forces a source \(C_4\) to compress below four partners. Overlap is a **conditional weapon**, same genre as Phase IX Ass4’s bridging \(w\).

---

## 5) Closed / chorded blocks (no external compression)

For a closed midpoint block (\(e_{\mathrm{ext}}=0\)), every gadget edge lies inside \(C\). Partner-hitting with \(D\subseteq V\setminus C\) is impossible. The natural \((R,D)\) uses an isolation set \(R\subset C\) of size \(\lfloor k/2\rfloor\) and \(D=C\setminus R\):

| \(k\) | \((r,d)\) | budget | Exact kill |
|---:|---|---:|---|
| \(4\) | \((2,2)\) | \(-2\) | \(\{1,6,8\}\); miss \(\{2,4\}\) |
| \(6\) | \((3,3)\) | \(-3\) | \(\{1,8\}\); miss \(\{2,4,6\}\) |

Matches Ass8’s isolation residue pattern; **no** new \(\{2,4\}\) kill from packing closed blocks alone.

---

## 6) Relation to combined potential / \(\alpha\) floors

Ass3 potential \(P=p+e(X)-4t+q\) needs a uniform density \(P/n>1/3000\) to beat \(9001/17000\). Source-component packs supply sporadic \((R,D)\) contradictions inside min CEs; they do **not** produce a positive-density credit available in every \((4,5)\)-set (many hosts have only singleton / DAG sources). 

| Claim | Status |
|---|---|
| Packing improves unconditional \(c_*>9/17\) | **`INCOMPLETE`** |
| Packing forces contradiction in **every** min CE | **`REFUTED`** / none found |
| Packing forbids compressed source \(C_4\) (\(|P|\le 3\)) in every min CE | **`ESTABLISHED`** |
| Packing forbids all source \(C_4\) incl. \(|P|=4\) at \(\{2,4\}\) | **`INCOMPLETE`** |

Edge-critical twins (Ass1–2) may be assumed WLOG; they do not create partner compression.

---

## 7) What this does *not* do

1. Does not ban uncompressed source \(C_4\) (\(|P|=4\)) at \(n\equiv 2,4\pmod 9\).
2. Does not ban lone / disjointly packed source \(C_3\)s at \(n\equiv 2,4\pmod 9\).
3. Does not force partner-sharing between distinct source SCCs.
4. Does not finish deg-1 / OL-46/47 / strict \(5/9\).
5. Does not raise the universal HY / potential constant by itself.

---

## 8) Scoreboard

| ID | Claim | Status |
|---|---|---|
| P.1 | Source directed cycle: \(R=C\), \(D=P\) satisfies hit-condition | **`ESTABLISHED`** |
| P.2 | Budget \(4k-5\|P\|\); \(\|P\|\ge\chi(C_k)\) | **`ESTABLISHED`** |
| P.3 | Budget \(4\cdot 4-5\cdot 3=1\) exact-kills all CE residues | **`ESTABLISHED`** |
| P.4 | Source \(C_4\) with \(\|P\|\le 3\) impossible in every min CE | **`ESTABLISHED`** |
| P.5 | Same ban for \(\|P\|=4\) at residues \(\{2,4\}\) | **`INCOMPLETE`** |
| P.6 | Two source \(C_3\)s, \(s\ge 2\) shared partners ⇒ all-residue kill | **`ESTABLISHED`** (conditional) |
| P.7 | \(s\ge 2\) (or \(C_4\) compression) forced in every relevant CE | **`INCOMPLETE`** |
| P.8 | Unconditional \(\alpha\) / constant improvement from packing | **`INCOMPLETE`** |
| P.9 | Packing alone contradicts every min CE | **`REFUTED`** |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 9) OL-46/47 preservation checklist

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / deg-1 ban at residue 2 | **`INCOMPLETE`** (untouched; pack-T5 still fails) |
| Multi-pair Conjecture B, \(t\ge 2\) | **`INCOMPLETE`** (untouched) |
| Strict \(9\alpha>5n\) | **`INCOMPLETE`** (untouched) |
| New CE filters (compressed \(C_4\); heavy \(C_3\) overlap) | residue / config filters only; do not close OL-46/47 |

---

## 10) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-source-packing-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass6-packing.json` | exact budget / gap certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass6_packing.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing Ass6 append |
