# Conjecture — Midpoint-credit charging toward \(Q\ge n/9\)

**Status:** universal bound from MC1 **`REFUTED`** as a theorem; charging past \(S_K\) wall **`INCOMPLETE`**.  
**Phase:** XVI Ass8.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-charging-universal-audit.md`

## Layman

Hope: sort Sidon credit into anchors, two-hit midpoints, and surplus, then argue every nine vertices force one unit. Reality: the self-similar tower already runs at exactly one credit per nine vertices, and which sorted pile receives each new credit changes with depth. Sorting does not beat the tower.

## Formal target

\[
p_I+e_{2,I}+E\ge\frac n9
\qquad\text{or}\qquad
\frac Qn\ge\frac{501}{8500}+\varepsilon.
\]

## Obstruction — `ESTABLISHED`

MC1 rewrites \(Q\); it does not increase \(Q\). Phase XIV: \(S_K\) has \(n=11+9K\), \(Q=3+K\), \(Q/n\to 1/9\). Gap \(1/9-501/8500=3991/76500\).

## Depth-dependent carrier — `ESTABLISHED` (finite) / all-depth `INCOMPLETE`

On max-weight \(S_K\) for \(K\le 3\): \(0\to 1\) adds the +1 into \(e_{2,I}\); \(1\to 2\) and \(2\to 3\) add into \(E\); \(p_I\equiv 2\). Do not claim a single summand carries +1 at arbitrary depth without proof.

## Working conjectures (open)

1. **Forest charging:** each private-forest component of size \(\ge 9\) contributes \(\ge 1\) to \(E\) or \(p_I\) beyond \(S_K\) patterns — `INCOMPLETE`.
2. **Type-D harmonic rigidity** forces extra unmatched points in CE regimes — `INCOMPLETE`.
3. **Critical separators** interact with \(e_{2,I}\) to force linear density — `INCOMPLETE`.

None is claimed as a theorem. Phase XV toolkit paths remain **`REFUTED`** as universal methods.
