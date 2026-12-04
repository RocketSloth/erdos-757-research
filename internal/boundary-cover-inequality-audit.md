---
cursor:
  subagentId: "bc-0544ef0e-dbed-5350-9769-d73e87b838c7"
---

# Phase VII audit: deletion + boundary-cover inequalities (Erdős #757 nonblockers)

**Auditor**: worker `bc-0544ef0e-dbed-5350-9769-d73e87b838c7`  
**Tasks**: OL-30 (general deletion), OL-31 (boundary conflict cover)

**Primary context**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/essential-interior-vertex-audit.md` (Phase VI: essential 00-interior)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-piece-reduction-audit.md` (blocker + deficit nonblocker)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-separator-slack-audit.md` (T1–T2 profiles, slack \(s\in\{1,2,3,4\}\) on nonblockers)

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `REFUTED`

---

## 0) Setup

Work inside a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample. Let \(I\) be the interior of a T2-nonblocker piece with
\[
|I|=m,\qquad a=\alpha(H[I]),\qquad s=9a-5m\ge 0,
\]
and joint-boundary deficit \(\delta=a-d\ge 1\) for the interior 11-count \(d\).

Hereditary bound (size-minimality): every proper vertex subset \(W\) satisfies \(\alpha(H[W])\ge g(|W|)=\lceil 5|W|/9\rceil\), hence also the density form \(9\alpha(H[W])\ge 5|W|\).

---

## 1) General deletion inequality

**Claim.** For \(X\subset I\) with \(|X|=r\),
\[
9\alpha(I\setminus X)\ge 5(m-r)
\quad\Longrightarrow\quad
a-\alpha(I\setminus X)\le \Bigl\lfloor\frac{s+5r}{9}\Bigr\rfloor.
\]
Minimality supplies the hypothesis.

### 1.1 Pure arithmetic

Write \(\alpha'=\alpha(I\setminus X)\). From \(9\alpha'\ge 5(m-r)\),
\[
a-\alpha'\le a-\frac{5(m-r)}{9}=\frac{9a-5m+5r}{9}=\frac{s+5r}{9}.
\]
Since \(a-\alpha'\) is an integer,
\[
a-\alpha'\le\Bigl\lfloor\frac{s+5r}{9}\Bigr\rfloor.
\]

| Status | `ESTABLISHED` (pure arithmetic; no CE hypothesis) |
|---|---|

### 1.2 Minimality supplies the hypothesis

\(I\setminus X\) is a strictly smaller vertex set than the global CE, so
\[
\alpha(I\setminus X)\ge g(m-r)\ge\frac{5(m-r)}{9}.
\]

| Status | `ESTABLISHED` (given size-minimal CE ⇒ hereditary \(g\)-bound) |
|---|---|

### 1.3 Density vs ceil

The ceil form \(a-\alpha'\le a-g(m-r)\) is at least as strong. Independently checked for all \(m<200\), slack offsets \(t\in\{0,1,2\}\), and \(r\le 20\): the ceil drop bound never exceeds \(\lfloor(s+5r)/9\rfloor\). So the claimed density-floor form is valid (occasionally loose, never wrong).

| “Floor form is correct” | `ESTABLISHED` |
|---|---|
| “Floor form always matches ceil tightness” | not claimed; can be strictly weaker |

### 1.4 Equivalent chip form

Rearranging gives the integer ledger
\[
9\bigl(a-\alpha(I\setminus X)\bigr)\le s+5r.
\]
Same status as §1.1–1.2.

---

## 2) Boundary conflict cover

**Definition.** A set \(X\subseteq I\) with \(|X|=\kappa\) is a **boundary conflict cover** (for separator \(\{u,v\}\)) if \(X\) intersects every AP-edge of the piece that meets \(u\) or \(v\).

This includes:
- edges \(\{u,x,y\}\) or \(\{v,x,y\}\) with \(x,y\in I\);
- edges \(\{u,v,w\}\) with \(w\in I\) (the third vertex must lie in \(X\)).

It does **not** require hitting edges contained entirely in \(I\).

### 2.1 Cover \(\Rightarrow\) \(d\ge\alpha(I\setminus X)\)

Let \(J\subseteq I\setminus X\) be a maximum independent set of \(H[I\setminus X]\). Then \(\{u,v\}\cup J\) is independent in the piece:
- no edge inside \(J\) (interior independence);
- no edge meeting \(\{u,v\}\) can sit inside \(\{u,v\}\cup J\), because every such edge hits \(X\) and \(J\cap X=\emptyset\).

Hence the 11-count satisfies \(d\ge|J|=\alpha(I\setminus X)\).

| Status | `ESTABLISHED` |
|---|---|

**Necessity of \(\{u,v,w\}\) edges.** If those are omitted from the cover requirement, take \(w\notin X\) with \(\{u,v,w\}\) an edge and \(w\in J\): then \(\{u,v\}\cup J\) fails to be independent, so \(d\ge\alpha(I\setminus X)\) is `REFUTED`. The cover definition must include them.

In a linear 3-graph (true for \((4,5)\) AP-hypergraphs) there is at most one such \(w\).

### 2.2 Deficit bounds

Combine §2.1 with §1 (\(r=\kappa\)):
\[
\delta=a-d\le a-\alpha(I\setminus X)\le\Bigl\lfloor\frac{s+5\kappa}{9}\Bigr\rfloor.
\]
For integers \(\delta,\kappa,s\),
\[
\delta\le\Bigl\lfloor\frac{s+5\kappa}{9}\Bigr\rfloor
\quad\Longleftrightarrow\quad
\kappa\ge\Bigl\lceil\frac{9\delta-s}{5}\Bigr\rceil.
\]
(Equivalence rechecked on this VM for \(s\in[0,19]\), \(\delta\in[0,14]\), \(\kappa\in[0,39]\): zero failures.)

| Status | `ESTABLISHED` (given hereditary deletion + cover definition) |
|---|---|

### 2.3 Not a full transversal

A full transversal hits **every** edge, including interior-only APs. A boundary conflict cover only hits edges incident to \(\{u,v\}\).

| Comparison | Verdict |
|---|---|
| Conflict cover \(\Rightarrow\) transversal | `REFUTED` (interior edges may miss \(X\)) |
| Transversal \(\Rightarrow\) conflict cover | `ESTABLISHED` (stronger hitting set) |
| Using \(\tau\) in place of \(\kappa\) in the δ-bound | valid but typically weaker / not the intended lever |
| The \(d\ge\alpha(I\setminus X)\) argument needs interior edges hit | `REFUTED` — interior independence of \(J\) already handles those |

So the conflict-cover quantity is the right (and strictly lighter) hitting parameter for bounding joint deficit.

### 2.4 What is *not* claimed

These inequalities constrain every conflict cover’s size from below. They do **not** construct a small cover, nor prove one exists of size equal to the lower bound. Realizability / AP-geometry of near-optimal covers is out of scope.

---

## 3) Essential-interior as the \(r=1\), \(s\le 3\) case

**Phase VI lemma.** No essential 00-interior vertex when \(s\le 3\).

**Recovery from §1.** Essentiality ⇒ \(\alpha(I\setminus\{x\})=a-1\), so the deletion drop equals 1. With \(r=1\),
\[
1=a-\alpha(I\setminus\{x\})\le\Bigl\lfloor\frac{s+5}{9}\Bigr\rfloor.
\]
For \(s\in\{0,1,2,3\}\): \(\lfloor(s+5)/9\rfloor=0\), contradiction. For \(s=4\): \(\lfloor 9/9\rfloor=1\), no contradiction.

Same arithmetic as the Phase VI identity \(s'=s-4\): drop 1 forces \(s'\ge 0\Rightarrow s\ge 4\).

| Status | `ESTABLISHED` (special case of §1 + essentiality) |
|---|---|

If an essential vertex is *also* a singleton conflict cover, then §2 forces \(\delta\le 0\) whenever \(s\le 3\) — i.e. no joint deficit either. That is a stronger structural coincidence, not needed for Phase VI.

---

## 4) κ lower-bound table

For \(s\in\{1,2,3,4\}\) and \(\delta\in\{1,2,3,4,5\}\),
\[
\kappa\ge\Bigl\lceil\frac{9\delta-s}{5}\Bigr\rceil.
\]

| \(s\backslash\delta\) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | 2 | 4 | 6 | 7 | 9 |
| 2 | 2 | 4 | 5 | 7 | 9 |
| 3 | 2 | 3 | 5 | 7 | 9 |
| 4 | 1 | 3 | 5 | 7 | 9 |

| Status | `ESTABLISHED` (Diophantine; independent of AP geometry) |
|---|---|

**Reading.** On leftover-slack nonblockers (\(s\le 4\)), even deficit \(\delta=1\) already forces every boundary conflict cover to have size at least 2 when \(s\le 3\), and at least 1 when \(s=4\). Larger joint deficits demand substantially larger covers (e.g. \(\delta=5\) needs \(\kappa\ge 9\)).

---

## 5) Scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | \(9\alpha(I\setminus X)\ge 5(m-r)\) from minimality | `ESTABLISHED` |
| 2 | ⇒ \(a-\alpha(I\setminus X)\le\lfloor(s+5r)/9\rfloor\) | `ESTABLISHED` |
| 3 | Boundary conflict cover ⇒ \(d\ge\alpha(I\setminus X)\) | `ESTABLISHED` |
| 4 | Same without covering \(\{u,v,w\}\) edges | `REFUTED` |
| 5 | \(\delta\le\lfloor(s+5\kappa)/9\rfloor\) | `ESTABLISHED` |
| 6 | \(\kappa\ge\lceil(9\delta-s)/5\rceil\) (equiv.) | `ESTABLISHED` |
| 7 | Conflict cover = full transversal | `REFUTED` (properly weaker) |
| 8 | Essential-interior / \(s\le 3\) is \(r=1\) of §1 | `ESTABLISHED` |
| 9 | κ table for \(s\in\{1..4\}\), \(\delta\in\{1..5\}\) | `ESTABLISHED` |
| 10 | Existence of a cover attaining the lower bound | not claimed / out of scope |

No refutation of the stated Phase VII inequalities. The only `REFUTED` items are incorrect strengthenings or omissions (skipping \(\{u,v\}\)-edges; equating cover with transversal).

---

## 6) Plain-English summary

Deleting \(r\) interior vertices can shrink the biggest AP-free subset by at most about \((s+5r)/9\), because the leftover set still has to clear the \(5/9\) bar and the original set only had \(s\) chips of slack. That is a bookkeeping identity once minimality is granted.

To keep both boundary vertices \(u\) and \(v\), you must avoid every AP that touches them. A **boundary conflict cover** is a set of interior points that stabs exactly those dangerous APs (including the single possible triple through both \(u\) and \(v\)). After deleting such a cover of size \(\kappa\), whatever AP-free set remains in the interior can be kept together with both boundary vertices — so the joint-boundary count \(d\) is at least that leftover independence number. The deletion ledger then caps the joint deficit \(\delta=a-d\) by \(\lfloor(s+5\kappa)/9\rfloor\), which rearranges into a hard lower bound on cover size.

This is *not* the same as hitting every AP in the block: interior-only APs are irrelevant for the “take both boundary vertices” obstruction, so the cover can be smaller than a full transversal. Forgetting the triples that contain both \(u\) and \(v\) breaks the argument.

The earlier “no mandatory interior vertex at slack \(\le 3\)” fact is exactly this deletion bound with \(r=1\): slack \(\le 3\) leaves zero room for the independence number to drop at all, so nothing can be mandatory. The table then lists, for each small slack and each possible joint deficit, how large a boundary conflict cover is forced to be.
