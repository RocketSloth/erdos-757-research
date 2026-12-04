# Trust circle

1. Author provides exact statement, assumptions, proof, dependencies and reproducible evidence.
2. Independent mathematical review attempts to falsify the claim. Record reviewer identity/context, actual model, commit SHA, findings, unresolved limitations. An AI reviewer is not a human peer reviewer; agreement alone is not proof.
3. Independent computational reproduction uses separate code when feasible; include search domain, completeness argument and exact counts.
4. Formalize substantial claims in Lean where applicable. Audit theorem statement and axioms; do not accept sorry/admit or hidden assumptions.
5. Record conclusions in CLAIMS and the numerical ledger. Preserve prior errors and counterexamples.
6. Human owner clears public release; material new universal claims require independent human mathematical scrutiny before being advertised as established discoveries.
7. No self-approval, no auto-merge, no bypass of required reviews, stale approvals invalid after changes. All substantive changes through PRs. A public branch is public.
8. Existing OPL trust circle and computational workers are out of scope and untouched.

A CI pass certifies only the checks actually run, not a complete proof. A claimed theorem must be stronger than or equal to the published statement with the intended hypotheses.
