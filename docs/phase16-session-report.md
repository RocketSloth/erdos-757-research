# Phase XVI — Ordered Optimal Transversals and Midpoint Credit

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Worker:** `bc-dc975ea2-230a-532b-936c-c2001a607044` (OL-83)

Phase XV left EX1/EX2 (\(k_x\le 4\)), QI, MR, FS established and universal \(Q\)-density from that toolkit **REFUTED** as a method. Phase XVI orders max-weight transversals, tightens multiplicity to \(3\), builds private forests and the MC1 credit identity, and shows MC1 alone still cannot clear the \(S_K\) wall. OL-46/47 remain `INCOMPLETE`.

## Layman’s summary

Among smallest Sidon hitting sets, prefer the one whose chosen numbers add up highest. Each chosen number’s private AP-bolt can be swapped for either outsider on that bolt, so the heaviest choice forces every single-private owner to be the **largest** bolt endpoint. That ordering forbids four such owners from sharing one outsider (the five-point core would need a 5-cycle where the outsider has degree ≥3). Three sharers is sharp — a concrete 10-point set does it. Private bolts then form a degree-≤3 forest on the unchosen points. Counting private midpoints among the unchosen rewrites Sidon credit \(Q\) as anchors + two-hit midpoints + surplus — bookkeeping, not a density theorem. The self-similar tower still sits at one credit per nine vertices.

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | OT1 Ordered optimal transversal | **ESTABLISHED** (arbitrary transversals **not** claimed) |
| 2 | OT2 Strengthened exchange multiplicity \(k_x\le 3\) | **ESTABLISHED** |
| 3 | Sharpness at three (\(A_{10}\)) | **ESTABLISHED**; min-CE **incompatible**; A15 \(k=4\) **preserved** |
| 4 | OT3 Private forest | **ESTABLISHED** |
| 5 | MC1 Midpoint credit identity | **ESTABLISHED**; density upgrade **NOT CLAIMED** |
| 6 | Zero-surplus owners Type S/D | **ESTABLISHED** |
| 7 | Weighted exchanges | **ESTABLISHED** (local); density use **INCOMPLETE** |
| 8 | Universal bound chase | MC1⇒density **REFUTED**; charging past wall **INCOMPLETE** |
| 9 | Integrity | **ESTABLISHED** (priors preserved) |

---

## Ass1 — OT1 Ordered optimal transversal

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md`  
**Lemma:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/ordered_optimal_transversals.md`  
**Cert / verifier:** `data/certificates/phase16-ot-mc1.json`, `scripts/verify_phase16_ot_mc1.py`

### Layman

Heaviest smallest hitting set ⇒ each single-private owner is the largest point on its private bolt. Lightest ⇒ smallest. Other smallest hitting sets can break both rules.

### Verdicts

| Claim | Status |
|---|---|
| Max-weight ⇒ owner \(>\) both private outsiders | **ESTABLISHED** |
| Min-weight dual | **ESTABLISHED** |
| Arbitrary min transversals obey OT1 | **REFUTED** as a claim (A15 \(k=4\) witness; owner mid) |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store only; exact rationals; no OPL.

---

## Ass2 — OT2 Strengthened exchange multiplicity

**Detail / cert / lemma:** same audit; `theory/lemmas/ordered_exchange_multiplicity.md`

### Layman

With the largest-endpoint rule, four single-private owners cannot share one outsider. Three can.

### Five-core vs Phase XV \(J\)

| Graph | Vertices | Bound |
|---|---|---|
| Phase XV \(J\) | owners only | \(k_x\le 4\) (any essential \(T\)) |
| Phase XVI \(J_5\) | \(\{x\}\cup\) four owners | forces \(k_x\le 3\) under OT1 |

### Verdicts

| Claim | Status |
|---|---|
| \(J_5\): \(\lvert E\rvert\ge 5\), girth \(\ge 5\) ⇒ \(C_5\) | **ESTABLISHED** |
| OT1 ⇒ \(\deg_{J_5}(x)\ge 3\) contradiction | **ESTABLISHED** |
| Max-weight \(k_x\le 3\) | **ESTABLISHED** |
| Same bound without weight opt | **NOT CLAIMED** (false; A15) |

---

## Ass3 — Sharpness at three

### Host \(A_{10}\)

\[
A_{10}=\{0,547,601,636,986,1094,1132,1202,1272,1450\}
\]
APs: \((0,547,1094)\), \((0,601,1202)\), \((0,636,1272)\), \((986,1094,1202)\), \((1094,1272,1450)\), \((1132,1202,1272)\).

### Verdicts

| Claim | Status |
|---|---|
| \(n=10,m=6\), 45 unique pair sums, linear, MidInj, \((4,5)\) | **ESTABLISHED** |
| \(\tau=3\), \(\alpha=7\), exactly 10 min transversals | **ESTABLISHED** |
| Unique max-weight \(C=\{1094,1202,1272\}\); all singleton-private through \(0\); \(k_0=3\) | **ESTABLISHED** |
| \(A_{10}\) is a min CE | **REFUTED** (\(\alpha/n=7/10\gg 5/9\)) |
| Local \(k_x=3\) banned in every CE | **NOT CLAIMED** |
| Phase XV \(A_{15}\) multiplicity-four preserved on non-max-weight \(T\) | **ESTABLISHED** |

**Exact arith.** \(Q=n-2\tau=4\); \(\alpha=(n+Q)/2=7\).

---

## Ass4 — OT3 Private forest

**Lemma:** `theory/lemmas/private_forest_structure.md`

### Layman

Single-private bolts draw a forest on unchosen points, arrows small→large, max degree ≤3.

### Verdicts

| Claim | Status |
|---|---|
| Larger endpoint = midpoint; indegree ≤1; undirected forest | **ESTABLISHED** |
| \(\Delta\le 3\) | **ESTABLISHED** |
| Deg-3 root on \(A_{10}\) at \(0\) | **ESTABLISHED** |
| Forest ⇒ universal \(Q\)-density | **INCOMPLETE** (not claimed) |

---

## Ass5 — MC1 Midpoint credit

**Lemma:** `theory/lemmas/midpoint_credit_identity.md`

### Layman

Private midpoints among the unchosen, plus leftover anchors and two-hit midpoints, exactly equal Sidon credit \(Q\).

### Verdicts

| Claim | Status |
|---|---|
| \(r(c)\ge 1\) under max-weight; injection \(C\to I\) | **ESTABLISHED** |
| \(Q=p_I+e_{2,I}+E\) | **ESTABLISHED** |
| Identity alone ⇒ stronger bound | **NOT CLAIMED** / obstructed (Ass8) |

**Compare:** \(Q=p+t+2u-d\) (grouping) — twin rewrite of \(n-2\tau\).

**Finite ledgers (max-weight):** \(A_{10}\) \((p_I,e_{2,I},E)=(4,0,0)\); \(A_{\mathrm{base}}\) \((1,0,1)\); \(O\) \((2,0,1)\); \(A_{15}\) \((4,1,2)\).

---

## Ass6 — Zero-surplus owners

**Lemma:** `theory/lemmas/zero_surplus_owners.md`

### Verdicts

| Claim | Status |
|---|---|
| \(E_c=0\) ⇒ Type S or Type D | **ESTABLISHED** |
| \(\ge 3\) privates ⇒ surplus \(\ge 1\) | **ESTABLISHED** |
| \(\#\{c\notin S\cup D\}\le E\le Q\) | **ESTABLISHED** |
| Type D: \(4v=a+b+2y\) | **ESTABLISHED** |
| Every forest path ends at unmatched point | **NOT CLAIMED** |

---

## Ass7 — Weighted exchanges

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-weighted-exchanges-audit.md`  
**Lemma:** `theory/lemmas/weighted_transversal_exchanges.md`

### Verdicts

| Claim | Status |
|---|---|
| \(\{c,d\}\to\{x,w\}\) valid size-\(\tau\) exchange | **ESTABLISHED** |
| Max-weight ⇒ \(c+d\ge x+w\) | **ESTABLISHED** |
| Role inequalities (e.g. \(d\le 2c-x\)) | **ESTABLISHED** |
| Forest-wide density upgrade | **INCOMPLETE** |

**Finite:** all three pairs on \(A_{10}\) max-weight \(C\) verified.

---

## Ass8 — Universal bound chase

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-charging-universal-audit.md`  
**Conjecture doc:** `theory/conjectures/midpoint_credit_charging.md`

### Layman

Sorting credit into three piles does not create credit. The tower still gains one pile-unit per nine points, and which pile gets it changes with depth.

### \(S_K\) MC1 deltas (max-weight)

| Step | \(\Delta Q\) | Carrier |
|---|---|---|
| \(0\to 1\) | +1 | \(e_{2,I}\) |
| \(1\to 2\) | +1 | \(E\) |
| \(2\to 3\) | +1 | \(E\) |

\(p_I\equiv 2\) on these depths. Single-category all-depth carrier **not** proved.

### Verdicts

| Claim | Status |
|---|---|
| MC1 accounting on named hosts + \(S_0..S_3\) | **ESTABLISHED** |
| MC1 ⇒ \(Q\ge n/9\) or margin \(501/8500+\varepsilon\) | **REFUTED** (rewrite + \(S_K\) wall) |
| Uniform ≤9 verts/credit forcing past \(1/9\) | **INCOMPLETE** / blocked by \(S_K\) |
| Single MC1 summand always carries +1 | **REFUTED** at computed depths |
| All-depth carrier identification | **INCOMPLETE** |
| Forest / Type-D / separator charging win | **INCOMPLETE** |

**Gap preserved:** \(1/9-501/8500=3991/76500\).

---

## Ass9 — Integrity

| Item | Status |
|---|---|
| OL-46/47 | **PRESERVED** `INCOMPLETE` |
| Deg-1 gap | **PRESERVED** `INCOMPLETE` |
| Strict 5/9 | **PRESERVED** `INCOMPLETE` |
| XIV/XV failed universal approaches | **PRESERVED** (REFUTED methods / INCOMPLETE bounds) |
| All-depth self-similar audit | **PRESERVED** |
| Reweighted HY \(h\)-definition | **PRESERVED** `INCOMPLETE` |
| REFUTED vs INCOMPLETE hygiene | **OBSERVED** (OT1-for-arbitrary REFUTED as claim; universal from MC1 REFUTED as method; charging past wall INCOMPLETE) |

---

## Established results (Phase XVI)

1. **OT1 / OT1∨** — weight-extremal polarity of singleton-private endpoints.
2. **OT2** — max-weight \(k_x\le 3\), via five-core \(J_5\).
3. **\(A_{10}\)** — sharp OT2 example; full certificate.
4. **OT3** — private forest, \(\Delta\le 3\).
5. **MC1** — \(Q=p_I+e_{2,I}+E\).
6. **Zero-surplus** — Type S/D + harmonic.
7. **Weighted exchange** — validity + \(c+d\ge x+w\) + role bounds.
8. **\(S_K\) MC1 splitting** at depths 0..3 (carrier varies).

## Failed arguments

1. Extend EX2’s \(k\le 4\) downward to all transversals without weight opt — **false** (A15).
2. MC1 identity as a density proof — **REFUTED** (does not increase \(Q\); \(S_K\) wall).
3. “Always \(E\) (or always \(e_{2,I}\)) takes the +1 on \(S_K\)” — **REFUTED** by \(0\to1\) vs later steps.
4. Claiming \(A_{10}\) or \(A_{15}\) local structure impossible in a CE merely because those hosts are not CEs — **rejected** (distinction enforced).

## Unresolved gaps

- Universal \(Q\ge n/9\) / margin past \(501/8500\).
- OL-46/47; deg-1 gap; strict 5/9.
- All-depth MC1 carrier on \(S_K\).
- Forest / weighted-exchange / Type-D charging theorems.
- Outstanding reweighted HY \(h\)-definition.
- Phase XV leftovers: MR2 barrier attainability; FS.7 AP exclusion (optional).

## Next steps

1. Prove or refute an all-depth formula for \((p_I,e_{2,I},E)\) on max-weight \(S_K\).
2. Seek CE-only constraints forcing \(p_I+E\) above the tower pattern (criticality + OT3 branches).
3. Package Type-D harmonics into Phase XI anchor-rank coordinates for rigidity.
4. Do **not** reopen EX2 \(k\le 4\) or Phase XV toolkit obstruction.

---

## End-of-session inventory (Phase XVI Ass1–9, 2026-12-02, America/Chicago)

### Assignment verdicts

| Ass | Verdict | Primary paths |
|---|---|---|
| 1 OT1 | **ESTABLISHED** | `internal/phase16-ot1-ot3-mc1-audit.md`, `theory/lemmas/ordered_optimal_transversals.md` |
| 2 OT2 | **ESTABLISHED** | same audit, `theory/lemmas/ordered_exchange_multiplicity.md` |
| 3 \(A_{10}\) sharp 3 | **ESTABLISHED** | cert + audit; A15 \(k=4\) preserved |
| 4 OT3 forest | **ESTABLISHED** | `theory/lemmas/private_forest_structure.md` |
| 5 MC1 | **ESTABLISHED** | `theory/lemmas/midpoint_credit_identity.md` |
| 6 zero-surplus | **ESTABLISHED** | `theory/lemmas/zero_surplus_owners.md` |
| 7 weighted EX | **ESTABLISHED** / density **INCOMPLETE** | `internal/phase16-weighted-exchanges-audit.md`, `theory/lemmas/weighted_transversal_exchanges.md` |
| 8 charging | density-from-MC1 **REFUTED**; past-wall **INCOMPLETE** | `internal/phase16-charging-universal-audit.md`, `theory/conjectures/midpoint_credit_charging.md` |
| 9 integrity | **ESTABLISHED** | this report + status docs |

### Certificates / scripts

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase16-ot-mc1.json` | Phase XVI master certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase16_ot_mc1.py` | Exact verifier (OT1–3, A10, MC1, S/D, weighted EX, \(S_K\) MC1, integrity) |

### Audits / writeups created

| Path |
|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-weighted-exchanges-audit.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-charging-universal-audit.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase16-session-report.md` |

### Theory promotions (store; no Erdos workspace present)

| Path |
|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/ordered_optimal_transversals.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/ordered_exchange_multiplicity.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/private_forest_structure.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/midpoint_credit_identity.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/zero_surplus_owners.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/weighted_transversal_exchanges.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/midpoint_credit_charging.md` |

### Status docs updated/created

| Path |
|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PROOF_DEPENDENCIES.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/RESEARCH_STATUS.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/RESEARCH_LOG.md` |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/HUMAN_QUESTIONS.md` |

### Directories created

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/lemmas/`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/theory/conjectures/`

### Workspace promotions

None — no Erdos workspace checkout on this VM; theory mirrored under the Project store only.

### Still open after Phase XVI

- Universal \(Q\ge n/9\) / \(Q/n\ge 501/8500+\delta\) (**INCOMPLETE**).
- OL-46/47; deg-1 gap (**INCOMPLETE**).
- All-depth MC1 carrier on \(S_K\); forest/weighted charging theorems (**INCOMPLETE**).
- Reweighted HY \(h\) (**INCOMPLETE**).
