# Weighted transversal exchanges

**Status:** `ESTABLISHED` (valid exchange + weight inequality + midpoint-role bounds); forest-wide density `INCOMPLETE`.  
**Phase:** XVI Ass7.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-weighted-exchanges-audit.md`  
**Priors:** OT1, EX1.

## Layman

Two singleton-private owners sharing an outsider can be replaced by that outsider plus the third point of their forced pair-bolt. The swap stays a valid same-size hitting set. On a heaviest hitting set, the two owners outweigh the replacement pair. Reading midpoints of the forced bolt turns that into concrete linear inequalities along forest branches.

## Formal

**Proposition.** \(C'=(C\setminus\{c,d\})\cup\{x,w\}\) is a size-\(\tau\) transversal when \(c,d\) are singleton-private sharing \(x\) and \(\{c,d,w\}\) is the EX1 edge.

**Corollary.** Max-weight ⇒ \(c+d\ge x+w\). Min-weight dual: \(c+d\le x+w\).

**Role bounds.** If \(w=2d-c\) and \(c<d\), then \(d\le 2c-x\).

**Verified:** all three pairs on \(A_{10}\) max-weight \(C\).

**Open:** chaining along private-forest paths/branches to a uniform \(Q\)-density improvement.
