# Affine gluing proof and scoped E15 equality families

A self-contained integer-polynomial proof discharges the gluing candidate.
For finite integer blocks A_j in[1,M], B=4M+6 and
f_j(x)=B^(2j)(B+x), the tagged images are disjoint and their AP hypergraph is
exactly the disjoint union of the original AP graphs. The union is(4,5) iff
each block is(4,5). Applied to verified atoms, this supplies arithmetic E15
equality families for every nonnegative(r,a,e),not all zero, at y=z=0.

Classification: proof supplied, AI proof/checking work, pending distinct review.
No novelty/priority, human/formal certification, new universal density bound,
joint-recovery theorem or solved-conjecture claim is made. Full reasoning is
in PROOF.md; the finite experiments below support the audit and are not the
proof for arbitrary M or arbitrarily many blocks.

## Proof scope and key audit points

Represent a tagged point by P_(j,x)=T_j+x L_j in independent variables. Every
coordinate collision or signed comparison of two distances has integer
coefficient l1 norm<=C=4M+4. Every relevant comparison is a nonzero form unless
both distance pairs are internal to the same block or the unordered point
pairs are identical. This includes comparisons sharing an endpoint. The proof
classifies internal/internal,cross/internal and cross/cross cases explicitly.

Substitute L_j=B^(2j),T_j=B^(2j+1). Distinct exponents and B=C+2 make the greatest
nonzero integer coefficient dominate every lower term. Cross distance
coincidences are therefore excluded while internal repetitions/APs are retained.
In a3+1 four-point split, two or more internal distances plus three distinct
cross distances give at least five; the other mixed splits give six. This
addresses the AP-triple case rather than assuming all local distances differ.
PROOF.md also proves exact AP preservation and the converse for bad local fours.

The family proof uses PR30's verified tree+center,CORE8-pair+center,EXT14-pair
and bare CORE8 atoms. For a=2p+epsilon,epsilon in{0,1}, take r,p,e,epsilon copies
respectively. Exact AP disjointness, closure of the host hypotheses and
additivity of minimum covers give

    b=t=r+p+2e, y=z=0,
    n=10r+17p+16e+8epsilon, m=7r+13p+14e+5epsilon,
    tauR=3r+6p+5e+3epsilon, tauH=4r+7p+6e+3epsilon, k=e.

Thus b=r+floor(a/2)+2e attains the scoped E15 expression parameterwise on this
slice. Families are generally disconnected; positive y/z and connected-host
sharpness remain separate. Weighted slack is51r+85p+350e+69epsilon>0, so no
weighted counterexample or universal numerical improvement follows.

## Exact adversarial finite checks

The checker imports no constructor or submitted mathematical solver. For each
M=1,...,8 it exhausts the universe{(j,x):j=0,...,3,x=1,...,M}:

- Every coordinate pair and every proper signed comparison of two distinct
  point pairs, including overlapping endpoints. In total513,144 signed forms
  are nonzero, meet the coefficient bound and evaluate to the directly computed
  signed difference. The maximum l1 norm4M+4 is attained in each domain.
- Every four-subset,74,292 total, with exact counts for the4,3+1,2+2,2+1+1 and
  1+1+1+1 block partitions. Mixed fours satisfy(4,5), while264 bad intrablock
  fours remain bad as required by the iff statement.
- Exact full AP graphs, confirming that all local APs and no mixed APs occur.

The complete finite domains/counts are explicit in code and retained logs.
These checks do not replace the written uniform coefficient argument.

Two negative controls preserve failed weaker claims. Merely translating two
AP triples far apart, {1,2,3} and{101,102,103}, leaves bad four{1,2,101,102}
with only four distances. A bad local four{1,2,3,4} retains three distances
after affine transformation. Translation alone is insufficient, and gluing
does not repair a bad local block.

## Verified atoms and actual family coordinates

All four atoms are re-extracted from the frozen PR30 integer witness and
normalized to start at1. The separate checker validates literal AP edges,
integer geometry, all host hypotheses and complete minimum-cover enumeration.
It proves every atomic selected center individually obstructed and verifies
maximality among degree-three selected sets. The bare CORE8 has maximum degree2.

Thirteen named(r,a,e) instances are constructed with the explicit formula,
including repeated atoms, odd/even a, zero parameter entries and mixtures:

    (1,0,0),(0,2,0),(0,0,1),(0,1,0),(1,2,1),
    (2,0,0),(0,4,0),(0,0,2),(1,3,1),(2,3,1),
    (1,1,1),(0,3,2),(2,4,2).

Full positive integer coordinates/edges/middles/T are saved, up to86 points.
Separate direct geometry checks3,551,767 four-subsets over those instances,
exact AP/pair-sum/midpoint equality and all component maps. Exact atomic minima
and the verified AP partition give componentwise exact family cover numbers;
explicit minimum H/R covers and every formula/count/k/slack are retained. The
proof establishes the arbitrary-parameter family; these13 examples are tests.

## Reproduction and attribution

Source statement817c171f and verified witness/evidence base PR30
7e7561f0eace1cde3127a71eafd4b16c6c445d79 are frozen. Four base inputs plus the
construction log are SHA-pinned before use. Prior independent hereditary/cover
library reuse is explicit; new shared code is CLI/evidence I/O only. This is
existing coordinator proof/audit work, not resumed assigned desktop/model
execution or another independent team. All historical artifacts remain intact.

Python3.12.16 standard library, assertions enabled, no packages installed:

```sh
python3 -I -B scripts/construct_rs0004_gluing.py
python3 -I -B scripts/verify_rs0004_gluing.py
```

Both default replays exit0/empty stderr and compare complete golden output.
Actual interpreter/version/argv/exits and source/input/stdout/stderr raw+LF
hashes are retained in manifests. CI pins the proof and all three new sources
before both stages; inherited mathematical verifiers remain separate.

|Artifact|SHA256 of LF bytes|
|---|---|
|Written proof|2c7a6ba44b762b9c570da71c7ad3d1668cfbbcb526d383b7078e72ed22b8b8d7|
|Input pins|84f740cf0fba5a65f18a775b0aab6b66bceaa4e54f35c130cbedfe4262b8ebff|
|Constructor|c5ab3f1b1b75f00816ead3e19cfa052c328672c1d5dcd7b2745350a22f22ad8d|
|Construction stdout|60d99c246e5c4d5fb5924644542a0b1c6f94e3ceb9f90a3f0b5fbe5a5209f5f1|
|Separate checker|9b8b4fcab1dc83a963710a9b4549ff636223700f2123cad095dafb21bb4633a8|
|Separate stdout|6dcd198be952beac10e73947c66232375ac8c1ed29cee214aa1bf7b19e0c96c1|

## Next bounded interface audit

Test the refined E15 z>0 slice using one internal center on each of two EXT14s
and one cross EXT14-EXT14 center (roles I-E-I). Target(n,m,t)=(31,25,3),
(r,a,e,y,z,b)=(0,0,2,0,1,3) is unverified. From frozen817c171f direct.jsonl
record0 and mixed.jsonl record1, recheck the expected48 internal and4 cross
single-center survivors, then enumerate all48*48*4=9216 labeled triples with
fixed center labels28,29,30. Verify degree/linearity, full F7, hereditary and
individual obstructions before arithmetic. Preserve exact finite census,
actual integer certificates or rigorously scoped exclusions, and every cutoff
as undecided. Pairwise compatibility and this disjoint gluing lemma do not
certify a shared-EXT14 three-center host. No positive-z equality is claimed here.

Stored table coverage1024 integer/200 excluded among1224 admitted instances and
the universal numerical ledger remain unchanged. Both assignments, general
global recovery and scientific review gates remain open. The specific worker-
status access/dispatch hold remains unchanged; no retry/bypass, repeated alert,
additional worker/model/spending, own approval, automatic merge, outside contact
or unauthorized later phase.
