# Exact signed center interactions and a stronger sufficient criterion

The42 fixed physical cubes have already passed every mixed-square test. This audit determines their complete signed interaction polynomials,including centerwise cancellations. Nonnegative higher coefficients would explain supermodularity by a stronger condition,but that condition must be checked rather than assumed.

## MB1 - exact Boolean expansion and inversion

For a finite action set B and any integer-valued function f on its subsets,define
a_f(S)=sum_{U subset S}(-1)^(|S|-|U|)f(U).
Then f(X)=sum_{S subset X}a_f(S). Substitution gives the coefficient of f(U) as sum_{U subset S subset X}(-1)^(|S|-|U|)=(1-1)^(|X minus U|),which vanishes unless U=X. Uniqueness also follows from the triangular recurrence a_f(X)=f(X)-sum_{S proper subset X}a_f(S). Equivalently,f(X) is the unique multilinear polynomial sum_S a_f(S) product_{j in S}[j in X]. These identities have no independence or positivity premise.

Apply this to every actual THREE-pair recovered-center indicator r_t(X),and to the literal score F(X)=sum_t r_t(X)-c(X),with additive profile excess c(X)=c0+sum_j d_j[j in X]. Linearity gives a_F(S)=sum_t a_rt(S)-a_c(S). The cost coefficients are c0 at the empty set,d_j on singleton j,and0 at every degree>=2. Thus every higher score coefficient is exactly the sum of its center coefficients. A negative center coefficient may cancel with another center;aggregate signs cannot be inferred centerwise.

## MB2 - conditional positive-interaction criterion

For j,k absent from X,the Boolean expansion gives
Delta_k Delta_j F(X)=sum_{S subset X}a_F(S union{j,k}).
Consequently,nonnegative a_F(A) for every |A|>=2 suffice for all mixed squares to be nonnegative. CM2 then yields supermodularity and positive action guards. AR1-AR2 completion still needs separately established full-target reachability. The interaction condition is sufficient,not necessary:the abstract three-action score F=xy+xz+yz-xyz has pair coefficients+1 and cubic coefficient-1;every mixed square is1 when the remaining variable is0 and0 when it is1. It is supermodular despite the negative cubic coefficient. This abstract control is not a physical-host counterexample.

## MB3 - complete physical domain and signed witnesses

Use precisely the42 pinned raw mappings/source-target cubes,with100352 actual full-cover states. Rebuild all literal component covers,costs,all three residual pairs per named center,and retained off-domain centers as in HL1/CM1. No new minimum-cover or geometry search is performed. For every cube retain every coefficient row [cube,mask,score coefficient,one coefficient for each named center in recorded order],including zeros and all negative linear/higher entries. Check exact whole-cube inversion for all functions and the affine-cost/center identity at every coefficient.

Preserve all negative higher score masks,all negative higher center entries and cancellation masks,with complete sign/degree census. A mask specifies the entire signed-subset witness through MB1 and pinned actual state tables/profiles. Additionally display the first negative higher score coefficient and first negative higher center coefficient,if any,with every signed term and full physical cover;do not discard cancellations or confuse a negative higher coefficient with a negative mixed square. Compare the stronger criterion with the42 already certified-supermodular cubes without changing the prior result. Recheck all full paths and exact counts with independent subset DP.

The producer uses actual vertex/pair bitmasks and fast subset-difference/zeta transforms. The independent checker rebuilds whole vertex sets and derives every vector coefficient by direct signed-subset sums over exactly10983114 subset terms. It independently inverts every function by direct unsigned subset sums over the same domain,and uses predecessor DP. Only pin/execution/evidence I/O is shared. Producer fast transforms do not claim to execute the independent direct-sum domain. Both programs separately check the abstract nonnecessity control.

## MB4 - bounds and unresolved host-wide obligation

Caps per implementation:14 changed components,1million states/coefficient rows/DP states,30million direct signed-subset terms,10million optional square tests,1million optional family pairs and100000 optional permutations. A capped cube is explicitly unresolved with exact remaining coefficient/subset ranges. All assertions,source/proof/input pins,isolated argv/version/timestamps/exits/raw-LF evidence and failed preimages remain mandatory.

All42 cubes lie in positive-slack H101 (W2821). A coefficient representation or successful sufficient criterion does not prove arbitrary-host target/pool existence,compatibility or enough weighted credit. Compatible cost-accounted recovery reaching ceil((300tau(R)+300|T|-88n-53m)/300) under original host/center and any connected-minimal hypotheses stays OPEN. Actual disconnected H200 single-global-payment obstruction,type8 nonmatroid control,PR79/PR101 corrections and all earlier failures remain binding. Both assignments/global/prescribed/connected-minimal recovery/universal closure/sharp5/9 remain open. Coordinator proof/computation and a separate AI implementation are distinct from assigned High/Medium execution,independent human review,formal certification and latest-push approval. No universal bound is asserted.
