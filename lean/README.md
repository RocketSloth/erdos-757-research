# Formal verification starter

Run `lake build` in this directory with the pinned Lean toolchain. The sole theorem establishes an algebraic implication assuming the weighted bound and m <= n. It does not prove either premise, formalize a Sidon set, or prove ErdÅ‘s #757. Compilation and axiom output are pending CI. Add formal problem definitions, dependency-checked proofs and independently reviewed theorem statements later. Do not claim a universal result from this starter.

## Integration scope

Imported from reviewed governance commit ad28c3555b234e22057ba086e60625e0b7d355cb to satisfy the existing lean-starter-build branch check. The build checks only the conditional algebra theorem displayed above. The weighted premise and Sidon/(4,5) definitions are not proved or formalized by this job. A green check must never be reported as formal certification of the research.
