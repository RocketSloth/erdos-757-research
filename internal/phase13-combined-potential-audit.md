---
cursor:
  subagentId: "bc-54726d54-44d8-5126-94dc-7bb109f05549"
---

# Phase XIII Ass3 — Combined potential \(P(X,q)\)

**Auditor:** worker `bc-54726d54-44d8-5126-94dc-7bb109f05549`  
**Task:** OL-64 (Ass3)  
**Date:** 2026-12-02 (America/Chicago)

**Priors:** Phase XI Ass1–3 (HY + anchors \(p=n-m\)); Phase XII Ass2 (joint \(q\)); Phase XII Ass4 (threshold \(1/3000\)); Phase XII Ass5 sketch (\(\alpha\)-preserving vertex deletion, \(-4\) ledger).

**Certificate / verifier:**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass3-ass4.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass3_ass4.py`

**Independence:** no OPL / `Erdos-757-Research` checkout. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Henning–Yeo pays for Sidon capacity with three kinds of spare change that can be poured into one jar \(P\): free hinges (anchors \(p\)), bolts you can unscrew together (\(q\)), and a ledger credit when you delete \(t\) vertices that do not drop capacity (each deleted vertex costs \(4\) against the edges it takes with it). The floor becomes
\[
\alpha\ge\frac{9n+3P}{17},\qquad P=p+e(X)-4t+q.
\]
Beating the asterisked \(9001/17000\) *uniformly* still needs a density \(P/n>1/3000+\varepsilon\). Anchors alone give only \(p\ge 2\), which dies as \(2/n\to 0\). So the combined jar organises credit, but it does **not** by itself raise the unconditional constant past \(9/17\).

---

## 1) Setup

Let \(H\) be a 3-uniform linear \(F_7\)-free hypergraph on \(n\) vertices with \(m\) edges (in particular: AP-hypergraph of a \((4,5)\)-set). Write \(\alpha=\alpha(H)\), \(\tau=\tau(H)\).

**Henning–Yeo / Ma–Tang Thm 5.3:** \(17\tau\le 5n+3m\).

**Anchors (Phase XI).** For injective midpoint map, \(p:=n-m\) and
\[
\alpha\ge\frac{12n-3m}{17}=\frac{9n+3p}{17}.
\]
(The classical \(m\le n-2\) form \(\alpha\ge(9n+6)/17\) is the special case \(p\ge 2\).)

**Joint redundancy (Phase XII Ass2).** If \(F\subseteq E\) is jointly removable of size \(q\) (\(\alpha(H-F)=\alpha\)), then
\[
\alpha\ge\frac{9n+3(p+q)}{17}.
\]

**\(\alpha\)-preserving vertex deletion (Phase XII Ass5).** If \(T\subseteq V\), \(|T|=t\), and \(\alpha(H-T)=\alpha\), let \(e(X)\) be the number of edges meeting \(T\) (edges deleted on passage to \(H-T\)). Then \(\tau(H-T)=\tau-t\), \(n'=n-t\), \(m'=m-e(X)\), and HY on \(H-T\) rearranges to the \(-4t\) ledger below.

---

## 2) Combined potential inequality — `ESTABLISHED`

### Theorem C1

Assume:

1. injective midpoints so \(m=n-p\);
2. a jointly removable set of size \(q\);
3. a vertex set \(T\) of size \(t\) with \(\alpha(H-T)=\alpha\), deleting \(e(X)\) edges;

and that the same \(\alpha\) is retained after performing both the edge-removal and the vertex-deletion (order: delete \(T\), then remove a jointly removable set in the leftover, or any commute that preserves \(\alpha\) and subtracts the corresponding edges). Then
\[
\boxed{\alpha\ge\frac{9n+3P}{17},\qquad P:=p+e(X)-4t+q.}
\]

*Proof (vertex part, \(q=0\)).* HY on \(H-T\):
\[
17(\tau-t)\le 5(n-t)+3\bigl(m-e(X)\bigr)
\implies 17\tau\le 5n+3\bigl(m-e(X)\bigr)+12t.
\]
Hence
\[
\alpha=n-\tau\ge\frac{12n-3m+3e(X)-12t}{17}.
\]
Substitute \(m=n-p\):
\[
\alpha\ge\frac{9n+3\bigl(p+e(X)-4t\bigr)}{17}.
\]
The \(+3q\) credit is the Phase XII Ass2 substitution \(m\mapsto m-q\) inside the same identity (exact integer arithmetic). ∎

Certificate spot-checks: numerical identity
\[
\frac{12n-3(m-e_{\mathrm{del}})-12t}{17}=\frac{9n+3(p+e_{\mathrm{del}}-4t)}{17}
\]
for several \((n,p,e_{\mathrm{del}},t)\).

| Claim | Status |
|---|---|
| C1 under hypotheses 1–3 | **`ESTABLISHED`** |
| Same with individually removable count in place of \(q\) | **`REFUTED`** (Phase XII: joint≠individual) |
| Hypotheses automatic for every \((4,5)\)-set | **`REFUTED`** — \(\alpha(H-T)=\alpha\) is not free in general |

**Scope.** In a size-minimal CE, Phase XII Lemma V gives \(\alpha(H-v)=\alpha\) for every single vertex; multi-vertex \(\alpha(H-T)=\alpha\) needs a separate check (e.g. \(T\) avoids some fixed maximum independent set). For universal lower bounds on all \((4,5)\)-sets, the \(e(X)-4t\) term is **`CONDITIONAL`** on existence of such a \(T\).

---

## 3) Beating \(9001/17000\) — threshold — `ESTABLISHED`

Exact arithmetic (certificate):
\[
\frac{9001}{17000}-\frac9{17}=\frac1{17000},\qquad
\frac{17}{3\cdot 17000}=\frac1{3000}.
\]

From C1,
\[
\frac\alpha n\ge\frac9{17}+\frac{3}{17}\cdot\frac Pn.
\]

**Theorem C2.** Ignoring \(o(1)\) terms, the increment \(3(P/n)/17\) exceeds \(1/17000\) iff
\[
\frac Pn>\frac1{3000}.
\]
For a **uniform** strict improvement \(c_*>9001/17000\), one needs some \(\varepsilon>0\) with \(P/n\ge 1/3000+\varepsilon\) for all large instances.

Finite form: \(\frac9{17}+\frac{3P}{17n}\ge\frac{9001}{17000}\) iff \(3000P\ge n\).

| Claim | Status |
|---|---|
| Threshold identities | **`ESTABLISHED`** |
| Asymptotic need \(P/n>1/3000\) | **`ESTABLISHED`** |
| Uniform \(>9001/17000\) needs \(P/n>1/3000+\varepsilon\) | **`ESTABLISHED`** |

---

## 4) Universal density of \(P\) — `REFUTED`

**Theorem C3.** There is no universal lower bound \(P/n\ge 1/3000+\varepsilon\) available from the *forced* ingredients alone.

*Reason.* Midpoint saturation forces only \(p\ge 2\). Taking \(q=0\) and no vertex-deletion credit (\(e(X)=4t\), or \(t=0\)) gives \(P=2\). For \(n>6000\), \(2/n<1/3000\). Realizable midpoint-saturated examples exist at small \(n\) (\(A_{\mathrm{base}}\): \(p=2\), \(q=0\), no deg\(\ge 5\)); the same \(p=2\) ceiling is the Phase XI band at several jump sizes. Phase XII already refuted universal \(q/n>1/3000\) via \(A_{\mathrm{base}}\).

| Claim | Status |
|---|---|
| Universal \(P/n>1/3000\) from C1 ingredients | **`REFUTED`** |
| C1 upgrades unconditional \(c_*\) past \(9/17\) | **`INCOMPLETE`** (same obstruction as Phase XII Ass4) |
| Reweighted HY / \(9001/17000\) independently established | **`INCOMPLETE`** (no OPL) |

---

## 5) Relation to Ass4 (high-degree prune)

The term \(e(X)-4t\) is the natural home for a high-degree pruning charge: if \(T=\{v_i\}\) with \(d_i=\deg(v_i)\ge 5\) and edges meeting \(T\) are counted so that \(e(X)-4t\ge\sum(d_i-4)\), then Ass4’s factor-\(11\) charge feeds a lower bound on \(P\). See sibling audit
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-high-degree-pruning-audit.md`.

On saturated min CEs one has \(\Delta\le 4\), so that feed is empty.

---

## 6) What this does *not* do

1. Does not prove \(c_*>9/17\) or \(c_*\ge 9001/17000\).
2. Does not force large \(P/n\) in worst-case / critical examples.
3. Does not establish \(\alpha(H-T)=\alpha\) for arbitrary \(T\) outside min-CE single-vertex deletion.
4. Does not finish OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\).
5. Does not re-prove reweighted HY.

---

## 7) Verdict table (Ass3)

| ID | Statement | Status |
|---|---|---|
| C.1 | \(\alpha\ge[9n+3(p+e(X)-4t+q)]/17\) under stated hypotheses | **`ESTABLISHED`** |
| C.2 | Uniform \(>9001/17000\) needs \(P/n>1/3000+\varepsilon\) | **`ESTABLISHED`** |
| C.3 | Universal \(P/n>1/3000\) | **`REFUTED`** |
| C.4 | Unconditional constant \(>9/17\) from combined potential | **`INCOMPLETE`** |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 8) Paths

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-high-degree-pruning-audit.md` | Ass4 sibling |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass3-ass4.json` | shared certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass3_ass4.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing append |
