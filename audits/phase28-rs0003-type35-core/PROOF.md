# TC1–TC4: uniform type35 zero support from a complete core-cover classification

Only one of four individually free centers can be supported at baseline in this named factor. The reason is visible in five minimum covers of one component. This supplies a structural explanation for every one of the256 named states, with physical witnesses and a separate exact check. It is coordinator proof/audit pending distinct review, not assigned-seat execution or arbitrary-host recovery.

## TC1. Conditional component-support reduction

Let a residual hypergraph be a disjoint union of a core C and outside components, with baseline cover number b. Suppose its minimum core covers have port projections exactly empty,{p1},...,{pd}; each projection has an actual minimum core witness. For each of d free centers suppose one demand is {pi,ui}, with ui excluded from every minimum residual cover, and all remaining demands are outside C. Suppose ONE outside minimum cover meets all those remaining demands simultaneously. Suppose every other named center is individually impossible at baseline. Then a named selection is zero-cost iff it is empty or a singleton free center. Necessity follows because every baseline residual cover is minimum in every component and hence contains at most one port. Sufficiency combines the corresponding core witness with the common outside cover. For every availability A, zero-cost rank is1 if A contains a free center and0 otherwise. The complete rank attainers are all available free singletons, or the empty selection when none is available. The hypotheses must be checked; separate singleton support alone is insufficient.

## TC2. Complete actual core-cover classification

Source PR94 is bc608e6727a2deffb7b250ff3260352ed338f1b9; accepted main remains7ff8dae06904443f896085ba1aa87e5ef28cc8cf. First verify the nine top-level and34 nested pins in next-type35-core-inputs.json. Actual T=(8,11,13,16,20,21,28,32,35). Domain B447 has coordinates0..5,7,8; coordinate6/center28 stays OFF. No full512-state claim is made.

The residual has24 components and baseline25. Its19-point core has edges
{0,1,2},{3,4,5},{0,3,6},{1,9,12},{2,15,18},{24,5,38},{24,10,40},{38,65,66},{40,69,70}.
Five pairwise disjoint core edges are {3,4,5},{1,9,12},{2,15,18},{38,65,66},{40,69,70}. Thus any size-five core cover must take exactly one point from each and no point outside their union. In particular it excludes0,6,10,24. The edge{0,3,6} then forces3; the choice3 excludes4,5. Edge{24,5,38} forces38; edge{24,10,40} forces40. Edge{0,1,2} requires1 or2. The only remaining choices are one point from{1,9,12} and one from{2,15,18}, with at least one of1,2 present. This yields exactly five core minimum covers:

{1,2,3,38,40}, {1,3,15,38,40}, {1,3,18,38,40}, {2,3,9,38,40}, {2,3,12,38,40}.

Each literally covers all nine edges. This proves completeness from a disjoint packing, rather than assuming it from enumeration. Projections on ports9,12,15,18 are precisely empty and the four singletons. In particular4,5,6,10 are excluded by every minimum core cover. Independent enumeration of all11628 five-subsets of the19-point core corroborates the classification; the packing rules out smaller covers. Primal/packing certificates also give minimum6 when any two of the four ports are forced, covering all six free-pair blockers.

The common outside minimum cover,of size20,is
{29,31,33,34,36,37,39,41,42,43,44,45,46,47,48,49,50,51,52,53}.
It meets every outside residual edge and all eight remaining demands for free centers11,13,16,20: respectively {22,34}/{23,37}, {25,41}/{26,44}, {25,42}/{27,48}, {26,46}/{27,49}. Actual core forcing demands are {9,10},{12,14},{15,17},{18,19}. Point10 is excluded by the core classification. Points14,17,19 are excluded from minimum covers of their five-point components,whose unique minimum points are47,45,43 respectively. All baseline/forced minima and the one simultaneous outside witness are certified on actual labels.

The four remaining named centers are impossible at baseline for distinct checked reasons. Center8 has demand{6,7}:6 is excluded by the core classification and7 by its five-point component's unique minimum36. Center21 demands{7,30},{10,31}; exclusion of7,10 forces30,31 in the path with edges{30,53,54},{31,55,56},{53,55,100}. Its baseline2 becomes3 when both points are forced. Center32 demands{4,22}:4 is excluded by the core classification and22 is a residual isolate. Center35 demands{5,23}:5 is excluded by the core classification and23 by the same five-point component with unique minimum36. Other demands cannot repair these already-unmet pairs. Certificates separately verify all needed unsupported points and the path bound.

## TC3. Uniform conclusions and failed transport controls

TC1 applies with free mask30 and excluded mask417. Exactly five selections in B447 are zero:0,2,4,8,16. For all256 availabilities A,rank is the indicator of A intersecting30,with every available free singleton an attainer and no others. Five constructive size25 residual covers and valid full covers are retained. An independently implemented named-edge recurrence freshly recertifies all256 minima and all256 complete rank/attainer records,comparing inherited PR89 costs. This finite check corroborates the structural proof;it is not the reason all six pairs are blocked.

Blindly transferring the type10 rank-two rule fails at actual mask10:centers11,16 individually have zero cost,while together they force9,15 and require cost1. The saved lower and upper witnesses retain this failure. Blindly reusing the type10 outside cover also fails:it contains removed center35,which is not a type35 residual vertex. The literal invalid point is retained;the new valid outside cover is proved minimum and compatible separately. Type10's proof,A79/A87 controls and all earlier failed physical/cache/PR79 histories remain untouched.

## TC4. Reproducibility and limits

Run python3 -I -B scripts/construct_rs0003_type35_core.py and python3 -I -B scripts/verify_rs0003_type35_core.py,assertions enabled. Shared I/O only checks immutable pins,launches isolated local scripts and records evidence;no mathematical code is shared. Keep the500000 cached-state bound. Exact argv,versions,source/input/proof SHAs,UTC times,exits,empty stderr and raw/LF hashes,including record/default replays and the inspected probe,are retained. No network,randomness,package installation or credentials are used by the scripts.

Geometry is inherited from PR87,not rerun. No new arithmetic claim is made. The61 AP edges,maximumT9,fulltau31,originalresidual26,W2821/fullledger5642 remain unchanged. This proves a conditional component-support criterion and verifies it for one pinned named factor. Positive-cost Q formulas,arbitrary-host support/global/prescribed recovery,universal weighted closure,sharp5/9 and both assignments remain open. Independent AI computation/code review is not human validation,formal certification or latest-push GitHub approval. No own approval,merge,access retry,new worker/model/spending or later phase follows from this artifact.
