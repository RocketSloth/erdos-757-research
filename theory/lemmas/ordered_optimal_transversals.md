# OT1 — Ordered optimal transversals

**Status:** `ESTABLISHED` (max-weight / min-weight); arbitrary min transversals `NOT CLAIMED`.  
**Phase:** XVI Ass1.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md`

## Layman

Among smallest Sidon hitting sets, take one whose numbers sum to the most. Each chosen number’s private AP-bolt can swap that number for either outsider on the bolt. Weight-maximality forces the chosen number to be the largest of the three bolt points. The dual (sum-minimizing) choice forces it to be the smallest. Ordinary smallest hitting sets need not obey either rule.

## Formal

**Theorem OT1.** Let \(C\) be a maximum-weight essential minimum transversal of a linear MidInj AP-hypergraph on \(V\subset\mathbb{Q}\). If \(c\in C\) is singleton-private with private edge \(\{c,x,y\}\), then \(c>\max(x,y)\).

**Theorem OT1∨.** For a minimum-weight essential minimum transversal, \(c<\min(x,y)\).

**Dependence:** essentiality + weight optimality among size-\(\tau\) transversals; distinct rational vertices.

**Non-example:** \(A_{15}\) transversal \(\{206,494,518,646\}\) violates OT1 (owner \(206\) is a midpoint) and is not max-weight.
