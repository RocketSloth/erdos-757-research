# Exact double-incidence profiles and a six-point conditional identity

Two exterior constraints can give a boundary point a saving of two, but they need not. Here we complete the literal30-occurrence audit and prove the exact four-state formula for two different six-point branches that cause all previously observed negative boundary weights. Larger branches with two components have correlated activation bits; they cannot choose their savings independently.

## DI1. Definitions and inherited dependencies

Use the finite piece/constraint ownership,global activation and exact signed gluing of [PR61 AC1–AC4](https://github.com/RocketSloth/erdos-757-research/blob/0e757449f2afc6cf0740cf4bcf90c94555e6ad55/audits/phase28-rs0003-all-T-core/PROOF.md). That proof distinguishes conditional general identities from finite arithmetic data. For boundary z,let F_b be the minimum unit-cover size with z banned/forced. Define m0=F0,m1=F1-1,epsilon=m0-m1. The subtraction removes the boundary charge once. Infeasible values are explicit,not finite arithmetic.

If several exterior components meet only at z,group them before applying the global identity. For a fixed global activation S,each component contributes its own message m_i(b). Restriction and union of covers give m(b)=sum_i m_i(b),hence epsilon=sum_i epsilon_i. Local activations in different components are projections of the same S. Maximizing their savings independently is not justified when they share center labels. This is a conditional additivity statement for explicit point/constraint maps,not arbitrary-host template exhaustion.

## DI2. Exact six-point branch (general conditional proof)

Let z,a,b,c,d,e be six distinct points,all with unit cover cost. Family A has always-active {z,b,c},x-demands {z,a},{d,e},and y-demands {a,b},{c,d}. Family B instead has always-active {z,d,e},x-demands {z,a},{b,c},and the same y-demands {a,b},{c,d}. There are no additional constraints,forced points or bans except the specified boundary state. Both families have the following profile.

| x | y | m0 | m1 | epsilon |
|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 3 | 1 | 2 |
| 0 | 1 | 2 | 2 | 0 |
| 1 | 1 | 3 | 2 | 1 |

For00,the residual triple needs one point when z is banned and none outside z when it is forced. For10,banning z leaves the three disjoint constraints {b,c},{a},{d,e} in either family,requiring exactly3;forcing z leaves one pair ({d,e} in A,{b,c} in B),requiring1. For01,banning z leaves the residual pair ({b,c} in A,{d,e} in B),{a,b},{c,d}. Their common intersection is empty and {b,d} covers them,so m0=2;forcing z leaves the disjoint pair constraints {a,b},{c,d},requiring2. For11,banning z forces a and leaves {b,c},{d,e},{c,d},whose intersection is empty and which have a2-cover {b,d};thus m0=3. Forcing z leaves both disjoint y-pairs and the remaining x-pair;{b,d} covers all three,so m1=2. These lower and upper bounds prove all cases for both families.

Equivalently,on Boolean x,y,

    m0 = 1+2x+y-xy,
    m1 = x+2y-xy,
    epsilon = 1+x-y.

Thus epsilon=2 exactly for x=1,y=0. The negative core boundary weight is then1-epsilon=-1. These formulas hold for the two stated constraint families,including relabelings with checked exact bijections. They are not activation-preserving isomorphic:the x-pair incident to z identifies a,the y-pair containing a identifies b,and b belongs to the residual triple in A but not B. Equal conditional profiles do not imply equal labeled templates. The pair constraints encode active attachment demands;the statement is not a standalone arithmetic-host realization claim.

The first producer attempt incorrectly tried to match every six-point branch to family A. Its assertion rejected tid21/boundary29:the residual is {29,98,99},rather than a triple containing the y-neighbor96 of the forced endpoint95. The failed source,proof,exact command/version/log/exit and hashes are preserved under attempt1-sources and the attempt1 evidence. The corrected implementation checks an explicit complete bijection to A or B for each occurrence;it does not force a false relabeling. Family A occurs five times and B five times in this finite source.

## DI3. Complete Boolean profile representation

For k named Boolean activations,any finite integer-valued table f(M),M subset of {1,...,k},has a unique multilinear representation

    f(M)=sum_{A subset M} c(A),
    c(A)=sum_{B subset A} (-1)^(|A|-|B|) f(B).

Substitution cancels every term with B strictly below M by the alternating subset sum (1-1)^r;the surviving coefficient of f(M) is1. Uniqueness also follows recursively from c(M)=f(M)-sum_{A proper subset M}c(A). This is elementary finite Boolean inversion,not a novelty claim. It describes the complete named activation table,not extra arithmetic parameter values or a universal recovery inequality.

The producer uses repeated finite differences to compute coefficients. The independent verifier computes the signed subset sums directly and evaluates each polynomial at every Boolean mask. Integer coefficients,explicit variable labels and all terms are retained. Component formulas are evaluated at consistent projections of the global activation,with the boundary counted once.

## DI4. Exact finite domain and verification

Input is PR61's next-double-incidence-inputs.json,LF053c99191cc298f511d41adb7755f0e73cf23b3254e5eddc6f9d82af928827c7. Six immutable source/proof/code pins are checked. The inherited root inventory was independently reconstructed and checked in PR61;this audit retains it as a named dependency. It freshly rebuilds every affected exterior from the original residual triples and literal attachment pairs:components after deleting the core versus separate boundary-rooted searches. It measures potential incidence from actual constraints and verifies exactly30 d2 occurrences across20 roots,including repeated components sharing z.

For each occurrence,the producer enumerates every point subset of the whole branch and each constituent exterior component,including the boundary,retaining the least feasible cover for both boundary states and every local activation mask. The independent verifier instead solves each forced/banned state by vertex include/exclude recursion with singleton propagation,infeasible empty constraints and explicit covers. No mathematical helper is imported between them. Exact counts and formulas are in REPORT.md,summary.json and certificates.jsonl.

Every six-point occurrence is matched bijectively to DI2 family A or B with exact equality of all residual/demand constraints and activation labels;the four formulas are checked independently. For the other occurrences,the component message sums and complete Boolean coefficient tables are checked,so any claimed exclusion of epsilon2 covers the whole local activation domain. No unverified symmetry quotient is used.

Every512-mask global activation table is projected onto each affected branch support. All15360 affected message references are compared with PR61,and their replacements are reconciled through all23040 source costs using the already verified core unit minima and unaffected one-incidence messages. This reconciliation does not claim a new independent solution of every whole-host minimum;the inherited all45-T verifiers remain in CI. The1280 negative cases,L1 and unsigned overestimate1 must be recovered. The global omitted-center credit is counted once.

## DI5. Geometry and claim limits

An unchanged inspected pinned geometry verifier is freshly replayed with dated argv/executable/version/exit and raw/LF source/log hashes. It checks4082925 quadruples,exact61 AP edges,true maximumD3=9,full tau31/original residual26. Coordinates LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 remain fixed. Only5050 unequal-index pair sums are checked;the full host is not asserted Sidon. The branch pieces are mixed constraints inside the already-realized101-point host.

All45-T baseline25..28/k3..6 multiplicities20/16/7/2,saved72 zero masks,actual exchange/triple failures,oldR0/R+,every routed/isolate/nonpositive cost,known-optimum dependence,294/42 geometry/9570-600 choices and earlier failures are preserved. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra retain separate statuses. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed extension and sharp5/9 stay open.

Classification: general conditional six-point/component/Boolean identities plus complete finite source-branch evidence and separate AI implementations,pending distinct scientific/human/formal review. Existing coordinator proof/audit only;assigned execution unattested,access/dispatch hold unchanged. No extra worker/model/spending,access retry/bypass,own approval,merge or later phase. Next seek a precise structural message criterion beyond these finite branches;do not mistake a complete named Boolean table for arbitrary-host template exhaustion.
