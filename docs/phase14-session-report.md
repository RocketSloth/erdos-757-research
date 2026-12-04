# Phase XIV — Dual Conflict Graphs, Matching Theory, and Efficient Transversals

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)

Phase XIII: edge-critical twins, combined potential, and all-\(K\) self-similar `(4,5)` are established; none beat \(9001/17000\) uniformly. OL-46/47 remain `INCOMPLETE`.

## Layman’s summary

Think of each 3-term AP as a “bolt.” Two bolts are neighbors if they share a number. Packing those neighbors into clumps that all share one number is exactly as hard as finding a minimum Sidon transversal. Matching theory asks how many bolts must be left alone after pairing neighbors, and whether the few free “anchor” numbers limit that leftover.

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Conflict intersection graph \(G=L(H)\) | **ESTABLISHED** |
| 2 | Exact common-vertex grouping ≡ \(\tau\) | **ESTABLISHED** (reformulation; conjecture **not** claimed) |
| 3 | Anchor-controlled matching deficiency \(\le\lfloor p/2\rfloor\) | **ESTABLISHED** |
| 4 | Larger groups + residual matching | **ESTABLISHED** |
| 5 | Criticality ↔ singleton in optimal grouping | **ESTABLISHED** |
| 6 | Constructions comparison | **ESTABLISHED** (census; universal \(Q\)-density **INCOMPLETE**) |
| 7 | Dual geometric / Plotly mode | pending |
| 8 | Phase XIII corrections | **ESTABLISHED** (corrections; all-depth \(S_K\) \(P/n\to0\) **INCOMPLETE**) |
| 9 | Docs / priorities | ongoing |

*Append verdicts below as audits land. End every batch with an End-of-session inventory.*

---

## Ass1 — Conflict intersection graph \(G=L(H)\) (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass1-ass2-grouping.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass1_ass2_grouping.py`

### Layman

Make a new graph whose dots are the AP-bolts, and draw a link whenever two bolts share a number. Linearity makes that shared number unique, so every link has a clean label. A clump of bolts through one common number is a star clump; ordinary pairwise-sharing clumps need not share one number — Pasch already has a triangle of bolts on three different hinges.

### Verdicts

| Claim | Status |
|---|---|
| \(G=L(H)\) well-defined; linearity ⇒ unique intersection labels | **ESTABLISHED** |
| Stars = common-vertex cliques; max size \(\Delta\) | **ESTABLISHED** |
| Ordinary clique ⇏ common-vertex (Pasch \(K_3\); also \(A_{\mathrm{base}}\), \(O\)) | **ESTABLISHED** |
| Midpoint/barycentric data beyond \(p=n-m\) needed for Ass1 | **not used** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store Phase XI linearity / MidInj; exact `Fraction` only; no OPL.

---

## Ass2 — Exact common-vertex grouping ≡ \(\tau\) (2026-12-02)

**Detail:** same audit / cert / verifier as Ass1.

### Layman

Packing every bolt into star clumps is exactly as hard as a minimum Sidon transversal: fewest clumps \(=\tau=n-\alpha\). In the degree-\(\le 4\) band, count clumps by size and read capacity off \(Q=p+t+2u-d\). At an optimal packing the formula \(\alpha=(n+Q)/2\) is exact. Beating \(5/9\) is exactly \(Q\ge n/9\); beating \(9001/17000\) is exactly \(Q/n\ge 501/8500\) (uniform margin \(\varepsilon\) needs \(+2\varepsilon\)). The reformulation does **not** prove those \(Q\)-bounds by itself.

### Verdicts

| Claim | Status |
|---|---|
| Min common-vertex grouping size \(=\tau=n-\alpha\) | **ESTABLISHED** |
| \(\Delta\le 4\): \(m=3t+4u+2b+d\), \(\alpha\ge(n+p+t+2u-d)/2\) | **ESTABLISHED** |
| Optimal grouping ⇒ equality \(\alpha=(n+Q)/2\); \(Q=p+m-2\tau\) invariant | **ESTABLISHED** |
| \(5/9\) ⇔ \(Q\ge n/9\) | **ESTABLISHED** |
| \(\ge 9001/17000\) ⇔ \(Q/n\ge 501/8500\); margin \(+\varepsilon\) ⇔ \(Q/n\ge 501/8500+2\varepsilon\) | **ESTABLISHED** |
| Conjecture / new unconditional constant from reformulation alone | **NOT CLAIMED** |
| Universal \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\) | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(\tfrac12=8500/17000\); \(9001/17000-\tfrac12=501/17000\); \(2\cdot 501/17000=1002/17000=501/8500\); \(9001/17000-9/17=1/17000\); \(9/17-\tfrac12=1/34\).

**Finite exactness.** \(A_{\mathrm{base}}\) \(Q=2\); seed \(O\) \(Q=3\); Pasch \(Q=2\); \(\{0,2,3,6,10\}\) \(Q=3\) — all match \(\alpha=(n+Q)/2\).

**Independence:** store Ass1 + Phase XI–XIII \(\Delta\le 4\) / anchors; exact `Fraction` only; no OPL.

---

## Ass3 — Anchor-controlled matching deficiency (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass3-matching-deficiency.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass3_matching_deficiency.py`

### Layman

Pair up as many touching AP-bolts as you can in the who-touches-whom graph. Leftover unpaired bolts are at most half the free hinges (anchors), rounded down. Tutte–Berge counts leftovers by odd clumps after deletions; MidInj forces every remaining bolt-clump to keep two hinges, so the hinge budget caps the clumps.

### Verdicts

| Claim | Status |
|---|---|
| Realizable MidInj ⇒ edge-components of \(H-U\) have \(n_i-m_i\ge 2\) | **ESTABLISHED** |
| \(2c(G-U)\le p+\lvert U\rvert\); \(\mathrm{odd}(G-U)-\lvert U\rvert\le\lfloor p/2\rfloor\) | **ESTABLISHED** |
| Tutte–Berge ⇒ \(\mathrm{def}(G)=m-2\nu(G)\le\lfloor p/2\rfloor\) | **ESTABLISHED** |
| Isolates of \(H-U\) absent from \(G\); only help budget | **ESTABLISHED** |
| \(p=2\): perfect matching if \(m\) even; deficiency \(1\) if odd | **ESTABLISHED** |
| \(p=2\): deleting one conflict cannot split into two nonempty \(G\)-components | **ESTABLISHED** |
| Bare injective \(\mu\) (no realization) ⇒ same bound | **REFUTED** (Fano MidInj) |
| Deep literature novelty beyond Tutte–Berge + MidInj packaging | **INCOMPLETE** / not asserted |
| Finishes OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **not claimed** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(\mathrm{def}=m-2\nu\); \(\lfloor(p+\lvert U\rvert)/2\rfloor-\lvert U\rvert=\lfloor(p-\lvert U\rvert)/2\rfloor\). Spot checks: \(A_{\mathrm{base}}\) \(m=12,\nu=6,\mathrm{def}=0\); \(O\) \(m=9,\nu=4,\mathrm{def}=1\); Pasch \(m=4,\nu=2,\mathrm{def}=0\).

**Independence:** store Phase XI MidInj / AR; exact integers; no OPL.

---

## Workspace scaffolds created (Phase XIV kickoff)

Created as **CANDIDATE-only** (do not promote without audits) in `/agent/Erdos-757-Research/`:

- `theory/lemmas/conflict_intersection_graph.md`
- `theory/lemmas/common_vertex_grouping.md`
- `theory/lemmas/anchor_matching_deficiency.md`
- `theory/lemmas/residual_matching_packing.md`
- `theory/lemmas/critical_singleton_characterization.md`
- `theory/conjectures/grouping_budget.md`

Ass1–2 store audits have landed (**ESTABLISHED** reformulation; conjecture **not** claimed). Ass3 store audit has landed (**ESTABLISHED**). Ass4 residual matching audit has landed (**ESTABLISHED** package; universal \(Q\)-density **INCOMPLETE**). Ass5 critical-singleton audit has landed (**ESTABLISHED**; full-\(G\) unmatched **REFUTED**). Ass6 construction census has landed (**ESTABLISHED** ledger; universal \(Q\)-density **INCOMPLETE**). Promote workspace lemmas through `critical_singleton_characterization.md` only after toolkit sync; Ass7+ scaffolds stay **CANDIDATE**.

---

## Ass4 — Larger groups + residual matching (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass4-residual-matching.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass4_residual_matching.py`

### Layman

Pack as many 3- and 4-bolt star clumps as you can without reuse. Pair up the leftover bolts; the unpaired leftovers are the residual deficiency. Sidon capacity still reads off \(Q=p+t+2u-d_{\mathrm{res}}\). Recount free hinges on the leftovers after dropping unused numbers — do **not** reuse the original half-anchor bound (already false on \(A_{\mathrm{base}}\)). Bigger packs are not automatically better: leftovers can cancel the gain.

### Verdicts

| Claim | Status |
|---|---|
| \(\alpha\ge(n+p+t+2u-d_{\mathrm{res}})/2\) for any size-3/4 packing | **ESTABLISHED** |
| \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{live}}/2\rfloor\) (\(p_{\mathrm{live}}=n_{\mathrm{live}}-m_{\mathrm{res}}\)) | **ESTABLISHED** |
| Blind \(d_{\mathrm{res}}\le\lfloor p/2\rfloor\) on \(G_{\mathrm{res}}\) | **REFUTED** (\(A_{\mathrm{base}}\) **three** size-3 groups \(t=3\): \(d_{\mathrm{res}}=3>1\); \(p_{\mathrm{live}}=6\)) |
| Naive \(\lfloor(p+3t+4u)/2\rfloor\) valid but can be weaker than live | **ESTABLISHED** |
| \(\max(t+2u-d_{\mathrm{res}})=Q_{\mathrm{opt}}-p=m-2\tau\) | **ESTABLISHED** |
| Empty packing ⇒ \(Q\ge\lceil p/2\rceil\) | **ESTABLISHED** |
| Packing can raise charge (\(O\): \(-1\to +1\)) or not (\(A_{\mathrm{base}}\): all \(0\)) | **ESTABLISHED** |
| \(\lfloor p_{\mathrm{live}}/2\rfloor\) sharp on some packings | **ESTABLISHED** |
| Uniform \(Q\ge n/9\) / beat \(9001/17000\) from Ass4 alone | **INCOMPLETE** |
| Extra AP forbids on residual Tutte sets | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** Same Ass2 thresholds with residual \(Q\): \(Q\ge n/9\Leftrightarrow\alpha\ge 5n/9\); \(Q/n\ge 501/8500\Leftrightarrow\alpha/n\ge 9001/17000\). Identity \(p_{\mathrm{live}}=p+3t+4u-n_{\mathrm{iso}}\).

**Finite.** \(A_{\mathrm{base}}\) blind-refute witness is **three** size-3 groups (\(t=3\), centers \(\{0,200,246\}\)): \(d_{\mathrm{res}}=3\), \(n_{\mathrm{iso}}=5\), \(p_{\mathrm{live}}=p+3t-n_{\mathrm{iso}}=6\) (not a single-triple deletion — those have \(p_{\mathrm{live}}\le 5\) and do not refute). Alternate: full deg-4 star \(d_{\mathrm{res}}=2\), \(p_{\mathrm{live}}=5\). \(O\) best charge \(+1\); all named + \(112\) random \((4,5)\) samples recover \(Q_{\mathrm{opt}}\) by max charge. *(Phase XV Ass7 clarified witness language; Ass4 theorems unchanged — see `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-abase-residual-correction.md`.)*

**Independence:** store Ass1–3; exact integers/`Fraction`; no OPL.

---

## Ass5 — Criticality ↔ singleton in optimal grouping (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-critical-singleton-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass5-critical-singleton.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass5_critical_singleton.py`

### Layman

A bolt is load-bearing exactly when some smallest star-clump packing leaves it alone in its own one-bolt clump. Optional bolts never get that seat. After packing the big 3-/4-clumps from such a packing, the leftover pairs are already a maximum pairing — so every lonely critical bolt can sit unpaired among the leftovers. Asking the same of the full who-touches-whom graph fails when that graph has a perfect matching (Ma–Tang’s 14-point set).

### Verdicts

| Claim | Status |
|---|---|
| Critical ⇒ singleton in some optimal grouping | **ESTABLISHED** |
| Singleton in some optimal grouping ⇒ critical | **ESTABLISHED** |
| Removable ⇒ never opt-singleton | **ESTABLISHED** |
| Opt. singletons form an independent set in \(G\) | **ESTABLISHED** |
| Leaveable unmatched ⇔ \(\nu(G-v)=\nu(G)\) | **ESTABLISHED** |
| Every critical \(e\) leaveable unmatched in full \(G\) | **REFUTED** (\(A_{\mathrm{base}}\), \(\mathrm{def}=0\)) |
| \(\Delta\le 4\): critical \(e\) leaveable unmatched in \(G_{\mathrm{res}}\) after 3-/4 pack of a singleton-opt grouping | **ESTABLISHED** |
| Optimality ⇒ residual \(\nu=b\) | **ESTABLISHED** |
| Finishes OL-46/47 / universal \(Q\)-density | **not claimed** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(\mathrm{def}=m-2\nu\); residual \(m_{\mathrm{res}}=2b+d\); optimality ⇒ \(\nu(G_{\mathrm{res}})=b\) else rematching yields grouping size \(<\tau\).

**Finite.** \(A_{\mathrm{base}}\): 12/12 critical, all forced in full \(G\), all leaveable in singleton-opt residuals; \(O\): 5 critical / 4 removable, independent singletons on 124 opt groupings; Pasch / small: no critical edges.

**Independence:** store Ass1–4 + Phase XII–XIII criticality; exact integers; no OPL.

---

## Ass6 — Constructions comparison / grouping census (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-construction-grouping-census.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass6-construction-grouping.json`  
**Scripts:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/census_phase14_ass6_construction_grouping.py`, `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass6_construction_grouping.py`

### Layman

Score every known bolt-pattern with the Ass2 clump ledger. Ma–Tang’s 14-point set scores \(Q=2\). The self-similar tower starts at \(Q=3\) and gains exactly one more point for every nine new numbers — forever approaching five-ninths from above. Stretching or joining \(A_{\mathrm{base}}\) keeps the same score-per-vertex \(1/7\). No store host forces a bolt to sit alone in *every* best packing; critical bolts still sit alone in *some* (Ass5).

### Verdicts

| Claim | Status |
|---|---|
| Named-host ledger \((n,m,p,\alpha,\nu,\mathrm{def},t,u,b,d,Q)\) | **ESTABLISHED** |
| \(Q(S_K)=3+K\); one net \(Q\)-credit per 9 vertices | **ESTABLISHED** |
| Recurring opt. grouping \((t,u,b,d)=(0,K+1,2(K+1),K+1)\) via lifted transversal | **ESTABLISHED** |
| \(S_K\): \(Q/n\to 1/9\), slack \(9\alpha-5n=8\) | **ESTABLISHED** |
| \(A_{\mathrm{base}}\) / affine twin: \(Q=2\), fully critical, \(\mathrm{def}=0\) | **ESTABLISHED** |
| Scaled join \(Q/n=1/7\); \(Q=2\alpha-n\) invariant under edge deletion | **ESTABLISHED** |
| No forced singleton edges on named hosts | **ESTABLISHED** (finite) |
| Universal \(Q\ge n/9\) / beat \(9001/17000\) from census | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(Q=2\alpha-n=p+m-2\tau\); \(S_K\): \(n=11+9K\), \(m=9(K+1)\), \(p=2\), \(\alpha=7+5K\), \(Q=3+K\); \(\Delta Q/\Delta n=1/9\).

**Finite.** \(A_{\mathrm{base}}\) \(Q=2\); \(O\) \(Q=3\); \(S_0..S_3\) match closed form; scaled join \(n=28\) \(Q=4\); near-miss \(n=9\) \(\alpha=6\) slack \(9\).

**Independence:** store Ass1–5 + Phase XIII self-similar / affine; exact `Fraction`; no OPL.

---

## End-of-session inventory (Ass6 construction-census batch, 2026-12-02, America/Chicago)

### Established this batch

| Item | Verdict | Primary paths |
|---|---|---|
| Ass6 named-host grouping census | **ESTABLISHED** | `internal/phase14-construction-grouping-census.md` |
| Ass6 \(Q(S_K)=3+K\); one credit / 9 verts | **ESTABLISHED** | same |
| Ass6 recurring layer grouping pattern | **ESTABLISHED** | same |
| Ass6 \(S_K\to 5/9\) from above | **ESTABLISHED** | same |
| Ass6 \(A_{\mathrm{base}}\) / scaled-join densities | **ESTABLISHED** | same |
| Ass6 forced-singleton edges on named hosts | **none found** | same |
| Universal \(Q\)-density from Ass6 | **INCOMPLETE** | same |

### Prior Ass1–5 (unchanged this batch)

| Item | Verdict | Primary paths |
|---|---|---|
| Ass1–2 grouping ≡ \(\tau\) + \(Q\)-ledger | **ESTABLISHED** | `internal/phase14-grouping-equivalence-audit.md` |
| Ass3 matching deficiency \(\le\lfloor p/2\rfloor\) | **ESTABLISHED**; bare MidInj **REFUTED** | `internal/phase14-matching-deficiency-audit.md` |
| Ass4 residual packing + live \(p_{\mathrm{live}}\) | **ESTABLISHED**; blind \(\lfloor p/2\rfloor\) **REFUTED** | `internal/phase14-residual-matching-audit.md` |
| Ass5 critical ↔ opt-singleton | **ESTABLISHED**; full-\(G\) unmatched **REFUTED** | `internal/phase14-critical-singleton-audit.md` |

### Also done

- Cert: `data/certificates/phase14-ass6-construction-grouping.json`
- Census script: `scripts/census_phase14_ass6_construction_grouping.py`
- Verifier: `scripts/verify_phase14_ass6_construction_grouping.py`
- Ass6 section appended above.

### Still open

- Universal \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\) (**INCOMPLETE**).
- OL-46/47 (**INCOMPLETE**).
- Ass7 (dual viz).
- All-depth Ass2-twin \(P/n\to 0\) for \(S_K\) (**INCOMPLETE**; needs structural \(q_{\max}\) bound).

---

## Ass8 — Phase XIII leftover corrections (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-phase13-corrections-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass8-phase13-corrections.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass8_phase13_corrections.py`

### Layman

Park several stretched copies of a critical bolt pattern far apart on carefully chosen scales: Sidon numbers add and every bolt stays load-bearing at every size. The old “\(S_K\) twins drive potential density to zero for every depth” claim only had depths \(0,1,2\) — not enough for arbitrary depth. Combined-potential edge credit must keep capacity on the leftover after deleting vertices. The reweighted \(h\) weakens the floor when positive and is undefined in store extracts, so \(h=0\) is conditional. Hitting a threshold with equality is not a strict improvement. All-depth self-similar `(4,5)` stays established.

### Verdicts

| Claim | Status |
|---|---|
| Arbitrary-\(r\) separated affine-copy: \((4,5)\), cross \(0\), \(\alpha\) additive, criticality | **ESTABLISHED** |
| Finite towers \(r\le 5\) (var-scale for \(r\ge 4\)) | **ESTABLISHED** |
| Fixed-scale \(3^i\) uniform for all \(r\) | **REFUTED** (fails at \(r=4\)) |
| Ma–Tang Lem. 3.6 from store extracts | **UNAVAILABLE** |
| \(S_0..S_2\) Ass2 cores \(p_{\mathrm{core}}\in\{3,4\}\) | **ESTABLISHED** |
| All-depth Ass2-twin \(P/n\to 0\) | **INCOMPLETE** (finite \(K\le 2\) insufficient; HY bound \(\to 4/27\)) |
| Combined potential: residual \(\alpha\) for \(q\); no double-count | **ESTABLISHED** (clarified) |
| RH \(h\): sign \(+983h\) weakens floor; definition missing; \(h=0\) conditional | **ESTABLISHED** / def **INCOMPLETE** / use **CONDITIONAL** |
| Strict vs nonstrict: \(3000P\ge n\) / \(3990Q\ge n\); equality \(\neq\) strict | **ESTABLISHED** |
| All-depth self-similar `(4,5)` (OL-70) | **PRESERVED ESTABLISHED** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(9001/17000-9/17=1/17000\); \(17/(3\cdot 17000)=1/3000\); \(4/12001<1/3000\); \(p_{\mathrm{core}}\le(20+4K)/3\Rightarrow\) ratio \(\to 4/27\); equality case \(P=2,n=6000\).

**Independence:** store Phase XIII audits + Cor. D1 / AF7; exact `Fraction` only; no OPL.

---

## End-of-session inventory (Ass8 Phase XIII corrections, 2026-12-02, America/Chicago)

### Established this batch

| Item | Verdict | Primary paths |
|---|---|---|
| Ass8 arbitrary-\(r\) affine-copy (var-scale) | **ESTABLISHED**; fixed-scale all-\(r\) **REFUTED** | `internal/phase14-phase13-corrections-audit.md` |
| Ass8 \(S_K\) finite cores reaudit | **ESTABLISHED**; all-depth \(P/n\to0\) **INCOMPLETE** | same |
| Ass8 combined-potential residual-\(\alpha\) clarification | **ESTABLISHED** | same |
| Ass8 RH \(h\) sign / \(h=0\) conditional | **ESTABLISHED** / **CONDITIONAL** | same |
| Ass8 strict vs nonstrict thresholds | **ESTABLISHED** | same |
| OL-70 all-depth self-similar | **PRESERVED ESTABLISHED** | `internal/phase13-self-similar-allK-audit.md` |

### Prior Ass1–6 (unchanged this batch)

| Item | Verdict | Primary paths |
|---|---|---|
| Ass1–2 grouping ≡ \(\tau\) + \(Q\)-ledger | **ESTABLISHED** | `internal/phase14-grouping-equivalence-audit.md` |
| Ass3 matching deficiency \(\le\lfloor p/2\rfloor\) | **ESTABLISHED**; bare MidInj **REFUTED** | `internal/phase14-matching-deficiency-audit.md` |
| Ass4 residual packing + live \(p_{\mathrm{live}}\) | **ESTABLISHED**; blind \(\lfloor p/2\rfloor\) **REFUTED** | `internal/phase14-residual-matching-audit.md` |
| Ass5 critical ↔ opt-singleton | **ESTABLISHED**; full-\(G\) unmatched **REFUTED** | `internal/phase14-critical-singleton-audit.md` |
| Ass6 construction/grouping census | **ESTABLISHED**; universal \(Q\)-density **INCOMPLETE** | `internal/phase14-construction-grouping-census.md` |

### Also done

- Cert: `data/certificates/phase14-ass8-phase13-corrections.json`
- Verifier: `scripts/verify_phase14_ass8_phase13_corrections.py`
- Ass8 section appended above.

### Still open

- Universal \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\) (**INCOMPLETE**).
- OL-46/47 (**INCOMPLETE**).
- Ass7 (dual viz) — **deferred** (math prioritized over Plotly app).
- Structural \(q_{\max}(S_K)=o(n)\) for all-depth twin \(P/n\to 0\) (**INCOMPLETE**).
- RH parameter \(h\) definition without OPL (**INCOMPLETE**).
- Workspace lemma promotion for Ass1–6/Ass8 — **blocked** on Cloud Agent usage limit (store audits complete).

### Session conclusion (Phase XIV math batch)

Conflict grouping equals transversals (\(Q\)-ledger exact). Matching deficiency \(\le\lfloor p/2\rfloor\) for realizable MidInj hosts. Residual live-anchor bounds and critical↔opt-singleton hold. Self-similar constructions achieve exactly one \(Q\)-credit per nine vertices. No uniform constant lift past \(9001/17000\) from these levers alone.
