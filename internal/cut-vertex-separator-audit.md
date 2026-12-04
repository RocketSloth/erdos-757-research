---
cursor:
  subagentId: "bc-74d6800c-7b9e-5ad4-806b-6cafba8abfa2"
---

# Phase IV audit: single-vertex separator theorem (Erdős #757)

**Auditor**: worker `bc-74d6800c-7b9e-5ad4-806b-6cafba8abfa2`  
**Task**: OL-17 — independently audit the proposed 1-separator / \(a_i,b_i\) argument.

**Sources read**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/minimal-counterexample-lemmas-draft.md` (esp. Lemma 7)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase3-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-localization-proof.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/erdos-757-reduction-notes.md`

**Workspace check**: `/agent/Erdos-757-Research/theory/lemmas/separator_boundary_dp.md` is **absent** (no `/agent/Erdos-757-Research` tree on this machine).

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## 0) Working conjecture

Write \(n=|V(H)|\) and \(g(n)=\lceil 5n/9\rceil\). The internal pointwise target is

\[
\textbf{(C}_{5/9}\textbf{)}:\quad \alpha(H(A))\ge g(n)
\]

for every \((4,5)\)-set \(A\) of size \(n\). Because \(\alpha\) is an integer,

\[
\alpha\ge\frac{5n}{9}\quad\Longleftrightarrow\quad\alpha\ge\Bigl\lceil\frac{5n}{9}\Bigr\rceil.
\]

So a “density form” written pointwise as \(\alpha\ge 5n/9\) is **the same inequality** as the ceil form. (An asymptotic-only claim \(c_*\ge 5/9\) is weaker and is **not** what the minimal-counterexample reductions use.)

Assume \(H=H(A)\) is a size-minimal counterexample: \(\alpha(H)\le g(n)-1\), and every proper nonempty induced AP-subhypergraph on a \((4,5)\)-subset obeys \(\textbf{(C}_{5/9}\textbf{)}\).

---

## 1) Precise definition: claimed decomposition vs ordinary cut vertex

### 1.1 Ordinary cut vertex (Phase III Lemma 7)

A vertex \(v\) is a **cut vertex** if \(H-v\) has at least two connected components \(C_1,\dots,C_t\) (\(t\ge 2\)), in the usual Berge / vertex-edge walk sense.

This does **not** imply that every hyperedge of \(H\) lives in some \(C_i\cup\{v\}\). In a 3-uniform hypergraph there may exist a **crossing edge**

\[
e=\{v,x,y\}\quad\text{with }x\in C_i,\; y\in C_j,\; i\neq j.
\]

Deleting \(v\) deletes \(e\), so \(x\) and \(y\) may lie in different components of \(H-v\), while \(e\) itself is not contained in either piece \(C_i\cup\{v\}\) or \(C_j\cup\{v\}\).

Phase III’s lower bound \(\alpha(H)\ge\sum\alpha(H[C_i])\) still applies (independent sets that avoid \(v\)), but the piecewise \(a_i,b_i\) calculus does **not**.

### 1.2 Claimed 1-separator / piece decomposition (Phase IV proposal)

**Definition (1-separator gluing).** A vertex \(v\) is a **1-separator** of \(H\) if there exist \(k\ge 2\) and a partition

\[
V(H)\setminus\{v\}=B_1\sqcup\cdots\sqcup B_k,\qquad B_i\neq\emptyset,
\]

such that **every** hyperedge of \(H\) is contained in \(B_i\cup\{v\}\) for some \(i\).

Write \(H_i:=H[B_i\cup\{v\}]\), \(m_i:=|B_i|\), so \(n=1+\sum m_i\) and \(|V(H_i)|=m_i+1<n\).

**Boundary numbers:**

\[
a_i:=\alpha(H_i-v)=\alpha(H[B_i]),
\]
\[
b_i:=\max\bigl\{\,|I\cap B_i|:\; I\text{ independent in }H_i,\; v\in I\,\bigr\}.
\]

Always \(0\le b_i\le a_i\) (integers), and

\[
\alpha(H_i)=\max(a_i,\,1+b_i).
\]

Because every edge lies in some piece,

\[
\alpha(H)=\max\Bigl(\sum_{i=1}^k a_i,\; 1+\sum_{i=1}^k b_i\Bigr).
\]

### 1.3 Relation between the two notions

| Notion | Status |
|---|---|
| 1-separator \(\Rightarrow\) \(v\) is a cut vertex of \(H\) | `ESTABLISHED` (blocks \(B_i\) refine into components of \(H-v\)) |
| cut vertex \(\Rightarrow\) 1-separator | `REFUTED` in general 3-graphs (crossing edges) |
| cut vertex without crossing edges \(\Leftrightarrow\) 1-separator (up to merging) | `ESTABLISHED` |

**AP-specific note.** Whether every Berge cut vertex of an AP-hypergraph is automatically a 1-separator (i.e. whether crossing 3APs through \(v\) are impossible, or can always be absorbed) is **not** proved in the drafts read here → `INCOMPLETE` / open. The separator theorem must be stated with the **edge-contained-in-one-piece** hypothesis, not with “cut vertex” alone.

---

## 2) Step-by-step verdicts for the proposed \(a_i,b_i\) argument

Let \(S_<:=\{i:b_i<a_i\}\) and \(S_=:=\{i:b_i=a_i\}\).

### Step A — gluing formula for \(\alpha(H)\)

**Claim.** Under the 1-separator definition, \(\alpha(H)=\max(\sum a_i,\,1+\sum b_i)\).

| Status | `ESTABLISHED` |
|---|---|

No cross-piece edges ⇒ unions of local independent sets are global; the two global choices are “omit \(v\)” vs “take \(v\)”.

### Step B — pieces are smaller admissible instances

**Claim.** Each \(H_i=H(A\cap(B_i\cup\{v\}))\) is the AP-hypergraph of a strictly smaller \((4,5)\)-set, hence by minimality

\[
\alpha(H_i)\ge g(m_i+1),\qquad a_i=\alpha(H[B_i])\ge g(m_i).
\]

| Status | `ESTABLISHED` |
|---|---|

\((4,5)\) is hereditary under subsets; induced AP-hypergraphs of subsets are exactly \(H(\text{subset})\). Cross-piece APs are forbidden by the 1-separator hypothesis (they would be edges not contained in one piece).

### Step C — case \(S_<=\emptyset\) (all \(b_i=a_i\))

Then \(\alpha(H)\ge 1+\sum a_i\ge 1+\sum g(m_i)\ge 1+g(n-1)\).  
By Lemma 1 of the minimal-counterexample draft, \(g(n)=g(n-1)+1\), so \(\alpha(H)\ge g(n)\), contradiction.

Density reading: \(1+\sum(5m_i/9)=1+5(n-1)/9=(5n+4)/9>5n/9\).

| Status | `ESTABLISHED` |
|---|---|

### Step D — case \(S_==\emptyset\) (all \(b_i<a_i\))

Then \(1+b_i\le a_i\), so \(\alpha(H_i)=a_i\) and \(\alpha(H)=\sum a_i\).  
Minimality on whole pieces: \(a_i=\alpha(H_i)\ge g(m_i+1)\), hence

\[
\alpha(H)\ge\sum g(m_i+1)\ge g\Bigl(\sum(m_i+1)\Bigr)=g(n-1+k)\ge g(n+1)\ge g(n)
\]

since \(k\ge 2\). Contradiction.

Density reading: \(\sum 5(m_i+1)/9=5(n-1+k)/9\ge 5(n+1)/9>5n/9\).

| Status | `ESTABLISHED` |
|---|---|

**Critical repair vs a naive write-up.** Using only \(a_i\ge 5m_i/9\) (or \(g(m_i)\)) in this case yields merely \(\alpha\ge 5(n-1)/9\) or \(g(n-1)\), which does **not** contradict. The upgrade \(a_i=\alpha(H_i)\ge g(m_i+1)\) when \(b_i<a_i\) is mandatory. A draft that omits it is `INCOMPLETE` / locally `REFUTED` as written.

### Step E — mixed case \(S_<\neq\emptyset\) and \(S_=\neq\emptyset\)

Omit \(v\): 

\[
\alpha(H)\ge\sum_{i\in S_<}a_i+\sum_{i\in S_=}a_i
\ge\sum_{S_<}g(m_i+1)+\sum_{S_=}g(m_i)
\ge g\bigl(n-1+|S_<|\bigr)\ge g(n),
\]

since \(|S_<|\ge 1\). Contradiction.

| Status | `ESTABLISHED` |
|---|---|

### Step F — “therefore minimal counterexamples have no 1-separator”

| Status | `ESTABLISHED` **under the 1-separator definition of §1.2**, for the pointwise ceil/\(5n/9\) conjecture, via Steps A–E |
|---|---|

### Step G — same conclusion for ordinary cut vertices (Phase III slogan)

| Status | `INCOMPLETE` |
|---|---|

Crossing edges break the piece calculus. Phase III correctly showed only ceiling-tightness for ordinary cuts (`ESTABLISHED`); full cut-freeness remains open without an AP argument ruling out crossing edges or producing extra slack.

### Independent arithmetic check (this VM)

For all \(3\le n<60\) and all partitions of \(n-1\) into \(k\in\{2,\dots,5\}\) positive parts, the three ceil lower bounds of Steps C–E are \(\ge g(n)\) (zero failures).

---

## 3) Are \((4,5)\) pieces valid smaller instances? Cross-piece APs?

| Question | Verdict |
|---|---|
| Is \(A_i:=A\cap(B_i\cup\{v\})\) a \((4,5)\)-set? | `ESTABLISHED` (hereditary) |
| Is \(H_i=H(A_i)\)? | `ESTABLISHED` |
| Does minimality apply to \(A_i\) and to \(B_i\)? | `ESTABLISHED` (\(|A_i|<n\), \(|B_i|<n\)) |
| Can a 3AP meet two different \(B_i\)’s? | **No**, under the 1-separator hypothesis — such an AP would be a forbidden cross-piece edge. |
| Could the ambient real line still “want” a cross AP that is somehow not an edge of \(H\)? | Impossible: edges of \(H(A)\) **are** the 3APs of \(A\). |

So pieces are legitimate inductive instances, and cross-piece APs are excluded by definition of the decomposition.

---

## 4) Rounding: density \(5/9\) vs \(\lceil 5n/9\rceil\)

| Observation | Status |
|---|---|
| Pointwise \(\alpha\ge 5n/9\) ⟺ \(\alpha\ge\lceil 5n/9\rceil\) (integer \(\alpha\)) | `ESTABLISHED` |
| Naive omit-\(v\) bound \(\sum a_i\ge 5(n-1)/9\) fails to reach \(5n/9\) | `ESTABLISHED` (gap of \(5/9\)); same gap as Phase III Lemma 7A in ceil language |
| Salvage when \(b_i<a_i\): use \(\alpha(H_i)=a_i\ge 5(m_i+1)/9\) | `ESTABLISHED` |
| Salvage when all \(b_i=a_i\): use \(1+\sum a_i\) | `ESTABLISHED` |
| Purely asymptotic \(c_*\ge 5/9\) does **not** by itself yield the discrete Lemma 1 jump \(g(n)=g(n-1)+1\) used in Step C | `ESTABLISHED` (as a limitation); the separator argument should be tied to the pointwise form |

**Where a density-only write-up fails if careless.** If one never upgrades to the full-piece bound \(\alpha(H_i)\) in the \(b_i<a_i\) regime, the argument stops at \(5(n-1)/9\) and is `REFUTED` / incomplete. With the upgrade, density and ceil forms both close.

---

## 5) Salvaged formal lemma

> **Lemma (no 1-separator in a minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample).**  
> Let \(A\) be a size-minimal counterexample to \(\alpha(H(A))\ge\lceil 5|A|/9\rceil\), and set \(H=H(A)\).  
> Then \(H\) admits **no** vertex \(v\) together with a partition \(V(H)\setminus\{v\}=B_1\sqcup\cdots\sqcup B_k\) (\(k\ge 2\), each \(B_i\neq\emptyset\)) such that every edge of \(H\) is contained in some \(B_i\cup\{v\}\).
>
> Equivalently: \(H\) is not a nontrivial gluing of two or more nonempty induced AP-hypergraphs along a single shared vertex with no cross edges.

**Proof sketch.** Define \(a_i,b_i\) as in §1.2. Apply Steps C–E; each case yields \(\alpha(H)\ge g(n)\), contradiction.

**Non-claim (do not attach).** “\(H\) has no Berge cut vertex.” That remains `INCOMPLETE` pending control of crossing edges.

---

## 6) Hereditary classes / other densities

The same gluing algebra works in any **hereditary** class of 3-uniform hypergraphs closed under induced subhypergraphs, for a pointwise bound \(\alpha(H)\ge c\,|V(H)|\) with \(0<c\le 1\):

- all \(b_i=a_i\): \(\alpha\ge 1+c(n-1)\ge cn\) iff \(c\le 1\);
- all \(b_i<a_i\): \(\alpha\ge c(n-1+k)\ge c(n+1)\ge cn\);
- mixed: \(\alpha\ge c(n-1+|S_<|)\ge cn\).

So the qualitative 1-separator prohibition extends to other densities (e.g. \(9/17\), \(4/7\)) in hereditary settings. Ceil-form variants \(\alpha\ge\lceil cn\rceil\) need a separate residue check (verified here for \(c=5/9\); not re-checked for arbitrary \(c\)).

For non-hereditary classes, or classes where \(H[B_i\cup\{v\}]\) need not lie in the class, the reduction is `CONDITIONAL` / unavailable.

---

## 7) Literature

| Item | Provenance in hand |
|---|---|
| Ma–Tang reduction \(h(A)=\alpha(H(A))\) for weak Sidon / \((4,5)\) | Cited in project sources (`arXiv:2602.23282`) |
| This specific 1-separator / \(a_i,b_i\) lemma for Erdős #757 | **unknown** — not found in accessible project extracts; do not invent a citation |
| Classical block-cut / gluing formulas for independence number | Standard folklore; no specific citation verified in this pass → **unknown** as a named theorem reference |
| Self-similar **2**-vertex gluing achieving density \(5/9\) | Recorded in project drafts / EPD–OPL pathway; finite DP tables still treated as verification obligations in those drafts |

---

## 8) Plain-English summary

Imagine the hypergraph is glued from several blocks that all meet at a single shared vertex \(v\), with no edge jumping between blocks. For each block you can ask two questions: (1) how many vertices can you keep if you throw \(v\) away? (2) how many can you keep if you insist on keeping \(v\)? Comparing those two numbers on every block always produces an independent set at least as large as the \(5/9\) quota on the whole vertex set—so a smallest counterexample cannot be glued that way.  

This is stronger than merely saying “\(v\) disconnects the hypergraph”: in a 3-uniform setting, an edge through \(v\) can still touch two different sides, and that messier situation is **not** ruled out by this argument. Also, “at least \(5/9\) of the vertices” and “at least \(\lceil 5n/9\rceil\) vertices” are the same demand once the answer has to be a whole number.

---

## 9) If the 1-separator survives: obstacles for 2-separators

Assume §5 is accepted. What blocks an analogous “no 2-separator” theorem?

### 9.1 Definition

A **2-separator gluing** is a pair \(\{u,v\}\) and a partition of \(V\setminus\{u,v\}\) into blocks such that every edge lies in some \(B_i\cup\{u,v\}\). Independence becomes a max over **boundary states** on \(\{u,v\}\) (four states in a 3-graph, since \(\{u,v\}\) alone is never an edge), with local responses analogous to \((a_i,b_i)\) but richer.

### 9.2 Obstacles

1. **Extremal examples use 2-separators.** The self-similar construction \(S_K\) is a chain of 11-vertex gadgets glued along **two** terminals, with a project localization theorem that there are **no cross-layer AP edges**. Its asymptotic density is exactly \(5/9\). Any theorem forbidding all 2-separators would contradict that construction (once the construction is accepted). So at best one can classify **which** 2-gluings are allowed.

2. **Tight DP can preserve density, not improve it.** In the self-similar boundary DP, each glued copy contributes \(+9\) vertices and \(+5\) to \(\alpha\) along the optimizing state path. Ceiling slack that saved the 1-separator case need not appear: the recurrence can sit exactly on the \(5/9\) line.

3. **More residue / state casework.** With four boundary states and \(k\) pieces, mixed “retainable vs omitted” patterns proliferate; several patterns give only \(\ge g(n)\) with equality possible, not a contradiction.

4. **Comparison to 1-separators.** A 1-separator has only two global choices (take \(v\) or not). That binary forces either a full-piece bonus on every strict side or a global \(+1\) when every side is tight—enough to beat \(g(n)\). A 2-separator’s state space allows **matching tightness** across pieces (the self-similar mechanism), which absorbs the would-be surplus.

5. **Ordinary 2-vertex cut sets vs gluing 2-separators.** As with one vertex, Berge disconnecting pairs may admit edges that use both separator vertices plus a third vertex in ways that do not fit a clean piece decomposition; AP geometry may or may not forbid those—**unknown** here.

### 9.3 Practical Phase IV stance

- Treat **no 1-separator** (edge-contained gluing form) as a usable reduction lemma.
- Do **not** aim to eliminate 2-separators outright; instead compare candidate minimal counterexamples against the self-similar 2-gluing constraints (terminal pairs, no cross edges, DP state tables).
- Ordinary cut vertices remain a separate open branch unless crossing edges are killed by AP structure.

---

## 10) Scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | 1-separator \(\neq\) ordinary cut vertex (crossing edges) | `ESTABLISHED` |
| 2 | Gluing formula \(\alpha=\max(\sum a_i,1+\sum b_i)\) | `ESTABLISHED` |
| 3 | Pieces are smaller \((4,5)\) AP-instances; no cross-piece APs under hypothesis | `ESTABLISHED` |
| 4 | Case \(b_i=a_i\) all \(i\) ⇒ contradiction | `ESTABLISHED` |
| 5 | Case \(b_i<a_i\) all \(i\) ⇒ contradiction **with** full-piece bound | `ESTABLISHED` |
| 6 | Same case **without** full-piece upgrade | `REFUTED` / incomplete |
| 7 | Mixed case ⇒ contradiction | `ESTABLISHED` |
| 8 | Minimal counterexamples have no 1-separator | `ESTABLISHED` |
| 9 | Minimal counterexamples have no Berge cut vertex | `INCOMPLETE` |
| 10 | Density vs ceil pointwise equivalence | `ESTABLISHED` |
| 11 | Generalization to hereditary classes / \(c\le 1\) | `ESTABLISHED` (density); ceil for other \(c\) `CONDITIONAL` |
| 12 | Literature citation for this lemma | **unknown** |
| 13 | Naïve “no 2-separator” analogue | `REFUTED` as a blanket claim (self-similar 2-gluing) |
