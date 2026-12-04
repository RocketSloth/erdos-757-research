# Phase XVII — Weighted Density Toward 53%

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Worker:** `bc-47f50672-83c3-544d-875a-17d6ebbd3f50` (OL-84)

Phase XVI ordered max-weight transversals and showed MC1 alone cannot clear the \(S_K\) wall. Phase XVII shifts to a **weighted transversal inequality** aimed at density \(53/100\), with exact reduction credits, a subcubic irreducible target, HY-slack thresholds, and a rational coefficient LP. No new unconditional universal constant above \(9001/17000\) is certified. OL-46/47 remain `INCOMPLETE`.

## Layman’s summary

Classical Henning–Yeo budgets hitting sets at a 9/17 Sidon floor. Asking for 53% means a slightly tighter linear budget on vertices and bolts. Points in four or more bolts sit exactly on the break-even line, so they can be deleted without breaking that budget. Every named construction in this Project — including the self-similar tower — still obeys the tighter budget. A perfectly tight classical host at maximum bolt count would not, but no such host appears among known examples. The leftover hard case is a degree-at-most-3 bolt system with no free cut; that case is set up but not finished. A small exact linear program says the coefficient pair for 53% is compatible with all checked constructions and reductions, and even suggests an optimistic \(6/11\) leading coefficient — but optimism is not a proof. The public reweighting that gives \(9001/17000\) still does not define its extra parameter \(h\) on the constants page. The self-similar family only caps density at \(5/9\) from above; it does not knock down a \(5/9\) lower bound.

## Completion tier (Ass10)

| Tier | Meaning | Achieved? |
|---|---|---|
| **A** | Rigorous universal \(\alpha\ge 53n/100\) | **No** |
| **B** | Rigorous universal density strictly above \(9001/17000\) | **No** |
| **C** | Weighted framework + reductions + constructions/LP compatible; irreducible case open | **Yes** |
| **D** | Full session inventory, audits, certs, status docs; priors preserved | **Yes** |

**Achieved: C and D** (not A or B).  
**Numerical lower bound newly certified this phase:** none (best unconditional in-store baseline remains \(9/17\) via Ma–Tang/HY, not re-proved here; public starred \(9001/17000\) still conditional on undefined \(h\) / unreproduced OPL reweighting).

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Audit \(300\tau\le 88n+53m\); CE search; weighted vs density | **ESTABLISHED** (census); universal **INCOMPLETE** |
| 2 | Family \(\tau\le(1-4c/3)n+(c/3)m\); deg-≥4 reduction | **ESTABLISHED** |
| 3 | Exact reduction credit \(G=53e-212d+88r\) | **ESTABLISHED** |
| 4 | Reduction catalog (configs / \(G\) / restoration) | **Partial ESTABLISHED**; full catalog **INCOMPLETE** |
| 5 | Irreducible subcubic min CE | Setup **ESTABLISHED**; closure **INCOMPLETE** |
| 6 | Maxdeg-2 matching base \(\tau=m-\nu(L(H))\) | **ESTABLISHED** (base); HS lift **INCOMPLETE** |
| 7 | HY slack \(J\); \(3p+J\) thresholds | **ESTABLISHED** (identities); linear slack **INCOMPLETE** |
| 8 | Exact rational LP; constraints JSON | **ESTABLISHED** (relative); universal cert **NOT claimed** |
| 9 | Public baseline (teorth / MT / HY); F7≠Fano; \(h\) | Quotes **ESTABLISHED**; \(h\) **INCOMPLETE** |
| 10 | Completion A/B/C/D | **C+D** |

---

## Ass1 — Candidate \(300\tau\le 88n+53m\)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-ass1-ass3-audit.md`  
**Conjecture:** `theory/conjectures/weighted_53_percent_bound.md`

### Layman

Search for a concrete bolt system that breaks the 53% budget, and keep that separate from finding a set whose Sidon density dips under 53%.

### Arithmetic

Under \(m\le n-2\): \(\alpha\ge 53n/100+106/300\).  
HY-tight at \(m=n-2\) exceeds the weighted RHS by \((3n+2)/17\).

### Census (exact)

| Host | \(n\) | \(m\) | \(\tau\) | Weighted slack | \(\alpha/n\) |
|---|---:|---:|---:|---:|---|
| \(A_{\mathrm{base}}\) | 14 | 12 | 6 | 68 | \(4/7\) |
| \(O\) / \(S_0\) | 11 | 9 | 4 | 245 | \(7/11\) |
| Pasch | 6 | 4 | 2 | 140 | \(2/3\) |
| \(A_{10}\) | 10 | 6 | 3 | 298 | \(7/10\) |
| \(S_K\) | \(11+9K\) | \(9+9K\) | \(4+4K\) | \(245+69K\) | \(\to 5/9\) |

### Verdicts

| Claim | Status |
|---|---|
| No weighted CE in listed hosts | **ESTABLISHED** |
| Weighted ≠ density refutation | **ESTABLISHED** |
| Universal weighted inequality | **INCOMPLETE** |

---

## Ass2 — Family and deg-≥4 reduction

**Lemma:** `theory/lemmas/weighted_reduction_theorem.md`

### Layman

One dial \(c\) interpolates HY (\(9/17\)), the 53% candidate, and a sufficient \(5/9\) form. Four-bolt points are exactly budget-neutral for every setting of that dial.

### Verdicts

| Claim | Status |
|---|---|
| Family + \(a+4b=1\) | **ESTABLISHED** |
| Deg-≥4 preserves \(\tau\le an+bm\) when \(a+4b\ge 1\) | **ESTABLISHED** |
| \(c=5/9\Rightarrow 27\tau\le 7n+5m\) | **ESTABLISHED** (sufficient form) |
| Construction compatibility at 53% | **ESTABLISHED** |

---

## Ass3 — Exact reduction credit

**Lemma:** `theory/lemmas/reduction_credit_catalog.md`

### Layman

Sacrifice \(D\), keep a retainer \(R\) already covered by \(D\), and read off a single integer \(G\) that says whether the cut paid for itself at 53%.

### Formula

\[
G=53e-212d+88r\ge 0\quad\Rightarrow\quad\text{reducible in a min weighted CE.}
\]
General \(c\): \(G_c=be-(1-a)d+ar\). Deg-4 boundary: \(G=0\).

### Verdicts

| Claim | Status |
|---|---|
| Formula + deg4 \(G=0\), samples \(G=35,70\) | **ESTABLISHED** |
| Leaf with \(R=\emptyset\) has \(G<0\) | **ESTABLISHED** |
| Boundary-state extensions allowed at \(G=0\) | **ESTABLISHED** |

---

## Ass4 — Reduction catalog

**Detail:** `internal/phase17-reduction-catalog-audit.md`

Audited: isolates (separate \(a\ge 0\)), leaves (\(G<0\) without retainer), deg2 base via Ass6, deg4 \(G=0\), arithmetic \(G=35/70\), single-edge \(G=17\).  
Open: adjacent deg-3, shared deg-2 neighbors, Pasch-as-reduction, source SCCs, separators/gadgets scored in \(G\).

| Full maxdeg-≤3 AP catalog | **INCOMPLETE** |
|---|---|

---

## Ass5 — Irreducible subcubic

**Lemma:** `theory/lemmas/subcubic_reduction.md`  
**Detail:** `internal/phase17-subcubic-audit.md`

Min weighted CE ⇒ \(\Delta\le 3\), no isolates, no \(G\ge 0\) cuts, edge-critical (redundant-edge WLOG). MidInj ⇒ no 3-regular edge-subhypergraph. Unavoidable-pattern closure via OT/MC1/WS: **not achieved**.

| Setup | **ESTABLISHED** |
|---|---|
| Case closed | **INCOMPLETE** |

---

## Ass6 — Maxdeg-2 matching base

**Detail:** `internal/phase17-matching-hy-lp-audit.md`

\(\tau=m-\nu(L(H))\) for linear \(\Delta\le 2\). Paths/cycles \(k\le 20\) obey 53% coefficients. Haxell–Scott (arxiv:1406.7227) recorded for a future subcubic line-graph lift; not required for \(\Delta\le 2\).

| Identity + 53% on paths/cycles | **ESTABLISHED** |
|---|---|
| HS subcubic lift | **INCOMPLETE** |

---

## Ass7 — HY slack / stability

**Conjecture:** `theory/conjectures/henning_yeo_stability.md`

\[
17\alpha=9n+3p+J,\quad
53\%\iff 3p+J\ge n/100,\quad
3p+J\ge n/1000\Rightarrow\alpha\ge\tfrac{9001}{17000}n.
\]
Weighted form is strictly stronger than HY near saturation. Forced \(p=2\) cannot supply linear slack.

| Identities | **ESTABLISHED** |
|---|---|
| Universal \(\Omega(n)\) slack | **INCOMPLETE** |

---

## Ass8 — Exact rational LP

**Data:** `data/weighted_coefficient_constraints.json`

Minimize \(a+b\) s.t. \(a,b\ge 0\), \(a+4b\ge 1\), construction constraints.

| Result | Value |
|---|---|
| Optimum \(a+b\) | \(5/11\) at \((3/11,2/11)\) |
| Optimistic leading | \(6/11\) (**not certified**) |
| Blocking constraint | \(A_{\mathrm{base}}\) \(14a+12b\ge 6\) with \(a+4b\ge 1\) |
| 53% feasible? | **Yes** (on listed constraints) |
| \(9002,9003,9005/17000\) feasible? | **Yes** |
| Universal bound certified? | **No** |

---

## Ass9 — Public baseline

**Detail:** `internal/phase17-public-baseline-audit.md`

- teorth `5b.html`: quotes \(9001/17000\) reweighting; **\(h\) undefined** on page (`INCOMPLETE`).
- Ma–Tang v2: HY as Thm 5.3; \(F_7\) = five edges on seven vertices.
- Henning–Yeo DOI: forbids AG(2,3)−2, i.e. \(F_7\), **not** the Fano plane.
- Self-similar: upper bound \(c_*\le 5/9\) only.

---

## Integrity

| Item | Status |
|---|---|
| OL-46 / OL-47 | **PRESERVED** `INCOMPLETE` |
| Strict \(5/9\) / \(Q\ge n/9\) | **PRESERVED** `INCOMPLETE` |
| Self-similar does not refute \(5/9\) lower | **ESTABLISHED** (correct reading) |
| Phase XV/XVI toolkit⇒density methods | **PRESERVED** `REFUTED` as methods |
| Deg-1 gap | **PRESERVED** `INCOMPLETE` |

---

## End-of-session inventory

### Assignment verdicts

| Ass | Verdict |
|---|---|
| 1 weighted CE census / distinction | **ESTABLISHED** / universal **INCOMPLETE** |
| 2 family + deg4 reduction | **ESTABLISHED** |
| 3 credit \(G\) | **ESTABLISHED** |
| 4 catalog | **Partial**; remainder **INCOMPLETE** |
| 5 subcubic irreducible | Setup **ESTABLISHED**; closed **INCOMPLETE** |
| 6 matching base | **ESTABLISHED**; HS lift **INCOMPLETE** |
| 7 HY slack | Identities **ESTABLISHED**; forcing **INCOMPLETE** |
| 8 LP | Relative **ESTABLISHED**; universal **not certified** |
| 9 public baseline | Quotes/F7 **ESTABLISHED**; \(h\) **INCOMPLETE** |
| 10 completion | **C+D** (not A/B) |

### Established this phase

- Family \(\tau\le(1-4c/3)n+(c/3)m\) with \(a+4b=1\); deg-≥4 reduction theorem.
- Credit \(G=53e-212d+88r\); deg4 boundary \(G=0\).
- Construction compatibility; \(S_K\) slack \(245+69K\).
- Maxdeg-2 identity \(\tau=m-\nu(L)\); 53% on paths/cycles.
- HY rewrite \(17\alpha=9n+3p+J\) and density thresholds.
- Rational LP optimum \(5/11\) under listed constraints; 53% feasible.
- F7 ≠ Fano; public \(h\) still undefined.

### Failed / refuted claims

- None newly REFUTED as mathematical statements beyond: “leaf \(R=\emptyset\) is a nonnegative \(G\)-reduction” (**false**); “HY alone ⇒ weighted 53% near saturation” (**false**).
- Did **not** fail/refute the 53% conjecture itself.

### Gaps

- Irreducible subcubic closure (blocks A).
- Full Ass4 gadget realizability for \(G=35/70\) and adjacent-deg3 patterns.
- Linear HY slack \(3p+J\ge n/1000\) (blocks B via slack route).
- Reweighted \(h\) definition.
- HS lift for \(\Delta=3\) line graphs.

### Certificates / scripts / theory

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase17-session-report.md` | This report |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase17-weighted-53.json` | Exact cert |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/weighted_coefficient_constraints.json` | Ass8 constraints |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase17_weighted_53.py` | Verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/weighted_53_percent_bound.md` | Conjecture |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/henning_yeo_stability.md` | HY slack |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/weighted_reduction_theorem.md` | Deg4 theorem |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/reduction_credit_catalog.md` | Catalog |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/subcubic_reduction.md` | Subcubic |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-ass1-ass3-audit.md` | Ass1–3 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-reduction-catalog-audit.md` | Ass4 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-subcubic-audit.md` | Ass5 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-matching-hy-lp-audit.md` | Ass6–8 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-public-baseline-audit.md` | Ass9 |

### Next steps

1. Close Ass5: unavoidable \(G\ge 0\) patterns in irreducible MidInj subcubic hosts (priority).  
2. Realize or refute Ass4 arithmetic gadgets (\(G=35/70\), adjacent deg-3) as AP-configurations.  
3. Pursue linear slack \(3p+J=\Omega(n)\) only if it yields a certified constant \(>9001/17000\) without unfinished irreducibles.  
4. Defer visualization / self-similar credit-carrier studies unless they feed the numerical bound.

### Actual numerical lower bound achieved

**None newly certified.** Compatible conditional pathway to \(53/100\) remains open; LP optimism \(6/11\) is **not** a theorem.
