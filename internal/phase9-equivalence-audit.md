---
cursor:
  subagentId: "bc-f1745175-ecdd-5ae1-b2a1-13aa9f67d6ca"
---

# Phase IX Assignment 1 — equivalence audit

**Worker**: `bc-f1745175-ecdd-5ae1-b2a1-13aa9f67d6ca`  
**Task**: OL-40 — adversarial audit of residue-2 deg-1 ↔ slack-5 blocker ⨝ three-point slack-4 nonblocker.  
**Workspace**: no `Erdos-757-Research` checkout on this VM; theory pulled from Project-store audits/drafts only.  
**Independence**: Open Problems Lab repo not used.

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

**Sources read**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-repaired-degree-one.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/repaired-deg1-t5-t6-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-separator-slack-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-piece-reduction-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two_separator_slack-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/minimal-counterexample-lemmas-draft.md`

Missing requested paths `theory/lemmas/two_separator_slack.md`, `minimal_counterexample.md`: no research checkout present; content recovered from the store drafts/audits above.

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Three-point piece: \(m=1\), profile \((1,1,1,0)\), slack \(4\), deficit \(1\) | **`ESTABLISHED`** |
| 2 | Large piece: \(\|I\|=9k-1\), \(\alpha(H[I])=5k\), profile \((5k,5k-1,5k-1,5k-1)\), slack \(5\) | **`ESTABLISHED`** |
| 3 | \(\{y,z\}\) is an edge-supported 2-separator of \(H\) with interiors \(\{x\}\) and \(I\) | **`ESTABLISHED`** |
| 4 | In a size-minimal CE, that separator has exactly \(k=2\) pieces (I is a single piece) | **`ESTABLISHED`** |
| 5 | Forward: every deg-1 in a size-minimal CE yields precisely slack-5 blocker ⨝ 3-pt slack-4 nonblocker | **`ESTABLISHED`** |
| 6 | Converse (profiles + edge-supported glue): join has \(\alpha=g(n)-1\), hence is a CE | **`ESTABLISHED`** |
| 7 | Converse: such a join is automatically a *size-minimal* CE | **`REFUTED`** (as automatic) |
| 8 | AP/(4,5) realizability of a slack-5 blocker with that profile | **`INCOMPLETE`** |
| 9 | Full residue-2 deg-1 ban via this equivalence alone | **`INCOMPLETE`** (reduces the problem; does not solve it) |

---

## 0) Setup and notation

\(g(n)=\lceil 5n/9\rceil\). \(H\) is a **size-minimal** \(\textbf{(C}_{5/9}\textbf{)}\) counterexample: \(\alpha(H)=g(n)-1\), and every proper nonempty induced AP-subhypergraph obeys \(\alpha\ge g(\cdot)\).

By T5 (`ESTABLISHED`, Phase VIII), a deg-1 vertex can occur in a size-minimal CE only when \(n\equiv 2\pmod 9\). Write \(n=9k+2\) (\(k\ge 1\)), so \(\alpha(H)=5k+1\) and \(g(n)=5k+2\).

Let \(\deg(x)=1\) with unique edge \(\{x,y,z\}\). Set \(S=\{y,z\}\) and \(I=V(H)\setminus\{x,y,z\}\).

**Interior profile** of a piece \(H[B\cup S]\) (as in the T1–T2 audit): \(a,b,c,d\) are max \(|J\cap B|\) for boundary states \(00,10,01,11\). Slack \(s=9a-5m\) with \(m=|B|\). A **blocker** has profile \((a,a-1,a-1,a-1)\); a **nonblocker** has \(b=c=a\) and \(d\le a\).

---

## 1) Three-point piece — `ESTABLISHED`

Piece \(H_j:=H[\{x,y,z\}]\), interior \(B=\{x\}\), boundary \(S=\{y,z\}\), single edge \(\{x,y,z\}\).

| State | May take \(x\)? | Interior size |
|---|---|---|
| \(00\) (omit \(y,z\)) | yes (edge incomplete) | \(a=1\) |
| \(10\) (take \(y\), omit \(z\)) | yes | \(b=1\) |
| \(01\) (take \(z\), omit \(y\)) | yes | \(c=1\) |
| \(11\) (take \(y,z\)) | **no** (edge complete) | \(d=0\) |

- Interior size \(m=1\).
- Profile \((a,b,c,d)=(1,1,1,0)\): nonblocking shape with \(b=c=a\).
- Slack \(s=9\cdot 1-5\cdot 1=4\) (equals tight slack \(s(1)\)).
- Joint-boundary deficit \(a-d=1\).

All four claimed values are forced by the unique-edge incidence geometry; no CE hypothesis needed here.

---

## 2) Large piece — `ESTABLISHED`

Piece \(H_*:=H-x=H[I\cup\{y,z\}]\), interior \(I\), boundary \(S=\{y,z\}\).

### 2.1 Size and \(\alpha(H[I])\)

\[
|I|=n-3=9k-1.
\]
Minimality ⇒ \(\alpha(H[I])\ge g(9k-1)\). Exact ceiling: \(g(9k-1)=\lceil 5k-5/9\rceil=5k\).

**Safe add of \(x\)** (upper bound): if \(J\subseteq I\) is independent of size \(\alpha(H[I])\), then \(J\cup\{x\}\) is independent in \(H\) (the unique \(x\)-edge needs \(y\) or \(z\)). Hence
\[
\alpha(H)\;\ge\;\alpha(H[I])+1\implies\alpha(H[I])\;\le\;\alpha(H)-1=5k.
\]
**Sandwich:** \(\alpha(H[I])=5k\). (Same value as \(\beta=\alpha(H-\{x,y,z\})=g(n-3)\) from the residue-2 geometry audit; this route uses only minimality + safe add.)

Verified for all \(k\in[1,199]\): \(g(9k-1)=5k\), \(g(n-3)=5k\).

### 2.2 Blocking profile \((5k,5k-1,5k-1,5k-1)\)

Inherited (`ESTABLISHED`, Assignment 2 / residue-2 geometry): \(\alpha(H-x)=\alpha(H)=5k+1\), and both \(y,z\) are **essential** in \(H-x\).

Write \(a_*=\alpha(H[I])=5k\). Then
\[
\alpha(H-x)=\max(a_*,\,1+b_*,\,1+c_*,\,2+d_*)=5k+1.
\]
Essentiality of \(z\) forbids any size-\((5k+1)\) independent set of \(H-x\) that contains \(y\) and omits \(z\), so \(b_*\le 5k-1\); symmetrically \(c_*\le 5k-1\). Thus \(1+b_*,1+c_*\le 5k\). The only way to reach \(5k+1\) is \(2+d_*=5k+1\), i.e. \(d_*=5k-1\). Combined with \(d_*\le\min(b_*,c_*)\le 5k-1\):
\[
b_*=c_*=d_*=5k-1.
\]
Profile \((5k,5k-1,5k-1,5k-1)\): the T2 **blocking** shape.

### 2.3 Slack 5

\[
s_*=9\cdot 5k-5(9k-1)=5.
\]
Also equals tight slack on residue \(m\equiv 8\pmod 9\). Matches the residue-2 geometry core-slack identity \(s(\text{core})=5\).

---

## 3) Edge-supported separator — `ESTABLISHED`

Partition \(V\setminus S=\{x\}\sqcup I\).

- The unique \(x\)-edge \(\{x,y,z\}\) lies in \(\{x\}\cup S\).
- Every other edge omits \(x\) (degree 1), hence lies in \(I\cup S\).

So \(S=\{y,z\}\) is an **edge-supported** 2-separator, and \(H\) is the gluing of \(H_*\) and \(H_j\) over \(S\).

**Exactly two pieces in a size-minimal CE.** If a finer edge-supported partition of \(I\) existed, one would have \(k\ge 3\) pieces. The two-piece reduction (`ESTABLISHED`) forbids that in a size-minimal CE. Hence \(I\) is a single interior piece: the unique T2-blocker.

Gluing check (all four states give the same value):
\[
\begin{align*}
00&:\ a_*+a_j=5k+1,\\
10&:\ 1+(5k-1)+1=5k+1,\\
01&:\ 1+(5k-1)+1=5k+1,\\
11&:\ 2+(5k-1)+0=5k+1.
\end{align*}
\]
So \(\alpha(H)=5k+1=g(n)-1\). Total slack \(s_*+s_j=5+4=9\), matching the residue-2 T1 budget \(9(g(n)-1)-5(n-2)=9\).

---

## 4) Forward equivalence — `ESTABLISHED`

**Theorem (forward).** Let \(H\) be a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) CE containing a deg-1 vertex \(x\) with unique edge \(\{x,y,z\}\). Then necessarily \(n=9k+2\), and with boundary \(S=\{y,z\}\) the hypergraph \(H\) is exactly the edge-supported join of

- a slack-\(5\) blocker \(H-x\) with interior profile \((5k,5k-1,5k-1,5k-1)\), and
- a three-point slack-\(4\) nonblocker \(H[\{x,y,z\}]\) with profile \((1,1,1,0)\) and deficit \(1\).

No other profiles are possible for these pieces under the CE hypotheses. Multiple matching leaves (allowed by T6 classification) each induce their own such presentation with their own partner-boundary.

---

## 5) Converse — CE yes, minimal CE no

### 5.1 Abstract join violates \(5/9\) — `ESTABLISHED`

**Hypothesis.** Abstract 3-uniform pieces \(H_*\) (interior size \(9k-1\), profile \((5k,5k-1,5k-1,5k-1)\)) and \(H_j\) (the three-point nonblocker above), glued over a 2-set \(S\) with **edge-supported** gluing (no crossing edges).

Then the four-state formula forces \(\alpha(H)=5k+1=g(9k+2)-1\). So \(H\) is a counterexample to \(\alpha\ge g(n)\).

If moreover the vertex set is a \((4,5)\)-set whose AP-hypergraph realizes this join, it is an Erdős #757 CE. The \((4,5)\) hypothesis is needed for problem-CE status, not for the numerical \(\alpha\) vs \(g\) comparison.

### 5.2 Not automatically size-minimal — `REFUTED` as automatic

Size-minimality requires \(\alpha\ge g\) on **every** proper induced subhypergraph. The join hypotheses control only the global \(\alpha\) and the two piece profiles. In particular:

- \(H-x\) itself is *tight*, not a CE: \(|V(H-x)|=9k+1\), \(g(9k+1)=5k+1=\alpha(H-x)\).
- The three-point piece is tight: \(g(3)=2=\alpha(H_j)\).
- Other proper subsets (e.g. a proper subset of the blocker interior, or a different cut) are unconstrained by the join arithmetic and may already violate \(g\).

Therefore “profiles + edge-supported + \((4,5)\)” ⇒ **CE**, not ⇒ **size-minimal CE**. The kickoff’s caution is correct; any claim that the converse yields a minimal CE is **`REFUTED`**.

### 5.3 Realizability — `INCOMPLETE`

Whether a slack-5 AP-blocker of profile \((5k,5k-1,5k-1,5k-1)\) exists inside a \((4,5)\)-set (so that the join can occur) remains open — same realizability gap as in the T1–T2 audits. The equivalence identifies the residue-2 deg-1 problem with the three-point attachment problem; it does not by itself produce or forbid an example.

---

## 6) Numerical example \(k=1\), \(n=11\)

| Object | Value |
|---|---|
| \(n\) | \(11\) |
| \(g(n)\) | \(7\) |
| \(\alpha(H)\) for CE | \(6\) |
| Three-point: \(m,a,b,c,d,s,\delta\) | \(1,\ (1,1,1,0),\ 4,\ 1\) |
| Large: \(\|I\|,\ a_*,\ \text{profile},\ s_*\) | \(8,\ 5,\ (5,4,4,4),\ 5\) |
| \(\alpha(H-x)=g(10)\) | \(6\) (tight, not a CE) |
| Glue \(\alpha\) | \(\max(5+1,\ 1+4+1,\ 1+4+1,\ 2+4+0)=6=g(11)-1\) |
| Total slack | \(5+4=9\) |

Exact identities checked for all \(k\in[1,199]\): \(g(9k+2)=5k+2\), \(g(9k-1)=5k\), \(s_*=5\), \(s_j=4\), budget \(=9\).

---

## 7) Adversarial notes (what was checked and rejected)

1. **Wrong slack on the three-point.** Tight slack at \(m=1\) is \(4\), not \(0\); deficit \(1\) uses leftover slack exactly as a nonblocker with \(s=4\) may. No contradiction with “essential interior forbids \(s\le 3\)” — that lemma does not apply at slack \(4\), and the three-point’s “mandatory” interior point \(x\) is mandatory only in the \(00\) sense among size-\(1\) sets; state \(11\) correctly drops it.
2. **Large piece is not itself a CE.** Calling it a “slack-5 blocker” means *piece role in a 2-separator*, not “counterexample hypergraph.” Confusing the two would incorrectly predict \(\alpha(H-x)<g(n-1)\).
3. **Safe-add sandwich does not need essentiality** for \(\alpha(H[I])=5k\); essentiality is needed for the off-diagonal profile entries \(b=c=d=a-1\).
4. **Pack of matching leaves** still gives one such join *per leaf*; the forward claim is not “unique separator in \(H\)”, but “each deg-1 induces this join presentation.”
5. **No Erdos checkout** ⇒ no silent dependence on OPL lemma files; all cited facts live in Project-store audits with prior `ESTABLISHED` tags (T5, essential neighbors, T1–T2, two-piece reduction, residue-2 geometry).

---

## 8) Plain-language summary

At the awkward sizes \(n=9k+2\), a lonely point really is the same picture as attaching the tiny triple \(\{x,y,z\}\) to the rest of the graph along the two partners. The tiny piece always looks like a “reluctant” three-point block (happy to take either partner alone, refuses both, slack \(4\)). The rest, after deleting the lonely point, is forced to be the unique expensive “blocker” block with slack exactly \(5\) and profile \((5k,5k-1,5k-1,5k-1)\). Glue them and you get independence number exactly one under the \(5/9\) ceiling — a counterexample shape.

Running the glue in reverse: any such edge-supported attachment with those profiles is automatically a counterexample to the ceiling, but it need **not** be a *smallest* counterexample. Whether such a blocker actually occurs in a real \((4,5)\) AP-hypergraph is still open — so the residue-2 deg-1 gap is now the same open problem as “can you attach \(\{0,1,2\}\) to a slack-5 blocker?”, not a second problem.

---

## 9) Files

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md` | This audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md` | User-facing verdict (appended) |
