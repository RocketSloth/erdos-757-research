# Exact recovery formula (Ass2)

**Status:** `ESTABLISHED` (Phase XXII)  
**Source:** `PHASE_XXII_COMPLETE_REPORT.md` §7–§8

## Statement

Let \(R=H-T\), \(t=\lvert T\rvert\). For transversals \(C\) of \(R\), let \(g(C)=\#\{v\in T: C\) meets all three attachment pairs of \(v\}\). Then
\[
\tau(H)=\min_C\bigl[\lvert C\rvert+t-g(C)\bigr],
\]
\[
k=t-(\tau(H)-\tau(R))=\max_C\bigl[g(C)-(\lvert C\rvert-\tau(R))\bigr].
\]
Holds for arbitrary \(t\).

## Individual vs simultaneous

Individual recoverability of each center (XXI obstruction) does not imply pack-level \(k\ge 1\). NRF bounds simultaneous \(g\).

## Weighted close

\(W=53t-D-300k\); \(W+300k\ge 53t\Leftrightarrow D\le 0\).
