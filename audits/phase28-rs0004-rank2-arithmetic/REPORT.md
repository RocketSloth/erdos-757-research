# Exact arithmetic exclusion of the16 older rank-two internal candidates

The16 previously budget-undecided rank-two-tree-internal candidates have no
(4,5) integer realization. A complete independent exact enumeration of one
representative, plus explicit checked vertex maps for all16, resolves this
finite backlog. The earlier128-trial statuses are retained as history.
This does not close global recovery or the universal weighted inequality.

## Frozen scope and provenance

Research source is PR15 `817c171f997f62960ea675a69a0991f313bfbebe`.
Input `audits/phase28-rs0004/rank2.jsonl` has LF hash
0155c8d33cf558657f315e96b21f5afe601af4274560169d1c48681ef4a8f74a.
Its first record is case ext-rank2,239 obstruction rows,112 passing the
combinatorial filters. The16 raw zero-based row indices treated here are
152,153,159,160,168,169,175,176,183,184,187,188,191,192,195,196.
All were undecided after128 full-host trials and lie wholly in the tree.
They are distinct from PR21's8 two-center II exceptions.

The source residual has EXT14 on0..13 and the rank-two saturated tree on14..28,
with added center29. On local vertices0..14 the tree edges are
012,345,678,{9,10,11},{12,13,14},036,{1,9,12}. These are the five original
blocks and the prescribed expansion of connector block triples012,034.
Representative raw row152 attaches center15 locally through
(0,10),(2,13),(11,14); the full30-vertex labels add14 to these16 local vertices.
The code checks exact equality with the source's full residual edge list.

This is existing local Codex coordinator computation/audit under standing
PhaseXXVIII authorization. It is not resumed/new Sol Medium desktop execution,
a model substitution, a third research team, independent human review, formal
certification, GitHub approval or merge. The previously requested worker-status
access and additional-dispatch hold remains unchanged.

## Complete finite obstruction

Distinct coordinates and distinct sums of distinct-index pairs are necessary
for(4,5). A shared-index equal sum forces point collision; equality of disjoint
pair sums puts four ordered points in u+z=v+w, yielding at most4 positive
distances. Distinct AP edges also need distinct middles, since a shared middle
would give equal endpoint sums. Thus any admissible realization must choose
one vertex of each of the10 AP edges as middle, injectively.

The independent checker enumerates all4149 such choices directly on the full
local16-vertex/10-edge host, with no component viability filter or budget
cutoff. For each choice the AP equations x_a+x_b-2x_m=0 have rank10.
Primitive-integer descending-column elimination and rational back-substitution
give a complete6-dimensional kernel basis. The code checks free-coordinate
identity and every original equation; the echelon pivots certify the rank.
All4149 choices force a coordinate collision(432 cases) or equal pair sums
(3717 cases). Equal coefficient vectors in a complete kernel basis are equal
linear forms on every real solution, so each case contradicts a necessary
(4,5) condition. Every middle assignment, rank, reason and offending indices
is retained in `orientation-obstructions.jsonl`.

The16 cases form one orbit under tree automorphisms fixing the added center.
The code enumerates128 residual tree automorphisms and records an explicit
16-vertex edge-preserving permutation from every case to152. Each permutation
is separately checked on the complete local host and, after extending by the
identity on EXT14, on the full30-vertex source host. Only these checked maps
are needed for the symmetry reduction. Therefore all16 source rows are excluded.

The algebra/enumeration library is the inspected SHA-pinned *independent* PR21
verifier, not the submitted rational-kernel solver. It is explicitly reused,
not presented as a new independent team. As positive controls, the actual
integer certificates for raw rows129,130,133 are restricted to their tree and
center. They pass exact AP/midpoint/pair-sum geometry, all5460 four-point
subsets and the same kernel collision test. The source still contains48
positive tree-internal certificates; they are not reclassified by this result.

Any full host realization would restrict to this impossible16-point subset.
Thus the obstruction also excludes the prescribed EXT14+tree+center host,
regardless of disjoint EXT14 coordinates. No inference about extending a
positive local witness into an arbitrary prescribed global host is used.

## Failed bounds and separate source replay, preserved

The original128-trial source log is unchanged. A later local4096-trial probe
still returned undecided, with424 coordinate and3672 pair-sum failures; its
source, complete stdout, command/version/exit/raw+LF manifest are retained.
Neither budget limit is a nonexistence justification.

An extended submitted-solver replay of local representative152 with bound100000
then exhausts its entire4149-orientation pool, with432 collision and3717
pair-sum failures. No bound is reached. This agrees with the independent full
enumeration, which supplies the completeness justification. The source replay
uses Fraction RREF/component viability, while the independent implementation
uses primitive-integer echelon elimination and no component filter.

The original112 combinatorially surviving labeled ext-rank2 rows therefore
comprise96 previously recorded integer certificates(48 EXT14-internal and48
tree-internal) and16 excluded tree-internal rows. The previous positive
certificates/source completeness were audited in PR16; the new direct geometry
controls here cover three of those positives. This is not a claim that all96
have been newly checked by a third implementation in this session.

## Reproduction

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/probe_rs0004_rank2_4096.py
python3 -I -B scripts/replay_rs0004_rank2_remaining.py
python3 -I -B scripts/prove_rs0004_rank2_remaining.py
```

All commands exit0 with empty stderr. Source/input pins are checked before
executing the inspected code. Manifests retain exact argv, Python version,
source/input/output raw+LF hashes and exit codes. Replay compares the full
stdout against golden evidence, including all4149 obstruction rows and16
explicit maps. CI pins/runs all3 new scripts; it also retains earlier PR20/21
jobs. A source export needs no historical Git objects.

| Artifact | SHA256 of LF bytes |
| --- | --- |
| Complete source replay |7797be10f5cbd2bfbad144dcc0b95d98248555ca034529fd1be4c915243d995a|
| Source stdout |58764f4c11963625bc325351333fcd76cf1a85dfb85b1dca63d06b80659cb61a|
| Independent checker |517fcd7cf2c95644dfbb960cd9ca02030f07f2a1abd2721c2a9257078ca741c4|
| Full independent stdout |b752c267eb095925edbfae74e48f5091c0d18059541995096d52a79d6377280f|
| Reused independent algebra library |1cebebd63ca56cb75554fd583a40782ca2fbccd7229e39abdd614e3db22a412f|

## Next bounded work and claim limits

Reconcile the remaining internal-tree arithmetic inventory, beginning with
the rank-three path table `audits/phase28-rs0004/core-tree-rank3-path.jsonl`.
Its already-audited combinatorial rows and higher-rank cross tables do not
automatically certify internal arithmetic. Select a precisely labeled finite
target before computing; preserve budgets, failures and source pins. Do not
repeat completed cross censuses or promote finite exclusions to general
recovery/weighted closure. Both assignments and the universal bound remain open.
