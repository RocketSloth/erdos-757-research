# MC1 — Midpoint credit identity

**Status:** `ESTABLISHED` (identity under max-weight).  
**Phase:** XVI Ass5.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md`

## Layman

Each chosen number in a heaviest smallest hitting set owns at least one private bolt whose midpoint sits among the unchosen numbers. Counting those midpoints — plus leftover unchosen anchors and midpoints of two-hit bolts — exactly accounts for how many more unchosen numbers there are than chosen ones. Same total credit as before; new filing system.

## Formal

**Definition.** \(r(c)=\#\{e\in\mathrm{Priv}(c):\mu(e)\in I\}\), \(E=\sum(r(c)-1)\), \(p_I=\#\{v\in I:v\text{ not a midpoint}\}\), \(e_{2,I}=\#\{\text{type-}e_2\text{ midpoints in }I\}\).

**Lemma.** Under max-weight, \(r(c)\ge 1\) for all \(c\in C\). Hence an injection \(f:C\to I\) by chosen private midpoints (MidInj).

**Theorem MC1.** \(\lvert I\rvert=p_I+e_{2,I}+\sum r(c)\), therefore
\[
Q=\lvert I\rvert-\lvert C\rvert=p_I+e_{2,I}+E.
\]

**Comparison.** Twin of grouping form \(Q=p+t+2u-d\); both rewrite \(Q=n-2\tau\).

**Non-claim.** Identity alone does **not** prove \(Q\ge n/9\) or any margin past constructions.
