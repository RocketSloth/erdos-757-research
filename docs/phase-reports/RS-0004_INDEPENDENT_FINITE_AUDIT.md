# RS-0004 independent finite audit — December 4, 2026

The recorded EXT14 results through rank two reproduce at their exact source
revision. A separate implementation confirms the direct census, every recorded
obstruction, every positive integer certificate, and the scoped capacity of two.
It also exhaustively checks the four-point condition for the 122-point example
with isolated endpoints. This is an independent AI computational audit and a
proof review in the stated finite/conditional scope; it is not human review,
formal certification, assignment completion, or a universal density result.

## Pinned source and execution

The source reviewed is PR15 commit
`aeb52fa39789f7666c3b1e3907bfa03732acb716`, based on accepted
main `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`.
A separate clean worktree was created at that revision. All six new executable
sources were read before execution; the CORE8 kernel and incidence-tree
dependencies were already inspected and their LF pins checked. Original author
reports, outputs, arithmetic budgets and undecided rows are preserved.

The coordinator used Python 3.12.16 AMD64, standard library only, assertions
enabled, isolated mode and no bytecode. These five commands all exited zero
with empty stderr:

```text
python -I -B scripts/record_rs0004_replay.py --check audits/phase28-rs0004
python -I -B scripts/check_rs0004_capacity.py audits/phase28-rs0004
python -I -B scripts/check_rs0004_followup.py audits/phase28-rs0004
python -I -B scripts/check_rs0004_extended_interfaces.py audits/phase28-rs0004
python -I -B scripts/check_rs0004_rank2.py audits/phase28-rs0004
```

Both original census logs and all four follow-on JSONL outputs match committed
LF bytes. Exact commands, runtime version, durations, exits, raw/LF hashes and
captured outputs are retained in
`audits/phase28-rs0004-independent/replay-manifest.json` and companion files.
The original author used Python 3.13.14; this replay supplies a second runtime.

## Separately implemented checks

Run the new verifier with the six input JSONL files from the pinned source:

```text
python -I -B scripts/independent_rs0004_finite.py audits/phase28-rs0004
```

It imports no submission algorithm and checks exact LF input pins. It:

- Enumerates six-vertex supports and all perfect matchings, checking explicit
  minimum covers. This independently reproduces EXT14's 73 minimum covers,
  67 free pairs, 18,083 disjoint attachment triples and 67 obstructions. Every
  direct-host hereditary flag is checked over all 15-vertex subsets.
- Reconstructs each saved component's complete minimum-cover family by increasing
  subset size. It verifies every supplied obstruction by all eight endpoint
  routings and independently recognizes full-host F7 by five-edge degree
  signatures. This checks recorded mixed/rank-two rows; independent completeness
  of those larger censuses relies on the separately inspected and replayed
  exhaustive source, rather than a second full mixed census.
- Directly checks all 416 positive row-certificate presentations, including
  repeated presentations across disjoint-union cases. Distinct coordinates,
  pair sums, exact AP hypergraphs, unique midpoints, linearity and all four-point
  subsets are tested. Together with the two-center sharpness witness this is
  6,445,732 four-point checks. These are not 416 inequivalent configurations.
- Enumerates all 7,140 multisets of three among the 34 pooled EXT14 supports,
  including repetitions. None respects capacities; a pair does. Feasibility is
  hereditary under deleting supports, so no larger packing exists. This
  independently verifies cap two without using the author's recursive packing.
  All combinatorially surviving rows, including arithmetic-undecided rows, are
  retained. The exact two-center integer witness independently attains the cap.
- Checks all 8,783,390 four-point subsets of the 122-point isolated-endpoint
  example, its exact APs, pair sums, 18 independent degree-three centers and
  residual EXT14 plus 90 isolates. At least two attachment pairs per selected
  center consist solely of residual isolates, so minimum residual covers cannot
  recover any of these centers.

Exact independent output and its source/output hashes are recorded in
`audits/phase28-rs0004-independent/independent-manifest.json`.

## Proof review and remaining obligations

E3's reduction to at most two endpoint components is valid under its explicit
vertex-support and two-free-pair interface hypotheses: either Hall assigns
distinct components to the three demands, or two demands lie entirely in one
component and can be met together there. An unsupported isolate breaks this
reasoning. The projected supports and capacities relax joint realizability,
so their packing gives an upper bound; the separately checked host establishes
sharpness within the advertised domain. Adding rank two introduces no
admissible cross support. Internal rank-two arithmetic budgets remain undecided
for 16 rows and are not nonexistence certificates.

The leaf-extension explanation for the isolated example is consistent with
the exact finite certificate: coefficient separation preserves weak Sidon,
and a linear AP hypergraph then allows at most one repeated distance among
four points. The independent exhaustive check above also verifies this finite
example without depending on that construction proof.

No blocking defect was found in this pinned scope. The two-center cap still
requires the declared nonisolated endpoint family; 18 is attainable when
isolates are allowed. Higher-rank interfaces developed after the pinned source
need their own audit. Individual obstructions are not simultaneous-recovery
obstructions, and these results do not close mixed GOL1, the weighted inequality
or the 5/9 problem. The numerical ledger is unchanged.

## Autonomous continuation and review status

The existing GPT-6.2 Sol Medium desktop session was observed idle after its
submitted rank-two batch and resumed through its existing chat. It confirmed
base/model/worktree/no duplicate and posted a fresh ACTIVE claim at
[issue10 comment7422923209](https://github.com/RocketSloth/erdos-757-research/issues/10#issuecomment-7422923209).
It is developing the two rank-three cross censuses, followed by three rank-four
templates. The coordinator audits separately; no extra worker was provisioned.

At the subsequent status refresh the same seat had submitted that bounded
higher-rank batch in PR15 at `0580e6497100a1815868c395183218978d5f987d`
and [issue10 comment7423024994](https://github.com/RocketSloth/erdos-757-research/issues/10#issuecomment-7423024994).
That later source is outside this audit pin. Its next recorded bounded task is
CORE8 plus the rank-one tree, cross-checked against the pinned CORE8/one-edge
table. Do not mistake the submitted batch for a still-running research claim.

All three checks had passed on PR15's pinned source. Hosted Codex review on
PR14 reported a usage quota limit, rather than an approving review. No repeated
request, credit purchase or protection change was used. This audit is proposed
as a separate review change targeting the research branch; it neither approves
nor merges PR15. A future coordinator should refresh actual source heads and
claims before auditing later batches. RS0003 and RS0004 remain open.
