---
cursor:
  subagentId: "bc-d963d725-53eb-55ec-8e9c-1e54e9d892bf"
---

# Phase V audit: exactly-two-pieces reduction (Erdős #757)

**Auditor**: worker `bc-d963d725-53eb-55ec-8e9c-1e54e9d892bf`  
**Task**: OL-25 — independently audit the claim that a size-minimal counterexample with an edge-supported 2-separator has exactly \(k=2\) nonempty interior pieces.

**Primary sources**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-separator-slack-audit.md` (T1–T3 established)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase5-user-argument-t1-t3.md` (T1–T3 sketch)
- Background: `two_separator_slack-draft.md`, `separator_boundary_dp-draft.md`

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## 0) Claim under audit

**User claim.** A size-minimal counterexample admitting an edge-supported 2-separator must have exactly \(k=2\) nonempty interior pieces.

**User sketch.** T1–T2 give a unique blocking piece and at least one nonblocking piece with joint-boundary deficit \(a-d\ge 1\). Let \(U\) be the induced union of just those two pieces (including both boundary vertices). Combined profile forces \(\alpha(U)=a_*+a_j\) (00 maximizing). Combined slack \(\le 9<10\) needed to meet \(g(|V(U)|)\) after adding both boundary vertices, so \(U\) is itself a counterexample; extra pieces would contradict \(|V|\)-minimality.

---

## 1) Setup (inherited, aligned)

Notation as in the T1–T3 audit. \(H\) is a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample; \(S=\{u,v\}\) is an **edge-supported** 2-separator with nonempty interiors \(B_1\sqcup\cdots\sqcup B_k\) (\(k\ge 2\)); interior profiles \((a_i,b_i,c_i,d_i)\); slack \(s_i=9a_i-5m_i\).

From the prior audit (accepted here as given):

- **T1**: \(\alpha(H)=\sum a_i=g(n)-1\) (00 maximizing), all surviving residues.
- **T2**: unique blocker \(H_*\) with interior profile \((a_*,a_*-1,a_*-1,a_*-1)\); every other piece has \(b_i=c_i=a_i\) and \(d_i\le a_i\).
- Total slack \(\sum s_i\in\{5,9,8,7,6\}\) for \(n\bmod 9\in\{1,2,4,6,8\}\), always \(\le 9\).
- **T3**: residue \(1\) admits no such separator (so any surviving example has residue in \(\{2,4,6,8\}\)).

All steps below keep the edge-supported hypothesis. Crossing edges through \(S\) break the 4-state gluing, same caveat as before.

---

## 2) Missing one-liner: some nonblocker has \(a-d\ge 1\)

T1–T2 as written do **not** literally package “\(a_j-d_j\ge 1\) for some nonblocker.” That needs one line, parallel to T3 but **without** needing zero slack:

**Lemma (joint deficit exists).** Under T1+T2 with \(k\ge 2\), some nonblocking piece \(H_j\) satisfies \(d_j\le a_j-1\) (i.e. \(a_j-d_j\ge 1\)).

**Proof.** Suppose every nonblocker has \(d_i=a_i\). Then
\[
\alpha(H)\ge 2+\sum_i d_i = 2+(a_*-1)+\sum_{i\neq *}a_i = 1+\sum_i a_i=\alpha(H)+1,
\]
contradiction.

| Status | `ESTABLISHED` (given T1+T2) |
|---|---|

This is the correct content of the sketch’s “positive joint-boundary deficit” hypothesis.

---

## 3) Two-piece induced union \(U\)

Fix the unique blocker \(H_*\) and any nonblocker \(H_j\) with \(a_j-d_j\ge 1\). Let
\[
U:=H\bigl[B_*\cup B_j\cup S\bigr],\qquad M:=m_*+m_j,\qquad N:=|V(U)|=M+2.
\]
Edge-supported ⇒ every edge of \(U\) lies in \(B_*\cup S\) or \(B_j\cup S\), so \(U\) is exactly the 2-piece gluing of \(H_*\) and \(H_j\). As an induced AP-subhypergraph on a \((4,5)\)-subset, \(U\) is a legitimate \(\textbf{(C}_{5/9}\textbf{)}\) instance.

### 3.1 Combined profile / 00 maximizing on \(U\)

Interior glue:
\[
\begin{align*}
a_U&=a_*+a_j,\\
b_U&=(a_*-1)+a_j,\\
c_U&=(a_*-1)+a_j,\\
d_U&=(a_*-1)+d_j\le (a_*-1)+(a_j-1)=a_*+a_j-2.
\end{align*}
\]
Hence
\[
\alpha(U)=\max\bigl(a_U,\ 1+b_U,\ 1+c_U,\ 2+d_U\bigr)=a_*+a_j,
\]
with 00 maximizing (10/01 tie; 11 cannot exceed). Sketch’s \(\alpha(U)=a_*+a_j\) is correct.

| Status | `ESTABLISHED` |
|---|---|

### 3.2 Slack \(\le 9\) forces \(U\) to be a counterexample

Combined slack \(s_U:=s_*+s_j\le\sum_i s_i\le 9\), and
\[
9\alpha(U)-5M=s_U\le 9\implies \alpha(U)=\frac{5M+s_U}{9}.
\]
Write \(5M=9q+r\) with \(0\le r\le 8\). Then \(g(N)=\lceil(5M+10)/9\rceil=q+2\) for every \(r\) (since \(10\le r+10\le 18\)). Integrality of \(\alpha(U)\) forces \(r+s_U\in\{0,9\}\) when \(0\le s_U\le 9\), so
\[
\alpha(U)\in\{q,\ q+1\}= \{g(N)-2,\ g(N)-1\}.
\]
In all cases \(\alpha(U)\le g(N)-1\): **\(U\) is a counterexample**.

Equivalently: meeting \(\alpha\ge g(M+2)\) with this 00-tight glue would require \(s_U\ge 10\). The global wallet never supplies 10 chips.

Independently checked on this VM for all \(M\in[1,200]\) and admissible \(s\le 9\): zero failures of \(\alpha\le g(M+2)-1\); many \(s\ge 10\) examples do meet the bound.

| Status | `ESTABLISHED` |
|---|---|

### 3.3 Extra pieces contradict \(|V|\)-minimality

If \(k\ge 3\), then \(N=m_*+m_j+2<n\), so \(U\) is a strictly smaller counterexample, contradicting size-minimality of \(H\).

Therefore \(k=2\): the separator has exactly the blocker and one nonblocker, and that nonblocker must satisfy \(a-d\ge 1\) (else §2 fires on \(H\) itself).

| Status | `ESTABLISHED` (given T1+T2) |
|---|---|

---

## 4) Corrected / salvaged statement

> **Lemma (exactly two pieces).**  
> Let \(H\) be a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample admitting an edge-supported 2-separator \(S=\{u,v\}\). Then that separator has **exactly two** nonempty interior pieces: the unique T2-blocker \(H_*\) with interior profile \((a_*,a_*-1,a_*-1,a_*-1)\), and a unique nonblocker \(H_j\) with \(b_j=c_j=a_j\) and \(a_j-d_j\ge 1\). In particular \(H\) is exactly the gluing of those two pieces over \(S\).

**User claim as stated**: `ESTABLISHED`, with the sharpening above and with the §2 deficit corollary made explicit.

**Scope caveats (not failures of the claim):**
- Edge-supported only — ordinary Berge 2-cuts with crossing edges remain `INCOMPLETE` (same as T1–T3 audit).
- Does not yet kill residues \(\{2,4,6,8\}\); it only collapses \(k\ge 3\) down to a two-piece problem.
- Does not address AP-realizability of the surviving two-piece profiles.

---

## 5) Sketch checklist

| Step in user sketch | Verdict |
|---|---|
| T1–T2 ⇒ unique blocker | `ESTABLISHED` (prior audit) |
| T1–T2 ⇒ some nonblocker with \(a-d\ge 1\) | `ESTABLISHED` after one-line §2 corollary (not literally in T2 text) |
| \(\alpha(U)=a_*+a_j\) with 00 max | `ESTABLISHED` |
| Combined slack \(\le 9<10\) ⇒ \(U\) is a CE | `ESTABLISHED` |
| Extra pieces contradict minimality ⇒ \(k=2\) | `ESTABLISHED` |

No refutation found. No hidden residue restriction: the reduction applies whenever T1+T2 hold (including the already-banned residue \(1\), where it is moot).

---

## 6) Scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Joint-deficit corollary (\(a_j-d_j\ge 1\) some nonblocker) | `ESTABLISHED` |
| 2 | Two-piece union \(U\) has \(\alpha(U)=a_*+a_j\) (00 max) | `ESTABLISHED` |
| 3 | \(s_U\le 9\Rightarrow\alpha(U)\le g(\|V(U)\|)-1\) | `ESTABLISHED` |
| 4 | \(k\ge 3\Rightarrow\) smaller CE, contradiction | `ESTABLISHED` |
| 5 | Exactly \(k=2\) (blocker + one deficit nonblocker) | `ESTABLISHED` |
| 6 | Same for ordinary Berge 2-cuts | `INCOMPLETE` |
| 7 | Elimination of residues \(\{2,4,6,8\}\) | `INCOMPLETE` (out of scope) |

---

## 7) Plain-English summary

Once T1–T2 are in hand, an edge-supported 2-separator in a smallest counterexample has one “expensive” block (the blocker) and some number of cheap blocks. If every cheap block were happy to take both boundary vertices, the “take both” setting would overshoot the legal maximum — so at least one cheap block must refuse the joint boundary by at least one vertex. Glue **just** the expensive block to that one reluctant cheap block. That two-block subgraph already saturates “take neither” at its independence number, and it inherits at most the global tolerance budget of \(\le 9\) chips — one chip short of what you need to clear the \(5/9\) bar after putting both boundary vertices back. So that subgraph is already a counterexample. If any third block existed, this subgraph would be strictly smaller than \(H\), contradicting minimality. Hence a minimal counterexample can carry an edge-supported 2-separator only as a pure two-piece glue: one blocker and one reluctant nonblocker.
