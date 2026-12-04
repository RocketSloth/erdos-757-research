# OT3 — Private forest structure

**Status:** `ESTABLISHED` (forest, \(\Delta\le 3\), increasing orientation).  
**Phase:** XVI Ass4.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md`  
**Priors:** OT1, OT2, MidInj.

## Layman

Each singleton-private bolt draws a link between its two outsiders. With the largest-endpoint rule, those links point from smaller to larger, never cycle, and no outsider meets more than three of them. The picture is a forest of maximum degree three. Branch points are where exchange lemmas fire among the corresponding owners.

## Formal

**Definition.** For max-weight essential \(C\), let \(P\) be the singleton-private owners. Graph \(F\) on \(I=V\setminus C\): edge \(xy\) for each private \(\{c,x,y\}\), \(c\in P\). Orient small\(\to\)large.

**Theorem OT3.**
1. Larger endpoint = midpoint (OT1 + mid≠owner).
2. Oriented indegree \(\le 1\) (MidInj).
3. \(F\) is an undirected forest.
4. \(\Delta(F)\le 3\) (OT2 on shared outsiders; MidInj at midpoints).

**Developed structure:** roots (indegree 0); private midpoints (large ends); increasing directed paths; EX1 at branches; \(\lvert E(F)\rvert=\lvert P\rvert\); deg-3 roots attained on \(A_{10}\) at \(0\).

**Open as bound method:** stronger tree/branch reductions yielding universal \(Q\)-density — `INCOMPLETE`.
