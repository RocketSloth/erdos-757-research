---
cursor:
  subagentId: "bc-f04c567e-12e3-5ca8-ba92-1d395dbd16ab"
---

# Phase XIX Ass4 — Global star elimination audit

**Lemma:** `theory/lemmas/global_star_elimination.md`

## Chain

Maximal ind. \(T\) in co-AP graph ⇒ \(e(T)=3t\), \(\Delta(H-T)\le2\).  
HS per edge-comp: \(9\tau(H-T)\le 2n_{\mathrm{live}}+2m_{\mathrm{res}}+c\) (single-edge equality 9=9).  
Lift: \(9\tau\le 2n+2m+F\), \(F=t+c-2z\).  
Weighted iff \(100F\le64n-41m\).

Empties: \(m_{\mathrm{res}}=0\Rightarrow\tau(H-T)=0\), \(F=t-2z\) with \(z=n-t\). Isolates excluded from \(n_{\mathrm{live}}\). Disconnected: \(+1\) per edge-comp.

Exact matching \(\tau\le m_{\mathrm{res}}-\nu(L)\) retained as alternative residual bound.

Existence of good \(T\): **INCOMPLETE** (Ass5).
