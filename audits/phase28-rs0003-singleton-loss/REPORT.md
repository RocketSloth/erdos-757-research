# Singleton short-loss proof and complete local atlas

The supplied proof evaluates the exact expected excess cover cost of a
singleton-triple component under independently retained fixed sponsor
requests. It identifies exactly how much SL1's quadratic envelope overpays,
proves a sharp envelope in the abstract local capacity domain, and substitutes
the exact term into the existing mixed fixed-pool ledger without double
counting. This is a scoped mathematical proof/AI audit pending distinct
review. It does not establish a good pool for every host or any new universal
density bound, human review, formal certification, novelty or priority.

Full self-contained statement and proofs S1–S4: [PROOF.md](PROOF.md).
Research source:1d760097bc64a31928a030d7f1025eeaa0657998.
Branch/evidence base:2bcbeb0647722cd2e866fe21c4830ce8522b8ce2 (PR19).
All six frozen source/handoff pins from the prior coordination handoff are
checked before execution. No original mathematical algorithms are imported
by either new program. Shared new code is CLI/hash/evidence I/O only.

## Exact domain and census

The residual component is the single triple on labeled vertices0,1,2.
Its seven nonempty vertex subsets are the possible fixed sponsor groups.
Each group's multiplicity ranges0–2; retain exactly the multiplicity vectors
in which each vertex belongs to at most two groups. Include the empty
pattern. Sponsors stay distinct even when groups repeat. Patterns are
multisets on labeled vertices, not an enumeration of all sponsor-label
permutations; arbitrary probabilities are attached to the individual sponsors.
Simultaneous relabeling of groups/probabilities covers those permutations.

| Item | Count |
|---|---:|
| Multiplicity vectors inspected | 2187 |
| Capacity-rejected vectors, retained with witnesses | 2087 |
| Admitted local patterns | 100 |
| All sponsor subsets across admitted patterns | 1015 |
| Feasible(s,L) sharp-envelope classes | 19 |
| Independent multiset candidates inspected | 1716 |
| Exact rational probability evaluations | 800 |

The independent domain enumeration uses every nondecreasing sequence of
group masks of length0–6, allowing larger repeated multiplicities before
capacity filtering. It produces exactly the same100 patterns. Completeness
follows because the three vertices have total capacity6, and any nonempty
group repeated three times violates some vertex capacity. Every source
vector's base-three index, group multiplicities and vertex-load verdict is
checked separately. There is no symmetry quotient or omitted admitted case.

For each pattern, the atlas retains all2^s sponsor selections, union masks,
exact costs and integer coefficients through degree6 of the exact expected
cost, SL1 quadratic envelope and their difference. A separate all-vertex-cover
oracle checks every subset cost. Independent convolution of all Bernoulli
subset weights checks the entire uniform polynomial, not only evaluations.
Five uniform probabilities0,1/8,1/3,1/2,1 and three heterogeneous vectors per
pattern check the arbitrary-probability formula and exact nonnegative gap
decomposition with rational arithmetic. The written indicator proof supplies
the all-probabilities result; finite checks are not extrapolated.

## Conclusions and preserved controls

For independent sponsor retention the exact mean is

    sum_v(1-product_(a:v in P_a)(1-p_a))-1+product_a(1-p_a).

Under vertex capacity2, uniform p gives Lp-n2 p^2-1+(1-p)^s. The exact
quadratic overpayment is a nonnegative overlap-multiplicity term plus the
expectation of binom(N,2)-N+1_(N>=1), where N is the retained sponsor count.
For fixed(s,L), the sharp local upper envelope replaces n2 by max(0,L-3).
The proof constructs a local witness for each of the19 feasible classes;
the atlas verifies every class, witness and polynomial domination identity.

At half retention the largest quadratic overpayment in this complete
capacity domain is111/64, at index1998: six singleton groups, two per vertex.
Its exact expected cost is81/64 versus quadratic3. This sharp finite maximum
is not claimed to be attained in a full arithmetic host.

Retained controls show the cubic correction3p^2-p^3 for three distinct
singleton requests; free duplicate requests to one vertex; the2p-p^2 cost
of repeated two-vertex groups; failure of the independent-product formula
under correlated retention; and failure of the capacity-two gap decomposition
when three sponsors share a vertex. A separate two-intersecting-edge component
with L_K=-333 keeps exact mean3/4 rather than envelope1 at half retention.
This preserves the role of nonpositive components instead of silently
replacing them by singleton costs. These are local/probability controls,
not full-host or universal-weighted counterexamples.

## Conditional ledger and limits

S4 derives the pointwise fixed-route cover bound and weighted identity
directly, then replaces each singleton's expected cost by its exact formula.
Its structural gamma=34 is counted once; all other component costs/credits
and designated tree long increments stay in the ledger. Existing rank-three
reserve substitutions still require retention probabilities at most1/2.
Component costs can be correlated through shared centers; no independence
between components is assumed. A chosen pool with a nonnegative resulting
right side is a certificate; host-wide existence is still open.

Local degree capacity alone is not a full-host linear/F7/hereditary or
arithmetic certificate. No actual new full host is asserted in this atlas.
The inherited original/independent proof CI preserves the historical28-point
t1,k0 regression and earlier higher-order/nonpositive controls. Numerical
ledger and both Phase XXVIII assignments remain open/unchanged.

## Reproduction and next bounded target

Python3.12.16, standard library only, assertions enabled:

```
python3 -I -B scripts/construct_rs0003_singleton_loss.py
python3 -I -B scripts/verify_rs0003_singleton_loss.py
```

Both inspected isolated default replays compare complete regenerated output
bytes with frozen JSONL, exit0 with empty stderr, and verify all source/proof/
input pins. Manifests retain executable/version/argv and raw/LF hashes.
Recording refuses to overwrite existing evidence. No installs, randomness,
network, external data or original script execution is needed for these two
commands. New CI pins the supplied proof and all three new executable files.

Atlas LF SHA256:81bfbc86d46c27550bae19eb8ae3ba7bb6adccacefd29c814a9578610211c21d.
Separate output LF SHA256:a467df87726d3d0986c5651a9ba64e11e1026b765d8097906dbde0dfde28d398.

Next: audit whether the sharper exact local term alone can certify a
capacity-only fixed-pool relaxation. The pinned prospective model has seven
singleton components, six candidate centers, three requested components
carrying atlas pattern1998 and four unrequested components. Evaluate its
uniform-retention ledger over the complete interval[0,1/2] with exact
polynomial certificates. This is an abstract routing-incidence/count model,
not a realizable full host; no sign verdict or no-pool theorem is supplied
here. Different pools/routes and all full-host constraints remain separate.
See next-ledger-gap-inputs.json for exact parameters and acceptance criteria.
