# The dual paid10 kernel survives when the paid port moves into the large core

Both types14 and39 recover the actual pair{11,21} with one extra residual-cover vertex10. In type14,10 lies in a five-vertex component;in type39 it lies in the25-vertex core. The same conditional kernel still applies,but only after changing a minimum cover of the neighboring path from{31,53} to{30,55}. Adding10 to the original saved baseline without that change fails an actual attachment pair.

## DK1: checked dual substitution into CK1

Use the pinned CK1 lemma with(x,y,u,v,w,p,q)=(11,21,9,10,7,31,30). Center11 activates{9,10},{22,34},{23,37};center21 activates{4,29},{7,30},{10,31}. For each residual,we check anew that no minimum cover contains9,10,7,and that the path component containing31,30 has no minimum containing both. We also construct a compatible baseline minimum M whose union{10} hits all six activated pairs. CK1 then proves that empty/singleton/pair excesses are[0,1,1,1],so pair optional credit is1 and zero-only rank0.

For completeness,the lower argument is direct. A zero-extra center11 cover would have to hit{9,10} with two ports absent from every minimum cover. For center21,omission of10 and7 from every minimum forces both31 and30 into a minimum of their common path component,which is impossible. Thus both singleton costs are at least1,and the pair cost is at least1 by monotonicity. The constructed simultaneous cover of size tau(R)+1 supplies the upper bound for all three nonempty selections. The paid component need not be distinct from the component of u:CK1 makes no such assumption,and no port costs are double-counted here.

This is an application of the existing sufficient conditional lemma,not an unconditional recovery or density result. Equal cost tables do not identify physical components.

## DK2: explicit lower certificates in the two actual residuals

The sorted T rows are[5,8,11,21,25,26,27,28,32] and[8,11,21,25,26,27,28,32,35]. Both residuals have24 connected components and baseline minimum27. Their largest components have15 and25 vertices;the component containing10 has5 and25 vertices respectively. All48 component minima have explicit saved primal covers and equally large disjoint-edge packings.

For each component containing a forced port9,10 or7,the certificate supplies a packing avoiding that port with size equal to the component baseline. Any cover containing the forced point needs that point plus one point from every disjoint avoiding edge,so its size is at least baseline+1. This certifies absence from every minimum,not merely from one saved cover. Eight forced-exclusion certificates include the path query{30,31}:its baseline is2,but forcing both requires another point from{53,55,100},giving at least3. The independent exact recurrence checks all these forced queries.

The physical path is P={30,31,53,54,55,56,100},edges{30,53,54},{31,55,56},{53,55,100}. Both{31,53} and{30,55} are minimum covers. The swap removes31,53 and adds30,55,leaving its size2 and every other component fixed. This supplies a new baseline minimum M in each model. The certificate retains the literal component edges and full-source edge indices for every packing.

## DK3: compatible outside coverage and exact exchanges

The prepared M misses exactly{9,10} and{10,31}. M union{10} hits all six pairs at10,34,37,29,30,10 respectively. Its only excess component is the one containing10:the size goes1 to2 in type14 and7 to8 in type39. The resulting residual cover is exactly the saved source pair cover in both models. All actual pair-hitting vertices,source constraint hashes,center labels,tau/cost/credit and full residual/full-host covers are checked.

The original saved baseline M0 contains{31,53} in P. M0 union{10} misses center21's pair{7,30};it is therefore an actual failed outside-cover shortcut. This failed candidate is retained with its exact unhit pair. The path swap is essential to this particular construction;the existence of a paid vertex alone is insufficient.

From the saved center11-only cover,remove{9,31,53} and add{10,30,55}. From the saved center21-only cover,remove{7,31,53} and add{10,30,55}. All four exchanges keep residual cover size28 and gain one unit of recovered-center credit. The initial baseline-to-prepared-baseline swaps are separately checked as zero-cost exchanges. No vertex/edge automorphism between the large cores is assumed.

Eight comparison costs are re-certified at masks[0,4,8,12] and[0,2,4,6]. Four type39 entries receive new lower certificates;the four type14 entries corroborate the previous shared-payment audit. Only one additional minimal coalition mechanism is supplied;the other11 previously unexplained mechanisms remain prospective.

## DK4: reproducibility and scientific scope

The producer reuses the hash-pinned common-kernel component/packing routines;the independent verifier reuses the separately hash-pinned exact recurrence and reconstructs the literal models with named union-find. Both imported sources are among the six verified inputs before run_path. Producer and verifier import no mathematical code from one another. The evidence retains all component primal/packing certificates,forced queries,full constrained-cost checks,compatible-cover construction and actual failed candidates. Assertions,exact argv/interpreter versions,source-input-proof SHAs,dated exits,raw/LF logs,an inspected probe/replay and fresh pinned geometry are retained.

Prior CK1-CK4/paid7 mechanism/84 packing certificates/12 comparison minima,SP1-SP4/type14 triple-cost2 control,type0 catch-up and all factor/envelope/gap/rank/raw-failure/minimum/classification artifacts remain unchanged. PR79's initial written-endpoint P2 was corrected at77733a7 with original evidence retained;its thread was not self-resolved and distinct correction review remains pending. Geometry stays exact61 AP edges/maximumT9/fulltau31/originalresidual26/coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb/W2821/ledger5642. Existing coordinator proof/audit is distinct from assigned High/Medium execution and scientific/human/formal acceptance. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open.
