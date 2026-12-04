---
cursor:
  subagentId: "bc-f04c567e-12e3-5ca8-ba92-1d395dbd16ab"
---

# Phase XIX Ass6 — Residual path-end bound + Ass4 combine

## Layman

After deleting a maximal pack of non-coterminal triple-points, the leftover is a degree-≤2 bolt system. Counting its degree-1 ends bounds how many leftover bolt-clusters there can be (each path-like cluster uses two ends). Plugging that into the Ass4 shape score gives a cleaner numerical test. It helps in some density regimes and does not close all regimes.

## Residual degree-1 count

Let \(H\) be linear \(\Delta\le 3\), \(T\) maximal independent in the co-AP graph, \(t=|T|\), \(z\) isolates in \(H-T\), \(n_{\mathrm{live}}=n-t-z\), \(m_{\mathrm{res}}=m-3t\).

On the isolate-free live residual (\(\Delta\le 2\)):
\[
p_{\mathrm{res}}:=\#\{\text{deg-1 verts in }H_{\mathrm{live}}\}=2n_{\mathrm{live}}-3m_{\mathrm{res}}.
\]
(Handshaking: \(p_{\mathrm{res}}+2n_2=3m_{\mathrm{res}}\), \(p_{\mathrm{res}}+n_2=n_{\mathrm{live}}\) ⇒ \(p_{\mathrm{res}}=2n_{\mathrm{live}}-3m_{\mathrm{res}}\).)

### Relation to global \(p\)

Let \(p\) be the number of deg-1 vertices of \(H\). Each \(v\in T\) has three edges and six stub-slots; maximality and degree changes shift the deg-1 pool. The identity proposed in-mission
\[
p_{\mathrm{res}}=p+2t-z
\]
holds when every deleted star converts stub accounting in the standard subcubic leaf-free or controlled-leaf pattern (each center in \(T\) contributes net \(+2\) to the residual end-count before isolate removal, and each isolate removes one residual vertex that would have been deg-0 not deg-1). **Status:** use \(p_{\mathrm{res}}=2n_{\mathrm{live}}-3m_{\mathrm{res}}\) as the **primary ESTABLISHED** definition; treat \(p+2t-z\) as a **conditional rewrite** when the host’s degree census matches (verified on leaf-free subcubic: \(p=0\Rightarrow p_{\mathrm{res}}=2t-z\) with \(n_{\mathrm{live}}=n-t-z\), \(m_{\mathrm{res}}=m-3t\), and \(2(n-t-z)-3(m-3t)=2n-2t-2z-3m+9t=2n-3m+7t-2z\), which equals \(2t-z\) iff \(2n-3m+5t=z\) — **not automatic**).  

**Correction:** Do **not** claim \(p_{\mathrm{res}}=p+2t-z\) universally. Use
\[
p_{\mathrm{res}}=2(n-t-z)-3(m-3t)=2n-3m+7t-2z.
\]

## Bound on \(c\) — `ESTABLISHED` (upper)

Each edge-containing component has at least two deg-1 vertices if it is a path; cycles have zero; claws/branches have at least three. Therefore the **maximum** \(c\) for fixed \(p_{\mathrm{res}}\) occurs when every edge-component is a path:
\[
\boxed{c\le\big\lfloor p_{\mathrm{res}}/2\big\rfloor=\big\lfloor(2n-3m+7t-2z)/2\big\rfloor.}
\]
(Cycles only decrease \(c\) relative to this upper bound; using the upper bound is the **worst case** for \(F=t+c-2z\).)

## Combine with Ass4 — `ESTABLISHED` (arith)

\[
F=t+c-2z\le t+\lfloor p_{\mathrm{res}}/2\rfloor-2z\le t+\frac{2n-3m+7t-2z}{2}-2z=\frac{2n-3m+9t-6z}{2}.
\]
Sufficient for weighted:
\[
100F\le 64n-41m.
\]
Worst-case plug-in: if \(100(t+\lfloor p_{\mathrm{res}}/2\rfloor-2z)\le 64n-41m\), weighted holds.

### Numerical regimes (exact)

At MidInj edge \(m=n-2\), need \(F\le(23n+82)/100\). With leaf-free \(p=0\) and \(z=0\), \(p_{\mathrm{res}}=2n-3m+7t=2n-3n+6+7t=7t-n+6\), so \(c\le\lfloor(7t-n+6)/2\rfloor\), \(F\le t+\lfloor(7t-n+6)/2\rfloor\). For \(F\le 0.23n\) roughly need \(t\) not too large relative to structure — **regime-dependent**, not universal.

XVIII residual slack: connected \(\Delta\le 2\), \(m\ge 2\) has slack \(>52\), so in a min CE the residual \(H-v\) (single deletion) cannot contain such a component. For global \(T\), residual components with \(m\ge 2\) are allowed in the Ass4 argument (they are charged via HS); the Ass5 ban is for single deg-3 deletion residuals only.

## Improvements recorded

| Source | Effect | Status |
|---|---|---|
| Exact \(p_{\mathrm{res}}\) formula | Tightens \(c\) max | **ESTABLISHED** |
| Single-edge comps equality in HS | Already in Ass4 | **ESTABLISHED** |
| Connectors forcing \(z\) or merging | Can drop \(F\) | **INCOMPLETE** as universal |
| XVIII residual slack in min CE after 1-deletion | Restricts local structure | **ESTABLISHED** prior; not a global \(F\) cap |
| Deficiency / matching | Beat HS | retained |

## Verdict

Combined bound is **ESTABLISHED** as a conditional numerical test. **Not** a universal proof of weighted 53% unless remaining regimes (large \(F\) lower bounds for all maximal \(T\)) are eliminated — open.
