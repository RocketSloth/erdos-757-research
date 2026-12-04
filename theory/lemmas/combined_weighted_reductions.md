# Combined weighted reductions (credit with residual redundancy)

**Phase:** XVIII  
**Status:** formula `ESTABLISHED`; priority patterns `ESTABLISHED` (arith); AP-realizability mixed  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass6-combined-audit.md`

## Layman

Sacrifice a pile of points, keep a retainer already covered by that pile, and also cash in leftover bolts that were never load-bearing. One integer \(G\) says whether the cut pays for itself at 53%.

## Credit formula — `ESTABLISHED`

Delete \(D\) (\(|D|=d\)), retain \(R\) (\(|R|=r\); every edge meeting \(R\) meets \(D\)), and let \(q\) be the number of jointly removable edges in the residual \(K=H-D-R\) (edges deletable at fixed \(\tau(K)\)). Write \(e\) for edges meeting \(D\). Set
\[
\boxed{G=53(e+q)-212d+88r.}
\]
If \(G\ge 0\) then a minimal weighted CE cannot contain this configuration (same proof as Phase XVII \(G=53e-212d+88r\), with redundant residual edges contributing \(+53\) each to the RHS reclaim).

Special case \(q=0\): Phase XVII formula.

## Priority reductions — `ESTABLISHED` (arithmetic; realizability noted)

| Pattern | \(d\) | \(r\) | \(e\) | \(q\) | \(G\) | Notes |
|---|---:|---:|---:|---:|---:|---|
| Deg-3 creating a redundant residual edge | 1 | 0 | 3 | 1 | 0 | Boundary; forces reduction or boundary-state |
| Deg-3 creating an isolate retainer | 1 | 1 | 3 | 0 | 35 | Isolate in residual as \(R\) |
| Two deg-3 retaining two verts | 2 | 2 | 6 | 0 | 70 | Nonadjacent centers, \(e=6\) |
| Shared-edge two deg-3 + two isolate retainers | 2 | 2 | 5 | 0 | 17 | \(e=3+3-1=5\) |
| Deg-3 linked by a deg-2 (path of two triple-points) | 2 | \(\ge0\) | \(\ge5\) | \(\ge0\) | casewise | Restricts deg-2 corridors |
| Deg-2 neighbour safely retained when both edges covered by \(D\) | — | +1 | — | — | \(+88\) | Safe retainer |

### Shared-edge vs nonadjacent

- Shared edge, two centers, \(e=5\), retain two isolates: \(G=53\cdot5-212\cdot2+88\cdot2=265-424+176=17\ge 0\).
- Nonadjacent, \(e=6\), retain two: \(G=53\cdot6-212\cdot2+88\cdot2=318-424+176=70\ge 0\).
- Nonadjacent, \(e=6\), \(r=0\): \(G=-106<0\) (not a free reduction without retainers).

## Structural consequence for irreducible CE

A minimal weighted CE admits **no** \(G\ge 0\) cut. Combined with DRC1 and Ass5:

- No deg-3 vertex whose deletion creates a redundant residual edge without dropping \(\tau\) enough to compensate (boundary \(G=0\) still forbids strict CE growth).
- Deg-2 corridors between deg-3 vertices are tightly restricted (safe-retainer and shared-edge patterns).
- Pairs of deg-3 vertices at distance 1–2 in the 2-section are primary search targets for forced \(G\ge 0\).

## Verdicts

| Claim | Status |
|---|---|
| \(G=53(e+q)-212d+88r\) formula | **ESTABLISHED** |
| Sample values \(G=0,17,35,70\) | **ESTABLISHED** |
| Forbidding \(G\ge 0\) in min CE | **ESTABLISHED** |
| All priority patterns AP-realizable as named | **INCOMPLETE** (arith OK; some gadgets open) |
| Catalog exhausts irreducible subcubic | **INCOMPLETE** |
