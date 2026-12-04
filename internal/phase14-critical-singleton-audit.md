---
cursor:
  subagentId: "bc-0e2f6240-65ce-5f7c-8f03-dc3438e99d7a"
---

# Phase XIV Ass5 — Criticality ↔ singleton in an optimal grouping

**Auditor:** worker `bc-0e2f6240-65ce-5f7c-8f03-dc3438e99d7a`  
**Task:** OL-74 (Ass5)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` (Ass1–2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` (Ass3)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md` (Ass4)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-edge-deletion-realizability-audit.md` (edge-critical twins)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md` (critical / removable)

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass5-critical-singleton.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass5_critical_singleton.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer arithmetic only.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| CS.1 | Critical \(e\) ⇒ some optimal common-vertex grouping has singleton \(\{e\}\) | **`ESTABLISHED`** |
| CS.2 | Singleton in some optimal grouping ⇒ critical | **`ESTABLISHED`** |
| CS.3 | Characterization: critical ⟺ singleton in some optimal grouping | **`ESTABLISHED`** |
| CS.4 | Removable ⇒ never a singleton in any optimal grouping | **`ESTABLISHED`** (contrapositive of CS.2) |
| CS.5 | Independent-singletons lemma (opt. singletons form an indep. set in \(G\)) | **`ESTABLISHED`** |
| CS.6 | Matching criterion: leaveable unmatched ⇔ \(\nu(G-v)=\nu(G)\) | **`ESTABLISHED`** |
| CS.7 | Every critical \(e\) leaveable unmatched in full \(G\) | **`REFUTED`** (\(A_{\mathrm{base}}\): \(\mathrm{def}=0\)) |
| CS.8 | \(\Delta\le 4\): every critical \(e\) leaveable unmatched in \(G_{\mathrm{res}}\) after packing 3-/4-groups of a singleton-optimal grouping | **`ESTABLISHED`** |
| CS.9 | Optimality ⇒ residual pair-matching already maximum (\(\nu=b\)) | **`ESTABLISHED`** |
| CS.10 | Conflict with low \(p\) / perfect matching on full \(G\) | **`ESTABLISHED`** as obstruction to CS.7 |
| CS.11 | Finishes OL-46/47 / strict \(5/9\) / universal \(Q\)-density | **not claimed** |

**Bottom line.** Edge-criticality is exactly the property of being isolable as a singleton part in some minimum common-vertex grouping. In the \(\Delta\le 4\) band, every critical bolt can be left unpaired by a maximum matching of the Ass4 residual after packing the large clumps of such a singleton-optimal grouping — because optimality already forces that residual pair-count to be maximum. The naive “leave unmatched in the full conflict graph” reading fails whenever \(G\) has a perfect matching (e.g. \(A_{\mathrm{base}}\), \(p=2\), \(m\) even). OL-46/47 stay open.

---

## 0) Layman’s summary

A bolt is “load-bearing” (critical) exactly when you can pack all bolts into as few star-clumps as possible and still leave that bolt alone in its own one-bolt clump. Optional bolts never get that lonely seat in a smallest packing.

After you gather the big 3- and 4-bolt clumps from such a packing, the leftovers can be paired up. Optimality says those leftover pairs are already a maximum pairing — so every lonely critical bolt in that leftover pile really can sit unpaired. You cannot ask the same of the full who-touches-whom graph when every bolt is already paired in a perfect matching (Ma–Tang’s 14-point set). Low free-hinge counts make that perfect-matching trap common; the residual packing is the right place to look. OL-46/47 stay open.

---

## 1) Setup

Let \(H=(V,E)\) be a \(3\)-uniform linear hypergraph (in particular a realizable MidInj / \((4,5)\) AP-hypergraph), \(n=\lvert V\rvert\), \(m=\lvert E\rvert\), \(\alpha=\alpha(H)\), \(\tau=\tau(H)=n-\alpha\). Let \(G=L(H)\) be the conflict intersection graph (Ass1). A **common-vertex grouping** of size \(k\) is a partition of \(E\) into \(k\) nonempty common-vertex parts; Ass2: minimum \(k=\tau\).

As in Phase XII: edge \(e\) is **critical** if \(\alpha(H-e)=\alpha+1\), and **(individually) removable** if \(\alpha(H-e)=\alpha\). Always \(\alpha\le\alpha(H-e)\le\alpha+1\).

Under \(\Delta(H)\le 4\), part sizes lie in \(\{1,2,3,4\}\). Write \((t,u,b,d)\) for the counts of size-\(3/4/2/1\) parts as in Ass2/Ass4.

---

## 2) Characterization — CS.1–CS.4

### Theorem CS (criticality ↔ singleton) — `ESTABLISHED`

For every edge \(e\in E\),
\[
\boxed{e\text{ is critical}\quad\Longleftrightarrow\quad
\begin{array}{l}
\text{there exists an optimal common-vertex grouping}\\
\text{in which \(\{e\}\) is a singleton part.}
\end{array}}
\]

#### Reverse (CS.2) — singleton in an optimal grouping ⇒ critical

Let \(E=S_1\sqcup\cdots\sqcup S_\tau\) be optimal with \(S_1=\{e\}\). Deleting the singleton part yields a common-vertex grouping of \(H-e\) of size \(\tau-1\). By Ass2, \(\tau(H-e)\le\tau-1\). But \(\tau(H-e)=n-\alpha(H-e)\), and \(\alpha(H-e)\ge\alpha\), so \(\tau(H-e)\le\tau\). The inequality \(\tau(H-e)\le\tau-1\) forces \(\alpha(H-e)\ge\alpha+1\). Combined with the universal bound \(\alpha(H-e)\le\alpha+1\), one gets \(\alpha(H-e)=\alpha+1\): \(e\) is critical. ∎

Equivalently (CS.4): if \(e\) is removable then **no** optimal grouping isolates \(\{e\}\).

#### Forward (CS.1) — critical ⇒ singleton in some optimal grouping

Assume \(\alpha(H-e)=\alpha+1\). Then \(\tau(H-e)=\tau-1\). Take an optimal common-vertex grouping of \(H-e\) of size \(\tau-1\), and adjoin the singleton part \(\{e\}\) (covered by any vertex of \(e\)). This is a common-vertex grouping of \(H\) of size \(\tau\), hence optimal, and isolates \(e\). ∎

**Cover distinctness.** The new cover of \(\{e\}\) cannot already cover another part: otherwise merge \(\{e\}\) into that part and obtain a grouping of \(H\) of size \(\tau-1\), contradicting \(\tau(H)=\tau\). So the construction yields an essential cover set of size exactly \(\tau\).

| Claim | Status |
|---|---|
| CS.1 forward | **`ESTABLISHED`** |
| CS.2 reverse | **`ESTABLISHED`** |
| CS.3 iff characterization | **`ESTABLISHED`** |
| CS.4 removable never opt-singleton | **`ESTABLISHED`** |

**Finite checks (certificate).** On \(A_{\mathrm{base}}\) (12/12 critical), \(O\) (5 critical / 4 removable), Pasch (0 critical), and \(\{0,2,3,6,10\}\) (0 critical): every critical edge appears as a singleton in some enumerated optimal grouping; no removable edge does. Explicit \(H-e\) constructions succeed for every critical edge.

---

## 3) Independent singletons — CS.5

### Lemma S (independent singletons) — `ESTABLISHED`

In any **optimal** common-vertex grouping, the singleton parts form an **independent set** in \(G=L(H)\).

*Proof.* Suppose \(\{e\}\) and \(\{f\}\) are distinct singletons with \(e\cap f=\{w\}\). Reassign both edges to the common-vertex group \(\{e,f\}\subseteq\mathrm{st}(w)\). The two former singleton covers become empty and are dropped, producing a common-vertex grouping of size \(\tau-1\), contradiction. ∎

**Consequence for residuals.** If \(e\) is a singleton in an optimal grouping and \(R\) is the Ass4 residual (parts of size \(\le 2\)), then every \(G\)-neighbor of \(e\) inside \(R\) lies in a size-\(2\) part — never in another singleton.

Certificate: \(0\) singleton-adjacency violations across \(2757\) optimal groupings of \(A_{\mathrm{base}}\) and \(124\) of \(O\).

---

## 4) Matching-theory criterion — CS.6

### Proposition (leaveable unmatched) — `ESTABLISHED`

For a graph \(\Gamma\) and vertex \(v\),
\[
\begin{aligned}
&\text{\(v\) is left unmatched by some maximum matching of \(\Gamma\)}\\
&\qquad\Longleftrightarrow\qquad \nu(\Gamma-v)=\nu(\Gamma).
\end{aligned}
\]
Equivalently: \(v\) is matched in **every** maximum matching iff \(\nu(\Gamma-v)=\nu(\Gamma)-1\).

Always \(\nu(\Gamma)-1\le\nu(\Gamma-v)\le\nu(\Gamma)\). In particular, if \(\mathrm{def}(\Gamma)=0\) (perfect matching), then \(\nu(\Gamma-v)=\nu(\Gamma)-1\) for every \(v\): **no** vertex is leaveable unmatched.

This is classical; recorded here only as the working criterion for CS.7–CS.8. No Gallai–Edmonds decomposition is required beyond this one-line test.

---

## 5) Full-\(G\) unmatched claim — CS.7, CS.10 — `REFUTED`

**Naive claim.** Every critical edge (as a vertex of \(G\)) can be left unmatched by some maximum matching of \(G\).

**Refutation.** Ma–Tang \(A_{\mathrm{base}}\): \(n=14\), \(m=12\), \(p=2\), all \(12\) edges critical, and Ass3 gives \(\mathrm{def}(G)=0\) (perfect matching; \(m\) even). By CS.6 every conflict-vertex is forced matched. Certificate: \(\nu(G)=6\), and \(\nu(G-e)=5\) for every edge \(e\).

**Low-\(p\) conflict.** Ass3: \(\mathrm{def}(G)\le\lfloor p/2\rfloor\). At \(p=2\) with \(m\) even one has \(\mathrm{def}=0\), so the naive claim is incompatible with arithmetic rigidity of saturated MidInj hosts. Seed \(O\) (\(m\) odd, \(\mathrm{def}=1\)) happens to leave all five critical edges unmatched in some max matching of full \(G\), but that is a parity accident — not the general mechanism.

| Claim | Status |
|---|---|
| Critical ⇒ leaveable unmatched in full \(G\) | **`REFUTED`** |
| Perfect matching / low \(p\) obstructs CS.7 | **`ESTABLISHED`** |

---

## 6) Residual unmatched after packing 3-/4-groups — CS.8, CS.9

Work in the \(\Delta\le 4\) band. Fix a critical edge \(e\). By CS.1 take an optimal grouping that isolates \(\{e\}\), with parameters \((t,u,b,d)\) and \(d\ge 1\). Pack all size-\(3\) and size-\(4\) parts (Ass4 large-group packing). The residual edge set \(E_{\mathrm{res}}\) consists of the \(b\) pairs and \(d\) singletons; \(m_{\mathrm{res}}=2b+d\), and \(e\in E_{\mathrm{res}}\). Let \(G_{\mathrm{res}}=L(H_{\mathrm{res}})\).

### Theorem CS-R (residual leaveable) — `ESTABLISHED`

\[
\nu(G_{\mathrm{res}}-e)=\nu(G_{\mathrm{res}}).
\]
In particular \(e\) is left unmatched by some (in fact, by the grouping’s own) maximum matching of \(G_{\mathrm{res}}\).

### Lemma (optimality ⇒ \(\nu=b\)) — `ESTABLISHED` (CS.9)

The \(b\) size-\(2\) parts form a matching \(M_0\) of \(G_{\mathrm{res}}\) of size \(b\), leaving all \(d\) singletons (including \(e\)) exposed. Hence \(\nu(G_{\mathrm{res}})\ge b\).

Suppose \(\nu(G_{\mathrm{res}})>b\). By Ass4, every edge of \(G_{\mathrm{res}}\) is a size-\(2\) common-vertex pair (linearity). A maximum matching of \(G_{\mathrm{res}}\) together with its \(d_{\mathrm{res}}=m_{\mathrm{res}}-2\nu(G_{\mathrm{res}})\) unmatched residual edges yields a common-vertex grouping of \(E\) with parameters
\[
\bigl(t,\,u,\,\nu(G_{\mathrm{res}}),\,d_{\mathrm{res}}\bigr).
\]
Its size is
\[
k'=t+u+\nu+d_{\mathrm{res}}=t+u+m_{\mathrm{res}}-\nu.
\]
The original optimal size is
\[
\tau=t+u+b+d=t+u+m_{\mathrm{res}}-b.
\]
Since \(\nu>b\), one gets \(k'<\tau\), contradicting minimality of \(\tau\). Therefore
\[
\boxed{\nu(G_{\mathrm{res}})=b,}
\]
and \(M_0\) is already a maximum matching of \(G_{\mathrm{res}}\). It leaves \(e\) unmatched. ∎

**Scope notes.**
- Existential packing: the packing comes from a singleton-optimal grouping isolating \(e\) (not an arbitrary maximal 3-/4 packing). On \(A_{\mathrm{base}}\) / \(O\), some maximal packings leave a critical edge present in the residual yet **forced** matched there; the universal “for every residual” reading is false, while the existential reading (CS.8) holds.
- No conflict with low \(p\): residual live anchors are recalculated (Ass4); \(A_{\mathrm{base}}\) residuals in the certificate attain \(\nu=b\) with \(e\) exposed even though full \(G\) has a perfect matching.

**Finite checks.** All \(12\) critical edges of \(A_{\mathrm{base}}\), all \(5\) of \(O\), and the affine copy \(2A_{\mathrm{base}}\): construction succeeds, \(\nu=b\), and \(\nu(G_{\mathrm{res}}-e)=\nu(G_{\mathrm{res}})\).

---

## 7) What Ass5 does *not* do

1. Does not finish OL-46/47 / full \(\delta\ge 2\) / multi-pair Conjecture B.
2. Does not prove universal \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\).
3. Does not claim every optimal grouping isolates every critical edge (only **some** grouping per critical edge).
4. Does not claim leaveability in full \(G\) (refuted) or in every Ass4 residual packing (false).
5. Does not replace Phase XIII edge-critical twin methodology; it dualizes criticality into grouping language.

---

## 8) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B | **`INCOMPLETE`** preserved |
| Critical ↔ singleton + residual leaveability | **`ESTABLISHED`** (independent of OL-46/47) |

---

## 9) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-critical-singleton-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass5-critical-singleton.json` | named-host certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass5_critical_singleton.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md` | user-facing Ass5 append |
