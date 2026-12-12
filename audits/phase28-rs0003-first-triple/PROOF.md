# A paid triple gains credit beyond two individually free centers

In representative35,centers11 and13 can each be recovered without extra residual vertices,but cannot both be recovered for free. Adding the paid center21 allows the whole triple to share one extra point10. The triple earns credit2 while every zero-cost subset has size at most1. This is a different conditional mechanism from CK1's pair of individually paid centers.

## FT1: a conditional free-center triple criterion

Let f(A) be the nonnegative excess minimum-cover cost from activating the attachment pairs of a recovered-center set A. Thus f(empty)=0 and f is monotone. For three distinct centers x,y,z,suppose f({x})=f({y})=0,f({x,y})>=1,f({z})>=1,and an explicit cover gives f({x,y,z})<=1. Then the costs,in order empty,x,y,xy,z,xz,yz,xyz,are[0,0,0,1,1,1,1,1]. Monotonicity gives the lower bound1 for every selection containing z and for xy;the simultaneous upper cover bounds all those costs by1.

Consequently,at availability{x,y,z},Q=max_{A subset S}(|A|-f(A))=2,attained only by the full triple. Zero-family rank is1,attained by the two singleton selections x,y. Every proper availability has Q equal to its zero-family rank,so the triple is an inclusion-minimal strict paid-credit gap. This criterion has different hypotheses from CK1:two singleton costs are zero. It is sufficient and conditional,not arbitrary-host recovery or a density bound.

## FT2: actual component and zero-cost obstruction certificates

The actual sorted T is[8,11,13,16,20,21,28,32,35],and(x,y,z)=(11,13,21). Removing T leaves24 components with baseline minimum25. All component minima are certified by saved primal covers and equally large pairwise disjoint-edge packings. No general matching-cover equality is assumed.

The19-vertex core A has minimum5. A packing avoiding10 has size5,so a cover forced to contain10 needs at least6. The five-vertex component containing14 has minimum1,but forcing14 requires at least2 because of the disjoint edge{47,83,84}. Thus no minimum residual cover contains10 or14. If a minimum cover recovered both11 and13,it would have to hit{9,10} at9 and{12,14} at12. A four-edge core packing avoids{9,12};forcing both points therefore requires at least2+4=6,contradicting the core minimum5. This proves f({11,13})>=1 while saved covers separately prove f({11})=f({13})=0. Individual support is not joint support.

For21,the pairs{7,30} and{10,31} cannot both be hit by a zero-extra cover. Point7 is unsupported by a minimum of its five-vertex component,certified by the disjoint edge{36,61,62};10 is unsupported as above. A zero-extra cover would therefore contain30 and31 together in their path component P. Its baseline is2,but those forced points need another point of{53,55,100},giving lower bound3. Hence f({21})>=1. Every packing edge,full-source edge index,primal cover,forced-point avoidance and bound is retained and checked.

## FT3: the simultaneous one-payment witness

Start from the saved zero-cost cover for13. Its core part is{2,3,12,38,40},which has size5,and its path part is{31,53}. Replace the path part by the equally small minimum{30,55};the resulting M remains a residual minimum of size25 and still recovers13. It misses exactly the two triple attachment pairs{9,10} and{10,31}. Adding10 hits both and gives a residual cover of size26,exactly the saved source triple cover.

All nine attachment pairs are covered at the following actual vertices,in center order11,13,21:

- 11:{9,10} at10,{22,34} at34,{23,37} at37;
- 13:{12,14} at12,{25,41} at41,{26,44} at44;
- 21:{4,29} at29,{7,30} at30,{10,31} at10.

This is the upper witness required in FT1,so every slice minimum is now certified. The exact costs at masks0,2,4,6,32,34,36,38 are0,0,0,1,1,1,1,1. All actual center labels,pair/full-edge constraints,source hashes,tau/cost/credit and residual/full-host cover witnesses are checked. Complete Q/rZ attaining selections are retained at every slice availability;at38,Q2 has only38 and zero rank1 has2 and4.

From the saved xy cover to the triple cover,replace{9,31,53} by{10,30,55}. Residual cost stays1 while recovering21 gains one unit of credit. The existing one-unit joint-port payment is redirected to a port that also serves21. Four exact exchanges from xy,xz,yz,z to xyz are recorded;they do not require all centers individually to be paid.

Three actual shortcuts fail and remain preserved. Adding10 to the free13 cover without the path swap misses{7,30}. Preparing the free11 baseline instead and then adding10 misses13's{12,14}. The saved21-only paid cover misses{9,10} and{12,14}. A paid point and individually available minimum covers are insufficient without a compatible simultaneous witness.

## FT4: independent validation and scope

The producer uses explicit primal/disjoint-edge lower certificates and named physical cover constructions. The verifier reconstructs components by union-find,checks every certificate,and separately solves all component/forced-point/full slice instances by exact hitting-set recurrence. Mathematical code is separate;shared I/O only pins and records evidence. Exact argv/interpreter versions,assertions,source-input-proof SHAs,dated exits,raw/LF hashes,an inspected exploratory probe/replay and fresh pinned geometry are retained.

Only one additional minimal coalition mechanism is supplied;the other10 previously unexplained mechanisms remain prospective. Prior paid7/paid10 pair kernels,type14 triple-cost2 control,type0 catch-up and factor/envelope/gap/rank/raw-failure/minimum/classification records remain unchanged. PR79's initial written-endpoint P2 was corrected at77733a7 with original evidence retained;its review thread was not self-resolved. Geometry stays exact61 AP edges/maximumT9/fulltau31/originalresidual26/coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb/W2821/ledger5642. Existing coordinator proof/audit is not assigned High/Medium execution or scientific/human/formal acceptance. Both assignments,global recovery,prescribed extension,universal weighted closure and sharp5/9 remain open.
