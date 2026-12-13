# Larger-factor literal activation audit

All 42 requested source/target cases lift to actual covers. Nine satisfy the earlier one-paid activation theorem. The other 33 fail its sufficient free-change hypothesis: there are 29,504 score-decreasing free edges. Nevertheless, every cube has a verified order reaching its better target without a score decrease. A failed theorem hypothesis is not a failed recovery path or a counterexample to the weighted inequality.

## Exact domain and outcome

The two distinct EX source tuples for type10/B383 are crossed with all14 pinned PS budget-one optimal witnesses; the two type35/B447 tuples with all7 witnesses. All raw source identities and target masks are retained before quotienting. All42 cubes are distinct. Exact local cover, boundary projection and excess-cost matching succeeds throughout; no guessed lift, failed case, unresolved cube or cap occurs.

| Model type | Cubes | Complete activation criterion | Negative free edges | Such edges with reachable starting state |
| --- | --- | --- | --- | --- |
| 10 | 28 | 1 | 22592 | 17480 |
| 35 | 14 | 8 | 6912 | 5184 |

Supports10/11/12 occur18/8/16 times. Both implementations exhaust100352 states and575488 directed edges, and100352 DP states. All42 cost patterns have one +1 pivot and otherwise zero deltas. Every paid readiness guard is upward closed (zero upward violations) and true at the full free set. The qualifying cubes are0,28,30,32,34,35,37,39,41. For these, exact pivot-position counts equal independent subset-DP counts. All42 full-chain counts are positive; actual point-set cover paths are checked step by step. Optional permutation enumeration was not used (0); exact DP supplies all order counts.

Type10 score rises2 to3, type35 score1 to2. These are actual recovered-center counts minus total excess, not cardinalities inferred from named selection masks. Every state retains off-domain centers and is a literal full cover, with its size checked against baseline+|T|-score.

## Preserved failures and independent check

Every negative free edge has an explicit reconstructible eight-field witness, complete state rows, and pinned local source/target covers. The first failure per affected component additionally displays full residual/full covers and lost/gained pair/center masks. See failure-example.json for the first checked physical example. Negative free edges are checked on the entire cube; the separate reachable-index field records which starting states actually occur on score-nondecreasing prefixes. No failure is silently removed by restricting the domain.

The producer computes pair/point bitmasks and forward DP. The independent program rebuilds whole vertex sets, all three actual residual pairs per center, full-cover checks and predecessor DP. It independently redoes raw-case matching, every state, every edge, negative-edge indices, physical examples, pivot truth/upward tests/preparations, all counts and literal witness paths. Only evidence I/O is shared.

Python3.12.16, assertions enabled, isolated stdlib executions. Producer record/default and independent record/default all exit0 with empty stderr. Exact programs/input/proof pins, argv, executable/version, parent64c15647e7920ee1962aed20d85a566c7293fea9, timestamps and raw/LF logs/manifests are retained. Reproduce from this commit using:

```
python3 -I -B scripts/construct_rs0003_large_factor_lift.py
python3 -I -B scripts/verify_rs0003_large_factor_lift.py
```

Certificate LF248e9702f6aceaa5042abd17ea0ab321047fb78825292148b3d908d2f025f892; independent LF82d51d9101b387f5e6e2724af6151613a8ebee08fd552b6f6d3aa7ed3542e1a3. Proof LFec979f2ea4a48e3f003fcce2d61b9ae96cab15518bd064f9343bfc31277f5d5e.

## Scope and next input

HL1-HL4 are conditional literal lift and complete finite applicability controls. Geometry, full-host minima and profile completeness are inherited, not searched again. H101 has positive weighted slack2821; these results do not reach the hard low-slack regime. The original disconnected H200 obstruction to one global payment remains binding. Earlier type8 nonmatroid control, PR79 endpoint correction and PR101 narrative correction remain preserved.

Next, test every action's actual readiness guard in these42 complete cubes, preserving true-to-false superset witnesses, including reachability labels. A conditional positive-guard action-system lemma may apply only after every necessary guard hypothesis is checked. This next task is prospective, with exact inputs/caps/acceptance in next-all-action-readiness-inputs.json. Arbitrary-host compatible cost-accounted pools reaching the original weighted threshold remain open. Both assignments, global/prescribed/connected-minimal recovery and sharp5/9 remain open. This is coordinator proof/computation and a separate AI implementation, not verified assigned High/Medium execution, independent human review, formal certification or latest-push approval. No new universal bound is asserted.
