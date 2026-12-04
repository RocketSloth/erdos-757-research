---
cursor:
  subagentId: "bc-7723a17b-22f2-5b13-b7b3-110886d57080"
---

# Phase III adversarial audit of Erdős #757 Phase II discoveries

**Auditor**: worker `bc-7723a17b-22f2-5b13-b7b3-110886d57080`  
**Sources read**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/minimal-counterexample-lemmas-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/arithmetic-realizability-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/erdos-757-sources.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/erdos-757-reduction-notes.md`

**Workspace theory check**: `/agent/Erdos-757-Research/theory/` is **absent** (no `/agent/Erdos-757-Research` tree in this environment).

**Status labels**: `ESTABLISHED` (proof holds under stated hypotheses) · `CONDITIONAL` (true only under extra hypotheses / residue cases) · `INCOMPLETE` (claim unfinished or gaps remain) · `REFUTED` (counterexample or overclaim fails)

---

## 0) Scope caveat on the “5/9 conjecture”

The Phase II minimal-counterexample draft audits the **pointwise** statement

\[
\textbf{(C}_{5/9}\textbf{)}:\quad \alpha(H(A))\ge g(n)=\lceil 5n/9\rceil
\]

for every \((4,5)\)-set \(A\) of size \(n\).

Accessible literature in `erdos-757-sources.md` records \(5/9\) primarily as an **upper** bound candidate \(c_*\le 5/9\) from the self-similar construction (EPD/OPL), while Ma–Tang prove \(\tfrac9{17}\le c_*\le\tfrac47\). A published statement of \(\textbf{(C}_{5/9}\textbf{)}\) as a lower-bound conjecture was **not** found in those sources.

| Claim | Status |
|---|---|
| Pointwise \(\textbf{(C}_{5/9}\textbf{)}\) is the theorem being reduced in the lemmas draft | `ESTABLISHED` (as internal working hypothesis of that draft) |
| \(\textbf{(C}_{5/9}\textbf{)}\) is a documented external conjecture with citable provenance | `INCOMPLETE` / provenance **unknown** (do not invent a citation) |

All Lemma 1–7 statuses below are relative to the internal minimal-counterexample setup for \(\textbf{(C}_{5/9}\textbf{)}\).

---

## 1) \(n\bmod 9\) restriction for minimal counterexamples

**Claim (Lemma 1)**: for a size-minimal counterexample to \(\textbf{(C}_{5/9}\textbf{)}\),
\[
n\bmod 9\in\{1,2,4,6,8\},
\]
equivalently \(g(n)=g(n-1)+1\).

### Verdict: `ESTABLISHED`

**Why it holds**:
- Deleting one vertex: \(\alpha(H(A))\ge\alpha(H(A\setminus\{v\}))\ge g(n-1)\) by minimality and edge-monotonicity.
- Counterexample forces \(\alpha(H)\le g(n)-1\), hence \(g(n)\ge g(n-1)+1\).
- Always \(g(n)\le g(n-1)+1\), so equality.
- Ceiling table check: jumps occur exactly at residues \(\{1,2,4,6,8\}\) (including the \(r=0\) non-jump \(g(9q)=g(9q-1)\)).

**Independent check** (this VM): for each residue \(r\), \(g(9q+r)=g(9q+r-1)+1\) iff \(r\in\{1,2,4,6,8\}\).

**Adversarial notes (non-fatal)**:
- Relies on the pointwise ceiling form of \(\textbf{(C}_{5/9}\textbf{)}\). An asymptotic-only conjecture \(c_*\ge 5/9\) does **not** by itself yield this discrete restriction.
- Uses only subset-minimality + ceiling arithmetic; no AP-geometry needed.
- Minor draft glitch: line with `10|h(A)=\alpha(H(A))` is a formatting typo, not a mathematical claim.

| Subclaim | Status |
|---|---|
| Minimal counterexample size obeys \(n\bmod 9\in\{1,2,4,6,8\}\) under \(\textbf{(C}_{5/9}\textbf{)}\) | `ESTABLISHED` |

---

## 2) Local reduction lemmas

### 2.1 No isolated vertex (Lemma 2) — `ESTABLISHED`

If \(v\) is isolated then \(\alpha(H)=\alpha(H-v)+1\ge g(n-1)+1=g(n)\), contradiction. Uses Lemma 1.

### 2.2 Connectedness (Lemma 3) — `ESTABLISHED`

Independence number adds over components; \(\sum\lceil 5n_i/9\rceil\ge\lceil 5n/9\rceil\). For AP-hypergraphs, a component on vertex set \(A_i\) is exactly \(H(A_i)\), so minimality applies.

**Caveat (terminological, not refuting)**: “connected” means the usual Berge / walk sense (no partition into nonempty vertex sets with zero cross-edges). Draft itself flags that OPL may use another convention; under that standard reading the proof is fine.

### 2.3 No isolated 3-vertex edge component (Lemma 4) — `ESTABLISHED`

Uses \(\alpha= \alpha'+2\) and \(g(n)\le g(n-3)+2\). Strictly weaker than Lemma 3 for \(n>3\), but correct as a local statement.

### 2.4 No two-leaf pendant edge (Lemma 5) — `ESTABLISHED`

Deleting the three vertices of a pendant edge \(\{v,x,y\}\) with \(\deg(x)=\deg(y)=1\) and adding \(\{x,y\}\) back yields \(\alpha\ge g(n-3)+2\ge g(n)\).

### 2.5 Degree-1 vertices (Lemma 6) — `CONDITIONAL` / gap `INCOMPLETE`

| Subclaim | Status |
|---|---|
| If \(n\not\equiv 2\pmod 9\), then \(\delta(H)\ge 2\) | `ESTABLISHED` |
| Same conclusion when \(n\equiv 2\pmod 9\) | `INCOMPLETE` (reduction only gives \(\alpha\ge g(n)-1\)) |

Verified: \(g(n)-g(n-2)=2\) iff \(n\equiv 2\pmod 9\), else \(=1\). The draft’s obstacle example \(n=11\) is correct (\(g(11)=7\), \(g(9)=5\)).

### 2.6 Cut vertices (Lemma 7) — mixed

| Subclaim | Status |
|---|---|
| Lemma 7A: any cut vertex forces ceiling-tight split \(\alpha(H)=\sum g(n_i)=g(n-1)\) | `ESTABLISHED` |
| Lemma 7B: listed mod-9 residue pairs for two-block tightness | `ESTABLISHED` (recomputed; claimed list matches exactly) |
| “Minimal counterexamples have no cut vertices” | `INCOMPLETE` (explicitly not proved; slack-zero splits exist, e.g. \(9+1\)) |

**Bottom line for §2**: the unconditional local reductions that survive adversarial check are: no isolates, connectedness, no isolated edge component, no two-leaf pendant, deg-1 forbidden off residue \(2\), and cut vertices must be ceiling-tight. Full \(\delta\ge 2\) and cut-vertex freeness remain open.

---

## 3) Loose 3-cycle / 4-cycle impossibility — midpoint orientations covered

Draft configs (from `arithmetic-realizability-draft.md`):

- **#1 (loose 3-cycle)**: edges \(\{a,b,c\},\{c,d,e\},\{e,f,a\}\) with midpoints \(\mu=(b,d,f)\).
- **#2 (loose 4-cycle)**: edges \(\{a,b,c\},\{c,d,e\},\{e,f,g\},\{g,h,a\}\) with midpoints \(\mu=(b,d,f,h)\).

### 3.1 Algebra for the stated orientations — `ESTABLISHED`

- Config #1: \(e_1+e_2-e_3\) yields \(x_b+x_d=x_c+x_f\) (distinct-pair repeated sum) ⇒ contradicts weak Sidon / Ma–Tang Prop. 2.2.
- Config #2: alternating sum yields \(x_b+x_f=x_d+x_h\) ⇒ same contradiction.

These are correct, orientation-specific weak-Sidon obstructions.

### 3.2 Coverage among injective midpoint assignments — `REFUTED` as a blanket “no linear cycle” claim

On this VM, exhaustive classification of **injective** midpoint maps (required by Ma–Tang midpoint injectivity):

| Pattern | Injective orients | Force repeated 2-sum | Admit weak-Sidon realization with betweenness |
|---|---:|---:|---:|
| Loose 3-cycle | 18 | **1** — only \((b,d,f)\) (“all private”) | **17** others, many also \((4,5)\) with exactly those 3 APs |
| Loose 4-cycle | 47 | **1** — only \((b,d,f,h)\) | **46** others |

So:

| Claim | Status |
|---|---|
| Forbidden config #1 as written (midpoints \(b,d,f\)) | `ESTABLISHED` |
| Forbidden config #2 as written (midpoints \(b,d,f,h\)) | `ESTABLISHED` |
| “No midpoint-oriented linear 3-cycle / 4-cycle” for **all** orientations | `REFUTED` |
| Checklist gloss that could be read as banning all linear 3-/4-cycles | `REFUTED` / overclaim |

**Concrete counterexample to overclaim** (loose 3-cycle, midpoints \((a,c,e)\)):
\[
A=\{-4,\,3,\,4.5,\,6,\,16,\,27.5\}
\]
is \((4,5)\), weak Sidon, and its AP-edges are exactly the three cycle edges (no extras). Other orientations similarly realize.

**Even-cycle remark** in the draft (longer even linear cycles give equal \(k\)-sums, not 2-sums) — `ESTABLISHED` as a caution; not an impossibility proof.

---

## 4) Pasch realization \(A=\{0,4,7,8,9,14\}\)

| Claim | Status |
|---|---|
| \(A\) is a \((4,5)\)-set | `ESTABLISHED` (direct enumeration of all \(\binom{6}{4}=15\) quadruples on this VM) |
| \(A\) is weak Sidon | `ESTABLISHED` |
| AP triples are exactly \(\{7,8,9\},\{0,4,8\},\{4,9,14\},\{0,7,14\}\) with midpoints \(8,4,9,7\) | `ESTABLISHED` |
| This is a Pasch configuration (4 edges / 6 vertices, linear) | `ESTABLISHED` |

**Method**: brute-force absolute-difference count per 4-subset; list all 3-term APs; check distinct pairwise sums. No external solver required.

---

## 5) Literature provenance (no invented citations)

| Item | Provenance in hand | Status |
|---|---|---|
| \((4,5)\Rightarrow\) weak Sidon | Ma–Tang Prop. 2.2 (`arXiv:2602.23282`), extracted in sources/reduction notes | `ESTABLISHED` citation |
| \(h(A)=\alpha(H(A))\) for weak Sidon | Ma–Tang Lemma 2.3 | `ESTABLISHED` citation |
| Linearity of \(H(A)\); \(m\le n-2\) | Ma–Tang Lemmas 2.4–2.5 | `ESTABLISHED` citation |
| \(F_7\)-freeness | Credited to Gyárfás–Lehel Prop. 2.6 via Ma–Tang Lemma 5.2; **GL95 full text not accessed here** | `CONDITIONAL` on that citation chain |
| Henning–Yeo transversal inequality | Quoted via Ma–Tang Thm 5.3; abstract-level confirmation only | `CONDITIONAL` |
| Self-similar \(c_*\le 5/9\) construction \(O,\varphi,S_K\) | EPD write-up / Tao \(C_{5b}\) starred entry; structural draft in `self-similar-analysis-draft.md` | Construction identity `CONDITIONAL` on finite gadget tables + \((4,5)\) of each \(S_K\) (draft §6 still flags these checks) |
| Pointwise lower bound \(\alpha\ge\lceil 5n/9\rceil\) as published conjecture | **Not found** in accessible sources | provenance **unknown** |
| Loose 3-/4-cycle weak-Sidon obstructions as prior theorems | Presented as new in Phase II draft; **no prior citation found** | provenance **unknown** (do not invent) |
| Pasch occurring in \((4,5)\)-sets | Demonstrated by explicit example (this audit); not traced to a named lemma in Ma–Tang extracts | example `ESTABLISHED`; named-lemma provenance **unknown** |

---

## 6) Cross-draft consistency flags (adversarial)

1. **Upper vs lower 5/9**: self-similar analysis supports an **upper** bound pathway \(h(S_K)/|S_K|\to 5/9\); minimal-counterexample lemmas aim at a matching **lower** bound. These are compatible iff \(c_*=5/9\), but they are not the same claim—do not conflate.
2. **Cycle language risk**: arithmetic draft’s checklist wording is easy to over-read; only the **all-private-midpoint** orientations are ruled out by the written proofs, and computation shows most other injective orientations are realizable.
3. **Self-similar DP tables** (`I_add`, `T_add`) and the edge list of \(H(O)\): treated as finite verification obligations in that draft—**not re-verified** in this audit pass (out of the five assigned claim families, except as provenance context). Status for those tables here: `INCOMPLETE` / unchecked by this auditor.
4. **No theory tree** in `/agent` to cross-check against OPL notes.

---

## 7) Scoreboard (assigned audit items only)

| # | Claim family | Overall status |
|---|---|---|
| 1 | \(n\bmod 9\in\{1,2,4,6,8\}\) for minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexamples | `ESTABLISHED` |
| 2 | Local reductions (isolate / connected / deg-1 / cuts) | **Mixed**: 2–5 `ESTABLISHED`; deg-1 at \(n\equiv 2\) `INCOMPLETE`; cut-free `INCOMPLETE`; cut-tightness `ESTABLISHED` |
| 3 | Loose 3-/4-cycle impossibility | Stated orientations `ESTABLISHED`; all-orientations reading `REFUTED` |
| 4 | Pasch set \(\{0,4,7,8,9,14\}\) is \((4,5)\) with claimed APs | `ESTABLISHED` (verified on this VM) |
| 5 | Literature provenance | Ma–Tang core lemmas citable; GL95/HY21 secondary; pointwise 5/9 conjecture & cycle lemmas **unknown**—no citations invented |

---

## 8) Recommended Phase III priorities (from failures/gaps)

1. Rewrite cycle claims to name the **private-midpoint** orientation explicitly; drop any “no linear \(C_3/C_4\)” slogan.
2. Close or bypass the \(n\equiv 2\pmod 9\) degree-1 gap with AP-geometry, not pure ceiling arithmetic.
3. Either forbid cut vertices with order/betweenness input, or incorporate the Lemma 7B residue catalogue into the case analysis.
4. Pin down whether the project target is pointwise \(\lceil 5n/9\rceil\) or only \(c_*\ge 5/9\), and cite an actual source if the former is external.
5. Independently recheck self-similar gadget tables if the matching upper bound is to be treated as `ESTABLISHED`.
