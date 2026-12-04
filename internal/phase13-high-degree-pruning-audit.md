---
cursor:
  subagentId: "bc-54726d54-44d8-5126-94dc-7bb109f05549"
---

# Phase XIII Ass4 — High-degree pruning charge \(\lvert B\rvert/11\)

**Auditor:** worker `bc-54726d54-44d8-5126-94dc-7bb109f05549`  
**Task:** OL-64 (Ass4)  
**Date:** 2026-12-02 (America/Chicago)

**Priors:** Ass3 combined-potential audit (sibling); Phase XII Ass2/5 (\(\alpha\)-preserving deletion, saturated \(\Delta\le 4\)); linear 3-uniform neighborhood geometry.

**Certificate / verifier:**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass3-ass4.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass3_ass4.py`

**Independence:** no OPL / `Erdos-757-Research` checkout. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

A vertex of degree \(d\ge 5\) in a linear triple system owns a closed ball of size exactly \(1+2d\). Deleting such vertices without dropping Sidon capacity returns a Henning–Yeo credit of \(d-4\) each. The elementary inequality \(1+2d\le 11(d-4)\) (equality at \(d=5\)) turns that credit into a covering bound: any set \(B\) swallowed by those balls satisfies \(e(X)-4t\ge\lvert B\rvert/11\), hence
\[
\alpha\ge\frac{9n+3p+3\lvert B\rvert/11}{17}
\]
under the Ass3 hypotheses. The factor \(11\) **cannot** be improved if degree \(5\) is allowed; it drops to \(13/2\) if every pruned vertex has degree \(\ge 6\). On the examples that set the constant race (\(A_{\mathrm{base}}\), self-similar seed) and on saturated minimal counterexamples (\(\Delta\le 4\)), there are **no** degree-\(\ge 5\) vertices — the prune is empty. So Ass4 is a correct charging lemma, not a universal-constant machine.

---

## 1) Closed neighborhoods in linear 3-graphs — `ESTABLISHED`

**Lemma N.** In a linear 3-uniform hypergraph, for every vertex \(v\) of degree \(d\),
\[
\bigl\lvert N[v]\bigr\rvert=1+2d.
\]
*Proof.* The \(d\) edges through \(v\) contribute \(2d\) distinct neighbors (linearity ⇒ any two edges meet in at most \(\{v\}\)). ∎

**Corollary.** If \(T=\{v_1,\dots,v_t\}\) and \(B\subseteq\bigcup_{i=1}^t N[v_i]\), then
\[
\lvert B\rvert\le\sum_{i=1}^t(1+2d_i)
\]
(crude union bound; overlaps only help).

---

## 2) The factor-\(11\) inequality — `ESTABLISHED` (sharp)

**Lemma F11.** For every integer \(d\ge 5\),
\[
1+2d\le 11(d-4),
\]
with equality at \(d=5\).

*Proof.* \(1+2d\le 11d-44\iff 45\le 9d\iff d\ge 5\). At \(d=5\): both sides equal \(11\). ∎

**Theorem F-opt.** No uniform factor \(k<11\) satisfies \(1+2d\le k(d-4)\) for all \(d\ge 5\).

*Proof.* At \(d=5\) one needs \(k\ge 11\). ∎

**Ratio form.** \(\dfrac{1+2d}{d-4}=2+\dfrac{9}{d-4}\), strictly decreasing in \(d\ge 5\).

| Min degree cutoff \(D\) | Sharp ratio at \(D\) | Ceil integer factor |
|---|---|---|
| \(5\) | \(11\) | \(11\) |
| \(6\) | \(13/2\) | \(7\) |
| \(7\) | \(5\) | \(5\) |
| \(8\) | \(17/4\) | \(5\) |
| \(9\) | \(19/5\) | \(4\) |

Certificate verifies the table and the failure of factor \(10\) on \(d\ge 5\).

| Claim | Status |
|---|---|
| \(1+2d\le 11(d-4)\) for \(d\ge 5\), sharp at \(5\) | **`ESTABLISHED`** |
| Uniform improvement of \(11\) over all \(d\ge 5\) | **`REFUTED`** |
| For \(d\ge 6\): factor \(13/2\) (int \(7\)) | **`ESTABLISHED`** |

---

## 3) Open-neighborhood variant — `ESTABLISHED`

If \(B\subseteq\bigcup_i N(v_i)\) (open neighborhoods, excluding the pruned vertices themselves), then \(\lvert B\rvert\le\sum 2d_i\) and
\[
2d\le 10(d-4)\qquad(d\ge 5),
\]
sharp ratio \(10\) at \(d=5\). So the closed-neighborhood “\(+1\)” is exactly what pushes \(10\to 11\).

| Claim | Status |
|---|---|
| Open-nbhd charge ⇒ factor \(10\) for \(d\ge 5\) | **`ESTABLISHED`** |

---

## 4) Pruning theorem — `CONDITIONAL` / `ESTABLISHED` under packing

### Setup

Let \(T=\{v_1,\dots,v_t\}\) with \(d_i=\deg(v_i)\ge 5\), and assume Ass3’s \(\alpha(H-T)=\alpha\). Write \(e(X)\) for the number of edges meeting \(T\).

**Matching case (clean).** If no edge meets more than one vertex of \(T\), then \(e(X)=\sum d_i\), so
\[
e(X)-4t=\sum(d_i-4).
\]

**Theorem P11 (matching case).** Under the clean packing and \(B\subseteq\bigcup N[v_i]\),
\[
e(X)-4t=\sum(d_i-4)\ge\frac1{11}\sum(1+2d_i)\ge\frac{\lvert B\rvert}{11}.
\]
Feeding Ass3 (with \(q=0\)):
\[
\boxed{\alpha\ge\frac{9n+3p+3\lvert B\rvert/11}{17}.}
\]

| Claim | Status |
|---|---|
| Matching case: \(e(X)-4t\ge\lvert B\rvert/11\) | **`ESTABLISHED`** |
| ⇒ \(\alpha\ge[9n+3p+3\lvert B\rvert/11]/17\) | **`ESTABLISHED`** (under Ass3 hypotheses) |
| Same with overlapping \(T\) (edges meeting \(\ge 2\) verts of \(T\)) | **`CONDITIONAL`** — need \(e(X)-4t\ge\sum(d_i-4)\) after internal double-counts; not automatic |

**Internal edges.** An edge with \(k\ge 2\) vertices in \(T\) is counted \(k\) times in \(\sum d_i\) but only once in \(e(X)\). Then \(e(X)\le\sum d_i\), so \(e(X)-4t\) may fall below \(\sum(d_i-4)\). The clean matching hypothesis (or a corrected deficiency) is required for the stated charge.

---

## 5) Can the factor \(11\) be improved? — answer

| Regime | Best closed-nbhd factor | Verdict |
|---|---|---|
| all \(d\ge 5\) | \(11\) (sharp) | **cannot improve** |
| all \(d\ge 6\) | \(13/2\) | **improves** |
| all \(d\ge 7\) | \(5\) | **improves** |
| open nbhd, \(d\ge 5\) | \(10\) | **improves** (different charge) |

No further improvement of the *stated* closed-neighborhood factor \(11\) is possible without restricting degree or shrinking the charged set.

---

## 6) Leverage for the universal constant — `INCOMPLETE` / vacuous on extremals

**Empirical.** Certificate degrees:

| Example | \(n\) | \(m\) | \(p\) | max deg | \(\#\{d\ge 5\}\) |
|---|---:|---:|---:|---:|---:|
| \(A_{\mathrm{base}}\) | 14 | 12 | 2 | 4 | **0** |
| \(O=S_0\) | 11 | 9 | 2 | 4 | **0** |
| Pasch | 6 | 4 | 2 | ≤2 | **0** |

**Structural.** Phase XII Ass2/5: every saturated size-minimal CE has \(\Delta\le 4\). High-degree prune contributes **nothing** on the saturated CE branch — precisely where plain HY is tightest.

**Moral.** Even when Theorem P11 applies, it improves the floor only where high-degree vertices already exist and can be deleted without dropping \(\alpha\). It does not force such vertices, and the constant-setting examples avoid them. Unconditional \(c_*>9/17\) from Ass4 methods is **`INCOMPLETE`**.

| Claim | Status |
|---|---|
| Prune vacuous on \(A_{\mathrm{base}}\), \(O\), Pasch | **`ESTABLISHED`** |
| Prune vacuous on saturated min CEs (\(\Delta\le 4\)) | **`ESTABLISHED`** |
| Universal constant \(>9/17\) from \(\lvert B\rvert/11\) | **`INCOMPLETE`** |
| Finishes OL-46/47 | **not claimed** |

---

## 7) What this does *not* do

1. Does not improve factor \(11\) for the closed-neighborhood charge over all \(d\ge 5\).
2. Does not create high-degree vertices in saturated / extremal examples.
3. Does not prove \(c_*\ge 9001/17000\).
4. Does not ban deg-1 vertices or close OL-46/47.
5. Does not handle overlapping deleted sets without an extra deficiency argument.

---

## 8) Verdict table (Ass4)

| ID | Statement | Status |
|---|---|---|
| H.1 | \(\lvert N[v]\rvert=1+2d\) in linear 3-graphs | **`ESTABLISHED`** |
| H.2 | \(1+2d\le 11(d-4)\) for \(d\ge 5\), sharp at \(5\) | **`ESTABLISHED`** |
| H.3 | Uniform factor \(<11\) for all \(d\ge 5\) | **`REFUTED`** |
| H.4 | \(d\ge 6\) ⇒ factor \(13/2\); open nbhd ⇒ factor \(10\) | **`ESTABLISHED`** |
| H.5 | Matching prune: \(e(X)-4t\ge\lvert B\rvert/11\) ⇒ Ass3 floor with \(+3\lvert B\rvert/11\) | **`ESTABLISHED`** |
| H.6 | Overlapping \(T\) without deficiency correction | **`CONDITIONAL`** |
| H.7 | Unconditional constant \(>9/17\) from high-deg prune | **`INCOMPLETE`** |
| X.1 | OL-46/47 / full \(\delta\ge 2\) / strict \(5/9\) | **`PRESERVED`** (`INCOMPLETE`) |
| X.2 | Independence from OPL | **`ESTABLISHED`** |

---

## 9) Paths

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-high-degree-pruning-audit.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-combined-potential-audit.md` | Ass3 sibling |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase13-ass3-ass4.json` | shared certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase13_ass3_ass4.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase13-session-report.md` | user-facing append |
