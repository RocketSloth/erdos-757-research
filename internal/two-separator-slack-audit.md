---
cursor:
  subagentId: "bc-f46147e4-f745-53f7-b582-65567755e7bd"
---

# Phase V audit: two-separator slack / T1–T3 (Erdős #757)

**Auditor**: worker `bc-f46147e4-f745-53f7-b582-65567755e7bd`  
**Task**: OL-22 — independently audit the user’s Phase V T1–T3 argument for edge-supported 2-separators.

**Primary source (audit target)**:
- `/cursor/stores/self/internal/phase5-user-argument-t1-t3.md`

**Contrast / background**:
- `/cursor/stores/self/internal/two_separator_slack-draft.md` (toolkit draft: T1 only for \(n\not\equiv 2\); skeptical of T3)
- `/cursor/stores/self/internal/separator_boundary_dp-draft.md` (4-state gluing)
- `/cursor/stores/self/internal/cut-vertex-separator-audit.md` (Phase IV: no 1-separator)

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## 0) Setup (aligned)

Let \(g(n)=\lceil 5n/9\rceil\). Let \(H=H(A)\) be a size-minimal counterexample to \(\alpha\ge g(n)\). For surviving residues \(n\bmod 9\in\{1,2,4,6,8\}\) one has \(g(n)=g(n-1)+1\), hence
\[
\alpha(H)=g(n)-1
\]
exactly (lower bound from deleting one vertex; upper bound from being a counterexample).

An **edge-supported 2-separator** is a pair \(S=\{u,v\}\) with a partition \(V\setminus S=B_1\sqcup\cdots\sqcup B_k\) (\(k\ge 2\)) such that every edge lies in some \(B_i\cup S\).

**Interior profile notation (user):** for each piece \(H_i=H[B_i\cup S]\),
\[
a_i,b_i,c_i,d_i
\]
are max interior sizes \(|I\cap B_i|\) for boundary states \(00,10,01,11\) respectively. Then
\[
\alpha(H)=\max\bigl(\sum a_i,\ 1+\sum b_i,\ 1+\sum c_i,\ 2+\sum d_i\bigr),
\]
and
\[
\alpha(H_i)=\max(a_i,\ 1+b_i,\ 1+c_i,\ 2+d_i).
\]
Always \(b_i,c_i,d_i\le a_i\) and \(d_i\le\min(b_i,c_i)\) (delete boundary vertices). Minimality gives \(a_i\ge g(m_i)\) with \(m_i=|B_i|\).

**Equivalence to toolkit totals:** toolkit \(\alpha_i(\sigma)\) includes \(|\sigma|\), so \(\alpha_i(00)=a_i\), \(\alpha_i(10)=1+b_i\), etc. The two gluing formulas agree.

All claims below are under the **edge-supported** hypothesis (not a mere Berge 2-vertex cut). Crossing edges through \(S\) would break the formula — same caveat as Phase IV for 1-separators.

---

## 1) T1 — “00 is maximizing” for all surviving residues

### 1.1 Non-exceptional residues \(n\bmod 9\in\{1,4,6,8\}\)

Here \(g(n-2)=g(n)-1\). So
\[
\sum a_i=\alpha(H-S)\ge g(n-2)=g(n)-1=\alpha(H).
\]
Hence \(\sum a_i=\alpha(H)\) and state \(00\) achieves the DP maximum (ties allowed).

| Status | `ESTABLISHED` |
|---|---|

Matches the toolkit draft’s proved half of T1.

### 1.2 Exceptional residue \(n\equiv 2\pmod 9\) — user’s Diophantine forcing

Write \(n=9k+2\). Then \(\alpha(H)=5k+1\) and \(\sum m_i=9k\). Ceiling subadditivity gives \(\sum a_i\ge g(9k)=5k\), while \(\sum a_i\le\alpha(H)=5k+1\). So \(\sum a_i\in\{5k,5k+1\}\).

**Assume for contradiction** \(\sum a_i=5k\). Combined with \(a_i\ge 5m_i/9\) and \(\sum 5m_i/9=5k\), one gets
\[
a_i=\frac{5m_i}{9}\quad\text{for every }i
\]
(hence each \(m_i\equiv 0\pmod 9\) and \(a_i=g(m_i)\)).

Full-piece minimality: \(\alpha(H_i)\ge g(m_i+2)=a_i+2\). With \(b_i,c_i,d_i\le a_i\),
\[
\max(a_i,1+b_i,1+c_i,2+d_i)\le a_i+2,
\]
and the only way to reach \(a_i+2\) is \(d_i=a_i\) (states \(10\)/\(01\) give at most \(a_i+1\)). Thus \(d_i=a_i\) for **every** piece, so
\[
\alpha(H)\ge 2+\sum d_i=2+\sum a_i=5k+2>\alpha(H),
\]
contradiction.

Therefore \(\sum a_i=5k+1=\alpha(H)\): **00 is maximizing even when \(n\equiv 2\)**.

| Status | `ESTABLISHED` |
|---|---|

**Toolkit contrast:** the toolkit draft stops at “\(00\) only forces \(\ge g(n)-2\); a CE must gain \(+1\) from a nonzero state,” and leaves that case open. The user’s argument **closes** it. The toolkit’s residual “\(00\) short by 1” picture for \(n\equiv 2\) is `REFUTED`.

**Sanity check:** for tiny \(n=11\), every partition of \(9\) into \(\ge 2\) positive parts already has \(\sum g(m_i)\ge 6=5k+1\), so the dangerous \(\sum a_i=5k\) branch is empty; the first real Diophantine danger is e.g. \(n=20\) with pieces of sizes \(9+9\).

### 1.3 Salvaged Lemma T1

> **Lemma (00-maximizing for edge-supported 2-separators).**  
> In a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample with an edge-supported 2-separator, \(\alpha(H)=\sum_i a_i=g(n)-1\). In particular the DP maximum is achieved at state \(00\).

---

## 2) Slack budget

Define \(s_i:=9a_i-5m_i\ge 0\). Under T1 (\(\sum a_i=g(n)-1\)):
\[
\sum_i s_i = 9(g(n)-1)-5(n-2).
\]
This depends only on \(n\bmod 9\). For surviving residues:

| \(n\bmod 9\) | 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| total slack \(\sum s_i\) | 5 | 9 | 8 | 7 | 6 |

Always \(\sum s_i\le 9<10\). Independently verified on this VM.

Per-block tight slack \(s(m)=9g(m)-5m\) by \(m\bmod 9\):

| \(r\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| \(s(m)\) | 0 | 4 | 8 | 3 | 7 | 2 | 6 | 1 | 5 |

| Status | `ESTABLISHED` (given T1) |
|---|---|

**Plain-English (tolerance-budget analogy).**  
Think of each piece as consuming a nonnegative integer “tolerance chip” budget \(s_i=9a_i-5m_i\). The whole graph, once 00 is known to be tight at \(\alpha=g(n)-1\), is issued a **fixed** chip total depending only on \(n\bmod 9\) — between 5 and 9 chips, never 10 or more. Spending \(\ge 5\) chips on one piece is a big purchase: the global wallet allows **at most one** such purchase.

---

## 3) T2 — unique blocking piece with profile \((a,a-1,a-1,a-1)\)

### 3.1 Step-by-step

**(A)** If every \(b_i=a_i\), then \(1+\sum b_i=1+\sum a_i=\alpha(H)+1\), contradiction. So some piece has \(b_i<a_i\). Same for \(c_i\).

| Status | `ESTABLISHED` (uses T1) |

**(B)** If \(b_i<a_i\), then \(\alpha(H[B_i\cup\{u\}])=\max(a_i,1+b_i)=a_i\). Minimality on this \((m_i+1)\)-vertex `(4,5)` instance gives \(a_i\ge g(m_i+1)\ge 5(m_i+1)/9\), hence
\[
s_i=9a_i-5m_i\ge 5.
\]
Same if \(c_i<a_i\). (Boundary-conditioned independence for state \(10\) in \(H_i\) agrees with independence in \(H[B_i\cup\{u\}]\), because edges through \(v\) are inactive when \(v\notin I\).)

| Status | `ESTABLISHED` |

**(C)** Total slack \(<10\) ⇒ at most one piece with \(s_i\ge 5\). Therefore the piece witnessing \(b<a\) and the piece witnessing \(c<a\) are the **same** unique piece \(H_*\). All other pieces have \(b_i=c_i=a_i\).

| Status | `ESTABLISHED` |

**(D)** For \(H_*\): \(s_*\le 9\) (total \(<10\), others \(\ge 0\)) ⇒ \(a_*<5(m_*+2)/9\) ⇒ \(a_*\le g(m_*+2)-1\). Full-piece minimality ⇒ \(\alpha(H_*)\ge g(m_*+2)\ge a_*+1\). With \(b_*,c_*\le a_*-1\), states \(00/10/01\) give at most \(a_*\), so state \(11\) must supply the extra: \(2+d_*\ge a_*+1\). Combined with \(d_*\le\min(b_*,c_*)\le a_*-1\) this forces
\[
b_*=c_*=d_*=a_*-1.
\]
Interior blocking profile: \((a_*,\,a_*-1,\,a_*-1,\,a_*-1)\).  
Nonblocking pieces: \((a_i,\,a_i,\,a_i,\,d_i)\) with \(d_i\le a_i\).

| Status | `ESTABLISHED` (given T1) |

### 3.2 Salvaged Lemma T2

> **Lemma (unique blocking piece).**  
> Under T1’s hypotheses, there is a unique piece \(H_*\) with interior profile \((a_*,a_*-1,a_*-1,a_*-1)\); every other piece satisfies \(b_i=c_i=a_i\).

### 3.3 Toolkit contrast / notation trap

- The toolkit’s Candidate T2 assumed \(n\equiv 2\) and \(\sum a_i=g(n)-2\) (“00 short by 1”). That premise is `REFUTED` by §1.2; the correct T2 is the user’s slack-budget uniqueness for **all** surviving residues.
- Toolkit §5 exhibits a real piece with **total** counts \((\alpha(00),\alpha(10),\alpha(01),\alpha(11))=(6,5,5,5)\), i.e. interior \((6,4,4,3)\). Independently rechecked here. That is a 00-favoring example, but it is **not** the user’s blocking profile \((a,a-1,a-1,a-1)\) in interior notation (equivalently totals \((a,a,a,a+1)\)). Do not cite that example as a witness of T2’s blocking shape.

---

## 4) T3 — no edge-supported 2-separator when \(n\equiv 1\pmod 9\)

For \(n\equiv 1\): total slack \(=5\). By T2, \(s_*\ge 5\), hence \(s_*=5\) and every nonblocking piece has \(s_i=0\).

Zero slack ⇒ \(9a_i=5m_i\) ⇒ \(m_i\equiv 0\pmod 9\) and \(a_i=5m_i/9=g(m_i)\). Full-piece minimality ⇒ \(\alpha(H_i)\ge g(m_i+2)=a_i+2\). Nonblocking pieces have \(b_i=c_i=a_i\), so the only way to reach \(a_i+2\) is \(d_i=a_i\).

Blocking piece has \(d_*=a_*-1\). The global \(11\)-state therefore satisfies
\[
\alpha(H)\ge 2+\sum d_i = 2+(a_*-1)+\sum_{i\neq *}a_i = 1+\sum_i a_i =\alpha(H)+1,
\]
contradiction. (Uses \(k\ge 2\), so at least one nonblocking zero-slack piece exists.)

| Status | `ESTABLISHED` (given T1+T2; edge-supported) |
|---|---|

**Toolkit contrast:** toolkit marked T3 “OPEN / likely false,” arguing that 00 already saturates \(\alpha=g(n)-1\) with no arithmetic contradiction. That objection is correct **as far as T1 alone goes**, but it misses the T2 profile constraints, which force an unavoidable \(+1\) on the \(11\)-glue for residue \(1\). With T1+T2, T3 is not a guess — it is proved.

### Salvaged Lemma T3

> **Lemma (residue-1 ban).**  
> A size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample admits **no** edge-supported 2-separator when \(n\equiv 1\pmod 9\).

---

## 5) What remains (residue / slack profiles)

After T1–T3, an edge-supported 2-separator in a minimal CE can exist only for
\[
n\bmod 9\in\{2,4,6,8\},
\]
with total slack budgets \(9,8,7,6\) respectively, and with the T2 shape:

| Piece role | Interior profile | Slack |
|---|---|---|
| Unique blocker \(H_*\) | \((a,a-1,a-1,a-1)\) | \(s_*\in[5,\text{total}]\) |
| Each nonblocker | \((a,a,a,d)\) with \(d\le a\) | \(s_i\in\{0,1,2,3,4\}\), sum with \(s_*\) = total |

**Why T3 does not extend immediately.** The contradiction used \(s_i=0\Rightarrow d_i=a_i\) on every nonblocker. For budgets \(>5\), leftover slack can sit on nonblockers (\(s_i\in\{1,2,3,4\}\)). For those residues, \(g(m_i+2)\le a_i+1\) is compatible with \(b_i=c_i=a_i\) without forcing \(d_i=a_i\), so the \(11\)-glue need not overshoot.

**Still open / out of scope for this audit.**
- Ordinary (Berge) 2-vertex cuts with crossing edges through \(S\).
- Further killing of \(\{2,4,6,8\}\) via AP-geometry, linearity, or explicit block realizability.
- Whether the blocking profile \((a,a-1,a-1,a-1)\) is realizable in an AP-hypergraph at the slack values T2 demands (toolkit’s computer example is a different profile).

---

## 6) Scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Gluing formula / interior vs total notation equivalence | `ESTABLISHED` |
| 2 | T1 for \(n\not\equiv 2\) (00 maximizes) | `ESTABLISHED` |
| 3 | T1 for \(n\equiv 2\) via \(a_i=5m_i/9\Rightarrow d_i=a_i\) | `ESTABLISHED` |
| 4 | Toolkit residual “00 short by 1 when \(n\equiv 2\)” | `REFUTED` |
| 5 | Slack totals \(\{5,9,8,7,6\}\) for residues \(\{1,2,4,6,8\}\) | `ESTABLISHED` |
| 6 | T2 unique blocker profile \((a,a-1,a-1,a-1)\) | `ESTABLISHED` |
| 7 | T3: no edge-supported 2-separator for \(n\equiv 1\) | `ESTABLISHED` |
| 8 | Toolkit “T3 likely false” | `REFUTED` as a verdict (argument was incomplete, not wrong about T1-only) |
| 9 | Same ban for ordinary Berge 2-cuts | `INCOMPLETE` |
| 10 | Ban / classification for \(n\in\{2,4,6,8\}\) | `INCOMPLETE` |
| 11 | Toolkit §5 profile as witness of T2 blocking shape | `REFUTED` (wrong profile / notation mismatch) |

---

## 7) Plain-English summary

Gluing several blocks along two shared vertices is like a four-position switch (take neither, only \(u\), only \(v\), or both). In a smallest counterexample the “take neither” setting already hits the legal maximum independent-set size — even in the awkward \(n\equiv 2\pmod 9\) case, because assuming it falls one short forces every block to love the “take both” setting enough to overshoot globally.

Once “take neither” is tight, the whole example gets a small fixed **tolerance budget** of at most 9 chips. Making either separator vertex costly for a block (so that block alone refuses that vertex) costs at least 5 chips. The wallet allows only one such expensive block. That unique block must look like \((a,a-1,a-1,a-1)\); every other block is happy to include \(u\) or \(v\) singly.

For \(n\equiv 1\pmod 9\) the wallet has exactly 5 chips, so every non-expensive block is forced to chip-total 0. Those zero-chip blocks must then also love “take both,” and combining them with the unique expensive block’s “take both = \(a-1\)” overshoots by 1 — contradiction. So residue \(1\) cannot carry an edge-supported 2-separator at all.

Residues \(2,4,6,8\) survive this pass, still constrained to one blocker of profile \((a,a-1,a-1,a-1)\) and a leftover slack of \(4,3,2,1\) chips among the other blocks.
