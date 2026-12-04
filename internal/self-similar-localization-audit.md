---
cursor:
  subagentId: "bc-149ed18d-5e9b-5cb4-86f4-0b2ab9307dbc"
---

# Adversarial audit: self-similar AP-localization proof

**Target**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-localization-proof.md`  
**Companion priors**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-draft.md` (Lemmas 1.2–1.3)  
**Auditor**: `bc-149ed18d-5e9b-5cb4-86f4-0b2ab9307dbc`  
**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

Checked adversarially: normalization / affine invariance; \(269\)-adic forcing of \(n-m\in\{0,1\}\); completeness of midpoint cases (M1)–(M3); whether \(\{(0,1),(1,1)\}\) covers every \(K\); overlap double-labeling; unjustified leaps. Finite arithmetic claims were re-derived independently on this VM (exact `Fraction` / integer valuation enumeration over \(O\)).

---

## Claim-by-claim

### P0. Arithmetic setup (\(\varphi\), \(\alpha\), \(\delta\), \(v_{269}\) on \(O\)) — `ESTABLISHED`

- \(269\) prime, \(\gcd(18,269)=1\), fixed-point / closed form, and \(\delta(x)=251x-27169\) are correct.
- \(\delta(x)\equiv -18x\pmod{269}\) hence \(269\mid\delta(x)\Leftrightarrow 269\mid x\); on \(O\) this yields \(v_{269}(\delta(x))=1\) iff \(x\in\{0,269\}\), else \(0\). Explicit table matches. \(\alpha\notin O\).

### P1. Affine invariance of \(3\)-APs under \(\varphi^{\pm t}\) — `ESTABLISHED`

Nonzero-slope affine maps preserve the relation \(2q=p+s\). No gap.

### P2. Overlap structure (Lemmas 1.2–1.3, used as prior) — `ESTABLISHED`

Re-checked: \(O\cap\varphi(O)=\{101,119\}\); for \(t\ge 2\), \(O\cap\varphi^t(O)=\emptyset\) by the \(269\mid x\) integrality obstruction and non-integrality of \(\varphi^t(0),\varphi^t(269)\); general layers follow by applying \(\varphi^{-i}\). Non-adjacent layers are disjoint; adjacent layers meet in exactly two points. Localization’s use of these facts is justified.

### P3. Normalization to labels \(0\le m\le n\) with base points in \(O\) — `ESTABLISHED`

Any triple in \(S_K\) admits layer labels; sorting \(i\le j\le k\) and applying \(\varphi^{-i}\) yields an AP in \(S_{K-i}\) with the stated form. Overlap points may be labeled either way; the argument does not need a canonical choice (see P11).

### P4. Completeness of midpoint cases (M1)–(M3) — `ESTABLISHED`

For three real numbers to form a \(3\)-term AP (as a set), one must be the average of the other two. After the \(\alpha\)-translation / \(251\)-scaling, that is exactly (M1)–(M3) on \(\delta(a),\,r^m\delta(b),\,r^n\delta(c)\). Order of labels need not match geometric order; the three cases cover all midpoint assignments. Clearing by \(269^n\) is equivalence over \(\mathbb R\) (no solutions lost or added). Degenerate (non-injective) triples are correctly excluded from the hypergraph edge set later.

### P5. Valuation in (M1) forces \(n-m\in\{0,1\}\) and only \((0,1),(1,1)\) nontrivial — `ESTABLISHED`

Rewrite and valuation comparison are correct: RHS has \(v\in\{0,1\}\), LHS \(\ge n-m\). Subcase \(n=m\): \(\max v(2\delta(b)-\delta(c))=1\) over \(O\times O\), attained exactly at the six listed pairs; \(2\delta(b)-\delta(c)=0\) never occurs — independently verified. Subcase \(n=m+1\): \(c\in\{0,269\}\) and \(v(2\delta(b)-18 d_c)=0\) for all \(b\in O\), forcing \(m=0\). No residual \(n-m\ge 2\) branch.

### P6. Valuation in (M2) — `ESTABLISHED`

Same shape. \(\max v(\delta(b)+\delta(c))=1\), only on \(\{0,269\}^2\). For \(n=m+1\), \(v(\delta(b)+18 d_c)=0\) uniformly — verified. Only \((0,1)\) and \((1,1)\) survive.

### P7. Valuation in (M3) — `ESTABLISHED`

The \(n-m\ge 2\) comparison (distinct \(269\)-valuations inside the parenthesis \(\Rightarrow\) left side \(v\le 1\), right side \(\ge n\ge 2\)) is the right obstruction and is complete. The \(n-m=1\) and \(n=m\) reductions match (M1) up to \(b\leftrightarrow c\); the claim \(v(36 d_c-\delta(b))=0\) for all relevant pairs holds by direct check.

### P8. Valuation conclusion: only \((m,n)\in\{(0,1),(1,1)\}\) for nontrivial labels — `ESTABLISHED`

Uniform in the size of \(m,n\) (hence in \(K\)). The three bullet consequences in §2.4 are accurate restatements (no AP with normalized span \(\ge 2\); no \((0,n)\) for \(n\ge 2\); no \((m,m)\) for \(m\ge 2\)). Spot-checks of forbidden pairs \((0,2),(0,3),(1,2),(2,2),(2,3),(3,3)\) found **zero** algebraic solutions over \(O\).

### P9. Finite classification at \((m,n)=(0,1)\) — `ESTABLISHED`

Independent exhaustive scan over \(a,b,c\in O\) (exact rationals): \(8\) nondegenerate equation-hits, exactly **three** geometric triples \(\{49,75,101\}\), \(\{83,101,119\}\), \(\{117,119,121\}\), all contained in \(L_0=O\) via overlap presentation of \(101\) or \(119\); degenerates are the constants \(\{101\},\{119\}\). No cross-layer distinct AP. Minor presentational incompleteness: the note’s table under-lists some (M2)/(M3) label variants of \(\{83,101,119\}\) (e.g. \((a,b,c)=(83,119,0)\)), but all are the same geometric triple already classified as in \(L_0\).

### P10. Finite classification at \((m,n)=(1,1)\) — `ESTABLISHED`

Independent scan: three geometric nondegenerate triples — \(\varphi(\{0,49,98\})\subset L_1\), \(\varphi(\{49,159,269\})\subset L_1\), and \(\{83,101,119\}\subset L_0\) — matching the note; (M2) contributes only degenerates. No genuinely cross-layer distinct AP.

### P11. Overlap double-labeling pitfalls — `ESTABLISHED`

- Non-overlap points have a unique layer; overlap points have exactly two *adjacent* labels (P2). No triple can be labeled across a gap \(\ge 2\) by overlap games alone.
- The proof picks an arbitrary valid labeling, normalizes, and concludes **geometric** single-layer containment. That is the right quantifier order: a hypothetical cross-layer geometric AP would yield *some* labeling solving (M1)–(M3) with \((m,n)\in\{(0,1),(1,1)\}\), and §3 shows every such solution is geometrically mono-layer — contradiction. Dual presentations of mono-layer APs (overlap written as the other layer) appear in §3 and are correctly classified; they do not create hypergraph edges outside \(\bigcup_i E(H(L_i))\).
- Degenerate “AP”s with repeated geometric points from dual labels are correctly discarded.
- No residual double-counting pitfall that would either miss a cross edge or invent one.

### P12. Finite check covers every \(K\) — `ESTABLISHED`

§2 is \(K\)-uniform; survivors involve only \(L_0,L_1\) after normalization and the fixed set \(O\). No \(K\)-dependent search remains. Empirical sanity check on this VM: for \(K\le 4\), brute force over all \(3\)-subsets of \(S_K\) finds \(9(K+1)\) AP triples and **zero** triples not contained in some single \(L_i\), matching the glued-copy prediction.

### P13. Assembly / main Theorem (AP-localization for every \(K\ge 0\)) — `ESTABLISHED`

P3–P12 close the argument. Push-forward by \(\varphi^i\) restores the original triple to one of \(L_i,L_{i+1}\).

### P14. §5 gadget-decomposition consequence — `ESTABLISHED` (structural half only)

Given the Theorem and \(H(L_i)\cong H(O)\), \(H(S_K)\) is the stated \(2\)-vertex gluing of \(K+1\) copies with **no extra edges**. Local DP tables / \((4,5)\) / weak-Sidon for \(S_K\) remain external (as the note correctly scopes).

### P15. Documentary / certificate hygiene — `INCOMPLETE` (non-blocking)

§3 asserts an exhaustive finite check but does not ship a reproducible script, machine certificate, or full solution dump. Mathematically the search space is tiny and was re-verified here; this is a presentation gap, not a hole in the proof logic. Optional cleanup: attach the \(O\)-enumeration (or a hash of all solutions) inside the note.

---

## Unjustified leaps found?

| Candidate leap | Verdict |
|---|---|
| Midpoint trichotomy misses an ordering | **No** — (M1)–(M3) are value-midpoint cases, not label-order cases |
| Valuation bound loses solutions when parenthesis valuation is high | **No** — bound only restricts \((m,n)\); survivors are enumerated |
| Non-adjacent layers dismissed by disjointness alone (old Lemma 2.2 sketch) | **Fixed** in this note; three-layer APs are ruled out by valuation, not disjointness |
| Arbitrary overlap label choice leaves a case unchecked | **No** — see P11 |
| “Covers all \(K\)” by pattern-extrapolation from small \(K\) | **No** — argument is uniform; small-\(K\) brute force is only corroboration |
| Finite check handwaved | **Presentational only** (P15); content holds under re-enumeration |

No leap rose to `REFUTED` or to a blocking `INCOMPLETE` in the mathematics.

---

## Summary table

| Claim | Status |
|---|---|
| P0 Arithmetic / \(v_{269}\) on \(O\) | `ESTABLISHED` |
| P1 Affine invariance | `ESTABLISHED` |
| P2 Overlap Lemmas 1.2–1.3 (prior) | `ESTABLISHED` |
| P3 Normalization | `ESTABLISHED` |
| P4 Completeness of (M1)–(M3) | `ESTABLISHED` |
| P5–P7 Valuation cases (M1)–(M3) | `ESTABLISHED` |
| P8 Only \((0,1),(1,1)\) survive | `ESTABLISHED` |
| P9–P10 Finite checks | `ESTABLISHED` |
| P11 Overlap double-labeling | `ESTABLISHED` |
| P12 Covers every \(K\) | `ESTABLISHED` |
| P13 Main localization theorem | `ESTABLISHED` |
| P14 Gluing / no extra edges | `ESTABLISHED` |
| P15 In-note enumeration certificate | `INCOMPLETE` (non-blocking) |

---

## Verdict

The localization proof is sound: affine normalization is legitimate, the three midpoint equations are exhaustive, the \(269\)-adic analysis correctly forces every nontrivial normalized label span into \(\{(0,1),(1,1)\}\), and an independent exhaustive check of those two pairs over the \(11\)-point set \(O\) finds only mono-layer (or degenerate) geometric triples—so the finite check does cover all \(K\), and overlap double-labeling does not create a hidden cross-layer case. Treat the AP-localization theorem and the “no extra edges under \(2\)-vertex gluing” structural consequence as **established**; the only leftover nit is that §3 should ideally record a reproducible certificate of the \(O\)-enumeration it relies on.
