---
cursor:
  subagentId: "bc-7ba7a23f-4967-53d0-9333-e695949c6b18"
---

# Phase XII Ass2 — Redundant-constraint / critical-edge audit

**Auditor:** worker `bc-7ba7a23f-4967-53d0-9333-e695949c6b18`  
**Task:** OL-58  
**Date:** 2026-12-02 (America/Chicago)

**Sources (context only; no OPL clone):**
- Ma–Tang, arXiv:2602.23282v2 — Lem 2.3–2.5, Lem 5.2, Thm 5.3 (HY \(17\tau\le 5n+3m\))
- Phase XI Ass1 conflict-density audit: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md`
- Minimal-CE jump/slack package (store lemmas): \(n\bmod 9\in\{1,2,4,6,8\}\), \(S_{\mathrm{CE}}\) table

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact integer / ceiling arithmetic only.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**. Bound \(\Delta\le 4\) on saturated CEs still permits leaves.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Henning–Yeo budgets hitting-set size against the number of AP-bolts. If you can unscrew \(q\) bolts **at once** without raising Sidon capacity, the same hitting-set budget must be paid by fewer bolts — so capacity gets a strictly better floor. In a would-be minimal counterexample that floor cannot rise past \(g(n)-1\), which caps how many bolts you may jointly unscrew: at most \(m-L\), where \(L\) is the Phase XI conflict-density edge floor. If the CE is already sitting exactly on \(L\) edges, you cannot unscrew even one: every edge is critical, and each critical edge has a witness Sidon-plus-one set that swallows all three of its vertices. Separately, deleting any single **vertex** in a min CE preserves capacity, and HY on the leftover forces \(\deg(v)\le m-L+4\); on a saturated CE this is \(\Delta\le 4\).

**Warning.** Being able to unscrew bolts one-at-a-time is not the same as unscrewing them together. The \(q\)-budget is joint.

---

## 1) Setup and definitions

Let \(H=(V,E)\) be a 3-uniform linear \(F_7\)-free hypergraph on \(n=|V|\) vertices with \(m=|E|\) edges (in particular: the AP-hypergraph of a \((4,5)\)-set). Write \(\alpha=\alpha(H)\), \(\tau=\tau(H)\), so \(\alpha+\tau=n\). Slack \(S:=9\alpha-5n\), hence \(\tau=(4n-S)/9\) exactly.

**Henning–Yeo / Ma–Tang Thm 5.3:**
\[
17\tau\le 5n+3m.
\]

**Edge deletion.** For \(F\subseteq E\), write \(H-F:=(V,E\setminus F)\). Edge-subhypergraphs of linear \(F_7\)-free 3-graphs remain linear and \(F_7\)-free, so HY applies to every \(H-F\).

**Vertex deletion.** For \(v\in V\), write \(H-v\) for the induced subhypergraph on \(V\setminus\{v\}\) (equivalently \(H(A\setminus\{v\})\) when \(H=H(A)\)). Induced subhypergraphs likewise inherit linearity and \(F_7\)-freeness.

### Definitions (critical / removable)

| Term | Meaning |
|---|---|
| \(e\) is **critical** | \(\alpha(H-e)=\alpha+1\) |
| \(e\) is **(individually) removable** | \(\alpha(H-e)=\alpha\) |
| \(F\) is **jointly removable** | \(\alpha(H-F)=\alpha\) |
| \(q_{\max}(H)\) | max \(\|F\|\) over jointly removable \(F\subseteq E\) |
| \(H_{\mathrm{crit}}\) | spanning subgraph of critical edges of \(H\) |

**Fact (individual vs joint) — `ESTABLISHED` as a distinction.**  
Every singleton \(\{e\}\) with \(e\) individually removable is a jointly removable set of size 1. The converse family fails in general: a set of individually removable edges need **not** be jointly removable. Hence
\[
\#\{\text{individually removable edges}\}
\]
can exceed \(q_{\max}(H)\). All \(q\)-budgets below are **joint**.

---

## 2) Redundant-constraint theorem — formal

### Theorem R (joint redundancy improves HY) — `ESTABLISHED`

Let \(F\subseteq E\) be jointly removable of size \(q=\|F\|\), i.e. \(\alpha(H-F)=\alpha\). Then \(\tau(H-F)=\tau\), and HY on \(H-F\) gives
\[
17\tau\le 5n+3(m-q).
\]
Equivalently
\[
\alpha\ge\frac{12n-3m+3q}{17}.
\]
If moreover \(m\le n-2\) (Ma–Tang Lem 2.4 for weak Sidon / \((4,5)\)), then
\[
12n-3m+3q\ge 12n-3(n-2)+3q=9n+6+3q,
\]
hence
\[
\alpha\ge\frac{9n+6+3q}{17}.
\]

*Proof.* Joint removability ⇒ \(\alpha(H-F)=\alpha\) ⇒ \(\tau(H-F)=n-\alpha=\tau\). Apply Thm 5.3 to \(H-F\) (still linear \(F_7\)-free, \(n\) verts, \(m-q\) edges): \(17\tau\le 5n+3(m-q)\). Rearrange:
\[
\tau\le\frac{5n+3(m-q)}{17}\implies\alpha=n-\tau\ge\frac{12n-3m+3q}{17}.
\]
The \(m\le n-2\) substitution is exact integer arithmetic as displayed. ∎

| Claim | Status |
|---|---|
| Jointly removable \(F\) size \(q\) ⇒ \(17\tau\le 5n+3(m-q)\) | **`ESTABLISHED`** |
| ⇒ \(\alpha\ge(12n-3m+3q)/17\) | **`ESTABLISHED`** |
| +\(m\le n-2\) ⇒ \(\alpha\ge(9n+6+3q)/17\) | **`ESTABLISHED`** |
| Same with “individually removable count” in place of \(q\) | **`REFUTED`** as a claim (joint≠individual) |

---

## 3) Minimal-CE budget: \(q\le m-L\)

### Setup (size-minimal CE)

Assume \(H=H(A)\) is a size-minimal counterexample to \(\alpha\ge g(n)=\lceil 5n/9\rceil\). Then \(n\bmod 9\in\{1,2,4,6,8\}\), \(\alpha=g(n)-1\), and \(S=S_{\mathrm{CE}}(n)\) with

| \(n\bmod 9\) | 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| \(S_{\mathrm{CE}}\) | \(-5\) | \(-1\) | \(-2\) | \(-3\) | \(-4\) |

Define the Phase XI conflict-density floor
\[
L=L(n):=\Bigl\lceil\frac{23n-17S}{27}\Bigr\rceil=\Bigl\lceil\frac{17\tau-5n}{3}\Bigr\rceil.
\]
HY on \(H\) forces \(m\ge L\). (Certificate: Phase XI Ass1 / `conflict_density_table.json`.)

### Theorem Q (joint-redundancy cap in a min CE) — `ESTABLISHED`

In a size-minimal CE with the notation above, every jointly removable \(F\) satisfies
\[
q=\|F\|\le m-L.
\]
In particular \(q_{\max}(H)\le m-L\).

*Proof.* Joint removability + Theorem R ⇒ \(17\tau\le 5n+3(m-q)\), i.e.
\[
m-q\ge\frac{17\tau-5n}{3}.
\]
Ceiling:
\[
m-q\ge\Bigl\lceil\frac{17\tau-5n}{3}\Bigr\rceil=L,
\]
so \(q\le m-L\). ∎

### Corollary (saturation ⇒ total edge-criticality) — `ESTABLISHED`

If \(m=L\), then \(q_{\max}=0\): **no** nonempty jointly removable set. Equivalently, every edge is critical.

*Proof.* Theorem Q with \(m=L\) forces \(q\le 0\). A single individually removable edge would be a jointly removable singleton. ∎

| Claim | Status |
|---|---|
| \(L=\lceil(23n-17S)/27\rceil\) as CE edge floor | **`ESTABLISHED`** (Phase XI Ass1; reused) |
| Min CE: \(q\le m-L\) for jointly removable \(F\) | **`ESTABLISHED`** |
| \(m=L\) ⇒ every edge critical | **`ESTABLISHED`** |
| \(m=L\) ⇒ CE exists | **not claimed**; existence **`INCOMPLETE`** |
| Individually removable count \(\le m-L\) | **not claimed** (false in general as an abstract hypergraph fact; in the saturated case both counts are 0) |

**Saturated survivors (necessary \(m=L=n-2\); existence open):** \(n\in\{20,22,35,37\}\) among jump residues (Phase XI Ass1). At those sizes every edge of a CE would be critical.

---

## 4) Witness MIS for a critical edge

### Theorem W (critical-edge witness) — `ESTABLISHED`

If \(e\in E\) is critical, then there exists an independent set \(I\) of \(H-e\) with \(\|I\|=\alpha+1\) such that:
1. \(e\subseteq I\) (all three vertices of \(e\) lie in \(I\));
2. \(I\) contains no edge of \(H\) other than \(e\) (equivalently: the only edge of \(H\) contained in \(I\) is \(e\)).

*Proof.* Criticality ⇒ \(\alpha(H-e)=\alpha+1\), so some \(I\subseteq V\) is independent in \(H-e\) with \(\|I\|=\alpha+1\). Then \(I\) is **not** independent in \(H\), so some edge of \(H\) is contained in \(I\). The only edge of \(H\) absent from \(H-e\) is \(e\), so that edge must be \(e\): hence \(e\subseteq I\). No other edge of \(H\) can lie in \(I\), else \(I\) would fail independence already in \(H-e\). ∎

**Size split.** \(\|I\setminus e\|=\alpha+1-3=\alpha-2\). So a critical edge is witnessed by an AP-free \((\alpha-2)\)-set that, together with the three points of \(e\), creates **exactly** the progression \(e\) and no other edge of \(H\).

| Claim | Status |
|---|---|
| Critical \(e\) ⇒ witness MIS of \(H-e\) size \(\alpha+1\) containing all three verts of \(e\), no other \(H\)-edge | **`ESTABLISHED`** |

---

## 5) Realizability implications (Ass3 start)

### 5.1 What HY-on-\(H-F\) does *not* require

\(H-F\) need not be the AP-hypergraph of any point set: deleted edges may still be geometric 3APs. Theorem R is purely combinatorial (HY on an abstract linear \(F_7\)-free 3-graph). No arithmetic realization of \(H-F\) is assumed or produced.

### 5.2 Critical spanning core \(H_{\mathrm{crit}}\) — sketch toward Ass3

**Definition.** \(H_{\mathrm{crit}}=(V,E_{\mathrm{crit}})\) where \(E_{\mathrm{crit}}=\{e\in E:e\text{ is critical in }H\}\).

**Immediate consequences — `ESTABLISHED`:**
- If \(m=L\), then \(H_{\mathrm{crit}}=H\) (Corollary, §3).
- Always \(q_{\max}(H)\le m-L\), so there exists a jointly removable \(F_\star\) of size \(q_{\max}\) with \(H_\star:=H-F_\star\) still satisfying \(\alpha(H_\star)=\alpha\) and \(m(H_\star)=m-q_{\max}\ge L\), and **every** edge of \(H_\star\) critical **relative to \(H_\star\)** (else it could join \(F_\star\)). Call any such \(H_\star\) an **\(\alpha\)-critical spanning core** (edge-minimal among spanning subgraphs with the same \(\alpha\)).

**Caveat — `ESTABLISHED` as a warning.** \(E\setminus E_{\mathrm{crit}}\) (individually removable edges of \(H\)) need not equal a maximum jointly removable set. So \(\|E_{\mathrm{crit}}\|\) may be strictly larger than \(m-q_{\max}\); the Ass3 object of primary use is an \(\alpha\)-critical core \(H_\star\), not necessarily \(H_{\mathrm{crit}}\) itself when \(m>L\).

### 5.3 Arithmetic pressure from witnesses (Ass3 sketch; not a ban)

Under an injective midpoint map \(\mu\) (forced for weak Sidon), each critical edge \(e\) supplies a witness set \(I_e\) of size \(\alpha+1\) containing \(e\) and no other edge. In an exact arithmetic realization, \(I_e\) is a point set with **exactly one** 3AP. Family \(\{I_e:e\in E_{\mathrm{crit}}\}\) is a design-like cover of the edge set by near-Sidon sets.

| Claim | Status |
|---|---|
| Saturated CE ⇒ \(H_{\mathrm{crit}}=H\); every edge has a unique-AP witness of size \(\alpha+1\) | **`ESTABLISHED`** (combinatorial); geometric classification **`INCOMPLETE`** |
| Witness family forbids CE at saturated sizes \(20,22,35,37\) | **not claimed** (`HYPOTHESIS` / Ass3–4 territory) |
| \(\alpha\)-critical core always has \(\ge L\) edges | **`ESTABLISHED`** |
| \(H_{\mathrm{crit}}\) itself always has \(\ge L\) edges | **`INCOMPLETE`** (needs joint=individual or a separate argument) |

---

## 6) Ass5 sketch — global max-degree via \(H-v\) density

### Lemma V (vertex deletion preserves \(\alpha\) in a min CE) — `ESTABLISHED`

In a size-minimal CE on a jump residue, \(\alpha(H-v)=\alpha\) for every vertex \(v\).

*Proof.* Always \(\alpha(H-v)\le\alpha\). Minimality on the \((4,5)\)-set \(A\setminus\{v\}\) gives \(\alpha(H-v)\ge g(n-1)\). Jump residues satisfy \(g(n)=g(n-1)+1\), and \(\alpha=g(n)-1\), so \(g(n-1)=\alpha\). Hence \(\alpha(H-v)=\alpha\). ∎

### Theorem D (degree bound from \(\alpha\)-preserving vertex deletion) — `ESTABLISHED`

Suppose \(\alpha(H-v)=\alpha\). Let \(d=\deg(v)\) and \(L=\lceil(23n-17S)/27\rceil\) computed from \((n,\alpha)\) (equivalently from \((n,S)\)). Then
\[
m-d\ge L-4,\qquad\text{i.e.}\qquad d\le m-L+4.
\]
In particular, if \(m=L\) (saturated), then \(d\le 4\).

*Proof.* \(\alpha(H-v)=\alpha\) ⇒ \(\tau(H-v)=\tau-1\), \(n'=n-1\), \(m'=m-d\), and
\[
S':=9\alpha-5(n-1)=S+5.
\]
HY on \(H-v\):
\[
17(\tau-1)\le 5(n-1)+3(m-d).
\]
Equivalently \(m-d\ge(17\tau-5n-12)/3=(17\tau-5n)/3-4\). Ceiling with integer shift:
\[
\Bigl\lceil x-4\Bigr\rceil=\lceil x\rceil-4\qquad(x=(17\tau-5n)/3),
\]
so \(m-d\ge L-4\).  

Via slack: \(L'=\lceil(23(n-1)-17S')/27\rceil=\lceil(23n-17S)/27-4\rceil=L-4\), same bound. ∎

### Corollary (min-CE max-degree) — `ESTABLISHED`

In a size-minimal CE, \(\Delta(H)\le m-L+4\). If \(m=L\), then \(\Delta\le 4\).

*Proof.* Lemma V + Theorem D at every vertex. ∎

**Exact checks (scripted, jump \(n<200\)):** \(\lceil x-4\rceil=\lceil x\rceil-4\) holds for all CE floors; \(L' = L-4\) identically; saturated list \(\{20,22,35,37\}\) forces \(\Delta\le 4\); at \(n=29\) with \(m=n-2=27\), \(L=26\) gives \(\Delta\le 5\).

| Claim | Status |
|---|---|
| Min CE ⇒ \(\alpha(H-v)=\alpha\) ∀\(v\) | **`ESTABLISHED`** |
| \(\alpha(H-v)=\alpha\) ⇒ \(\deg(v)\le m-L+4\) | **`ESTABLISHED`** |
| Saturated \(m=L\) ⇒ \(\Delta\le 4\) | **`ESTABLISHED`** |
| \(\Delta\le 4\) forbids deg-1 / finishes OL-46 | **not claimed** — still allows \(\delta=1\); OL-46/47 **preserved** |
| \(\Delta\le 4\) ⇒ CE nonexistence at \(20,22,35,37\) | **not claimed** |

---

## 7) What this does *not* do

1. Does not prove \(\alpha\ge g(n)\) or strict \(5/9\).
2. Does not ban deg-1 vertices (OL-46/47 preserved); \(\Delta\le 4\) is compatible with leaves.
3. Does not upgrade saturation \(m=L\) into existence or nonexistence of a CE.
4. Does not treat the count of individually removable edges as a HY credit — only jointly removable \(q\).
5. Does not depend on OPL formalizations.
6. Ass3 geometric classification of witness families and Ass4 redundancy-dichotomy / universal-constant improvement remain open follow-ons.

---

## 8) Ass3 / Ass5 handoff (started, clear)

| Ass | Seed from this audit | Next pressure |
|---|---|---|
| **Ass3** | \(\alpha\)-critical spanning core \(H_\star\) with \(\ge L\) edges; at \(m=L\), \(H_{\mathrm{crit}}=H\) with witness MIS per edge | Classify unique-AP witnesses under MidInj; ask whether the witness design is realizable at saturated sizes |
| **Ass5** | \(\Delta\le m-L+4\); saturated ⇒ \(\Delta\le 4\) | Combine with leaf-partner / stabbing packages; still does **not** close OL-46 by itself |
| **Ass4** (not started here) | Large joint \(q\) raises \((9n+6+3q)/17\) past \(g(n)-1\) | Redundancy dichotomy: either \(q\) large enough to kill CE, or core is edge-critical with \(\Delta\) bounds |

---

## 9) Verdict table (Ass2)

| ID | Statement | Status |
|---|---|---|
| R.1 | Jointly removable \(F\) size \(q\) ⇒ \(17\tau\le 5n+3(m-q)\) | **`ESTABLISHED`** |
| R.2 | ⇒ \(\alpha\ge(12n-3m+3q)/17\) | **`ESTABLISHED`** |
| R.3 | +\(m\le n-2\) ⇒ \(\alpha\ge(9n+6+3q)/17\) | **`ESTABLISHED`** |
| R.4 | Min CE: \(q\le m-L\) with \(L=\lceil(23n-17S)/27\rceil\) | **`ESTABLISHED`** |
| R.5 | \(m=L\) ⇒ every edge critical | **`ESTABLISHED`** |
| R.6 | Critical \(e\) ⇒ witness MIS size \(\alpha+1\) containing all three verts of \(e\), no other \(H\)-edge | **`ESTABLISHED`** |
| R.7 | Individually removable ≠ jointly removable (as budgeting principles) | **`ESTABLISHED`** |
| R.8 | Saturated CE ⇒ \(H_{\mathrm{crit}}=H\); \(\alpha\)-critical core has \(\ge L\) edges | **`ESTABLISHED`** |
| R.9 | Witness design forbids saturated CEs | **`INCOMPLETE`** / Ass3 |
| D.1 | Min CE ⇒ \(\alpha(H-v)=\alpha\) ∀\(v\) | **`ESTABLISHED`** |
| D.2 | \(\alpha(H-v)=\alpha\) ⇒ \(\deg\le m-L+4\); \(m=L\) ⇒ \(\Delta\le 4\) | **`ESTABLISHED`** |
| D.3 | \(\Delta\le 4\) finishes OL-46/47 or bans deg-1 | **not claimed** (`INCOMPLETE` preserved) |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** (this audit) |

---

## 10) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-redundant-constraint-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase12-session-report.md` | user-facing Ass2 append |
