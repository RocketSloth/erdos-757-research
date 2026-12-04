# OT2 — Ordered exchange multiplicity

**Status:** `ESTABLISHED` (\(k_x\le 3\) for max-weight); sharpness `ESTABLISHED` on \(A_{10}\).  
**Phase:** XVI Ass2–3.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md`  
**Priors:** OT1; Phase XV EX1/EX2 (\(k_x\le 4\) for arbitrary essential transversals).

## Layman

With the largest-endpoint rule, four singleton-private owners cannot share one outsider. The five-point core would need a 5-cycle of outside-midpoint links, but the outsider would have three or more cycle-neighbors. Three sharers is possible: a 10-point example does it on its unique heaviest smallest hitting set. Four sharers remain possible for non-heaviest hitting sets (Phase XV’s 15-point example).

## Formal

**Five-core graph \(J_5\).** For singleton-private owners \(U=\{c_1,\ldots,c_4\}\) sharing outsider \(x\), let \(\mathrm{Core}=\{x\}\cup U\). All \(\binom{5}{2}=10\) pairs are realized (4 privates + 6 EX1 pair-edges). \(J_5\) keeps those with midpoint outside Core. MidInj ⇒ \(\lvert E(J_5)\rvert\ge 5\); girth \(\ge 5\) ⇒ \(J_5\cong C_5\).

**Contrast:** Phase XV \(J\) uses vertex set \(U\) only (owners). OT2 uses \(J_5\) on the five-core.

**Theorem OT2.** In a max-weight essential min transversal, \(k_x\le 3\) for every outsider \(x\).

*Proof sketch.* OT1 ⇒ no private mid at an owner; MidInj ⇒ ≤1 private mid at \(x\); hence \(\deg_{J_5}(x)\ge 3\), contradicting \(C_5\).

**Sharpness.** \(A_{10}=\{0,547,601,636,986,1094,1132,1202,1272,1450\}\), \(C=\{1094,1202,1272\}\), \(k_0=3\).

**Preserved:** Phase XV \(A_{15}\) still has \(k_{412}=4\) on a non-max-weight transversal.
