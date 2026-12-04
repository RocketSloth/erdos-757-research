---
cursor:
  subagentId: "bc-6c5eb716-5890-515d-9bf2-ff1fb82a93f6"
---

# Phase XV Ass5 — Two-anchor matching resilience (MR1–MR3)

**Auditor:** worker `bc-6c5eb716-5890-515d-9bf2-ff1fb82a93f6`  
**Task:** OL-78 (Ass5)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer arithmetic only.

**Exact statements:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-mr-statements.md`

**Priors (store only):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` (Ass3 MD)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md` (Ass4 RM / \(p_{\mathrm{live}}\))

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass5-matching-resilience.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass5_matching_resilience.py`

**Preserved:** OL-46/47 — full deg-1 ban / multi-pair gaps remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `FLAGGED_FOR_ASS7`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| MR1 | \(p=2\), \(m\) odd ⇒ \(G-v\) has a perfect matching ∀ conflict \(v\) | **`ESTABLISHED`** |
| MR2 | \(p=2\), \(m\) even ⇒ \(G-\{u,v\}\) has a PM unless \(G_{\mathrm{res}}\) is exactly two odd components | **`ESTABLISHED`** |
| MR3 | Deg-2-labeled \(G\)-edge ⇒ residual \(p_{\mathrm{live}}\le 3\); lies in some PM of \(G\) (\(m\) even) | **`ESTABLISHED`** |
| MR.FC | \(p=2\), \(m\) odd ⇒ \(G\) factor-critical | **`ESTABLISHED`** |
| MR.TB | Sole TB witness for two-deletion def\(=2\) is \(U=\emptyset\) with two odd comps | **`ESTABLISHED`** |
| MR.2♯ | Barrier attained on some linear MidInj / \((4,5)\) host | **`INCOMPLETE`** (not required) |
| Ass7 glance | Ass4 \(A_{\mathrm{base}}\) \(d_{\mathrm{res}}=3\), \(p_{\mathrm{live}}=6\) vs \(p=2\) | **`FLAGGED`** (Ass7 already resolved \(t=3\)) |
| OL-46/47 | Full \(\delta\ge 2\) / multi-pair | **`INCOMPLETE`** preserved |

**Bottom line.** Kickoff MR1–MR3 are **true** for realizable MidInj two-anchor hosts (MR3 under linearity / unique intersection labels, automatic for \((4,5)\)). Proofs are the Ass3 live-surplus parity arguments exactly as proposed; no counterexample on \(A_{\mathrm{base}}\), \(O\), Pasch. Factor-critical when \(m\) odd; when \(m\) even the only Tutte–Berge obstruction after deleting two conflicts is the empty barrier with two odd components. Deg-2-labeled conflict edges are matching-extendable. Does **not** touch OL-46/47.

---

## 0) Layman’s summary

With only two free hinges, the who-touches-whom graph of AP-bolts is almost perfectly pairable. If there are an odd number of bolts, removing any one bolt leaves a perfect pairing of the rest (the graph is “factor-critical”). If there are an even number, removing any two bolts still leaves a perfect pairing — unless the leftovers split into exactly two odd clumps, which is the only Tutte barrier the hinge budget allows. And if two bolts meet at a number that only those two bolts use, that meeting-edge always sits inside some perfect pairing of the whole graph.

---

## 1) Setup

Let \(H=(V,E)\) be a realizable MidInj AP-hypergraph with \(p=n-m=2\), and \(G=L(H)\) the conflict intersection graph. Write \(\mathrm{def}(G)=m-2\nu(G)\). By Ass3, \(\mathrm{def}(G)\le\lfloor p/2\rfloor=1\), so \(G\) has a perfect matching when \(m\) is even and deficiency \(1\) when \(m\) is odd (MD.6). By MD.7, \(G\) is connected when \(m\ge 1\).

After deleting a set \(S\) of conflicts (vertices of \(G\)), let \(E_{\mathrm{res}}=E\setminus S\), \(m_{\mathrm{res}}=\lvert E_{\mathrm{res}}\rvert\), \(V_{\mathrm{live}}=\{v:\deg_{H_{\mathrm{res}}}(v)\ge 1\}\), and
\[
p_{\mathrm{live}}=n_{\mathrm{live}}-m_{\mathrm{res}}=p+\lvert S\rvert-n_{\mathrm{iso}}.
\]
Ass4/Ass3 on the live residual: \(\mathrm{def}(G_{\mathrm{res}})\le\lfloor p_{\mathrm{live}}/2\rfloor\). For every Tutte set \(U\subseteq V(G_{\mathrm{res}})\),
\[
\mathrm{odd}(G_{\mathrm{res}}-U)-\lvert U\rvert\le\Bigl\lfloor\frac{p_{\mathrm{live}}-\lvert U\rvert}{2}\Bigr\rfloor.
\]

MR3 uses unique intersection labels (linearity); every \((4,5)\)-set is linear.

---

## 2) MR1 — single deletion when \(m\) odd — `ESTABLISHED`

**Claim.** If \(m\) is odd, then for every conflict \(v\), \(G-v\) has a perfect matching.

**Proof (kickoff, verified).** Delete one hyperedge. Then
\[
p_{\mathrm{live}}=3-n_{\mathrm{iso}}\le 3,
\]
so \(\mathrm{def}(G-v)\le\lfloor p_{\mathrm{live}}/2\rfloor\le 1\). Also \(m_{\mathrm{res}}=m-1\) is even, hence \(\mathrm{def}\) is even, so \(\mathrm{def}=0\). ∎

**Factor-critical.** Combined with MD.7 (\(G\) connected), \(G\) is factor-critical of odd order. **`ESTABLISHED`** (MR.FC).

**Finite.** Seed \(O\) (\(m=9\)): all \(9\) single deletions leave a PM; cert `factor_critical=true`.

---

## 3) MR2 — two-deletion barrier when \(m\) even — `ESTABLISHED`

**Claim.** If \(m\) is even, deleting any two conflicts leaves a graph with a perfect matching **unless** the residual conflict graph consists of exactly two odd-order connected components.

**Proof (kickoff, verified).**
\[
p_{\mathrm{live}}=4-n_{\mathrm{iso}}\le 4\implies\mathrm{def}(G_{\mathrm{res}})\le 2.
\]
Order \(m_{\mathrm{res}}=m-2\) even ⇒ \(\mathrm{def}\in\{0,2\}\).

If \(\mathrm{def}=0\): perfect matching.

If \(\mathrm{def}=2\): take a Tutte–Berge witness \(U\). Then
\[
2=\mathrm{odd}(G_{\mathrm{res}}-U)-\lvert U\rvert\le\Bigl\lfloor\frac{p_{\mathrm{live}}-\lvert U\rvert}{2}\Bigr\rfloor,
\]
so \(p_{\mathrm{live}}-\lvert U\rvert\ge 4\). With \(p_{\mathrm{live}}\le 4\) this forces \(p_{\mathrm{live}}=4\) and \(U=\emptyset\). Hence \(\mathrm{odd}(G_{\mathrm{res}})=2\). The budget \(2c(G_{\mathrm{res}})\le p_{\mathrm{live}}=4\) gives \(c\le 2\), so \(c=2\) and both components are odd — no further edge-containing component. ∎

**Converse.** Two odd components ⇒ \(\mathrm{odd}(G_{\mathrm{res}})=2\) ⇒ \(\mathrm{def}\ge 2\) ⇒ \(\mathrm{def}=2\) (no PM). So the “unless” is an exact characterization.

**Finite.** \(A_{\mathrm{base}}\) (\(m=12\)): all \(66\) two-deletions leave a PM (0 barriers). Pasch (\(m=4\)): all \(6\) leave a PM. No linear MidInj / \((4,5)\) barrier example found on named seeds — attainability marked **`INCOMPLETE`** (MR.2♯), not needed for the implication.

**Non-linear shape note.** Weak Sidon \(\{39,41,43,47,53,65\}\) (\(p=2\), \(m=4\), **not** linear / **not** \((4,5)\)) attains \(G_{\mathrm{res}}=2K_1\), \(\mathrm{def}=2\), \(p_{\mathrm{live}}=4\). Recorded in cert as shape-only; outside theorem scope.

---

## 4) MR3 — deg-2-labeled extendability — `ESTABLISHED`

**Claim.** If two deleted conflicts share an original vertex of degree exactly two, then \(p_{\mathrm{live}}\le 3\) (that vertex becomes isolated). When \(m\) is even the residual has a perfect matching. Consequently every conflict-graph adjacency labeled by an original deg-2 vertex belongs to some perfect matching of \(G\) (for \(m\) even).

**Proof (kickoff, verified).** Let \(e\sim f\) in \(G\) with label \(v\), \(\deg_H(v)=2\). Then \(\{e,f\}\) are exactly the edges through \(v\). After deleting both, \(v\) is isolated in \(H_{\mathrm{res}}\), so \(n_{\mathrm{iso}}\ge 1\) and \(p_{\mathrm{live}}=4-n_{\mathrm{iso}}\le 3\). Thus \(\mathrm{def}\le\lfloor 3/2\rfloor=1\); with \(m_{\mathrm{res}}\) even, \(\mathrm{def}=0\).

If \(M\) is a PM of \(G-\{e,f\}\), then \(M\cup\{\{e,f\}\}\) is a PM of \(G\) containing the labeled adjacency. ∎

**Scope.** The consequently clause requires \(m\) even (when \(m\) odd, \(G\) itself has no PM by MD.6). Linearity ensures the intersection label is unique.

**Finite.** \(A_{\mathrm{base}}\): \(7\) deg-2 labels, all residual PMs with \(p_{\mathrm{live}}\le 3\). Pasch: deg-2 labels checked. \(O\) (\(m\) odd): isolation / \(p_{\mathrm{live}}\le 3\) checked; PM-membership N/A.

---

## 5) Matching-theory dictionary

| Classical notion | Realized by |
|---|---|
| Factor-critical | MR1 + MD.7 when \(p=2\), \(m\) odd |
| Tutte barrier (\(U=\emptyset\), two odd comps) | Sole obstruction in MR2 when def\(=2\) |
| Matching-extendable / allowed edge | MR3 deg-2-labeled adjacencies (\(m\) even) |
| Near-perfect matching | MD.6 when \(m\) odd (\(\mathrm{def}=1\)) |

No claim of literature novelty beyond packaging Ass3 live bounds for \(p=2\).

---

## 6) Ass7 glance (A_base \(d_{\mathrm{res}}=3\), \(p_{\mathrm{live}}=6\) vs \(p=2\))

Ass4 cert records blind refute witness: \(A_{\mathrm{base}}\) packing with \(t=3\) centers \(\{0,200,246\}\), \(d_{\mathrm{res}}=3\), \(p_{\mathrm{live}}=6\), \(\lfloor p/2\rfloor=1\). **Flag for Ass7:** do not reuse original \(p\) on residuals.

**Update:** Ass7 has already landed in this Phase XV session (`internal/phase15-abase-residual-correction.md`): the apparent paradox is **more deletions** (\(t=3\)), not a wrong \(p_{\mathrm{live}}\); Ass3/Ass4 theorems preserved. Ass5 does not reopen Ass7.

---

## 7) What Ass5 does *not* do

1. Does **not** prove barrier attainability on linear / \((4,5)\) hosts (**`INCOMPLETE`**).
2. Does **not** finish OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\).
3. Does **not** claim 1-extendability of *all* \(G\)-edges (only deg-2-labeled ones via MR3).
4. Outside realizable MidInj, Ass3 live bounds fail (Fano; same as Ass3 MD.9).

---

## 8) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **`INCOMPLETE`** preserved |
| MR1–MR3 package | **`ESTABLISHED`** (independent; no OL-46 input) |

---

## 9) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-matching-resilience-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-mr-statements.md` | exact kickoff statements |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass5-matching-resilience.json` | named + Ass7 flag + nonlinear shape |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass5_matching_resilience.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md` | user-facing Ass5 append |
