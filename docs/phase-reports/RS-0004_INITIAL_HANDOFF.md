# Phase XXVIII — RS-0004 EXT14 initial handoff

- Base: `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`, reviewed Phase XXVII integration.
- Seat: `gpt-6.2-sol-medium`, existing local Cursor chat
  `ba764cce-8515-47e2-a2ee-a78b09fc6f26` on Windows `DESKTOP-G77E434`.
- Date: 2026-12-04 CST. Branch: `research/RS-0004-ext14-mixed-obstructions`.
- Report: `E:/erdos-757-rs-0004/docs/phase-reports/RS-0004_INITIAL_HANDOFF.md`.
- [Assignment and claim](https://github.com/RocketSloth/erdos-757-research/issues/10#issuecomment-7418458454).
- Disposition: owner-authorized review submission, independent scientific audit pending.
  Initial two batches only; this is not a Phase XXVIII completion report.

## What changed

EXT14 can support internal obstructions even in exact integer (4,5) hosts.
Some attachments spanning EXT14 plus CORE8 or a second EXT14 also survive.
In the tested component family, an EXT14 can touch at most two individually
obstructed centers, and an exact host attains two with both internal.
This is a local capacity result with a specified component domain. It does
not establish simultaneous recovery or the historical mixed GOL1 bound.

## Definitions and labeled finite domain

The template CORE8 has triples `012,234,145,356,067`; EXT14 adds `789`,
`{8,10,11}`, `{9,12,13}`. The one-edge component is `012`; the rank-one
claw is `036,012,345,678`. Take EXT14 alone or its disjoint union with
one of those three other template types or a second EXT14. Shift the
second template by 14. A free pair has distinct endpoints and lies in
no residual edge. Add one fresh center, with one triple over each of
three vertex-disjoint free pairs. A center is *individually obstructed*
if no minimum vertex cover of the residual hits all three pairs.

**RS-0004-E1 — FINITE.** Exhaustive labeled counts, with no quotient
by symmetries. Each line below gives: number of residual free pairs,
disjoint triples of pairs, obstructions, centered \(F_7\) exclusions,
full-host \(F_7\) exclusions, survivors of full-host \(F_7\) and
hereditary filters, and integer-realizable survivors after follow-up:

- EXT14: `67 / 18083 / 67 / 10 / 14 / 48 / 48`.
- EXT14 + one edge: `109 / 95729 / 79 / 22 / 26 / 48 / 48`.
- EXT14 + CORE8: `192 / 643734 / 86 / 16 / 24 / 52 / 52`.
- EXT14 + EXT14: `330 / 3762400 / 162 / 44 / 52 / 100 / 100`.
- EXT14 + claw: `217 / 956045 / 147 / 58 / 62 / 80 / 72`.

All rows pass the single-center degree-capacity filter: these templates
have degree at most two and each endpoint gains at most one edge. The
hereditary test is \(m(S)\le |S|-2\) for every \(|S|\ge2\), independently
of \(F_7\). The joint filter counts and exact witnesses are retained in
JSONL, so marginal and successive exclusions are not conflated.

The component minimum covers have size/count `5/73` (EXT14), `3/13`
(CORE8), `1/3` (one-edge), `3/19` (claw). Scanning subsets by increasing
size gives all the minimum covers; the cover family on a disjoint union
is their Cartesian product. The search loops through every increasing
index triple of free pairs, rejecting endpoint overlaps. It intersects
the three bitsets of minimum covers meeting those pairs. Alternative
support-first enumeration and endpoint routing reproduce every direct
and one-edge interface row; endpoint routing also confirms each
obstruction in the larger cases. Routing enumerates the eight choices
of one endpoint from each pair and independently checks that each
component has a minimum cover containing all its routed endpoints.

The full-host \(F_7\) test checks every possible center of a three-edge
star, then both complementary transversals through its three endpoint
pairs. A second implementation scans five-edge subsets for the degree
signature \((3,2,2,2,2,2,2)\). In a linear host this signature forces
the star with disjoint pairs, and forces the other two edges to be
complementary transversals: they avoid the degree-three vertex, can
take at most one point per star pair by linearity, and together use
each endpoint once. A hereditary violation is equivalent to a
nonempty edge subfamily with union of size less than its edge count
plus two; take the edges contained in a violating vertex set for one
direction, and their union for the converse. The direct and one-edge
rows cross-check this test over all vertex subsets.

## Exact arithmetic and failed shortcuts

**RS-0004-E2 — FINITE.** For each remaining obstruction the first
replay permits 128 full-host orientations. The integrated
`scripts/audit_rs0002_core8.py` solver is reused at its pinned bytes.
An orientation chooses one distinct midpoint per edge, imposes
integer-coefficient AP equations, and solves their rational kernel.
An actual weak Sidon set has distinct AP midpoints. The restriction
to each component must itself be viable, so orientations already
forcing a collision, duplicate distinct-pair sum, or extra AP on
the residual can be omitted. On a viable kernel, these prohibited
relations are finitely many nonzero linear forms. With a scaled
integer basis, a sufficiently large integer base and successive
powers separate all forms: the highest nonzero term dominates the
sum of smaller terms. Every positive certificate is then checked
for distinct coordinates, weak Sidon, the exact APs and every
four-point subset (plus a separate direct AP enumeration).

Weak Sidon is necessary in the (4,5) class: equal sums of two
different unordered pairs must use four distinct points and on
those four points force two repeated distances, leaving at most
four distances. Thus the arithmetic exclusion is valid for this
class, not just for a stronger optional filter.

The only budget-undecided rows (eight) are internal to the *claw*;
they use no EXT14 vertex. Restrict each host to the claw and its
center before solving. Exact search of all injective orientations
extending viable claw orientations gives 282 extensions per row,
with 30 forced collisions and 252 forced equal pair sums per row;
`3**7` is an upper bound on the unfiltered orientations, so no budget
cutoff occurred. This excludes every one of the eight rows even over
the reals. The original capped output is preserved. Passing full-host
\(F_7\) and hereditary tests does **not** imply arithmetic realizability.

Of the post-filter rows that touch **both** components, 0 survive
with the edge, 4 with CORE8, 4 with another EXT14, and 0 with the
claw; all eight cross survivors are realized. They are the same
four labeled triples
\[
\{p,\ (7,21),\ q\},\qquad
p\in\{(0,4),(4,6)\},\quad q\in\{(14,18),(18,20)\}.
\]
The four cross rows are not all obstructions involving EXT14:
the 48 internal rows refute that shortcut. A standalone local
certificate does not show extension into any prescribed global
host, with or without prescribed coordinates.

## Scoped counting proof and sharp local certificate

**RS-0004-E3 — CONDITIONAL, computer-assisted; pending independent audit.**
Let \(H\) be a linear, subcubic, \(F_7\)-free 3-uniform host satisfying
the hereditary bound, and \(T\) selected degree-three centers such
that each edge meets \(T\) at most once. Count individually obstructed
centers whose six endpoints lie in components of \(H-T\) isomorphic
to any of the four templates above. Then each EXT14 component
touches at most two counted centers.

First, each of the four templates supports every individual vertex
in a minimum cover, and every two disjoint internal free pairs are
jointly hit by some minimum cover. `check_rs0004_capacity.py` checks
this finite interface property on the complete cover lists. If
the three attachment pairs touch at least three components, form
the bipartite graph from pairs to their incident components.
Every single demand has a neighbor and the three demands together
have at least three neighbors. If each two-demand subset has two
or more neighbors, Hall's marriage theorem gives a distinct
component per demand; use one supported endpoint in each. Otherwise
two pairs are internal to one component. It can cover those two
free pairs by the interface property, and the third pair has an
endpoint in a different component, which can independently be hit.
Either case gives a minimum cover of the whole residual by taking
arbitrary minima in all other components. Thus no counted obstruction
touches three or more components. This does not apply to a family
containing unsupported endpoints, including residual isolates.

For a counted center touching EXT14 we can now restrict to the
one or two touched components and the center. All hypotheses needed
for the finite containment test are hereditary, and adding minimum
covers on untouched components cannot change individual recovery.
Project the admissible obstruction rows (ignoring the arithmetic
filter) onto the labeled EXT14; take both projections in the
two-EXT case. This gives 34 distinct nonempty vertex supports and
ten inclusion-minimal supports. Every counted center consumes
one incidence at every vertex of its projected support. Available
incidences are \(c_v=3-d_R(v)\), equal to 1 at vertices 0–9 and 2 at
10–13. Replacing a support by a contained one only relaxes the
capacity constraints. For a remaining capacity vector \(d\), the
recurrence
\[
B(d)=\max\bigl(\{0\}\cup\{1+B(d-\mathbf1_S):S\text{ minimal},\
                                  \mathbf1_S\le d\}\bigr)
\]
exhausts all multisets in the relaxation: any nonempty feasible
multiset has a first support, and every step strictly decreases
total capacity. The exact result is \(B(c)=2\). No fixed port labels
or presumed compatibility were used. This is only an upper bound
for combined hosts until a matching example is supplied.

**RS-0004-E4 — FINITE sharpness example.** Testing all 1,128 unordered
pairs of the 48 direct rows gives 84 with linearity/degree capacity,
all 84 \(F_7\)-free, and 80 hereditary. The search asks for existence
only, not a census of two-center arithmetic realizations. It finds
two internal individually obstructed centers with triples of pairs
`((0,4),(7,10),(8,12))` and `((6,9),(10,12),(11,13))`. On the
vertices `0..15` (centers `14,15`), coordinates are

```text
-7495892, -8696785, -6294999, -8842116, -3747882, -13645688,
-4038544, -581196, 367280, -1529672, 581452, 153108, 183704,
-672984, 128, 979200
```

The exact AP set and every four-point condition are checked.
The host meets the domain for E3; it rules out replacing the local
cap of two by one. It says nothing about recovering either center
with a *nonminimum* residual cover.

## Reproducibility and next batch

Run from the root of this worktree, Python 3.13.14 AMD64 tested,
standard library only, no seeds, assertions enabled, no installs.
Inspect the four scripts and the pinned kernel dependency first.

```powershell
python -I -B scripts/record_rs0004_replay.py --check audits/phase28-rs0004
python -I -B scripts/check_rs0004_capacity.py audits/phase28-rs0004
python -I -B scripts/check_rs0004_followup.py audits/phase28-rs0004
```

The replay executes `python -I -B scripts/verify_rs0004_ext14.py ext ext-edge`
and `python -I -B scripts/verify_rs0004_ext14.py ext-core ext-ext ext-claw`.
Use `--record` with a separate output directory to regenerate. All
recorded commands exited zero with empty stderr. The standalone
reproduction bundle is the four new scripts, pinned
`scripts/audit_rs0002_core8.py`, and `audits/phase28-rs0004/`
(four full stdout JSONL records plus manifests with exact commands
and raw/LF SHA-256 for all five scripts and all four outputs).
The PR's required exact-regression job compares actual outputs
to recorded LF contents. This is computational verification
and author-side alternative enumeration, not independent review.

**Next bounded step:** extend the interface test to the exact
rank-two through rank-four saturated-tree templates and separately
to an isolated endpoint. For each additional type, verify vertex
support and the two-free-pair test first; if either fails, enumerate
the resulting specific three-component Hall exceptions without
assuming E3 extends. Then enumerate EXT14–new-type obstructions and
recompute the projected capacity. Give subsequent mixed-cover research
the actual forced-endpoint families, not just pairwise counts.

The numerical ledger is unchanged: \(9/17\) reproduced in Phase XXVII,
\(9001/17000\) reported but not independently reproduced here,
\(252/475\) under the pinned pure-CORE8 hypotheses only, and \(5/9\)
still the target. Preserve the explicit \(F_7\)-free scope of TOL2's
total-count corollary; no claim here extends it to mixed forests.
