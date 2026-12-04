# Maximum-degree-2 base for weighted 53%

**Phase:** XVIII  
**Status:** `ESTABLISHED` (all connected linear 3-uniform \(\Delta\le 2\), not only paths/cycles)  
**External:** Haxell–Scott, arXiv:1406.7227, Theorem 3 (5)  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass1-maxdeg2-audit.md`

## Layman

When no point sits in more than two bolts, the bolts still may branch or form Pasch-like clusters — not just necklaces and chains. Even so, the hitting-set size is “number of bolts minus a matching in the bolt-overlap graph,” and Haxell–Scott’s strongest cubic matching bound forces that hitting set under the 53% budget. Disconnected hosts follow by adding components. Single bolts and lonely points are handled separately.

## Setup

Let \(H=(V,E)\) be a **linear** \(3\)-uniform hypergraph with \(\Delta(H)\le 2\), no isolated vertices, \(n=|V|\), \(m=|E|\ge 1\). Write \(L=L(H)\) for the line graph (vertices \(=E\); adjacency \(=\) share a vertex of \(H\)). Linearity \(\Rightarrow\) \(L\) is simple. Degree bound \(\Delta(H)\le 2\Rightarrow\Delta(L)\le 3\), so \(L\) is subcubic.

Let \(n_i\) be the number of degree-\(i\) vertices of \(L\), and let \(\ell:=|E(L)|\). Handshaking in \(H\) gives \(\sum_{v\in V}\deg(v)=3m\) with each \(\deg(v)\in\{1,2\}\), so writing \(n_2(H)\) for the number of degree-\(2\) vertices of \(H\),
\[
\ell=n_2(H)=3m-n.
\]
(Each deg-\(2\) vertex of \(H\) contributes exactly one edge of \(L\); linearity prevents double-counting.)

Also \(n_1+n_2+n_3=m\) and \(n_1+2n_2+3n_3=2\ell\), hence
\[
4n_3+3n_2+2n_1=m+2\ell.
\]

## Transversal–matching bound — `ESTABLISHED`

**Lemma (τ ≤ m − ν(L)).**  
\[
\tau(H)\le m-\nu(L(H)).
\]
(Equality holds for all path/cycle/claw/Pasch/triangle-plus-pendant checks and whenever an optimal mixed cover of \(L\) may be taken with matched \(L\)-edges; Ass1 uses only the inequality.)

**Proof (upper bound only — all that weighted 53% needs).**  
Deg-\(2\) vertices of \(H\) biject with edges of \(L\); deg-\(1\) vertices of \(H\) lie in a unique bolt and cover that \(L\)-vertex. Take a maximum matching \(M\) of \(L\). Cover each matched \(L\)-edge by its corresponding deg-\(2\) vertex of \(H\), and cover each unmatched \(L\)-vertex by a deg-\(1\) vertex of \(H\) inside that bolt. This hits every bolt, at cost
\[
|M|+(m-2|M|)=m-\nu(L).
\]
Hence \(\tau(H)\le m-\nu(L)\). ∎

**Remark.** Here \(\nu(L)\) is the matching number of the *line graph*, not \(\nu(H)=\alpha(L)\). For the claw \(L\cong K_{1,3}\): \(\nu(L)=1\), \(\tau=3=m-\nu(L)\), while \(\nu(H)=3\).

## Haxell–Scott lower bound — `ESTABLISHED`

**Theorem (HS Thm 3 (5); arXiv:1406.7227).** For a subcubic graph \(G\) with \(c\) components,
\[
\nu(G)\ge\frac{4n_3}{9}+\frac{n_2}{3}+\frac{2n_1}{9}-\frac{c}{9}=\frac{4n_3+3n_2+2n_1}{9}-\frac{c}{9}.
\]

**Corollary (connected \(L\)).** If \(L\) is connected then
\[
\nu(L)\ge\frac{m+2\ell-1}{9},
\]
and therefore
\[
\tau(H)\le m-\nu(L)\le m-\frac{m+2\ell-1}{9}=\frac{8m-2\ell+1}{9}.
\]
Substitute \(\ell=3m-n\):
\[
\boxed{9\tau(H)\le 2n+2m+1.}
\]

## Weighted 53% on connected \(\Delta\le 2\), \(m\ge 2\) — `ESTABLISHED`

Assume \(m\ge 2\) and no isolates. Then \(3m=\sum\deg\le 2n\), i.e. \(n\ge 3m/2\).

From \(9\tau\le 2n+2m+1\),
\[
88n+53m-300\tau\ge 88n+53m-\frac{300}{9}(2n+2m+1)=\frac{64n-41m-100}{3}.
\]
Under \(n\ge 3m/2\),
\[
64n-41m-100\ge 64\cdot\frac{3m}{2}-41m-100=55m-100.
\]
For \(m\ge 2\): \(55m-100\ge 10>0\), so
\[
300\tau\le 88n+53m.
\]
(The inequality is strict for the slack form whenever \(55m>100\), i.e. \(m\ge 2\) already gives nonnegative slack lower bound \(10/3\) at the abstract boundary \(n=3m/2\).)

### Density corollary

\[
\alpha=n-\tau\ge n-\frac{2n+2m+1}{9}=\frac{7n-2m-1}{9}.
\]
Under \(n\ge 3m/2\) and realizability (\(n\ge 5\) for \(m=2\); abstract \(n=3,m=2\) is non-linear), \(\alpha/n\ge 3/5\). (Boundary check: \(m=2,n=5\Rightarrow\alpha\ge 10/3\), ratio \(2/3>3/5\); \(m\ge 3\) with \(n\ge\lceil 3m/2\rceil\) clears \(8n-10m\ge 5\).)

## Disconnected hosts — `ESTABLISHED`

If \(H=\bigsqcup_j H_j\) with each \(H_j\) free of isolates, then \(\tau=\sum\tau_j\), \(n=\sum n_j\), \(m=\sum m_j\). The inequality \(300\tau\le 88n+53m\) is linear, so it holds for \(H\) once it holds for every component with \(m_j\ge 1\). Components with \(m_j=1\) (single edge, \(n_j=3\), \(\tau_j=1\)): \(300\le 88\cdot 3+53=317\), slack \(17\). Empty/isolate components are excluded by the no-isolate hypothesis (or deleted using \(a=22/75\ge 0\)).

## Scope note (closes Ass1 fully)

This argument uses only linearity, \(\Delta\le 2\), and HS (5) on \(L(H)\). It covers **all** such hosts — paths, cycles, claws, Pasch, triangle-plus-pendant, and every other connected subcubic line graph arising from a linear \(\Delta\le 2\) triple system — not merely path/cycle formulas.

## Ass5 — residual slack \(>52\) — `ESTABLISHED`

**Lemma.** Every connected linear \(3\)-uniform \(H\) with \(\Delta\le 2\), no isolates, and \(m\ge 2\) has weighted slack \(88n+53m-300\tau>52\).

**Proof.** From Ass1, slack \(\ge(64n-41m-100)/3\ge(55m-100)/3\). For \(m\ge 5\): \((55m-100)/3\ge 175/3>52\).

For \(m=2,3,4\): use the exact formula under \(\tau\le m-\nu(L)\) and \(n=3m-\ell\),
\[
\mathrm{slack}\ge 17m-88\ell+300\nu(L),
\]
and enumerate connected subcubic line graphs:

| \(m\) | Type | \(\ell\) | \(\nu(L)\) | Slack \(\ge\) |
|---:|---|---:|---:|---:|
| 2 | \(K_2\) | 1 | 1 | 246 |
| 3 | \(P_3\) | 2 | 1 | 175 |
| 3 | \(C_3\) | 3 | 1 | 87 |
| 4 | claw \(K_{1,3}\) | 3 | 1 | 104 |
| 4 | \(P_4\) | 3 | 2 | 404 |
| 4 | \(C_4\) / paw / △+pendant | 4 | 2 | 316 |
| 4 | \(K_4-e\) | 5 | 2 | 228 |
| 4 | Pasch \(K_4\) | 6 | 2 | 140 |

All exceed 52. (Single-edge \(m=1\): slack \(17\le 52\), allowed as a residual.) ∎

**Corollary (forbidden residual).** In a min weighted CE, for every deg-\(3\) \(v\), the host \(H-v\) has **no** connected component that is \(\Delta\le 2\) with \(\ge 2\) edges — such a component would contribute slack \(>52\), exceeding \(\mathrm{slack}(H-v)\le 52\).

No bounded computer search is offered as a universal proof; the argument is the slack arithmetic above.

## Verdicts

| Claim | Status |
|---|---|
| \(\tau\le m-\nu(L)\) for linear \(\Delta\le 2\) | **ESTABLISHED** |
| \(9\tau\le 2n+2m+1\) via HS (5) when \(L\) connected | **ESTABLISHED** |
| \(300\tau\le 88n+53m\) for connected \(m\ge 2\), no isolates | **ESTABLISHED** |
| \(\alpha/n\ge 3/5\) on realizable connected hosts | **ESTABLISHED** |
| Disconnected / single-edge / isolates | **ESTABLISHED** (additivity + separate) |
| Connected \(\Delta\le 2\), \(m\ge 2\) \(\Rightarrow\) slack \(>52\) | **ESTABLISHED** |
| No \(\Delta\le 2\) \(m\ge 2\) component in \(H-v\) for min CE | **ESTABLISHED** |
| HS lift to \(\Delta(H)=3\) line graphs as a density proof | **INCOMPLETE** (not claimed here) |
