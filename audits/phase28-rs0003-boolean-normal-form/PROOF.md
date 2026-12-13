# Exact normal forms for Boolean center functions

The336 physical center functions have nonnegative coefficients at degree2 and above. This theorem classifies every Boolean function with that property in any dimension. It does not classify arbitrary recovery scores as Boolean,and does not show arbitrary hosts admit these cover changes.

## NF1 - complete size-independent classification

Let f:{0,1}^n->{0,1},with its unique integer multilinear coefficients from MB1. Assume every coefficient of degree>=2 is nonnegative. Write c=f(0),and for c=1 let L be the variables with singleton coefficient -1. For a set S,write x_S=product_{j in S}x_j. The following list is exact and unique,with distinct loss sets unordered and the optional monomial specified by its support.

1. c=0:f=0,or f=x_S for one nonempty S.
2. c=1,L empty:f=1.
3. c=1,L={x}:f=1-x,optionally plus x_S where |S|>=2 and x in S.
4. c=1,L={x,y}:either f=1-x-y+2xy,or f=1-x-y+xy,optionally plus x_S where |S|>=2,S meets {x,y},and S!={x,y}.
5. c=1,L={x,y,z}:f=1-x-y-z+xy+xz+yz.

No |L|>=4 is possible. Unused variables are allowed. All singleton coefficients outside L are0 in the c=1 cases.

Proof of completeness:if c=0,all singleton coefficients are0 or1,so every coefficient is nonnegative. Their sum f(1)<=1 forces at most one nonzero coefficient,equal1. If c=1,singleton coefficients are0 or-1. Every pair of loss variables has coefficient at least1,because f({x,y})=-1+a_xy must be Boolean. Thus f(L)>=1-|L|+choose(|L|,2),which exceeds1 for |L|>=4. For three losses,the three mandatory pair terms already make f(L)=1;nonnegativity and f(1)<=1 force exactly those pair coefficients1 and no other higher term. With two losses,the sum of all higher coefficients is1 or2. The mandatory xy coefficient is either2 alone,or1 with at most one other coefficient1. Any extra higher support must meet L:otherwise f on that support would be at least2. With one loss,the total higher coefficient sum is0 or1,and any extra support must contain that loss for the same reason. With no loss,the higher sum is0. This proves the list.

Proof of soundness:zero,one and monomials are Boolean. The one-loss form is true when x=0 or its optional monomial is true;these contributions have disjoint supports in the value formula. The two-loss equality is true exactly when x=y. In the other two-loss form,the base (1-x)(1-y) and optional monomial are never simultaneously true,because its support meets the loss set. The three-loss form is true exactly when all three loss variables are0 or all are1. Every displayed polynomial has nonnegative higher coefficients. Constant term,negative singleton set and unique polynomial coefficients recover each description,so there are no duplicate forms.

## NF2 - exact count and bounded independent controls

There are q0=2,q1=4 forms. For n>=2 the count is
q_n=2^n+1+n*2^(n-1)+choose(n,2)*(3*2^(n-2)-1)+choose(n,3).
The five contributions count the c=0 family,constant1,one-loss family,two-loss families and three-loss family. For a fixed loss pair,the number of allowed optional supports is3*2^(n-2)-3;adding the no-extra and equality cases gives3*2^(n-2)-1. Hence q_2=11,q_3=37,q_4=119. This count follows from the uniform proof,not extrapolation from finite controls.

The control audit exhausts all65814 Boolean truth tables on0..4 variables,including unused/constant cases and no symmetry cuts. Each rejected table retains an explicit negative higher coefficient witness [n,truth-table integer,mask,value]. Each accepted table retains its canonical form and verifies the full truth table. The producer uses a fast coefficient transform/algebraic form evaluation. The independent checker derives all coefficients by5315486 direct signed-subset terms,and separately generates normal-form truth tables using Boolean predicates. It checks exact equivalence,uniqueness,all rejected witnesses and all1050698 control function-state values.

## NF3 - literal physical interpretation

Use all336 actual center functions in the42 pinned source/target cubes. Physical coefficient completeness/nonnegative-higher signs inherit MB1-MB3;they are not newly transformed by this audit. Freshly rebuild100352 actual full-cover states and802816 center truths from all THREE residual pairs,retaining off-domain centers. Record each center's c,loss mask,positive higher terms,canonical form and actual component labels. Retain its complete truth table and exact three-pair source/target component-hit signatures,including fixed hits from unchanged components. Verify the signature OR for every pair in every state,and exact normal-form equality on the whole center cube.

The producer decodes the pinned coefficients and evaluates the displayed polynomials. The independent implementation infers the physical form directly from true contexts/singleton values and evaluates Boolean predicates,then checks agreement with pinned coefficients and all whole-cover truths. It does not enumerate all possible forms in dimension12. Forward/predecessor DP separately recheck all full paths/counts. Only evidence pin/execution I/O is shared. This classification concerns each Boolean center indicator;the total recovery score may exceed1 and is not fed to this Boolean classification.

## NF4 - bounds and remaining research

Caps:14 changed components,1million physical states,2million center truths (three pair predicates each),100000 Boolean tables,12million control signed-subset terms,1million generated form instances,1million optional family pairs and100000 optional permutations. A cap must preserve exact remaining/unresolved ranges. Keep every rejected witness,assertions,source/proof/input pins,isolated argv/version/timestamps/exits/raw-LF evidence and failure preimages.

This is a structural classification under a checked coefficient hypothesis. It proves no arbitrary host admits such profiles or enough compatible recovery credit. Geometry,minimum-cover/profile completeness and previous coefficients are inherited. H101 has positive weighted slack2821. The original compatible weighted threshold,actual H200 one-global-payment obstruction,type8 nonmatroid control,PR79/PR101 corrections and earlier failures remain binding. Both assignments/global/prescribed/connected-minimal recovery/universal closure/sharp5/9 remain open. Coordinator proof/computation and separate AI implementation are distinct from assigned High/Medium execution,independent human review,formal certification and latest-push acceptance. No universal Erdős bound is asserted.
