---
cursor:
  subagentId: "bc-ece7b740-2cc8-5d61-8200-3435a76d3ed0"
---

# Phase XV Ass6 — Full-star packing / \(p_{\mathrm{live}}=p+2t+3u-z\)

**Auditor:** worker `bc-ece7b740-2cc8-5d61-8200-3435a76d3ed0`  
**Task:** OL-81 (Ass6)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer / `Fraction` arithmetic only.

**Priors (store only):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md` (Ass4 RM)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-matching-resilience-audit.md` (Ass5 MR)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-abase-residual-correction.md` (Ass7)

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass6-full-star-packing.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass6_full_star_packing.py`

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| FS.1 | Full deg-3/4 stars isolate their centers in \(H_{\mathrm{res}}\) | **`ESTABLISHED`** |
| FS.2 | \(p_{\mathrm{live}}=p+2t+3u-z\) with \(z=n_{\mathrm{iso}}-(t+u)\) | **`ESTABLISHED`** |
| FS.3 | \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\Rightarrow Q\ge\lceil(p+u+z)/2\rceil\) | **`ESTABLISHED`** |
| FS.4 | Maximizing \(z\) shrinks \(p_{\mathrm{live}}\) and raises the guaranteed floor | **`ESTABLISHED`** |
| FS.5 | \(p=2\), one full deg-4 star \(\Rightarrow Q\ge\lceil(3+z)/2\rceil\ge 2\) | **`ESTABLISHED`** |
| FS.6 | MidInj Tutte configs at \(p_{\mathrm{live}}\le 5\) classified | **`ESTABLISHED`** |
| FS.7 | AP forbids MidInj \(U=1\), odd\(=3\) at \(p_{\mathrm{live}}=5\) beyond MidInj | **`INCOMPLETE`** |
| FS.8 | Multi-star extensions obey the same identities | **`ESTABLISHED`** |
| FS.9 | Quantitative grouping credit from a realized \((u,z)\) packing | **`ESTABLISHED`** (conditional) |
| FS.10 | Universal \(Q\ge n/9\) from Ass6 alone | **`INCOMPLETE`** / **`NOT CLAIMED`** |
| OL-46/47 | Full \(\delta\ge 2\) / multi-pair | **`INCOMPLETE`** preserved |

**Bottom line.** Restricting Ass4 packings to **full** deg-3/4 stars forces centers into the isolate set, so the live surplus collapses to \(p_{\mathrm{live}}=p+2t+3u-z\). Combined with Ass3 on the live residual, the packing charge yields the exact rational lower bound \(Q\ge\lceil(p+u+z)/2\rceil\). Maximizing extra isolates \(z\) is the right lever. For \(p=2\), a single full deg-4 star already guarantees \(Q\ge 2\); MidInj classifies residual Tutte barriers through \(p_{\mathrm{live}}\le 5\). No universal Sidon-density constant follows from conditional existence of large-\(z\) packings.

---

## 0) Layman’s summary

Scoop out entire star-clumps of three or four AP-bolts that all share one number (and that number has no other bolts). Those shared numbers go dark. Count how many *extra* numbers also go dark beyond the scooped centers — call that \(z\). The leftover “who-touches-whom” graph then has a free-hinge budget of \(p+2t+3u-z\), and the Sidon capacity credit is at least half of \(p+u+z\), rounded up. Making more leftover numbers go dark tightens the budget and raises the guaranteed credit. With only two free hinges to start, scooping one full four-bolt star already guarantees credit \(2\). You still cannot get a universal density constant just by hoping such scoops exist on every host.

---

## 1) Setup

Let \(H=(V,E)\) be a realizable MidInj / weak-Sidon \(3\)-uniform linear AP-hypergraph, \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(p=n-m\), \(G=L(H)\). Work in the Ass2 \(\Delta\le 4\) band so every common-vertex group has size in \(\{1,2,3,4\}\).

A **full-star packing** is a collection of edge-disjoint stars
\[
\mathrm{st}(c_1),\ldots,\mathrm{st}(c_t),\qquad
\mathrm{st}(d_1),\ldots,\mathrm{st}(d_u)
\]
where \(\deg(c_i)=3\) and \(\deg(d_j)=4\), and each star is taken in full (not a proper substars). Write \(t,u\) for the counts, \(E_{\mathrm{pack}}\) for the packed edges, \(E_{\mathrm{res}}=E\setminus E_{\mathrm{pack}}\), \(m_{\mathrm{res}}=\lvert E_{\mathrm{res}}\rvert\), \(G_{\mathrm{res}}=L(H_{\mathrm{res}})\), and
\[
d_{\mathrm{res}}:=\mathrm{def}(G_{\mathrm{res}})=m_{\mathrm{res}}-2\nu(G_{\mathrm{res}}).
\]
As in Ass4, the packing charge and Sidon credit are
\[
\chi:=t+2u-d_{\mathrm{res}},\qquad Q:=p+\chi=p+t+2u-d_{\mathrm{res}},
\]
so \(\alpha\ge(n+Q)/2\) (Ass4 RM.1 / Ass2 G2).

**Live residual.** \(V_{\mathrm{live}}=\{v:\deg_{H_{\mathrm{res}}}(v)\ge 1\}\), \(n_{\mathrm{live}}=\lvert V_{\mathrm{live}}\rvert\), \(n_{\mathrm{iso}}=n-n_{\mathrm{live}}\),
\[
p_{\mathrm{live}}:=n_{\mathrm{live}}-m_{\mathrm{res}}.
\]
Ass4 identity (any size-3/4 packing): \(p_{\mathrm{live}}=p+3t+4u-n_{\mathrm{iso}}\). Ass3 on the live residual: \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\) (RM.2).

---

## 2) Centers isolate — FS.1 — `ESTABLISHED`

Every edge through a packed center \(c\) belongs to \(\mathrm{st}(c)\subseteq E_{\mathrm{pack}}\). Hence \(\deg_{H_{\mathrm{res}}}(c)=0\): centers lie in the isolate set of \(H_{\mathrm{res}}\).  

**Contrast with Ass4.** Partial size-3/4 groups need not isolate their centers (`centers_still_live` in Ass4 enumerations). Full-star restriction is what legitimizes deleting centers from the live host while keeping the same \(G_{\mathrm{res}}\).

**Finite.** All \(15\) full-star packings on \(A_{\mathrm{base}}\) and \(9\) on \(O\): `centers_isolated=true`. Pasch/SMALL: no deg-3/4 vertices (empty packing only).

---

## 3) Live-surplus identity — FS.2 — `ESTABLISHED`

Define the **extra-isolate count**
\[
z:=n_{\mathrm{iso}}-(t+u).
\]
Since the \(t+u\) centers are isolated (FS.1), \(z\ge 0\), and \(z\) counts residual isolates among non-centers (leaf vertices that appear only in packed edges, plus any prior isolates).

**Theorem FS2.**
\[
\boxed{p_{\mathrm{live}}=p+2t+3u-z.}
\]

*Proof.* Ass4: \(p_{\mathrm{live}}=p+3t+4u-n_{\mathrm{iso}}\). Substitute \(n_{\mathrm{iso}}=t+u+z\):
\[
p_{\mathrm{live}}=p+3t+4u-(t+u+z)=p+2t+3u-z.
\]
∎

**Finite.** Named hosts: every packing satisfies `p_live == p+2t+3u-z == p+3t+4u-n_iso`.

---

## 4) Charge lower bound — FS.3 — `ESTABLISHED`

**Theorem FS3.** For any full-star packing,
\[
\boxed{Q=p+t+2u-d_{\mathrm{res}}\ge\Bigl\lceil\frac{p+u+z}{2}\Bigr\rceil,}
\]
whenever \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\) (Ass3/RM.2, always on realizable MidInj).

*Proof.* Exact integer identity: for all integers \(x,y\),
\[
x-\Bigl\lfloor\frac{y}{2}\Bigr\rfloor=\Bigl\lceil\frac{2x-y}{2}\Bigr\rceil.
\]
Take \(x=p+t+2u\) and \(y=p_{\mathrm{live}}=p+2t+3u-z\). Then
\[
2x-y=p+u+z,
\]
so
\[
p+t+2u-\Bigl\lfloor\frac{p_{\mathrm{live}}}{2}\Bigr\rfloor=\Bigl\lceil\frac{p+u+z}{2}\Bigr\rceil.
\]
Since \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\), the claim follows. Moreover, if \(d_{\mathrm{res}}=\lfloor p_{\mathrm{live}}/2\rfloor\) (sharp), then \(Q=\lceil(p+u+z)/2\rceil\) exactly. ∎

**Threshold dictionary (exact `Fraction`).** Same as Ass2/Ass4: \(5/9\Leftrightarrow Q\ge n/9\); beat \(9001/17000\Leftrightarrow Q/n\ge 501/8500\).

---

## 5) Maximize \(z\) / residual connectivity — FS.4 — `ESTABLISHED`

Rewrite \(p_{\mathrm{live}}=p+2t+3u-z\). Raising \(z\) **decreases** the residual hinge budget and **increases** the guaranteed floor \(\lceil(p+u+z)/2\rceil\). Raising \(u\) helps the floor directly; raising \(t\) alone does not appear in the floor (it cancels in \(2x-y\)).

**Moral (parallel to Ass4):** prioritize residual deficiency control and extra isolates over raw packing size. A packing with large \((t,u)\) but \(z=0\) can inflate \(p_{\mathrm{live}}\) and leave \(\lceil(p+u)/2\rceil\) no better than needed.

**Finite max-\(z\) on named hosts.**

| Host | \(\max z\) | Witness | \(p_{\mathrm{live}}\) | \(Q\) | \(Q_{\mathrm{lb}}\) |
|---|---:|---|---:|---:|---:|
| \(A_{\mathrm{base}}\) | \(1\) | \(t=2\), centers \(\{200,246\}\) or \(\{249,400\}\) | \(5\) | \(2\) | \(2\) |
| \(O\) | \(3\) | \(t=1,u=1\), centers \(\{49,121\}\) | \(4\) | \(3\) | \(3\) |
| Pasch / SMALL | \(0\) | empty only | \(p\) | \(\lceil p/2\rceil\) baseline | — |

On \(O\), empty packing has \(Q=1\); the max-\(z\) packing reaches \(Q=3=Q_{\mathrm{opt}}\). On \(A_{\mathrm{base}}\), every packing (including empty) has \(Q=2=Q_{\mathrm{opt}}\) — packing does not raise charge, but the full-star floor catches up to optimum when \(z\ge 1\) or \(u\ge 1\).

---

## 6) The \(p=2\) case — FS.5 — `ESTABLISHED`

Here empty packing gives only \(Q\ge\lceil p/2\rceil=1\) (Ass4 RM.6). Full-star floors:

| Packing | Floor |
|---|---|
| empty | \(\lceil p/2\rceil=1\) |
| one deg-3 (\(t=1\)) | \(\lceil(2+z)/2\rceil=1+\lfloor z/2\rfloor\) (improves iff \(z\ge 1\)) |
| one deg-4 (\(u=1\)) | \(\lceil(3+z)/2\rceil\ge 2\) |
| general | \(\lceil(2+u+z)/2\rceil\) |

**Corollary FS5.** Any host admitting a full deg-4 star satisfies \(Q\ge 2\) under \(p=2\).

**Witness.** \(A_{\mathrm{base}}\) center \(0\) (\(\deg=4\)): \(u=1\), \(z=0\), \(p_{\mathrm{live}}=5\), \(d_{\mathrm{res}}=2=\lfloor 5/2\rfloor\), \(Q=2=Q_{\mathrm{lb}}\) (sharp). Same packing is Ass7’s alternate blind \(\lfloor p/2\rfloor\) refute.

---

## 7) Tutte witnesses at \(p_{\mathrm{live}}\le 5\) — FS.6 — `ESTABLISHED`

Ass3 MidInj budget: for every Tutte set \(U\subseteq V(G_{\mathrm{res}})\),
\[
2c(G_{\mathrm{res}}-U)\le p_{\mathrm{live}}+\lvert U\rvert,\qquad
\mathrm{odd}-\lvert U\rvert\le\Bigl\lfloor\frac{p_{\mathrm{live}}-\lvert U\rvert}{2}\Bigr\rfloor\le\Bigl\lfloor\frac{p_{\mathrm{live}}}{2}\Bigr\rfloor.
\]
Attaining configurations for \(\mathrm{def}=\lfloor p_{\mathrm{live}}/2\rfloor\):

| \(p_{\mathrm{live}}\) | \(\lfloor p_{\mathrm{live}}/2\rfloor\) | MidInj-attaining \((U,c,\mathrm{odd})\) |
|---:|---:|---|
| \(2\) | \(1\) | \((0,1,1)\) |
| \(3\) | \(1\) | \((0,1,1)\), \((1,2,2)\) |
| \(4\) | \(2\) | **only** \((0,2,2)\) |
| \(5\) | \(2\) | \((0,2,2)\), **also** \((1,3,3)\) |

**\(p_{\mathrm{live}}=4\), def\(=2\):** sole barrier is \(U=\emptyset\) with exactly two odd components — the Ass5 MR2 shape (extended from two-deletion residuals to full-star residuals).

**\(p_{\mathrm{live}}=5\), def\(=2\):** MidInj also allows \(U\) of size \(1\) creating three odd components (surplus-tight: each component \(n_i-m_i=2\)).

**Finite attained witnesses (named).**

| Host / packing | \(p_{\mathrm{live}}\) | \(d_{\mathrm{res}}\) | Attained TB |
|---|---:|---:|---|
| \(A_{\mathrm{base}}\) full deg-4 | \(5\) | \(2\) | \(U=\emptyset\), sizes \((1,7)\) |
| \(A_{\mathrm{base}}\) \(t=2\), \(z=1\) | \(5\) | \(2\) | \(U=\emptyset\), sizes \((1,5)\) |
| \(O\) \(u=1\), \(z=2\) | \(3\) | \(1\) | \(U=\emptyset\), size \((5)\) |
| \(O\) \(t=1,u=1\), \(z=3\) | \(4\) | \(2\) | \(U=\emptyset\), sizes \((1,1)\) |

No named packing attained the MidInj-legal \(U=1\), odd\(=3\) config at \(p_{\mathrm{live}}=5\).

---

## 8) Arithmetic exclusions beyond MidInj — FS.7 — `INCOMPLETE`

**Question.** Does AP / weak-Sidon geometry forbid the MidInj-legal triple-odd barrier \((U=1,c=\mathrm{odd}=3)\) at \(p_{\mathrm{live}}=5\)?

**Verdict:** **`INCOMPLETE`**. Not observed on named full-star residuals; no general AP exclusion proved (same open class as Ass4 RM.11). MidInj classification (FS.6) is complete; extra AP forbids would only strengthen residual control.

**What *is* excluded by MidInj alone (already used):**
- \(p_{\mathrm{live}}=4\), def\(=2\): every nonempty \(U\) (max MidInj cand \(\mathrm{odd}-\lvert U\rvert\le 1\)).
- \(p_{\mathrm{live}}\le 3\): def\(\le 1\) (no def\(=2\) barrier at all).
- \(p_{\mathrm{live}}=5\), def\(=2\), \(\lvert U\rvert\ge 2\): impossible.

---

## 9) Multi-star extensions — FS.8 — `ESTABLISHED`

Edge-disjointness of full stars implies distinct centers automatically when stars share an edge; the search enumerates distinct-center packings. Theorems FS1–FS3 are stated for arbitrary \((t,u)\) and need no single-star restriction.

**Finite multi-star.**
- \(A_{\mathrm{base}}\): \(t=2\) with \(z=1\) (two packings) — \(Q=2\) sharp; also \(t=1,u=1\) with \(z=0\) — \(Q=2\) sharp at \(p_{\mathrm{live}}=7\), \(d_{\mathrm{res}}=3\).
- \(O\): \(t=1,u=1\) with \(z=3\) — \(Q=3=Q_{\mathrm{opt}}\); \(t=2\) with \(z=1\) — \(Q=3\), \(p_{\mathrm{live}}=5\), \(d_{\mathrm{res}}=1\) (not sharp).

Both named \(p=2\) hosts recover \(Q_{\mathrm{opt}}\) by some full-star packing (including empty on \(A_{\mathrm{base}}\)).

---

## 10) Quantitative grouping guarantees — FS.9 / FS.10

### FS.9 — conditional credit — `ESTABLISHED`

**Whenever** a realizable MidInj host admits a full-star packing with parameters \((t,u,z)\),
\[
Q\ge\Bigl\lceil\frac{p+u+z}{2}\Bigr\rceil
\qquad\Rightarrow\qquad
\alpha\ge\frac{n+\lceil(p+u+z)/2\rceil}{2}.
\]
Special cases worth recording:
- \(p=2\), \(u\ge 1\): \(Q\ge 2\).
- \(p=2\), \(u+z\ge 2\): \(Q\ge 2\).
- \(p=2\), \(u+z\ge 4\): \(Q\ge 3\) (attained on \(O\) with \(u+z=1+3=4\)).

These are **conditional on existence** of the packing, not universal over all hosts.

### FS.10 — no universal constant — `INCOMPLETE` / `NOT CLAIMED`

Ass6 does **not** prove \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\) for every relevant host. Pasch has no deg-3/4 star; empty packing on a general \(p=2\) host only gives \(Q\ge 1\). Claiming a universal density constant from conditional packing is explicitly refused.

---

## 11) What Ass6 does *not* do

1. Does **not** prove universal \(Q\ge n/9\) (**`INCOMPLETE`** / **`NOT CLAIMED`**).
2. Does **not** finish OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\).
3. Does **not** claim AP forbids every MidInj-legal residual Tutte shape (FS.7 open).
4. Does **not** reopen Ass3/Ass4/Ass5/Ass7 theorems; uses them as input.
5. Outside realizable MidInj, Ass3 live bounds fail (Fano; same as Ass3 MD.9).
6. Partial (non-full) size-3/4 packings stay under Ass4’s \(p+3t+4u-n_{\mathrm{iso}}\) — do not use \(p+2t+3u-z\) unless centers isolate.

---

## 12) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **`INCOMPLETE`** preserved |
| Full-star packing package FS.1–FS.9 | **`ESTABLISHED`** (independent; no OL-46 input) |

---

## 13) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-full-star-packing-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass6-full-star-packing.json` | named + MidInj barrier table + claims |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass6_full_star_packing.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md` | user-facing Ass6 append |
