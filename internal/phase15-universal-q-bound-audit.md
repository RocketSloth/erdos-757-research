---
cursor:
  subagentId: "bc-6d2f5c8e-6862-51f2-ab9d-f80350a80629"
---

# Phase XV Ass8 — Universal \(Q\) lower bound from EX / QI / MR / full-star

**Auditor:** worker `bc-6d2f5c8e-6862-51f2-ab9d-f80350a80629`  
**Task:** OL-82 (Ass8)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer / `Fraction` arithmetic only.

**Priors (store only):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-private-edge-exchange-audit.md` (EX1/EX2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-exchange-inequalities-audit.md` (QI; QI.2 promoted)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-matching-resilience-audit.md` (MR1–3)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-full-star-packing-audit.md` (FS)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-construction-grouping-census.md` (\(S_K\): \(Q=3+K\), one credit / 9 verts)

**Certificate / verifier:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass8-universal-q-bound.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass8_universal_q_bound.py`

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| UQ.0 | Ass4 QI.2 promotion (EX1 prior) | **`ESTABLISHED`** (re-sync) |
| UQ.1 | EX+QI alone ⇒ uniform \(Q\ge n/9\) or \(Q/n\ge 501/8500+\varepsilon\) | **`REFUTED`** (obstruction) |
| UQ.2 | MR1–3 alone ⇒ same | **`REFUTED`** (obstruction) |
| UQ.3 | FS.1–9 alone ⇒ same | **`REFUTED`** (obstruction) |
| UQ.4 | Combined EX/QI/MR/FS toolkit ⇒ same | **`REFUTED`** (obstruction) |
| UQ.5 | Exchange-critical decompositions force one-credit-per-nine universally | **`REFUTED`** (obstruction) |
| UQ.6 | Self-similar \(S_K\) one-credit/9 as asymptotic wall for the toolkit | **`ESTABLISHED`** |
| UQ.7 | Exact gap \(1/9-501/8500=3991/76500\) | **`ESTABLISHED`** |
| UQ.8 | Improved universal constant claimed | **`NOT CLAIMED`** |
| — | OL-46/47 | **`INCOMPLETE`** (preserved) |

**Bottom line.** Phase XV’s exchange / inequality / matching-resilience / full-star package does **not** prove \(Q\ge n/9\) or any uniform margin \(Q/n\ge 501/8500+\varepsilon\). The obstruction is mathematical, not a search failure: QI’s feasible region includes the spread profile \(k_x\le 1\) (no exchange clusters), MR adds no linear charge, full-star floors are conditional on packings that need not exist, and the self-similar tower \(S_K\) realises exactly one net \(Q\)-credit per nine vertices with \(Q/n\to 1/9\), so any inequality system satisfied by every \(S_K\) cannot force a uniform density strictly above \(1/9\).

---

## 0) Layman’s summary

The Phase XV toolkit can force extra bolts when several owners share one outsider, can keep two-hinge matchings almost perfect after deleting a conflict or two, and can raise Sidon credit when you scoop out entire stars — but none of that guarantees a universal density past the known self-similar tower. That tower glues copies of an eleven-point seed and gains **exactly one** credit for every nine new numbers, sliding forever toward (but never below) one-ninth credit per vertex. Spreading private bolts so no two owners share an outsider is still allowed by the exchange lemmas, and without forced star-scoops the credit floor stays a constant. So the toolkit cannot push every host past the tower’s wall.

---

## 1) Targets (exact)

Ass2 / Ass4 threshold dictionary (exact `Fraction`):
\[
\alpha\ge\frac{5n}{9}\iff Q\ge\frac{n}{9},\qquad
\frac{\alpha}{n}\ge\frac{9001}{17000}\iff\frac{Q}{n}\ge\frac{501}{8500}.
\]
A uniform margin \(\varepsilon>0\) past \(9001/17000\) needs
\[
\frac{Q}{n}\ge\frac{501}{8500}+2\varepsilon
\]
in the Ass2 ledger (session shorthand: \(501/8500+\varepsilon\) for a positive additive margin on \(Q/n\)).

Exact gap:
\[
\frac19-\frac{501}{8500}=\frac{3991}{76500}.
\]

Self-similar census (Phase XIV Ass6): \(n=11+9K\), \(Q=3+K\),
\[
\frac{Q}{n}=\frac{3+K}{11+9K}=\frac19+\frac{16}{9(11+9K)}\to\frac19
\]
from above; slack \(9\alpha-5n=8\) constant.

---

## 2) Ass4 QI.2 promotion — UQ.0 — `ESTABLISHED`

Ass1 proved EX1. Ass4’s binom injection (proof already written under EX1 + linearity) is therefore unconditional:
\[
\sum_x\binom{k_x}{2}\le e_2.
\]
Ass2/Ass3 likewise promote QI.EX2 (\(k_x\le 4\) beyond \(\Delta\le 4\)) and QI.rigid4 (attained on \(A_{15}\); min-CE incompatible). Header + scoreboard in the Ass4 audit and the Ass4 cert/verifier were re-synced this session. Uniform \(Q\) from QI alone remains **`INCOMPLETE`**.

---

## 3) Obstruction from EX + QI — UQ.1 — `REFUTED` as a proof path

**Feasible region.** EX1/EX2 + QI.1–4/Δ constrain the singleton-private system \(P\) of an essential min transversal. Write \(s=\lvert P\rvert\), \(B=\sum\binom{k_x}{2}\). Then (QI.1–2, QI.3):
\[
\sum k_x=2s,\qquad B\le e_2,\qquad m\ge(2\tau-s)+B.
\]
On \(p=2\) (\(m=n-2\)):
\[
\alpha\ge\frac{n+2+B-s}{2},\qquad
B-s=\sum_x\frac{k_x(k_x-2)}{2}.
\]
Per outsider: \(k=1\mapsto -1/2\), \(k=2\mapsto 0\), \(k=3\mapsto 3/2\), \(k=4\mapsto 4\).

**Spread profile is EX/QI-legal.** Taking all \(k_x\in\{0,1\}\) (no two singleton-private owners share an outsider) yields \(B=0\), \(B-s=-s\). EX1 is vacuously true (no shared outsider to fire). EX2 is vacuous. QI.2 holds as \(0\le e_2\). This profile is realised on named hosts (e.g. random linear \((4,5)\) rows with \(k_{\max}\le 1\); Ass4 cert).

**Consequence.** The \(p=2\) bound collapses to \(\alpha\ge(n+2-s)/2\). Beating \(5n/9\) would need \(B-s\ge(n-18)/9\); under the spread profile this is \(-s\ge(n-18)/9\), impossible for large \(n\) (right-hand side \(\to+\infty\), left \(\le 0\)). Therefore EX+QI **cannot** force \(Q\ge n/9\) on every \(p=2\) host.

**Margin past \(501/8500\).** Same obstruction: the inequalities do not force \(B-s=\Omega(n)\). No improved universal constant follows from EX+QI.

| Claim | Status |
|---|---|
| Spread \(k_x\le 1\) feasible under EX1/2 + QI | **`ESTABLISHED`** |
| EX+QI ⇒ universal \(Q\ge n/9\) | **`REFUTED`** |
| EX+QI ⇒ \(Q/n\ge 501/8500+\varepsilon\) | **`REFUTED`** |

---

## 4) Obstruction from MR — UQ.2 — `REFUTED` as a proof path

MR1–3 (Ass5) are Tutte / matching-extendability statements for the conflict graph \(G=L(H)\) when \(p=2\):
- \(m\) odd ⇒ factor-critical (single deletion leaves a PM);
- \(m\) even ⇒ two-deletion PM unless exactly two odd residual components;
- deg-2-labeled adjacencies lie in some PM.

These constrain \(\mathrm{def}(G)\) and residual deficiencies after deleting \(\le 2\) conflicts. Combined with Ass3 they recover only the empty-packing floor \(Q\ge\lceil p/2\rceil=1\) on \(p=2\) hosts — a **constant**, not a linear density. No identity in MR produces \(t,u,d\) charge of size \(\Omega(n)\).

| Claim | Status |
|---|---|
| MR ⇒ universal \(Q\ge n/9\) or margin | **`REFUTED`** |

---

## 5) Obstruction from full-star packing — UQ.3 — `REFUTED` as a proof path

FS.3: whenever a full-star packing with parameters \((t,u,z)\) exists,
\[
Q\ge\Bigl\lceil\frac{p+u+z}{2}\Bigr\rceil.
\]
This is **conditional on existence**. Empty packing: \(Q\ge\lceil p/2\rceil\). Pasch has no deg-3/4 vertex (Ass6 cert: empty packing only). Nothing in EX/QI/MR forces a packing with \(u+z=\Omega(n)\). Hence FS cannot upgrade to a host-independent linear floor.

| Claim | Status |
|---|---|
| FS conditional floors | **`ESTABLISHED`** (Ass6) |
| FS ⇒ universal \(Q\ge n/9\) or margin | **`REFUTED`** / **`NOT CLAIMED`** (Ass6 FS.10) |

---

## 6) Combined toolkit — UQ.4 — `REFUTED`

**Conjunction.** EX/QI may fire forced \(e_2\) edges when \(k_x\ge 2\), but the toolkit still admits hosts (or transversals) with \(k_x\le 1\). MR controls local matchings independently of exchange multiplicity. FS raises \(Q\) only when stars are present. The intersection of the three constraint systems therefore still contains:
- \(p=2\) hosts with empty / sparse star packings (\(Q\) floor \(=1\));
- essential transversals with spread private edges (\(B=0\));
- and, asymptotically, every \(S_K\) (next section).

No combination identity of the form “EX-mass + MR-parity + FS-charge \(\Rightarrow Q=\Omega(n)\)” is available from Ass1–6 statements.

| Claim | Status |
|---|---|
| Combined Phase XV toolkit ⇒ universal \(Q\ge n/9\) or \(501/8500+\varepsilon\) | **`REFUTED`** |

---

## 7) Exchange-critical decompositions / one-credit-per-nine — UQ.5–UQ.6

### Attempted interpretation

One might hope: exchange-critical clusters (outsiders with \(k_x\ge 2\), or rigid \(k_x=4\)) decompose every host into \(S_K\)-like layers, each contributing one net \(Q\)-credit per nine vertices, whence \(Q\ge n/9\).

### Why this fails — precise obstruction

1. **Exchange-critical structure is not forced.** EX1 fires only when singleton-private owners **share** an outsider. The spread profile \(k_x\le 1\) is EX-legal and QI-tight at \(B=0\). So the toolkit does not force any exchange-critical cluster at all — the opposite of a universal decomposition into exchange blocks.

2. **Rigid \(k=4\) is optional and anti-CE.** Ass3 attains \(k_x=4\) on \(A_{15}\) with \(\alpha=11\), \(Q=7\), \(n=15\) (\(Q/n=7/15>1/9\)), but \(\alpha=11>g(15)-1=8\), so the sharp exchange host is min-CE incompatible. Presence of a rigid cluster does not correlate with near-\(5/9\) density in the direction needed for a CE obstruction.

3. **One-credit-per-nine is a construction wall, not a theorem.** Phase XIV CG.2–CG.5: along \(S_K\), \(\Delta n=9\), \(\Delta Q=1\), so
   \[
   \frac{Q}{n}=\frac{3+K}{11+9K}\to\frac19
   \]
   with exact excess \(16/(9(11+9K))\). This shows \(\liminf Q/n\) over store constructions equals \(1/9\). It does **not** assert that every host decomposes into chargeable 9-vertex units. Promoting construction \(\to\) universal lower bound would require a structural theorem (every MidInj / \((4,5)\) host contains an \(S_K\)-like chargeable subunit) that EX/QI/MR/FS do not supply.

4. **Asymptotic incompatibility with margins above \(1/9\).** Any inequality system true of every \(S_K\) can force at most \(Q/n\ge 1/9\) in the limit. In particular:
   - if \(\varepsilon>3991/76500\), then \(501/8500+\varepsilon>1/9\), and \(S_K\) eventually violates the target (e.g. \(\varepsilon=2\cdot 3991/76500\) fails already at \(K=3\): \(Q/n=3/19<12491/76500\));
   - if \(0<\varepsilon\le 3991/76500\), the target is \(\le 1/9\), and proving it uniformly is at most the \(Q\ge n/9\) problem (equality case \(\varepsilon=3991/76500\)); the toolkit still fails by §§3–6 because it does not force \(Q=\Omega(n)\) on a general host.

| Claim | Status |
|---|---|
| Exchange-critical ⇒ universal one-credit/9 | **`REFUTED`** |
| \(S_K\) one-credit/9 asymptotic wall for toolkit | **`ESTABLISHED`** |
| Gap \(3991/76500\) | **`ESTABLISHED`** |

---

## 8) What Ass8 does *not* do

1. Does **not** claim any improved universal constant — **`NOT CLAIMED`**.
2. Does **not** reopen Ass1–7 theorems; uses them as input (QI.2 promoted only).
3. Does **not** finish OL-46/47 / strict \(5/9\).
4. Does **not** claim \(S_K\) is a counterexample to \(Q\ge n/9\) (it satisfies \(Q>n/9\) for all finite \(K\)).
5. Does **not** replace the need for new structure (beyond EX/QI/MR/FS) to prove universal \(Q\ge n/9\).

---

## 9) OL-46/47 preservation

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / multi-pair B | **`INCOMPLETE`** preserved |
| Universal \(Q\ge n/9\) / margin past \(9001/17000\) | **`INCOMPLETE`** (toolkit obstruction recorded) |
| Ass1–7 Phase XV package | **`ESTABLISHED`** (independent; no OL-46 input) |

---

## 10) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase15-universal-q-bound-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase15-ass8-universal-q-bound.json` | exact-Fraction obstruction certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase15_ass8_universal_q_bound.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase15-session-report.md` | user-facing Ass8 + inventory |
| Ass4 re-sync | `internal/phase15-exchange-inequalities-audit.md` + Ass4 cert/script |
