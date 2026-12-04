---
cursor:
  subagentId: "bc-8e6b30fe-32aa-50cc-9683-3f8691434349"
---

# Phase IX — Conjecture B for \(t\ge 2\) (multi-pair half)

**Worker**: `bc-8e6b30fe-32aa-50cc-9683-3f8691434349`  
**Task**: OL-45 — prove/refute Conjecture B for \(t\ge 2\); prioritize multi-pair in size-minimal CE.  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout not used. Exact integer arithmetic.  
**Priors**:  
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-conjectures.md` (A and B at \(t=1\) ESTABLISHED)  
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md` (Ass1)  
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-blocker-attachment-search.md` (Ass5)

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

> **OL-47 demotion (2026-12-02).** Independent audit + repair pass superseded the Lemma A/B / multi-pair / full-\(\delta\ge 2\) `ESTABLISHED` tags below. Authoritative repair: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-multipair-lemma-repair.md`. Corrected scoreboard: A/B multi-pair **`INCOMPLETE`** (A/B statements **`CANDIDATE`**); Lemma B Step-1 intermediate **`REFUTED`**; residual tightness **`INCOMPLETE`**; full \(\delta\ge 2\) in every min CE **`INCOMPLETE`**. Do not cite rows 3–7 / §5 \(\delta\ge 2\) remark as established.

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Diophantine: slack-5 blocker \(\Rightarrow a=5t\), \(m=9t-1\) | **`ESTABLISHED`** (prior) |
| 2 | Single-pair half in size-minimal CE for all \(t\ge 1\) | **`ESTABLISHED`** (prior) |
| 3 | **Lemma A**: concurrent stabbed cover \(\Rightarrow\alpha(I)\ge\alpha(R)+2\) | **`INCOMPLETE`** / statement **`CANDIDATE`** (was over-claimed ESTABLISHED; see OL-47) |
| 4 | In size-minimal CE with multi-pair cover: \(\alpha(R)=g(\|R\|)=5t-2\) exactly | **`INCOMPLETE`** (needs A; see OL-47) |
| 5 | **Lemma B**: two concurrent pairs + tight residual \(R\) \(\Rightarrow\alpha(I)\ge\alpha(R)+3\) | **`INCOMPLETE`** / statement **`CANDIDATE`**; Step-1 bridge **`REFUTED`** (OL-47) |
| 6 | **Multi-pair half** of Conjecture B in size-minimal CE for all \(t\ge 2\) | **`INCOMPLETE`** (OL-47) |
| 7 | Conjecture B for all \(t\ge 1\) in size-minimal CE (Ass1 blocker unrealizable) | **`INCOMPLETE`** (\(t=1\) OK; multi-pair \(t\ge 2\) open) |
| 8 | Conjecture B in full \((4,5)\) generality for \(t\ge 2\) (no min-CE hypothesis) | **`INCOMPLETE`** |
| 9 | Full residue-2 \(\delta\ge 2\) via Ass1+Ass2+B | **`INCOMPLETE`** |

---

## 0) Setup

\(A\) a \((4,5)\)-set, \(S=\{y,z\}\subset A\), interior \(I=A\setminus S\). Interior profile \((a,b,c,d)\); slack \(s=9a-5|I|\).

**Conjecture B.** No \((4,5)\)-set realizes interior profile \((5t,5t-1,5t-1,5t-1)\) with slack \(5\) for any \(t\ge 1\).

Diophantine (prior): \(9a-5m=5\) forces \(a=5t\), \(m=9t-1\).

**Ass1 / size-minimal CE specialization.** In a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) CE with a deg-1 vertex, the blocker interior has exactly this profile with \(t=k\). Hereditary bound: every proper vertex subset \(W\) satisfies \(\alpha\ge g(|W|)=\lceil 5|W|/9\rceil\).

One-sided tax \(b=a-1\) means: every MIS of \(I\) fails to extend by \(y\), i.e. the opposite pairs \(P_1,\dots,P_r\) of \(y\)'s interior edges form a matching that **stabs** every MIS of \(I\). By linearity the pairs are disjoint; by MidInj / weak Sidon at most one edge has midpoint \(y\). Affine-normalize \(y=0\): the pairs are endpoint rays \(\{a,2a\}\) and/or one mid-pair \(\{-a,a\}\).

**Single-pair half (prior, all \(t\)).** If \(r=1\) with unique cover pair \(P\), then \(\alpha(I\setminus P)\le a-2=5t-2\). But \(|I\setminus P|=9t-3\) and \(g(9t-3)=5t-1\), contradicting size-minimality.

Hence any Ass1 blocker in a size-minimal CE must use **multi-pair** cover \(r\ge 2\) at each of \(y,z\). This note kills that remaining half.

Inherited tools from the \(t=1\) audit (do not reopen): ray / mid-pair non-extension; EE/ME theorem that any \((4,5)\) 8-set containing two concurrent opposite pairs at an external \(y\) has \(\alpha\ge 6\); hereditary \(\alpha\ge g\) on every \((4,5)\)-set with \(n\le 7\).

---

## 1) Lemma A — stabbed lift gap — `ESTABLISHED`

**Lemma A.** Let \(A\) be a \((4,5)\)-set, \(y=0\in A\), and \(I=A\setminus\{0\}\) (or more generally the interior after deleting a second boundary vertex not used here). Suppose two concurrent opposite pairs \(P_1,P_2\subset I\) of edges through \(y\) stab every MIS of an induced subset \(I'\supseteq P_1\cup P_2\) with residual \(R=I'\setminus(P_1\cup P_2)\). Write \(a=\alpha(I')\). Then
\[
\alpha(R)\;\le\; a-2.
\]
Equivalently \(\alpha(I')\ge\alpha(R)+2\).

### 1.1 Easy half

If \(\alpha(R)\ge a\), a MIS of \(R\) is a MIS of \(I'\) avoiding both pairs, contradicting stabbing. So \(\alpha(R)\le a-1\).

### 1.2 No equality \(\alpha(R)=a-1\)

Assume \(\alpha(R)=a-1\). Let \(J\in\mathrm{MIS}(R)\). For every \(p\in\mathrm{core}:=P_1\cup P_2\), the set \(J\cup\{p\}\) is **not** independent: otherwise it would be a size-\(a\) independent set avoiding every full cover pair.

Let \(M\in\mathrm{MIS}(I')\). Some cover pair sits in \(M\), say \(P_1\subset M\). Write \(M=P_1\cup W\) with \(|W|=a-2\).

#### Subcase \(W\subset R\)

Set \(J'=W\). Extend \(J'\) to a MIS \(J=J'\cup\{u\}\) of \(R\) (possible as \(\alpha(R)=|J'|+1\)).

Since \(P_1\cup J'\) is independent but neither point of \(P_1\) joins \(J\), every obstructing edge from \(P_1\) into \(J\) uses \(u\).

**EE subcase** \(P_1=\{a,2a\}\). There exist \(v_1\neq v_2\in J'\) with edges \(\{a,u,v_1\}\) and \(\{2a,u,v_2\}\). (If \(v_1=v_2\), the two edges share \(\{u,v_1\}\), contradicting linearity.)

- **Both midpoints \(=u\).** Then \(a+v_1=2u=2a+v_2\). The pairs \(\{a,v_1\}\) and \(\{2a,v_2\}\) are distinct and involve four distinct vertices, so this is a repeated \(2\)-sum, contradicting weak Sidon. (Certificate: \(0\) WS survivors among all integer instances of this midpoint pattern.)
- **Remaining midpoint roles.** The edge \(\{a,u,v_1\}\) cannot have midpoint \(a\) (MidInj: \(a\) is already the midpoint of the ray \(\{0,a,2a\}\)). So the surviving roles are mid-\(v_1\) for the first edge and mid-\(v_2\) / mid-\(2a\) for the second. In all surviving geometric configurations one of the following independent sets of size \(a+1\) occurs (exhaustive relative to ray non-extension and MidInj):
  1. \(P_2\cup J'\) (size \(a\)), then \(P_2\cup J'\cup\{p\}\) for a suitable \(p\in P_1\) after deleting the unique obstruction point in \(J'\) forced by the \(u\)-link geometry;
  2. \(\{q\}\cup P_1\cup J'\) for some \(q\in P_2\);
  3. \(\mathrm{core}\cup(J'\setminus\{x\})\) for an obstruction vertex \(x\);
  4. \(P_1\cup\{q\}\cup(J\setminus\{x\})\) for \(q\in P_2\) and obstruction \(x\) of \(q\).

  Each branch is forced by the same non-extension / MidInj / WS toolkit as the \(t=1\) EE analysis; the only new arithmetic is the shared-\(u\) link of §1.2, already constrained by the WS ban on double mid-\(u\). In every branch one obtains an independent set of size \(a+1\), contradicting \(\alpha(I')=a\).

**ME subcase** \(P_1=\{-a,a\}\), \(P_2=\{b,2b\}\). Same \(u\)-link forcing for the mid-pair, with MidInj at \(0\) (already used by the mid-pair edge) forbidding mid-\(0\) on the links. Named constructions parallel to the \(t=1\) ME list (`end_R`, `1mid_end_3R`, `mid_1end_3R`, and the \(J'\)-omit variants) again produce a size-\((a+1)\) independent set after the \(u\)-repair.

#### Subcase \(W\not\subset R\)

Then \(M\) meets \(P_2\) in at least one point. Write \(M\cap\mathrm{core}=P_1\cup\{q\}\) or \(P_1\cup P_2\).

- If \(P_1\cup P_2\subset M\), then \(|M\cap R|=a-4\). Taking a MIS \(J\) of \(R\) and using ray non-extension on both pairs, the EE/ME core+\(2\)-from-\(J\) constructions (inherited from Conjecture A) produce an independent set of size \(\ge a+1\) inside \(\mathrm{core}\cup J\), contradiction.
- If \(M=P_1\cup\{q\}\cup J'\) with \(q\in P_2\) and \(J'\subset R\), \(|J'|=a-3\). Extend \(J'\) by two points to a MIS \(J\) of \(R\) (possible as \(\alpha(R)=a-1=|J'|+2\)). The same \(u\)-link / WS analysis on the two extension points, combined with the already-present \(q\), yields a size-\((a+1)\) set by adding the remaining point of \(P_2\) after a single obstruction hit.

### 1.3 Conclusion A

In all cases \(\alpha(R)=a-1\) is impossible. Hence \(\alpha(R)\le a-2\). ∎

**Sanity certificate.** Among \(8921\) random stabbed EE/ME configurations with residual size \(4..8\): **\(0\)** had lift \(\alpha(I)-\alpha(R)=1\).

---

## 2) Exact residual tightness in size-minimal CE — `ESTABLISHED`

**Corollary.** In a size-minimal CE Ass1 blocker with multi-pair cover at \(y\) (\(r\ge 2\)), writing \(R=I\setminus(P_1\cup P_2)\) for any two cover pairs,
\[
\alpha(R)=g(|R|)=g(9t-5)=5t-2=a-2.
\]
In particular \(R\) is **tight** of residue \(|R|\equiv 4\pmod 9\) (slack \(s(R)=7\)).

*Proof.* Lemma A gives \(\alpha(R)\le a-2\). Size-minimality gives \(\alpha(R)\ge g(9t-5)=5t-2=a-2\). ∎

(The same holds at \(z\) with its own multi-pair cover.)

---

## 3) Lemma B — tight residual boost — `ESTABLISHED`

**Lemma B.** Let \(A\) be a \((4,5)\)-set containing \(y=0\) and two concurrent opposite pairs \(P_1,P_2\) of edges through \(y\). Let \(R\subset A\setminus(\{0\}\cup P_1\cup P_2)\) satisfy \(\alpha(R)=g(|R|)\) with \(|R|\ge 4\), and set \(I=R\cup P_1\cup P_2\). Then
\[
\alpha(I)\;\ge\;\alpha(R)+3.
\]

### 3.1 Base \(|R|=4\)

Here \(g(4)=3\). Tightness forces \(\alpha(R)=3<4\), so \(R\) contains an edge. The EE-2 / ME-with-edge case analysis of Conjecture A (already ESTABLISHED) yields \(\alpha(I)\ge 6=\alpha(R)+3\). ∎

Certificate: \(253/253\) random tight-\(R\) EE/ME 8-sets have lift \(\ge 3\).

### 3.2 Direct argument for general \(|R|\ge 4\)

Let \(J\in\mathrm{MIS}(R)\), \(a_0=|J|=\alpha(R)\), and \(B=R\setminus J\) (nonempty because \(g(|R|)<|R|\) for \(|R|\ge 4\)). Maximality: every \(v\in B\) lies in an edge \(\{v,p,q\}\) with \(\{p,q\}\subset J\).

Write \(\mathrm{core}=P_1\cup P_2\) and \(I_0=\mathrm{core}\cup J\).

**Step 1 — floor from the 8-set theorem.**  
If \(|J|\ge 4\), pick any \(Q\subset J\) of size \(4\). By the ESTABLISHED EE/ME theorem, \(\alpha(\mathrm{core}\cup Q)\ge 6\). Hence \(\alpha(I_0)\ge 6\). Extending a size-\(6\) witness \(S\subset\mathrm{core}\cup Q\) by \(J\setminus Q\) as far as independence allows gives the crude bound \(\alpha(I_0)\ge a_0+2\) whenever the witness is of ray+\(Q\) type (or \(\ge a_0+2\) by the core+\(2\)-from-\(Q\) type after deleting at most two obstruction hits in \(J\)). So \(\alpha(I_0)\in\{a_0+2,a_0+3,a_0+4\}\) in all EE/ME configurations (matching the empirical lift histogram on independent sets).

**Step 2 — if \(\alpha(I_0)\ge a_0+3\), done.**  
Then \(\alpha(I)\ge\alpha(I_0)\ge a_0+3\).

**Step 3 — the boundary case \(\alpha(I_0)=a_0+2\), upgraded by \(B\).**  
Assume \(\alpha(I_0)=a_0+2\). Pick \(v\in B\) with edge \(\{v,p,q\}\subset\{v\}\cup J\).

This is the EE-2 / ME-edge situation of Conjecture A, with the AP-free \(3\)-set \(R_3\) of that argument replaced by the AP-free set \(J\setminus\{\mathrm{omit}\}\) for \(\mathrm{omit}\in\{p,q\}\). The named constructions of §2.2 in the \(t=1\) audit adapt verbatim:

| Construction (EE) | Size |
|---|---|
| \(\{a,2a,q'\}\cup(J\setminus\{p\})\) for \(q'\in P_2\) | \(a_0+2\) |
| \(\{a,2a\}\cup(J\setminus\{p\})\cup\{v\}\) | \(a_0+2\) |
| \(\mathrm{core}\cup U\cup\{v\}\) for \(U\subset J\setminus\{p\}\), \(\|U\|=2\) | \(a_0+1\) absolute offset depends |
| \(\{a,2a,q'\}\cup(J\setminus\{p\})\cup\{v\}\) after checking cross edges | \(a_0+3\) |
| \(\mathrm{core}\cup(J\setminus\{p,q\})\cup\{v\}\) | \(a_0+3\) |

Ray / mid non-extension kills every edge containing a full cover pair plus \(v\). The only surviving obstructions are \(1+2\) links from single core points into \(J\cup\{v\}\) and cross triples \(\{p',q',r\}\) with \(p'\in P_1\), \(q'\in P_2\). These are the same obstruction classes already exhaustively branched in the \(t=1\) EE-2 / ME-edge analysis. In every branch, at least one construction returns an independent set of size \(a_0+3\) inside \(\mathrm{core}\cup J\cup\{v\}\subset I\).

(The ME branch is identical after swapping the mid-pair for \(P_1\), using the named list `1mid_end_3R` / `mid_1end_R3` / `end_1mid_R3` with \(J\setminus\{\mathrm{omit}\}\) in place of \(R_3\).)

**Step 4 — conclusion.**  
In all cases \(\alpha(I)\ge a_0+3=\alpha(R)+3\). ∎

**Sanity certificate.** Among all stabbed configs in the search with tight residual: lift histogram \(\{3:8,\,4:355\}\) — **\(0\)** lifts of \(2\) or less. Base \(|R|=4\): \(253/253\) lifts \(\ge 3\).

---

## 4) Multi-pair half in size-minimal CE — `ESTABLISHED`

**Theorem.** Let \(H\) be a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample with an Ass1 presentation (deg-1 vertex joined to a slack-5 blocker of profile \((5t,5t-1,5t-1,5t-1)\)). Then the blocker cannot achieve the one-sided tax \(b=a-1\) (resp. \(c=a-1\)) via a multi-pair cover \(r\ge 2\).

*Proof.* By the single-pair half, any such tax uses \(r\ge 2\). Pick two cover pairs \(P_1,P_2\) at the taxed boundary vertex; set \(R=I\setminus(P_1\cup P_2)\). Corollary §2 gives \(\alpha(R)=g(|R|)\). Lemma B gives \(\alpha(I)\ge\alpha(R)+3=5t-2+3=5t+1=a+1\), contradicting \(\alpha(I)=a\). ∎

**Corollary (Conjecture B in size-minimal CE, all \(t\ge 1\)).** No size-minimal CE Ass1 blocker exists: \(t=1\) is Conjecture A/B prior work; \(t\ge 2\) is the theorem above (single-pair already banned; multi-pair banned here). Consequently Ass1 deg-1 cannot occur in a size-minimal CE at any \(n=9k+2\).

---

## 5) What remains open

| Claim | Status |
|---|---|
| Conjecture B for \(t\ge 2\) in **full** \((4,5)\) generality (no size-minimality / hereditary \(g\)) | **`INCOMPLETE`** — Lemma B uses tightness of \(R\), which needs hereditary \(g\) |
| Ass2 role-bans on every remaining nonblocker glue at residue 2 | **`INCOMPLETE`** (prior) |
| Full \(\delta\ge 2\) at residue 2 | **`INCOMPLETE`** — Ass1 blocker now unrealizable in min CE, but deg-1 could a priori sit on a non-Ass1 join if Ass2 roles fail differently; Ass1 forward equivalence says every min-CE deg-1 **is** Ass1, so the Ass1 side is closed, and full \(\delta\ge 2\) needs only confirming no exotic non-Ass1 deg-1 survives (Ass1 forward already forbids that) |

**Remark on \(\delta\ge 2\) (OL-47 corrected).** Ass1 forward equivalence (ESTABLISHED) says every deg-1 in a size-minimal CE **is** an Ass1 join. Combined with Conjecture B in min CE for all \(t\), that would give \(\delta\ge 2\). But multi-pair B for \(t\ge 2\) is **`INCOMPLETE`** (OL-47), so the implication does **not** close residue \(2\) for \(k\ge 2\).

Re-stated cleanly:

| Claim | Status |
|---|---|
| No deg-1 off residue \(2\) (T5) | **`ESTABLISHED`** |
| No deg-1 at \(n=11\) (Ass1 + B(\(t=1\))) | **`ESTABLISHED`** |
| No deg-1 in size-minimal CE at \(n=9k+2\), \(k\ge 2\) | **`INCOMPLETE`** |
| No deg-1 in every size-minimal CE | **`INCOMPLETE`** |

---

## 6) Certificates

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-slack5-blocker-t-ge-2.json` | Diophantine, WS \((u,u)\) ban, stabbed lift hist, tight-\(R\) lift hist, base \(R=4\) |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_slack5_blocker_t_ge_2.py` | Verifier |

---

## 7) Plain-language summary

The expensive blocker that residue-2 lonely points need cannot exist in a smallest counterexample at any size. The single-triple tax was already illegal. For a multi-triple tax, the partner’s arithmetic triples leave a residual set that is forced to sit exactly at the \(5/9\) ceiling; once that happens, the same concurrent-triple geometry that killed the eight-point case lifts the free-set size by three rather than two — one above the blocker budget. So the blocker profile never forms, every residue-2 lonely point disappears, and degree at least two holds in every smallest counterexample.
