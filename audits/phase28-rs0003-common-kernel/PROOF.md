# A common physical kernel explains the pair{8,21} in three different residuals

The same actual extra vertex7 pays for recovering both8 and21 in types14,35,39. Their largest residual components have15,19,25 vertices,so the residual hypergraphs are not isomorphic. What persists is a smaller checked port mechanism with compatible minimum covers outside the paid component. Equal cost tables alone would not establish this mechanism.

## CK1: a sufficient conditional shared-payment kernel

Let R be a finite hypergraph with vertex-disjoint connected components. Two recovered centers x,y activate residual pair families. Suppose x activates{u,v},and y activates{v,p} and{w,q},with every activated endpoint in R. Assume:

1. No minimum cover of R contains any of u,v,w. This can be certified separately in their respective components;those components need not be distinct.
2. The vertices p,q lie in one component P,and no minimum cover of P contains both.
3. There is a minimum cover M of R such that M union{v} hits every pair activated by either center. The witness M must be globally compatible across all those pairs;individual support tests do not replace it.

Then f(empty)=0 and f({x})=f({y})=f({x,y})=1,where f is excess over tau(R). Indeed,x cannot be recovered at zero excess because a minimum cover contains neither u nor v. If a minimum cover recovered y,it would omit v,w and therefore have to contain both p,q,contradicting assumption2 and component optimality. Thus each singleton costs at least1,and the pair does too by monotonicity. Assumption3 gives a simultaneous upper cover of size tau(R)+1;v is absent from M by assumption1. This proves all three equalities. The optional credit on availability{x,y} is1 and zero-family rank0,with only the pair attaining credit1 and only the empty zero-cost selection.

This is a sufficient conditional lemma with explicit cover/port hypotheses,not arbitrary-host recovery or a new density inequality. The compatible outside cover is substantive:knowing that a common vertex hits the two visibly blocked pairs does not prove it covers the remaining attachments.

## CK2: short exact lower certificates from disjoint edge packings

For any component K,an explicit cover C and a family of |C| pairwise vertex-disjoint edges certify tau(K)=|C|. If vertices F are forced into the cover,and a packing of r edges avoids F,then every such cover has at least |F|+r vertices. These facts follow by hitting each disjoint edge separately;no general equality between matching and covering numbers is assumed.

For each actual residual,all24 component minima are certified by matching lower packings and saved primal covers. The sums are27,25,27 for types14,35,39. Core components containing6 have sizes15,19,25 and minima4,5,7. Explicit avoiding-edge packings show that forcing6 raises its component lower bound by1. Similar certificates show that forcing10 raises its component lower bound by1;10 is in a separate five-vertex component in type14 and in the large core in types35/39. These are proofs that the ports are absent from every minimum,not observations about one canonical cover.

In all three residuals,the component containing7 is literally D={7,23,36,61,62},with edges{7,23,36},{36,61,62}. Its minimum is1,attained by{36};forcing7 requires7 plus one point of the disjoint edge{36,61,62},so at least2. The component containing30,31 is literally P={30,31,53,54,55,56,100},with edges{30,53,54},{31,55,56},{53,55,100}. Its minimum2 is certified by a two-edge packing and a cover such as{31,53}. Forcing both30 and31 additionally requires a point of{53,55,100},giving lower bound3. These certificates instantiate CK1 with(x,y,u,v,w,p,q)=(8,21,6,7,10,30,31).

The code retains every actual packing edge and its full-source edge index,and checks disjointness,endpoint avoidance and primal feasibility. It never infers a lower bound solely from the previously saved optimum.

## CK3: one compatible outside cover in each actual residual

The six activated pairs are identical with their literal labels:

- center8:{6,7},{22,33},{24,39};
- center21:{4,29},{7,30},{10,31}.

For each model,the saved baseline minimum M misses exactly{6,7} and{7,30}. It hits the other four pairs at33,39,29,31 respectively. Adding7 hits both missing pairs. The supplied pair cover is exactly M union{7};all other components stay at their certified minima,and D changes from{36} to{7,36}. Every individual attachment/full edge and actual residual/full-cover witness is checked. This is the compatible outside witness required in CK1.

The four exact costs are[0,1,1,1] in all three contexts,at masks[0,2,8,10],[0,1,32,33],[0,1,4,5] respectively. All12 comparison minima are re-certified by the packing/kernel bounds and actual upper covers;an independent exact hitting-set recurrence agrees. Eight type35/39 entries receive new lower certificates;the four type14 entries corroborate the previous slice certificate. The center21-only cover equals the pair cover;the center8-only saved cover changes6 to7. Per-component payments,actual pair-hitting vertices,tau/cost/credit and full covers are preserved.

The component-size difference already disproves residual isomorphism. The common D/P components and the blocked-port/compatible-cover hypotheses are checked physical structure;they do not identify the larger cores or imply that other recovered-center combinations behave the same way.

## CK4: countercontrol, provenance and limits

Drop CK1's compatible-cover requirement and add a new required pair{101,102} on two fresh isolated residual vertices to y's pair family. The blocked-port and P hypotheses stay true,but any cover must now pay a separate extra vertex for that disjoint pair. The old common paid cover plus101 attains excess2,and restriction to the old instance plus the new pair proves the matching lower bound. The former one-payment conclusion fails. This is an abstract constraint extension,not a degree-three/arithmetic host or a counterexample to the universal target.

The producer certifies component minima and blocked ports by explicit primal covers/disjoint-edge packings;the independent verifier reconstructs named components,checks all packing certificates,and separately solves every component/forced-port query and all12 full constrained-cover instances. Mathematical implementations are separate;common I/O only pins and records evidence. Exact argv/interpreter versions,assertions,source-input-proof SHAs,dated exits,raw/LF logs,an inspected probe/replay and fresh pinned geometry are retained.

This supplies two further minimal-coalition mechanisms in types35/39;the other12 previously unexplained mechanisms remain prospective. Type14's second sharing pair/triple-cost2 control and type0 catch-up remain distinct. PR79's initial written endpoint P2 was corrected at77733a7 with original proof/records preserved;that review thread was not self-resolved,and distinct review remains pending. Prior factor/envelope/gap/rank/raw-failure/minimum/classification artifacts remain unchanged. Geometry stays exact61 AP edges/maximumT9/fulltau31/originalresidual26/coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb/W2821/ledger5642. Existing coordinator proof/audit is not assigned High/Medium execution,human/scientific review or formal certification. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open.
