# CSR1 — conflict chromatic recovery (no GOOD fraction)

**Status:** `ESTABLISHED` (Phase XXIII; **restored Phase XXV** after invalid XXIV demotion)  
**Source:** `PHASE_XXV_COMPLETE_REPORT.md` §7; `PHASE_XXIII_COMPLETE_REPORT.md` §22

## Hypotheses

Singleton-only residual, no isolates, assignment via Ass5/Ass6 network (or restored NRF1 network on all centers), MidInj optional for weighted close.

## Statement

For every induced \(U\subseteq V(\Gamma)\) on the assignment-conflict graph,
\[
74\,|E(\Gamma[U])|\le 291\,|U|.
\]
Hence average degree \(<8\), \(\Gamma\) is 7-degenerate, \(\chi(\Gamma)\le 8\), and
\[
k\ge\Bigl\lceil\frac{t}{8}\Bigr\rceil.
\]

## Primary proof (XXV)

Sum local Ass6 104-case inequalities over the CSR-realizable typed class
(\(a\le1,b\le3,c\le2,g\le2\); verbatim product(range) verifier — 104 pass, 4 tight).
Artificial signatures such as \((0,0,0,0,6)\) are **not** CSR counterexamples.
XXIV’s 217-capacity substitution demoting CSR1 is `DEMOTED/INVALID`.

## Optional coarse check (not the primary proof)

\(\Delta(\Gamma)\le 6\Rightarrow|E(U)|\le 3|U|\Rightarrow 74|E|\le 222|U|\le 291|U|\).
Do **not** use as a Δ≤6 shortcut replacing Ass6.

## Notes

No GOOD-fraction hypothesis. Prefer over optional \(b\le 4t/25\). Keep \(15/28\) under all-GOOD restored NRF1 separately. Do not call CSR2 \(17/32\) universal.
