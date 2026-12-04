# Weighted reduction theorem (deg ≥ 4)

**Phase:** XVII  
**Status:** `ESTABLISHED`  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase17-ass1-ass3-audit.md`

## Layman

If a point sits in at least four bolts, pay one hit there, delete it, and the remaining budget still covers — exactly when the vertex-coefficient plus four times the edge-coefficient is at least one.

## Theorem (deg-≥4 reduction)

Let \(a,b\ge 0\) with \(a+4b\ge 1\). Suppose every proper induced/edge-deleted descendant arising by deleting a vertex of degree \(\ge 4\) satisfies \(\tau\le an+bm\). Let \(H\) have a vertex \(v\) with \(\deg(v)\ge 4\). Then
\[
\tau(H)\le a\,n(H)+b\,m(H).
\]

### Proof

Let \(H'=H-v\) (delete \(v\) and its incident edges). Then \(\tau(H)\le\tau(H')+1\), \(n'=n-1\), and \(m'\le m-4\). By hypothesis
\[
\tau(H')\le a(n-1)+b m'\le a(n-1)+b(m-4).
\]
Hence
\[
\tau(H)\le a(n-1)+b(m-4)+1=an+bm+(1-a-4b)\le an+bm.
\]

## Family corollary

For \(a=1-4c/3\), \(b=c/3\) one has \(a+4b=1\) identically. Every target in the family (including HY, 53%, and \(5/9\)) is preserved by deg-≥4 deletion, with equality in the coefficient ledger.

## Boundary note

Exact degree 4 with \(a+4b=1\) gives credit \(G=0\) (Ass3): permitted as a boundary reduction in a minimal counterexample analysis.
