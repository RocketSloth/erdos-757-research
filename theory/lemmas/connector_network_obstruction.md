# Connector-network obstruction

**Phase:** XIX  
**Status:** matching structure `ESTABLISHED`; count/orientation kill of evasion `INCOMPLETE`  
**Depends on:** `degree_two_connectors.md` configs (2)–(4)  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass3-connector-network-audit.md`

## Layman

Draw a graph whose dots are pairwise nonadjacent triple-points, and connect two dots when a double-point connector joins them. Parallel connectors between the same pair are banned, and any connected blob of three or more dots with enough retainers is banned. So the only surviving connector networks are disjoint single links plus lonely dots. That sharply limits how many connectors a stubborn counterexample can carry — but killing every escape route that uses direct bolt-adjacency (centers that do share a bolt) still needs MidInj / orientation work.

## Connector graph

Let \(U\subseteq B\) be a set of pairwise nonadjacent deg-3 vertices (an independent set in the co-AP graph of Ass4). Form a multigraph \(C_U\):

- \(V(C_U)=U\);
- each deg-2 connector whose two edges meet two distinct vertices of \(U\) contributes one edge of \(C_U\) between those centers.

## Forbidden substructures in min CE — `ESTABLISHED`

From `degree_two_connectors.md`:

| Pattern in \(C_U\) | Reason | Status |
|---|---|---|
| Parallel edges (multiplicity \(\ge 2\)) | Config (2): \(r\ge 2\), \(G\ge 70\) | **Forbidden** |
| Connected component with \(t\ge 3\) verts | Tree ⇒ \(r\ge t-1\), \(G\ge 35t-88>0\) (config 4); denser comps only add retainers | **Forbidden** |
| Triangle / longer cycle on \(\ge 3\) | Same as connected \(t\ge 3\) | **Forbidden** |

Hence every component of \(C_U\) is either an **isolate** or a **single edge** (a matching edge). In a min CE:
\[
\boxed{C_U\text{ is a simple matching plus isolates.}}
\]

## Connector count — `ESTABLISHED` (upper shape)

Let \(\mu\) be the number of matching edges in \(C_U\) (i.e. connector-linked pairs). Then the number of connectors contributing to \(C_U\) equals \(\mu\) (no parallels), and
\[
\mu\le\lfloor |U|/2\rfloor.
\]
Each matched pair is a config-(1) cut with \(G\ge-18\), hence forces \(D(H)\le 18\) if the residual obeys weighted (Ass2). Multiple matched pairs may be deleted jointly: for \(t=2\mu\) pairwise-nonadj matched centers with \(r\ge\mu\) connectors,
\[
G\ge 88\mu-53\cdot 2\mu=88\mu-106\mu=-18\mu.
\]
Joint deletion of all matched pairs gives \(D\le 18\mu\) — weak when \(\mu\) is large; the useful constraint is local (each pair caps \(D\le 18\)) together with forbidding \(r\ge 2\) on any single pair.

## Direct AP vs connector adjacency — `INCOMPLETE`

Centers that **share** an edge are excluded from \(U\) (pairwise-nonadj hypothesis). Evasion route: a large co-AP cluster where many deg-3 vertices are adjacent in the co-AP graph, so the nonadj pool \(U\) is small and carries few connectors.

Tools recorded for later kill (not closed this phase):

- **MidInj** \(m\le n-2\) limits total edges among a co-AP clique of deg-3 verts.
- **Orientations / weak Sidon:** an edge of three deg-3 is OT-full-drop (Ass1 flexibility; prohibition still INCOMPLETE) — pressure, not yet a ban.
- **Shared-edge credit** \(G=88r-53(t+o)\): adjacent centers reduce \(e\), weakening this particular cut; other cuts (Ass6 combined, single-vertex DRC1) must compensate.
- **DRC1 residual:** after deleting one deg-3, no nontrivial \(\Delta\le 2\) multi-edge component (XVIII Ass5) — corridors between remaining centers are tightly constrained.

## Verdicts

| Claim | Status |
|---|---|
| \(C_U\) matching + isolates in min CE | **ESTABLISHED** |
| No parallel connectors on nonadj pairs | **ESTABLISHED** |
| No connected \(t\ge 3\) connector component on nonadj pool | **ESTABLISHED** |
| Universal bound on \(\mu\) forcing weighted 53% | **INCOMPLETE** |
| Direct-AP evasion eliminated | **INCOMPLETE** |
