# Phase XII — Critical Constraints and Geometric Dependency Components

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Project:** OP-Labs / Erdős #757 independent research

OL-46/47 multi-pair gaps stay preserved. Full deg-1 ban and strict \(5/9\) are **not** established.

---

## Layman’s summary

Phase XI gave conflict floors and hinge-count (anchors). Phase XII asks two sharper questions: (1) how many AP-bolts can you unscrew without raising the Sidon capacity — if many, Henning–Yeo gets a better floor; if none, the graph is edge-critical and maybe has a different bound; (2) midpoint arrows form a dependency digraph — can a tiny source 3-cycle of midpoints be banned in min CEs by essential-vertex slack?

Kickoff audits: redundant-constraint theorem and source three-cycle reduction.

---

## Roadmap

| Ass | Topic | Effort | Status |
|---|---|---|---|
| 1 | Audit Choi + self-similar all-depth public proofs | 15% | queued |
| 2 | Redundant-constraint / critical edges | 35% | **audited** |
| 3 | Critical spanning core \(H_{\mathrm{crit}}\) | — | **audited** |
| 4 | Universal constant improvement / redundancy dichotomy | 35% | **audited** (no new constant) |
| 5 | Global max-degree via \(H-v\) density | — | **sketch audited** (Δ bounds) |
| 6 | Directed dependency digraph \(D\) | 30% | **ESTABLISHED** (facts 1–6) |
| 7 | Source 3-cycle reduction | 30% | **ESTABLISHED** on {1,6,8}; probe {2,4} open |
| 8 | Larger SCC reductions + viz | 10% | **audited** (C4 ban {1,6,8}; {2,4} open) |
| 9 | Outstanding (self-similar, docs) | 10% | ongoing |

---

## Kickoff claims (under audit)

**Redundant constraints.** Jointly removable \(F\) of size \(q\) preserving \(\alpha\): \(17\tau\le 5n+3(m-q)\) ⇒ \(\alpha\ge(12n-3m+3q)/17\ge(9n+6+3q)/17\). Min CE: \(q\le m-L\) with \(L=\lceil(23n-17S)/27\rceil\); if \(m=L\) every edge critical with witness MIS of size \(\alpha+1\) containing all three verts of \(e\).

**Source 3-cycle.** SCC \(\{X,Y,Z\}\) with \(2X=Y+A\), etc., \(A,B,C\) distinct external; \(\alpha(K)=a-1\), \(A,B,C\) essential in \(K\), \(s(K)=S+6\); ban when \(n\bmod 9\in\{1,6,8\}\).

**Audits landed:** `internal/phase12-redundant-constraint-audit.md` (Ass2); `internal/phase12-critical-core-audit.md` (Ass3); `internal/phase12-universal-redundancy.md` (Ass4); `internal/phase12-source-threecycle-audit.md` (Ass6/7).

---

*Append verdicts below as audits land.*

---

## External-results review (store report)

I wrote a Phase XII external-results review (no OPL clone) at:

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-external-results-review.md`

Highlights recorded there:

- erdosproblemaday “VERIFIED” page claims the self-similar family \(S_K\) is `(4,5)` for **all** depths \(K\) (and \(h(S_K)=7+5K\), \(|S_K|=11+9K\)), with a fixed-point/valuation proof sketch reducing to a finite depth check.
- Found several relevant Zenodo records (e.g. Gill: \(f(30)=17\); fortunto2/Salavatov small-\(n\) enumeration/classification; Clark short proofs for \(f(18),f(20),f(22)\)).
- The requested “Choi aiXiv 2611.03584 / Zenodo 24651310” identifiers were **not located** for #757; likely a miscitation (aiXiv `2611.03585` appears to be about Erdős #647 instead).

## Independent external checks (no OPL clone)

We independently reproduced two external Zenodo checks using our **own** workspace validators/optimizer:

- **Clark (Zenodo concept `24547831`, record `24571312`)**: ran `verify_e757.py` and matched its bundled output; validated the explicit glued sets \(C18,C20,C22\) satisfy `(4,5)` and have \(h=11,12,13\) respectively.
- **Gill (Zenodo concept `24521013`, record `24521014`)**: validated the explicit 30-point witness from `Erdos_757_ancillary.zip` satisfies `(4,5)` and has \(h=17\) (so \(f(30)\le 17\) via that witness).

Reproducible workspace certificate:

- `/agent/Erdos-757-Research/data/certificates/external-zenodo-validation-20261202T190726Z.json`

---

## Ass2 — Redundant-constraint / critical edges (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-redundant-constraint-audit.md`

### Layman

If you can unscrew \(q\) AP-bolts **together** without raising Sidon capacity, Henning–Yeo must pay the same hitting-set bill with fewer bolts — capacity gets the improved floor \((12n-3m+3q)/17\), and with the midpoint cap this is at least \((9n+6+3q)/17\). A minimal counterexample cannot afford much of that credit: \(q\le m-L\) with \(L\) the Phase XI edge floor. Sitting exactly on \(L\) edges means every bolt is load-bearing, each with a witness Sidon-plus-one set that contains all three of its points. Separately, deleting any vertex in a min CE keeps capacity, and HY on the leftover caps every degree by \(m-L+4\) (so \(\Delta\le 4\) when saturated). Unscrewing bolts one-at-a-time is not the same as unscrewing them together.

### Verdicts

| Claim | Status |
|---|---|
| Jointly removable \(F\) size \(q\) ⇒ \(17\tau\le 5n+3(m-q)\) ⇒ \(\alpha\ge(12n-3m+3q)/17\) | **ESTABLISHED** |
| +\(m\le n-2\) ⇒ \(\alpha\ge(9n+6+3q)/17\) | **ESTABLISHED** |
| Min CE: \(q\le m-L\), \(L=\lceil(23n-17S)/27\rceil\) | **ESTABLISHED** |
| \(m=L\) ⇒ every edge critical | **ESTABLISHED** |
| Critical \(e\) ⇒ witness MIS of \(H-e\) size \(\alpha+1\) containing all three verts of \(e\), no other \(H\)-edge | **ESTABLISHED** |
| Individually removable ≠ jointly removable (budgeting) | **ESTABLISHED** |
| Saturated ⇒ \(H_{\mathrm{crit}}=H\); \(\alpha\)-critical core has \(\ge L\) edges (Ass3 seed) | **ESTABLISHED** |
| Witness design forbids saturated CEs | **INCOMPLETE** (Ass3) |
| Min CE ⇒ \(\alpha(H-v)=\alpha\) ∀\(v\); \(\deg\le m-L+4\); \(m=L\) ⇒ \(\Delta\le 4\) (Ass5 sketch) | **ESTABLISHED** |
| \(\Delta\le 4\) bans deg-1 / finishes OL-46/47 | **not claimed** |
| OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **PRESERVED** (`INCOMPLETE`) |

**Context (Ma–Tang, no OPL):** Thm 5.3 (HY); Lem 2.4 (\(m\le n-2\)); Lem 2.5 + 5.2 (linear \(F_7\)-free, inherited by edge- and vertex-subhypergraphs). Exact ceiling arith; \(\lceil x-4\rceil=\lceil x\rceil-4\) verified on all jump residues \(n<200\).

**Ass3/Ass5 handoff.** Ass3: work with an \(\alpha\)-critical spanning core (\(\ge L\) edges; equals \(H\) when saturated) and unique-AP witnesses. Ass5: global \(\Delta\le m-L+4\) is in; saturated survivors \(\{20,22,35,37\}\) would need \(\Delta\le 4\) — still allows leaves, so OL-46 stays open.

---

## Ass3 — Critical spanning core \(H_{\mathrm{crit}}\) / \(\alpha\)-cores (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json`

### Layman

Bolts you cannot unscrew alone form \(H_{\mathrm{crit}}\). The smallest bolt-set with the same Sidon capacity is an \(\alpha\)-critical core \(H_\star\). Every alone-critical bolt sits in every core, but the core can be strictly larger — optional-looking bolts become mandatory once other optional bolts are gone. Ma–Tang’s \(A_{\mathrm{base}}\) is fully critical (12/12 bolts, each with an explicit Sidon-plus-one witness). The self-similar seed \(O\) shows the gap: 4 individually optional, jointly at most 2, and a 7-bolt fully critical core. Deleting bolts creates new anchors; midpoint-matrix rank stays full on tested cores.

### Verdicts

| Claim | Status |
|---|---|
| \(E_{\mathrm{crit}}\subseteq E_\star\); \(\|E_{\mathrm{crit}}\|\le m-q_{\max}\) (can be strict) | **ESTABLISHED** |
| Every edge of \(H_\star\) critical relative to \(H_\star\) | **ESTABLISHED** |
| Ass2 caveat “\(\|E_{\mathrm{crit}}\|>m-q_{\max}\)” direction | **REFUTED** |
| Joint ≠ individual (\(O\): 4 rem, \(q_{\max}=2\)) | **ESTABLISHED** |
| \(A_{\mathrm{base}}\) fully edge-critical + 12 unique-AP witnesses | **ESTABLISHED** |
| \(S_0,S_1,S_2\) not fully edge-critical | **ESTABLISHED** |
| Rank full on cores / \(H_{\mathrm{crit}}\); anchors increase when midpoints deleted | **ESTABLISHED** |
| Witness design forbids saturated CEs | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

---

## Ass4 — Universal redundancy / constant improvement (2026-12-02)

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-universal-redundancy.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json`

### Layman

Jointly unscrewing \(q\) bolts improves the floor to \(\alpha/n\ge 9/17+3(q/n)/17+6/(17n)\). The asterisked \(9001/17000\) is exactly \(1/17000\) above \(9/17\), so beating it asymptotically by redundancy needs \(q/n>1/3000\). That density is **not** universal: \(A_{\mathrm{base}}\) has \(q=0\). Self-similar examples clear the threshold but do not force worst-case behavior. For minimal counterexamples the redundant branch is a dead end inside plain HY — any \(\alpha\)-preserving core still has \(\ge L\) edges, which HY already tolerates at capacity \(g(n)-1\). Reweighted HY (public \(9001/17000\)) was not re-proved here (no OPL). **No new unconditional constant above \(9/17\).**

### Verdicts

| Claim | Status |
|---|---|
| \(\alpha/n\ge 9/17+3(q/n)/17+6/(17n)\) (joint \(q\), \(m\le n-2\)) | **ESTABLISHED** |
| Asymptotic beat of \(9001/17000\) needs \(q/n>1/3000\) | **ESTABLISHED** |
| Fully edge-critical realizable example (\(A_{\mathrm{base}}\), \(q=0\)) | **ESTABLISHED** |
| Universal \(q/n>1/3000\) | **REFUTED** |
| Structural dichotomy (redundant vs critical cores) | **ESTABLISHED** |
| Dichotomy + plain HY forces \(\alpha\ge g(n)\) in min CEs | **REFUTED** |
| Reweighted HY / \(9001/17000\) independently established | **INCOMPLETE** |
| Unconditional constant \(>9/17\) from Ass4 methods | **INCOMPLETE** |
| OL-46/47 | **PRESERVED** (`INCOMPLETE`) |

---

## Ass6/Ass7 — Source SCC three-cycle (2026-12-02)

### Layman

Midpoint bolts point at their two ends. A tiny source knot of three midpoints chasing each other, with nothing pointing in, can be cut out of a would-be minimal counterexample. The leftover has Sidon capacity exactly one less, and its three external attachment points are mandatory in every maximum leftover Sidon set. That leftover runs a slack budget of \(S+6\). Budgets \(\le 3\) cannot afford a mandatory vertex. On sizes \(n\equiv 1,6,8\pmod 9\) the leftover budget is \(1,3,2\), so the knot is impossible. On \(n\equiv 2,4\pmod 9\) the budget is \(5\) or \(4\) — same open ledger as other essential-vertex exceptions — so this cut does not kill the knot. Lonely-point / multi-pair gaps stay open.

### Formal verdicts

**Ass6 setup (facts 1–6).** Digraph \(D\): midpoint \(v\to\) ends. Midpoints outdeg \(2\), anchors outdeg \(0\); nontrivial SCCs ⊆ midpoints; condensation DAG with sources; source SCC ⇒ no external midpoint incident; source midpoint-SCC incident only via its own midpoint-edges. All **`ESTABLISHED`**.

**Ass7 configuration.** Source SCC \(\{X,Y,Z\}\) ⇒ directed 3-cycle with distinct external partners \(A,B,C\) and eqs \(2X=Y+A\), etc. (**`ESTABLISHED`**, linearity + outdeg). Not the arithmetic-forbidden loose endpoint 3-cycle (only a 3-sum identity here).

**Reduction.** \(K=H-\{X,Y,Z\}\): \(\alpha(K)=a-1\) (isolate one midpoint after deleting the other two + \(g(n)-g(n-3)=2\)); \(A,B,C\) essential in \(K\) (omit one ⇒ restore two midpoints, size \(a+1\)); \(s(K)=S+6\in\{1,5,4,3,2\}\).

| Claim | Status |
|---|---|
| Ass6 facts 1–6 (digraph / source incidence) | **ESTABLISHED** |
| Source 3-SCC shape + distinct partners | **ESTABLISHED** |
| \(\alpha(K)=a-1\), \(A,B,C\) essential, \(s(K)=S+6\) | **ESTABLISHED** |
| Ban source 3-cycles for \(n\bmod 9\in\{1,6,8\}\) | **ESTABLISHED** |
| Same ban for \(n\bmod 9\in\{2,4\}\) via this cut | **INCOMPLETE** |
| OL-46/47 / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store Phase VI/XI lemmas + exact ceiling arithmetic; no OPL / `Erdos-757-Research` checkout.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-source-threecycle-audit.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-source-threecycle-arith.json`

---

## Ass8 — Larger dependency SCC reductions (2026-12-02)

### Layman

Bigger source midpoint knots do not reuse Ass7’s “mandatory external hinge” trick. On a directed \(k\)-cycle you can isolate \(\lfloor k/2\rfloor\) midpoints after cutting the knot, so leftover capacity drops by that many. For a directed 4-cycle that drop is \(2\); on \(n\equiv 1,6,8\pmod 9\) deleting four vertices only lowers the \(g\)-floor by \(2\), which cannot absorb a drop of \(2\) relative to \(a\) — the knot is impossible. On \(n\equiv 2,4\pmod 9\) the floor drops by \(3\) and the ledger balances, so the cut fails. Closed blocks and chorded 4-SCCs with isolation number \(2\) match the same residue ban. Directed cycles only force a \(k\)-sum, not a weak-Sidon 2-sum. Structural drawings break midpoint equations; exact barycentric placements keep them; some 1D labelings show accidental pair-sums that are not forced. No \(k\) bans every jump residue. OL-46/47 stay open.

### Formal verdicts

| Claim | Status |
|---|---|
| Source SCC: \(e_{\mathrm{ext}}\in[0,k]\); min \(0\) (closed) / max \(k\) (directed cycle) | **ESTABLISHED** |
| Isolation drop \(\lfloor k/2\rfloor\); slack at upper \(S-9r+5k\) | **ESTABLISHED** |
| Ass7 essential partners auto-extend to \(k\ge 4\) | **REFUTED** |
| Ban source directed \(C_4\) (and iso-\(2\) closed/chord) on \(\{1,6,8\}\) | **ESTABLISHED** |
| Same ban on \(\{2,4\}\) via this cut | **INCOMPLETE** |
| Ban directed \(C_5\) via this cut | **INCOMPLETE** (no contradiction) |
| Ban directed \(C_6\) on \(\{1,8\}\) | **ESTABLISHED** |
| Directed cycle: \(k\)-sum forced; no 2-sum in \(W\) (≠ private \(C_3\)) | **ESTABLISHED** |
| Exact barycentric midpoints hold; structural midpoints fail; projection-accidentals exist | **ESTABLISHED** |
| Universal all-residue ban from larger SCCs | **none** (residues \(\{2,4\}\) survive) |
| OL-46/47 / full \(\delta\ge 2\) | **PRESERVED** (`INCOMPLETE`) |

**Independence:** store Ass6/7 + Phase XI geometry lib + exact ceiling/`Fraction` arithmetic; no OPL checkout.

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-larger-scc-reductions.md`  
**Cert:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-larger-scc-arith.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase12_larger_scc.py`  
**Viz:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/phase12-source-c4-structural.html`, `phase12-source-c4-geometric.html`
