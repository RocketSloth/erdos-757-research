---
cursor:
  subagentId: "bc-ff0c70c2-054d-55cf-b7a6-48eacf029cf5"
---

# Phase XI Ass6 — Global two-anchor rigidity

**Auditor:** worker `bc-ff0c70c2-054d-55cf-b7a6-48eacf029cf5`  
**Task:** OL-57 (Ass6)  
**Date:** 2026-12-02 (America/Chicago)

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact `Fraction` arithmetic only. Builds on Ass2–Ass4 store audits.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json`  
**Companion Ass4:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-arithmetic-reconstruction.md`

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `CANDIDATE`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| T.1 | In any injective partial realization, geometric min and max are anchors | **`ESTABLISHED`** |
| T.2 | If \(p=2\) and realizable, the two anchors are exactly \(\{\min,\max\}\) | **`ESTABLISHED`** |
| T.3 | After norm to \(0,1\): every non-anchor has weight in \((0,1)\); \(x_v=(1-t_v)\min+t_v\max\) | **`ESTABLISHED`** |
| T.4 | Orientation \(\Rightarrow\) unique candidate coords (Ass4 \(x^{\mathrm{norm}}\)); realizability = checklist on that vector | **`ESTABLISHED`** |
| T.5 | Forced collisions / pair-sums for \(p=2\) ⇔ vanishing on \(x^{\mathrm{norm}}\) | **`ESTABLISHED`** (Ass4 R.4–R.5) |
| T.6 | Abstract oriented + path-to-anchor + \(p=2\) \(\not\Rightarrow\) realizable | **`ESTABLISHED`** (counterexamples) |
| T.7 | Injective \(\mu\) alone \(\not\Rightarrow\) full rank / realizable | **`ESTABLISHED`** (Ass2 AR.6; restated) |
| T.8 | Two anchors as a 2-separator of the AP-hypergraph | **`CONDITIONAL` / structure-dependent** |
| T.9 | Two-anchor rigidity improves HY transversal floors beyond Ass1/Ass3 | **`INCOMPLETE`** (no new floor proved) |
| T.10 | Two-anchor rigidity alone forbids CE at \(n=20,22\) | **`INCOMPLETE`** |
| T.11 | OL-46/47 / full \(\delta\ge 2\) | **`INCOMPLETE`** preserved |

**Bottom line.** A realizable two-anchor system is an affine line segment: the hinges are the endpoints, every bolted point is a unique rational convex combination of those endpoints, and the whole Sidon/AP fingerprint is readable from that one normalized labeling. Abstract orientations with two anchors and even path-to-anchor can still collapse (repeated coordinates or forced 2-sums) — oriented \(\neq\) realizable. Separators and transversal upgrades from this picture remain open as CE-killing tools.

---

## 0) Layman’s summary

When a real number set has only two non-midpoints, those two **must** be the leftmost and rightmost points — nothing else can sit at an end and also be someone’s midpoint. Stretch the picture so ends are \(0\) and \(1\); every other point is a fixed fraction of the way across. That single ruler reading decides whether the abstract bolt pattern can come from a weak Sidon / \((4,5)\) set.

Having a tidy abstract bolt pattern with two hinges is **not** enough: you can draw bolts that force two different points to the same height, or force two different pairs to share a sum. Those drawings are oriented systems, not number sets.

---

## 1) Min / max are anchors — `ESTABLISHED`

**Theorem T1.** Let \(x:V\to\mathbb R\) be an injective partial realization of \((H,\mu)\). Let \(u\) minimize \(x\) and \(w\) maximize \(x\). Then \(u,w\notin\mathrm{im}(\mu)\); i.e. both extremes are anchors.

*Proof.* If \(u=\mu(e)\) for \(e=\{a,u,c\}\), then \(x_u\) lies strictly between \(x_a\) and \(x_c\), contradicting minimality. Same for a maximal midpoint. ∎

**Theorem T2.** If moreover \(p=|A|=2\) (equivalently \(m=n-2\) with injective \(\mu\)), then
\[
A=\{\arg\min x,\,\arg\max x\}.
\]

*Proof.* Theorem T1 gives two distinct extremes inside \(A\), and \(|A|=2\). ∎

**Spot checks.** \(A_{\mathrm{base}}\) anchors \(\{0,1056\}\); \(O\) anchors \(\{0,269\}\); Pasch anchors \(\{0,14\}\) — each equals \(\{\min,\max\}\).

---

## 2) Weighted averages / convex combinations — `ESTABLISHED` (realizable \(p=2\))

**Theorem T3.** Under T2, with \(x^{\mathrm{norm}}\) the Ass4 normalization (\(t_{\min}=0\), \(t_{\max}=1\)), every vertex \(v\) satisfies
\[
x_v = (1-t_v)\,x_{\min} + t_v\,x_{\max},\qquad t_v\in\mathbb Q,
\]
and for \(v\notin A\) one has \(0<t_v<1\).

*Proof.* Affineness is Ass4 R2. Strict inequalities: \(t_v\notin\{0,1\}\) by injectivity and T2 (only the two anchors hit the extremes); betweenness of midpoints plus connectivity along paths-to-anchors (Ass2) keep all midpoints interior. Direct certificate: interior weights in \((0,1)\) on \(A_{\mathrm{base}}\), \(O\), Pasch. ∎

**Remark.** For abstract (possibly unrealizable) \(p=2\) systems, \(x^{\mathrm{norm}}\) may place some vertices outside \([0,1]\) or identify two vertices. Outside-\([0,1]\) already contradicts T2 for any injective realization; identification kills injectivity. Both are Ass4 checklist failures.

---

## 3) Orientation → coordinates — `ESTABLISHED`

**Pipeline (Ass4+Ass6).** Input injective \((H,\mu)\) with \(p=2\) and path-to-anchor (or known realizable):

1. Solve for \(x^{\mathrm{norm}}\) (anchors \(\mapsto 0,1\)).
2. Run distinctness → betweenness → weak Sidon → AP-closure / linearity → \((4,5)\).
3. By Ass4 R4–R5, this decides all \(W\)-membership obstructions for coefficient-sum-zero forms.

No residual continuous moduli: the moduli space of injective realizations is a single open ray of scalings times translations (2 real parameters), all sharing the same combinatorial fingerprint.

---

## 4) Forced equals and pair sums — `ESTABLISHED`

Restatement of Ass4 for the two-anchor case:

- \(\varepsilon_u-\varepsilon_v\in W\) iff \(t_u=t_v\);
- \(\sigma_{p,q;r,s}\in W\) iff \(t_p+t_q=t_r+t_s\);
- \(\varphi_{a,b,c}\in W\) iff \(t_a+t_c=2t_b\).

Certificate on \(A_{\mathrm{base}}\): \(3367\) forms, \(M^\top\)-membership agrees with vanishing on \(x^{\mathrm{norm}}\) in every case.

---

## 5) Abstract oriented \(\neq\) realizable — `ESTABLISHED`

### 5.1 Path-to-anchor + \(p=2\) + full rank, still unrealizable

**Example U1.** Vertices \(\{a,b,c,d,e,f\}\); edges with midpoints \(b,d,f,c\) respectively:
\[
\{a,b,c\},\;\{c,d,e\},\;\{e,f,a\},\;\{b,c,d\}.
\]
Anchors \(\{a,e\}\), \(m=4=n-2\), \(\mathrm{rank}(M)=4\), path-to-anchor holds. Normalized solution:
\[
a=0,\; b=\tfrac14,\; c=\tfrac12,\; d=\tfrac34,\; e=1,\; f=\tfrac12.
\]
Collision \(c=f\) ⇒ **no injective realization**. (Also seven distinct-pair 2-sum equalities on the norm.)

### 5.2 Path-to-anchor + \(p=3\), forced weak-Sidon failure

**Example U2 (private-midpoint loose \(C_3\)).** Same first three edges only. Anchors \(\{a,c,e\}\), full rank, path-to-anchor, barycentric weights force \(b+d=c+f\) identically ⇒ **no weak-Sidon realization** (Ass4 / Theorem E1).

### 5.3 Injective \(\mu\) without path-to-anchor

Ass2 AR.6: injective \(\mu\) alone does **not** give \(\mathrm{rank}=m\) (125 small counterexamples; all fail path-to-anchor). Restated here as part of “oriented \(\neq\) realizable.”

| Statement “every abstract \(p=2\) path-to-anchor system is \((4,5)\)-realizable” | **`REFUTED`** (U1) |
|---|---|
| Statement “every abstract injective orientation is realizable” | **`REFUTED`** (U2, Ass2) |

---

## 6) Separators — `CONDITIONAL` / `INCOMPLETE` as a CE tool

**Observation.** Under T2 the two anchors are the geometric ends. Whether \(\{\min,\max\}\) is a **vertex separator** of the 3-uniform hypergraph \(H\) (or of the 2-skeleton) is configuration-dependent:

- Self-similar hinge philosophy (store separator notes): *interior* 2-separators appear in extremal constructions; the global min/max pair need not separate \(H\).
- In a midpoint-saturated tree-like system, deleting the two anchors may leave the interiors path-connected through midpoints.

**No theorem proved here** of the form “\(p=2\) ⇒ anchors separate \(H\) into …” that would feed a slack DP. Marked **`INCOMPLETE`** as a CE-elimination route. Compatible with prior store stance: do not ban all 2-separators (self-similar uses them).

---

## 7) Transversal / density improvements — `INCOMPLETE`

Ass1+Ass3 already give
\[
2\le p\le\Bigl\lfloor\frac{4n+17S}{27}\Bigr\rfloor,
\]
hence \(p=2\) forced at size-min CE for \(n=20,22\).

Two-anchor rigidity upgrades the **description** of those hypothetical CEs (unique rational shape up to affine transform) but does **not** by itself:

- raise the HY edge floor,
- improve \(\tau\) beyond Ass1,
- or forbid the existence of a linear \(F_7\)-free AP-closed \(p=2\) system at those sizes.

Any such improvement would need an additional combinatorial or arithmetic constraint (e.g. forced 2-sum in every midpoint-saturated \(n=20\) orientation, or a separator-slack lemma). Status: **`INCOMPLETE`**.

---

## 8) Link to Ass3 size bands

| Size | Ass3 band | Ass6 reading |
|---|---|---|
| \(20\), \(22\) | \(p=2\) forced for size-min CE | CE would be a single affine class; checklist applies; existence still **`INCOMPLETE`** |
| \(18\) tight | \(p=2\) if exists | same; existence **`INCOMPLETE`** (HY already forbids CE at \(18\), not tight-set existence) |
| \(29\) | \(2\le p\le 3\) | \(p=2\) subcase rigid as above; \(p=3\) uses Ass4 barycentric cuts |

---

## 9) What Ass6 does *not* do

1. Does not prove there is no \((4,5)\)-set of size \(20\) or \(22\).
2. Does not improve Ass1’s \(27m\ge 23n-17S\) constant.
3. Does not finish deg-1 / OL-46/47.
4. Does not assert that every abstract \(p=2\) system with path-to-anchor is realizable (**refuted**).

---

## 10) OL-46/47 preservation checklist

| Item | Status |
|---|---|
| Multi-pair B / full \(\delta\ge 2\) | **`INCOMPLETE`** preserved |
| No deg-1 at \(n=20\) (Ass5) | untouched **`ESTABLISHED`** |
| Ass1–Ass4 inputs | not reopened |

---

## 11) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-two-anchor-rigidity.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-arithmetic-reconstruction.md` | Ass4 companion |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase11-ass4-ass6-reconstruction.json` | shared certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase11-session-report.md` | user-facing append |
