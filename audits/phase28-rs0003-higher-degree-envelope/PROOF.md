# An exact forcing/matching envelope beyond point degree two

The pair-cover matching formula can overcount when one point covers three constraints. An exact envelope repairs this by considering which high-degree points are selected. The proof uses pair-cover upper bounds and low-degree selected-point assignments;it never assumes the residual family has degree at most two. The enumeration may be exponential and does not establish the project's universal recovery bound.

## HE1. Finite unit-cover envelope (general proof)

Let H=(V,E) be a finite constraint family with every constraint nonempty and every point cost1. Empty E and isolated points are allowed. Let m=|E|,let J have one graph vertex per constraint and adjacency for a shared point,and let Q={v:degree_H(v)>=3}. For F subset Q,write B(F)={e:e intersects F},as constraint indices/graph vertices. Then

    tau(H)=min_{F subset Q} Phi_H(F),
    Phi_H(F)=|F|+m-|B(F)|-nu(J-B(F)).

For every F,a matching in J-B(F) yields a cover of the untouched constraints by choosing one shared point per matched pair and one point per unmatched constraint. This uses at most m-|B(F)|-nu(J-B(F)) points,even at higher degrees. Adjoining F gives a feasible cover,so tau(H)<=Phi_H(F) for every candidate. Duplicate choices may reduce the constructed cover size;the expression is an upper bound,not necessarily the forced optimum for that F.

Conversely,take an optimal cover C and choose F=C intersect Q. Every untouched constraint meets C minus F. All points in C minus F had original degree at most two,although other unselected points in the residual may still have higher degree. Assign each untouched constraint to a point of C minus F that meets it. If k selected points receive assignments,with p assigned two constraints and s assigned one,then m-|B(F)|=s+2p and k=s+p<=|C minus F|. The paired assignments give a matching in the full J-B(F),so nu(J-B(F))>=p>=m-|B(F)|-|C minus F|. Therefore Phi_H(F)<=|F|+|C minus F|=tau(H). Together with the first inequality,this proves equality.

The crucial degree bound is on the selected points C minus F in this argument,not on every point in the residual. No unselected high-degree point is banned. B(F) is a union and repeated hit constraints are counted once;F is a set and shared forced points are charged once. Empty Q has its unique empty subset. The formula permits arbitrary finite degrees and constraint sizes,but has no polynomial-time assertion:there are2^|Q| candidates and the supplied matching recursions are exact finite searches.

## HE2. External forcing and exact pair-gap correction (general proof)

For an arbitrary forced set R subset V,delete its hit constraints B(R) and its selected points to form H_R. The [PR56 AF1 forced-cover identity](https://github.com/RocketSloth/erdos-757-research/blob/9eddbf12d80aa8452bc63d8812eb3def48323781/audits/phase28-rs0003-arbitrary-forcing/PROOF.md) gives tau(H;R)=|R|+tau(H_R). Apply HE1 to this residual,defining Q from its degrees. This includes forced isolates and overlapping/twin choices. The inherited matching/choice-envelope arguments are acknowledged;no novelty or exhaustive literature claim is made.

For any finite nonempty-constraint family G,define

    gap(G)=|E(G)|-nu(J_G)-tau(G)>=0.

Nonnegativity follows from the pair-cover upper construction,without a degree restriction. Since J_{H_R} is exactly J-B(R),substitution into AF1 gives the exact identity

    tau(H;R)-tau(H)
      = |R|-|B(R)|+nu(J)-nu(J-B(R))+gap(H)-gap(H_R).

The degree-two formula is recovered when both gaps vanish. Finite higher-degree equality of two gaps does not imply they vanish on every residual of every host. This algebra identity by itself is not a lower bound on the project's global recovery credit.

## HE3. Necessary countercontrol

For E={{0,1},{0,2},{0,3}},Q={0},J is a triangle and nu1. F empty gives Phi2;F={0} gives Phi1 and the exact cover{0}. With external R={0},H_R is empty,tau(H;R)=tau(H)=1,gap(H)=1,gap(H_R)=0. The uncorrected excess-1 is repaired to0. This is an auxiliary unit-constraint control,not an arithmetic/source-host realization. Nonempty constraints and no extra bans are hypotheses;an empty constraint would be infeasible and is outside this finite-cover formula.

## HE4. Complete finite verification

Input is PR64's next-higher-degree-envelope-inputs.json,LF5da24939cec4c4f1d9521c4846f39df4c492c3935c5fb41fac0b2525675d8aa5,with six immutable pins. The source domain is all589 higher-degree local E0 states and their14666 single-point forced residuals. Each residual recomputes degrees/Q and checks every subset,with exact R/B/J/matching/value/cover maps. The expected source multiplicity census is2168 base and47512 forced-residual candidates. All original source minima and forced costs are checked;their zero gaps remain finite evidence,not a new unconditional pair-cover theorem.

The adversarial domain is every labeled simple family of2/3-point constraints on0..4 named points,including the empty family,and every forced subset R of the named point set. There is no degree or linearity filter and no symmetry quotient. Completeness:for n points,all2^(C(n,2)+C(n,3)) edge families and all2^n forced sets are included. Named isolated points remain in the forced-set domain. The independent implementation reconstructs this domain by a separate binary include/exclude traversal.

Identical unforced residual edge families are cataloged once;case records retain the named domain,original family,external R and source/label correspondence. This is exact equality reuse,not an unverified isomorphism quotient. The producer enumerates Q subsets by bit masks and computes maximum matchings by graph-vertex subset recursion;the checker independently enumerates subsets recursively and computes matchings by graph-edge include/exclude. Every optimal matching is checked for adjacency/disjoint endpoints. Complete recurrences supply the corresponding upper bounds. Generic cover minima are independently checked by shortest-edge branching versus vertex include/exclude;small-case producer covers are also exhaustively enumerated on all named points. Each candidate has an explicit forced pair-cover upper witness,and the minimum candidate has an exact minimum-cover witness. All gap identities are checked with exact integers.

Scientific classifications remain separate:HE1/HE2 are self-contained general finite unit-cover proofs;the source/adversarial censuses are finite evidence with separate AI implementations;independent human review and formal certification remain pending. All2510 prior matching states,1921 degree-theorem states versus589 finite-only original pair identities,380 one-incidence components,d2 A/B records and inherited23040 global costs remain preserved. No fresh whole-host minimization is claimed by this local envelope audit.

## HE5. Geometry and open research

An unchanged inspected pinned geometry verifier is freshly replayed with dated argv/executable/version/exit/raw+LF source/log hashes. It checks4082925 quadruples,exact61 AP edges,true maximumD3=9,full tau31/original residual26. Coordinates LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 remain fixed. Only5050 unequal-index pair sums are checked;the full host is not asserted Sidon. Source E0 families are mixed constraints inside the existing101-point host,not new standalone arithmetic hosts.

All1280 L1 cases,all45-T baseline25..28/k3..6 multiplicities20/16/7/2,saved72 zeros,actual exchange/triple failures,oldR0/R+,every routed/isolate/nonpositive cost,known-optimum dependence,294/42 geometry/9570-600 choices and earlier failures remain preserved. Historical9/17,unreproduced9001/17000,conditional252/475 and conditional Lean algebra retain separate statuses. Both assignments,universal300tau<=88n+53m,global mixed recovery,prescribed extension and sharp5/9 stay open. No arbitrary-host template exhaustion,global density improvement or solution follows from an exact but potentially exponential cover identity.

Existing coordinator proof/audit only;assigned execution unattested,access/dispatch hold unchanged. No extra worker/model/spending,access retry/bypass,own approval,merge or later phase. Exact proofs/evidence are supplied for distinct scientific/human/formal review under the standing scope-limited publication permission.
