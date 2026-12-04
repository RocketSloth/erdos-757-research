# Phase XIII — Realizable Critical Cores and Combined Potential Inequalities

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)

OL-46/47 preserved. Full deg-1 ban and strict \(5/9\) unresolved. Phase XII: plain HY+redundancy cannot beat \(9001/17000\).

## Layman’s summary

If you unscrew some AP-bolts from a real number set, can you wiggle the coordinates slightly so those bolts truly vanish while the kept ones stay tight and no new bolts appear? If yes, every \((4,5)\)-set has an edge-critical twin of the same size and Sidon number — so the universal constant race can ignore redundant edges. Phase XIII also packs anchors, deleted high-degree verts, and removable bolts into one potential \(P\), and audits a high-degree pruning charge.

## Roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Edge-deletion realizability | **ESTABLISHED** |
| 2 | Realizable edge-critical reduction | **ESTABLISHED** |
| 3 | Combined potential \(P(X,q)\) | **ESTABLISHED** |
| 4 | High-degree pruning \(\|B\|/11\) | **ESTABLISHED** |
| 5 | Deg≤4 difficult regimes | **ESTABLISHED** (balance; no size kill) |
| 6 | Source-component packing | **ESTABLISHED** (compressed \(C_4\)) |
| 7 | Large edge-critical copy families | **ESTABLISHED** (families; no constant lift) |
| 8 | Reweighted HY | **INCOMPLETE** proof; uniform beat **REFUTED** |
| — | Self-similar all-\(K\) `(4,5)` | **ESTABLISHED (AUDITED; OL-70)** |

Audits landed: Ass1–8 store audits below; all-\(K\) remount audit OL-70.

---

*Append verdicts below as audits land.*

---

## Ass1 — Edge-deletion realizability (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-edge-deletion-realizability-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass1-ass2.json`

### Layman

Unscrewing some AP-bolts from a real \((4,5)\)-set, you can wiggle coordinates slightly so those bolts vanish, kept bolts stay tight, left-to-right order stays put, labels stay rational, and no new bolts or repeated pair-sums appear. The kept bolts define a linear kernel; full row-rank (Phase XI) makes each deleted bolt a proper subspace cut; finitely many bad subspaces never cover the rational kernel.

### Verdicts

| Claim | Status |
|---|---|
| Spanning edge-subgraph of realizable MidInj \((4,5)\) \(H\) is AP-closed + rationally \((4,5)\)-realizable | **ESTABLISHED** |
| Nearby same-order rational realization in the deleted-edge kernel | **ESTABLISHED** |
| Example \(\{0,1,2,5,9\}\to\{\tfrac1{10},1,2,5,9\}\) is \((4,5)\) with only \(\{1,5,9\}\) | **ESTABLISHED** |
| Pasch\(-\,1\) nearby rational same-order spot check | **ESTABLISHED** |
| Needs realizable MidInj / AR full rank (abstract injective \(\mu\) alone insufficient) | **acknowledged** |
| OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store AR + general realizability Lemma F / Thm H; exact `Fraction` only; no OPL.

---

## Ass2 — Realizable edge-critical reduction (2026-12-02)

**Detail:** same audit as Ass1.

### Layman

Delete a maximum jointly removable bolt set, then re-realize the \(\alpha\)-critical core by Ass1. Every \((4,5)\)-set has a same-size rational twin whose AP-hypergraph is edge-critical with the same Sidon capacity. The universal-constant race may assume edge-critical hosts. Use the core \(H_\star\), not the individually critical subgraph \(H_{\mathrm{crit}}\).

### Verdicts

| Claim | Status |
|---|---|
| Every finite \((4,5)\)-set has a same-size rational edge-critical \((4,5)\) twin (\(H_\star\)-realization) | **ESTABLISHED** |
| Constant race may assume edge-critical realizable hosts | **ESTABLISHED** (methodology) |
| Individual removability alone ⇒ critical twin (skipping joint \(q_{\max}\)) | **REFUTED** as a reading (need \(H_\star\); cf. seed \(O\)) |
| Finishes OL-46/47 / bans deg-1 / improves HY floors by itself | **not claimed** |
| OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **PRESERVED** (`INCOMPLETE`) |

---

## Ass3 — Combined potential \(P(X,q)\) (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass3-ass4.json`

### Layman

Anchors \(p\), jointly removable bolts \(q\), and an \(\alpha\)-preserving deletion of \(t\) vertices that removes \(e(X)\) edges pack into one potential \(P=p+e(X)-4t+q\). Henning–Yeo then reads \(\alpha\ge(9n+3P)/17\). Beating \(9001/17000\) uniformly still needs \(P/n>1/3000+\varepsilon\). Forced ingredients only guarantee \(p\ge 2\), which dies as \(2/n\to 0\) — same obstruction as Phase XII’s redundancy-only path. No new unconditional constant.

### Verdicts

| Claim | Status |
|---|---|
| \(\alpha\ge[9n+3(p+e(X)-4t+q)]/17\) under stated hypotheses | **ESTABLISHED** |
| Uniform \(>9001/17000\) needs \(P/n>1/3000+\varepsilon\) | **ESTABLISHED** |
| Universal \(P/n>1/3000\) | **REFUTED** |
| Unconditional constant \(>9/17\) from combined potential | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(9001/17000-9/17=1/17000\), \(17/(3\cdot 17000)=1/3000\); finite form \(3000P\ge n\).

---

## Ass4 — High-degree pruning \(\|B\|/11\) (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-high-degree-pruning-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass3-ass4.json`

### Layman

In a linear triple system a degree-\(d\) vertex owns a closed ball of size \(1+2d\). Deleting \(d\ge 5\) verts without dropping capacity returns credit \(d-4\) each. The sharp inequality \(1+2d\le 11(d-4)\) (equality at \(d=5\)) turns that into \(e(X)-4t\ge\|B\|/11\) for any \(B\) covered by those balls, and Ass3 gives \(\alpha\ge[9n+3p+3\|B\|/11]/17\). Factor \(11\) is optimal for all \(d\ge 5\); it improves to \(13/2\) if every pruned vert has degree \(\ge 6\). On \(A_{\mathrm{base}}\), the self-similar seed, and saturated min CEs (\(\Delta\le 4\)) there are no deg-\(\ge 5\) verts — the prune is empty. Correct charging lemma; not a universal-constant machine.

### Verdicts

| Claim | Status |
|---|---|
| \(\|N[v]\|=1+2d\) in linear 3-graphs | **ESTABLISHED** |
| \(1+2d\le 11(d-4)\) for \(d\ge 5\), sharp at \(5\) | **ESTABLISHED** |
| Uniform factor \(<11\) for all \(d\ge 5\) | **REFUTED** |
| \(d\ge 6\) ⇒ factor \(13/2\); open nbhd ⇒ factor \(10\) | **ESTABLISHED** |
| Matching prune: \(e(X)-4t\ge\|B\|/11\) ⇒ Ass3 floor \(+[3\|B\|/11]\) | **ESTABLISHED** |
| Unconditional constant \(>9/17\) from high-deg prune | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

---

## Ass5 — Deg≤4 difficult regimes (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-degree4-regimes-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass5-degree4-regimes.json`

### Layman

Once every bolt is load-bearing and no vertex has degree above 4, the degree counts must satisfy \(3p=3n_0+2n_1+n_2-n_4\). On a saturated min CE this is \(n_4=2n_1+n_2-6\): leaves and deg-2 verts are paid for by deg-4 verts, with total low-degree weight at least 6. Deleting any matching pack of deg-\(\le 4\) verts returns nonpositive HY credit, so the combined jar freezes at the two anchors (\(P\le 2\)). Ass3–4 therefore stall in this band. Balance does not ban leaves; the profile census at \(\{20,22,35,37\}\) is large — counting degrees kills no saturated size.

### Verdicts

| Claim | Status |
|---|---|
| Balance \(3p=3n_0+2n_1+n_2-n_4\) under MidInj \(\Delta\le 4\) | **ESTABLISHED** |
| No \(\{3,4\}\)-only MidInj support; weight \(\ge 6\) | **ESTABLISHED** |
| Saturated CE formulas \(n_4=2n_1+n_2-6\), \(n+6=3n_1+2n_2+n_3\) + census | **ESTABLISHED** |
| Leaf-free ⇒ \(n_2\ge 6\), \(n_4=n_2-6\) | **ESTABLISHED** |
| Matching \(\Delta\le 4\) deletion ⇒ \(e(X)-4t\le 0\) ⇒ \(P\le 2\) on saturated CE | **ESTABLISHED** |
| Balance alone forces \(n_1=0\) | **REFUTED** |
| Profiles forbid saturated CEs / unconditional \(c_*>9/17\) | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** Deficiency \(n+3p=\sum(4-\deg)\); \(P=2\) beats \(9001/17000\) iff \(n\le 6000\), fails at \(6001\).

---

## Ass7 — Large edge-critical affine copy families (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-affine-critical-families-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass7-affine-critical.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass7_affine_critical.py`

### Layman

Stretching or shifting a critical \((4,5)\)-set keeps it critical — Ma–Tang’s \(A_{\mathrm{base}}\) gives an infinite rational family of fully critical 14-point sets with zero redundancy. Pure side-by-side translates break weak Sidon, but scaled joins \(A\cup(3A+D)\) usually work: 183/201 probed offsets stay \((4,5)\) with no cross bolts, Sidon number \(16\), and full edge-criticality; a three-layer tower reaches 42 points. Self-similar \(\varphi\)-gluing is the opposite — criticality collapses to a removable fringe. Large critical families kill universal positive redundancy density; Ass2 twins of \(S_K\) still drive potential density \(P/n\to 0\). No new unconditional constant.

### Verdicts

| Claim | Status |
|---|---|
| Affine images preserve edge-criticality / \((4,5)\) | **ESTABLISHED** |
| Infinite \(A_{\mathrm{base}}\) orbit fully critical (\(q=0\), \(p=2\)) | **ESTABLISHED** |
| Ass2 twins of \(S_0..S_2\) edge-critical; \(p_{\mathrm{core}}\in\{3,4\}\) ⇒ \(P/n\to 0\) | **ESTABLISHED** |
| Pure translation doubles of \(A_{\mathrm{base}}\)/\(O\)/Pasch are \((4,5)\) | **REFUTED** |
| Scaled joins \(A\cup(3A+D)\): large fully critical family; 3-fold tower \((4,5)\), \(m=36\), cross \(0\) | **ESTABLISHED** |
| Self-similar \(S_K\) fully edge-critical | **REFUTED** |
| Abstract disjoint union of edge-critical 3-graphs is edge-critical | **ESTABLISHED** |
| Universal \(q/n>0\) | **REFUTED** |
| Universal \(P/n>1/3000\) from criticality methods | **REFUTED** (via \(S_K\) twins; scaled joins have \(P/n=1/7\)) |
| Uniform all-\(r\) scaled-tower separation lemma | **INCOMPLETE** |
| Unconditional constant \(>9/17\) | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(9001/17000-9/17=1/17000\), \(17/(3\cdot 17000)=1/3000\); \(4/12001<1/3000\); scaled-join \(P/n=4/28=1/7\), \(\alpha/n=16/28=4/7\).

**Independence:** store Ass1–2 / Phase XII cores + redundancy; exact `Fraction` only; no OPL.

---

## Ass8 — Reweighted Henning–Yeo (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-reweighted-hy-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass8-reweighted-hy.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass8_reweighted_hy.py`

### Layman

The public asterisk \(9001/17000\) is the leading constant from a claimed reweighting \(17000\tau\le 4009n+3990m+983h\). This Project does not re-prove that inequality (no OPL). Granting it with midpoint saturation and \(h=0\) recovers exactly \(9001/17000\), and conditionally kills the classical saturated CE sizes \(20,22,35,37\). Combining with edge floors, critical cores, potential \(P\), or degree-profile prunes still cannot beat \(9001/17000\) *uniformly* — forced credit stays \(O(1)\). Choi’s aiXiv record exists but remains unaudited and unused. OL-46/47 preserved.

### Verdicts

| Claim | Status |
|---|---|
| Public RH form / \(9001/17000\) from \(h=0\), \(m\le n-2\) | **ESTABLISHED** (citation + arith) |
| Anchor form \(\alpha\ge(9001n+3990p-983h)/17000\) | **ESTABLISHED** (cond. on RH) |
| \(h=0\) RHS strictly dominates classical HY\(\times 1000\) | **ESTABLISHED** |
| Uniform \(>9001/17000\) needs \(Q/n\ge 1/3990\) (\(h=0\), for leading \(9002/17000\)) | **ESTABLISHED** |
| RH + \(m\ge L\) / cores / \(P\) / deg-prune ⇒ uniform \(>9001/17000\) | **REFUTED** |
| Conditional new CE kills \(\{20,22,35,37\}\) under RH+\(h=0\) | **CONDITIONAL** |
| RH forces \(\alpha\ge g(n)\) asymptotically | **REFUTED** (even granting RH) |
| Reweighted inequality proved independently (no OPL) | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Exact arith.** \(9001/17000-9/17=1/17000\); \(h=0\) dominance identity \(5000n+3000m-(4009n+3990m)=990(n-m)+n\); vertex break-even \(e/t>12991/3990\); leading \(9002/17000\) needs \(3990Q\ge n\).

**Independence:** store Phase XI–XIII lemmas + public Tao \(C_{5b}\) citation; exact `Fraction` only; no OPL.

## Workspace scaffolds (promoted after Ass1–8 audits)

Originally CANDIDATE stubs; toolkit later mirrored audited statuses into:

- `theory/lemmas/edge_deletion_realizability.md` — Ass1 **ESTABLISHED (AUDITED)**
- `theory/lemmas/realizable_critical_cores.md` — Ass2 **ESTABLISHED (AUDITED)**
- `theory/lemmas/combined_potential.md` — Ass3 **ESTABLISHED (AUDITED)**
- `theory/lemmas/high_degree_pruning.md` — Ass4 **ESTABLISHED (AUDITED)**
- `theory/lemmas/source_component_packing.md` — Ass6 **ESTABLISHED (AUDITED)**
- `theory/conjectures/potential_dichotomy.md` — universal \(q/n>0\) and \(P/n>1/3000\) remain **REFUTED**

## Correction: Choi aiXiv / Zenodo record exists (unaudited)

- `https://aixiv.online/abs/2611.03584` → Zenodo `10.5281/zenodo.24651310`.
- Still **not audited** here; not a dependency. Tracker: Choi external results review (OL-60).

## Ass7 carryover: self-similar `(4,5)` for all depths

Headline now **ESTABLISHED (AUDITED; OL-70 remount)**. Store writeup + certs used for remount; workspace `self_similar_analysis.md` promoted and Lemma 7/8 prose patched after audit.

---

## Ass7 carryover audit — self-similar all-\(K\) `(4,5)` (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-self-similar-allK-audit.md`  
**Finite cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-self-similar-allK-audit-finite.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_self_similar_allK_audit.py`

### Layman

The tower’s “every bolt stays on one floor” theorem is solid, and with one tiny check on the 11-point seed the glued AP-hypergraph is linear at every depth. The dictionary “`(4,5)` = weak Sidon + linear” is also solid. But the claimed all-depth weak-Sidon descent (and its certificate) were **not on this VM**, so the headline “`(4,5)` for every \(K\)” is **not** signed off.

### Verdicts

| Claim | Status |
|---|---|
| AP-localization for all \(K\) / no cross-layer AP edges | **ESTABLISHED** |
| Localization alone ⇒ linearity | **REFUTED** (as a leap) |
| Localization + \(H(O)\) facts (no entry-edge through \(\{0,269\}\)) ⇒ linearity of \(H(S_K)\) | **ESTABLISHED** |
| \((4,5)\Leftrightarrow\) weak Sidon + linear (Cor. D1) + composition logic | **ESTABLISHED** |
| 269-adic weak Sidon for all \(K\) (claimed Lemma 7 / cert) | **INCOMPLETE** (writeup + `self-similar-weak-sidon-allK-*` missing here) |
| Headline: \(S_K\) is `(4,5)` for all \(K\) | **INCOMPLETE** |
| Finite: \(S_K\) is `(4,5)` for \(K\le 6\) | **ESTABLISHED** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Could not open:** `/agent/Erdos-757-Research/theory/known_results/self_similar_analysis.md`, `scripts/certify_self_similar_weak_sidon_allK.py`, `data/certificates/self-similar-weak-sidon-allK-certificate-*.json` (no store copies either). Worked from store localization/draft + Cor. D1.

---

## Ass7 carryover REMOUNT — self-similar all-\(K\) `(4,5)` (OL-70, 2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-self-similar-allK-audit.md` (REMOUNT section)  
**Writeup (store copy):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-allK-writeup.md`  
**WS cert (named):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/self-similar-weak-sidon-allK-certificate-20261202T203434Z.json`  
**Remount cert (extra finite facts):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-self-similar-allK-remount-OL70.json`  
**Script:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/certify_self_similar_weak_sidon_allK.py`

### Layman

The missing writeup/cert are in Context. The all-depth weak-Sidon idea works, but the written descent skipped two case branches; those branches are empty by two extra finite checks on the 11-point seed. With the known “no bolt through both entry hinges” fact, the glued tower is linear, so every depth is `(4,5)`.

### Remount verdicts

| Claim | Status |
|---|---|
| 269-adic weak Sidon for all \(K\) (repaired case analysis) | **ESTABLISHED** |
| Writeup Lemma 7 prose as written | **WAS INCOMPLETE**, now **PATCHED** (explicit \(2{+}1\)/\(2{+}2\) cases added in the store + workspace writeups below) |
| AP-localization / no cross-layer AP edges | **ESTABLISHED** |
| Localization alone ⇒ linearity (writeup Lemma 8) | **WAS REFUTED AS WRITTEN**, now **PATCHED** (writeup now uses the hinge “no entry-edge through \(\{0,269\}\)”) |
| Localization + no entry-edge through \(\{0,269\}\) ⇒ linearity | **ESTABLISHED** |
| \((4,5)\Leftrightarrow\) WS + linear (Cor. D1) + composition | **ESTABLISHED** |
| Cert/script coverage of repaired finite obligations | **ESTABLISHED** (original cert + remount cert) |
| Headline: \(S_K\) is `(4,5)` for all \(K\) | **ESTABLISHED** |
| Finite: \(S_K\) is `(4,5)` for \(K\le 8\) | **ESTABLISHED** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

**Independence:** exact `Fraction` / integers; no OPL; OL-69 not rubber-stamped.

### Post-remount writeup patch

Toolkit patched store + workspace Lemma 7 (explicit \(2{+}1/2{+}2\) cases) and Lemma 8 (hinge: no entry-edge through \(\{0,269\}\); no C2c leap). Claim promoted to **ESTABLISHED (AUDITED)** in `PROOF_DEPENDENCIES.md`, `RESEARCH_STATUS.md`, `RESEARCH_LOG.md`.

---

## End-of-session inventory (2026-12-02, America/Chicago)

Preference recorded: every session ends by updating this (or the current phase) `.md` with everything done.

### Established this session

| Item | Verdict | Primary paths |
|---|---|---|
| Ass1 edge-deletion realizability | ESTABLISHED | `internal/phase13-edge-deletion-realizability-audit.md`, `data/certificates/phase13-ass1-ass2.json` |
| Ass2 edge-critical twin (joint core) | ESTABLISHED; individual-rem reading REFUTED | same as Ass1 |
| Ass3 combined potential \(\alpha\ge[9n+3P]/17\) | ESTABLISHED; universal \(P/n>1/3000\) REFUTED | `internal/phase13-combined-potential-audit.md` |
| Ass4 high-degree \(\|B\|/11\) prune | ESTABLISHED; factor \(<11\) REFUTED for all \(d\ge5\) | `internal/phase13-high-degree-pruning-audit.md` |
| Ass5 deg\(\le4\) balance | ESTABLISHED \(n_4=2n_1+n_2-6\); \(P\le2\); no size kill | `internal/phase13-degree4-regimes-audit.md` |
| Ass6 source packing | ESTABLISHED compressed source \(C_4\) (\(\|P\|\le3\)) banned all residues | `internal/phase13-source-packing-audit.md` |
| Ass7 affine critical families | ESTABLISHED infinite critical \(A_{\mathrm{base}}\) orbit + scaled joins; \(\varphi\)-glue not fully critical | `internal/phase13-affine-critical-families-audit.md` |
| Ass8 reweighted HY | proof INCOMPLETE; uniform \(>9001/17000\) REFUTED even granting RH | `internal/phase13-reweighted-hy-audit.md` |
| Self-similar \(S_K\) `(4,5)` all \(K\) | ESTABLISHED (OL-70 remount) | `internal/phase13-self-similar-allK-audit.md`, `internal/self-similar-analysis-allK-writeup.md`, remount cert OL70 |

### Also done

- Workspace Phase XIII lemmas promoted to ESTABLISHED (AUDITED); bookkeeping synced.
- Choi aixiv/Zenodo location corrected; content still unaudited (OL-60).
- OL-46/47 multi-pair deg-1 ban remains **INCOMPLETE** throughout.
- Preference + workflow: `preferences.md`, `workflows/session-end-report.md`.

### Still open (not closed by Phase XIII)

- Full deg-1 ban for all \(n\equiv2\pmod9\); strict \(9\alpha>5n\); unconditional constant \(>9001/17000\) or \(=5/9\).
- Two-separator slack / join compatibility; two-vertex deletion resilience; Choi content audit.
- Uncompressed source \(C_4\) at residues \(\{2,4\}\); uniform affine tower lemma.

### Constant race (session conclusion)

No Phase XIII lever (critical twins, potential, pruning, packing, affine families, RH) beats \(9001/17000\) uniformly. Self-similar upper-bound construction is now fully `(4,5)` for every depth.
