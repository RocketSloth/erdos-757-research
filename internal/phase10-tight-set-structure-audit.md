---
cursor:
  subagentId: "bc-393adf81-2712-5ada-bc3b-041e50e0059c"
---

# Phase X Assignment 3 — Structural theory of tight sets

**Auditor**: `bc-393adf81-2712-5ada-bc3b-041e50e0059c`  
**Task**: OL-50 — hereditary-tight structure after T7/T8 sandwiches.  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout **not** present and **not** used. Exact integer / ceiling arithmetic only.  
**Preserved (OL-46/47)**: full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**. Do not claim \(\delta\ge 2\) in every size-minimal CE. Deg-1 inside a hereditary-tight set is **not** banned by the tight budget (see §5).

**Priors read (store only)**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase10-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-t7-t8-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/boundary-cover-inequality-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/cut-vertex-separator-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/essential-interior-vertex-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/minimal-counterexample-lemmas-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-repaired-degree-one.md`

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

**Workspace lemma file**: not updated (no `/agent` research checkout / no `theory/lemmas/tight_set_structure.md` on this VM).

---

## Headline scoreboard

| # | Claim (hereditary-tight \(T\)) | Status |
|---|---|---|
| HT.1 | \(\lvert T\rvert\equiv 0\pmod 9\) | **`ESTABLISHED`** (also for arbitrary tight) |
| HT.2 | Every vertex is omitted from some MIS | **`ESTABLISHED`** |
| HT.3 | \(\alpha(T-v)=\alpha(T)\) for every \(v\) | **`ESTABLISHED`** |
| HT.4 | Deleting \(r\) verts drops \(\alpha\) by \(\le\lfloor 5r/9\rfloor\) | **`ESTABLISHED`** (sharp) |
| HT.5 | No isolated vertex | **`ESTABLISHED`** |
| HT.6 | Every connected component is tight | **`ESTABLISHED`** |
| HT.7 | Every valid \((R,D)\) move obeys \(4\lvert R\rvert-5\lvert D\rvert\le 0\) | **`ESTABLISHED`** |
| HT.8 | Deg-1 banned in hereditary-tight | **`REFUTED`** as forced ban (budget \(-1\le 0\)) |
| HT.9 | Two-leaf pendant / T6 shared-hub banned | **`ESTABLISHED`** (budget \(+3>0\)) |
| HT.10 | Deg-2 structural ban | **`INCOMPLETE`** |
| HT.11 | No 1-separator of all-\(b=a\) or all-\(b<a\) type | **`ESTABLISHED`** |
| HT.12 | No 1-separator of mixed type | **`INCOMPLETE`** (ceil equality profiles exist) |
| HT.13 | Berge cut-vertex freeness | **`INCOMPLETE`** (crossing edges) |
| HT.14 | AP-edge density / midpoint hereditary \(e\le n-2\) | **`ESTABLISHED`** as Ma–Tang-type bound; sharpness **`INCOMPLETE`** |
| HT.15 | MIS flexibility: every \(v\) omitted from some MIS; \(\bigcap\mathrm{MIS}=\emptyset\) | **`ESTABLISHED`**; “every \(v\) lies in some MIS” **`INCOMPLETE`** |
| HT.16 | Orientation / exact \((4,5)\)-realizability of abstract tight 3-graphs | **`INCOMPLETE`** |
| HT.17 | Existence of any tight \((4,5)\)-set of size \(9,18,\ldots\) | **`INCOMPLETE`** (Ass5) |

**Bottom line.** Inside a size-minimal CE, every induced tight set is a rigid exact-equality object: size multiple of 9, slack \(0\), no isolates, components tight, every vertex avoidable in a MIS, deletion drop at most \(\lfloor 5r/9\rfloor\), and every justified deletion-restoration move has nonpositive budget. That package is forced by hereditary \(g\) plus \(S=0\). It does **not** ban deg-1 leaves (OL-46/47 preserved), does **not** finish mixed 1-separators, and does **not** by itself produce or forbid concrete tight \((4,5)\) examples.

---

## 0) Definitions

\(g(n)=\lceil 5n/9\rceil\). Slack of an induced set with independence number \(a\) on \(m\) vertices: \(s=9a-5m\).

**Tight.** A nonempty valid \((4,5)\)-set \(T\) (equivalently: its AP-hypergraph \(H(T)\)) is **tight** when
\[
9\alpha\bigl(H(T)\bigr)=5\lvert T\rvert.
\]
Equivalently \(\alpha(H(T))=5\lvert T\rvert/9\) and slack \(s(T)=0\).

**Arbitrary tight.** Tightness alone; no hereditary lower bound on proper subsets.

**Hereditary-tight.** Tight, and every nonempty induced subset \(W\subseteq T\) obeys \(\alpha(H[W])\ge g(\lvert W\rvert)\) (equivalently \(9\alpha(H[W])\ge 5\lvert W\rvert\)).

**Standing source of hereditary-tight sets.** If \(H\) is a size-minimal CE and \(T\subsetneq V(H)\) is induced with \(s(T)=0\), then \(T\) is hereditary-tight: every nonempty \(W\subseteq T\) is a proper nonempty induced subset of the ambient CE, so minimality supplies \(\alpha\ge g\). (The full vertex set of a CE cannot be tight: \(S_{\mathrm{CE}}(n)<0\).)

**Valid \((R,D)\) move** (Phase IX Ass3). \(R\cap D=\emptyset\), and every edge meeting \(R\) also meets \(D\). Then \(\alpha\ge\alpha(\,\cdot\,-R-D)+\lvert R\rvert\).

Exact identities used below were recomputed for all \(k\in[1,40]\):

| Identity | Value |
|---|---|
| \(g(9k)=5k\), \(s(5k,9k)=0\) | holds |
| \(g(9k-1)=5k\), \(s(5k,9k-1)=5\) | holds |
| \(g(9k-2)=5k-1\) | holds |
| \(5k-g(9k-r)=\lfloor 5r/9\rfloor\) | holds for all \(0\le r\le 9k\) (verified \(k\le 39\)) |

---

## 1) Core hereditary-tight package

Write \(\lvert T\rvert=n\), \(\alpha(T)=a\), and assume \(T\) hereditary-tight, so \(9a=5n\) and every nonempty induced subset meets \(g\).

### HT.1 — \(\lvert T\rvert\equiv 0\pmod 9\) — `ESTABLISHED`

From \(9a=5n\), nine divides \(5n\). Since \(\gcd(5,9)=1\), nine divides \(n\). Write \(n=9k\) and \(a=5k\).

**Same proof for arbitrary tight** (no hereditary hypothesis). Status also **`ESTABLISHED`** for arbitrary tight.

### HT.2 — every vertex omitted from some MIS — `ESTABLISHED`

Suppose \(v\) lies in every MIS of \(T\). Then \(\alpha(T-v)=a-1=5k-1\). Heredity ⇒ \(\alpha(T-v)\ge g(9k-1)=5k\), contradiction.

### HT.3 — \(\alpha(T-v)=\alpha(T)\) — `ESTABLISHED`

**Upper.** Independent sets of \(T-v\) are independent in \(T\), so \(\alpha(T-v)\le a=5k\).  
**Lower.** Heredity ⇒ \(\alpha(T-v)\ge g(9k-1)=5k\).  
**Sandwich:** \(\alpha(T-v)=5k=a\). Slack of \(T-v\) is \(5\).

Equivalent to HT.2 in this setting: \(\alpha\) does not drop on any single deletion.

### HT.4 — \(r\)-deletion drop bound — `ESTABLISHED` (sharp)

Let \(X\subset T\) with \(\lvert X\rvert=r\), and write \(\alpha'=\alpha(T\setminus X)\). Heredity ⇒ \(9\alpha'\ge 5(n-r)\). With slack \(s(T)=0\),
\[
a-\alpha'\;\le\;\frac{s+5r}{9}=\frac{5r}{9}\implies a-\alpha'\;\le\;\Bigl\lfloor\frac{5r}{9}\Bigr\rfloor.
\]
(Same arithmetic as Phase VII boundary-cover §1 with \(s=0\).)

**Sharpness.** The ceil form gives \(a-g(n-r)=5k-g(9k-r)\). Exact identity:
\[
5k-\Bigl\lceil 5k-\frac{5r}{9}\Bigr\rceil=\Bigl\lfloor\frac{5r}{9}\Bigr\rfloor,
\]
verified for all \(k\le 39\) and \(0\le r\le 9k\). Thus whenever the remainder meets \(g\) with equality, the drop saturates the floor bound.

### HT.5 — no isolate — `ESTABLISHED`

If \(v\) is isolated in \(H[T]\), then \(\alpha(T)=\alpha(T-v)+1\). HT.3 forces \(\alpha(T-v)=\alpha(T)\), contradiction.  
Alternatively: \(\alpha(T)=\alpha(T-v)+1\ge g(9k-1)+1=5k+1>5k\).

**Arbitrary tight:** isolates are **arithmetically possible**. If \(\lvert T-v\rvert=9k-1\) and \(\alpha(T-v)=5k-1\) (slack \(1\)) with \(v\) isolated, then \(T\) is tight of size \(9k\). Heredity forbids this (\(\alpha(T-v)\) would need \(\ge 5k\)). Status for “no isolate in arbitrary tight”: **`REFUTED`** as automatic; concrete \((4,5)\) examples **`INCOMPLETE`**.

### HT.6 — components are tight — `ESTABLISHED`

Let \(T=T_1\sqcup\cdots\sqcup T_t\) be the vertex partition into connected components, \(n_i=\lvert T_i\rvert\). Independence is additive:
\[
a=\sum_i\alpha(T_i)\;\ge\;\sum_i g(n_i)\;\ge\; g\Bigl(\sum_i n_i\Bigr)=g(n)=a.
\]
Hence equality throughout: \(\alpha(T_i)=g(n_i)\) and \(\sum g(n_i)=g(n)=5n/9\). Since \(g(n_i)\ge 5n_i/9\) with sum equal to \(5\sum n_i/9\), each \(5n_i/9\) is an integer, so \(n_i\equiv 0\pmod 9\) and \(\alpha(T_i)=5n_i/9\). Each component is tight (and hereditary-tight).

### HT.7 — \((R,D)\) budget \(\le 0\) — `ESTABLISHED`

Let \(R,D\subseteq T\) be a valid move, \(r=\lvert R\rvert\), \(d=\lvert D\rvert\). Phase IX Ass3 gives
\[
\alpha(T)\;\ge\;\alpha(T-R-D)+r.
\]
If \(R\cup D\neq T\), heredity on the nonempty remainder supplies \(\alpha(T-R-D)\ge 5(n-r-d)/9\); if \(R\cup D=T\), the empty remainder has \(\alpha=0=5\cdot 0/9\). In either case
\[
9a\;\ge\;5(n-r-d)+9r=5n+4r-5d\implies S(T)=9a-5n\;\ge\;4r-5d.
\]
But \(S(T)=0\), so \(4r-5d\le 0\).

---

## 2) Degree, leaves, and budget corollaries

### HT.8 — deg-1 not banned — `REFUTED` as a forced ban

Take \(\deg(x)=1\) with unique edge \(\{x,y,z\}\). The T5 move \(R=\{x\}\), \(D=\{y\}\) is valid with budget \(4-5=-1\le 0\), so HT.7 does **not** forbid it. Explicitly:
\[
\alpha(T)\;\ge\;\alpha(T-\{x,y\})+1\;\ge\; g(9k-2)+1=(5k-1)+1=5k,
\]
which matches \(a=5k\) and yields no contradiction. Partners of a deg-1 leaf may be essential in \(T-x\): then \(\alpha(T-\{x,y\})=5k-1\) on \(9k-2\) verts (slack \(1\)), which meets \(g\) — allowed.

**Preserve OL-46/47.** This is consistent with residue-2 CE geometry (T5 misses residue \(2\); twin tight cores from T7). Hereditary-tight theory does **not** upgrade to a full \(\delta\ge 2\) ban.

### HT.9 — two-leaf pendant and T6 shared-hub — `ESTABLISHED` banned

| Config | \(R\) | \(D\) | budget |
|---|---|---|---|
| Two-leaf pendant \(\{v,x,y\}\) with \(\deg(x)=\deg(y)=1\) | \(\{x,y\}\) | \(\{v\}\) | \(+3\) |
| T6: distinct leaves sharing hub \(v\) | \(\{x,w\}\) | \(\{v\}\) | \(+3\) |
| Isolated vertex | \(\{v\}\) | \(\emptyset\) | \(+4\) |

All have budget \(>0\), contradicting HT.7. Isolated single-edge components are also forbidden by HT.6 (component size must be \(0\bmod 9\)).

### HT.10 — deg-2 — `INCOMPLETE`

No budget identity forces \(\delta\ge 3\). A deg-2 vertex can participate in valid moves whose budgets stay \(\le 0\) (e.g. delete both partners of one incident edge and restore the vertex: \(r=1,d=2\), budget \(4-10=-6\)). Whether hereditary-tight \((4,5)\) geometry forces higher minimum degree is open.

---

## 3) Separators and cut vertices

Notation as in the cut-vertex / 1-separator audit: \(v\) a 1-separator, pieces \(H_i\) on \(B_i\cup\{v\}\), \(m_i=\lvert B_i\rvert\), \(a_i=\alpha(H[B_i])\), \(b_i=\alpha(H[B_i\cup\{v\}]-v)\) wait — standard: \(a_i=\alpha(H_i-v)\), \(b_i=\alpha\) of sets in the piece avoiding the patterns that conflict with taking \(v\). Use the audited trichotomy:

- \(S_=\): pieces with \(b_i=a_i\);
- \(S_<\): pieces with \(b_i<a_i\).

### HT.11 — pure 1-separator types banned — `ESTABLISHED`

**All \(b_i=a_i\).** Density: \(\alpha(T)\ge 1+\sum 5m_i/9=1+5(n-1)/9=(5n+4)/9>5n/9\), contradicting tightness. Ceil form likewise \(\ge 1+g(n-1)\ge g(n)+0\) with a strict density surplus; independent check finds **zero** equality cases for \(n\equiv 0\pmod 9\), \(n\le 54\).

**All \(b_i<a_i\).** Density: \(\alpha\ge\sum 5(m_i+1)/9=5(n-1+t)/9\ge 5(n+1)/9>5n/9\). Same: zero ceil-equality samples for \(n\equiv 0\pmod 9\), \(n\le 54\).

### HT.12 — mixed 1-separators — `INCOMPLETE`

For mixed \(S_<\neq\emptyset\neq S_=\), the audited lower bound is
\[
\alpha\;\ge\;\sum_{S_<}g(m_i+1)+\sum_{S_=}g(m_i)\;\ge\; g\bigl(n-1+\lvert S_<\rvert\bigr).
\]
When \(\lvert S_<\rvert=1\) this can equal \(g(n)=5n/9\). Explicit ceil-equality profiles exist, e.g.
\[
(m_1,m_2)=(8,9)\quad(S_<=\{1\}),\qquad n=18,\quad\text{lower}=10=g(18),
\]
and infinite families with \(m_{\mathrm{lt}}\equiv 8\pmod 9\) and remaining block sizes \(\equiv 0\pmod 9\) (sampled \(76\) equalities for \(n\le 54\), \(t\le 3\)). So the 1-separator calculus does **not** forbid all mixed gluings of hereditary-tight sets. Realizability of any such equality profile as a \((4,5)\) AP-hypergraph is **`INCOMPLETE`**.

### HT.13 — Berge cut vertices — `INCOMPLETE`

Same caveat as Phase III / cut-vertex audit: without an AP argument ruling out crossing edges through \(v\), “cut vertex” is weaker than “1-separator.” Ceiling-tightness of ordinary cut splits (Lemma 7A style) still holds under heredity, but freeness does not.

---

## 4) AP density, MIS flexibility, orientations, realizability

### HT.14 — edge density — `ESTABLISHED` / sharpness `INCOMPLETE`

For any \((4,5)\)-set, Ma–Tang hereditary midpoint counting gives that every vertex subset \(S\) spans at most \(\lvert S\rvert-2\) edges. In particular \(e(H[T])\le n-2=9k-2\). Linearity is free from the \((4,5)\) hypothesis. No tighter combinatorial density forced by slack \(0\) alone is proved here.

### HT.15 — MIS flexibility — omitability `ESTABLISHED`; containment `INCOMPLETE`

From HT.2–HT.3:
- every vertex is omitted from some MIS (`ESTABLISHED`);
- the intersection of all MISs is empty (`ESTABLISHED`);
- \(\alpha\) is stable under every single-vertex deletion (`ESTABLISHED`).

Whether every vertex also **belongs** to some MIS is not forced by slack \(0\) + heredity alone: a vertex can fail to enter any MIS while still satisfying \(\alpha(T-v)=\alpha(T)\) (every size-\(a\) set in \(T-v\) blocks it). AP-specific forcing of containment is **`INCOMPLETE`**.

### HT.16 — orientations / kernel realizability — `INCOMPLETE`

Abstract hereditary-tight 3-graphs need not admit an injective midpoint orientation with weak-Sidon / exact AP realization (Phase II–III arithmetic realizability). Forced collisions, forced 2-sums, and AP-closure remain the filters; no complete classification for the tight residue class \(n=9k\) is claimed.

### HT.17 — existence — `INCOMPLETE`

Whether any tight \((4,5)\)-set of size \(9,18,27,\ldots\) exists is the content of Phase X Ass5. This structural audit assumes tightness and derives consequences; it neither constructs nor forbids examples. (T7/T8 show that **if** certain CEs exist then hereditary-tight induced subsets are forced — conditional existence inside hypothetical CEs, not unconditional existence in \(\mathbb R\).)

---

## 5) Arbitrary tight vs hereditary-tight

| Property | Arbitrary tight | Hereditary-tight |
|---|---|---|
| \(\lvert T\rvert\equiv 0\pmod 9\) | yes | yes |
| \(\alpha(T-v)=\alpha(T)\) | no (needs \(g(n-1)\)) | yes |
| Drop \(\le\lfloor 5r/9\rfloor\) | no | yes |
| No isolate | no (arith. possible) | yes |
| Components tight | no (needs lower bounds) | yes |
| \((R,D)\) budget \(\le 0\) | no (needs lower bound on remainder) | yes |

Moral: **hereditary \(g\) is the load-bearing hypothesis.** Tightness alone is a Diophantine condition; the structural package is a hereditary-tight package. Inside size-min CEs, T7/T8 supply hereditary-tight sets automatically.

---

## 6) Relation to T7 / T8

| Source | Hereditary-tight sets produced |
|---|---|
| T7 (res \(2\), deg-1 \(x\)) | \(H-\{x,y\}\) and \(H-\{x,z\}\), each of size \(9k\), \(\alpha=5k\) |
| T8 (res \(1\)) | every \(H-v\), size \(9k\), \(\alpha=5k\) |

Each such set inherits HT.1–HT.7. In particular, under T8 every codimension-1 subset is hereditary-tight, so every vertex of the ambient CE is omitable in that \(9k\)-set’s MIS family, matching T8’s “no essential vertex” corollary. Twin T7 cores each satisfy the nonpositive \((R,D)\) budget; their overlap \(I\) is slack-\(5\), not tight.

**No kill from structure alone.** HT.1–HT.7 constrain the skeleton of any residual CE that produces tight pieces; they do not contradict T7/T8’s numerical sandwiches, and they do not finish residue-1 / residue-2 unrealizability (`INCOMPLETE`, as in the T7/T8 audit).

---

## 7) OL-46/47 preservation checklist

| Preserved claim | Status left untouched |
|---|---|
| T5: no deg-1 off residue \(2\) | `ESTABLISHED` |
| Ass1 forward equivalence | `ESTABLISHED` |
| Conjecture A / B(\(t=1\)); no deg-1 at \(n=11\) | `ESTABLISHED` |
| Multi-pair Lemmas A/B; Conjecture B for \(t\ge 2\) | `INCOMPLETE` / Step-1 `REFUTED` |
| Full \(\delta\ge 2\) in every size-minimal CE | `INCOMPLETE` |
| Deg-1 inside hereditary-tight sets | **not banned** (HT.8) |

---

## 8) Independence / method

- No OPL or `Erdos-757-Research` lemma files consulted.
- All \(g\)/slack/floor identities verified by exact `ceil`/`floor` arithmetic on this VM for \(k=1..40\) (claim HT.4 sharpness to \(k=39\) full \(r\)-range).
- 1-separator equality census: brute force over piece sizes \(m_i\le 29\), \(t\le 3\), \(n\le 54\).
- Logical sandwiches use hereditary \(g\), additivity over components, and the audited Phase IX \((R,D)\) restore theorem.
- No new claim of full deg-1 ban; no existence claim for tight \((4,5)\)-sets.

---

## 9) Plain-language summary

A *tight* piece is one that sits exactly on the \(5/9\) fuel line. If that piece also inherits the “every smaller subset meets the ceiling” rule (as every proper induced subset of a smallest counterexample does), then a rigid checklist snaps into place: its size is a multiple of nine; you can delete any single point without lowering the independence number; deleting \(r\) points costs at most \(\lfloor 5r/9\rfloor\); there are no lonely isolates; every connected component is itself tight; and any legal “delete some partners, restore some leaves” move must have nonpositive tax \(4\lvert R\rvert-5\lvert D\rvert\). That last rule kills two-leaf pendants and shared-hub double leaves, but **not** ordinary deg-1 leaves (tax \(-1\)). Mixed one-point gluings and actual existence of tight \((4,5)\) examples stay open — exactly the gaps Assignments 4–5 are meant to press.
