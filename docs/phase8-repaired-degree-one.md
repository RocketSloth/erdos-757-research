# Phase VIII — Repaired degree-one reduction

**Project:** OP-Labs / Erdős #757  
**Date:** 2026-12-02 (America/Chicago)  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/repaired-deg1-t5-t6-audit.md`

---

## Plain English

A **degree-one** vertex is a point that sits in exactly one 3-term arithmetic progression (one hyperedge).

An earlier proof tried to ban these in a smallest counterexample to the \(\lceil 5n/9\rceil\) bound, except when \(n\equiv 2\pmod 9\). That argument deleted *both* partners of the lonely point and then counted an extra free seat that was not actually free. An independent audit **refuted** it. That refutation still stands.

Phase VIII uses a **different deletion**:

1. Take the lonely point \(x\) and **one** partner \(y\).
2. Delete \(\{x,y\}\).
3. Take a largest AP-free set \(S\) in what remains.
4. Put \(x\) back. With \(y\) gone, \(x\)’s unique triple cannot complete, so \(S\cup\{x\}\) is still AP-free.

That gives a genuine extra point. For sizes with \(n\bmod 9\in\{1,4,6,8\}\), the ceiling \(\lceil 5n/9\rceil\) only drops by \(1\) when two vertices disappear, so the extra point reaches the bound and contradicts “counterexample.” Residue \(2\) still only reaches the near-miss value, so deg-1 vertices remain possible there under this move alone.

A **second proof** of the same ban: delete only the leaf. Both partners become mandatory in every maximum AP-free set of the remaining hypergraph, and that hypergraph’s slack budget cannot afford a mandatory vertex — except again at residue \(2\).

A related configuration **is** banned even at residue \(2\): two different leaf-edges that share a hub. Delete the two leaves and the hub, put the two leaves back, and you overshoot the bound on every surviving residue.

| Claim | Status |
|---|---|
| Original deg-1 proof | **REFUTED** (preserved) |
| Repaired T5: no deg-1 when \(n\not\equiv 2\pmod 9\) | **ESTABLISHED** |
| Deg-1 forbidden when \(n\equiv 2\pmod 9\) by T5 / essential neighbors | **INCOMPLETE** (open) |
| Essential-neighbor second proof (off residue \(2\)) | **ESTABLISHED** |
| T6: intersecting leaf edges (shared hub) forbidden | **ESTABLISHED** |

---

## Formal mathematics

### Background

Let \(g(n)=\lceil 5n/9\rceil\). Let \(A\) be a \((4,5)\)-set of size \(n\) and \(H=H(A)\) its 3-uniform A.P.-hypergraph. Assume \(H\) is a **size-minimal counterexample** to \(\alpha(H)\ge g(n)\): \(\alpha(H)\le g(n)-1\), and every proper nonempty induced subhypergraph obeys the bound. Then \(n\bmod 9\in\{1,2,4,6,8\}\) and \(g(n)=g(n-1)+1\).

### Historical note (must remain)

**Original move.** \(\deg(x)=1\), unique edge \(\{x,y,z\}\), \(H':=H-\{y,z\}\), claim \(\alpha(H)\ge\alpha(H')+1\).  
**Status: REFUTED.** The vertex \(x\) is isolated in \(H'\), so a maximum independent set of \(H'\) already contains \(x\); only \(\alpha(H)\ge\alpha(H')\ge g(n-2)\) is justified, which does not contradict the CE bound off residue \(2\).

### Theorem T5 (repaired)

Let \(\deg(x)=1\) with unique edge \(\{x,y,z\}\). Set \(H':=H-\{x,y\}\). Let \(S\) be a maximum independent set of \(H'\). Then \(S\cup\{x\}\) is independent in \(H\) (the unique \(x\)-edge needs \(y\)). Hence
\[
\alpha(H)\;\ge\;\alpha(H')+1\;\ge\; g(n-2)+1.
\]
Since \(g(n)=g(n-2)+1\) for \(n\not\equiv 2\pmod 9\), one obtains \(\alpha(H)\ge g(n)\), contradiction.  
**Conclusion:** a size-minimal CE has \(\delta(H)\ge 2\) whenever \(n\not\equiv 2\pmod 9\).  
For \(n\equiv 2\pmod 9\), the same move only yields \(\alpha(H)\ge g(n)-1\).

**Status: ESTABLISHED** (residue \(2\): INCOMPLETE).

### Assignment 2 (essential neighbors)

If \(\deg(x)=1\) with unique edge \(\{x,y,z\}\), then \(\alpha(H-x)=\alpha(H)=g(n-1)\), and both \(y,z\) lie in every maximum independent set of \(H-x\). The tight slack
\[
s=9\alpha(H-x)-5(n-1)
\]
equals \(0,4,3,2,1\) for \(n\equiv 1,2,4,6,8\pmod 9\) respectively. Deleting an essential vertex drops slack by \(4\); for \(s\in\{0,1,2,3\}\) this yields negative slack, contradicting hereditary \(\alpha\ge g\). Thus deg-1 is forbidden for \(n\not\equiv 2\pmod 9\). At \(n\equiv 2\) one has \(s=4\), so \(s'=0\) and the argument stops.

**Status: ESTABLISHED** (same residue-\(2\) gap).

### Theorem T6 (intersecting leaf edges)

Let \(x\neq w\) be deg-1 vertices with distinct edges \(\{x,v,y\}\) and \(\{w,v,z\}\) sharing hub \(v\). Set \(H'':=H-\{x,w,v\}\). Restoring \(\{x,w\}\) to a maximum independent set of \(H''\) preserves independence, so
\[
\alpha(H)\;\ge\; g(n-3)+2.
\]
Always \(g(n)\le g(n-3)+2\), and equality holds on all CE residues \(\{1,2,4,6,8\}\). Hence \(\alpha(H)\ge g(n)\), contradiction — **including** \(n\equiv 2\pmod 9\).

**Status: ESTABLISHED.**

---

## Files

- This summary: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-repaired-degree-one.md`
- Full audit: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/repaired-deg1-t5-t6-audit.md`
- Prior refutation (original proof): `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/deg1-n-not-2-audit.md`
- Session report: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-session-report.md`
