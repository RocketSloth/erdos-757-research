# Exact reduction credit catalog (target 53%)

**Phase:** XVII  
**Status:** formula `ESTABLISHED`; gadget realizability mixed  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-reduction-catalog-audit.md`

## Layman

To shrink a would-be counterexample, sacrifice a small set \(D\) of vertices and optionally keep a retainer \(R\) that is already “covered” by \(D\) (every bolt through \(R\) also hits \(D\)). The leftover core must then obey the weighted budget. A single integer \(G\) says whether the sacrifice paid for itself.

## Setup

Delete \(D\) (\(|D|=d\)), retain \(R\) (\(|R|=r\)) with the property that every edge meeting \(R\) also meets \(D\), and write \(K=H-D-R\). Let \(e\) be the number of edges that meet \(D\). Then every transversal of \(K\), plus \(D\), is a transversal of \(H\), so
\[
\tau(H)\le\tau(K)+d.
\]
Also \(n_K=n-d-r\) and \(m_K=m-e\) (no edge meets \(R\) without meeting \(D\), so all removed edges are among those counted by \(e\)).

## Credit for target \(c\)

With \(a=1-4c/3\), \(b=c/3\), the inequality on \(K\) lifts to \(H\) iff
\[
G_c:=be-(1-a)d+ar\ge 0.
\]

### At \(c=53/100\) (clear denominators ×300)

\[
\boxed{G=53e-212d+88r.}
\]
If \(G\ge 0\) then the configuration is reducible in a minimal counterexample to \(300\tau\le 88n+53m\).

## Catalog (linear 3-uniform, \(\Delta\le 3\) focus + deg4 boundary)

| Config | Internals | Externals | \(d\) | \(r\) | \(e\) | \(G\) | Restoration | Status |
|---|---|---|---:|---:|---:|---:|---|---|
| Deg-4 vertex | \(\{v\}\), 4 edges | none required | 1 | 0 | 4 | 0 | \(\tau\le\tau_K+1\) | **ESTABLISHED** |
| Deg-\(\ge5\) vertex | \(\{v\}\) | none | 1 | 0 | \(\ge5\) | \(\ge53\) | same | **ESTABLISHED** |
| Isolate | \(\{v\}\), no edge | — | 1 | 0 | 0 | \(-212\) | use \(a\ge0\), not \(G\) | **ESTABLISHED** (separate) |
| Leaf \(R=\emptyset\) | deg-1 \(v\) | — | 1 | 0 | 1 | \(-159\) | not nonnegative | **ESTABLISHED** (fails \(G\ge0\)) |
| Single edge | 3 verts, 1 edge | none | 1 | 2 | 1 | 17 | \(D\) hits unique edge; \(R\) covered | **ESTABLISHED** |
| Arithmetic \(G=35\) | — | — | 1 | 1 | 3 | 35 | ledger only | **ESTABLISHED** arith; AP-gadget **INCOMPLETE** |
| Arithmetic \(G=70\) | — | — | 1 | 2 | 2 | 70 | ledger only | **ESTABLISHED** arith; AP-gadget **INCOMPLETE** |
| Adjacent deg-3 | shared edge | pending | — | — | — | — | needs MidInj/WS | **INCOMPLETE** |
| Shared deg-2 nbr | — | — | — | — | — | — | — | **INCOMPLETE** |
| Loose path / cycle | maxdeg-2 | Ass6 | — | — | — | — | \(\tau=m-\nu(L)\) | **ESTABLISHED** base |
| Pasch | 6 verts, 4 edges | — | — | — | — | — | host satisfies weighted | **ESTABLISHED** as host; reduction **INCOMPLETE** |
| Source SCC / separator | Phase XII | — | — | — | — | — | not re-derived for \(G\) | **INCOMPLETE** |

## Edge-critical WLOG (for the weighted inequality)

If \(\tau(H-e)=\tau(H)\) and \(b\ge 0\), then \(an+b(m-1)\le an+bm\), so a failure on \(H\) yields a failure on \(H-e\). Minimal counterexamples may be taken edge-critical. **Caveat:** deleting a critical edge *decreases* \(\tau\), so the “preserves \(\tau\), shrinks RHS” slogan applies only to *redundant* edges.

## Not claimed

Closing all subcubic irreducible patterns (Ass5). Nonnegative \(G\) on every unavoidable set in \(\Delta\le 3\) MidInj linear hosts.
