---
cursor:
  subagentId: "bc-10942c13-7af9-5952-8bb0-833d4b33c92c"
---

# Phase XIII Ass8 — Reweighted Henning–Yeo analysis

**Auditor:** worker `bc-10942c13-7af9-5952-8bb0-833d4b33c92c`  
**Task:** OL-68 (Ass8)  
**Date:** 2026-12-02 (America/Chicago)

**Priors:** Phase XI Ass1 (HY + conflict density); Phase XII Ass4 (universal redundancy / `9001/17000` review); Phase XIII Ass3 (combined potential \(P\)).

**Certificate / verifier:**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass8-reweighted-hy.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass8_reweighted_hy.py`

**Independence:** no OPL / `Erdos-757-Research` checkout. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

The public asterisked constant \(9001/17000\) comes from a claimed reweighting of Henning–Yeo:
\[
17000\,\tau\le 4009n+3990m+983h
\]
(for linear \(F_7\)-free 3-graphs with no 3-regular subhypergraph). This Project does **not** re-prove that inequality (no OPL). Granting it with midpoint saturation and \(h=0\) recovers exactly \(9001/17000\) as the leading constant — and, as a bonus, conditionally kills the classical saturated CE sizes \(20,22,35,37\). Combining the reweighting with edge floors \(m\ge L\), critical cores, potential \(P\), or degree-profile prunes does **not** produce a uniform constant strictly above \(9001/17000\): the forced credit is still \(O(1)\) (same obstruction as Phase XII/XIII redundancy). OL-46/47 stay open.

---

## 1) Public form (citation) — `ESTABLISHED`

**Source:** Tao optimization-constants page \(C_{5b}\) (`teorth.github.io/optimizationproblems/constants/5b.html`, accessed 2026-12-02):

> Reweighting of the Henning–Yeo transversal argument used in [MT26]: \(17000\,\tau\le 4009n+3990m+983h\) for linear, \(F_7\)-free 3-uniform hypergraphs with no 3-regular sub-hypergraph. Checked in Lean 4 (theorem `nine001_le_sSup`, file `Lab/Erdos757/LowerBoundK.lean`).

| Claim | Status |
|---|---|
| Public form quoted accurately | **`ESTABLISHED`** (citation) |
| Parameter \(h\) defined on the public page | **`INCOMPLETE`** — not defined there; treated here as a nonnegative integer weakening the \(\tau\) upper bound |
| “No 3-regular subhypergraph” automatic for every \((4,5)\) AP-hypergraph | **`INCOMPLETE`** (not checked independently) |
| Coefficients / proof re-derived without OPL | **`INCOMPLETE`** |

**Choi page note (Ass8 correction track).** Phase XII external review initially missed Choi; Phase XIII kickoff confirmed `aixiv.online/abs/2611.03584` exists (Zenodo `10.5281/zenodo.24651310`). That deposit remains **unaudited** here and is **not** a dependency of this RH analysis.

---

## 2) Exact consequences if RH is granted

Write MidInj anchors \(p:=n-m\) (so \(m=n-p\)). Then
\[
17000\tau\le 4009n+3990(n-p)+983h=7999n-3990p+983h,
\]
\[
\boxed{\alpha\ge\frac{9001n+3990p-983h}{17000}.}
\]
With the classical midpoint cap \(p\ge 2\) and \(h=0\):
\[
\alpha\ge\frac{9001n+7980}{17000}=\frac{9001}{17000}\,n+\frac{7980}{17000}.
\]

Exact identities (certificate):
\[
\frac{9001}{17000}-\frac9{17}=\frac1{17000},\qquad
3990\cdot 2=7980,\qquad
17000-7999=9001.
\]

| Claim | Status |
|---|---|
| Anchor form / \(m\le n-2\Rightarrow(9001n+7980)/17000\) | **`ESTABLISHED`** (conditional on RH+\(h=0\)) |
| Leading constant exactly \(9001/17000\) | **`ESTABLISHED`** (conditional) |

---

## 3) First-principles coefficient comparison (no OPL proof)

Classical HY scaled \(\times 1000\): \(17000\tau\le 5000n+3000m\).

Public RH (\(h=0\)): \(17000\tau\le 4009n+3990m\).

Difference of right-hand sides:
\[
(5000n+3000m)-(4009n+3990m)=990(n-m)+n.
\]
For every \(n\ge 1\) and every \(m\), this is \(\ge n>0\). So **if** RH holds with \(h=0\), its RHS is strictly smaller than classical HY\(\times 1000\) for all graphs — the reweighting is a uniform strengthening of the classical linear form, not merely a trade that helps only near \(m\approx n\).

The \(+983h\) term can erase that advantage when \(h\) is large:
\[
h\le\frac{991n-990m}{983}
\]
is required for RH to remain \(\le\) classical\(\times 1000\). At \(m=n-2\) this is \(h\le(n+1980)/983\).

**Moral.** The coefficients are internally consistent with a near-unit shift of weight from the \(n\)-slot toward the \(m\)-slot (\(\approx 990\)–\(991\) units on the \(17000\) scale), with a residual \(h\)-defect. This Project does **not** recover the LP/charging derivation that produces \(4009,3990,983\) exactly.

| Claim | Status |
|---|---|
| \(h=0\) RHS strictly dominates classical\(\times 1000\) | **`ESTABLISHED`** (arithmetic) |
| Public coefficients derived from HY charging / LP here | **`INCOMPLETE`** |

---

## 4) Beating \(9001/17000\) uniformly — threshold — `ESTABLISHED`

From the anchor form with total credit \(Q:=p+q_{\mathrm{eff}}\) (anchors + joint redundancy / core edge-deletion, plus any Ass3-style vertex ledger rewritten as edge credit):
\[
\frac\alpha n\ge\frac{9001}{17000}+\frac{3990Q-983h}{17000\,n}.
\]

- For each fixed \(n\), any \(Q\ge 1\) with \(h=0\) already sits strictly above \(9001/17000\).
- For a **uniform** constant \(c_*>9001/17000\), one needs some \(\varepsilon>0\) with
  \[
  \frac{3990Q-983h}{n}\ge\varepsilon\qquad\text{for all large instances.}
  \]
- In particular, to reach leading coefficient \(9002/17000\) with \(h=0\):
  \[
  3990Q\ge n\iff \frac Qn\ge\frac1{3990}.
  \]
  (Certificate: finite rows at \(n\in\{14,100,3990,3991,7980,12000\}\).)

Compare: the classical path needed \(Q/n>1/3000\) merely to *reach* \(9001/17000\). RH already sits at \(9001/17000\); beating it needs a linear density \(\ge 1/3990\).

Forced MidInj credit \(Q=p\ge 2\) is \(O(1)\). For \(n>7980\),
\[
\frac{9001n+7980}{17000n}\in\Bigl(\frac{9001}{17000},\frac{9002}{17000}\Bigr)
\]
and \(\to 9001/17000\). No larger uniform constant from forced anchors alone.

| Claim | Status |
|---|---|
| Threshold \(Q/n\ge 1/3990\) for leading \(9002/17000\) (\(h=0\)) | **`ESTABLISHED`** |
| Forced \(p\ge 2\) ⇒ uniform \(c_*>9001/17000\) | **`REFUTED`** |

---

## 5) Combinations vs \(9001/17000\) — cannot beat uniformly

### 5.1 \(m\ge L\) (conflict-density floors)

Larger \(m\) *increases* the RH right-hand side, hence *weakens* the \(\alpha\) lower bound. Using \(m\ge L\) as a substitute for \(m\) in the floor moves the wrong direction for constant improvement. (The floor \(L\) is valuable for CE *elimination* when \(L>n-2\), not for raising the universal ratio.)

| \(m\ge L\) raises universal \(c_*\) above \(9001/17000\) | **`REFUTED`** |

### 5.2 Critical cores / joint redundancy

Passing to an \(\alpha\)-critical core \(H_\star\) replaces \(m\) by \(m-q_{\max}\) (equivalently raises \(Q\) by \(q_{\max}\)). Phase XII: \(A_{\mathrm{base}}\) has \(q_{\max}=0\). Realizable fully edge-critical examples exist, so core-reduction adds **no universal linear credit**.

| Critical cores ⇒ uniform \(>9001/17000\) | **`REFUTED`** |

### 5.3 Combined potential \(P\) (Ass3)

Ass3 packs \(P=p+e(X)-4t+q\). Under RH the vertex-deletion ledger softens:
\[
17000(\tau-t)\le 4009(n-t)+3990(m-e)+983h'
\implies 17000\tau\le 4009n+3990m+983h'+12991\,t-3990\,e,
\]
break-even \(e/t>12991/3990\) (classical was \(4\)). Even with that softer ledger, forced ingredients still give only \(P=O(1)\) on midpoint-saturated / no-high-degree examples (Ass3 C3; Ass4 vacuous on \(\Delta\le 4\)).

| Forced \(P\) ⇒ uniform \(>9001/17000\) under RH | **`REFUTED`** |

### 5.4 Degree profiles

Saturated size-min CEs have \(\Delta\le 4\) (Phase XII Ass2/5). High-degree prune credit is empty on that branch. Degree-profile reweighting beyond public RH was not derived here (would need the HY charging scheme / OPL).

| Deg-profile prune beats \(9001/17000\) uniformly on saturated CEs | **`REFUTED`** (vacuous feed) |

### 5.5 Summary obstruction

**Theorem R-U.** Granting the public RH, none of \(\{m\ge L,\;H_\star,\;P,\;\Delta\text{-prune}\}\) yields a uniform constant \(c_*>9001/17000\) from *forced* ingredients alone. The obstruction is the same as Phase XII Ass4 / Phase XIII Ass3: no universal linear credit density.

| Uniform \(>9001/17000\) via RH + listed combinations | **`REFUTED`** as a method |
| Unconditional \(c_*>9/17\) independently of RH | **`INCOMPLETE`** (RH itself unproved here) |

---

## 6) Conditional CE consequences under RH — `CONDITIONAL`

Assume RH with \(h=0\) and MidInj \(m\le n-2\). Size-min CE at jump residue \(n\) needs
\[
m\ge L_{\mathrm{RH}}(n):=\Bigl\lceil\frac{17000\tau_{\mathrm{CE}}-4009n}{3990}\Bigr\rceil,\qquad \tau_{\mathrm{CE}}=n-g(n)+1.
\]

**Certificate (\(n\le 500\) jump residues):**

| Class | Classical HY | Public RH (\(h=0\)) |
|---|---|---|
| Impossible (\(L>\ n-2\)) | 14 sizes: \(1,2,4,6,8,10,11,13,15,17,19,24,26,28\) | 18 sizes: classical list **plus** \(20,22,35,37\) |
| RH-only new kills | — | \(20,22,35,37\) |

Spot-check \(n=20\): \(\tau_{\mathrm{CE}}=9\), \(17000\cdot 9=153000\), while \(4009\cdot 20+3990\cdot 18=152000\), so \(L_{\mathrm{RH}}=19>18=n-2\).

These four sizes were exactly the classical “need \(m=n-2\)” band (Phase XI Ass1). **If** RH holds, they become impossible as size-min CEs.

RH still does **not** force \(\alpha\ge g(n)\) for large jump \(n\): \(9001/17000<5/9\), and the certificate lists many \(n<200\) survivors under the \(m\le n-2\) alpha floor (first at \(n=29\)).

| Claim | Status |
|---|---|
| RH+\(h=0\)+\(m\le n-2\) kills \(n\in\{20,22,35,37\}\) as size-min CEs | **`CONDITIONAL`** on RH |
| RH forces \(\alpha\ge\lceil 5n/9\rceil\) for all large jump \(n\) | **`REFUTED`** (even granting RH) |

---

## 7) What this does *not* do

1. Does not prove \(17000\tau\le 4009n+3990m+983h\).
2. Does not define \(h\) from first principles / recover Lean `HenningYeoK`.
3. Does not prove “no 3-regular subhypergraph” for all \((4,5)\) AP-hypergraphs.
4. Does not raise the Project’s *independently established* constant above \(9/17\).
5. Does not finish OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\).
6. Does not audit Choi’s finite-\(f(n)\) deposit.

---

## 8) Verdict table (Ass8)

| ID | Statement | Status |
|---|---|---|
| R.1 | Public RH form quoted; \(9001/17000\) is the \(h=0\), \(m\le n-2\) leading constant | **`ESTABLISHED`** (citation + arith) |
| R.2 | Anchor form \(\alpha\ge(9001n+3990p-983h)/17000\) | **`ESTABLISHED`** (cond. on RH) |
| R.3 | \(h=0\) RHS strictly dominates classical HY\(\times 1000\) | **`ESTABLISHED`** |
| R.4 | Uniform \(>9001/17000\) needs linear credit \(Q/n\ge 1/3990\) (\(h=0\), for leading \(9002/17000\)) | **`ESTABLISHED`** |
| R.5 | RH+\(m\ge L\) / cores / \(P\) / deg-prune ⇒ uniform \(>9001/17000\) | **`REFUTED`** |
| R.6 | Conditional new CE kills \(\{20,22,35,37\}\) under RH+\(h=0\) | **`CONDITIONAL`** |
| R.7 | RH forces \(\alpha\ge g(n)\) asymptotically | **`REFUTED`** (even granting RH) |
| R.8 | Reweighted inequality proved independently (no OPL) | **`INCOMPLETE`** |
| R.9 | Unconditional Project constant \(>9/17\) | **`INCOMPLETE`** |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 9) Paths

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-reweighted-hy-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass8-reweighted-hy.json` | exact-arith certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass8_reweighted_hy.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing Ass8 append |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-universal-redundancy.md` | prior RH review (Ass4) |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-conflict-density-audit.md` | classical \(L\) floors |
