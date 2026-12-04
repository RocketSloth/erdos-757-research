# Phase XVIII — Subcubic Closure Push for Weighted 53%

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Worker:** `bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637` (OL-85)

Phase XVII built the weighted framework \(300\tau\le 88n+53m\) and left the irreducible subcubic case open. Phase XVIII closes the entire maximum-degree-2 base via Haxell–Scott, installs DRC1 and residual-slack bans, forbids three deg-3 vertices on one edge, and narrows the irreducible target. **No new unconditional universal constant above \(9001/17000\) is certified.** OL-46/47 remain `INCOMPLETE`. Self-similar still only caps density from above at \(5/9\).

## Layman’s summary

Think of bolts (3-term APs) as needing a hitting set. The 53% budget is a slightly tighter linear allowance than the classical Henning–Yeo 9/17 rule. This session proves every bolt system in which no point meets more than two bolts — including branched claws and Pasch clusters, not just paths and loops — respects that budget, with spare change larger than 52 whenever there are at least two bolts. So if a counterexample exists, every leftover after deleting a triple-point cannot contain a long low-degree chain. Moreover that leftover cannot have any free (non-load-bearing) bolt. Also forbidden: a single bolt whose three points are all triple-points. Paper-and-pencil searches find abstract budget-breakers only of F7 type, and those cannot be realized as genuine number-line APs. The stubborn core is still open: a degree-≤3 load-bearing system with no free cuts. Bookkeeping alone is not a proof of 53%.

## Completion tier (Ass9)

| Tier | Meaning | Achieved? |
|---|---|---|
| **A** | Rigorous universal density strictly above \(9001/17000\) | **No** |
| **B** | Prove weighted \(300\tau\le 88n+53m\) (⇒ 53% under MidInj) | **No** |
| **C** | Counterexample to the weighted inequality (realizable) | **No** |
| **D** | Narrower irreducible form + exact missing theorem named | **Yes** |

**Achieved: D** (not A, B, or C).  
**Numerical lower bound newly certified this phase:** none. Best unconditional in-store baseline remains \(9/17\) via Ma–Tang/HY. Public starred \(9001/17000\) still conditional on undefined \(h\).

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Maxdeg-2 via HS Thm3 (5); all \(\Delta\le 2\) | **ESTABLISHED** |
| 2 | Deficit \(1\le D\le 53\); constrain \(H-v\) | **ESTABLISHED** |
| 3 | DRC1 | Core **ESTABLISHED**; large-host close **INCOMPLETE** |
| 4 | Multi-vertex OT flex | Arith **ESTABLISHED**; full obstruction **INCOMPLETE** |
| 5 | \(\Delta\le 2\) slack \(>52\); residual ban | **ESTABLISHED** |
| 6 | Combined \(G=53(e+q)-212d+88r\) | Formula **ESTABLISHED**; catalog **INCOMPLETE** |
| 7 | \(17D=4n-m-300J\); HY near-equality | Identity **ESTABLISHED**; linear slack **INCOMPLETE** |
| 8 | CE search abstract/oriented/realizable | Abstract F7 **ESTABLISHED**; realizable absent in range |
| 9 | Outcomes A/B/C/D | **D only** |

---

## Ass1 — Full maxdeg-2 base (Haxell–Scott)

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/maximum_degree_two_base.md`  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass1-maxdeg2-audit.md`  
**External:** arXiv:1406.7227 Thm 3 (5)

### Layman

When no point meets more than two bolts, the overlap graph of bolts is subcubic. Haxell–Scott’s matching bound, plus “hitting-set size ≤ bolts minus a matching in that overlap graph,” puts every such system under the 53% budget — claws and Pasch included.

### Formal chain

For connected linear 3-uniform \(\Delta\le 2\), no isolates, \(m\ge 2\): \(L=L(H)\) connected subcubic; \(\ell=3m-n\); \(4n_3+3n_2+2n_1=m+2\ell\); \(\tau\le m-\nu(L)\); HS (5) \(\Rightarrow\nu\ge(m+2\ell-1)/9\); hence
\[
9\tau\le 2n+2m+1.
\]
With \(3m\le 2n\):
\[
88n+53m-300\tau\ge\frac{64n-41m-100}{3}\ge\frac{55m-100}{3}>0,
\]
so \(300\tau\le 88n+53m\). Also \(\alpha/n\ge 3/5\) on realizable hosts. Disconnected: additivity. Isolates/single-edge: separate (slack 17 for one edge).

| Full maxdeg-2 (not just paths/cycles) | **ESTABLISHED** |
|---|---|

---

## Ass2 — Weighted deficit

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/weighted_deficit.md`

\(D(H)=300\tau-88n-53m\). Min CE, deg-3 \(v\):
\[
1\le D\le 53,\qquad \tau(H-v)=\tau-1,\qquad \mathrm{slack}(H-v)=53-D\in[0,52].
\]

| Deficit band | **ESTABLISHED** |
|---|---|

---

## Ass3 — DRC1

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/deletion_resilient_criticality.md`  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-drc1-audit.md`

### Layman

The leftover after deleting a triple-point cannot contain a free bolt: deleting that bolt would make a smaller counterexample.

### Formal

Joint removability in \(H-v\) + edge-deletion realizability (Phase XIII ED) + minimality + reclaim \(53\) per edge \(\Rightarrow\) contradiction. So \(H-v\) is edge-critical. Corollaries: no isolates in \(H-v\) (\(88>52\)); no component slack \(>52\); \(\tau(H-v-f)=\tau-2\) for \(f\not\ni v\); Sidon witnesses of size \(\alpha+1\) containing the deleted edge’s vertices. **Do not assume** every edge-critical host has DRC.

| DRC1 core | **ESTABLISHED** |
|---|---|
| Large-host incompatibility | **INCOMPLETE** |

---

## Ass4 — Multi-vertex OT flexibility

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/optimal_transversal_flexibility.md`

\[
300\bigl(\tau-\tau(H-X)\bigr)\ge D+88t+53e(X).
\]
If \(88t+53e\ge 300(t-1)\) then some min transversal contains \(X\).

| Config | Budget | Force full drop |
|---|---:|---|
| Deg-\(\ge 2\) pair, \(e\ge 3\) | \(\ge 335\) | Yes |
| Three deg-3, \(e\ge 7\) | \(\ge 635\) | Yes |
| AP of three deg-3 (\(e=7\)) | 635 | Yes ⇒ **forbidden** in min CE |

| No 3-deg3 edge | **ESTABLISHED** |
|---|---|
| Global unavoidable set from OT flex | **INCOMPLETE** |

---

## Ass5 — Residual \(\Delta\le 2\) ban

Included in `maximum_degree_two_base.md`. Connected \(\Delta\le 2\), \(m\ge 2\Rightarrow\) slack \(>52\) (\(m\ge 5\) from \((55m-100)/3\); \(m=2,3,4\) by line-graph enumeration — minima 246, 87, 104). Hence \(H-v\) has no nontrivial \(\Delta\le 2\) component with \(\ge 2\) edges. Single-edge slack 17 OK. No bounded search as universal proof.

| Ass5 | **ESTABLISHED** |
|---|---|

---

## Ass6 — Combined credit

**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/combined_weighted_reductions.md`

\[
G=53(e+q)-212d+88r.
\]
Samples: deg-3+redundant \(G=0\); shared-edge two centres + two retainers \(G=17\); nonadjacent \(e=6\), \(r=2\) \(G=70\); deg-3+isolate retainer \(G=35\). Restricts deg-2 corridors in irreducible CE.

| Formula + samples | **ESTABLISHED** |
|---|---|
| Exhaustive catalog | **INCOMPLETE** |

---

## Ass7 — HY identity

**Conjecture:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/henning_yeo_stability.md`

\[
17D=4n-m-300J.
\]
Weighted CE \(\Rightarrow J<(4n-m)/300\approx n/100\) near MidInj. Targets \(3p+J\ge n/100\) or \(\ge(1/1000+\varepsilon)n\): open. Finite slack ≠ linear guarantee. DOI `10.1007/s00373-021-02285-x` recorded.

| Identity | **ESTABLISHED** |
|---|---|
| Linear slack theorem | **INCOMPLETE** |

---

## Ass8 — CE search

**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass8-ce-search.md`

| Class | Result |
|---|---|
| Abstract | F7-type \(n=7,m=5,\tau=3,D=19\) (and F7+fillers) |
| Oriented / AP-realizable | **No CE** in exact \(n\le 8\) / random \(n\le 12\) range |
| Failure reason | F7 non-AP-realizable under MidInj+WS; violates HY |
| Known constructions | All \(D<0\) |

| Realizable weighted CE | **not found** (search-limited; not a nonexistence proof) |
|---|---|

---

## Ass9 — Outcomes

| A | B | C | D |
|---|---|---|---|
| No | No | No | **Yes** |

Missing theorem (exact): every realizable host in the narrowed irreducible form admits a \(G\ge 0\) cut or Ass4/DRC contradiction — see `theory/conjectures/subcubic_irreducible_closure.md`.

---

## Integrity

| Item | Status |
|---|---|
| OL-46 / OL-47 | **PRESERVED** `INCOMPLETE` |
| Strict \(5/9\) / \(Q\ge n/9\) | **PRESERVED** `INCOMPLETE` |
| Self-similar does not refute \(5/9\) lower | **ESTABLISHED** |
| Prior REFUTED method-paths (XV/XVI toolkit⇒density) | **PRESERVED** |
| No new broad framework invented | **ESTABLISHED** (53% not refuted; route improved) |
| Exact rationals / no OPL | **ESTABLISHED** |

---

## End-of-session inventory

### Assignment verdicts

| Ass | Verdict |
|---|---|
| 1 maxdeg-2 HS base | **ESTABLISHED** |
| 2 deficit | **ESTABLISHED** |
| 3 DRC1 | Core **ESTABLISHED**; close **INCOMPLETE** |
| 4 OT flex | Arith **ESTABLISHED**; close **INCOMPLETE** |
| 5 residual slack ban | **ESTABLISHED** |
| 6 combined \(G\) | Formula **ESTABLISHED**; catalog **INCOMPLETE** |
| 7 HY identity | Identity **ESTABLISHED**; forcing **INCOMPLETE** |
| 8 CE search | Abstract F7 **ESTABLISHED**; realizable absent in range |
| 9 A/B/C/D | **D only** |

### Established this phase

- All linear \(\Delta\le 2\) obey \(300\tau\le 88n+53m\) via HS (5).
- Connected \(\Delta\le 2\), \(m\ge 2\Rightarrow\) slack \(>52\); residual ban in \(H-v\).
- Deficit band \(1\le D\le 53\); DRC1; no 3-deg3 edge in min CE.
- Combined credit with residual redundancy \(q\).
- Identity \(17D=4n-m-300J\).
- Narrowed irreducible form + named missing theorem.
- Abstract F7 is a weighted CE but not AP-realizable.

### Failed / refuted claims

- None newly REFUTED as mathematical statements of the 53% conjecture.
- “Maxdeg-2 only needs paths/cycles” superseded (incomplete method, not a false theorem).
- Did **not** produce a realizable weighted CE (Ass9 C fails).
- Did **not** certify universal 53% or \(>9001/17000\) (A/B fail).

### Gaps

- Irreducible subcubic closure (blocks B).
- Linear HY slack (blocks A via slack route).
- Full Ass6 gadget realizability.
- Reweighted \(h\) definition.
- Viz / self-similar credit studies (deferred per mission).

### Theory / status / audits created or updated

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase18-session-report.md` | This report |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/maximum_degree_two_base.md` | Ass1+5 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/weighted_deficit.md` | Ass2 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/deletion_resilient_criticality.md` | Ass3 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/optimal_transversal_flexibility.md` | Ass4 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/combined_weighted_reductions.md` | Ass6 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/subcubic_reduction.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/subcubic_irreducible_closure.md` | Ass9 D |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/henning_yeo_stability.md` | Ass7 update |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PROOF_DEPENDENCIES.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/RESEARCH_STATUS.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/RESEARCH_LOG.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/HUMAN_QUESTIONS.md` | Updated |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass1-maxdeg2-audit.md` | Ass1+5 audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-drc1-audit.md` | Ass3 audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass2-deficit-audit.md` | Ass2 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass4-ot-flex-audit.md` | Ass4 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass6-combined-audit.md` | Ass6 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass7-hy-audit.md` | Ass7 |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass8-ce-search.md` | Ass8 |

### Next steps

1. Close the named irreducible-closure conjecture (priority: DRC + Ass6 unavoidable reductions).  
2. Seek Ass4/OT-flex forced violations with criticality.  
3. Pursue linear \(3p+J=\Omega(n)\) only if it yields a certified constant \(>9001/17000\).  
4. Continue deferring viz / self-similar credit-carrier studies.

### Actual numerical lower bound achieved

**None newly certified.** Conditional pathway to \(53/100\) narrowed but not closed; Ass9 = **D**.
