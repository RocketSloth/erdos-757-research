# Independent audit of CORE8 interfaces and scoped mixed counts

The saved CORE8/tree classifications and EXT14 pair tables agree with a
separate implementation. All eight tree interfaces have zero crossing
obstructions; the 1,572 pair candidates reproduce their exact filter counts.
The stated mixed individual-obstruction count and cross-incidence refinement
follow under their explicit hypotheses. They do not provide common covers for
several centers or solve global recovery. This is independent AI computational
and proof audit, not human review or formal certification.

## Pin, inspected code and reproduction

Source: PR15 `817c171f997f62960ea675a69a0991f313bfbebe`, accepted integration
base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`. This report covers E12–E17.
Earlier E1–E7 and E8–E11 audits are preserved separately in PR16 and PR17.
PR17's previously pending broad regression is now successful; all four jobs
pass at its exact head06ab9e5.

The coordinator read all six new scripts in full before execution:
`check_rs0004_core_tree_rank2.py`, its rank-two replay,
`replay_rs0004_core_tree_rank3.py`, `replay_rs0004_core_tree_rank4.py`,
`check_rs0004_mixed_charge.py` and `replay_rs0004_ext14_pairs.py`.
Their inherited local dependencies were previously inspected and their LF pins
rechecked. Check mode executes pinned local sources and preserves original
logs. No installs, network, seeds or floating point are involved.

Python3.12.16 AMD64, standard library, assertions enabled:

```text
python -I -B scripts/replay_rs0004_core_tree_rank2.py
python -I -B scripts/replay_rs0004_core_tree_rank3.py
python -I -B scripts/replay_rs0004_core_tree_rank4.py
python -I -B scripts/check_rs0004_mixed_charge.py audits/phase28-rs0004 audits/recovery-2026-12-04/rs0002-full.stdout.txt
python -I -B scripts/replay_rs0004_ext14_pairs.py
```

All five command groups exited0 with empty stderr. The three CORE8 replays
and the pair replay compare complete child stdout LF bytes and hashes with
the committed records; the mixed-charge output also matches exactly.

Exact commands, source/input pins, version, durations, exits and raw/LF hashes
are retained in `audits/phase28-rs0004-mixed-independent/replay-manifest.json`
and companion stdout/stderr records. Original author manifests and logs remain
unchanged. Windows raw logs can contain CRLF; normalized LF hashes describe
the canonical committed contents.

## Independent finite check

```text
python -I -B scripts/independent_rs0004_mixed.py audits/phase28-rs0004
```

This new implementation imports no submission algorithm. It reconstructs the
fixed CORE8 and all eight rank0–4 tree representatives, exhausts each tree's
one-point-per-block minimum-cover family, and compares the exact labeled
cover and free-pair families. The rank3/rank4 representative coverage also
agrees with the already audited incidence-tree classification: block-degree
excess two gives the rank3 star/path, and excess three gives the three rank4
block-branch/connector-star/connector-path cases. This is that finite incidence
model, not all residual hypergraphs of the same size.

The verifier constructs bitsets indexed by the full Cartesian product of the
two minimum-cover families. For each disjoint first pair of demands it
intersects their global cover sets, then forms third pairs on vertices absent
from every surviving cover. This independently enumerates the **complete**
obstruction set in all eight domains, including internal rows. It uses neither
the source's local routing routine nor its six-support reference enumerator.
A two-singleton-edge positive control returns all six crossing obstructions.

An independent graph-matching count computes all disjoint triple totals and
their left/cross/right partition: fixing one edge leaves
`C(m',2)-sum_v C(d'_v,2)` choices of two disjoint edges, and every three-matching
is counted three times. It confirms55,566,216 crossing triples across all eight
domains, with zero cross obstructions. Every exact saved obstruction set agrees.
All15 CORE8-internal patterns are independently ruled out by enumerating vertex
subsets on CORE8 plus its center. Unclassified tree-internal arithmetic is not
promoted to realizability or nonrealizability.

For all1,572 pair candidates the new verifier reconstructs component labels,
offsets and both centers, and checks every supplied candidate exactly once.
It independently calculates degree, pairwise edge intersections and F7 by
five-edge degree signatures. Its hereditary dynamic program retains only the
maximum edge count for each identical vertex union; lower counts are dominated.
This differs from the source's all-(union,count) states and Hall matcher.
Decisions and every supplied failure certificate agree. The exact survivor
counts are80 for two internal patterns,16 for internal/CORE8-cross,16 for
internal/EXT14-cross, and zero for every two-crossing case. No arithmetic is
tested on the32 mixed survivors.

Independent run: exit0, empty stderr. LF source SHA256
`814b9e0ba9d7b28882f5d480c6037871d1650e549049a27bb053c3ba3b205daf`;
LF stdout SHA256
`c4635f3b4340f0c9e3a435df1efadd0a26f69a5362e4ccbc84b12877c764b8c1`.
Full records are in `independent-manifest.json`.

## Review of E15's conditional proof

Keep precisely the source's finite, linear, subcubic, F7-free 3-uniform host;
hereditary `m(S)<=|S|-2` for every set of size at least two; selected degree-three
centers with at most one per edge; and nonisolated endpoint components limited
to CORE8, EXT14 and the eight rank0–4 saturated trees. Other components may
exist, but cannot supply endpoints of counted centers.

The previously checked vertex-support/two-free-pair Hall argument reduces a
counted obstruction to one or two components. Minimum covers on untouched
components extend independently, so restriction is legitimate. The categories
below exhaust the counted centers and do not count a center twice:

- Tree-only centers contribute at most r, the eligible connector-rank total.
  Apply corrected F7-free TOL2 to the subhost consisting of those trees and
  those centers. Their degree-three stars remain intact, and all required
  hereditary/F7/linearity hypotheses pass to the restriction.
- There are no admissible CORE8-internal centers and no CORE8/tree crossings.
  Let x count CORE8/CORE8 centers. The existing four-row tables force local
  vertex4 in each CORE8. A CORE8/EXT14 center, counted by y, uses that same
  CORE8 hub. Its residual degree is two, so each CORE8 supplies at most one
  selected-center incidence. Therefore `2x+y<=a`, where a is the CORE8 count.
- Let w count EXT14-internal centers and z the EXT14/EXT14 centers. There are
  no admissible EXT14/tree crossings. The audited cap2 yields
  `w+y+2z<=2e`, where e is the EXT14 count. All combinatorially admissible
  supports are retained, including any unresolved arithmetic cases.

Consequently, for the qualified individual-obstruction count b,

```text
b <= r+x+w+y+z
x <= floor((a-y)/2)
w+y+z <= 2e-z
b <= r+floor((a-y)/2)+2e-z <= r+floor(a/2)+2e.
```

The floor is legitimate because x,a,y are integers and `a-y>=0`. This supplies
the source's scoped conditional count. It does not identify b with joint
recovery k, bound losses from several individually recoverable centers, or
discharge unrestricted GOL1. Tightness of the combined bound is not asserted.

## Review of E17 and limits

Every admissible cross pattern at a fixed labeled EXT14 uses its local
vertices4 and7. The complete labeled tables apply after fixing one isomorphism
per component, so these hubs are shared across all occurrences. Each has
residual degree two, and two different selected centers require two different
incident edges because an edge cannot contain two selected centers. Subcubicity
therefore permits at most one cross center at that EXT14. This proves
`y+2z<=e` under E15's same hypotheses. EXT14/EXT14 crossings form a matching
disjoint from EXT14 components used by CORE8/EXT14 crossings.

An internal companion is still combinatorially possible: all16 candidates per
mixed neighbor type pass the filters. This does not give their integer
realizations. The earlier two-internal integer witness remains intact, and
the isolated-endpoint example still forbids a global cap1 or dropping scope.
The previous16 unresolved rank-two internal arithmetic rows remain undecided.
No universal numerical ledger, human review or formal proof status changes.

## Continuation and access boundary

Next bounded research is exact arithmetic realizability of the16 IC and16 IE
survivors, preserving all failures, orientation budgets and exact certificates.
Later PR13 forced-cover/spoke/short-loss source still needs separate audit.
These are ongoing Phase XXVIII tasks, not completed assignments.

Existing worker-status inspection was attempted to resolve the capacity hold.
Browser automatic review rejected the redirect to Cursor's authentication
origin because authority to observe session material was not granted. It was
not retried through another surface. Repository audits proceeded independently;
additional desktop dispatch remains held pending verified capacity. No new
worker, model substitution, spending, approval, merge or protection change
occurred. Read-only worker inspection requires the specific access approval;
that restriction does not block further repository audits.
