---
cursor:
  subagentId: "bc-b9eb4a05-767f-53c0-b21b-3d4138eafdd6"
---

# Phase IX Assignment 2 — arithmetic leaf-attachment audit

**Worker**: `bc-b9eb4a05-767f-53c0-b21b-3d4138eafdd6`  
**Task**: OL-42 — N&S conditions for the three arithmetic leaf completions on boundary \(y\neq z\); general (non-example-chasing) constraints for slack-5 blockers.  
**Independence**: Open Problems Lab / Erdos-757-Research checkout not used. Theory from Project-store Ass1 equivalence audit + `general-arithmetic-realizability.md`.  
**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

**Sources read**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/general-arithmetic-realizability.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`

Workspace stub `theory/lemmas/arithmetic_attachment_roles.md`: **absent** on this VM (no research checkout).

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Trichotomy: leaf completions are exactly \(x\in\{(y+z)/2,\ 2y-z,\ 2z-y\}\) | **`ESTABLISHED`** |
| 2 | Affine normalization to boundary \(\{0,1\}\) (or \(\{0,2\}\)) is legitimate | **`ESTABLISHED`** |
| 3 | Mutual exclusion: at most one of the three completions may meet \(A\cup\{x\}\) | **`ESTABLISHED`** |
| 4 | Role M N&S for \((4,5)+deg(x)=1\) (Lin + Deg1/M2 + WS; M1 redundant) | **`ESTABLISHED`** |
| 5 | Role \(R_y\) / \(R_z\) N&S (Lin-mid + Deg1 + WS; MidInj & opposite reflection ⇒ WS) | **`ESTABLISHED`** |
| 6 | Freshness: \(x\notin A\) necessary | **`ESTABLISHED`** |
| 7 | CE partner constraint: Role \(R_y\) ⇒ every blocker edge through \(y\) has \(y\) as endpoint | **`ESTABLISHED`** |
| 8 | Full incompatibility: no role can attach to an Ass1 slack-5 blocker | **`INCOMPLETE`** |
| 9 | Forced N&S violation from essentiality / universal blocking alone | **`INCOMPLETE`** / **`CANDIDATE`** |

---

## 0) Setup

Let \(A\subset\mathbb R\) be finite and a \((4,5)\)-set, with distinct \(y,z\in A\). Write \(H(A)\) for its AP-hypergraph. A **leaf attachment** of role \(x\notin A\) is the extension \(A^+=A\cup\{x\}\) such that:

1. \(\{x,y,z\}\) is a 3-term AP (hence an edge of \(H(A^+)\));
2. \(\deg_{H(A^+)}(x)=1\) (that edge is the unique AP through \(x\));
3. \(A^+\) is again a \((4,5)\)-set.

By Ma–Tang / store Cor D1 (`general-arithmetic-realizability.md`): \(A^+\) is \((4,5)\) iff it is weak Sidon and \(H(A^+)\) is linear.

Ass1 context (ESTABLISHED): in a size-minimal residue-2 CE with deg-1 vertex \(x\) and partners \(y,z\), the blocker piece is \(H[A]\) with \(A=V\setminus\{x\}\), slack-5 blocking profile, both partners essential, and \(\deg_A(y),\deg_A(z)\ge 1\) (in fact \(\ge 2\) in \(H\)).

---

## 1) Trichotomy — `ESTABLISHED`

**Lemma (leaf completions).** For \(y\neq z\) and \(x\notin\{y,z\}\), the set \(\{x,y,z\}\) is a 3-term AP if and only if
\[
x\in\Bigl\{\frac{y+z}{2},\ 2y-z,\ 2z-y\Bigr\}.
\]
These three values are pairwise distinct.

*Proof.* A 3-set is an AP iff one element is the average of the other two, giving the three formulas. Equality of any two forces \(y=z\). ∎

**Roles.**
| Role | Formula | Midpoint of leaf edge |
|---|---|---|
| M | \(x=(y+z)/2\) | \(x\) (new) |
| \(R_y\) | \(x=2y-z\) | \(y\) (boundary) |
| \(R_z\) | \(x=2z-y\) | \(z\) (boundary) |

**Affine normalization.** APs, weak Sidon, linearity, and \((4,5)\) are invariant under injective affine maps \(t\mapsto \alpha t+\beta\) (\(\alpha\neq 0\)). Mapping \(y\mapsto 0\), \(z\mapsto 1\) sends the roles to \(\{1/2,-1,2\}\); mapping to \(\{0,2\}\) sends them to \(\{1,-2,4\}\) (integer-friendly for Role M). Certificates use exact `Fraction` arithmetic.

---

## 2) Mutual exclusion — `ESTABLISHED`

**Lemma.** At most one of \(\bigl\{(y+z)/2,\ 2y-z,\ 2z-y\bigr\}\) can lie in \(A\cup\{x\}\) if \(A^+\) is \((4,5)\).

*Proof sketch (normalized \(y=0,z=1\)).* The three completions are \(\{1/2,-1,2\}\).

- If the attached role is M and \(-1\in A\) or \(2\in A\), then \(H(A)\) already contains an edge on \(\{0,1\}\) (namely \(\{-1,0,1\}\) or \(\{0,1,2\}\)), which shares two vertices with the new edge \(\{0,1/2,1\}\), destroying linearity.
- If the attached role is \(R_y\) (\(x=-1\)) and \(2\in A\), then \(\{-1,0,1,2\}\) is a 4-term AP with only three distinct positive differences, so not \((4,5)\). Symmetrically for \(R_z\) with \(-1\in A\).
- If the attached role is \(R_y\) and \(1/2\in A\), again an old edge on \(\{0,1\}\) shares two vertices with the leaf.

Hence the other two completions are forbidden in \(A\), and freshness forbids the chosen completion from already lying in \(A\). ∎

Certificate: `four_term_AP` diffs \(=3\); all 2-subsets of completions fail `is_45` with \(\{y,z\}\).

---

## 3) Role M — N&S — `ESTABLISHED`

Assume \(A\) is \((4,5)\), \(y\neq z\in A\), \(x=(y+z)/2\notin A\).

**Automatic (M1).** Weak Sidon of \(A\) ⇒ the only unordered pair in \(A\) summing to \(y+z\) is \(\{y,z\}\).  
*Proof.* A second pair \(\{p,q\}\) with \(p+q=y+z\) and \(\{p,q\}\neq\{y,z\}\) is a repeated distinct-pair sum. ∎  
So “no extra mid-\(x\) edges into \(A\)” is free.

**Theorem (Role M N&S).** The following are necessary and sufficient for \(A^+\) to be a \((4,5)\) leaf attachment of Role M:

1. **Lin-M.** \(2y-z\notin A\) and \(2z-y\notin A\).
2. **Deg1-M (M2).** For every \(p\in A\), \(2p-x\notin A\).
3. **WS-M.** \(\sigma_2(A)\cap(A+x)=\emptyset\), where \(\sigma_2(A)=\{a+b:a,b\in A,\,a\neq b\}\).

*Necessity.*  
(1) Failure ⇒ old edge on \(\{y,z\}\) ⇒ nonlinearity with the leaf.  
(2) Failure ⇒ extra edge \(\{x,p,2p-x\}\) ⇒ \(\deg(x)\ge 2\).  
(3) Failure ⇒ repeated distinct-pair sum in \(A^+\) ⇒ not weak Sidon.  

*Sufficiency.*  
- Mid-\(x\) edges use pairs summing to \(2x=y+z\); only \(\{y,z\}\) by M1.  
- End-mid edges into \(A\) forbidden by Deg1-M; \(2p-x=x\) forces \(p=x\notin A\). Hence \(\deg(x)=1\).  
- Weak Sidon of \(A^+\) = weak Sidon of \(A\) + WS-M.  
- Linearity: \(H(A)\) linear; only one new edge; an old edge sharing two vertices of \(\{x,y,z\}\) must contain \(\{y,z\}\), forbidden by Lin-M.  
- Cor D1 ⇒ \(A^+\) is \((4,5)\). ∎

**Independence of the three clauses** (exact witnesses in certificate):
| Clause | Witness \(A\) (norm. \(y=0,z=2,x=1\)) | Effect |
|---|---|---|
| Deg1 only | \(\{-11,-5,0,2\}\) | \(A,A^+\) both \((4,5)\), \(\deg(1)=2\) |
| WS only | \(\{-12,-11,0,2\}\) | \(A\) is \((4,5)\), \(A^+\) not weak Sidon |
| Lin only | \(\{-1,0,1,4\}\) on unit boundary | old edge shares \(\{0,1\}\) with midpoint leaf |

---

## 4) Roles \(R_y\) and \(R_z\) — N&S — `ESTABLISHED`

Symmetric; state \(R_y\) (\(x=2y-z\), leaf mid \(y\)).

**Lemma (WS absorbs MidInj and opposite reflection).**  
- If \(a,2y-a\in A\) for some \(a\notin\{y\}\) (blocker uses mid \(y\)), then \(x+z=a+(2y-a)=2y\), a weak-Sidon collision in \(A^+\).  
- If \(2z-y\in A\), then \(x+(2z-y)=y+z\), colliding with the pair sum \(y+z\).  

Thus MidInj-at-\(y\) on the blocker and absence of the opposite reflection are implied by WS-M’s analogue WS-\(R_y\).

**Theorem (Role \(R_y\) N&S).** Assuming \(A\) is \((4,5)\) and \(x=2y-z\notin A\), N&S for a \((4,5)\) deg-1 leaf attachment are:

1. **Lin-\(R_y\).** \((y+z)/2\notin A\) (no old edge on \(\{y,z\}\) with mid between them).
2. **Deg1-\(R_y\).** No pair in \(A\) sums to \(2x\), and for all \(p\in A\), if \(q=2p-x\in A\) then \(\{p,q\}=\{y,z\}\).
3. **WS-\(R_y\).** \(\sigma_2(A)\cap(A+x)=\emptyset\).

*Proof.* Same pattern as Role M: necessity by obstruction; sufficiency gives \(\deg(x)=1\), weak Sidon, and linearity (the only possible old 2-subset of the leaf inside \(A\) is \(\{y,z\}\), ruled out by Lin-\(R_y\) plus WS killing the reflection completions). ∎

**Independence.** Certificate witness \(A=\{0,2,3,8\}\), \(x=-2\): Lin+WS hold, \(A^+\) still \((4,5)\), but \(\deg(x)=2\) via extra edge \(\{-2,3,8\}\).

**CE partner corollary — `ESTABLISHED`.**  
In an Ass1 join, \(\deg_A(y)\ge 1\). Under Role \(R_y\), MidInj on \(A^+\) forces mid of the leaf to be the unique mid at \(y\). Therefore every blocker edge through \(y\) has \(y\) as an **endpoint**, never as midpoint. Symmetrically for \(R_z\).

---

## 5) Checklist vs assignment prompts

| Check | Where it lives | Status |
|---|---|---|
| \(x\) already in blocker | Freshness \(x\notin A\) | **`ESTABLISHED`** necessary |
| Blocker AP through both boundary verts | Ass1/residue-2: \(\deg(y),\deg(z)\ge 2\) in \(H\); Role \(R_*\) ⇒ endpoint-only | **`ESTABLISHED`** as constraint, not yet a ban |
| Unintended APs | Deg1-M / Deg1-\(R_*\) | **`ESTABLISHED`** N&S clause |
| Equal 4-sums | WS-* | **`ESTABLISHED`** N&S clause |
| Linearity | Lin-* | **`ESTABLISHED`** N&S clause |

---

## 6) Toward a general slack-5 incompatibility — `INCOMPLETE`

**What is ruled out generally (no example-chasing):**
1. Trichotomy + mutual exclusion: the attachment problem has exactly three arithmetic channels, and they cannot be mixed.
2. Closed N&S calculus per channel in the language of Lin / Deg1 / WS (exact, affine-invariant).
3. Role \(R_y\)/\(R_z\) cannot use the boundary vertex as a blocker midpoint.

**What is not yet a ban.**  
Abstract \((4,5)\)-sets of size \(4\)–\(6\) realize all three roles in large numbers under the N&S predicates (certificate: on the \(y=0,z=2\) grid, \(104\) Role-M, \(78\) \(R_y\), \(78\) \(R_z\) positives among checked \((4,5)\) hosts). Essentiality of \(\{y,z\}\) in the Ass1 blocker and universal core-blocking edges do **not**, by themselves, force a Lin/Deg1/WS failure: those edges through \(y,z\) need not create a sum collision with \(x\) or an unintended third point for \(x\).

So: the residue-2 deg-1 problem still reduces to “does a slack-5 Ass1 blocker admit any role’s N&S?”, not to a finished nonexistence theorem.

**Candidate pressure (not established).** Universal blocking pairs \(\{a,b\}\) for partner \(y\) (residue-2 geometry §3.4) might force Deg1 or WS against a specific role once the blocking mid/end orientation is constrained by Role \(R_y\)’s endpoint-only rule — open as a general argument.

---

## 7) Relation to Ass1 equivalence

Ass1 ESTABLISHED that every residue-2 deg-1 in a size-minimal CE **is** a slack-5 blocker ⨝ 3-point nonblocker. This audit supplies the arithmetic filter on that glue:

\[
\text{CE deg-1 join}\;\Longrightarrow\;\text{exactly one role among M}/R_y/R_z\text{ with N&S holding on the blocker}.
\]

Conversely, an abstract blocker satisfying some role’s N&S yields a \((4,5)\) leaf extension with \(\deg(x)=1\); matching the Ass1 **profile** (slack 5, blocking shape) is an additional combinatorial demand still `INCOMPLETE` for realizability.

---

## 8) Certificates

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-arithmetic-attachment.json` | Exact check dump |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_arithmetic_attachment.py` | Verifier (exit 0) |

---

## 9) Plain-language summary

Once the two partners \(y,z\) are fixed, a lonely point that completes an arithmetic triple with them has only three possible addresses: the midpoint, or either outside reflection. You cannot park more than one of those three addresses in the set without breaking the \((4,5)\) difference condition or gluing two triples along the same pair.

For each address there is a short checklist — no old triple already using the partner pair, no accidental extra triple through the new point, no repeated pair-sum — that is necessary and sufficient to keep a full \((4,5)\) set with the new point truly degree one. Reflection attachments also forbid the used partner from already being a midpoint in the blocker.

That checklist is sharp (each item fails independently on explicit tiny sets), but it does **not** by itself prove that a slack-5 Ass1 blocker can never pass it. The three channels are now classified; closing residue-2 deg-1 still needs a reason those channels cannot meet the slack-5 blocking profile.
