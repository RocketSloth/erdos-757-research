# Finite arithmetic evidence coverage ledger

The frozen source contains 4,488 row instances in 27 canonical top-level row
tables. Of 1,224 admitted instances, 952 link to integer certificates and 176
to prior verified exclusions. Another 96 have no exact arithmetic evidence link
registered here: 32 rank-one and 64 rank-two CORE8+tree internal rows. The gap
list is explicit and reproducible. These are coverage gaps, not a claim that
the rows are mathematically undecidable or that their parent EXT14 results fail.

## Domain, identity and counting rules

Research source is PR15 `817c171f997f62960ea675a69a0991f313bfbebe`; prior audit
evidence is frozen at PR27 `df35f47c5b9fcd078dfbe8cde4d8170847ee97e1`.
The earlier next-coverage-inputs.json inventory lists 18 source JSONL files and
58 records. Every hash is checked. All 58 records receive a type/field inventory:
27 have canonical top-level `rows` arrays, while 31 are auxiliary summaries,
projections or nested certificates. The latter do not add independent raw-row
counts. This report counts the declared 27 tables, not arbitrary nested arrays,
all possible configurations, or distinct unlabeled/isomorphism classes.

Each row key contains source path, zero-based JSONL record index, zero-based
raw row index and the literal labeled pair triple(s). A canonical JSON digest
also pins the whole original row. Pair audit indices are separate from raw
source indices: joins use both exact labeled pair triples. Duplicate or unused
evidence joins fail assertions. Auxiliary followup witnesses are aliases, not
new candidate rows. The first II witness is explicitly linked back to its row.

Filtering is a partition in the order degree capacity, linearity, full-host F7,
then hereditary failure. This gives 3,264 filtered row instances. The partition
counts are not independent marginal filter counts. A failed centered-F7 shortcut
is not substituted for the full-host test. Original filters, arithmetic statuses,
bounded-search failures and all earlier artifacts remain unchanged.

## Exact stored-domain ledger

|Source domain|Tables|Raw rows|Filtered|Integer linked|Exclusion linked|Unmapped|
|---|---:|---:|---:|---:|---:|---:|
|CORE8+tree rank0|1|15|15|0|0|0|
|CORE8+tree rank1|1|59|27|0|0|32|
|CORE8+tree rank2|1|127|63|0|0|64|
|CORE8+tree rank3 path|1|219|123|72|24|0|
|CORE8+tree rank3 star|1|219|123|72|24|0|
|CORE8+tree rank4 block-branch|1|335|207|96|32|0|
|CORE8+tree rank4 connector-path|1|335|207|96|32|0|
|CORE8+tree rank4 connector-star|1|335|207|96|32|0|
|EXT14|1|67|19|48|0|0|
|EXT14+edge|1|79|31|48|0|0|
|EXT14+CORE8|1|86|34|52|0|0|
|Two EXT14s|1|162|62|100|0|0|
|EXT14+rank1 claw|1|147|67|72|8|0|
|EXT14+rank2 tree|1|239|127|96|16|0|
|Two-center II|1|1128|1048|72|8|0|
|Two-center IC|1|192|176|16|0|0|
|Two-center IE|1|192|176|16|0|0|
|Other CC/CE/EE pair tables|5|60|60|0|0|0|
|EXT14 rank3 cross tables|2|168|168|0|0|0|
|EXT14 rank4 cross tables|3|324|324|0|0|0|
|Total row instances|27|4488|3264|952|176|96|

Of 952 integer links, 416 reference embedded source coordinates/midpoints and
536 reference later audit certificates. Another 176 links reference earlier
exhaustive exclusions. Thus 712 rows join later evidence; 1,128 admitted rows
in total have arithmetic evidence links. This does not mean 1,128 independent
experiments or distinct host isomorphism classes. The 96 unmapped rows remain
separate from the already classified EXT14 rank-two backlog.

## What this replay verifies

All 36 pinned input files are hashed before parsing. The reconciliation checks
exact labeled joins, complete row/record accounting, certificate dimensions and
midpoint membership, consistency with prior independent audit outputs and actual
mandatory-edge maps for every exclusion. It does not rerun integer geometry,
all four-point subsets, source census enumeration or rational-kernel proofs.
Those mathematical checks belong to the pinned prior verifiers and inherited
CI jobs. This is a new identity/provenance audit, with zero new arithmetic
realizations or exclusion theorems. Existing AI evidence is explicitly reused;
this is not a third team, human review, formal certification, approval or merge.

The five higher-rank domains link raw source rows to construction records and
separate final classifications. Every negative has its ten-point obstruction
map checked directly into the source host. The same complete 282-case rank7
proof records are matched across all five prior logs (30 coordinate and252
pair-sum contradictions). Original eight ext-claw negatives use checked maps of
that same mandatory-edge pattern; a cutoff is never treated as the proof.

The older rank-two log contains one canonical arithmetic record, not 16 separate
records. Coverage uses its complete 4,149-orientation rank10 proof and all16
explicit local maps. The sixteen-point local forbidden pattern is embedded in
each full source host. Exceptional II rows similarly use the prior complete
3,232-orientation rank14 proof and all8 checked full-host maps. Proof-log counts,
rank/failure partitions and maps are checked against the frozen evidence. No
inference from an excluded larger host to a smaller host is made.

## Reproduction and retained evidence

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/reconcile_rs0004_coverage.py
```

Exit0, empty stderr. manifest.json records the actual interpreter, version,
exact argv, source/input raw+LF hashes, exits and full stdout/gap hashes.
ledger.jsonl retains 58 record entries, 4,488 row entries, 27 domain summaries
and one total summary. gaps.jsonl contains all96 exact unmapped source rows.
Default replay compares the complete ledger and gap bytes. New CI pins source
and input inventory before running; inherited jobs retain prior mathematical
checks. Original source and old evidence are preserved.

|Artifact|SHA256 of LF bytes|
|---|---|
|Reconciliation source|98495cc23a4494c7fb8ef78232516344f84956ed89999a26c2cde91d0bc75aed|
|36-input pin file|dae6772c98a8e211f2ea57ac9c2a0607e0d9910de3275959786205a23f70c788|
|Complete ledger|0b046745e846d78b07c017dc79668eba969a7c1c83c5c46c4396acf6583b1eb2|
|96-row gap list|c883ae7261e9775421a35ea3faaa7e0d497b1fb7dacdc4c8d50187c9c4204b29|

## Next bounded task

Use gaps.jsonl and the frozen source core-tree-rank2.jsonl records1 and2
(LFaffa0865ec6d5d3f803be72408a77720091eff6b84f88ba4bbde9c6118d72597).
Verify all32 rank-one and64 rank-two internal rows separately. A candidate
positive route is restricting actual EXT14+tree certificates to CORE8+tree,
removing extension vertices8..13 and checking the resulting18/24-point integer
coordinates, complete AP/midpoint geometry and every four-point subset.
Pair labels on tree vertices shift by6; verify each labeled source correspondence.
For negatives, embed the already proved local forbidden pattern directly into
the new host. Nonrealizability of a larger EXT14 union alone cannot exclude a
smaller CORE8 union. Persist actual restricted certificates/maps before adding
coverage links. No feasibility verdict is supplied for those96 rows here.

Both assignments, arbitrary-rank classification, prescribed-coordinate global
extension, simultaneous recovery and the universal weighted inequality remain
open. Existing local coordinator audit continued under standing authorization;
assigned Medium/High desktop execution is not attested. The specific worker-
status access/dispatch hold remains unchanged, without retry/bypass, repeated
alert, additional capacity/model substitution, spending or a later phase.
