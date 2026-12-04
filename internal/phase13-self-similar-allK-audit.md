---
cursor:
  subagentId: "bc-3e75f977-69c9-5b58-b135-3c9bdaca8d43"
---

# Adversarial audit: self-similar \((4,5)\) for all \(K\)

**Task:** OL-69  
**Date:** 2026-12-02 (America/Chicago)  
**Status labels:** `ESTABLISHED` · `INCOMPLETE` · `REFUTED`  
**Independence:** exact `Fraction` / integer arithmetic only; no OPL; no rubber-stamp of missing text.

**Claim under audit (workspace assertion):** `theory/known_results/self_similar_analysis.md` upgraded to **PROVE** that
\[
S_K=\bigcup_{i=0}^K\varphi^i(O)
\]
is a \((4,5)\)-set for every \(K\ge 0\), via
1. a \(269\)-adic / “top-level cancellation” descent proving **weak Sidon across layers**,
2. AP-localization \(\Rightarrow\) **linearity** of \(H(S_K)\),
3. composition with the equivalence \((4,5)\Leftrightarrow\) weak Sidon \(+\) linear,
4. finite certificates / scripts covering the written proof.

**OL-46/47:** preserved **`INCOMPLETE`** (this audit does not touch deg-1 bans / multi-pair Conjecture B / strict \(5/9\)).

---

## Layman summary

The self-similar tower glues copies of an 11-point gadget \(O\) by two shared “hinges.” Two separate facts are needed before you can call every depth a \((4,5)\)-set:

- **No funny pair-sums across floors** (weak Sidon for the whole tower).
- **No two arithmetic-progression “bolts” share two points** (linearity of the AP-hypergraph).

Store materials already have a solid proof that every 3-term AP sits inside a single floor, and a prior audit marked that localization **`ESTABLISHED`**. Linearity of the glued tower then follows from that plus a tiny check on \(O\): the two entry hinges are never themselves an AP-edge, so adjacent floors cannot double-bolt the shared pair. The abstract dictionary “\((4,5)\) means weak Sidon plus linear” is already **`ESTABLISHED`** in-store (Cor. D1).

What this auditor **could not open** on this VM is the actual upgraded writeup and its all-\(K\) weak-Sidon certificate:

- missing: `/agent/Erdos-757-Research/theory/known_results/self_similar_analysis.md` (claimed Lemma 7–Theorem 9)
- missing: `/agent/Erdos-757-Research/scripts/certify_self_similar_weak_sidon_allK.py`
- missing: `/agent/Erdos-757-Research/data/certificates/self-similar-weak-sidon-allK-certificate-*.json`
- no store copies of those three artifacts

Without that text, the all-\(K\) weak-Sidon descent is **not** audited. Empirical checks through \(K\le 6\) pass, and an external erdosproblemaday sketch exists, but neither is a substitute for verifying the claimed in-workspace proof. So the headline “\((4,5)\) for all \(K\) is PROVE’d” stays **`INCOMPLETE`** here — not rubber-stamped, not refuted.

---

## What was opened vs missing

| Artifact | Status on this VM |
|---|---|
| `/agent/Erdos-757-Research/theory/known_results/self_similar_analysis.md` | **MISSING** (workspace empty / no Erdos-757-Research checkout) |
| `/agent/Erdos-757-Research/scripts/certify_self_similar_weak_sidon_allK.py` | **MISSING** |
| `/agent/Erdos-757-Research/data/certificates/self-similar-weak-sidon-allK-certificate-*.json` | **MISSING** |
| Store copies of the three above | **NONE** |
| `/cursor/stores/.../internal/self-similar-localization-proof.md` | opened |
| `/cursor/stores/.../internal/self-similar-localization-audit.md` | opened |
| `/cursor/stores/.../internal/self-similar-analysis-draft.md` | opened (explicitly leaves \(S_K\) weak Sidon / \((4,5)\) **external**) |
| `/cursor/stores/.../internal/general-arithmetic-realizability.md` Cor. D1 | opened |
| `/cursor/stores/.../internal/phase12-external-results-review.md` | opened |
| `/cursor/stores/.../docs/phase13-session-report.md` Ass7 carryover | opened |

Worked from store drafts + independent recomputation, as instructed when workspace paths are absent.

---

## Claim-by-claim

### C1. \(269\)-adic / valuation argument for weak Sidon for all \(K\) — `INCOMPLETE`

**Workspace claim:** a \(269\)-adic “top-level cancellation” descent proves every \(S_K\) is weak Sidon.

**Audit:**

- The only in-store self-similar writeups are the localization note and the older recurrence draft. The draft’s §6 item (3) still lists “verify each \(S_K\) is \((4,5)\), hence weak Sidon” as **external**. Localization §6 explicitly says weak Sidon / \((4,5)\) is **not addressed**.
- The files named as carrying Lemma 7–Theorem 9 and the all-\(K\) certificate were **not present** on this VM, and no store duplicates were found.
- Independent finite check (exact `Fraction`): \(S_K\) is weak Sidon for all \(K\le 6\) (`ESTABLISHED` as finite evidence only).
- Spot probe of a “unique deepest level” obstruction for the cleared equation \(a+b=c+d\) found **no** genuine cross-layer weak-Sidon hits for normalized span \(\le 4\). That is consistent with a descent, but it is **not** a written all-\(K\) proof and does not certify the missing Lemma 7 text (coefficient-\(2\) cases, overlap double-labels, four-point vs three-point pairings, etc.).
- External erdosproblemaday sketch (fixed point \(L\), span bound, shift-census) is **out of scope as a dependency** until ported and audited; hostile-referee history on that page already flagged gaps that needed fixing. This audit does not import it as `ESTABLISHED`.

**Verdict:** **`INCOMPLETE`** (blocking for the headline all-\(K\) \((4,5)\) claim). Not `REFUTED`: no counterexample found through \(K=6\), and no contradiction to the *existence* of a descent was obtained.

---

### C2. Localization \(\Rightarrow\) no cross-layer AP edges / linearity of \(H(S_K)\) — split

#### C2a. AP-localization for every \(K\) — `ESTABLISHED`

Prior independent audit `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-localization-audit.md` marks the localization theorem `ESTABLISHED`. This auditor re-checked the structural inputs used below:

- overlap lemmas / \(269\mid x\) integrality on \(O\) (draft Lemmas 1.2–1.3);
- \(\delta\)-valuations on \(O\): \(v_{269}(\delta(x))=1\) iff \(x\in\{0,269\}\), else \(0\);
- empirical: for \(K\le 6\), every AP-edge of \(S_K\) is contained in some single layer, and \(m=9(K+1)\).

No reason was found to reopen the localization theorem.

#### C2b. Localization \(\Rightarrow\) “no cross-layer AP edges” — `ESTABLISHED`

This is literally the localization theorem: every 3-AP in \(S_K\) lies in one \(L_i\). Equivalently, \(E(H(S_K))=\bigcup_i E(H(L_i))\) with overlaps only at the two hinge vertices.

#### C2c. Localization alone \(\Rightarrow\) linearity of \(H(S_K)\) — `REFUTED` as a reading

Localization kills **cross-layer edges**, not automatic linearity. Linearity can still fail if:

- some layer \(H(L_i)\cong H(O)\) is already non-linear, or
- two edges from **adjacent** layers both contain the two shared hinge points.

So “localization \(\Rightarrow\) linearity” with no further check is a **bad reading** (`REFUTED` as a leap).

#### C2d. Localization \(+\) finite \(H(O)\) facts \(\Rightarrow\) linearity of \(H(S_K)\) — `ESTABLISHED`

Finite checks on \(O\) (exact):

- \(H(O)\) has the nine edges listed in the draft Lemma 3.2 and is **linear**;
- **no** edge of \(H(O)\) contains both entry terminals \(\{0,269\}\);
- **yes**, one edge contains both exit terminals \(\{101,119\}\) (namely \(\{83,101,119\}\)).

Argument:

1. Within one layer: isomorphic to \(H(O)\), hence linear.
2. Non-adjacent layers are disjoint (overlap lemmas) ⇒ cannot share two vertices.
3. Adjacent layers share exactly two vertices \(B=\{\varphi^i(101),\varphi^i(119)\}\). The only way to get a 2-vertex intersection across layers is for both layers to contain an edge through \(B\).
4. Under the gluing, \(B\) is the **exit** pair of copy \(i\) and the **entry** pair of copy \(i+1\). Exit-through-\(B\) exists in \(H(O)\); entry-through-\(\{0,269\}\) does **not**. Hence at most one of the two copies contributes an edge through \(B\).

Therefore \(H(S_K)\) is linear for every \(K\ge 0\).

**Note:** erdosproblemaday’s three-line \((4,5)\) deduction uses the same “no progression through both \(0\) and \(269\)” fact; it is necessary, not optional.

---

### C3. Composition with \((4,5)\Leftrightarrow\) weak Sidon \(+\) linear — `ESTABLISHED` (logic); headline still blocked

Store Cor. D1 (`internal/general-arithmetic-realizability.md`):

> A finite set \(A\subset\mathbb R\) is a \((4,5)\)-set iff it is weak Sidon and \(H(A)\) is linear.

Proof sketch re-checked adversarially:

- Gap classification on four sorted points: the only distance coincidences are 3APs or the weak-Sidon collision \(x_0+x_3=x_1+x_2\).
- Weak Sidon removes the latter.
- In a 4-set, any two distinct 3-subsets share two vertices, so “at most one 3AP in every 4-set” \(\Leftrightarrow\) linearity of \(H(A)\).
- Converse direction cites Ma–Tang Prop. 2.2 / Lem. 2.4 (already treated as established citations in-store).

Spot-check: on \(O\) and \(S_0,\ldots,S_6\), weak Sidon \(+\) linear holds and \((4,5)\) holds (exact).

**Composition:**
\[
\bigl(\text{WS for all }K\bigr)\ +\ \bigl(\text{linearity for all }K\bigr)\ \Longrightarrow\ \bigl((4,5)\text{ for all }K\bigr).
\]
Logic **`ESTABLISHED`**. Premises: linearity `ESTABLISHED` (C2d); weak Sidon all-\(K\) still `INCOMPLETE` (C1). Hence the composed headline remains **`INCOMPLETE`**.

---

### C4. Certificate / script coverage vs the written proof — `INCOMPLETE`

| Expected coverage | Present? |
|---|---|
| Writeup Lemma 7–Theorem 9 weak-Sidon descent | **No** (workspace path missing) |
| `certify_self_similar_weak_sidon_allK.py` | **No** |
| `self-similar-weak-sidon-allK-certificate-*.json` | **No** |
| Store duplicate of the above | **No** |
| Prior localization finite-check hygiene | still only presentational gap (P15 of localization audit); mathematics audited |
| This auditor’s finite package | **Yes** (optional; does **not** replace the missing all-\(K\) WS cert) |

Optional artifacts written by this audit:

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_self_similar_allK_audit.py`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-self-similar-allK-audit-finite.json`

These certify only the finite ingredients listed in their `scope` field.

---

### C5. Headline: \(S_K\) is \((4,5)\) for all \(K\) — `INCOMPLETE`

Blocked on C1 (missing/unaudited all-\(K\) weak-Sidon descent). C2d and C3 are ready to fire once C1 is supplied as auditable text + certificate.

Finite unconditional: \(S_K\) is \((4,5)\) for all \(K\le 6\) (`ESTABLISHED`).

---

### C6. OL-46 / OL-47 — `INCOMPLETE` (preserved)

No deg-1 ban, no multi-pair Conjecture B repair, no strict \(5/9\) proof. Unchanged.

---

## Summary table

| ID | Claim | Status |
|---|---|---|
| C1 | \(269\)-adic weak Sidon for all \(K\) (claimed Lemma 7) | **`INCOMPLETE`** (writeup/cert missing; \(K\le 6\) OK) |
| C2a | AP-localization for all \(K\) | **`ESTABLISHED`** |
| C2b | No cross-layer AP edges | **`ESTABLISHED`** |
| C2c | Localization alone \(\Rightarrow\) linearity | **`REFUTED`** (as a leap) |
| C2d | Localization \(+\) \(H(O)\) facts \(\Rightarrow\) linearity | **`ESTABLISHED`** |
| C3 | \((4,5)\Leftrightarrow\) WS \(+\) linear (Cor. D1) + composition logic | **`ESTABLISHED`** |
| C4 | Claimed cert/script coverage of the WS proof | **`INCOMPLETE`** |
| C5 | Headline: \((4,5)\) for all \(K\) | **`INCOMPLETE`** |
| C6 | OL-46/47 | **`INCOMPLETE`** (preserved) |

---

## What would close C1 / C5

Port into the store (or remount the toolkit workspace) **all** of:

1. the full weak-Sidon descent writeup (every midpoint/sum case, overlap labeling, coefficient-\(2\), reduction to a finite check on \(O\) or a uniform valuation with no hidden span gap),
2. a deterministic exact-arithmetic certificate script,
3. the JSON certificate those checks emit,

then re-run an independent audit against that text. Until then, do **not** mark Ass7’s all-\(K\) \((4,5)\) obligation `ESTABLISHED`.

---

# REMOUNT AUDIT (OL-70) — independent, adversarial

**Remount auditor:** `bc-8f5a97fd-7d47-52f7-a74a-f936209b2c02`  
**Date:** 2026-12-02 (America/Chicago)  
**Independence:** exact `Fraction` / integer arithmetic only; no OPL; prior OL-69 not rubber-stamped.  
**OL-46/47:** preserved **`INCOMPLETE`**.

Artifacts now present (were missing on OL-69):

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-allK-writeup.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/certify_self_similar_weak_sidon_allK.py`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/self-similar-weak-sidon-allK-certificate-20261202T203434Z.json`

Optional remount cert (extra finite facts):

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-self-similar-allK-remount-OL70.json`

Script rerun (shimmed `erdos757` stubs for `O_INTS` / `is_weak_sidon` only; package absent on this VM): wrote
`data/certificates/self-similar-weak-sidon-allK-certificate-20261202T203908Z.json` with the same logical checks.

---

## Remount layman summary

The missing all-\(K\) writeup and certificate are now in Context. The weak-Sidon descent idea is sound, but **Lemma 7 as written is not airtight**: it jumps from “two max-level terms cannot sit on the same side” to “exactly one max-level term on each side,” skipping the \(2{+}1\) and \(2{+}2\) distributions, and its “iterate down to \(O\)” story does not match the \(1{+}1\) cancellation (that case just forces equal pairs).  

Those missing branches are empty on the nose: among nonboundary points of \(O\), there is **no** \(a+b\equiv c\pmod{269}\) and **no** two distinct pairs with equal sum even mod \(269\). With those two extra finite checks (plus \(O\) weak Sidon and no nonboundary pair summing to \(269\)), a repaired case analysis proves weak Sidon for every \(K\).  

Lemma 8 as written still makes the bad leap “localization ⇒ linearity”; linearity needs the hinge fact that no AP-edge of \(O\) contains both entry terminals \(\{0,269\}\) (OL-69 C2d). That hinge holds. Cor. D1 composition is unchanged. Headline \((4,5)\) for all \(K\) therefore follows.

---

## Remount claim-by-claim

### C1. \(269\)-adic weak Sidon for all \(K\) — `ESTABLISHED` (repaired; writeup text not accepted as written)

**Writeup Lemma 7 gaps (adversarial):**

1. **Unjustified dichotomy.** After ruling out “both max-level terms on the same side,” the text concludes there is exactly one max-level term per side. That ignores \((n_L,n_R)\in\{(2,1),(1,2),(2,2)\}\).
2. **Bogus iteration narrative.** In the genuine \(1{+}1\) case, matching residues force the same base point; cancelling yields partner equality, i.e. identical pairs — not a residual smaller collision to induct on.
3. **Sloppy finite-check blurb.** The reproducibility note says “no distinct pair \(a,b\in O\) sums to \(269\)”; false as stated (\(0+269=269\)). The proof body correctly uses \(O\setminus\{0,269\}\). The JSON cert is the precise statement.
4. **Original cert under-scopes a complete proof.** It checks \(O\) weak Sidon and no nonboundary pair sum \(269\), but not the \(2{+}1\) / distinct-pair mod-\(269\) emptiness needed to close the skipped branches.

**Repaired case analysis (auditor-owned; exact):**

Setup as in the writeup: fixed point \(L=27169/251\), \(u(a)=251a-101\cdot 269\), canonical layer reps (Lemma 6), cleared integer equation after multiplying by \(251\cdot 269^m\). Closed form \(x=\varphi^t(a)=L+(18/269)^t u(a)/251\) re-checked for all \(a\in O\), \(t\le 4\).

Assume a weak-Sidon collision of two distinct unordered pairs of distinct points in \(S_K\), written in canonical labels. Let \(m=\max t_i\).

- If \(m=0\): collision inside \(O\), impossible (\(O\) weak Sidon; certified).
- If \(m>0\): every max-level base point lies in \(NB:=O\setminus\{0,269\}\), so \(u(a)\not\equiv 0\pmod{269}\). Reducing the cleared equation mod \(269\) yields
  \[
  \sum_{t_i=m,\,i\in L}u(a_i)\equiv\sum_{t_j=m,\,j\in R}u(a_j)\pmod{269}.
  \]
  Let \((n_L,n_R)\) be the max-level counts on the two sides (\(n_L+n_R\in\{1,2,3,4\}\), each \(\le 2\)).

| \((n_L,n_R)\) | Obstruction |
|---|---|
| \((1,0)\) or \((0,1)\) | \(u(a)\equiv 0\pmod{269}\), contradiction |
| \((2,0)\) or \((0,2)\) | \(u(a)+u(b)\equiv 0\Rightarrow a+b\equiv 0\pmod{269}\Rightarrow a+b=269\) with \(a,b\in NB\), impossible (cert) |
| \((1,1)\) | \(u(a)\equiv u(b)\Rightarrow a=b\) (injectivity of \(a\mapsto 251a\bmod 269\) on \(NB\)) ⇒ same geometric point on both sides ⇒ partners equal ⇒ pairs identical, not a collision |
| \((2,1)\) or \((1,2)\) | \(a+b\equiv c\pmod{269}\) for distinct \(a,b,c\in NB\). **Zero** such triples (remount finite check). If two of \(\{a,b,c\}\) coincide, either a repeated point in one pair (invalid) or \(u(b)\equiv 0\) (contradiction) |
| \((2,2)\) | No lower-order terms ⇒ \(a+b=c+d\) exactly. Distinct pairs contradict \(O\) weak Sidon; equal pairs are not a collision. (Also: **zero** distinct \(NB\)-pairs with \(a+b\equiv c+d\pmod{269}\).) |

Same-side double \(a=a\): \(2u(a)\equiv 0\Rightarrow u(a)\equiv 0\) since \(269\) odd, contradiction.

Hence no collision: \(S_K\) is weak Sidon for every \(K\ge 0\).

**Finite sanity (not the proof):** \(S_K\) weak Sidon for all \(K\le 8\) by direct exact enumeration.

**Verdict:** mathematical claim **`ESTABLISHED`**. Writeup Lemma 7 prose **`INCOMPLETE` as written** (must not be cited as the proof of record without the case table above).

---

### C2. Localization / linearity — remount confirms OL-69 split

| ID | Claim | Remount |
|---|---|---|
| C2a | AP-localization for all \(K\) | **`ESTABLISHED`** (prior localization audit; no reason to reopen; writeup Thm 3 cites it) |
| C2b | No cross-layer AP edges | **`ESTABLISHED`** (literal localization) |
| C2c | Localization alone ⇒ linearity | **`REFUTED`** as a leap — **and writeup Lemma 8 commits exactly this leap** |
| C2d | Localization \(+\) \(H(O)\) facts ⇒ linearity | **`ESTABLISHED`** |

**C2d re-check (exact):** \(H(O)\) has 9 edges, is linear; **no** edge contains \(\{0,269\}\); **yes** edge \(\{83,101,119\}\) contains the exit pair. Adjacent layers share only the exit/entry hinge; entry-through-hinge is absent, so at most one layer contributes an edge through the shared pair. Non-adjacent layers are disjoint. ∎

---

### C3. Composition \((4,5)\Leftrightarrow\) WS \(+\) linear — `ESTABLISHED`

Store Cor. D1 unchanged. Spot-check: for every \(K\le 8\), \((4,5)\) holds iff weak Sidon and linear. Composition fires: C1 + C2d ⇒ all-\(K\) \((4,5)\).

---

### C4. Cert / script coverage vs writeup — split

| Subclaim | Status |
|---|---|
| Named writeup checks (`O` WS; no nonboundary pair sum \(269\); \(u\)-mod injectivity) reproduced by script + `…203434Z.json` | **`ESTABLISHED`** |
| Those checks alone cover a complete all-\(K\) WS proof | **`REFUTED`** (skip \(2{+}1\)/\(2{+}2\)) |
| Remount cert supplies the missing finite obligations (`no_abc_mod`, `no_abcd_mod`, hinge facts, \(K\le 8\) sanity) | **`ESTABLISHED`** |

**Overall C4 (end-to-end finite coverage of the repaired proof):** **`ESTABLISHED`** with the remount cert included; **original cert alone insufficient**.

Script note: `certify_self_similar_weak_sidon_allK.py` imports `erdos757.*` (not packaged in the store). Logic recomputed independently; script also ran under a local shim and emitted an equivalent JSON.

---

### C5. Headline: \(S_K\) is \((4,5)\) for all \(K\) — `ESTABLISHED`

Premises airtight under remount:

- weak Sidon all \(K\) (C1 repaired),
- linearity all \(K\) (C2d, not writeup Lemma 8),
- Cor. D1 (C3).

Writeup Theorem 9’s dependency on Lemma 8’s text is defective; the headline claim still holds via C2d.

Finite unconditional: \((4,5)\) for all \(K\le 8\) (`ESTABLISHED`).

---

### C6. OL-46 / OL-47 — `INCOMPLETE` (preserved)

No deg-1 ban, no multi-pair Conjecture B, no strict \(5/9\). Unchanged.

---

## Remount summary table (authoritative for OL-70)

| ID | Claim | OL-69 | OL-70 remount |
|---|---|---|---|
| C1 | \(269\)-adic WS for all \(K\) | `INCOMPLETE` (files missing) | **`ESTABLISHED`** (repaired case analysis) |
| C2a | AP-localization | `ESTABLISHED` | **`ESTABLISHED`** |
| C2b | No cross-layer AP edges | `ESTABLISHED` | **`ESTABLISHED`** |
| C2c | Localization alone ⇒ linear | `REFUTED` | **`REFUTED`** (Lemma 8 text fails) |
| C2d | Localization \(+\) hinge ⇒ linear | `ESTABLISHED` | **`ESTABLISHED`** |
| C3 | Cor. D1 + composition | `ESTABLISHED` | **`ESTABLISHED`** |
| C4 | Cert/script coverage | `INCOMPLETE` | **`ESTABLISHED`** (with remount cert; original alone insufficient) |
| C5 | \((4,5)\) for all \(K\) | `INCOMPLETE` | **`ESTABLISHED`** |
| C6 | OL-46/47 | `INCOMPLETE` | **`INCOMPLETE`** (preserved) |

---

## What still should not be cited as proof-of-record

- Writeup **Lemma 7** prose without the remount case table.
- Writeup **Lemma 8** as a linearity proof (use C2d / hinge fact instead).
- External erdosproblemaday sketches (still out of scope; not used).
