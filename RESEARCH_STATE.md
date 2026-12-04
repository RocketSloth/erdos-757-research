# Current verified research state — December 4, 2026

**Phase XXVIII launch update:** PR #12 merged at `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`.
The scaffold/main and no-merge statements below describe the prior recovery snapshot.
Current assignment and independent review status are tracked in [QUEUE.md](QUEUE.md) and its live issue links.

We reproduced the two Phase XXVII repairs and independently checked the missing tree and CORE8 counts. These corrections make the limited claims usable as review candidates; they do not solve Erdős #757. Our next step is owner review of the recovery/integration candidate, then a separate decision on Phase XXVIII.

**Authoritative accepted branch:** main remains `36c56990f40d05bef8516fec284a9788dd02bfac`, the public scaffold. No research PR has merged. **Audited candidate:** PR #8 `3365edd2dda8445b60376f3c76df69041c1fdacd`, descendant of PR #1 `beae4e55a0bcb5107363b73f07a03e35c8df2340`. This recovery extends PR8 on a separate branch; it does not amend the original submissions.

Definitions: H is the complete AP hypergraph of a real (4,5)-set where applicable; n=vertices, m=hyperedges, τ=minimum cover, α=n−τ, p=n−m, W=88n+53m−300τ, L=53p−2W. Δ≤2 applies to residual classification, not all hosts. A singleton here is one triple, distinct from an isolated point. For selected degree-three T with at most one center in each edge, R=H−T and k=|T|−(τ(H)−τ(R)).

- P1 repair passes within tree/forest scope: eight trees including singleton, rank counts 1/1/1/2/3, and two non-tree positive-L types CORE8/EXT14. Missing 27-point shape and 28-point k=0 host reproduced. TOL2 needs the hereditary/connectedness premise.
- P2 repair passes: centered F7 6/9 and 12/22, full-host F7 10/5 and 20/14, then 0/4 surviving hereditary rows. Four exact local integer hosts reproduced; all use vertex 4 in both cores. Pure-core matching/density argument audited under all stated hypotheses.
- Both original PR1 threads remain unresolved on unchanged PR1. Repairs are superseding candidates, not automatic GitHub resolutions or merge approval.
- Universal 300τ≤88n+53m, mixed recovery/GOL1/EXT14, and equality c*=5/9 remain open. 9/17 is the historical reproduced project baseline, supported by external literature; 9001/17000 remains publicly reported but unreproduced here. 252/475, 17/32, 15/28 remain conditional.

See CLAIMS.md (classifications), PROOF_DEPENDENCIES.md (mathematical dependencies), QUEUE.md (tasks), REPRODUCIBILITY.md (exact evidence), and audits/recovery-2026-12-04/PHASE_XXVII_COMPLETE_REPORT.md (complete recovery handoff). Older reports remain historical evidence with their original wording; current status is controlled by these explicit supersession records.

## RS-REC-G — TOL2 total-count supersession

The preserved original TOL2 last-sentence corollary counting all obstructed tree-forest centers needs explicit F7-freeness. Linear/subcubic/hereditary or connected/global-count assumptions alone do not imply it: F7 with center0 leaves two singleton triples and zero connectors but one obstruction. The localized-only connector-capacity theorem remains unchanged. The corrected total-count corollary, exact counterexample and proof are in docs/tol2-scope-correction.md. Original submissions are preserved as historical text; use this explicit supersession. No mixed or universal theorem follows.
