---
cursor:
  subagentId: "bc-82d8f4dd-a9b6-5331-9eab-129994498980"
---

# Adversarial independent audit — claimed “no deg-1 at n=20” kill (Erdős #757)

**Auditor:** worker `bc-82d8f4dd-a9b6-5331-9eab-129994498980`  
**Task:** OL-56  
**Date:** 2026-12-02 (America/Chicago)

**Attacked source:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-leaf-partner-degree-audit.md`  
**Certificate rechecked:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/leaf_partner_degree_table.json`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used for verdicts. Exact integer / ceiling arithmetic only. Standing T5/T6/T7/Ass1/RTC sandwiches re-checked from store audits; multi-pair Lemmas A/B **not** invoked.

**Preserved:** OL-46/47 — multi-pair Conjecture B for \(t\ge 2\) and full \(\delta\ge 2\) in every size-minimal CE remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## Headline scoreboard

| # | Claim under attack | Source label | **Audit** |
|---|---|---|---|
| A1 | \(T_y,T_z\) tight \(18/10\) + HY ⇒ \(m(T)\ge 16\) | ESTABLISHED | **`ESTABLISHED`** |
| A2 | \(m(H)=m(T)+\deg(\mathrm{partner})\le 18\) ⇒ \(\deg\le 2\) | ESTABLISHED | **`ESTABLISHED`** |
| A3 | Single-pair ban + dual stabbing ⇒ \(r\ge 2\) ⇒ \(\deg\ge 3\) | ESTABLISHED | **`ESTABLISHED`** |
| A4 | A2+A3 contradict ⇒ **no deg-1 at \(n=20\)** | ESTABLISHED | **`ESTABLISHED`** |
| A5 | General \(\deg\le\lfloor 4k/3\rfloor\); degree-budget kill only for \(k\in\{1,2\}\) | ESTABLISHED | **`ESTABLISHED`** |
| A6 | Same budget kills deg-1 for all residue-\(2\) (\(k\ge 3\)) | INCOMPLETE | **`INCOMPLETE`** (agreed) |
| A7 | OL-46/47 multi-pair / full \(\delta\ge 2\) | PRESERVED | **`PRESERVED`** (`INCOMPLETE`) |
| A8 | Silent reuse of refuted multi-pair Lemmas A/B | — | **`REFUTED`** as a dependence (not used) |

**Bottom line.** The \(n=20\) deg-1 kill survives adversarial re-derivation: HY pins each twin core at \(\ge 16\) edges, the midpoint cap forces partner degree \(\le 2\), and the independently re-audited single-pair tax plus dual stabbing force partner degree \(\ge 3\). No step needs multi-pair A/B. The same budget only contradicts for \(k=1,2\); OL-46/47 stay open.

---

## 0) Setup and attack plan

\(g(n)=\lceil 5n/9\rceil\). Size-minimal CE: \(\alpha=g(n)-1\); every proper nonempty induced AP-subhypergraph has \(\alpha\ge g(\cdot)\).

Under deg-1 \(x\) with leaf \(\{x,y,z\}\) at \(n=9k+2\): \(T_y=H-\{x,y\}\), \(T_z=H-\{x,z\}\), \(I=V\setminus\{x,y,z\}\).

**Attacks attempted (all failed; details below):**
1. HY inapplicable to induced twin cores (linearity / \(F_7\) inheritance).
2. Edge-partition leak via \(\{y,z,w\}\) or non-link \(y\)-edges.
3. “Stab” = mere intersection (would break single-pair tax).
4. Equality case \(\alpha(I\setminus P)=a-1\) surviving.
5. Hidden use of refuted multi-pair Lemma B Step-1 / Lemmas A/B.
6. Identity \(9k-\lceil 23k/3\rceil=\lfloor 4k/3\rfloor\) failing for some \(k\).
7. Certificate drift vs recomputed floors.

---

## 1) Attack A1 — tight cores + HY ⇒ \(m(T)\ge 16\) — `ESTABLISHED`

### 1.1 Twin-core sandwich (T7; re-checked)

At \(k=2\): \(n=20\), \(g(20)=12\), CE \(\alpha=11\).

- Lower: minimality ⇒ \(\alpha(T_y)\ge g(18)=10\).
- Upper: MIS \(S\) of \(T_y\) ⇒ \(S\cup\{x\}\) independent in \(H\) (unique \(x\)-edge needs \(y\)) ⇒ \(\alpha(T_y)\le\alpha(H)-1=10\).

Sandwich: \(\alpha(T_y)=10\) on \(18\) verts, slack \(0\), \(\tau=8\). Symmetrically \(T_z\).

### 1.2 HY applicability

Ma–Tang Thm 5.3: \(17\tau\le 5\|V\|+3m\) for \(3\)-uniform linear \(F_7\)-free hypergraphs. Induced vertex-deletions of \(H(A)\) inherit linearity and \(F_7\)-freeness (both are hereditary under taking subhypergraphs). No need for the deleted set to remain a \((4,5)\)-set.

### 1.3 Exact floor

\[
17\cdot 8=136\le 5\cdot 18+3m(T)=90+3m(T)\implies 3m(T)\ge 46\implies m(T)\ge\Bigl\lceil\frac{46}{3}\Bigr\rceil=16.
\]
Sharpness: \(5\cdot 18+3\cdot 15=135<136\) (so \(m=15\) impossible); \(m=16\) gives \(138\ge 136\).

| A1 | **`ESTABLISHED`** |
|---|---|

---

## 2) Attack A2 — edge partition + cap ⇒ \(\deg\le 2\) — `ESTABLISHED`

### 2.1 Edge partition

**Claim.** \(m(H)=m(T_y)+\deg(y)\).

Edges of \(H\) split as:
1. edges contained in \(I\cup\{z\}=V(T_y)\) — exactly edges of \(T_y\);
2. edges containing \(y\) — exactly \(\deg(y)\) many.

**Leak checks:**
- Unique \(x\)-edge \(\{x,y,z\}\) contains \(y\) ⇒ sits in (2), not in \(T_y\).
- Boundary triple \(\{y,z,w\}\): shares two vertices with the leaf ⇒ forbidden by linearity (Lem 2.5).
- Second edge through \(x\): contradicts \(\deg(x)=1\).

So every non-leaf \(y\)-edge is a link \(\{y,a,b\}\) with \(\{a,b\}\subset I\). Partition is exhaustive and disjoint. Symmetrically for \(z\).

### 2.2 Degree upper bound

Lem 2.4: \(m(H)\le n-2=18\). With §1:
\[
\deg(y)=m(H)-m(T_y)\le 18-16=2.
\]
Symmetrically \(\deg(z)\le 2\).

Ass1 density \(m(H)\ge 18\) at a size-20 CE (recomputed: \(S_{\mathrm{CE}}=-1\), \(\lceil(23\cdot 20-17\cdot(-1))/27\rceil=18\)) forces \(m(H)=18\) exactly, but is **optional** for the \(\le 2\) bound — the cap alone suffices.

| A2 | **`ESTABLISHED`** |
|---|---|

---

## 3) Attack A3 — single-pair ban ⇒ \(r\ge 2\) ⇒ \(\deg\ge 3\) — `ESTABLISHED`

### 3.1 Dual stabbing (RTC / Ass1; dependence acknowledged)

Under the deg-1 hypothesis, Ass1 forward + RTC give: every MIS of \(I\) is blocked by a \(y\)-link and by a \(z\)-link; opposite pairs form matchings \(M_y,M_z\) stabbing every MIS of \(I\). Write \(r_y=\|M_y\|\). Blocking ⇒ \(r_y\ge 1\).

**Degree identity.** \(\deg(y)=1+r_y\) (leaf + interior links; §2.1 eliminates other \(y\)-edges).

### 3.2 Single-pair tax — re-derived (no inheritance of labels)

**Lemma.** If a single pair \(P\subset I\) lies in every MIS of \(I\), with \(\|I\|=9k-1\), \(\alpha(I)=a=5k\), then in a size-minimal CE
\[
\alpha(I\setminus P)\le a-2 < g(9k-3)=a-1.
\]

*Upper bound.* No size-\(a\) independent set lives in \(I\setminus P\), so \(\alpha(I\setminus P)\le a-1\).

If equality, let \(J\) be a MIS of \(I\setminus P\). Then \(\|J\|=a-1\) and \(J\) is independent in \(I\). Since \(\alpha(I)=a\), some \(v\in I\setminus J\) joins \(J\). Maximality of \(J\) inside \(I\setminus P\) forbids joins from \(I\setminus P\), so \(v\in P\). Thus \(J\cup\{v\}\) is a MIS of \(I\) containing only one point of \(P\), contradicting that every MIS contains the full pair. (If neither point of \(P\) joins \(J\), then \(\alpha(I)\le a-1\), also a contradiction.) Hence \(\alpha(I\setminus P)\le a-2\).

*Ceiling.* \(|I\setminus P|=9k-3\). Exact identity for all \(k\ge 1\): \(g(9k-3)=5k-1=a-1\) (verified \(k=1..40\)). Size-minimality ⇒ \(\alpha(I\setminus P)\ge g(9k-3)=a-1\), contradicting \(\le a-2\).

**Stabbing ≠ mere intersection.** A link \(\{y,a,b\}\) blocks \(S\) iff \(\{a,b\}\subseteq S\). So \(r_y=1\) really means one full pair sits in every MIS — the lemma’s hypothesis.

**Specialization \(k=2\):** \(|I|=17\), \(a=10\), residual on \(15\) verts has \(g(15)=9\), single-pair forces \(\alpha\le 8\).

### 3.3 Degree lower bound

Single-pair exclusion ⇒ \(r_y\neq 1\). With \(r_y\ge 1\): \(r_y\ge 2\), hence
\[
\deg(y)\ge 1+2=3.
\]
Symmetrically \(\deg(z)\ge 3\).

**No multi-pair A/B.** This step only forces \(r\ge 2\); it does **not** forbid multi-pair covers. Refuted Lemma B Step-1 / incomplete Lemmas A/B are not cited.

| A3 | **`ESTABLISHED`** |
|---|---|

---

## 4) Attack A4 — contradiction at \(n=20\) — `ESTABLISHED`

Under size-min CE + deg-1 at \(n=20\):
- §2 ⇒ \(\deg(y),\deg(z)\le 2\);
- §3 ⇒ \(\deg(y),\deg(z)\ge 3\).

Contradiction. **No deg-1 vertex in a size-minimal CE at \(n=20\).**

(Pendant/T6 + blocking also force \(\deg\ge 2\), pinning exact degree \(2\) under the hyp before the stabbing lower bound; exactness is not required for the kill.)

| A4 | **`ESTABLISHED`** |
|---|---|

---

## 5) Attack A5 — general \(\lfloor 4k/3\rfloor\); kill window — `ESTABLISHED`

T7: twin core \(T\) has \(9k\) verts, \(\alpha=5k\), \(\tau=4k\).

HY:
\[
17\cdot 4k\le 5\cdot 9k+3m(T)\implies m(T)\ge\Bigl\lceil\frac{23k}{3}\Bigr\rceil.
\]
Cap \(m(H)\le n-2=9k\):
\[
\deg(y)\le 9k-\Bigl\lceil\frac{23k}{3}\Bigr\rceil.
\]
**Exact identity** (all \(k\ge 1\); proved by \(k=3q+r\)):
\[
9k-\Bigl\lceil\frac{23k}{3}\Bigr\rceil=2k-\Bigl\lceil\frac{2k}{3}\Bigr\rceil=\Bigl\lfloor\frac{4k}{3}\Bigr\rfloor.
\]
HY sharpness at \(m_{\min}\) and failure at \(m_{\min}-1\) recomputed for \(k\le 40\); certificate rows match with **zero** drift.

| \(k\) | \(n\) | \(\lfloor 4k/3\rfloor\) | vs \(\deg\ge 3\) |
|---|---|---|---|
| \(1\) | \(11\) | \(1\) | kills (even vs pendant \(\ge 2\); also ambient HY \(m_{\min}>n-2\)) |
| \(2\) | \(20\) | \(2\) | kills (§4) |
| \(\ge 3\) | \(29,\ldots\) | \(\ge 4\) | **no** degree-budget kill |

So \(\lfloor 4k/3\rfloor<3\) iff \(k\in\{1,2\}\). For \(k\ge 3\) the upper bound is compatible with forced multi-pair covers — seek other kills; do not inflate OL-46/47.

| A5 | **`ESTABLISHED`** |
|---|---|
| A6 (general residue-2 deg-1 ban via this budget) | **`INCOMPLETE`** |
| A7 (OL-46/47) | **`PRESERVED`** |

---

## 6) What was *not* found

1. No gap in HY inheritance, edge partition, or \(\deg=1+r\).
2. No salvage of \(r=1\) via intersection-only stabbing.
3. No dependence on multi-pair Lemmas A/B (A8: claimed silent reuse **`REFUTED`**).
4. No certificate arithmetic errors for \(k\le 40\).
5. No warrant to promote full \(\delta\ge 2\) or multi-pair B.

---

## 7) Plain-language verdict

The lonely-point kill at size \(20\) is real: each flush size-\(18\) piece needs at least \(16\) conflicts, the whole graph has at most \(18\), so each partner fits in at most two triples; but a one-triple tax is illegal in a smallest counterexample, so each partner needs at least three. Two versus three dies. The same counting only bites for the two smallest awkward sizes; bigger ones still have room for multi-triple taxes, and that gap stays open.

---

## 8) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-n20-deg1-ban-audit.md` | this adversarial audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-leaf-partner-degree-audit.md` | attacked Ass5 writeup |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/leaf_partner_degree_table.json` | recomputed clean |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | short verdict append |
