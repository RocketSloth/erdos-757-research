# Degree-2 connector reductions

**Phase:** XIX  
**Status:** credit identity + listed configs `ESTABLISHED` (arithmetic); AP-forcing of enough connectors `INCOMPLETE`  
**Depends on:** Phase XVII \(G=53e-212d+88r\); Phase XVIII combined \(G\) with \(q\); min weighted CE  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass2-connectors-audit.md`

## Layman

Triple-points that do not share a bolt can still be linked by a double-point “connector” sitting on one bolt to each. Deleting those triple-points can leave the connectors (and other covered points) as free retainers. One integer says whether that cut pays for itself at the 53% budget. Two connectors between the same pair, or a connected web of three or more triple-points with enough retainers, always overpays — forbidden in a minimal counterexample. A single connector between two nonadjacent triple-points undershoots by at most 18, which caps the deficit of any surviving counterexample at 18.

## Setup

Let \(H\) be a size-minimal realizable CE to \(300\tau\le 88n+53m\), \(\Delta\le 3\). Write \(B\) for the set of degree-3 vertices.

A vertex \(x\) of degree 2 is a **connector** for a set \(D\subseteq B\) if both edges through \(x\) meet \(D\) (necessarily at distinct centers, by linearity and \(\deg(x)=2\)).

For \(D\subseteq B\) with \(|D|=t\), write \(e=e(D)\) for the number of edges meeting \(D\), and let \(R\) be a retainer set: every edge meeting \(R\) meets \(D\). Typically take \(R\) among vertices isolated by deleting \(D\) and all edges meeting \(D\) (connectors qualify). Credit:
\[
G=53e-212t+88r,\qquad r=|R|.
\]
Min CE forbids any such cut with \(G\ge 0\).

## Pairwise-nonadjacent centers — `ESTABLISHED`

If the \(t\) centers are **pairwise nonadjacent** (no edge of \(H\) contains two of them), then the \(3t\) star-edges are distinct, so \(e=3t\), and
\[
\boxed{G=88r-53t.}
\]
Hence \(G\ge 0\Leftrightarrow 88r\ge 53t\). Min CE forbids \(88r\ge 53t\).

### Shared-edge correction

If \(o:=3t-e(D)\ge 0\) counts the deficit from shared edges among centers (each shared edge between two centers reduces \(e\) by 1 relative to \(3t\)), then
\[
G=53(3t-o)-212t+88r=88r-53(t+o).
\]
Shared edges make \(G\) **smaller** (harder to forbid by this cut alone).

## Priority configurations — `ESTABLISHED` (arithmetic)

| Config | \(t\) | \(r\) lower | \(e\) | \(G\) | In min CE |
|---|---:|---:|---:|---:|---|
| (1) 2 nonadj centers + ≥1 connector | 2 | \(\ge 1\) | 6 | \(\ge 88-106=-18\) | Not forbidden by \(G\ge 0\); see deficit |
| (2) 2 nonadj + ≥2 connectors | 2 | \(\ge 2\) | 6 | \(\ge 176-106=70\) | **Forbidden** |
| (3) 3 nonadj + ≥2 connectors / retainers | 3 | \(\ge 2\) | 9 | \(\ge 176-159=17\) | **Forbidden** |
| (4) Connected \(t\ge 3\) nonadj with \(r\ge t-1\) | \(t\) | \(\ge t-1\) | \(3t\) | \(\ge 88(t-1)-53t=35t-88\) | **Forbidden** (\(t\ge 3\Rightarrow G\ge 17\)) |

**Connector ⇒ retainer.** Deleting \(D\) deletes both edges through a connector \(x\), so \(x\) is isolated in the residual and may be placed in \(R\). Thus each connector contributes at least \(+1\) to \(r\). Edges meeting a connector meet the centers in \(D\) by definition.

**Config (4) detail.** On the connector graph (centers adjacent when a deg-2 connector joins them), a tree on \(t\ge 3\) vertices has \(t-1\) connectors, hence \(r\ge t-1\), hence \(G\ge 35t-88>0\).

## Deficit link for config (1) — `ESTABLISHED`

Suppose a cut with parameters yielding \(G=-18\) is available (e.g. config (1) at equality \(r=1\)) and the residual \(K=H-D-R\) obeys \(D(K)\le 0\) (true for any proper residual of a min CE by minimality, after accounting for the deleted vertices/edges). Ledger:
\[
300\tau(H)\le 300t+300\tau(K)\le 300t+88(n-t-r)+53(m-e),
\]
so
\[
D(H)=300\tau-88n-53m\le 300t-88t-88r-53e=-G.
\]
At \(G=-18\): \(\boxed{D(H)\le 18}\).

(General: any realizable cut with credit \(G<0\) and residual obeying the weighted inequality forces \(D(H)\le -G\).)

## Edges meeting retainers hit centers — `ESTABLISHED`

By retainer definition: every edge meeting \(R\) meets \(D\). In particular every edge through a connector-retainer meets a selected center.

## Arithmetic forcing of enough connectors — `INCOMPLETE`

Whether every irreducible subcubic min CE must contain config (2)–(4) (or enough connectors to force \(G\ge 0\)) is open. Config (1) alone only caps deficit. Matching-structure constraints: see `connector_network_obstruction.md`.

## Verdicts

| Claim | Status |
|---|---|
| \(G=88r-53t\) for pairwise-nonadj deg-3 | **ESTABLISHED** |
| Shared form \(G=88r-53(t+o)\) | **ESTABLISHED** |
| Configs (2),(3),(4) forbidden in min CE | **ESTABLISHED** |
| Config (1) ⇒ \(G\ge-18\) ⇒ \(D\le 18\) when cut present | **ESTABLISHED** |
| Connector ⇒ retainer; edges through retainers hit centers | **ESTABLISHED** |
| Every min CE has enough connectors to forbid | **INCOMPLETE** |
