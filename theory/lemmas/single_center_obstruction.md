# Single-center obstruction (Phase XXI Ass2)

**Phase:** XXI  
**Status:** `ESTABLISHED` for \(k=0\) (\(t\le 5\)); generalization \(k>0\) `CONDITIONAL`  
**Depends on:** XX Ass3 slack; XVIII OT/δ identities  
**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase21-ass1-ass3.json`

## Statement

Let \(H\) be a min weighted CE, \(T\) a set of pairwise non-coterminal deg-3 vertices with \(t=|T|\le 5\), \(R=H-T\), and \(\tau(R)=\tau-t\) (hence \(k=0\)). For \(v\in T\) let \(R_v\) restore \(v\) and its three edges. Then \(\tau(R_v)=\tau(R)+1\). Consequently no minimum transversal of \(R\) intersects all three attachment pairs of \(v\).

Equivalently: the three attachment pairs form an **obstruction triple** — every min residual transversal misses ≥1 pair entirely.

## Definitions

- **Admissible pair:** distinct residual verts not co-appearing in a residual edge.
- **Obstruction:** three mutually disjoint admissible pairs with the miss property above.

## \(k>0\)

Per-center recoverability still forces a local obstruction, but pack-level accounting needs a union argument. Status: `CONDITIONAL`.
