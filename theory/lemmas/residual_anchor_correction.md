# Residual-anchor correction (Phase XX Ass1)

**Phase:** XX  
**Status:** identity + MidInj component bound `ESTABLISHED`; Phase XIX Ass6 formula `CORRECTED`  
**Depends on:** Phase XI anchors \(p=n-m\); Phase XIV live residual anchors; XIX Ass4 global stars  
**Supersedes:** XIX Ass6 primary definition that set \(p_{\mathrm{res}}=2n_{\mathrm{live}}-3m_{\mathrm{res}}\)

## Layman

After packing and deleting a star pack of triple-points, recount the free hinges on what is left. Those hinges are **anchors** (points minus bolts on the live leftover), not the number of degree-1 endpoints. Phase XIX mixed the two. The corrected hinge count is what MidInj uses to cap how many leftover bolt-clusters there can be.

## Definitions

Let \(H\) be linear \(3\)-uniform, \(\Delta\le 3\), with MidInj anchors \(p:=n-m\).  
Let \(T\) be a maximal independent set in the co-AP graph on deg-3 vertices, \(t=|T|\). Write:

- \(m_{\mathrm{res}}=m-3t\),
- \(z\) = number of isolated vertices of \(H-T\),
- \(n_{\mathrm{live}}=n-t-z\),
- \(H_{\mathrm{live}}\) = isolate-free part of \(H-T\),
- \(c\) = number of edge-containing components of \(H_{\mathrm{live}}\).

## Correct residual anchors — `ESTABLISHED`

\[
\boxed{p_{\mathrm{res}}:=n_{\mathrm{live}}-m_{\mathrm{res}}=n-t-z-(m-3t)=p+2t-z.}
\]

**Proof.** Expand \(n_{\mathrm{live}}-m_{\mathrm{res}}=(n-t-z)-(m-3t)=n-m+2t-z=p+2t-z\). ∎

## What XIX computed instead — `CORRECTED`

Handshaking on the live residual alone gives the **degree-1 count**
\[
\#\{\text{deg-1 verts in }H_{\mathrm{live}}\}=2n_{\mathrm{live}}-3m_{\mathrm{res}}=2n-3m+7t-2z,
\]
because \(p_{\mathrm{deg1}}+2n_2^{\mathrm{H}}=3m_{\mathrm{res}}\) and \(p_{\mathrm{deg1}}+n_2^{\mathrm{H}}=n_{\mathrm{live}}\) (degrees in \(\{1,2\}\)).  
Phase XIX Ass6 set “\(p_{\mathrm{res}}=2n-3m+7t-2z\)” and bounded \(c\le\lfloor p_{\mathrm{res}}/2\rfloor\) as if that quantity were anchors. **That quantity is not anchors.** Anchors and deg-1 ends agree on pure path residuals, and diverge as soon as the residual has cycles or branching (claws / Pasch-type \(\Delta\le 2\) clusters).

| Quantity | Formula | Role |
|---|---|---|
| Residual **anchors** \(p_{\mathrm{res}}\) | \(n_{\mathrm{live}}-m_{\mathrm{res}}=p+2t-z\) | MidInj hinge budget |
| Residual **deg-1 count** | \(2n_{\mathrm{live}}-3m_{\mathrm{res}}=2n-3m+7t-2z\) | Path-end census only |

## Bound \(2c\le p_{\mathrm{res}}\) — `ESTABLISHED` (per-component MidInj anchors; Phase XXI)

**Primary proof (XXI Ass1):** each MidInj edge-component \(C_i\) of the live residual satisfies \(n_i-m_i\ge 2\) (each surviving edge retains a unique midpoint; a nonempty edge-component has ≥2 non-midpoint hinges). Summing over the \(c\) edge-components:
\[
\sum_i(n_i-m_i)=n_{\mathrm{live}}-m_{\mathrm{res}}=p_{\mathrm{res}}\ge 2c.
\]
This is a **direct sum of per-component anchor lower bounds** — not a matching-deficiency / Tutte–Berge argument alone.
\[
\boxed{2c\le p_{\mathrm{res}}=p+2t-z.}\qquad\Rightarrow\qquad c\le\Big\lfloor\frac{p+2t-z}{2}\Big\rfloor.
\]
**Do not** replace this by \(c\le\lfloor(2n-3m+7t-2z)/2\rfloor\) when the goal is an anchor/MidInj bound.

### Infeasible sample (XXI)

\((n,m,t,z)=(15,12,1,1)\): deg-1 count \(2n_{\mathrm{live}}-3m_{\mathrm{res}}=-1<0\) ⇒ **infeasible** as a \(\Delta\le 2\) residual (not an exceptional MidInj case). Anchors remain \(p_{\mathrm{res}}=4\).

## Downstream impact on XIX Ass6 combine — `ESTABLISHED`

XIX combined
\[
F=t+c-2z\le t+\Big\lfloor\frac{2n-3m+7t-2z}{2}\Big\rfloor-2z
\]
using the **wrong** (deg-1) quantity. The corrected worst-case plug-in is
\[
F\le t+\Big\lfloor\frac{p+2t-z}{2}\Big\rfloor-2z.
\]
Near MidInj \(p=2\), \(z=0\): \(F\le t+\lfloor(2+2t)/2\rfloor=t+(1+t)=2t+1\).  
Previous (wrong) leaf-free rewrite produced \(F\le t+\lfloor(7t-n+6)/2\rfloor\), a different regime cut. All XIX certificates/claims that relied on \(p_{\mathrm{res}}=2n-3m+7t-2z\) as anchors are **retracted** and replaced by this lemma. The Ass4 sufficient condition \(100F\le 64n-41m\) itself is unchanged; only the \(c\)-estimate feeding it changes.

## Keep both quantities

- Use **anchors** \(p_{\mathrm{res}}=p+2t-z\) for MidInj / matching / \(2c\le p_{\mathrm{res}}\) / CM1 hinge budgets.
- Use **deg-1 count** only for path-end or \(\Delta\le 2\) tree-like end census, never as a drop-in for \(p_{\mathrm{res}}\).

## Verdicts

| Claim | Status |
|---|---|
| \(p_{\mathrm{res}}=n_{\mathrm{live}}-m_{\mathrm{res}}=p+2t-z\) | **ESTABLISHED** |
| XIX \(p_{\mathrm{res}}=2n-3m+7t-2z\) as anchors | **REFUTED** (wrong quantity; that formula = deg-1 count) |
| \(2c\le p_{\mathrm{res}}\) (worst-case MidInj component cap) | **ESTABLISHED** |
| Corrected \(F\) worst-case via \(\lfloor p_{\mathrm{res}}/2\rfloor\) | **ESTABLISHED** |
| Universal weighted 53% from this alone | **INCOMPLETE** |
