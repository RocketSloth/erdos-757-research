# Phase XXVII reconciliation candidate

This revision addresses both open Codex findings on [PR #1](https://github.com/RocketSloth/erdos-757-research/pull/1) by bringing the reviewed correction sources onto their common parent `beae4e55a0bcb5107363b73f07a03e35c8df2340`. It is a candidate for review. It does not merge either pull request, resolve the original review threads, or claim a new universal bound.

## What changed

| Finding | Active source on this branch | Archive left in place |
|---|---|---|
| [P1 ordinary-tree exhaustion](https://github.com/RocketSloth/erdos-757-research/pull/1#discussion_r4794071960) | `scripts/verify_rs0001_incidence_trees.py`, bytes of [PR #6](https://github.com/RocketSloth/erdos-757-research/pull/6) `4a56d433fff14453005ee12ee483ad86226b09d6` | `scripts/verify_phase26_integrity_tcp_tol.py`, `data/certificates/phase26-integrity-tcp-tol.json` |
| [P2 single-induced-edge shortcut](https://github.com/RocketSloth/erdos-757-research/pull/1#discussion_r4794071964) | `scripts/audit_rs0002_core8.py` and [the audit](rs-0002-core8-audit.md), bytes of [PR #5](https://github.com/RocketSloth/erdos-757-research/pull/5) `14b80c5623412c26cf10b9d00abba878db75ff2d` | `scripts/verify_phase25_ass3_core8.py`, `data/certificates/phase25-ass3-core8.json` |

`PHASE_XXVII_COMPLETE_REPORT.md` on this branch is the RS-0001 proof-seat report already published on PR #6. It is not a combined phase close. The RS-0002 writeup is `docs/rs-0002-core8-audit.md`. Overlapping status and dependency ledgers are reconciled in `RESEARCH_STATUS.md` and `PROOF_DEPENDENCIES.md`; neither seat's file was copied over the other.

## Scope that stays conditional

- Tree TCP/TOL statements apply to the tree/singleton forest. The singleton is one edge.
- TOL2 uses a linear subcubic host and the hereditary midpoint bound, or connectedness plus the global count. A disconnected host shows that the global count alone is not enough.
- The conditional \(252/475\) bound needs a linear subcubic 3-uniform host, degree-three centers meeting each edge at most once, the hereditary edge bound, a pure CORE8 residual, \(n>0\), and \(m\le n\). With \(c\) the number of cores, \(c\ge 2t/3\).
- ECP1, mixed GOL1, mixed simultaneous recovery, and a universal weighted inequality are not established. \(9/17\) remains the reproduced unconditional baseline. \(9001/17000\) is reported elsewhere and is not reproduced here. \(5/9\) is the target, not a theorem.

## Desktop replay already completed

On December 4, 2026, the desktop worker `bcf8b49a-4a5d-56b8-b33e-f7d2b1519734` reran the pinned sources with assertions enabled. Both verifier blobs matched the pins, and the LF stdout digests matched the earlier published outputs: RS-0001 `8c39478ffd08c0e3dab8e3c963708a4fb7968d9314772d863684e53a77e1b035`, RS-0002 full `3dc2ba2df687a8b77628e98fc0f1fa0830460b9e51bee26360ebe7abaeba12cd`, RS-0002 combinatorial `a03b776c7f848c7377afa29b924bf5b84915c27eb4e69d8ced8ed1e280a2145d`. The workflow on this branch reruns the same two commands. That CI run is separate from the desktop replay.

## Not done here

- No merge, no self-approval, and no resolution of the two PR #1 review threads.
- No Lean certificate. The governance Lean workflow remains on PR #4 and is not attached here, because attaching it would report a pass for a starter project that does not certify these arguments.
- Phase XXVIII is not started.
