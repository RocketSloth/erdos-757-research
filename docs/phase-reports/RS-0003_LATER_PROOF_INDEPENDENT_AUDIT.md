# Independent audit — forced covers, spoke forcing and short loss

The three later RS0003 verifiers reproduce at the exact submitted revision.
A separate implementation agrees on all small-component forced costs, every
reachable tree Hall state and marginal, the three integer hosts and the fixed
route expectations. The stated cost identities and conditional retention
arguments check out. They do not prove that every host admits a sufficiently
good routed pool. This is AI proof/computational audit, not human review,
formal certification, assignment completion or a new universal density result.

## Pin and inspected sources

Research source: PR13 `1d760097bc64a31928a030d7f1025eeaa0657998`, on accepted
base `7ff8dae06904443f896085ba1aa87e5ef28cc8cf`. Audit scope is FC1–FC4,
SF1–SF4 and SL1–SL4 in the three preserved author handoffs. Original proof
texts and failed constructions are unchanged. Prior PR14 audits the initial
joint-cover submission only; it did not already attest these later proofs.

The coordinator read all three changed executable sources and all three
handoffs before execution. Source pins and the two literal-input dependencies
were checked. `short_loss` compiles only the inspected, hash-pinned local spoke
helper with a non-main name; `forced_cover` extracts only pinned coordinate
literals by AST. No network, installs, random draws, floating point or source
writes are involved.

```text
python -I -B scripts/verify_rs0003_forced_cover.py
python -I -B scripts/verify_rs0003_spoke_forcing.py
python -I -B scripts/verify_rs0003_short_loss.py
```

All three runs pass on Python3.12.16 AMD64 with assertions enabled, exit0,
empty stderr, and LF stdout matching the author's published hashes. Exact
commands, source/input bytes, runtime version, durations, exits and raw/LF
digests are retained in `audits/phase28-rs0003-proof-independent/`.

The source PR's existing three required CI jobs were baseline checks; their
green status alone did not run these new verifiers. This audit adds a dedicated
job that pins the consumed source bytes, runs all three and compares their
complete outputs, then runs the separate checker below.

## FC1–FC3 proof review

For a finite coverable hypergraph of maximum vertex degree two, assign every
edge to one of its covering vertices. Vertices assigned two edges give
disjoint pairs in the edge dual, proving `tau=m-nu`. Conversely a dual matching
supplies one cover vertex per pair and one per unmatched edge. For forced
vertices A, remove the edges already hit, add |A| to the remaining optimum,
and subtract the original optimum. This gives exactly

```text
e(A)=|A|-|D(A)|+nu(G)-nu(G-D(A)).
```

Isolates contribute their forced cardinality. Sign of L is irrelevant. Without
the degree-two assumption only the forced-cover deletion identity is retained;
the matching shortcut is not extended to arbitrary residual degree.

For the saturated incidence tree, original connector neighborhoods satisfy
`|N(S)|=2|S|+c(S)`. Hall deficiency after the hit blocks/connectors are removed
then gives the duplicate-block term plus the maximum remaining connector
defect. Disconnected witness stars split additively, so any minimal layer-one
failure contains either a repeated-block pair or a connected Hall witness
using at most r+2 requested vertices. The chain's leaf requests attain that
bound in every rank: proper connector intervals see too few global leaves to
violate Hall, and removing any one full-chain leaf request removes the only
remaining violation. This general proof concerns the defined incidence model,
not arbitrary residuals with the same vertex count.

FC3's binary layers encode every integer excess threshold exactly. Each
requested-port assignment extends to component covers, and each host cover
supplies a feasible assignment by recording its covered ports and omitted
centers. The two directions prove equality of the optimum with k, including
isolates and nonpositive components. This is an exact formulation, not an
efficient universal certificate or a new lower bound on k.

## SF1–SF3 proof review

In rank at most four, the connected connector projection is a path, star, or
triangle with a pendant vertex in the four-connector case. Multiple witness
blocks that would create another shape would create an incidence cycle, and
a common block cannot support four connectors. Removing an appropriate one
connector makes every remaining projection part have size at most two. The
defect drops by at most one. This proves the full-minus-short bound for all
loads, including positive short costs; it is not merely a first-layer claim.

A positive nonshort connected defect on s connectors needs at least s+2 hit
blocks, hence distinct requests. With actual one-endpoint-per-spoke routing,
the disjoint component unions contain at most3|U| requests. Thus
`5h5+6h6<=3|U|`, and each affected component contributes exactly one lost unit.
This step cannot be applied to arbitrary extraneous requested ports.

The one-vertex separator decomposition of the gadgets is valid. Their12
private residual triples cost exactly12 for any seed-cover decision: choose a
private spoke endpoint inside its own residual triple as needed. Enumerating
the ten-point seed gives non-root profile(15,14) for the direct cover and
for omission of all three local centers, and(14,14) for every proper omitted
subset. The chain has a minimum cover for every exact root-membership pattern
except the full set, which has cost exactly one more. This independently
proves tau_H=tau_R+1, full-omission excess1 and every proper-omission excess0.
The five-/six-port examples therefore attain the truncation error in actual
hosts, with positive weighted slack. They are not weighted counterexamples.

## SL1–SL3 proof review

The short cost is normalized, monotone and unit-marginal. When a new vertex
hits a connector, removing that connector from a maximizing short set
preserves shortness and drops the defect by at most one. If its block was
previously unhit, losing that unhit neighbor offsets the connector deletion;
if already hit, the duplicate term pays the possible drop. Both cases give
a marginal in{0,1}.

For any such cost and sponsor groups, choose a selected sponsor maximizing
`d_a=|P_a|-c(P_a)`. Each other group's new vertices cost at most
`i_b+max(0,d_b-|P_a intersection P_b|)=i_b+j_ab`. Adding the other nonnegative
pair terms proves the envelope. Taking expectations under independent sponsor
retention gives pI+p^2J, even though the same sponsor can touch several
components. This is a conservative exposure bound, not a sum of actual pair
costs; a rank-one three-request blocker still has zero pair costs.

For rank-three trees, a long gap implies no connector is hit and all leaf
blocks are hit. Each leaf's two private vertices have at most four candidate
sponsors in a subcubic host. A sponsor belongs to at most three leaf sets.
If a leaf set has at most three sponsors, its half-retention hit probability
is at most7/8. Otherwise any five four-element sets have total pairwise
overlap at most20, so a pair overlaps in at most two sponsors. The probability
of hitting both is at most57/64. Coupling to uniform half retention applies
to these increasing leaf-hit events, not to the potentially nonmonotone gap
event itself. Hence the stated bound holds for fixed routes with each p_a<=1/2.

The ledger identity is `2W=sum(gamma_K)-106t+600k`. Averaging the exact route
score subtracts each short cost and each long gap once. Therefore the reserve
is `556-600*(57/64)=173/8` at rank3 and at least130 at rank4. The same full
component credit is never retained again after paying the long debit. The
quadratic optimizer clipped to[0,1/2] is correct. Existence of a pool meeting
the resulting sufficient criterion remains unproved, as the source states;
nonpositive costs and credits must remain exact in mixed use.

## Separate implementation and coverage

```text
python -I -B scripts/independent_rs0003_proof_checks.py audits/phase28-rs0003-proof-independent
```

This checker imports no submission algorithm. It compares pinned captured
records after independently computing:

- All16,682 forced subsets on CORE8, EXT14, a single edge, two intersecting
  edges and an isolate. It enumerates covers and their submasks, and enumerates
  edge-dual matchings as edge subsets. All costs and layer/size counts agree.
- All20,545 reachable Hall-mask states and519,840 one-vertex transitions on
  the eight trees. Reachability is derived directly: the union of all points
  allowed by the hit-connector mask inside hit blocks must hit every declared
  block and connector. Removing the added vertex gives the transition test.
  This avoids the source's block-subset reachability DP. An independent
  augmenting-path matching gives the full defect; all gap and marginal counts
  agree. The general blocker-completeness argument is proof-reviewed; the
  separate code does not enumerate all2^27 loads or re-count every tree blocker.
- The144-,246-,297-point hosts from explicit seed/leaf/gluing data. It checks
  all7,260,664 coordinate triples, all distinct pair sums, exact AP edges,
  unique midpoints, connectedness, degrees, selected-center independence,
  linearity and full-host F7 stars. The reviewed weak-Sidon/linear-AP argument
  establishes the four-point condition; injective midpoints establish heredity.
  It does not claim brute-force enumeration of every four-set on these hosts.
- Every minimum-chain root pattern, an explicit cost-one full-root extension,
  all seed omission/root profiles, and the resulting host cover values.
  Actual spoke choices give component sponsor groups. Literal local retention
  subsets reproduce four routes at five exact rational probabilities, the
  reserve fractions and the exact3/4 nonpositive control.

The separate run passes with exit0 and empty stderr. Source LF SHA256
`03c08c5fc203741e6f6e39569f0dc15fdbdff9b769da28ad52c4f873163de795`;
stdout LF SHA256
`e9d5458657fd6bc376c578a70ec5affb03e66328001d30490e9f639f82fcdabf`.
All exact commands, version and raw/LF evidence accompany this report.

## Disposition and continuation

No blocking mathematical defect was found in FC1–FC4, SF1–SF4 or SL1–SL4 at
this pin under the qualifications above. The original source's general,
conditional and finite claims remain distinct; no human/formal promotion.
Next RS0003 work is a host-wide method selecting a routed pool with enough
`|U0|-I` and sufficiently small J, or a sharper exact higher-order loss, in the
low-slack regime. Preserve nonpositive costs and the28-point regression.
The universal weighted inequality, unrestricted mixed closure and5/9 remain
open. The earlier worker-status access approval remains pending and was not
retried or re-requested; this repository audit completed independently.
