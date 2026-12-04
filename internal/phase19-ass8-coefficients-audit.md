---
cursor:
  subagentId: "bc-f04c567e-12e3-5ca8-ba92-1d395dbd16ab"
---

# Phase XIX Ass8 — Coefficients if 53% hard

## Target

Seek \(\tau\le an+bm\) with \(a+4b\ge 1\) (deg-≥4 reduction safe) and
\[
1-a-b>\frac{9001}{17000}
\]
rigorously — without LP / finite-enum / compatibility-only “proofs.”

## Translation of XIX reductions

| Reduction | Coefficient effect | Status |
|---|---|---|
| Ass4: \(9\tau\le 2n+2m+F\) | If \(F\le\beta n+\gamma m\) universally, then \(a=(2+\beta)/9\), \(b=(2+\gamma)/9\) | Needs universal \(F\) bound — **INCOMPLETE** |
| Ass2 connectors | Structural; \(D\le18\) when config (1) present — not a global \((a,b)\) | Partial |
| Ass6 \(c\le\lfloor p_{\mathrm{res}}/2\rfloor\) | Improves \(F\) upper in regimes | Regime-only |
| HY baseline | \(9/17\) density; family \(a=1-4c/3\), \(b=c/3\) | OK to cite as baseline |

At \(c=9001/17000\): \(a=1-4c/3\), \(b=c/3\) lies on the deg-4 line. Proving the inequality at that \(c\) still requires closing the irreducible core (or a linear HY-slack theorem). **Not achieved.**

## Public reweighting blocker

Quoted form (teorth / prior audits):
\[
17000\tau\le 4009n+3990m+983h.
\]
The in-store Project does **not** define \(h\) on the constants page / does not reproduce the OPL Lean reweighting. **Do not assume \(h=0\) or any bound on \(h\).** Blocker for claiming \(9001/17000\) as an unconditional in-store theorem. Best unconditional in-store baseline remains \(9/17\) via Ma–Tang/HY (not re-proved this phase).

## Verdict

| Claim | Status |
|---|---|
| New certified constant \(>9001/17000\) | **No** |
| Rigorous \(300\tau\le 88n+53m\) | **No** |
| \(h\)-free public reweighting | **INCOMPLETE** (blocker documented) |
| Reductions translated to \((a,b)\) wishlist | **ESTABLISHED** as dictionary; not a proof |
