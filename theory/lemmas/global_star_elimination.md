# Global deg-3 star elimination

**Phase:** XIX  
**Status:** HS residual inequality + weighted sufficient condition `ESTABLISHED`; existence of good \(T\) on every remaining host `INCOMPLETE`  
**Depends on:** XVIII maxdeg-2 / HS base; XVII weighted target  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass4-global-stars-audit.md`

## Layman

Pack as many pairwise non-coterminal triple-points as you can, delete them, and the leftover bolt system has maximum degree at most 2 — already known to obey a strong hitting-set bound. Adding back the packed triple-points produces a global inequality whose only extra penalty is a small “shape term” \(F=|T|+c-2z\). Whenever that shape term is at most about \(0.23n\) near saturation, the 53% budget holds. Exact matching on the leftover can beat the generic bound. Whether every stubborn host admits a packing making \(F\) small enough is the remaining gate — do not assume it.

## Aux graph and maximal independent set

Let \(H\) be linear \(3\)-uniform, \(\Delta\le 3\). Form the **co-AP graph** \(G_3\): vertices = deg-3 vertices of \(H\); edges join vertices that co-appear in some edge of \(H\).

Let \(T\) be a **maximal independent set** of \(G_3\), \(t=|T|\). Then:

1. No two vertices of \(T\) share an edge of \(H\) (independence) ⇒ the \(3t\) star-edges are distinct ⇒ deleting \(T\) removes exactly \(3t\) edges: \(m(H-T)=m-3t\).
2. Every deg-3 vertex outside \(T\) is adjacent in \(G_3\) to \(T\) (maximality) ⇒ every remaining vertex has degree \(\le 2\) in \(H-T\) (a deg-3 vertex not in \(T\) loses at least one edge into \(T\)). Vertices of degree \(\le 2\) in \(H\) stay at degree \(\le 2\). Hence \(\Delta(H-T)\le 2\).

Write:

- \(z\) = number of isolated vertices of \(H-T\) (degree 0 after deletion);
- \(H_{\mathrm{live}}\) = \(H-T\) with isolates deleted; \(n_{\mathrm{live}}=n-t-z\);
- \(m_{\mathrm{res}}=m-3t\);
- \(c\) = number of components of \(H_{\mathrm{live}}\) that contain at least one edge.

## HS per component — `ESTABLISHED`

Each edge-containing component of a linear \(\Delta\le 2\) isolate-free hypergraph obeys (Phase XVIII / HS Thm 3 (5), including the single-edge case with equality in the cleared form used below)
\[
9\tau(C)\le 2n(C)+2m(C)+1,
\]
and summing over \(c\) components (the \(+1\) per component):
\[
9\tau(H-T)\le 2n_{\mathrm{live}}+2m_{\mathrm{res}}+c.
\]
(Single-edge component: \(n=3,m=1,\tau=1\): \(9\le 6+2+1=9\), equality. Isolates contribute \(0\) to \(\tau\) and are excluded from \(n_{\mathrm{live}}\).)

**Empty residual.** If \(m_{\mathrm{res}}=0\), then \(\tau(H-T)=0\), \(c=0\), \(n_{\mathrm{live}}=0\), \(z=n-t\), and \(9\tau(H)\le 9t\).

**Disconnected / multiple comps.** Already accounted for by summing \(+1\) per edge-component.

## Lift to \(H\) — `ESTABLISHED`

Always \(\tau(H)\le t+\tau(H-T)\), so
\[
\boxed{9\tau(H)\le 2n+2m+t+c-2z.}
\]
**Proof.** \(9\tau\le 9t+2(n-t-z)+2(m-3t)+c=2n+2m+t+c-2z\). ∎

Define the **shape functional**
\[
F(T):=t+c-2z.
\]
Then \(9\tau\le 2n+2m+F(T)\).

## Weighted sufficient condition — `ESTABLISHED`

From \(9\tau\le 2n+2m+F\),
\[
300\tau\le\frac{100}{3}(2n+2m+F).
\]
This is \(\le 88n+53m\) iff
\[
100(2n+2m+F)\le 264n+159m\qquad\Leftrightarrow\qquad\boxed{100\,F(T)\le 64n-41m.}
\]
Near MidInj saturation \(m=n-2\): \(64n-41m=23n+82\), so \(F\le(23n+82)/100\approx 0.23n\).

**Audit empties/isolates.** Large \(z\) helps (\(F\) drops by \(2\) per isolate). Maximality of \(T\) interacts with isolate creation: each \(v\in T\) can isolate stub vertices whose only edges met \(T\).

## Exact residual matching — keep both

Phase XVIII: \(\tau(H-T)\le m_{\mathrm{res}}-\nu(L(H-T))\). When the line-graph matching exceeds the HS floor, the residual bound improves and can replace \(2n_{\mathrm{live}}+2m_{\mathrm{res}}+c\) by a tighter cleared form. **Keep both** the HS route and the exact-matching route; neither is discarded.

## Existence of good \(T\) — `INCOMPLETE`

The inequality \(100 F(T)\le 64n-41m\) is a **sufficient** condition for weighted 53% on that host. It is **not** claimed that every irreducible min-CE candidate admits such a \(T\). Optimizing \(F\) over maximal independent sets of \(G_3\) is Ass5.

## Verdicts

| Claim | Status |
|---|---|
| Maximal ind. \(T\) in co-AP ⇒ \(\Delta(H-T)\le 2\), \(m_{\mathrm{res}}=m-3t\) | **ESTABLISHED** |
| \(9\tau(H-T)\le 2n_{\mathrm{live}}+2m_{\mathrm{res}}+c\) | **ESTABLISHED** |
| \(9\tau\le 2n+2m+F(T)\) | **ESTABLISHED** |
| \(100F\le 64n-41m\Rightarrow\) weighted 53% | **ESTABLISHED** (sufficient) |
| Every remaining CE-host admits such \(T\) | **INCOMPLETE** |
| Exact matching may beat HS on residual | **ESTABLISHED** (method retained) |
