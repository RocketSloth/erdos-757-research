# RS-0004 — EXT14 plus the rank-two saturated tree

Base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`, same authorized Medium
desktop session and [issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10).
Follow-on to the [initial](RS-0004_INITIAL_HANDOFF.md) and
[extended-interface](RS-0004_EXTENDED_INTERFACES_HANDOFF.md) handoffs.
Independent review pending. This is not a phase-complete report.

## Result

No individually obstructed attachment that crosses between EXT14
and the unique rank-two saturated tree survives the combinatorial
filters. This adds rank two to the nonisolated endpoint family of
the EXT14 cap of two; it does not yet add rank three or four. Whether
an internal rank-two obstruction has an arithmetic realization is
irrelevant to the bound on centers *touching EXT14*.

## RS-0004-E7 — labeled finite census and scoped corollary

Take EXT14 followed by the rank-two expansion of block triples
`012,034` (on five blocks). Expand using the pinned RS-0001 rules:
five disjoint original edges, connecting triples through a distinct
point of each incident block, and offset 14 to make disjoint from EXT14.
The rank-two component has 115 minimum covers of size five; EXT14 has
73 of size five. On the 29-vertex residual, 361 free pairs give
5,010,463 disjoint triples of free pairs. Exactly 239 are individually
obstructed. Out of those 239, 118 contain \(F_7\) centered at the added
center, and 122 contain \(F_7\) somewhere in the full host. After
separately filtering degree capacity, full-host \(F_7\) and the
hereditary edge bound, 112 rows remain. Every remaining row lies
wholly on one component: 48 internal to EXT14, 64 to the rank-two tree.

The original enumeration and completeness arguments apply unchanged
to this explicitly added template. Every obstruction is also checked
by enumerating routed endpoint choices. Exact arithmetic search is
bounded to 128 full-host orientations per survivor. It verifies all
48 EXT14-only rows and 48 of the rank-two-only rows with exact integer
certificates. The other 16 rank-two-only rows are budget-undecided,
not proofs of nonrealizability. There is no cross row needing an
arithmetic test.

For the scoped corollary, keep exactly the E3 host and selected-center
hypotheses, and add this rank-two tree to the permissible endpoint
components. The E5 Hall check first reduces any individually obstructed
center to at most two touched components. For any counted center
touching EXT14 and rank two, its induced single-center problem occurs
in the complete new two-component table. There is no
combinatorially admissible cross row, so no additional endpoint
support has to be added to the E3 model. The replay verifies that
the pooled incidence packing still equals two, even when **all**
combinatorially admissible rows are included. The previous two-center
integer witness still attains two. Isolated endpoints remain excluded
and the rank-three and rank-four spanning cases remain open.

## Reproducibility and next bounded task

```powershell
python -I -B scripts/check_rs0004_rank2.py audits/phase28-rs0004
```

Python 3.13.14 AMD64, exit zero, empty stderr; pinned integrated source and exact local logs
only, no installs, seeds, or floating point. Full stdout, including
exact row-level outcomes and any positive certificate coordinates,
is `audits/phase28-rs0004/rank2.jsonl`; command, source/input/output
raw and LF hashes and exit code are in
`audits/phase28-rs0004/rank2-manifest.json`.

Next: run the two rank-three labeled interface censuses. For the
packing question it suffices to classify **cross** rows through
capacity, \(F_7\) and the hereditary bound; treat internal
arithmetic exhaustion as a separate task. Include every unrefuted
support in the packing even if arithmetic remains undecided. To avoid
allocating the full product of the minimum-cover families for every
pair, precompute each component's vertex-to-cover masks and intersect
only the local masks required by each of the eight endpoint routings.
Use rank two as the exact cross-check for the optimized computation.
Then
repeat for the three rank-four representatives. No arithmetic or
graph-theoretic result here changes the universal numerical ledger.
