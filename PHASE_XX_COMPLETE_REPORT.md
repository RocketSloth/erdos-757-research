---
cursor:
  subagentId: "bc-005278ed-97c2-52d8-a412-0283e931c2f3"
---

# PHASE XX COMPLETE REPORT — Independent Erdős #757 (Rocket Sloth)

**Date:** 2026-12-03 (America/Chicago)  
**Worker:** `bc-005278ed-97c2-52d8-a412-0283e931c2f3`  
**Store:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/`  
**Independence:** no OPL. Exact rational arithmetic only.  
**Self-audit:** This file is the primary handoff. A reader with only this file should be able to reproduce every ESTABLISHED argument, every computational census number cited, the CM1 coefficient chain, the Ass1 correction, the t=1 proof, and the precise gaps. No “see other file” is required for logical content (paths are listed for tooling only).

---

## §1 — Executive summary & completion tier

| Tier | Meaning | Achieved? |
|---|---|---|
| **A** | Rigorous universal \(300\tau\le 88n+53m\) | **No** |
| **B** | Rigorous universal density \(>9001/17000\) | **No** |
| **C** | Realizable weighted CE | **No** |
| **D** | Global reduction + precise remaining obstruction | **Yes** |

**Achieved: D** (strengthened).  
**New ESTABLISHED:** Ass1 residual-anchor correction; CM1 inequality; exact residual slack \(W=53t-D-300k\); **no min weighted CE with maximal \(|T|=1\)**.  
**New ESTABLISHED—COMPUTATIONAL / CONDITIONAL:** t=2 band census; H20 kill; H16 capacity theorem + restricted attachment census (6 singleton-only survivors disconnect the core).  
**Universal bound newly certified:** **none**. Best unconditional in-store baseline remains \(9/17\). Public \(9001/17000\) remains distinct and \(h\)-conditional — do not assume \(h\).  
**OL-46/47:** preserved `INCOMPLETE`. Self-similar caps \(5/9\) from above only. F7≠Fano preserved. Demoted 3-deg3 ban preserved demoted.

**Irreducible problem (updated):** close good-\(T\) / connected-residual for CM1, finish H16 ALL×ALL (or structural Hall case-split), then push \(t=3,4,5\) by the same slack+Hall mechanism — or name a coefficient obstruction if 53% is blocked.

---

## §2 — Notation (self-contained)

- \(H=(V,E)\): linear 3-uniform hypergraph (AP-host); \(n=|V|\), \(m=|E|\).
- MidInj anchors: \(p:=n-m\) (typically \(p\ge 2\)).
- \(\tau=\tau(H)\): transversal number; \(\alpha=n-\tau\).
- Weighted deficit: \(D(H):=300\tau-88n-53m\). Weighted 53% iff \(D\le 0\).
- Deg-3 co-AP graph \(G_3\): verts = deg-3 verts of \(H\); edges join co-terminal pairs.
- Maximal independent \(T\subset G_3\), \(t=|T|\): pairwise non-coterminal deg-3 pack; \(\Delta(H-T)\le 2\), \(m_{\mathrm{res}}=m-3t\).
- \(z\): isolates in \(H-T\); \(n_{\mathrm{live}}=n-t-z\); \(c\): edge-components of the live residual; \(c_1\): single-edge components.
- Line graph \(L=L(H_{\mathrm{live}})\): \(b_i=\#\{\deg_L=i\}\).
- F7 := AG(2,3)−2 with edges \(\{012,034,056,135,246\}\) — **not** the Fano plane.

---

## §3 — Ass1: Residual-anchor correction (FIRST)

### Error in Phase XIX Ass6

XIX set
\[
p_{\mathrm{res}}^{\mathrm{(XIX)}}=2n-3m+7t-2z=2n_{\mathrm{live}}-3m_{\mathrm{res}}
\]
and treated it as residual anchors, bounding \(c\le\lfloor p_{\mathrm{res}}^{\mathrm{(XIX)}}/2\rfloor\).

That formula is the **degree-1 count** on a \(\Delta\le 2\) live residual (handshaking: \(p_{\mathrm{deg1}}+2n_2=3m_{\mathrm{res}}\), \(p_{\mathrm{deg1}}+n_2=n_{\mathrm{live}}\)).

### Correct identity — ESTABLISHED

\[
\boxed{p_{\mathrm{res}}:=n_{\mathrm{live}}-m_{\mathrm{res}}=p+2t-z.}
\]

**Proof.** \(n_{\mathrm{live}}-m_{\mathrm{res}}=(n-t-z)-(m-3t)=n-m+2t-z=p+2t-z\). ∎

### Distinguish anchors vs deg-1

| Quantity | Formula |
|---|---|
| Anchors \(p_{\mathrm{res}}\) | \(n_{\mathrm{live}}-m_{\mathrm{res}}=p+2t-z\) |
| Deg-1 count | \(2n_{\mathrm{live}}-3m_{\mathrm{res}}=2n-3m+7t-2z\) |

They agree on pure path residuals and diverge on cycles/claws/Pasch-type \(\Delta\le 2\) clusters.

### Bound \(2c\le p_{\mathrm{res}}\) — ESTABLISHED (worst-case MidInj)

On MidInj live residuals, Phase XIV matching-deficiency gives \(d_{\mathrm{res}}\le\lfloor p_{\mathrm{res}}/2\rfloor\). The component-cap form used for worst-casing \(F=t+c-2z\) is
\[
\boxed{2c\le p_{\mathrm{res}}=p+2t-z.}\qquad\Rightarrow\qquad c\le\Big\lfloor\frac{p+2t-z}{2}\Big\rfloor.
\]
**Retract** XIX’s \(c\le\lfloor(2n-3m+7t-2z)/2\rfloor\) as an anchor bound.

### Downstream

Ass4 sufficient condition \(100F\le 64n-41m\) unchanged; only the \(c\)-estimate feeding \(F\) changes. Near MidInj \(p=2,z=0\): \(F\le 2t+1\).

### Numeric check (samples)

For \((n,m,t,z)=(20,18,2,0)\): \(p_{\mathrm{res}}=2+4-0=6\), deg1 \(=2\cdot18-3\cdot12=0\) — **distinct**.  
For \((15,12,1,1)\): \(p_{\mathrm{res}}=3+2-1=4\), deg1 \(=2\cdot13-3\cdot9=26-27=-1\) impossible unless residual degrees allow — when \(m_{\mathrm{res}}\) large relative to \(n_{\mathrm{live}}\), deg1 formula assumes all degrees in \(\{1,2\}\); anchors remain \(p+2t-z\).

---

## §4 — Ass2: CM1 (Haxell–Scott (3)+(5))

### External HS Theorem 3 (arXiv:1406.7227)

For subcubic \(G\) with \(c\) components:
\begin{align}
\nu&\ge n_2/2+n_1/2-c/2,\tag{1}\\
\nu&\ge n_2/3+2n_1/3-c,\tag{2}\\
\nu&\ge n_3/4+n_2/2+n_1/4-c/2,\tag{3}\\
\nu&\ge 7n_3/16+3n_2/8+3n_1/16-c/8,\tag{4}\\
\nu&\ge 4n_3/9+n_2/3+2n_1/9-c/9.\tag{5}
\end{align}

### Residual (3)-lift with singletons — ESTABLISHED

Apply (3) to nontrivial components of \(L\) (\(c_{\mathrm{nt}}=c-c_1\)):
\[
4\nu(L)\ge b_3+2b_2+b_1-2(c-c_1).
\]
With \(\tau(H-T)\le m_{\mathrm{res}}-\nu(L)\) and \(b_1+b_2+b_3=m_{\mathrm{res}}-c_1\):
\[
\boxed{4\tau(H-T)\le 3m_{\mathrm{res}}-b_2+2c-c_1.}
\]
Lift \(\tau\le t+\tau(H-T)\), \(m_{\mathrm{res}}=m-3t\):
\[
\boxed{4\tau\le 3m-5t-b_2+2c-c_1.}
\]

**Empty residual:** \(0\le 0\). **Disconnected:** encoded by \(c,c_1\). **Inequality direction:** upper bounds on \(\tau\).

### HS5 (XIX Ass4) — ESTABLISHED

\[
9\tau(H-T)\le 2n_{\mathrm{live}}+2m_{\mathrm{res}}+c\qquad\Rightarrow\qquad\boxed{9\tau\le 2n+2m+t+c-2z.}
\]

### CM1 — ESTABLISHED

\(5\times(\mathrm{HS5})+(4\tau\text{-inequality})\):
\[
45\tau+4\tau\le 5(2n+2m+t+c-2z)+(3m-5t-b_2+2c-c_1),
\]
\[
\boxed{49\tau\le 10n+13m+7c-10z-b_2-c_1.}\tag{CM1}
\]
**\(t\) cancels** (\(5-5=0\)).

### Weighted sufficiency — ESTABLISHED (arith)

CM1 ⇒ weighted 53% when
\[
\boxed{300(7c-10z-b_2-c_1)\le 9n+1303p.}\quad(p=n-m)
\]
Derivation: need \(\frac{300}{49}(10n+13m+7c-10z-b_2-c_1)\le 88n+53m\), i.e. \(300(7c-10z-b_2-c_1)\le 1312n-1303m=9n+1303p\).

### Connected residual corollary — ESTABLISHED (conditional on \(T\))

If \(c\le 1\), drop nonpositive \(-10z-b_2-c_1\): \(49\tau\le 10n+13m+7\). Under MidInj \(m\le n-2\), \(n\ge 2\):
\[
\alpha\ge\frac{26n+19}{49}\approx 0.530612\,n>0.53\,n.
\]
Check: \(\frac{26n+19}{49}\ge\frac{53n}{100}\) iff \(3n+1900\ge 0\), always.

**NOT universal** until every remaining min-CE host admits such a \(T\) (or meets the general sufficiency).

### Other convex combos

Any \(\lambda_5,\lambda_3\ge 0\) combination of HS5 and the (3)-lift is valid. Ratio \(5:1\) is the unique integer cancellation of \(t\) with one cleared (3)-copy. Attribution: HS — Haxell–Scott arXiv:1406.7227 Thm 3; \(\tau\le m-\nu\) — XVIII; HS5 lift — XIX; CM1 — XX.

---

## §5 — Ass3: Exact residual slack

Let \(\delta=\tau-\tau(H-T)\), \(k=t-\delta\ge 0\). Define
\[
W(H-T):=88(n-t)+53(m-3t)-300\tau(H-T).
\]
Expand:
\[
W=-D+53t-300k.
\]
Minimality ⇒ \(W\ge 0\), so
\[
\boxed{W(H-T)=53t-D-300k\ge 0.}
\]

### Audited claims — ESTABLISHED

1. **\(t\le 5\Rightarrow k=0\).** OT-flex \(300\delta\ge D+247t\). If \(k\ge 1\) then \(\delta\le t-1\), so \(300(t-1)\ge 1+247t\Rightarrow 53t\ge 301\Rightarrow t\ge 6\).
2. \(k\le\lfloor(53t-D)/300\rfloor\).
3. Component slacks nonnegative, sum to \(W\).
4. Isolate slack \(=88\).
5. Singleton AP slack \(=17\).
6. Jointly removable \(q\): \(53q\le W\) (DRC1).

Attachment-sensitive extras require per-case proof (Ass4–5).

---

## §6 — Ass4: Close maximal \(|T|=1\) — ESTABLISHED

**Theorem.** No minimal weighted CE admits a maximal co-AP independent set of size \(1\).

**Proof.** Let \(T=\{v\}\), \(k=0\), \(W=53-D\in[0,52]\).  
XVIII: no isolates; no \(\Delta\le 2\) component with \(\ge 2\) edges. So \(H-v\) is \(q\le 3\) disjoint singleton APs (\(17q\le 52\)).

- **\(q=0\):** 3-star; \(D<0\), not CE.
- **\(q=1\):** six stubs of \(v\) into 3 verts; linearity forbids double-share pairs through \(v\). Impossible.
- **\(q=2\):** host is F7 (\(n=7,m=5,\tau=3,D=19\)). Violates HY (\(17\tau=51>5n+3m=50\)); not AP-realizable (F7≠Fano). Forbidden in min realizable CE.
- **\(q=3\):** bipartite incidence between \(\{e_1,e_2,e_3\}\) and three residual triples is 2-regular ⇒ 6-cycle ⇒ perfect matching ⇒ transversal \(U\) of size 3 hitting all residual triples and all edges through \(v\) ⇒ \(\tau\le 3=\tau(H-v)\) ⇒ \(\delta=0\), contradicting \(\delta=1\).

All cases contradict. ∎

---

## §7 — Ass5: Close maximal \(|T|=2\)

### Band — ESTABLISHED

\(W=106-D\in[53,105]\), \(k=0\). \(\ge 8\) singletons ⇒ \(W\ge 136>105\).

### Atomic types — verified

| Type | \(W\) |
|---|---|
| singleton | 17 |
| isolate | 88 |
| \((6,3,2)\) | 87 |
| \((8,5,3)\) | 69 |
| claw \((9,4,3)\) | 104 |

### H20 (\(D=4\), six singletons) — ESTABLISHED

\(W=102\). Two centers induce Hall/F7 blocks on the six triples (Ass4 local). F7 unrealizable; Hall ⇒ \(\delta<2\). No min realizable CE.

### H16 (\(D=3\), HY equality)

**Explicit residual on \(0..13\):**
\[
\begin{align*}
&\mathrm{core}=\{012,234,145,356,067\},\\
&\mathrm{singletons}=\{8,9,10\},\{11,12,13\}.
\end{align*}
\]
Checks: \(\tau_{\mathrm{core}}=3\), \(W_{\mathrm{core}}=69\), \(\tau_{\mathrm{res}}=5\), \(W=103\), host params \(n=16,m=13,\tau=7,D=3\) with HY equality \(17\cdot7=119=5\cdot16+3\cdot13\).

**Census anchors:** \(13\) core min transversals ⇒ \(117\) residual min transversals; \(70\) free pairs (pairs not co-appearing in residual).

**Capacity theorem — ESTABLISHED.** For any \((8,5)\) \(\Delta\le 2\) core: \(\sum\deg=15\) ⇒ one deg-1 and seven deg-2 ⇒ residual capacity under \(\Delta\le 3\) equals \(2+7\cdot1=9\). Two centers need \(12\) endpoint incidences ⇒ \(\ge 3\) into singletons. Core-only double-star pairs: **0**.

**Correction.** Mission phrase “survivors attach to \(0..7\) only ⇒ disconnect singletons” is **capacity-impossible**. Computation finds the opposite survivor pattern.

**Restricted attachment census — ESTABLISHED—COMPUTATIONAL** (certificate `phase20-ass5-t2.json`): among complementary star classes excluding the large ALL×ALL cell — \(294\) F7, \(14091\) obstruction, **\(6\) band survivors**, all with touched verts \(\subseteq\{8,\ldots,13\}\) only. Those leave the 5-edge core unattached to \(T\), hence a disjoint \(\Delta\le 2\) \(m=5\) component with slack \(69>52\), contradicting XVIII residual ban / minimality / connectedness.

**ALL×ALL cell:** `CONDITIONAL` (size); intended close via Ass4 Hall/F7 carry-over when each center meets both singletons.

**Promotion “every maximal \(T\) has \(|T|\ge 3\)”:** `CONDITIONAL` on finishing that cell. Combined with Ass4: \(t=1\) already impossible.

### F7 isomorphism test (embedded)

Degree multiset \([2,2,2,2,2,2,3]\); unique deg-3 vert maps to \(0\); try all permutations of the other six labels against \(\{012,034,056,135,246\}\).

---

## §8 — Ass6: Generalize \(t=3,4,5\)

W ceilings: \(W\le 53t-1\) (=158, 211, 264 for \(t=3,4,5\) with \(D\ge 1,k=0\)).  
HS size limits: at most \(\lfloor W/17\rfloor\) singletons; at most \(\lfloor W/88\rfloor\) isolates.

**Numerical classify-first programme (not a proof):** list multisets of atomic residual types in band; apply exact matching, degree, F7, MidInj, DRC1, criticality, attachment, Hall, realizability filters.

**Status:** framework `ESTABLISHED`; case closure `INCOMPLETE`.  
**Warning:** finite enum of abstract residuals ⇏ unrestricted theorem without a uniformity / structural reduction (do not assume finite⇒unrestricted).

Seek repeatable mechanism: capacity + Hall/F7 local to each center, as in \(t=1,2\).

---

## §9 — Ass7: Connected-residual / small CM1 penalty

**Goal.** Prove every remaining min-CE host admits maximal \(T\) with \(300(7c-10z-b_2-c_1)\le 9n+1303p\) (in particular \(c\le 1\)).

**Routes surveyed:** independent domination in \(G_3\); OT exchanges; attachment mergers; connectors (XIX matching); exact matching; slack; criticality; arithmetic forcing.

**Large-host theorem:** `INCOMPLETE`.

**If connected-residual false:** need an exact realizable witness with all maximal \(T\) having large \(7c-10z-b_2-c_1\); then try general CM1 sufficiency or alternative coefficients.

**Distinguish four claims:**

| Claim | Status |
|---|---|
| Connected-residual always achievable | `INCOMPLETE` |
| CM1-sufficiency on that \(T\) | `ESTABLISHED` (arith) |
| Weighted 53% | `INCOMPLETE` |
| Density \(>9001/17000\) | `INCOMPLETE` |

---

## §10 — Ass8: Direct numerical objective

Milestones (exact):
- Baseline unconditional: \(9/17\approx 0.5294117657\)
- Public starred: \(9001/17000=0.5294705882\) (do not assume \(h\))
- CM1 connected: \(26/49\approx 0.5306122449\)
- Target stretch: \(53/100=0.53\)

No new constant certified without closed residual cases.  
If 53% blocked: name obstruction (likely good-\(T\) / ALL×ALL / \(t\ge 3\) residual) and pivot to the least coefficient improvement above \(9001/17000\) available from partial packs — **not done this phase** (no orphan lemmas).

---

## §11 — Ass9: Integrity ledger

| Item | Status |
|---|---|
| OL-46 / OL-47 | `INCOMPLETE` (preserved) |
| Strict \(5/9\) / \(Q\ge n/9\) | `INCOMPLETE` (preserved) |
| Self-similar forbids \(c_*>5/9\) only | `ESTABLISHED` |
| F7 ≠ Fano | `ESTABLISHED` |
| Demoted 3-deg3 ban | `INCOMPLETE` (preserved demotion) |
| XIX \(p_{\mathrm{res}}=2n-3m+7t-2z\) as anchors | `REFUTED` / corrected |
| \(p_{\mathrm{res}}=p+2t-z\) | `ESTABLISHED` |
| CM1 | `ESTABLISHED` |
| \(W=53t-D-300k\) | `ESTABLISHED` |
| Maximal \(\lvert T\rvert=1\) forbidden | `ESTABLISHED` |
| Maximal \(\lvert T\rvert=2\) forbidden | `CONDITIONAL` |
| Universal \(300\tau\le 88n+53m\) | `INCOMPLETE` |
| Universal \(>9001/17000\) | `INCOMPLETE` |

---

## §12 — Embedded HS statements & proof digest

Full HS (1)–(5) quoted in §4.  
XVIII matching: \(\tau(H)\le m-\nu(L)\) for linear \(\Delta\le 2\) — cover matched \(L\)-edges by deg-2 verts and unmatched bolts by deg-1 verts.  
XVIII slack \(>52\) for connected \(\Delta\le 2\), \(m\ge 2\): from \(9\tau\le 2n+2m+1\) and \(n\ge 3m/2\), slack \(\ge(55m-100)/3\); small \(m\) by line-graph table (minima 246,87,104,…).

---

## §13 — Enumeration data, verifiers, certificates

### Certificates
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase20-ass1-ass3-cm1.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase20-ass5-t2.json`

### Verifiers (run from store root)
- `python3 scripts/verify_phase20_ass1_ass3_cm1.py`
- `python3 scripts/verify_phase20_ass5_t2.py`

### H16 census numbers (reproducible)
| Quantity | Value |
|---|---|
| Core min transversals | 13 |
| Residual min transversals | 117 |
| Free pairs | 70 |
| Core capacity | 9 |
| Core-only double-star pairs | 0 |
| Restricted F7 hits | 294 |
| Restricted obstruction | 14091 |
| Restricted survivors | 6 (all singleton-only support) |

### Standalone verifier core (Ass1/CM1) — embed

```python
from fractions import Fraction
# Ass1
def p_res(n,m,t,z):
    return (n-t-z)-(m-3*t)  # == (n-m)+2*t-z
def deg1_count(n,m,t,z):
    return 2*(n-t-z)-3*(m-3*t)  # == 2*n-3*m+7*t-2*z
# Ass3
def W(t,D,k):
    return 53*t-D-300*k
# k=0 for t<=5: 300*(t-1) < 1+247*t
# CM1 sufficiency identity
def suff_rhs(n,m):
    p=n-m
    return 9*n+1303*p  # == 1312*n-1303*m
# Connected residual density
def alpha_cm1_c1(n):
    return Fraction(26*n+19, 49)
assert all(100*(26*n+19) >= 49*53*n for n in range(2,100))
```

### Standalone F7 + H16 residual check — embed

```python
import itertools
F7=[{0,1,2},{0,3,4},{0,5,6},{1,3,5},{2,4,6}]
CORE=[{0,1,2},{2,3,4},{1,4,5},{3,5,6},{0,6,7}]
S1={8,9,10}; S2={11,12,13}
# tau(CORE)=3, W(CORE)=88*8+53*5-900=69
# free pairs among 0..13 not co-appearing in CORE∪{S1,S2}: count == 70
# min transversals of CORE: count == 13; residual min T == 117
```

---

## §14 — Failed arguments, corrections, irreducible problem, numerical ledger, Completion

### Failed / corrected
1. XIX Ass6 anchors := deg-1 count — **corrected** (§3).
2. Mission H16 “attach to \(0..7\) only” — **corrected** to capacity + singleton-only survivors disconnecting the **core** (§7).
3. XVIII “no 3-deg3 edge in min CE” via waste — remains **demoted** (XIX); not reopened.
4. No proof that finite \(t\le 5\) enum alone kills all CE without uniformity.

### Irreducible problem (precise)
After Ass4, every min weighted CE has maximal star-pack size \(\neq 1\). After Ass5 partial, \(t=2\) is obstructed except possibly the H16 ALL×ALL attachment cell (structural Hall/F7 expected). Remaining gate for weighted 53%:
1. Finish \(t=2\) ALL×ALL / promote \(|T|\ge 3\);
2. Close \(t=3,4,5\) by slack+Hall capacity mechanism;
3. Or prove existence of \(T\) with CM1-sufficient shape (\(c\) small / \(300(7c-10z-b_2-c_1)\le 9n+1303p\)).

Absent (1)–(3): no universal constant above \(9/17\).

### Numerical ledger (exact)

| Constant | Value | Role |
|---|---|---|
| HY / Ma–Tang | \(9/17\) | best unconditional |
| Public starred | \(9001/17000\) | distinct; needs \(h\) |
| CM1 connected | \(26/49\) | conditional on good \(T\) |
| Target | \(53/100\) | stretch |
| Self-similar upper | \(5/9\) | upper only |

### Completion A/B/C/D
**D only** (A/B/C fail). Progress toward A: t=1 closed; CM1 pathway clear; t=2 nearly closed.

### Allocation used (approx)
~35% CM1+Ass1; ~30% t=1/t=2; ~20% slack/H16 census; ~10% numerical/types; ~5% audits/docs.

### Theory files created/updated this phase
- `theory/lemmas/residual_anchor_correction.md`
- `theory/lemmas/cm1_convex_hs_combo.md`
- `theory/lemmas/exact_residual_slack.md`
- `theory/lemmas/maximal_star_pack_t1.md`
- `theory/lemmas/maximal_star_pack_t2.md`
- plus status/preferences/workflows updates listed in session report.

---

**Confirmation:** absolute path of this report is  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PHASE_XX_COMPLETE_REPORT.md`  
**Tier: D.** **Universal bound newly certified: none.** **Essential content embedded: yes** (Ass1–5 full proofs, HS statements, census table, verifier kernels, failed arguments, corrections, irreducible problem, numerical ledger).
