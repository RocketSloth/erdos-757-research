---
cursor:
  subagentId: "bc-0b9015a9-9945-55d5-85ac-a425775a2e36"
---

# Phase XII Ass3 — Critical spanning core \(H_{\mathrm{crit}}\) / \(\alpha\)-cores

**Auditor:** worker `bc-0b9015a9-9945-55d5-85ac-a425775a2e36`  
**Task:** OL-61 (Ass3)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-redundant-constraint-audit.md` (Ass2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md` (AR)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md` (floors \(L\))

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase12_ass3_ass4.py`

**Preserved:** OL-46/47 remain **`INCOMPLETE`**. Independence from OPL: **`ESTABLISHED`** for this audit.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Think of each 3-AP as a load-bearing bolt. Some bolts can be unscrewed one-at-a-time without changing Sidon capacity; some cannot. The bolts that *cannot* be unscrewed alone form \(H_{\mathrm{crit}}\). Separately, there is a smallest bolt-set that still has the same capacity — an \(\alpha\)-critical spanning core \(H_\star\). Every load-bearing-alone bolt must sit in every such core, but the core can be *strictly larger*: some bolts that look optional alone become mandatory once other optional bolts are gone. Ma–Tang’s 14-point \(A_{\mathrm{base}}\) is fully load-bearing (every bolt critical, with an explicit Sidon-plus-one witness containing exactly that one progression). The 11-point self-similar seed \(O\) shows the gap: 4 individually optional bolts, but you may jointly unscrew at most 2, and the resulting 7-bolt core is fully critical relative to itself. Anchors (free hinges) multiply when bolts are deleted — rank of the midpoint matrix stays full on every tested realizable core.

---

## 1) Objects

Let \(H=(V,E)\) be 3-uniform linear \(F_7\)-free (in particular an AP-hypergraph of a \((4,5)\)-set), \(\alpha=\alpha(H)\).

| Object | Definition |
|---|---|
| \(e\) **critical** | \(\alpha(H-e)=\alpha+1\) |
| \(e\) **individually removable** | \(\alpha(H-e)=\alpha\) |
| \(F\) **jointly removable** | \(\alpha(H-F)=\alpha\) |
| \(q_{\max}(H)\) | max \(\|F\|\) over jointly removable \(F\) |
| \(H_{\mathrm{crit}}=(V,E_{\mathrm{crit}})\) | spanning subgraph on individually critical edges of \(H\) |
| \(\alpha\)-critical spanning core \(H_\star\) | \(H-F_\star\) for some jointly removable \(F_\star\) of size \(q_{\max}\); equivalently, edge-minimal spanning subgraph with the same \(\alpha\) |

Ass2 already: critical \(e\) ⇒ witness MIS of \(H-e\) of size \(\alpha+1\) containing all three verts of \(e\) and no other \(H\)-edge (`ESTABLISHED`).

---

## 2) Joint vs individual; cores vs \(H_{\mathrm{crit}}\)

### Theorem C1 (inclusion) — `ESTABLISHED`

For every \(\alpha\)-critical spanning core \(H_\star=(V,E_\star)\),
\[
E_{\mathrm{crit}}\subseteq E_\star.
\]
Hence \(\|E_{\mathrm{crit}}\|\le m-q_{\max}\). Equality need not hold.

*Proof.* If \(e\in E_{\mathrm{crit}}\) then \(\alpha(H-e)=\alpha+1\), so \(e\) lies in no jointly removable set. Thus \(e\notin F_\star\) and \(e\in E_\star\). ∎

### Theorem C2 (core criticality) — `ESTABLISHED`

Every edge of an \(\alpha\)-critical core \(H_\star\) is critical **relative to \(H_\star\)**: \(\alpha(H_\star-e)=\alpha+1\).

*Proof.* If some \(e\in E_\star\) satisfied \(\alpha(H_\star-e)=\alpha\), then \(F_\star\cup\{e\}\) would be jointly removable in \(H\) of size \(q_{\max}+1\). ∎

### Correction to Ass2 §5.2 caveat — `ESTABLISHED`

Ass2 warned that \(\|E_{\mathrm{crit}}\|\) “may be strictly larger than \(m-q_{\max}\)”. The correct comparison from C1 is the **opposite** inequality \(\|E_{\mathrm{crit}}\|\le m-q_{\max}\), and it can be **strict**. The primary budgeting object remains \(H_\star\), not \(H_{\mathrm{crit}}\).

### Concrete gap certificate (seed \(O\)) — `ESTABLISHED`

On \(O=\{0,49,75,83,98,101,117,119,121,159,269\}\) (\(n=11\), \(m=9\), \(\alpha=7\)):

| Quantity | Value |
|---|---|
| Individually critical | 5 edges |
| Individually removable | 4 edges: \((0,49,98),\ (49,75,101),\ (49,83,117),\ (49,159,269)\) |
| \(q_{\max}\) | **2** (e.g. \(F_\star=\{(49,83,117),(49,159,269)\}\)) |
| All 4 rem jointly | \(\alpha\) jumps \(7\to 8\) (**not** jointly removable) |
| \(\|E_{\mathrm{crit}}\|\) vs \(m-q_{\max}\) | \(5<7\) (strict) |
| Core edge-critical | yes (7 edges) |

Pairwise among the 4 rem edges: the only jointly removable pair is \(\{(49,83,117),(49,159,269)\}\); every other rem-pair raises \(\alpha\).

| Claim | Status |
|---|---|
| Individually removable ⇏ jointly removable | **`ESTABLISHED`** (Ass2 + \(O\) certificate) |
| \(E_{\mathrm{crit}}\subseteq E_\star\); can be strict | **`ESTABLISHED`** |
| Ass2 “\(\|E_{\mathrm{crit}}\|>m-q_{\max}\) possible” | **`REFUTED`** as stated (direction wrong) |

---

## 3) Which extremals are critical?

Exact MIS + single-edge deletion on store constructions:

| Construction | \(n\) | \(m\) | \(\alpha\) | \(\|E_{\mathrm{crit}}\|\) | \(q_{\max}\) | Fully edge-critical? |
|---|---:|---:|---:|---:|---:|---|
| Ma–Tang \(A_{\mathrm{base}}\) | 14 | 12 | 8 | 12 | **0** | **yes** |
| Self-similar seed \(O=S_0\) | 11 | 9 | 7 | 5 | 2 | no |
| \(S_1\) | 20 | 18 | 12 | 15 | \(\ge 1\) (in rem) | no |
| \(S_2\) | 29 | 27 | 17 | 24 | \(\ge 1\) (in rem) | no |
| Pasch \(\{0,4,7,8,9,14\}\) | 6 | 4 | 4 | 0 | 1 | no |
| \(\{0,2,3,6,10\}\) | 5 | 2 | 4 | 0 | 1 | no |

**Headline.** \(A_{\mathrm{base}}\) is a **large realizable fully edge-critical** AP-hypergraph (`ESTABLISHED` by exhaustive certificate). The self-similar tower is *not* fully critical at \(K=0,1,2\): a persistent removable fringe sits around the growing copy, while most edges remain critical.

Saturated min-CE prediction (Ass2): if a CE with \(m=L\) exists then it is fully critical. Existence at \(\{20,22,35,37\}\) remains **`INCOMPLETE`**.

---

## 4) Witnesses — arithmetic / geometry

### Theorem W ( Ass2, reused) — `ESTABLISHED`

Critical \(e\) ⇒ independent \(I\) in \(H-e\), \(\|I\|=\alpha+1\), \(e\subseteq I\), no other \(H\)-edge in \(I\).

### Certificate: all 12 \(A_{\mathrm{base}}\) witnesses — `ESTABLISHED`

For every edge \(e\) of \(A_{\mathrm{base}}\), the verifier finds an explicit 9-set \(I_e\) containing \(e\) and no other AP of \(A_{\mathrm{base}}\). Sample:

| Edge \(e\) | Witness \(I_e\) (unique AP \(=e\)) |
|---|---|
| \((0,136,272)\) | \(\{0,136,243,272,286,298,323,400,1056\}\) |
| \((243,246,249)\) | \(\{243,246,249,286,298,400,528,596,1056\}\) |
| \((272,400,528)\) | \(\{243,272,286,298,323,400,528,596,1056\}\) |

(Full list in the JSON certificate.)

**Geometric reading.** Under MidInj, each critical edge is a unique 3AP inside an otherwise Sidon \((\alpha+1)\)-set. The family \(\{I_e\}\) is a design-like cover of \(E_{\mathrm{crit}}\) by near-Sidon sets. Whether this design is **impossible** at saturated CE sizes \(20,22,35,37\) (or forces extra midpoints / \(F_7\) / MidInj failure) is **`INCOMPLETE`** — no nonexistence proof from the witness pattern alone in this audit.

### Removable regions — `ESTABLISHED` as structure in \(O\)

In \(O\), the four individually removable edges all touch the “outer” star through \(49\):
\[
(0,49,98),\ (49,75,101),\ (49,83,117),\ (49,159,269).
\]
Vertices appearing only in rem edges: \(\{0,49,269\}\) (the two global anchors plus the peripheral midpoint \(49\)). Critical edges form a tightly linked inner block on \(\{75,83,98,101,117,119,121,159\}\). After deleting a max joint \(F_\star\), two formerly removable edges \((0,49,98)\) and \((49,75,101)\) **enter the core** as newly critical — the removable region is not a pure pendant that peels cleanly in one shot.

| Claim | Status |
|---|---|
| Unique-AP witnesses for all \(A_{\mathrm{base}}\) edges | **`ESTABLISHED`** |
| Witness design forbids saturated CEs | **`INCOMPLETE`** / **`HYPOTHESIS`** |
| Removable fringe in \(O\) localized at anchor-adjacent star | **`ESTABLISHED`** (example, not a general theorem) |

---

## 5) Anchor rank vs \(H_{\mathrm{crit}}\) / cores

Phase XI AR: realizable MidInj ⇒ \(\mathrm{rank}(M)=m\), \(p=n-m\) anchors.

### Observations (certified on tested graphs) — `ESTABLISHED`

| Graph | \(m\) | \(p=n-m\) | \(\mathrm{rank}\) | Notes |
|---|---:|---:|---:|---|
| \(A_{\mathrm{base}}\) | 12 | 2 | 12 | fully critical; anchors \(\{0,1056\}\) |
| \(O\) full | 9 | 2 | 9 | anchors \(\{0,269\}\) |
| \(O\) core (\(m=7\)) | 7 | 4 | 7 | two rem midpoints become anchors |
| \(O\) \(H_{\mathrm{crit}}\) (\(m=5\)) | 5 | 6 | 5 | still full row rank |

**Theorem C3 (rank on spanning edge-subgraphs of a realization)** — `ESTABLISHED`

If \(H\) admits an injective partial realization and \(H'\) is obtained by deleting edges (same vertex set, MidInj inherited on remaining edges), then \(\mathrm{rank}(M(H'))=m(H')\) and the new anchor set is \(V\setminus\mathrm{im}\mu'\), of size \(n-m(H')\).

*Proof.* The surviving edges still satisfy the midpoint equations on the same realizing vector, so AR applies to \(H'\). ∎

**Consequence.** Passing to \(H_\star\) or \(H_{\mathrm{crit}}\) **increases** the anchor count by the number of deleted midpoints. Density floors on the core still give \(m(H_\star)\ge L(n,S)\) in a min CE (Ass2), hence \(p_\star=n-m(H_\star)\le n-L\). At saturated CE sizes this forces \(p_\star=n-L=2\) again — the core cannot grow anchors by deleting edges because there are no jointly removable edges.

| Claim | Status |
|---|---|
| Rank full on \(H_{\mathrm{crit}}\) / cores of tested realizations | **`ESTABLISHED`** |
| Core of saturated CE still has \(p=n-L\) (typically 2) | **`ESTABLISHED`** (conditional on CE existence) |
| Anchor growth from removable fringe is a CE-killer at 20/22 | **not claimed** |

---

## 6) Exact optimization certificates

Emitted by the verifier (exact `Fraction` / integer `ceil` / exhaustive MIS):

1. **Threshold identity** (shared with Ass4): \(9001/17000-9/17=1/17000\), and \(17/(3\cdot 17000)=1/3000\).
2. **\(A_{\mathrm{base}}\) package:** \(q_{\max}=0\); 12/12 edges critical; 12 unique-AP witnesses; \(\mathrm{rank}=12\); anchors \(\{0,1056\}\).
3. **\(O\) package:** joint≠individual; \(E_{\mathrm{crit}}\subsetneq E_\star\); explicit \(F_\star\); core criticality; ranks.
4. **\(S_K\) snapshot:** not fully critical for \(K=0,1,2\); positive \(q/n\gg 1/3000\) in-rem.
5. **Inclusion + core criticality** proved abstractly (C1–C2), matched by every tested example.

Path: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json`.

---

## 7) What Ass3 does *not* do

1. Does not forbid CE existence at saturated sizes via witness designs.
2. Does not prove a general structure theorem for removable regions beyond examples.
3. Does not finish OL-46/47 / \(\delta\ge 2\).
4. Does not claim \(H_{\mathrm{crit}}=H_\star\) in general (false; see \(O\)).

---

## 8) Verdict table (Ass3)

| ID | Statement | Status |
|---|---|---|
| C.1 | \(E_{\mathrm{crit}}\subseteq E_\star\); \(\|E_{\mathrm{crit}}\|\le m-q_{\max}\) | **`ESTABLISHED`** |
| C.2 | Every edge of \(H_\star\) is critical relative to \(H_\star\) | **`ESTABLISHED`** |
| C.3 | Ass2 direction “\(\|E_{\mathrm{crit}}\|>m-q_{\max}\)” | **`REFUTED`** |
| C.4 | Joint ≠ individual (\(O\) certificate) | **`ESTABLISHED`** |
| C.5 | \(A_{\mathrm{base}}\) fully edge-critical + 12 unique-AP witnesses | **`ESTABLISHED`** |
| C.6 | \(S_0,S_1,S_2\) not fully edge-critical | **`ESTABLISHED`** |
| C.7 | Rank full on cores / \(H_{\mathrm{crit}}\) of realizations; anchors increase by deleted midpoints | **`ESTABLISHED`** |
| C.8 | Witness design forbids saturated CEs | **`INCOMPLETE`** |
| C.9 | OL-46/47 / full \(\delta\ge 2\) | **`PRESERVED`** (`INCOMPLETE`) |
| C.10 | Independence from OPL | **`ESTABLISHED`** |

---

## 9) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-critical-core-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-universal-redundancy.md` | Ass4 sibling |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-ass3-ass4.json` | shared certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase12_ass3_ass4.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase12-session-report.md` | user-facing append |
