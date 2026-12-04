---
cursor:
  subagentId: "bc-71628482-a077-586c-a298-c53985b10b95"
---

# Independent audit: no deg-1 off residue 2

**Auditor**: worker `bc-71628482-a077-586c-a298-c53985b10b95` (OL-34)  
**Sources**:
- `/cursor/stores/self/internal/minimal-counterexample-lemmas-draft.md` (Lemma 6)
- `/cursor/stores/self/internal/phase3-audit.md` (§2.5; prior `ESTABLISHED` on the off-2 claim)
- Ceiling recomputation on this VM; linear 3-uniform enumeration for the `+1` step

**Workspace theory tree**: absent (`/agent` has no `Erdos-757-Research`).

---

## Headline

| Item | Status |
|---|---|
| **Lemma**: size-minimal CE to \(\alpha\ge g(n)=\lceil 5n/9\rceil\) has no deg-1 vertex when \(n\not\equiv 2\pmod 9\) | **`REFUTED`** (as proved by the stated ceiling reduction) |
| Arithmetic obstacle \(g(n)-g(n-2)=1\) off residue \(2\), \(=2\) on residue \(2\) | `ESTABLISHED` |
| Can residue \(2\) still host a deg-1 vertex under this reduction? | **Yes** |
| Does the same reduction forbid deg-1 on \(\{1,4,6,8\}\)? | **No** — corrected bound gives no contradiction on any residue |

Phase III §2.5 marked the off-2 half `ESTABLISHED` after checking only the jump table. That verdict is **overturned**: the failure is the independence step, not the ceiling table.

---

## 1) Claim under audit

**Setup.** \(A\) is a size-minimal counterexample to \(\textbf{(C}_{5/9}\textbf{)}\): \(\alpha(H(A))\le g(n)-1\), and every proper \((4,5)\)-subset obeys \(\alpha\ge g(\cdot)\). Write \(H=H(A)\).

**Lemma 6 (draft).** If \(n\not\equiv 2\pmod 9\), then \(\delta(H)\ge 2\) (no degree-1 vertex). If \(n\equiv 2\pmod 9\), the same move only yields \(\alpha(H)\ge g(n)-1\).

**Stated proof idea.** Let \(\deg(x)=1\) with unique edge \(e=\{x,y,z\}\). Set \(H':=H-\{y,z\}\). Draft claims
\[
\alpha(H)\ge\alpha(H')+1\ge g(n-2)+1,
\]
then uses \(g(n)=g(n-2)+1\) off residue \(2\) to reach \(\alpha\ge g(n)\).

---

## 2) Ceiling arithmetic — `ESTABLISHED`

Recomputed for \(0\le r\le 8\) and many \(q\):

| \(n\bmod 9\) | \(g(n)-g(n-2)\) |
|---:|---:|
| \(0,1,3,4,5,6,7,8\) | \(1\) |
| \(2\) | \(2\) |

Matches the Phase III obstacle note (\(n=11\): \(g(11)=7\), \(g(9)=5\)). Among Lemma 1 survivors \(\{1,2,4,6,8\}\), the two-step jump is \(1\) precisely off residue \(2\).

This block alone is fine. It is **not** enough for the lemma.

---

## 3) Fatal gap: \(\alpha(H)\ge\alpha(H')+1\) is false

### 3.1 What is actually justified

- Every independent set of \(H'\) is independent in \(H\) (any edge using \(y\) or \(z\) leaves \(V(H')\)). So \(\alpha(H)\ge\alpha(H')\).
- Because \(\deg(x)=1\), \(x\) is isolated in \(H'\), hence
  \[
  \alpha(H')=\alpha(H'\,-\,x)+1=\alpha\bigl(H-\{x,y,z\}\bigr)+1.
  \]
- Adding the leaf back into the core only recovers that same count:
  \[
  \alpha(H)\;\ge\;\alpha\bigl(H-\{x,y,z\}\bigr)+1\;=\;\alpha(H').
  \]

So the honest leaf deletion bound is
\[
\alpha(H)\;\ge\;\alpha(H')\;\ge\;g(n-2),
\]
**not** \(g(n-2)+1\).

The draft’s sentence “taking a maximum independent set of \(H'\), \(\alpha(H)\ge\alpha(H')+1\)” is a non sequitur: a maximum set in \(H'\) already contains the isolated vertex \(x\), so it cannot be enlarged by adding \(x\) again. The parenthetical construction on \(V(H')\setminus\{x\}\) only yields size \(\alpha(H')\).

### 3.2 Explicit linear counterexamples to the `+1`

The Ma–Tang setting is linear 3-uniform. Even there, \(\alpha(H)=\alpha(H')\) occurs with a deg-1 vertex.

**Example** (found by exhaustive search on \(n=6\)):
\[
E=\bigl\{\{0,1,2\},\{1,3,5\},\{2,3,4\}\bigr\},\qquad \deg(0)=1,\; y=1,\; z=2.
\]
Then \(H'=H-\{1,2\}\) has vertex set \(\{0,3,4,5\}\) and **no** edges, so \(\alpha(H')=4\). Direct check gives \(\alpha(H)=4\). Thus
\[
\alpha(H)=\alpha(H')\ngeq\alpha(H')+1.
\]
Many further linear examples exist for \(n=6,7,\dots\) (99 equality cases in a full/edge-subset scan on small \(n\)).

So the `+1` is not a general 3-uniform fact, not a linearity fact, and not forced by “leaf + delete the other two endpoints.”

### 3.3 Corrected arithmetic — no residue is killed

| Residue class | Correct lower bound | CE upper bound | Contradiction? |
|---|---|---|---|
| \(n\not\equiv 2\pmod 9\) | \(\alpha\ge g(n-2)=g(n)-1\) | \(\alpha\le g(n)-1\) | **No** (tight, consistent) |
| \(n\equiv 2\pmod 9\) | \(\alpha\ge g(n-2)=g(n)-2\) | \(\alpha\le g(n)-1\) | **No** (slack 1 remains) |

Alternate single-leaf moves fare no better on survivors \(\{1,2,4,6,8\}\):

- Delete only the leaf: \(\alpha\ge g(n-1)=g(n)-1\) (Lemma 1) — no contradiction.
- Delete all three endpoints and add the leaf: \(\alpha\ge g(n-3)+1\); for those residues \(g(n)-g(n-3)=2\), so again only \(\ge g(n)-1\).

(The two-leaf pendant Lemma 5 is different: it recovers `+2` after deleting 3 vertices, and its proof does not use this broken step.)

---

## 4) Residue 2 and deg-1

**Can \(n\equiv 2\pmod 9\) still host a deg-1 vertex?**  
**Yes.** Even under the draft’s *optimistic* (incorrect) `+1`, residue 2 only reached \(\alpha\ge g(n)-1\). Under the corrected bound it reaches only \(\alpha\ge g(n)-2\). Pure ceiling arithmetic does not forbid deg-1 there.

**Stronger correction.** The draft’s narrative that residue 2 is the *unique* obstacle is also wrong: after fixing the `+1`, **every** surviving residue can still host deg-1. Closing deg-1 needs AP-geometry / state slack / a stronger local move — the path Phase III already recommended for residue 2, now needed uniformly.

---

## 5) Relation to Phase III

| Phase III §2.5 subclaim | Phase III label | This audit |
|---|---|---|
| \(g(n)-g(n-2)=2\) iff \(n\equiv 2\) | used as support | `ESTABLISHED` (reconfirmed) |
| If \(n\not\equiv 2\) then \(\delta\ge 2\) | `ESTABLISHED` | **`REFUTED`** as a consequence of the written reduction |
| Same conclusion for \(n\equiv 2\) | `INCOMPLETE` | still open; reduction does not decide it |

Phase III verified the jump table and the \(n=11\) example, then accepted \(\alpha\ge g(n-2)+1\). The present audit isolates that independence step and rejects it.

---

## 6) Scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | \(g(n)-g(n-2)=1\) for \(n\not\equiv 2\pmod 9\), \(=2\) for \(n\equiv 2\) | `ESTABLISHED` |
| 2 | Draft inequality \(\alpha(H)\ge\alpha(H')+1\) for a deg-1 leaf after deleting the other two endpoints | `REFUTED` (linear counterexamples) |
| 3 | Corrected bound \(\alpha(H)\ge\alpha(H')\ge g(n-2)\) | `ESTABLISHED` |
| 4 | Lemma “no deg-1 when \(n\not\equiv 2\)” via this ceiling reduction | **`REFUTED`** |
| 5 | Residue \(2\) can still host deg-1 (ceiling-only) | **Yes** |
| 6 | Residues \(\{1,4,6,8\}\) likewise unblocked for deg-1 by this move | **Yes** |
| 7 | Deg-1 forbidden in minimal CEs by some *other* argument | `INCOMPLETE` / not examined here |

---

## 7) Plain-language summary

The hoped-for lemma says: in a smallest counterexample, drop a degree-1 vertex unless the order is \(2\bmod 9\). The modular arithmetic about \(\lceil 5n/9\rceil\) jumping by 1 or 2 when two vertices disappear is correct, and residue 2 really is the place where that jump is 2.

The proof still fails. After deleting the other two points of the unique edge, the leaf is free, but that only guarantees an independent set as large as the smaller hypergraph — not one larger. With that correction you land at \(\alpha\ge g(n)-1\) off residue 2, which a counterexample is already allowed to have. So the move does not kill degree-1 vertices for \(n\not\equiv 2\), and residue 2 remains open as well. Forbidding leaves needs structure beyond this ceiling count.
