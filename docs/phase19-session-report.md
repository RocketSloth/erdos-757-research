# Phase XIX — Connectors, Global Stars, and 3-deg3 Demotion

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Worker:** `bc-f04c567e-12e3-5ca8-ba92-1d395dbd16ab` (OL-86)

Phase XVIII left subcubic \(\Delta=3\) open and claimed a ban on edges of three deg-3 vertices. Phase XIX adversarially audits that ban first, then develops deg-2 connector reductions, connector-network shape, and global deg-3 star elimination toward weighted \(300\tau\le 88n+53m\). **No new unconditional universal constant above \(9001/17000\) is certified.** OL-46/47 remain `INCOMPLETE`. Self-similar still only caps density from above at \(5/9\).

## Layman’s summary

The Phase XVIII “three triple-points on one bolt are forbidden” argument had a hole: it assumed a cheapest hitting set cannot contain a whole bolt. That is false — a concrete 15-point example has a unique cheapest hitting set that is exactly those three triple-points. So that ban is parked as unfinished, while the useful budget that *forces* some cheapest hitting set to contain those three points stays. Separately, double-point connectors between nonadjacent triple-points are tightly restricted: two connectors between the same pair, or a connected web of three or more triple-points with enough retainers, always overpay the 53% budget and cannot appear in a minimal counterexample. Packing a maximal set of pairwise non-coterminal triple-points reduces the leftover to degree ≤2, where Haxell–Scott already controls hitting sets; the only extra penalty is a shape score \(F\). Whenever \(F\) is at most about \(0.23n\) near saturation, 53% holds. Proving every stubborn host admits such a pack — or finishing the small-deficit squeeze when a single connector is present — is the remaining gate. Bookkeeping alone is still not a proof of 53%.

## Completion tier (Ass9)

| Tier | Meaning | Achieved? |
|---|---|---|
| **A** | Rigorous universal \(300\tau\le 88n+53m\) (⇒ 53% under MidInj) | **No** |
| **B** | Rigorous universal density strictly above \(9001/17000\) | **No** |
| **C** | Realizable weighted CE | **No** |
| **D** | Global reduction + precise remaining obstruction named | **Yes** |

**Achieved: D** (not A, B, or C).  
**Numerical lower bound newly certified this phase:** none. Best unconditional in-store baseline remains \(9/17\) via Ma–Tang/HY. Public starred \(9001/17000\) still conditional on undefined \(h\).

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Adversarial audit of 3-deg3 prohibition | Prohibition **INCOMPLETE**; flexibility **ESTABLISHED**; general waste **REFUTED** |
| 2 | Deg-2 connector reductions | Configs (2)–(4) **ESTABLISHED**; (1)⇒\(D\le18\) **ESTABLISHED**; forcing **INCOMPLETE** |
| 3 | Connector-network obstruction | Matching+isolates **ESTABLISHED**; AP-evasion **INCOMPLETE** |
| 4 | Global deg-3 star elimination | Suff. cond. **ESTABLISHED**; good-\(T\) **INCOMPLETE** |
| 5 | Optimize \(F(T)\) | Analysis **ESTABLISHED**; existence **INCOMPLETE** |
| 6 | \(p_{\mathrm{res}}\) / \(c\) combine Ass4 | Bound **ESTABLISHED**; universal **INCOMPLETE** |
| 7 | Small-deficit residual rigidity | \(D\le-G\), \(D\le18\) **ESTABLISHED**; close **INCOMPLETE** |
| 8 | Coefficients / \(>9001/17000\) | **No** new cert; \(h\) blocker documented |
| 9 | Outcomes A/B/C/D | **D only** |

---

## Ass1 — Adversarial audit of 3-deg3-edge prohibition

**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass1-3deg3-adversarial-audit.md`  
**Lemma updated:** `theory/lemmas/optimal_transversal_flexibility.md`

### Layman

Containing an entire bolt is allowed for a hitting set. Phase XVIII’s “waste” step ignored that. A diagnostic host shows a unique minimum transversal that *is* a full 3-deg3 edge. Under minimal-counterexample hypotheses the forced-containment budget still holds, but no valid extra contradiction was found — so the prohibition is demoted, not the flexibility.

### Diagnostic (exact)

\[
A=\{0,1,2,100,200,1000,2000,10000,19999,100000,199999,1000000,1999998,10000000,19999998\}
\]

| \(n\) | \(m\) | Unique pair sums | \(\Delta\) | \(\tau\) | Unique min \(T\) | \(\alpha\) | \(D\) |
|---:|---:|---:|---:|---:|---|---:|---:|
| 15 | 7 | 105 | 3 | 3 | \(\{0,1,2\}\) | 12 | \(-791\) |

Seven APs as listed in the audit; MidInj/WS \((4,5)\) markers hold. **REFUTES** “min transversal cannot contain a full 3-deg3 edge” as a general claim. Does **not** refute a CE-restricted ban (host is not a CE).

### Repair attempts (DRC1 / criticality / deficit / retainer \(G\))

All **INCOMPLETE** as a prohibition. Retainer credit \(G=88r+53q-265\) forbids leaf-rich realizations (\(r\ge4\)) but DRC1 removes automatic leaves. No closed CE-restricted ban.

| Claim | Status |
|---|---|
| OT budget + full-drop ⇒ some min \(T\supseteq X\) | **ESTABLISHED** |
| General “cannot contain full edge” | **REFUTED** |
| No 3-deg3 edge in min weighted CE | **INCOMPLETE** |

---

## Ass2 — Deg-2 connector reductions

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/degree_two_connectors.md`  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass2-connectors-audit.md`

### Layman

Nonadjacent triple-points linked by double-point connectors leave retainers when deleted. The credit is \(G=88r-53t\). Too many retainers overpay — forbidden. One connector undershoots by at most 18 and caps the deficit.

### Formal

Pairwise nonadj: \(e=3t\), \(\boxed{G=88r-53t}\). Shared-edge correction: \(o=3t-e\), \(G=88r-53(t+o)\). Min CE forbids \(G\ge0\).

| Config | \(G\) | Min CE |
|---|---:|---|
| (1) 2 nonadj + ≥1 connector | \(\ge-18\) | \(D\le18\) (not \(G\ge0\) forbid) |
| (2) 2 + ≥2 connectors | \(\ge70\) | **Forbidden** |
| (3) 3 + ≥2 retainers | \(\ge17\) | **Forbidden** |
| (4) connected \(t\ge3\), \(r\ge t-1\) | \(\ge35t-88\) | **Forbidden** |

Connector ⇒ retainer; edges meeting retainers hit centers. Arithmetic forcing of enough connectors: **INCOMPLETE**.

---

## Ass3 — Connector-network obstruction

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/connector_network_obstruction.md`

On pairwise-nonadj \(U\): parallels and connected \(t\ge3\) forbidden ⇒ \(\boxed{C_U=\text{matching + isolates}}\). Direct-AP evasion (centers sharing edges) not eliminated — **INCOMPLETE**.

---

## Ass4 — Global deg-3 star elimination

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/global_star_elimination.md`  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass4-global-stars-audit.md`

### Layman

Delete a maximal pack of pairwise non-coterminal triple-points; leftover has \(\Delta\le2\). HS controls the leftover; the pack adds a shape penalty \(F\). Small enough \(F\) proves 53%.

### Formal

Maximal independent \(T\) in co-AP graph: \(m_{\mathrm{res}}=m-3t\), \(\Delta(H-T)\le2\), \(z\) isolates, \(c\) edge-comps, \(n_{\mathrm{live}}=n-t-z\), \(F=t+c-2z\).
\[
9\tau(H-T)\le 2n_{\mathrm{live}}+2m_{\mathrm{res}}+c,\qquad\boxed{9\tau\le 2n+2m+F.}
\]
Weighted 53% if \(\boxed{100F\le 64n-41m}\) (near MidInj \(m=n-2\): \(F\le(23n+82)/100\)). Exact residual matching retained as alternative. Good-\(T\) existence: **INCOMPLETE**.

---

## Ass5 — Optimize \(F(T)\)

**Conjecture:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/optimal_star_selection.md`

Levers (min \(t\), isolate-creating, connectivity, exchanges, exact matching, connectors, DRC1/OT) surveyed — no universal good-\(T\) theorem. **ESTABLISHED:** sufficient-condition fail ≠ weighted fail. Closure candidate recorded; **not assumed**.

---

## Ass6 — \(p_{\mathrm{res}}\) combine

**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass6-pres-combine-audit.md`

Primary: \(p_{\mathrm{res}}=2n-3m+7t-2z\), \(c\le\lfloor p_{\mathrm{res}}/2\rfloor\). (Mission rewrite \(p+2t-z\) **not** claimed universal — corrected in audit.) Regime improvements only; not universal unless remaining regimes eliminated.

---

## Ass7 — Small-deficit residual rigidity

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/small_deficit_residual_rigidity.md`

\(\boxed{D\le -G}\) for negative-credit cuts; config (1) ⇒ \(D\le18\). Residual after drop-by-2 inherits criticality / isolate-free / no big \(\Delta\le2\) slack when band tight — **partial**. Full contradiction at \(D\le18\): **INCOMPLETE**.

---

## Ass8 — Coefficients if 53% hard

**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass8-coefficients-audit.md`

No new \(\tau\le an+bm\) with \(1-a-b>9001/17000\) certified. Public \(17000\tau\le4009n+3990m+983h\): **do not assume \(h\)**; blocker documented. HY baseline OK. No LP/finite-enum “proof.”

---

## Ass9 — Outcomes

| A | B | C | D |
|---|---|---|---|
| No | No | No | **Yes** |

### Why global-star / connector routes fail to close (D detail)

1. **Stars:** Ass4 sufficient condition needs a good \(T\) on every remaining host (Ass5 open). Suff-cond failure is not weighted failure.
2. **Connectors:** Matching structure on nonadj pools is forced, but hosts may evade via direct AP-adjacency or avoid config (1) entirely; config (1) only caps \(D\le18\).
3. **3-deg3:** Flexibility kept; prohibition demoted — cannot be used as a closed ban.
4. **Small deficit:** \(D\le18\) band is rigid but not contradictory yet.

Missing theorem: see updated `theory/conjectures/subcubic_irreducible_closure.md`.

---

## Integrity

| Item | Status |
|---|---|
| OL-46 / OL-47 | **PRESERVED** `INCOMPLETE` |
| Strict \(5/9\) / \(Q\ge n/9\) | **PRESERVED** `INCOMPLETE` |
| Self-similar does not refute \(5/9\) lower | **ESTABLISHED** |
| Prior REFUTED method-paths (XV/XVI) | **PRESERVED** |
| No new unrelated framework (53% not REFUTED) | **ESTABLISHED** |
| Exact rationals / no OPL | **ESTABLISHED** |
| Viz / self-similar credit | **Deferred** per mission |

---

## End-of-session inventory

### Assignment verdicts

| Ass | Verdict |
|---|---|
| 1 3-deg3 audit | Prohibition **INCOMPLETE**; waste **REFUTED**; flex **ESTABLISHED** |
| 2 connectors | (2)(3)(4) **ESTABLISHED**; (1)⇒\(D\le18\); forcing **INCOMPLETE** |
| 3 network | Matching+isolates **ESTABLISHED**; evasion **INCOMPLETE** |
| 4 global stars | Suff. cond. **ESTABLISHED**; existence **INCOMPLETE** |
| 5 optimize \(F\) | Analysis **ESTABLISHED**; close **INCOMPLETE** |
| 6 \(p_{\mathrm{res}}\) | Bound **ESTABLISHED**; universal **INCOMPLETE** |
| 7 small deficit | Partial **ESTABLISHED**; close **INCOMPLETE** |
| 8 coefficients | No new cert |
| 9 A/B/C/D | **D only** |

### Established this phase

- Demotion of 3-deg3 prohibition; diagnostic REFUTE of general waste claim.
- Connector credit \(G=88r-53t\); forbidden configs (2)(3)(4); \(D\le18\) from (1).
- Connector networks = matching + isolates on nonadj pools.
- Global star inequality \(9\tau\le2n+2m+F\) and sufficient condition \(100F\le64n-41m\).
- \(D\le -G\) ledger; \(p_{\mathrm{res}}\) worst-case \(c\) bound.
- Precise remaining obstruction named for Ass9 D.

### Failed / refuted / demoted

- Phase XVIII “no 3-deg3 edge in min CE” via waste: **demoted to INCOMPLETE** (method fallacious).
- General “min \(T\) cannot contain a full edge”: **REFUTED**.
- Did **not** certify 53% or \(>9001/17000\) (A/B fail).
- Did **not** produce a realizable weighted CE (C fail).

### Gaps

- Good-\(T\) existence / irreducible closure (blocks A).
- Connector forcing / AP-evasion kill.
- Small-deficit contradiction at \(D\le18\).
- Repaired CE-restricted 3-deg3 ban (optional route).
- Reweighted \(h\) definition.
- Viz / self-similar credit (deferred).

### Theory / status / audits created or updated

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase19-session-report.md` | This report |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/degree_two_connectors.md` | Ass2 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/connector_network_obstruction.md` | Ass3 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/global_star_elimination.md` | Ass4 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/small_deficit_residual_rigidity.md` | Ass7 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/optimal_star_selection.md` | Ass5 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/subcubic_irreducible_closure.md` | Updated XIX |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/optimal_transversal_flexibility.md` | Ass1 demotion |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/subcubic_reduction.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PROOF_DEPENDENCIES.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/RESEARCH_STATUS.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/RESEARCH_LOG.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/HUMAN_QUESTIONS.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass1-3deg3-adversarial-audit.md` | Ass1 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass2-connectors-audit.md` | Ass2 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass3-connector-network-audit.md` | Ass3 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass4-global-stars-audit.md` | Ass4 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass5-star-selection-audit.md` | Ass5 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass6-pres-combine-audit.md` | Ass6 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass7-deficit-rigidity-audit.md` | Ass7 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass8-coefficients-audit.md` | Ass8 |

### Next steps

1. Prove good-\(T\) existence or find a host separating suff-cond fail from weighted fail.  
2. Kill direct-AP connector evasion; force config (1) or a \(G\ge0\) cut.  
3. Close small-deficit contradiction at \(D\le18\).  
4. Optional: repaired CE-restricted 3-deg3 ban via retainers (non-waste).  
5. Continue deferring viz / self-similar credit studies.

### Actual numerical lower bound achieved

**None newly certified.** Conditional pathway to \(53/100\) narrowed via stars/connectors; Ass9 = **D**. Bound achieved: **none** above prior \(9/17\) baseline.
