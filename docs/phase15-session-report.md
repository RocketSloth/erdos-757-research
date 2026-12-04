# Phase XV — Optimal Transversal Exchanges and Matching Resilience

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)

Phase XIV: grouping ≡ τ, matching deficiency ≤⌊p/2⌋, residual live-anchor bounds, critical↔opt-singleton, and S_K one Q-credit/9 verts are established; universal Q≥n/9 still open. OL-46/47 remain `INCOMPLETE`.

## Layman’s summary

A minimum Sidon transversal must “own” at least one private bolt per chosen number. If two owners each have a unique private bolt through the same outsider, swapping them for that outsider fails — so another bolt through both owners is forced. Counting those forced bolts plus weak-Sidon forbids too many owners sharing one outsider. Separately, with only two anchors, deleting a few conflicts still leaves almost-perfect matchings.

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Private-edge exchange EX1 | **ESTABLISHED** (naive form **REFUTED**) |
| 2 | Exchange multiplicity EX2 (k≤4) | **ESTABLISHED** |
| 3 | Sharp k=4 construction | **ESTABLISHED** (sharp WS/(4,5); min-CE **incompatible**) |
| 4 | Quantitative exchange inequalities | **ESTABLISHED** (QI.1–4/Δ/EX2/rigid4); uniform Q **INCOMPLETE** |
| 5 | Two-anchor matching resilience MR1–3 | **ESTABLISHED** |
| 6 | Full-star packing / p_live | **ESTABLISHED** (universal \(Q\)-density **INCOMPLETE**) |
| 7 | Phase XIV A_base d_res correction | **ESTABLISHED** (witness clarified; theorems unchanged) |
| 8 | Universal Q lower bound from EX/QI/MR/FS | **INCOMPLETE** (toolkit paths **REFUTED**; obstruction recorded) |

*Append verdicts below. End every batch with an End-of-session inventory.*

---

## Ass1 — Private-edge exchange EX1 (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-private-edge-exchange-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass1-ass3-private-edge-exchange.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass1_ass3_private_edge_exchange.py`

### Layman

A minimum transversal’s owners each keep at least one private bolt. If two owners each have exactly one private bolt and both bolts go through the same outsider, swapping the two owners for that outsider fails — forcing another bolt through both owners. Without the “exactly one” hypothesis the swap can fail for a different reason, with no both-owners bolt. Private bolts are not freely assigned grouping clumps.

### Verdicts

| Claim | Status |
|---|---|
| Unique-private owners sharing outsider \(x\) force a \(cd\)-edge | **ESTABLISHED** |
| Many singleton-private verts sharing \(x\) ⇒ pairwise forced edges | **ESTABLISHED** |
| Same claim without unique-private | **REFUTED** (seed \(O\); 59 witnesses) |
| Private edges ≠ arbitrary grouping assignment | **ESTABLISHED** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store Phase XIV Ass1–2/Ass5; exact `Fraction` only; no OPL.

---

## Ass2 — Exchange multiplicity EX2 (\(k_x\le 4\)) (2026-12-02)

**Detail / cert / verifier:** same as Ass1.

### Layman

Among unique-private owners sharing one outsider, mark a link when the forced both-owners bolt has its midpoint outside the owner set. That link-graph has no triangles or 4-cycles. Six owners overcount; five collapses to a forbidden 5-cycle. So at most four owners share one outsider.

### Verdicts

| Claim | Status |
|---|---|
| Outside-midpoint graph \(J\) has girth \(\ge 5\) | **ESTABLISHED** |
| \(\lvert E(J)\rvert\ge\binom{k}{2}-k\) | **ESTABLISHED** |
| \(k=6\) counting contradiction | **ESTABLISHED** |
| \(k=5\) ⇒ \(J\cong C_5\) ⇒ WS collision | **ESTABLISHED** |
| \(k>5\) reduces to a 5-subset (or 6-subset) | **ESTABLISHED** |
| \(k_x\le 4\) | **ESTABLISHED** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(\binom{6}{2}-6=9=e(K_{3,3})\); \(K_{3,3}\) has \(C_4\). \(\binom{5}{2}-5=5=e(C_5)\).

**Independence:** Ass1 + MidInj/WS vector sums; exact `Fraction`; no OPL.

---

## Ass3 — Sharp \(k=4\) construction (2026-12-02)

**Detail / cert / verifier:** same as Ass1.

### Layman

Four owners sharing one outsider is possible: a 15-point set with ten AP-bolts is weak Sidon and \((4,5)\), needs four hits, and realizes \(k_x=4\). Its outside-midpoint graph is a path of length three. Capacity \(11/15\) is far above a \(5/9\) counterexample, so the exchange bound is sharp but not a min CE.

### Verdicts

| Claim | Status |
|---|---|
| Host \(A_{15}\): \(n=15,m=10\), WS, linear, MidInj, \(\tau=4,\alpha=11\) | **ESTABLISHED** |
| \(A_{15}\) is \((4,5)\) | **ESTABLISHED** |
| \(k_x=4\) on \(T=\{206,494,518,646\}\), outsider \(412\) | **ESTABLISHED** |
| \(J\) is a 4-vertex tree (path); not \(C_5\) | **ESTABLISHED** |
| Symbolic 5D coeffs + projection \(t=(-6,-5,-3,6,1)\) | **ESTABLISHED** |
| EX2 sharp for WS and for \((4,5)\) | **ESTABLISHED** |
| Compatible with min CE | **REFUTED** (\(\alpha=11>g(15)-1=8\); \(p=5\)) |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(p=5\), \(Q=5+10-8=7\), \(\alpha=(15+7)/2=11\); \(g(15)=9\).

**Host.** \(A_{15}=\{0,206,330,350,362,390,412,465,470,494,518,529,570,646,1086\}\).

**Independence:** Ass1–2; exact `Fraction`; no OPL.

---

## Ass4 — Quantitative exchange inequalities (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-exchange-inequalities-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass4-exchange-inequalities.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass4_exchange_inequalities.py`

### Layman

Each chosen number in a smallest hitting set owns private bolts; those with exactly one private bolt are the exchange pieces. Twice that private count equals the sum of outsider-shares; double-private owners pad the private total; two- and three-hit bolts fill the rest. Shared outsiders force owner–owner bolts (EX1), and degree \(\le 4\) caps any outsider at four such owners. Spreading private bolts so no two owners share an outsider meets every count, and the self-similar tower already sits at one \(Q\)-credit per nine vertices — so these inequalities do not push a uniform density past constructions.

### Verdicts

| Claim | Status |
|---|---|
| QI.1: \(\sum_x k_x=2\|P\|\) | **ESTABLISHED** |
| QI.3: \(e_1\ge 2\|C\|-\|P\|\) | **ESTABLISHED** |
| QI.4: \(e_2+e_3\le m-2\|C\|+\|P\|\) | **ESTABLISHED** |
| QI.Δ: \(\Delta\le 4\Rightarrow k_x\le 4\) | **ESTABLISHED** |
| QI.2: \(\sum\binom{k_x}{2}\le e_2\) | **ESTABLISHED** (EX1 prior; re-synced Ass8) |
| EX2 beyond \(\Delta\le 4\); rigid \(k_x=4\) | **ESTABLISHED** (Ass2–3 priors; re-synced Ass8) |
| Multi-vertex exchange bookkeeping | **ESTABLISHED** (no new \(Q\)-floor) |
| Max/min \(\|P\|\): \(A_{\mathrm{base}}\) \(s\in[2,6]\); \(O\) \(s\in[0,3]\) | **ESTABLISHED** |
| Uniform \(Q\ge n/9\) / beat \(9001/17000\) from QI alone | **INCOMPLETE** (obstruction: all \(k_x\le 1\) + \(S_K\to 1/9\); gap \(1/9-501/8500=3991/76500\)) |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(B-s=\sum k_x(k_x-2)/2\); min \(-s\) at all \(k_x=1\). On \(p=2\): \(\alpha\ge(n+2+B-s)/2\) (QI.2); needs \(B-s\ge(n-18)/9\) for \(5/9\).

**Finite.** \(A_{\mathrm{base}}\) \(201\) EX1-pairs, \(O\) \(9\), \(80\) affines, random linear \((4,5)\) at \(n\le 11\): \(0\) EX1/QI.2 failures; \(k_{\max}\le 2\) on named seeds.

**Independence:** store Ass1–3 + Ass2/Ass5/Ass6 priors; exact integers/`Fraction`; no OPL.  
**Dependence (re-synced Ass8):** `internal/phase15-private-edge-exchange-audit.md` landed; QI.2 / EX2 / rigid4 promoted **ESTABLISHED**.

---

## Ass5 — Two-anchor matching resilience MR1–MR3 (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-matching-resilience-audit.md`  
**Statements:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-mr-statements.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass5-matching-resilience.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass5_matching_resilience.py`

### Layman

With only two free hinges, pairing up touching AP-bolts is almost perfect. Odd bolt-count: delete any one bolt and the rest pair perfectly (factor-critical). Even bolt-count: delete any two and you still get a perfect pairing, unless the leftovers split into exactly two odd clumps — the only Tutte barrier the hinge budget allows. And every “two bolts meet at a private deg-2 number” edge sits inside some perfect pairing.

### Verdicts

| Claim | Status |
|---|---|
| MR1: \(p=2\), \(m\) odd ⇒ single deletion leaves a PM | **ESTABLISHED** |
| MR2: \(p=2\), \(m\) even ⇒ two-deletion PM unless exactly two odd comps | **ESTABLISHED** |
| MR3: deg-2-labeled \(G\)-adjacency in some PM (\(m\) even); residual \(p_{\mathrm{live}}\le 3\) | **ESTABLISHED** |
| Factor-critical when \(p=2\), \(m\) odd | **ESTABLISHED** |
| Sole TB witness for two-deletion def\(=2\): \(U=\emptyset\), two odd comps | **ESTABLISHED** |
| Barrier attained on linear MidInj / \((4,5)\) | **INCOMPLETE** (not required; \(A_{\mathrm{base}}\)/Pasch: 0 barriers) |
| Ass4 \(A_{\mathrm{base}}\) \(d_{\mathrm{res}}=3\), \(p_{\mathrm{live}}=6\) vs \(p=2\) | **FLAGGED** (Ass7 already resolved: \(t=3\)) |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** MR1: \(p_{\mathrm{live}}=3-n_{\mathrm{iso}}\le 3\); def even ≤1 ⇒ 0. MR2: \(p_{\mathrm{live}}=4-n_{\mathrm{iso}}\le 4\); def ∈ {0,2}; def=2 ⇒ \(U=\emptyset\), odd=2, \(c=2\). MR3: deg-2 label isolated ⇒ \(n_{\mathrm{iso}}\ge 1\) ⇒ \(p_{\mathrm{live}}\le 3\).

**Finite.** \(O\) factor-critical (\(m=9\)); \(A_{\mathrm{base}}\) all 66 two-deletions PM; Pasch all 6 PM; \(A_{\mathrm{base}}\) 7 deg-2 labels extendable.

**Independence:** store Ass3–Ass4 + kickoff statements; exact integers; no OPL.

---

## Ass7 — A_base residual deficiency witness correction (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-abase-residual-correction.md`  
**Cert (patched):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass4-residual-matching.json`  
**Verifier (patched):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass4_residual_matching.py`  
**Phase XIV Ass4 note:** patched in `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`

### Layman

The scary “three leftover bolts vs only two free hinges” example was scooping out **three** clumps, not one. After recounting hinges on the leftovers you still have six free hinges, so three leftovers is legal. One clump never breaks the old half-of-two rule on this set.

### Verdicts

| Claim | Status |
|---|---|
| Apparent \(p_{\mathrm{live}}=6\) vs “one triple ⇒ \(p_{\mathrm{live}}\le 5\)” paradox | **RESOLVED** (more deletions: \(t=3\)) |
| Wrong \(p_{\mathrm{live}}\) on Ass4 witness | **REJECTED** (\(2+9-5=6\)) |
| \(d_{\mathrm{res}}=3\) impossible under Ass3 | **REJECTED** (\(\le\lfloor 6/2\rfloor\)) |
| Ass3 MD / Ass4 RM theorems | **PRESERVED** (not reopened) |
| Blind \(\lfloor p/2\rfloor\) refute (RM.3) | **PRESERVED REFUTED** |
| Single size-3 packing on \(A_{\mathrm{base}}\) refutes blind bound | **false** (0/10; \(p_{\mathrm{live}}\le 5\)) |
| Full deg-4 star alternate blind witness | **ESTABLISHED** (\(d_{\mathrm{res}}=2\), \(p_{\mathrm{live}}=5\)) |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store Ass3–Ass4 only; exact integers; no OPL.

### Ass8 leftovers noted (no reopen)

Phase XIV Ass8 still-open only: all-depth \(S_K\) twin \(P/n\to 0\); RH \(h\) definition; universal \(Q\)-density; dual viz deferred. ESTABLISHED Ass8 rows untouched.

---

## Ass6 — Full-star packing / \(p_{\mathrm{live}}=p+2t+3u-z\) (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-full-star-packing-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass6-full-star-packing.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass6_full_star_packing.py`

### Layman

Scoop out entire three- or four-bolt stars that share one number; those centers go dark. Count extra darkened numbers \(z\). Leftover hinges are \(p+2t+3u-z\), and Sidon credit is at least \(\lceil(p+u+z)/2\rceil\). More extra dark numbers raise the floor. With two hinges, one full four-bolt star already guarantees credit \(2\). No universal density constant from hoping such scoops exist everywhere.

### Verdicts

| Claim | Status |
|---|---|
| FS.1: full deg-3/4 stars isolate centers | **ESTABLISHED** |
| FS.2: \(p_{\mathrm{live}}=p+2t+3u-z\) | **ESTABLISHED** |
| FS.3: \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\Rightarrow Q\ge\lceil(p+u+z)/2\rceil\) | **ESTABLISHED** |
| FS.4: maximize \(z\) / residual connectivity | **ESTABLISHED** |
| FS.5: \(p=2\), full deg-4 \(\Rightarrow Q\ge 2\) | **ESTABLISHED** |
| FS.6: MidInj Tutte configs at \(p_{\mathrm{live}}\le 5\) | **ESTABLISHED** |
| FS.7: AP forbids \(U=1\), odd\(=3\) at \(p_{\mathrm{live}}=5\) | **INCOMPLETE** |
| FS.8: multi-star extensions | **ESTABLISHED** |
| FS.9: conditional quantitative grouping credit | **ESTABLISHED** |
| FS.10: universal \(Q\ge n/9\) from Ass6 alone | **INCOMPLETE** (not claimed) |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(x-\lfloor y/2\rfloor=\lceil(2x-y)/2\rceil\) with \(x=p+t+2u\), \(y=p+2t+3u-z\) ⇒ \(Q\ge\lceil(p+u+z)/2\rceil\). Equality when \(d_{\mathrm{res}}=\lfloor p_{\mathrm{live}}/2\rfloor\).

**Finite.** \(A_{\mathrm{base}}\): \(15\) packings, \(\max z=1\), \(Q=2=Q_{\mathrm{opt}}\); full deg-4 sharp at \(p_{\mathrm{live}}=5\). \(O\): \(9\) packings, \(\max z=3\), \(Q=3=Q_{\mathrm{opt}}\). Pasch/SMALL: no full stars.

**Independence:** store Ass3–Ass5 + Ass7; exact integers; no OPL.

---

## End-of-session inventory (Ass5 + Ass7 + Ass6 full-star packing, 2026-12-02, America/Chicago)

### Established this batch

| Item | Verdict | Primary paths |
|---|---|---|
| Ass5 MR1–MR3 | **ESTABLISHED** (factor-critical / Tutte barrier / deg-2 extendable) | `internal/phase15-matching-resilience-audit.md` |
| Ass5 statements | kickoff verbatim | `internal/phase15-mr-statements.md` |
| Ass5 cert/verifier | named hosts + Ass7 flag | `data/certificates/phase15-ass5-matching-resilience.json`, `scripts/verify_phase15_ass5_matching_resilience.py` |
| Ass7 witness paradox resolution | **more deletions (\(t=3\))**; not wrong \(p_{\mathrm{live}}\); not Ass3-impossible | `internal/phase15-abase-residual-correction.md` |
| Ass4 RM theorems | **PRESERVED ESTABLISHED** / RM.3 **REFUTED** | Phase XIV Ass4 audit (unchanged file) |
| Ass7 cert/script witness clarification | **patched** | `data/certificates/phase14-ass4-residual-matching.json`, `scripts/verify_phase14_ass4_residual_matching.py` |
| Ass6 FS.1–FS.6, FS.8–FS.9 | **ESTABLISHED** (full-star \(p_{\mathrm{live}}\) / \(Q\) floor / \(p=2\) / Tutte≤5 / multi-star) | `internal/phase15-full-star-packing-audit.md` |
| Ass6 cert/verifier | named + MidInj barrier table | `data/certificates/phase15-ass6-full-star-packing.json`, `scripts/verify_phase15_ass6_full_star_packing.py` |

### Also done

- Ass5: Ass4 \(A_{\mathrm{base}}\) \(d_{\mathrm{res}}=3\), \(p_{\mathrm{live}}=6\) vs \(p=2\) glanced and cross-linked to Ass7 (\(t=3\) already resolved).
- Phase XIV Ass4 finite note patched for \(t=3\) wording.
- Full-star alternate blind witness + single-\(t=1\) non-refute scan added to Ass4 cert.
- Ass8 leftovers listed only (no claim reopen).
- Ass6: refused universal \(Q\)-density from conditional packing (FS.10 **INCOMPLETE**); AP triple-odd forbid at \(p_{\mathrm{live}}=5\) left open (FS.7).

### Still open

- Universal \(Q\ge n/9\) / \(Q/n\ge 501/8500+\delta\) (**INCOMPLETE**; Ass8 obstruction below).
- OL-46/47 (**INCOMPLETE**).
- MR2 barrier attainability on linear MidInj / \((4,5)\) (**INCOMPLETE**; not required).
- Ass6 FS.7 AP exclusion of MidInj \(U=1\) odd\(=3\) at \(p_{\mathrm{live}}=5\) (**INCOMPLETE**).
- Phase XIV Ass8 structural \(q_{\max}(S_K)=o(n)\); RH \(h\) definition (**INCOMPLETE**).

---

## End-of-session inventory (Ass1–3 private-edge exchange, 2026-12-02, America/Chicago)

### Established this batch

| Item | Verdict | Primary paths |
|---|---|---|
| Ass1 EX1 unique-private exchange | **ESTABLISHED**; naive **REFUTED** | `internal/phase15-private-edge-exchange-audit.md` |
| Ass1 private vs grouping assignment | **ESTABLISHED** | same |
| Ass2 EX2 \(k_x\le 4\) via \(J\) girth / \(C_5\) / counting | **ESTABLISHED** | same |
| Ass3 sharp 15-point \(k=4\) host (WS + \((4,5)\)) | **ESTABLISHED**; min-CE **incompatible** | same |

### Also done

- Cert: `data/certificates/phase15-ass1-ass3-private-edge-exchange.json`
- Verifier: `scripts/verify_phase15_ass1_ass3_private_edge_exchange.py`
- Ass1–3 sections appended above; Ass4 dependence note updated.

### Still open (at Ass1–3 close; resolved later this session)

- Ass4 QI.2 / rigid-\(k\) promotion — **done** in Ass8 re-sync.
- Ass8 universal \(Q\) — **audited**; toolkit paths **REFUTED**; bound **INCOMPLETE**.
- Universal \(Q\ge n/9\) (**INCOMPLETE**).
- OL-46/47 (**INCOMPLETE**).

---

## End-of-session inventory (Ass4 quantitative exchange inequalities, 2026-12-02, America/Chicago)

### Established this batch

| Item | Verdict | Primary paths |
|---|---|---|
| Ass4 QI.1 / QI.3 / QI.4 handshaking | **ESTABLISHED** | `internal/phase15-exchange-inequalities-audit.md` |
| Ass4 QI.Δ (\(k_x\le 4\) from \(\Delta\le 4\)) | **ESTABLISHED** | same |
| Ass4 QI.2 binom injection | **ESTABLISHED** (re-synced Ass8; was CONDITIONAL) | same |
| Ass4 EX2-beyond-Δ / rigid \(k=4\) | **ESTABLISHED** (re-synced Ass8) | Ass2–3 priors |
| Ass4 multi-vertex + max/min \(\|P\|\) | **ESTABLISHED** (structure / census) | same |
| Ass4 uniform \(Q\) from QI alone | **INCOMPLETE** (obstruction recorded) | same |
| Ass4 cert/verifier | named + affine + random linear \((4,5)\) | `data/certificates/phase15-ass4-exchange-inequalities.json`, `scripts/verify_phase15_ass4_exchange_inequalities.py` |

### Also done

- Original write: EX1/EX2 audit absent; QI.2 CONDITIONAL.
- Ass8 re-sync: EX1/EX2/Ass3 landed ⇒ QI.2 / EX2 / rigid4 promoted.
- Exact obstruction gap \(1/9-501/8500=3991/76500\); worst-case \(B-s=-s\).
- OL-46/47 preserved `INCOMPLETE`.

### Still open

- Universal \(Q\ge n/9\) / \(Q/n\ge 501/8500+\delta\) (**INCOMPLETE**; Ass8 obstruction).
- OL-46/47 (**INCOMPLETE**).

---

## Ass8 — Universal \(Q\) lower bound from EX / QI / MR / full-star (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-universal-q-bound-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass8-universal-q-bound.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass8_universal_q_bound.py`

### Layman

Exchange lemmas, matching resilience, and full-star scoops do not push every host past the self-similar tower. That tower gains exactly one Sidon credit per nine new numbers and slides toward one-ninth credit per vertex. Spreading private bolts so no two owners share an outsider is still allowed, and without forced star-scoops the credit floor stays a constant — so no universal density upgrade from this toolkit.

### Verdicts

| Claim | Status |
|---|---|
| Ass4 QI.2 / EX2 / rigid4 promotion | **ESTABLISHED** (re-sync) |
| EX+QI ⇒ \(Q\ge n/9\) or \(Q/n\ge 501/8500+\varepsilon\) | **REFUTED** (spread \(k_x\le 1\) feasible; \(B-s=-s\)) |
| MR1–3 ⇒ same | **REFUTED** (constant floor \(Q\ge 1\) on \(p=2\)) |
| FS.1–9 ⇒ same | **REFUTED** (floors conditional; Pasch empty) |
| Combined EX/QI/MR/FS ⇒ same | **REFUTED** |
| Exchange-critical ⇒ universal one-credit/9 | **REFUTED** (EX does not force \(k_x\ge 2\)) |
| \(S_K\) one-credit/9 asymptotic wall | **ESTABLISHED** (\(Q/n\to 1/9\); excess \(16/(9(11+9K))\)) |
| Gap \(1/9-501/8500=3991/76500\) | **ESTABLISHED** |
| Improved universal constant | **NOT CLAIMED** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(S_K\): \(n=11+9K\), \(Q=3+K\), \(Q/n=(3+K)/(11+9K)=1/9+16/(9(11+9K))\). Gap \(3991/76500\). On \(p=2\), QI needs \(B-s\ge(n-18)/9\) for \(5/9\); spread gives \(\le 0\).

**Obstruction (not “searched and failed”).** Toolkit inequalities are satisfied by (i) spread private edges, (ii) empty/sparse star packings, and (iii) every \(S_K\); hence they cannot force linear \(Q\)-density above the construction wall \(1/9\).

**Independence:** store Ass1–7 + Phase XIV Ass6 census; exact `Fraction`; no OPL.

---

## End-of-session inventory (Ass8 + QI.2 promotion + Phase XV Ass1–8 close, 2026-12-02, America/Chicago)

### Established / closed this batch

| Item | Verdict | Primary paths |
|---|---|---|
| Ass4 QI.2 unconditional | **ESTABLISHED** | `internal/phase15-exchange-inequalities-audit.md` (header re-sync) |
| Ass4 QI.EX2 / rigid4 | **ESTABLISHED** | same + Ass2–3 |
| Ass4 cert/script claims re-sync | **ESTABLISHED** | `data/certificates/phase15-ass4-exchange-inequalities.json`, `scripts/verify_phase15_ass4_exchange_inequalities.py` |
| Ass8 toolkit ⇒ universal \(Q\ge n/9\) / margin | **REFUTED** (obstruction) | `internal/phase15-universal-q-bound-audit.md` |
| Ass8 exchange-critical one-credit/9 | **REFUTED** | same |
| Ass8 \(S_K\) wall + gap \(3991/76500\) | **ESTABLISHED** | same + Phase XIV census |
| Ass8 cert/verifier | written | `data/certificates/phase15-ass8-universal-q-bound.json`, `scripts/verify_phase15_ass8_universal_q_bound.py` |

### Phase XV Ass1–8 full ledger

| Ass | Topic | Verdict |
|---|---|---|
| 1 | EX1 unique-private exchange | **ESTABLISHED**; naive **REFUTED** |
| 2 | EX2 \(k_x\le 4\) | **ESTABLISHED** |
| 3 | Sharp \(k=4\) host \(A_{15}\) | **ESTABLISHED**; min-CE **incompatible** |
| 4 | QI.1–4 / Δ / EX2 / rigid4 | **ESTABLISHED**; uniform \(Q\) **INCOMPLETE** |
| 5 | MR1–MR3 | **ESTABLISHED**; barrier attainability **INCOMPLETE** (optional) |
| 6 | Full-star FS.1–6,8–9 | **ESTABLISHED**; FS.7 / FS.10 **INCOMPLETE** |
| 7 | \(A_{\mathrm{base}}\) \(d_{\mathrm{res}}\) witness | **ESTABLISHED** (paradox resolved; theorems preserved) |
| 8 | Universal \(Q\) from EX/QI/MR/FS | **INCOMPLETE**; toolkit paths **REFUTED** |

### Primary audit paths

| Ass | Audit |
|---|---|
| 1–3 | `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-private-edge-exchange-audit.md` |
| 4 | `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-exchange-inequalities-audit.md` |
| 5 | `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-matching-resilience-audit.md` |
| 6 | `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-full-star-packing-audit.md` |
| 7 | `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-abase-residual-correction.md` |
| 8 | `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-universal-q-bound-audit.md` |

### Still open after Phase XV

- Universal \(Q\ge n/9\) / \(Q/n\ge 501/8500+\delta\) (**INCOMPLETE**; needs structure beyond EX/QI/MR/FS).
- OL-46/47 (**INCOMPLETE**).
- Ass5 MR2 barrier on linear MidInj / \((4,5)\) (**INCOMPLETE**; not required).
- Ass6 FS.7 AP exclusion of MidInj \(U=1\), odd\(=3\) at \(p_{\mathrm{live}}=5\) (**INCOMPLETE**).
- Phase XIV Ass8 structural \(q_{\max}(S_K)=o(n)\); RH \(h\) definition (**INCOMPLETE**).

