---
cursor:
  subagentId: "bc-85915736-7c0c-57ac-bb63-ae3106f72a14"
---

# Phase XIV Ass4 — Larger common-vertex groups + residual matching

**Auditor:** worker `bc-85915736-7c0c-57ac-bb63-ae3106f72a14`  
**Task:** OL-73 (Ass4)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` (Ass1–2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` (Ass3)

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass4-residual-matching.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass4_residual_matching.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer / `Fraction` arithmetic only.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| RM.1 | Pack size-3/4 groups ⇒ \(\alpha\ge(n+p+t+2u-d_{\mathrm{res}})/2\) | **`ESTABLISHED`** |
| RM.2 | \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\) after dropping isolates | **`ESTABLISHED`** |
| RM.3 | Blind \(d_{\mathrm{res}}\le\lfloor p/2\rfloor\) on \(G_{\mathrm{res}}\) | **`REFUTED`** (\(A_{\mathrm{base}}\): \(3>1\)) |
| RM.4 | Naive \(\lfloor(p+3t+4u)/2\rfloor\) valid but can be strictly weaker | **`ESTABLISHED`** |
| RM.5 | \(\max(t+2u-d_{\mathrm{res}})=Q_{\mathrm{opt}}-p=m-2\tau\) | **`ESTABLISHED`** |
| RM.6 | Empty packing ⇒ \(Q\ge\lceil p/2\rceil\) | **`ESTABLISHED`** |
| RM.7 | Nonempty packing can raise charge (seed \(O\)) | **`ESTABLISHED`** |
| RM.8 | Larger packing need not raise charge (\(A_{\mathrm{base}}\)) | **`ESTABLISHED`** |
| RM.9 | \(\lfloor p_{\mathrm{live}}/2\rfloor\) sharp on some packings | **`ESTABLISHED`** |
| RM.10 | Uniform \(Q\ge n/9\) / \(Q/n\ge 501/8500+\delta\) from Ass4 alone | **`INCOMPLETE`** |
| RM.11 | Extra AP forbids on residual Tutte sets beyond MidInj | **`INCOMPLETE`** |
| RM.12 | Finishes OL-46/47 / strict \(5/9\) | **not claimed** |

**Bottom line.** Packing edge-disjoint size-\(3/4\) common-vertex groups and matching the residual conflict graph is an exact dual reading of the Ass2 charge \(Q=p+t+2u-d\): the strongest packing recovers \(Q_{\mathrm{opt}}\) exactly. Residual deficiency **must** be bounded by the recalculated live-anchor surplus \(p_{\mathrm{live}}=n_{\mathrm{live}}-m_{\mathrm{res}}\), not by the original \(\lfloor p/2\rfloor\). Controlling \(d_{\mathrm{res}}\) dominates raw packing size. No new unconditional Sidon density.

---

## 0) Layman’s summary

First gather as many star-clumps of three or four AP-bolts as you can without reusing a bolt. Whatever bolts remain form a leftover “who-touches-whom” graph. Pair up as many leftovers as possible; the number left unpaired is the residual deficiency. The Sidon capacity formula from Ass2 still works with that leftover count in place of “singleton clumps.”

The trap: you must recount free hinges on the leftover host after dropping unused numbers (and, when full stars are packed, after centers die). Reusing the original “at most half the anchors” bound on the leftovers is false — \(A_{\mathrm{base}}\) already leaves three unpaired bolts after packing three triples, while the original host had only two anchors. Recounting hinges fixes the bound, and sometimes the recount is tight. Packing more clumps is not automatically better: each clump adds to the score, but can also create more leftovers. OL-46/47 stay open.

---

## 1) Setup

Let \(H=(V,E)\) be a realizable MidInj / weak-Sidon \(3\)-uniform linear AP-hypergraph, \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(p=n-m\), and \(G=L(H)\) the conflict intersection graph (Ass1). Assume \(\Delta(H)\le 4\) when counting part sizes in \(\{1,2,3,4\}\) (Ass2 band).

A **large-group packing** is a collection of edge-disjoint common-vertex sets \(S_1,\ldots,S_t\) of size \(3\) and \(T_1,\ldots,T_u\) of size \(4\) (distinct centers without loss for maximality: two substars of the same vertex merge). Write
\[
E_{\mathrm{pack}}=\Bigl(\bigcup_i S_i\Bigr)\cup\Bigl(\bigcup_j T_j\Bigr),
\qquad
E_{\mathrm{res}}=E\setminus E_{\mathrm{pack}},
\qquad
m_{\mathrm{res}}=\lvert E_{\mathrm{res}}\rvert=m-3t-4u.
\]
Let \(H_{\mathrm{res}}=(V,E_{\mathrm{res}})\) and \(G_{\mathrm{res}}=L(H_{\mathrm{res}})\). Define the **residual matching deficiency**
\[
d_{\mathrm{res}}:=\mathrm{def}(G_{\mathrm{res}})=m_{\mathrm{res}}-2\nu(G_{\mathrm{res}}).
\]

**Live residual anchors.** Let \(V_{\mathrm{live}}=\{v\in V:\deg_{H_{\mathrm{res}}}(v)\ge 1\}\), \(n_{\mathrm{live}}=\lvert V_{\mathrm{live}}\rvert\), \(n_{\mathrm{iso}}=n-n_{\mathrm{live}}\), and
\[
p_{\mathrm{live}}:=n_{\mathrm{live}}-m_{\mathrm{res}}.
\]
Identity:
\[
p_{\mathrm{live}}=p+3t+4u-n_{\mathrm{iso}}.
\]
(The naive surplus \(p_{\mathrm{naive}}:=n-m_{\mathrm{res}}=p+3t+4u\) counts isolates.)

**Center deletion (optional companion).** If \(C\) is the set of packing centers and one packs **full stars**, then every residual edge avoids \(C\), centers lie in the isolate set of \(H_{\mathrm{res}}\), and the live residual on \(V\setminus C\) agrees with \((V_{\mathrm{live}},E_{\mathrm{res}})\). If only partial stars are packed, centers may remain live; Ass3 must then be applied to the live residual **including** those centers, not by blindly deleting them while keeping the same \(G_{\mathrm{res}}\).

---

## 2) Residual grouping formula — RM.1

### Theorem RM1 — `ESTABLISHED`

For any large-group packing as above,
\[
\boxed{\alpha(H)\ge\frac{n+p+t+2u-d_{\mathrm{res}}}{2}.}
\]

*Proof.* By linearity, every edge of \(G_{\mathrm{res}}\) is a size-\(2\) common-vertex pair. A maximum matching of \(G_{\mathrm{res}}\) together with the \(d_{\mathrm{res}}\) unmatched residual edges yields a common-vertex grouping of \(E\) with parameters
\[
(t,u,b,d)=\bigl(t,\,u,\,\nu(G_{\mathrm{res}}),\,d_{\mathrm{res}}\bigr).
\]
Ass2 Theorem G2 applies. ∎

Define the **packing charge**
\[
\chi:=t+2u-d_{\mathrm{res}},
\qquad
Q:=p+\chi=p+t+2u-d_{\mathrm{res}}.
\]
Then \(\alpha\ge(n+Q)/2\). Same threshold dictionary as Ass2: \(5/9\Leftrightarrow Q\ge n/9\); beat \(9001/17000\Leftrightarrow Q/n\ge 501/8500\) (exact `Fraction` identities in cert).

---

## 3) Recalculated residual deficiency — RM.2–RM.4, RM.9

### Theorem RM2 (live Ass3) — `ESTABLISHED`

On the live residual host \(H_{\mathrm{live}}=(V_{\mathrm{live}},E_{\mathrm{res}})\) (realizable MidInj inherited),
\[
\boxed{d_{\mathrm{res}}\le\Bigl\lfloor\frac{p_{\mathrm{live}}}{2}\Bigr\rfloor.}
\]

*Proof.* Ass3 (MD.5) applied to \(H_{\mathrm{live}}\). Isolates of \(H_{\mathrm{res}}\) are absent from \(G_{\mathrm{res}}\) and are correctly excluded from the anchor count. Certificate: Tutte–Berge ledgers on named packings have \(0\) component-cap / odd-bound failures; \(d_{\mathrm{res}}=\mathrm{TB}(G_{\mathrm{res}})\). ∎

### Corollary RM4 (naive surplus) — `ESTABLISHED`

Since \(p_{\mathrm{naive}}=p_{\mathrm{live}}+n_{\mathrm{iso}}\ge p_{\mathrm{live}}\),
\[
d_{\mathrm{res}}\le\Bigl\lfloor\frac{p_{\mathrm{naive}}}{2}\Bigr\rfloor=\Bigl\lfloor\frac{p+3t+4u}{2}\Bigr\rfloor,
\]
but whenever \(n_{\mathrm{iso}}\ge 1\) the live bound can be strictly stronger. On \(A_{\mathrm{base}}\), \(23/34\) packings have \(\lfloor p_{\mathrm{naive}}/2\rfloor>\lfloor p_{\mathrm{live}}/2\rfloor\).

### Theorem RM3 (blind original \(p\)) — `REFUTED`

The claim \(d_{\mathrm{res}}\le\lfloor p/2\rfloor\) for arbitrary packings is **false**.

**Witness.** \(A_{\mathrm{base}}\) (\(n=14,m=12,p=2\)). Pack three edge-disjoint size-\(3\) groups at centers \(\{0,200,246\}\). Residual: \(m_{\mathrm{res}}=3\), \(\nu=0\), \(d_{\mathrm{res}}=3>\lfloor 2/2\rfloor=1\). Live recount: \(p_{\mathrm{live}}=6\), \(\lfloor p_{\mathrm{live}}/2\rfloor=3\), bound holds and is **sharp**. Ledger clean.

### Sharpness RM.9 — `ESTABLISHED`

On \(A_{\mathrm{base}}\), \(10\) enumerated packings attain \(d_{\mathrm{res}}=\lfloor p_{\mathrm{live}}/2\rfloor\) (including the triple size-\(3\) witness and the full deg-\(4\) star: \(d_{\mathrm{res}}=2=\lfloor 5/2\rfloor\)).

---

## 4) Strongest charge estimate — RM.5–RM.8

### Theorem RM5 (optimal recovery) — `ESTABLISHED`

\[
\max_{\mathrm{packings}}\bigl(t+2u-d_{\mathrm{res}}\bigr)=Q_{\mathrm{opt}}-p=m-2\tau,
\]
equivalently \(\max Q=Q_{\mathrm{opt}}=p+m-2\tau\).

*Proof.* (\(\le\)) Every packing produces some common-vertex grouping of size \(k=t+u+\nu(G_{\mathrm{res}})+d_{\mathrm{res}}\ge\tau\), hence \(Q=p+m-2k\le p+m-2\tau=Q_{\mathrm{opt}}\).  

(\(\ge\)) Take an optimal \(\Delta\le 4\) grouping. Use its size-\(3/4\) parts as a packing. The residual edges are partitioned into \(b\) pairs and \(d\) singletons. Those pairs form a matching in \(G_{\mathrm{res}}\), so \(d_{\mathrm{res}}\le d\). The packing charge is then at least \(t+2u-d=Q_{\mathrm{opt}}-p\). Combined with \(\le\), equality throughout: the residual pairs form a **maximum** matching and \(d_{\mathrm{res}}=d\). ∎

Certificate: named seeds and \(112\) random \((4,5)\) samples with edges all recover \(Q_{\mathrm{opt}}\) by maximizing charge over packings.

### Corollary RM6 (empty baseline) — `ESTABLISHED`

Empty packing (\(t=u=0\)): \(d_{\mathrm{res}}=\mathrm{def}(G)\le\lfloor p/2\rfloor\), so
\[
Q\ge p-\Bigl\lfloor\frac{p}{2}\Bigr\rfloor=\Bigl\lceil\frac{p}{2}\Bigr\rceil,
\qquad
\alpha\ge\frac{n+\lceil p/2\rceil}{2}.
\]
For \(p=2\) this is only \(\alpha\ge(n+1)/2\) — weak.

### Pointwise live lower bound

For any single packing,
\[
\chi=t+2u-d_{\mathrm{res}}\ge t+2u-\Bigl\lfloor\frac{p_{\mathrm{live}}}{2}\Bigr\rfloor
=t+2u-\Bigl\lfloor\frac{p+3t+4u-n_{\mathrm{iso}}}{2}\Bigr\rfloor.
\]
**Moral:** increasing \((t,u)\) raises the positive terms but also feeds \(p_{\mathrm{live}}\) unless isolates compensate. **Prioritize residual deficiency control over mere packing size.**

### RM.7 / RM.8 — packing vs deficiency — `ESTABLISHED`

| Host | Empty \(\chi\) | Best \(\chi\) | Note |
|---|---:|---:|---|
| \(O\) | \(-1\) | \(+1\) (\(t=1,d_{\mathrm{res}}=0\)) | Packing helps |
| \(A_{\mathrm{base}}\) | \(0\) | \(0\) (all \(34\) packings) | Packing does not help; deficiency cancels |
| Pasch / SMALL | \(0\) | \(0\) | No size-\(3/4\) groups (\(\Delta\le 2\)) |

---

## 5) Deg-3/4 packing, odd components, arithmetic forbids

**Deg-3/4 availability.** Under \(\Delta\le 4\), size-\(3/4\) groups exist only at vertices of degree \(\ge 3\). Packing number \(\le n_{\ge 3}\) and \(\le\lfloor m/3\rfloor\). On named seeds: \(A_{\mathrm{base}}\) has \(n_{\ge 3}=7\), \(n_{\ge 4}=1\); \(O\) has \(6\) and \(1\); Pasch/SMALL have \(0\). Existence of high-degree vertices does **not** by itself force \(\chi>0\) (\(A_{\mathrm{base}}\)).

**Odd components / Tutte–Berge.** Residual deficiency is exactly the Tutte–Berge max \(\mathrm{odd}(G_{\mathrm{res}}-U)-\lvert U\rvert\). Ass3’s MidInj hinge budget on the live residual is the controlling obstruction class already used; certificate ledgers match \(d_{\mathrm{res}}=\mathrm{TB}\). No finer structural classification of residual Tutte sets was needed for RM.1–RM.9.

**Arithmetic forbids beyond MidInj.** **`INCOMPLETE`** (RM.11). No AP-specific ban on residual odd-component configurations stronger than the MidInj \(n_i-m_i\ge 2\) budget was established. Such forbids remain a possible route to uniform \(Q\)-density but are not claimed here.

---

## 6) What Ass4 does *not* do

1. Does **not** prove \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\) for every relevant host (**`INCOMPLETE`** / **`NOT CLAIMED`**).
2. Does **not** finish OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\).
3. Does **not** authorize reusing \(\lfloor p/2\rfloor\) on \(G_{\mathrm{res}}\).
4. Does **not** claim that maximizing \(t+u\) maximizes \(Q\) (false on the deficiency-cancellation examples).
5. Outside realizable MidInj, residual Ass3 fails for the same reason as Ass3 (Fano).

---

## 7) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **`INCOMPLETE`** preserved |
| Ass4 residual matching package | **`ESTABLISHED`** (independent; no OL-46 input) |

---

## 8) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass4-residual-matching.json` | named + blind witness + sample cert |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass4_residual_matching.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md` | user-facing Ass4 append |
