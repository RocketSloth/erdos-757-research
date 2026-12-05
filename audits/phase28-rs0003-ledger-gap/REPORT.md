# Exact fixed-pool interval and alignment audit

The pinned abstract ledger is at most-188 for every uniform retention
probability p in[0,1/2]. Two exact rational Bernstein cells prove the entire
interval bound. A further scoped optimization shows why this does not imply
all pools fail: the same local pattern can have optimized half-probability
box values-98,52 or202 depending on cross-component sponsor alignment.
The result is proof supplied/AI checks, pending distinct review; no actual
full host, weighted counterexample, new universal bound or human/formal
certification is asserted.

Self-contained proof L1–L3: [PROOF.md](PROOF.md).
Research source:1d760097bc64a31928a030d7f1025eeaa0657998.
Evidence/branch base:28188a17755208ac633e9f8ab1e5371537c1b7cf (PR34).
The previous prospective input is preserved unchanged. Source/model/proof/
atlas pins are checked before execution, with no original mathematical
algorithm imports and no shared new mathematics between producer/checker.

## Exact interval result

The count relaxation has c7 singleton components, original t6 and candidate
pool6. Three components each carry six single-vertex sponsor requests,
two per vertex; the remaining four have no requests. Unchosen endpoints,
full hyperedges, F7/hereditary hypotheses and AP coordinates were unspecified.

Original t stays6. The exact uniform ledger is

    B(p)=-398+600[6p-3Phi6(p)],
    Phi6=6p-3p^2-1+(1-p)^6,
    B=-398+1800f, f=1-4p+3p^2-(1-p)^6.

For g=1/8-f, degree6 Bernstein coefficients on[0,1/4] and[1/4,1/2]
are all positive, with common lower bound1/120. Exact coefficient identities
give f<=7/60, hence B<=-188. This is a conservative certificate, not a
computed tight maximum. The initial single-cell certificate is retained as
inconclusive because it had negative coefficients; those coefficients do
not refute g's positivity. A shifted negative polynomial is also retained
as a failure control. No floating point arithmetic or sample-only sign
inference is used.

## Unequal-retention and subpool scope check

The uniform model did not specify which global sponsors share a vertex in
each requested component. For unequal probabilities, this alignment matters.
Each local alignment is a perfect matching of six sponsors. After an explicit
simultaneous relabeling fixes the first matching to01,23,45, there are225
ordered choices of the other two matchings. Permuting a component's vertex
labels leaves its cost invariant. This is a complete normalized domain,
not a new graph-isomorphism census or full-host feasibility classification.

The objective is multiaffine in the six retention probabilities, so its
maximum on[0,1/2]^6 occurs at a corner. At a corner, zero probabilities
remove candidates from the retained pool without changing original t6.
If m is the greatest multiplicity of a pair among the three matchings,
the proof derives maximum ledger -398+150(1+m), attained by retaining that
pair at1/2 and the other four candidates at0.

| m | Normalized alignments | Maximum ledger |
|---:|---:|---:|
| 1 | 32 | -98 |
| 2 | 168 | 52 |
| 3 | 25 | 202 |

The producer uses exact corner formulas; the independent checker enumerates
all vertex covers of each singleton, all14,400 deterministic sponsor-subset
costs, and all14,400 corner expectations by literal subset averaging. It
constructs the15 matchings independently from455 edge triples and checks
all225 alignment records/maximizers. Another675 noncorner rational vectors
agree with the box upper bound as controls; the multiaffine proof, not those
finite probes, establishes the full interior statement.

The polynomial checker expands each supplied Bernstein basis directly and
composes the original power polynomial by repeated multiplication, rather
than using the producer's conversion formula. It verifies exact interval
coverage, every identity/coefficient and all bounds. Shared code is I/O only;
no producer, submitted solver or prior mathematical helper is imported.

## A useful outside-box control and the next direction

Even type m1 is not an all-route or unrestricted-probability obstruction.
In this pure singleton model, retaining just one candidate deterministically
(probability1) requests one vertex in each of three different residual
triples. It has zero excess cost and saving1. Its ledger is therefore

    -398+600=202.

If an actual host realizes these counts and requests, this particular
deterministic route alone proves2W>=202, hence W>=101. This follows directly
from the pinned exact singleton/fixed-route proof and the singleton subset
costs checked here. No new actual H is asserted. A negative ledger lower
bound also never proves W<0. The type-m1 box failure concerns only these
fixed requests and probabilities at most1/2; other routes/pools and
probability ranges remain separate.

A full realization of this pure model would therefore satisfy the weighted
inequality by that deterministic route. The immediate next bounded proof/audit
is a hybrid deterministic/
random fixed pool in genuinely mixed residuals. Derive exact costs with
preloaded deterministic requests and determine precisely when the existing
rank-three57/64 reserve can still be used; otherwise retain exact gap costs.
Do not extend a p_a<=1/2 lemma to deterministic sponsors by assumption.
The actual rank-three spoke-forcing source is a required failure/control
case. next-hybrid-ledger-inputs.json pins this prospective target. Host
realizability of type-m1 count models remains a separate question, not
needed for the interval/alignment theorem and not settled here.

## Reproduction and evidence

Python3.12.16, standard library, assertions enabled:

```
python3 -I -B scripts/construct_rs0003_ledger_gap.py
python3 -I -B scripts/verify_rs0003_ledger_gap.py
```

Both inspected isolated default replays compare complete regenerated bytes
with frozen output, exit0/empty stderr, and check exact input/proof/source
pins. Recording refuses to overwrite prior evidence. Manifests retain full
executable/version/argv and raw/LF hashes. No installs, randomness, network
or remote scripts. New CI pins the supplied proof and all three executables;
inherited source/independent/28-point and singleton regressions are unchanged.

Proof LF SHA256:f949ce2f39636124cfb398af629e4b435bc63155b4e9ef9ee607d6c724b9bf42.
Certificates LF SHA256:bd3394e79d1fe05d074113ab4e10baabde3a4c50bf4c41b7aeb2d2351c0b0ebd.
Separate output LF SHA256:b2f930453bb2ea82457983ebb196a95d55062307249beccc4935f89e2e05638b.

Both assignments, global recovery, all scientific review gates and the
universal numerical ledger remain open/unchanged. Existing coordinator
proof/audit only; specific worker-access/extra-dispatch hold unchanged with
no retry/substitution/new worker/spending, approval, merge, outside contact
or later phase.
