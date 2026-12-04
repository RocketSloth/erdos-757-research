# RS-0004-E15 — Disjoint charge for individual obstructions

**Plain English.** In the specified nonisolated endpoint family, every
individually obstructed center can be counted against a tree connector,
a pair of CORE8 components, or an EXT14 component. A CORE8–EXT14
attachment uses the same scarce CORE8 vertex as a CORE8–CORE8 attachment.
Keeping track of that overlap gives a stronger count than charging those
two classes independently. This is not a bound on joint recovery.

- Exact predecessor: `79e39f8dc7502ca3a5ec708995ef56ad362a6e38` in
  [PR #15](https://github.com/RocketSloth/erdos-757-research/pull/15).
- Integration base: `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`.
- Existing GPT-6.2 Sol Medium desktop chat on `DESKTOP-G77E434`,
  session `ba764cce-8515-47e2-a2ee-a78b09fc6f26` ([claim](https://github.com/RocketSloth/erdos-757-research/issues/10#issuecomment-7424385202)).
- Classification: conditional proof from the listed inputs, pending distinct review.
  Not a completed phase or an independent audit of those inputs.

## Statement

Let \(H\) be a finite linear 3-uniform, subcubic, \(F_7\)-free host
satisfying \(m_H(S)\le |S|-2\) for every \(S\) of size at least two.
Let \(T\) consist of degree-three centers, at most one per edge.
Write \(R=H-T\) for vertex deletion. A center is individually
obstructed if no minimum cover of \(R\) hits all three pairs left by
its incident edges. Count only those obstructed centers whose six
endpoints belong to CORE8, EXT14, or the eight rank-0–4 saturated-tree
components (rank zero means one edge, not an isolated vertex). Other
residual components may exist but cannot supply endpoints of the
counted centers.

Let \(a,e\) count the CORE8 and EXT14 components of \(R\), and \(r\)
be the sum of ranks of the eligible tree components. Let \(y\)
count the counted centers touching one CORE8 and one EXT14,
and \(z\) those touching two distinct EXT14s. For the total \(b\),
the scoped candidate bound is
\[
b\le r+\left\lfloor\frac{a-y}{2}\right\rfloor+2e-z
 \le r+\left\lfloor\frac a2\right\rfloor+2e .
\]

## Proof

Linearity makes the three pairs disjoint and free (none lies in a
residual edge). If they touch at least three eligible components,
the E5 Hall argument applies: each endpoint is supported in a local
minimum cover and any two disjoint internal free pairs are jointly
supported. A distinct representative component for each demand
gives a joint hit. Otherwise two demands have only one neighbor,
so both are internal to that component and the third can be hit
outside it. Taking arbitrary minima on untouched components extends
the cover to \(R\). Thus every counted obstruction touches at most
two components, and single-center membership in a table may be
tested on those components and the center alone, with all filters
inherited from \(H\).

Partition the counted centers as follows:

1. **Tree-only.** By the corrected [TOL2 corollary](../tol2-scope-correction.md)
   there are at most \(r\). Its explicit \(F_7\)-free and hereditary
   premises are assumed here. The other residual components are
   irrelevant to this application: those covers can be added
   independently and none supplies endpoints in the tree-only subset.
2. **No EXT14, at least one CORE8.** All one-core obstructions fail
   heredity by the pinned CORE8+one-edge table (an internal row can be
   checked with a disjoint additional edge, since heredity is preserved
   by disjoint union). E11–E14 eliminate every CORE8–tree crossing
   row. Let \(x\) count the remaining CORE8–CORE8 rows; the four
   local possibilities use vertex 4 in each CORE8.
3. **At least one EXT14.** The EXT14/tree tables through rank four
   exclude all such cross obstructions. Let \(w\) count the centers
   internal to one EXT14. The other two cases are exactly \(y,z\)
   from the statement. Every admissible CORE8–EXT14 row uses vertex
   4 of its CORE8, by the four labeled rows in the EXT14+CORE8
   census. Fix any labeling isomorphism per component; the complete
   labeled tables give this property for that same choice in every
   occurrence. Vertex 4 has residual degree two, and each incident
   edge hosts at most one selected center. Therefore \(2x+y\le a\).
   The E3/E7/E10 cap of two applies per EXT14 and includes every
   combinatorially admissible support regardless of arithmetic
   status; it gives \(w+y+2z\le 2e\).

The three classes are disjoint, so
\(b\le r+x+w+y+z\le r+\lfloor(a-y)/2\rfloor+2e-z\).
No arithmetic failure is used to delete a support. This proves an
individual-obstruction count from the scoped finite inputs and TOL2;
it supplies no common set of covers or lower bound for \(k\) by itself.
Neither tightness of the combined count nor the historical unrestricted
mixed GOL1 claim is asserted.

## Exact evidence and limitations

```powershell
python -I -B scripts/check_rs0004_mixed_charge.py audits/phase28-rs0004 audits/recovery-2026-12-04/rs0002-full.stdout.txt
```

Python 3.13.14 AMD64, standard library only, assertions enabled,
no seed or installs. Exit 0, empty stderr. The checker reads the
saved results rather than rerunning the CORE8 higher-rank censuses:
it checks the eight CORE8/tree instances, both four-row CORE8 hub
facts, the absence of an EXT14/tree crossing survivor at every
rank, and equality of the 34-support pool with the rank-three and
rank-four outputs. For the cap it exhausts all 7,140 unordered
three-support multisets, with repetitions, checking a capacity
violation in each. Checking triples suffices because every feasible
larger packing has a feasible three-member submultiset.
Full hashes and argv are in `audits/phase28-rs0004/mixed-charge-manifest.json`;
stdout is `audits/phase28-rs0004/mixed-charge.jsonl`.

The 16 prior internal rank-two arithmetic rows remain undecided.
The isolated-endpoint sharp example still forbids dropping
nonisolated scope. No numerical ledger, simultaneous-recovery
claim, model assignment, or protected branch status changes here.

**Next bounded task:** after checking the new and predecessor pins
in distinct review, test whether the same pair-level incidence data
can sharpen the EXT14 charge by recognizing which internal/cross
support pairs can coexist under linearity and heredity. Keep that
refinement separate from RS-0003's higher-order shared-cover work.
