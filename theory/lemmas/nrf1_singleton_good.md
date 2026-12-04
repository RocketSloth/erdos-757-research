# NRF1 — singleton residual + GOOD centers (restored)

**Status:** `ESTABLISHED` (Phase XXIII restore; XXII network DEMOTED)  
**Source:** `PHASE_XXIII_COMPLETE_REPORT.md` §8–§12

## Hypotheses

Singleton-only residual, no isolates, \(\Delta\le 3\), pairwise non-coterminal \(T\), MidInj, GOOD (**per-center** ≤2 attachment endpoints in any residual triple).

## Restored network

source → pair-nodes → (center,triple)-nodes → triple-nodes → sink  
**Caps:** \(1/1/1/3\). Half-unit fractional; GOOD ⇒ center-triple ≤1; \(\Delta\le 3\) ⇒ triple ≤3; integral ⇒ assignment.

**XXII network** source→center→endpoint→triple caps \(3/1/1/2\): `DEMOTED/INVALID`.

## Statement

\[
k\ge\Bigl\lceil\frac{g}{7}\Bigr\rceil,\qquad\tau(H)\le s+t-\Bigl\lceil\frac{g}{7}\Bigr\rceil.
\]

## Mechanism

Half-unit fractional flow of value \(3g\) ⇒ integral assignment. Conflict graph \(\Delta\le 6\Rightarrow\chi\le 7\). Largest color class recovers \(\ge\lceil g/7\rceil\) centers simultaneously. Ass2 exact recovery closes the \(\tau\) bound.
