# BC1–BC4: budget convolution and a two-copy payment obstruction

One extra residual point reaches the best credit in each previously audited factor. It does not follow that one extra point suffices across several independent factors. Two literal copies already require two payments to reach the full credit. This is a graph/demand-system result;an arithmetic realization is a separate prospective task.

## BC1. General exact budget convolution and actual-cost attainers

Let the named-center domains B_i be finite and disjoint. Assume f_i(S)>=0 are integer costs with f_i(empty)=0,and the joint cost is EXACTLY sum_i f_i(S_i). This additivity is a hypothesis to prove in any application;distinct names alone do not imply it when demands interact. Put Q_i(b)=max{|S_i|-f_i(S_i):S_i subset B_i,f_i(S_i)<=b}. Then the joint budget-b credit is

Q(b)=max_{b_i>=0,sum b_i<=b} sum_i Q_i(b_i).

For any feasible tuple,take b_i=f_i(S_i);its credit is bounded by the right side. Conversely choose optimizing budget allocations and actual selections attaining each Q_i(b_i);their true total cost is no larger than the allocated budget,and their summed credit attains that value. This proves equality.

Budget allocations can overcount or conceal higher-cost ties,so complete attainers require actual costs. Define E_i(r)=max{|S_i|-r:f_i(S_i)=r},with minus infinity for an empty layer,and retain every exact-cost attainer in each layer. The complete global attainers are obtained from all cost vectors r_i with sum r_i<=b and sum E_i(r_i)=Q(b),taking the Cartesian products of their exact-cost attaining selections. Necessity holds because improving any single factor at the same cost would improve a globally optimal tuple. Sufficiency follows by additivity. This rule includes all ties;it does not restrict witnesses to cost0/1 merely because the optimum VALUE saturates there.

## BC2. Conditional saturation and unbounded payment need

If every factor satisfies Q_i(b)=Q_i(1) for all b>=1,put z_i=Q_i(0) and g_i=Q_i(1)-z_i>=0. The optimum joint budget-b value is sum z_i plus the sum of the min(b,number of positive gains) largest positive g_i. Any allocation can be replaced for value purposes by paying at most1 in each active factor;one unit buys its entire gain,and the best gains are selected. This proves the formula. Complete attainers still follow BC1's exact-cost rule,not only these canonical allocations.

For N independent copies of a factor with z=2 and saturated Q=3,this gives Q(b)=2N+min(b,N). Full credit3N requires at least N payments. This is a general direct-product graph/demand construction once such a factor is supplied. It is not a theorem about arbitrary arithmetic hosts or the weighted conjecture.

## BC3. Literal two-copy instance and finite certification

Source PR97 is884f55b6aacad5446b6f10131d73abd8a5307f52. Verify next-budget-convolution-inputs.json LF20b11bf71767b1584f0c345673446d3f99b4e814c15b90ebe7b6135cb8d2f587,nine top-level and34 nested pins before parsing. Use the actual type10 residual R (92 vertices,34 edges,tau26) and B383:centers5,8,11,13,16,20,21,32. Coordinate7/center28 is OFF. Add their24 actual attachment triples to R,obtaining a100-vertex58-edge graph G on original labels except28. Its edges are exactly the source full edges not containing28. All named centers retain degree3,are independent in the sense each edge meets them at most once,and the graph is linear/subcubic. No maximum-center assertion is made for G.

Copy0 uses v->v;copy1 uses v->v+101,for every residual point and named center. Their vertex sets,edges and demand pairs are literally disjoint. The union has200 vertices,116 edges,184 residual vertices,68 residual edges and16 named centers. Its residual minimum is52. For every selection pair (S0,S1),the selected-demand constraints split into those two disjoint residual systems. Minimum cover numbers add,so the joint excess is f(S0)+f(S1). This verifies BC1's additivity by physical incidence,not by a symmetry guess.

The producer freshly recertifies all256 single-copy grouped minima with an edge-branch/component recurrence and checks saved primal covers. Two-copy costs then follow by proved disjoint additivity. Every one of the65536 selection pairs is recorded as [left mask,right mask,total excess,credit]. One-copy cover witnesses are saved once;any pair witness is reconstructed by taking the first cover and the relabeled second cover. This is explicit shared witness data,not an enumeration of every minimum cover.

The independent checker reconstructs both literal graphs and solves all256 minima in EACH copy by a separate binary include/exclude recurrence (512 fresh copy minima). It independently evaluates every pair using those minima and verified disjoint additivity. It does not claim65536 unrelated full searches. All budget0/1/2 ranks,credit values and COMPLETE actual-cost attaining pairs are checked,as are unrestricted attainers and exact-cost convolution layers.

For the full named availability,credit values at budgets0,1,2 are4,5,6,and unrestricted credit is6. Corresponding lifted full-cover minima are64,63,62. The cover-partition identity applies because every graph edge meets the named centers at most once and their attachment triples plus the residual exhaust the graph;therefore unrestricted graph cover number is52+16-6=62. A literal budget2 full-cover witness is retained. The known one-copy exact-cost frontiers are2 at cost0 and3 at costs1..5. Only14 single-copy unrestricted-credit attainers cost<=1,while48 attain unrestricted credit in total. Thus full two-copy value equality at budget2 does not identify all unrestricted attainers;higher-cost ties remain recorded.

## BC4. Scope,reproducibility and next realization obligation

Run python3 -I -B scripts/construct_rs0003_budget_convolution.py and python3 -I -B scripts/verify_rs0003_budget_convolution.py,assertions enabled. Shared I/O only pins sources,launches isolated local execution and records evidence;mathematical routines are separate. Limits remain500000 cached recurrence states and2000000 pair/convolution candidates. The finite pair domain has exactly256 squared cases,without symmetry cuts. Exact argv,Python version,source/input/proof SHAs,UTC times,exits,empty stderr and raw/LF hashes,record/default replays and the inspected probe are retained. No network,randomness,packages or credentials are used.

This supplies a conditional general convolution theorem and an exact graph/demand-system obstruction to universal one-payment saturation in that class. It does not assert the disjoint union is an arithmetic (4,5)-set. Original geometry is inherited,not rerun;the original H101 ledger61 AP/maximumT9/fulltau31/originalresidual26/W2821/fullledger5642 is unchanged. Any new arithmetic realization must separately prove and freshly verify all necessary AP/quadruple/degree/heredity/center-maximum/minimum-cover claims;no affine gluing is assumed here. The original type8 nonmatroid control,156 support-union failures,false full-center isolate shortcut (cost2 versus single-pair cost1),SC edge-order failure and PR79 correction/preimages remain intact.

Both assignments and the arbitrary-host quantitative obligation max(|S|-sumexcess)>=ceil((300tau(R)+300|T|-88n-53m)/300),global/prescribed recovery,universal weighted closure and sharp5/9 stay open. Positive-slack finite models do not settle that inequality. Coordinator proof/audit is not assigned High/Medium execution,independent human review,formal certification or latest-push approval. No own approval,merge,access retry,new worker/model/spending or later phase.
