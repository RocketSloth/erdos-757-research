# Joint integer realizations for the submitted IC/IE two-center candidates

All 32 previously untested mixed candidates have joint integer realizations.
Leaving both centers outside the cover costs one extra residual-cover vertex
in each host, rather than two. Their exact recoveries are one.
This resolves arithmetic for this finite list; it does not settle global recovery.

## Scope and provenance

This is the existing local Codex coordinator's bounded exact computation and
adversarial validation of public RS0004 candidates, under standing Phase XXVIII
authorization. It is not a resumed/verified Sol Medium worker, a new desktop
dispatch, independent human review, formal certification, or approval/merge.
The separate worker-status access hold remains in force. No model substitution
or additional paid capacity is asserted.

Frozen submitted source: `817c171f997f62960ea675a69a0991f313bfbebe`, PR15.
Earlier PR18 independently audits its E12-E17 combinatorial list. Here only
the 16 IC and 16 IE rows satisfying linearity, degree capacity, F7-freeness
and heredity in `audits/phase28-rs0004/ext14-pairs.jsonl` are considered.
I is an EXT14-internal obstruction; C crosses from that EXT14 into CORE8;
E crosses from that EXT14 into a second EXT14. The roles are ordered as in
the frozen table. This does not test the 80 II survivors, and the earlier
16 arithmetic-undecided internal rows remain undecided.

The labeled CORE8 edges are 012,234,145,356,067. EXT14 adds
789,{8,10,11},{9,12,13}. IC has residual components EXT14+CORE8;
IE has EXT14+EXT14. The second component is shifted by14. Append centers
c0=n(R), c1=n(R)+1 and the six edges {a,b,ci} from the row's respective
three pairs. Full input pairs, 32 integer-coordinate certificates and the
midpoint of every edge are retained in `arithmetic.jsonl`. No rounding,
numerical LP or probabilistic search is involved.

## Exact results

| Role | Labeled rows | n(H) | m(H) | tau(R) | tau(H) | k=tau(R)+2-tau(H) | Forced extras for kept masks 0,1,2,3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| IC |16|24|19|8|9|1|0,1,1,1|
| IE |16|30|22|10|11|1|0,1,1,1|

The weighted expression 88n+53m-300tau equals419 for IC and506 for IE;
these are finite evaluations, not new universal numerical bounds. Each center
alone remains obstructed at a minimum residual cover. When both are left out
of the cover, one extra residual-cover vertex suffices jointly. The two
individual obstructions cannot be charged as two necessary extra cover vertices.

The pinned rational-kernel routine found every witness within a budget of512
full-host midpoint orientations per row:300 orientations tested in total,
32 integer results, zero impossible and zero undecided. The failed orientation
counts and categories are preserved per row. A budget exhaustion would be
undecided, not impossibility. The log is deterministic, and no failed trial or
old unresolved arithmetic row was removed.

## Separate exact validation

`scripts/independent_rs0004_mixed_arithmetic.py` imports no submitted mathematical
algorithms and does not use the rational-kernel routine. For all32 certificates
it checks integer/distinct coordinates, all distinct-index pair sums, every
3-subset's AP and exact middle, equality to the entire intended edge/midpoint
list, unique middles, and at least five distinct positive differences on each
4-subset. The latter exhausts608,496 four-point subsets. It also checks
linearity, degree<=3, the two centers' independent incidence, full-host F7
absence by all five-edge subsets, and hereditary e(S)<=|S|-2 by matching after
every vertex-pair deletion. In a linear3-graph the five-edge degree sequence
(3,2,2,2,2,2,2) is exactly the centered F7 signature.

It enumerates all covers of each residual component, including larger covers,
then computes minimum cover size containing every forced vertex set by a
superset-minimum transform. For each kept-center subset it exhausts all endpoint
routes (64 when both are kept), obtaining the table above. Independently, a
memoized branch-on-uncovered-edge hitting-set solver computes tau(H) directly.
The two computations agree for all32 hosts.

For completeness, every cover of H can be represented by which of the two
centers it contains and, for each star edge of an absent center, a chosen
covered endpoint. If K denotes the centers *kept out of the cover*, let c(K)
be the minimum extra residual cover cost after routing their stars. Then
tau(H)=tau(R)+min_K(2-|K|+c(K)). This finite decomposition includes covers
larger than a minimum residual cover. It gives tau(R)+1 here. The code's
`forced_extra_by_kept_mask` uses precisely that kept-out convention.

The Hall check is exact: e(S)<=|S|-2 for every nontrivial vertex set is
equivalent to every edge-subfamily having union size at least its size+2.
By Hall, this is equivalent to matching every edge node into distinct vertices
after deleting any two vertices. Empty/edgeless sets cause no exception.

## Reproduction and evidence

Python3.12.16 standard library, assertions enabled, no installation. From a
source export containing this branch:

```sh
python3 -I -B scripts/replay_rs0004_mixed_arithmetic.py
python3 -I -B scripts/independent_rs0004_mixed_arithmetic.py
```

The first command verifies source/input pins before executing the inspected
kernel and compares the full replay stdout with `arithmetic.jsonl`. The second
validates the actual coordinates and computes the recovery table. CI pins both
new scripts and compares the second output with all of `independent.jsonl`.
All recorded local commands exited0 with empty stderr. `manifest.json` and
`independent-manifest.json` retain exact argv, Python version, source/input
hashes, exit codes and raw/LF output hashes; stored text is canonical LF.

| Artifact | SHA256 of LF bytes |
| --- | --- |
| Replay source |247738776c0f5ca00233cdba4cda2fb663ecbf647141fc7264563e3e6da8348d|
| Replay stdout |087a4d5315fcfb3ee1b3ecbfaf5d1240dc91f7ea1141537dd7a62385eb1c44d3|
| Separate checker |22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8|
| Separate stdout |f95a6c6648e6db3a422ae8c7562292bdf62c240bc8b873aa2e965585ddfcf38d|

## Remaining work

Next bounded computation: test the 80 II combinatorial survivors at the same
frozen pin, explicitly separating those pairs from the older16 undecided
individual/internal rows and preserving any budget exhaustion. Then seek a
joint packing/cover-cost statement with full endpoint hypotheses. This finite
two-center table proves neither that all mixed hosts have recovery one nor a
general GOL1/weighted closure. Main and universal claim status remain unchanged.
