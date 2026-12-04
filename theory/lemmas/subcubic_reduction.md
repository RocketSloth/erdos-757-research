# Subcubic irreducible case for weighted 53%

**Phase:** XVII–XIX  
**Status:** narrowed form `ESTABLISHED` (XIX-corrected); closure `INCOMPLETE`  
**Audits:**  
- XVII: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-subcubic-audit.md`  
- XVIII–XIX: `theory/conjectures/subcubic_irreducible_closure.md`

## Layman

After peeling high-degree points and nonnegative-credit cuts, a minimal counterexample — if one exists — has maximum degree at most 3. Deleting any triple-point leaves an edge-critical leftover with spare change at most 52 and no long degree-2 component. Phase XVIII’s ban on three triple-points on one bolt was demoted in Phase XIX (fallacious waste step). Connector networks and global star packs further restrict the shape, but do not yet close it.

## Reduction to irreducible subcubic

Assume \(a=22/75\), \(b=53/300\) and \(300\tau\le 88n+53m\) fails on a size-minimal counterexample \(H\).

| Property | Reason | Status |
|---|---|---|
| \(\Delta\le 3\) | Deg-≥4 gives \(G\ge 0\) | **ESTABLISHED** |
| No isolates | \(a\ge 0\) | **ESTABLISHED** |
| No nonnegative-\(G\) cut (incl. \(q\)-form) | XVIII Ass6 | **ESTABLISHED** |
| Edge-critical | redundant-edge WLOG | **ESTABLISHED** |
| No 3-regular edge-subhypergraph | MidInj | **ESTABLISHED** |
| DRC1: \(H-v\) edge-critical for deg-3 \(v\) | XVIII Ass3 | **ESTABLISHED** |
| No \(\Delta\le 2\) \(m\ge 2\) component in \(H-v\) | XVIII Ass5 | **ESTABLISHED** |
| No edge of three deg-3 verts | XVIII Ass4 / XIX Ass1 | **INCOMPLETE** (demoted) |
| Connector graph on nonadj deg-3 = matching+isolates | XIX Ass3 | **ESTABLISHED** |
| Unavoidable reducible pattern list | MidInj, WS, OT, DRC, \(G\), stars | **INCOMPLETE** |

## Cleared subcase

All linear \(\Delta\le 2\) hosts obey weighted 53% (XVIII Ass1). Single-edge residual slack 17 is compatible with \(\mathrm{slack}(H-v)\le 52\).

## Verdict

| Claim | Status |
|---|---|
| Irreducible subcubic form of min CE | **ESTABLISHED** (narrowed; XIX-corrected) |
| Every such CE admits a reducible pattern | **INCOMPLETE** |
| Weighted 53% on all \(\Delta\le 2\) | **ESTABLISHED** |
| Weighted 53% universal | **INCOMPLETE** |
