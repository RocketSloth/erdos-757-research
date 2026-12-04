---
cursor:
  subagentId: "bc-bcfbf6d8-b318-5d21-93d2-6cbee02e18da"
---

# Phase IX Assignments 3–4 — Deletion-restoration and multi-leaf audit

**Worker**: `bc-bcfbf6d8-b318-5d21-93d2-6cbee02e18da`  
**Task**: OL-41 — audit general \((R,D)\) restoration theorem + global slack \(S\); audit multi-leaf \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\).  
**Independence**: store-only; Open Problems Lab / `Erdos-757-Research` not used.  
**Coordinates with**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md` §4.1 (delete-5 / restore-3 temptation).  
**Companion notes**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-multileaf-notes.md`

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `CANDIDATE` · `INCOMPLETE` · `REFUTED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| A3.1 | Abstract \((R,D)\)-restore: if \(R\cap D=\emptyset\) and every edge meeting \(R\) meets \(D\), then \(\alpha(H)\ge\alpha(H-R-D)+\lvert R\rvert\) | **`ESTABLISHED`** |
| A3.2 | With size-minimality: \(\alpha(H)\ge g(n-\lvert R\rvert-\lvert D\rvert)+\lvert R\rvert\) | **`ESTABLISHED`** |
| A3.3 | Define \(S=9\alpha(H)-5n\); necessary condition \(4\lvert R\rvert-5\lvert D\rvert\le S\) | **`ESTABLISHED`** |
| A3.4 | Exact global \(S\) for size-minimal CE on residues \(\{1,2,4,6,8\}\) | **`ESTABLISHED`** (\(S\in\{-5,-1,-2,-3,-4\}\)) |
| A3.5 | Unification: T5 / T6 / Lemma 5 / pack-T5 / isolated-vertex are \((R,D)\) instances | **`ESTABLISHED`** |
| A3.6 | Catalog of deletion-restoration configs (budget vs residue) | **`ESTABLISHED`** |
| A4.1 | If Ass4 hit-condition holds, then \(\alpha\ge g(n-5)+3=g(n)\) on **all** CE residues incl. \(2\) | **`ESTABLISHED`** (conditional) |
| A4.2 | Ass4 configuration is forced in every residue-2 CE (or every CE with two matching leaves) | **`INCOMPLETE`** |
| A4.3 | Deg-2 \(w\) bridging two leaf partners \(y_1,y_2\) supplies the hit-condition | **`CONDITIONAL`** / **`CANDIDATE`** (geometry justifies restore **when present**; presence not forced) |
| A4.4 | Ass4 closes full residue-2 deg-1 ban by itself | **`INCOMPLETE`** (needs forced \(w\)) |

---

## 0) Setup

\(g(n)=\lceil 5n/9\rceil\). \(H\) is a size-minimal counterexample to \(\textbf{(C}_{5/9}\textbf{)}\):
\[
\alpha(H)=g(n)-1,
\]
and every proper nonempty induced AP-subhypergraph obeys \(\alpha\ge g(\cdot)\). Surviving residues: \(n\bmod 9\in\{1,2,4,6,8\}\).

Degree = 3-uniform edge-incidence degree. No OPL dependence.

---

## Assignment 3 — General deletion-and-restoration

### 3.1 Candidate theorem — `ESTABLISHED`

**Hypothesis.** Let \(R,D\subseteq V(H)\) with \(R\cap D=\emptyset\). Suppose every hyperedge that meets \(R\) also meets \(D\).

**Conclusion.**
\[
\alpha(H)\;\ge\;\alpha(H-R-D)+\lvert R\rvert\;\ge\; g\bigl(n-\lvert R\rvert-\lvert D\rvert\bigr)+\lvert R\rvert.
\]

**Proof (independence).** Let \(H':=H-R-D\) and let \(S\) be a maximum independent set of \(H'\). Claim: \(S\cup R\) is independent in \(H\).

- No edge lies inside \(S\) (else it is an edge of \(H'\)).
- Any edge that meets \(R\) meets \(D\) by hypothesis, and \(D\cap(S\cup R)=\emptyset\), so that edge is not contained in \(S\cup R\).

Hence \(\alpha(H)\ge\lvert S\rvert+\lvert R\rvert=\alpha(H')+\lvert R\rvert\).

**Proof (minimality).** \(H'\) is a proper induced AP-subhypergraph whenever \(R\cup D\neq\emptyset\) and \(n>\lvert R\rvert+\lvert D\rvert\). Size-minimality ⇒ \(\alpha(H')\ge g(n-\lvert R\rvert-\lvert D\rvert)\). Combine.

**Scope.** Uses only 3-uniform incidence + hereditary minimality. Linearity / \(F_7\) / AP-midpoint geometry are **not** required for the abstract theorem. Justification of the hit-condition in a concrete geometry is a separate step.

### 3.2 Global slack \(S\) and the budget inequality — `ESTABLISHED`

Define
\[
S(H)\;:=\;9\alpha(H)-5n.
\]
For a size-minimal CE, \(\alpha=g(n)-1\), so
\[
S\;=\;9\bigl(g(n)-1\bigr)-5n\;=\;s_{\mathrm{tight}}(n)-9,
\]
where \(s_{\mathrm{tight}}(n)=9g(n)-5n\).

**Exact values on surviving residues** (constant in the \(9k\) block; certified for \(k<200\)):

| \(n\bmod 9\) | 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| \(s_{\mathrm{tight}}\) | 4 | 8 | 7 | 6 | 5 |
| \(S_{\mathrm{CE}}\) | **−5** | **−1** | **−2** | **−3** | **−4** |

In particular \(S_{\mathrm{CE}}<0\) on every CE residue, with residue \(2\) the **least negative** (\(S=-1\)).

**Necessary condition.** Write \(r=\lvert R\rvert\), \(d=\lvert D\rvert\). From §3.1 and \(g(m)\ge 5m/9\),
\[
\alpha(H)\;\ge\; g(n-r-d)+r\;\ge\;\frac{5(n-r-d)}{9}+r,
\]
hence
\[
S(H)=9\alpha(H)-5n\;\ge\;4r-5d.
\]
For a CE this forces
\[
\boxed{4\lvert R\rvert-5\lvert D\rvert\;\le\; S_{\mathrm{CE}}(n).}
\]
If a justified \((R,D)\)-move has budget \(4r-5d>S_{\mathrm{CE}}(n)\), contradiction.

**Ceiling vs fractional.** The budget test is necessary but not always sufficient for an exact kill. Exact kill ⇔ \(g(n-r-d)+r\ge g(n)\). When budget \(=S_{\mathrm{CE}}\) (boundary), the fractional test is silent and the ceiling gap decides (T5 at residue \(2\): budget \(-1=S\), exact gap \(+1\), no kill).

### 3.3 Unification of known reductions — `ESTABLISHED`

| Reduction | \(R\) | \(D\) | budget \(4r-5d\) | Exact kill on CE residues |
|---|---|---|---|---|
| Isolated vertex (Lemma 2) | \(\{v\}\) | \(\emptyset\) | \(+4\) | all |
| T5 deg-1 | \(\{x\}\) | \(\{y\}\) | \(-1\) | \(\{1,4,6,8\}\) only; **misses 2** |
| T6 shared-hub | \(\{x,w\}\) | \(\{v\}\) | \(+3\) | all incl. \(2\) |
| Lemma 5 two-leaf pendant | \(\{x,y\}\) | \(\{z\}\) | \(+3\) | all incl. \(2\) |
| Pack-T5 (\(t\) matching leaves) | \(t\) leaves | \(t\) partners | \(-t\) | kills some off-\(2\); **never kills residue 2** |
| Ass4 multi-leaf (below) | \(\{x_1,x_2,w\}\) | \(\{y_1,y_2\}\) | \(+2\) | all incl. \(2\) **if justified** |

This is the same arithmetic that made pack-T5 fail as a residue-2 killing tool (`REFUTED` in `residue2-deg1-geometry.md`) and that made T6 succeed on residue \(2\).

### 3.4 Catalog (selected configs) — `ESTABLISHED`

Budget vs \(S_{\mathrm{CE}}\) (fractional survival = budget \(\le S\)):

| Config | \((r,d)\) | budget | Frac-survives on | Exact gap on res \(2\) |
|---|---|---|---|---|
| T5 / pack \(t=1\) | \((1,1)\) | −1 | \(\{2\}\) | \(+1\) |
| Pack \(t=2\) / delete-4 restore-2 | \((2,2)\) | −2 | \(\{2,4\}\) | \(+1\) |
| Pack \(t=3\) / delete-6 restore-3 | \((3,3)\) | −3 | \(\{2,4,6\}\) | \(+1\) |
| Delete-5 restore-2 | \((2,3)\) | −7 | all | \(+1\) |
| **Ass4 delete-5 restore-3** | \((3,2)\) | **+2** | **none** | **\(0\)** (kills) |
| T6 / Lemma 5 | \((2,1)\) | +3 | none | \(0\) |
| Old deg-1 bug shape | \((1,2)\) | −6 | all | \(+1\) (and restore unjustified) |

Full machine catalog: `data/certificates/phase9-deletion-restoration-slack.json`.  
Verifier: `scripts/verify_phase9_deletion_restoration.py` (0 failures).

### 3.5 Plain reading of Ass3

Every “delete some partners, put lonely points back” proof is the same machine: a restore set \(R\) whose entire star is covered by a delete set \(D\). The integer \(4\lvert R\rvert-5\lvert D\rvert\) is the tax on the global slack account \(S\). Residue \(2\) only has \(\$1\) of debt room (\(S=-1\)); moves with budget \(\ge 0\) overdraw every CE, while T5’s budget \(-1\) exactly fills the residue-2 account and stops one short of the ceiling.

---

## Assignment 4 — Multi-leaf \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\)

### 4.1 Conditional contradiction — `ESTABLISHED`

**Hit-condition.** \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\), these five vertices distinct, and every hyperedge meeting \(R\) also meets \(D\).

By Ass3 with \((r,d)=(3,2)\):
\[
\alpha(H)\;\ge\; g(n-5)+3.
\]
**Exact ceiling identity** (certified, \(500\) values per residue class): for every \(n\equiv 1,2,4,6,8\pmod 9\) with \(n\ge 6\),
\[
g(n-5)+3\;=\;g(n).
\]
(Equivalently gap \(g(n)-g(n-5)-3=0\).) Budget \(4\cdot3-5\cdot2=2>S_{\mathrm{CE}}\) on every surviving residue (even the hardest \(S=-1\)).

**Verdict.** Whenever the hit-condition is justified, a size-minimal CE is impossible on **all** residues including \(2\). This is exactly the delete-5 / restore-3 arithmetic flagged as tempting in `residue2-deg1-geometry.md` §4.1 — now with a clean abstract justification template.

### 4.2 Natural leaf realization — `CONDITIONAL`

**Standard leaf package.** Suppose \(x_1,x_2\) are deg-1 with unique edges \(\{x_1,y_1,z_1\}\) and \(\{x_2,y_2,z_2\}\) (matching: T6 + Lemma 5 already force this shape when both are leaves). Then every edge through \(x_i\) meets \(D\) as soon as \(y_i\in D\).

**Remaining obligation.** Every edge through \(w\) meets \(\{y_1,y_2\}\).

If that obligation holds, Ass4 applies and kills the CE. The obligation is **not** automatic for an arbitrary third vertex.

### 4.3 Focus: deg-2 \(w\) bridging two leaf partners — `CANDIDATE` / `INCOMPLETE` as a forced move

**Geometric meaning.** \(\deg(w)=2\) with unique edges \(e_1,e_2\), where \(y_1\in e_1\) and \(y_2\in e_2\) (a bridge between the two deleted partners). Then both edges through \(w\) meet \(D\), so the hit-condition holds for \(R=\{x_1,x_2,w\}\).

**What this gives.**
- **If** a residue-2 (or any) CE contains two matching leaves **and** such a bridging deg-2 \(w\), then Ass4 ⇒ contradiction. Status: **`ESTABLISHED`** under that hypothesis.
- **Whether** every CE with two matching leaves must contain such a \(w\): **`INCOMPLETE`**. Nothing in T5/T6/core-blocking forces a deg-2 bridge between partners of *distinct* leaves.
- **Whether** a CE can have two matching leaves at all at residue \(2\): still **`INCOMPLETE`** (pack-T5 does not forbid it; Ass4 forbids only the subcase with an eligible \(w\)).

**Relation to single-leaf blocking pairs** (`residue2-deg1-geometry.md` §3.4–4.2). For one leaf \(x\) with partners \(y,z\), every max core IS blocks both partners via edges \(\{y,a,b\}\), \(\{z,c,d\}\). If some partner has deg \(2\), the blocking edge is unique and \(\{a,b\}\) are essential in the core — but that is a **delete-partners / restore-leaf** story, not Ass4’s two-leaf-plus-\(w\) shape. Promoting that deg-2-partner picture to a justified \((r,d)\) with budget \(>S_{\mathrm{CE}}(2)=-1\) remains a separate `CANDIDATE` (same status as before).

### 4.4 Generalization — `ESTABLISHED` (template) / `INCOMPLETE` (forced instances)

**Template.** Any justified \((R,D)\) with budget \(4r-5d\ge 0\) fractionally overdraws residue \(2\) (\(S=-1\)); if moreover \(g(n-r-d)+r\ge g(n)\) on a residue, that residue dies.

Family with \(d=r-1\) (one fewer delete than restore, beyond T5’s equal count):
- \((r,d)=(2,1)\): T6 / Lemma 5, budget \(+3\).
- \((r,d)=(3,2)\): Ass4, budget \(+2\).
- \((r,d)=(4,3)\): budget \(+1\), still \(>S_{\mathrm{CE}}\) everywhere; exact kill needs a separate ceiling check (not claimed forced).

**Not established:** a structure theorem producing Ass4’s \(w\) (or another budget-\(\ge 0\) restore) inside every residue-2 deg-1 CE.

### 4.5 Honest status vs the hoped-for kill

| Layer | Status |
|---|---|
| Arithmetic delete-5 / restore-3 kills all CE residues | **`ESTABLISHED`** |
| Hit-condition ⇒ restore of \(\{x_1,x_2,w\}\) | **`ESTABLISHED`** (instance of Ass3) |
| Deg-2 bridge ⇒ hit-condition | **`ESTABLISHED`** |
| Deg-2 bridge (or Ass4) occurs in every relevant CE | **`INCOMPLETE`** |
| Full \(\delta\ge 2\) at residue \(2\) via Ass4 alone | **`INCOMPLETE`** |

Ass4 is a **sharp conditional weapon**: same strength as T6 when applicable, but applicability is narrower and not yet forced.

---

## Certificates

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-deletion-restoration-slack.json` | \(S_{\mathrm{CE}}\), catalog, Ass4 gaps |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_deletion_restoration.py` | Re-runnable exact verifier |
| Prior residue-2 certs (unchanged) | `data/certificates/residue2-*.json` |

---

## Files touched this assignment

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md` | This audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-multileaf-notes.md` | Multi-leaf / delete-5 coordination notes |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md` | User-facing Ass3–4 sections (appended) |
