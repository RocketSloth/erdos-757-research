# RS-0004 follow-on — CORE8 with a one-edge or rank-one tree component

Base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`, same authorized Medium
desktop session. Predecessor `0580e6497100a1815868c395183218978d5f987d`
contains the [EXT14 rank-three/four handoff](RS-0004_HIGHER_RANK_HANDOFF.md).
[Issue #10](https://github.com/RocketSloth/erdos-757-research/issues/10)
remains open; independent review pending.

This short batch checks whether the missing CORE8–tree part of the mixed
obstruction count already appears at rank one. The two components are
the fixed CORE8 on 0–7 and either the one-edge tree or the rank-one claw
shifted by eight. The only added edge template is one fresh center
joined to every pair of a disjoint triple of free pairs. Compare this to
one minimum cover per residual component, not to an arbitrary cover.

The exact full-product implementation used for the initial census
enumerates all labeled attachments in this small domain. It also checks
support-first enumeration and separately routed endpoints at both
sizes. It computes the centered and full-host \(F_7\) filters and
hereditary failures independently. Before using the new result, it
matches the previous CORE8+one-edge table's free pairs, cover product,
all labeled obstructed triples and filter outputs. The two enumeration
orders differ, so the control is matched by the pair triple, not by
its row index. This run uses zero arithmetic budget intentionally:
only the disposition of cross-component rows matters here.

## Result — RS-0004-E11 (finite)

- CORE8 + one edge: 37 free pairs, 2,119 disjoint triples, 15
  individually obstructed rows, matching the complete pinned table
  and every recorded filter. No obstruction touches both components.
- CORE8 + rank-one claw: 109 free pairs, 95,737 disjoint triples,
  59 individually obstructed rows. Again none touches both components,
  even before \(F_7\) or hereditary filtering.

The zero counts do not classify CORE8–higher-rank interfaces or any
internal arithmetic cases. Next bounded step: adapt the component-local
mask method to an eight-vertex left component, reproduce every
cross/total count from these controls, and run CORE8–rank-two before
extending to ranks three/four and revisiting mixed charging.

## Reproducibility

```powershell
python -I -B scripts/check_rs0004_core_tree_low_ranks.py audits/recovery-2026-12-04/rs0002-full.stdout.txt
```

Python 3.13.14 AMD64, standard library only, assertions enabled, no seed
or installs. Exact source/input and stdout/stderr raw/LF SHA-256,
argv and exit are in `audits/phase28-rs0004/core-tree-low-ranks-manifest.json`.
All cross rows are in `audits/phase28-rs0004/core-tree-low-ranks.jsonl`.
