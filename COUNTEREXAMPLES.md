# Counterexamples and failed arguments

This is an index of preserved failures, not a claim of a counterexample to Erdős #757.

| ID | Refuted statement | Exact witness / evidence |
|---|---|---|
| CE-TREE-01 | Ordinary-tree connector expansions exhaust positive-L saturated trees. | Nine blocks {3i,3i+1,3i+2}, i=0..8; connectors 036, {1,9,12}, {4,15,18}, {7,21,24}. Tuple (27,13,9,365,12). See original Phase XXVII report and independent checker. |
| CE-F7-01 | One induced residual edge on six endpoints suffices for added-center F7. | CORE8 plus singleton 8,9,10 and pairs 03/17/25 at new center11. The four selected support/star edges are not F7; a full-host F7 is centered at residual vertex2. Independent edge-subset test checks the distinction. |
| CE-TOL2-01 | A disconnected global edge count alone proves ≤1 obstructed center per claw. | Blocks012,345,678; connector036; center9 pairs04/17/28, center10 pairs13/47/58; disjoint block11,12,13. Linear subcubic F7-free n14,m11, two obstructions. The 11-point local component violates hereditary midpoint injectivity. No arithmetic-host counterexample. |
| CE-PAIRWISE-01 | Pairwise consistent block prescriptions imply simultaneous extendibility. | Claw036 on blocks012,345,678; prescriptions1,4,7 each pair extends, all three miss connector036. Requires global Hall check. |
| CE-SIGN-01 | Pure-core m≤n gives c≤2t/3. | n=t+8c,m=3t+5c gives c≥2t/3. Old reversed sign explicitly superseded. |

Earlier failed approaches remain in internal/, phase reports and PROOF_DEPENDENCIES.md. This recovery found no new counterexample to the weighted inequality; host W312 is positive. No historical artifact was deleted or overwritten.
