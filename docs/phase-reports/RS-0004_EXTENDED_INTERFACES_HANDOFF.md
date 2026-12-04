# RS-0004 follow-on — saturated-tree interfaces and isolated endpoints

Base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`, following the
[initial handoff](RS-0004_INITIAL_HANDOFF.md). Same authorized
Medium desktop seat and [issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10).
Independent review pending. This is a bounded batch, not a phase-complete report.

## What changed

All eight pinned rank-0 through rank-4 saturated trees pass the
one-vertex and two-free-pair tests. Thus the initial Hall argument
also rules out three-or-more-component obstructions in that expanded
*nonisolated* endpoint family, even though the two-component EXT14
attachment census for higher-rank trees is still open. In contrast,
allowing isolated endpoints can raise the number touching one EXT14
from two to eighteen, even in a connected exact integer (4,5) host.
This only concerns individual recovery with a **minimum** residual cover.

## RS-0004-E5 — finite interface checks and conditional Hall corollary

The pinned RS-0001 rank-0–4 incidence-tree census supplies representatives
with multiplicities `1,1,1,2,3`. Its exact input is the integrated
`scripts/verify_rs0001_incidence_trees.py` (LF SHA-256
`e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0`).
For rank \(r\), the expansion has \(2r+1\) disjoint original triples
and \(r\) connecting triples. Any cover needs at least one vertex per
original triple. Enumerating all \(3^{2r+1}\) choices and keeping those
hitting every connector gives all minimum covers because some do pass.
The verifier then checks every vertex occurs and exhausts all unordered
disjoint pairs of free pairs. In output order by rank and representative:

- Minimum covers: `3,19,115,675,691,4035,4115,4147`.
- Two-free-pair tests: `0,168,2622,13194,13194,41604,41604,41604`.
- Failures: zero for every representative.

For any independent selected degree-three center in a linear 3-graph
with all star endpoints in components from these eight trees, CORE8
or EXT14, the E3 Hall argument now applies with the full expanded
list: three demands with at least three neighboring components either
have a distinct representative component each, or two are internal
to one component and can both be met there. In the latter case the
third can be met outside that component. Unused components contribute
arbitrary minimum covers. Hence an individual obstruction has at most
two touched components in that scope. This does **not** extend the
two-center cap to EXT14–rank-2/3/4 attachments without classifying
those two-component rows.

## RS-0004-E6 — sharp isolated-endpoint failure of the local cap

The upper bound 18 for the number of degree-three centers touching
a single EXT14 in a subcubic host is simply
\(\sum_{v\in{\rm EXT14}}(3-d_R(v))=18\): each counted center spends at
least one such incidence and each edge meets the selected center set
at most once. This upper bound does not require the centers to be
obstructed.

For sharpness when isolated endpoints are allowed, take the
verified integer realization of EXT14 from the first direct row,
restrict to its first fourteen coordinates and translate to have
minimum zero. For each of the 18 available incidences at an old vertex
\(v\), add a leaf progression through \(v\), using one of its two new
points as a selected center \(c\); then add two further leaf progressions
through \(c\). Each uses two fresh points. Given old nonnegative
coordinates at most \(M\), the leaf coordinates \(t=10(M+1)\) and
\(2t-x\) through old point \(x\) add exactly the intended AP and preserve
weak Sidon: in any AP or pair-sum equation the coefficients of \(t\)
must balance (the offset error is at most \(4M<t\)). Pair-sum equality
then uses the same subset of new points and cancels; in a new AP the
coefficients must be \(0,1,2\), forcing the old endpoint to be \(x\).
The AP graph is linear; in any four points two equal distances on
disjoint pairs would violate weak Sidon, and equal distances on
intersecting pairs correspond to an AP. Two APs on four points would
share two vertices, so at most one pair of the six distance instances
is equal. This proves the (4,5) property.

The constructed host is connected, linear, subcubic and \(F_7\)-free,
with distinct AP midpoints (so it satisfies the hereditary edge bound
by excluding extrema). Deleting the 18 selected centers leaves EXT14
and 90 isolated vertices; each center has two pairs made up solely of
isolates. No minimum residual cover contains any isolate because one
could delete it and still cover every edge. Thus each center is
individually obstructed, proving sharpness in this unrestricted
endpoint scope and refuting transfer of the cap 2 to it.
The verifier checks all coordinate triples and distinct pair sums,
linearity, degree, selected-center independence, full-host \(F_7\),
and exact residual edges. The 122 integer coordinates and all 62
APs are retained in the output.

## Reproducibility and next bounded task

```powershell
python -I -B scripts/check_rs0004_extended_interfaces.py audits/phase28-rs0004
```

Python 3.13.14 AMD64, standard library only, no seeds or installs.
Exit `0`, empty stderr. Exact source/input/output hashes (raw and LF)
and argv: `audits/phase28-rs0004/extended-manifest.json`;
full output: `audits/phase28-rs0004/extended.jsonl`. The exact-regression
job compares the generated output against this record.

Next: enumerate one center over EXT14 plus the single rank-2 saturated
tree first. Use the complete labeled incidence template above; stream
disjoint free pair triples without storing the cover product for every
triple, cross-check against the endpoint-routing test, apply the same
filter chain and recompute the pooled incidence packing before adding
rank-3/4 cases. Separately test arithmetic attachments with one or more
isolated endpoints under any stronger structural hypotheses needed by
the proof seat; do not assume isolates are harmless. None of these
results changes the numerical ledger or gives a universal density bound.
