---
cursor:
  subagentId: "bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637"
---

# Phase XVIII Ass1 + Ass5 — Maxdeg-2 base via Haxell–Scott

**Auditor:** worker `bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637`  
**Date:** 2026-12-02 (America/Chicago)  
**Lemma:** `theory/lemmas/maximum_degree_two_base.md`  
**External:** Haxell–Scott arXiv:1406.7227 Thm 3 (5)

## Layman

All degree-≤2 bolt systems — including claws and Pasch, not just paths and loops — sit inside the 53% budget, with spare change larger than 52 whenever there are at least two bolts.

## Audit steps

1. **Line graph subcubic.** Linear 3-uniform \(\Delta(H)\le 2\Rightarrow\Delta(L)\le 3\). Connected \(H\) with \(m\ge 2\Rightarrow L\) connected with \(\ell\ge 1\).
2. **Identity \(\ell=3m-n\);** \(4n_3+3n_2+2n_1=m+2\ell\). Verified from handshaking.
3. **\(\tau\le m-\nu(L)\).** Matching construction: cover matched \(L\)-edges by deg-2 verts of \(H\), unmatched \(L\)-verts by deg-1 verts. (Equality checked on path/cycle/claw/Pasch/△+pendant; Ass1 uses ≤ only.)
4. **HS (5):** \(\nu\ge(4n_3+3n_2+2n_1)/9-c/9=(m+2\ell-c)/9\). Connected \(\Rightarrow\nu\ge(m+2\ell-1)/9\).
5. **\(9\tau\le 2n+2m+1\).** From (3)–(4) + \(\ell=3m-n\).
6. **Weighted:** slack \(\ge(64n-41m-100)/3\ge(55m-100)/3>0\) for \(m\ge 2\), \(n\ge 3m/2\).
7. **\(\alpha/n\ge 3/5\):** cleared on realizable range (\(m=2\Rightarrow n\ge 5\); abstract \(n=3,m=2\) non-linear).
8. **Disconnected / single-edge / isolates:** additivity; single-edge slack 17; isolates via \(a\ge 0\).
9. **Ass5:** \(m\ge 5\) from \((55m-100)/3>52\); \(m=2,3,4\) by enumeration of connected subcubic \(L\) (minima 246, 87, 104 all \(>52\)).

## Verdicts

| Claim | Status |
|---|---|
| Full maxdeg-2 weighted 53% (not just paths/cycles) | **ESTABLISHED** |
| Ass5 residual slack \(>52\) | **ESTABLISHED** |
| HS as density proof for \(\Delta(H)=3\) | **INCOMPLETE** |
