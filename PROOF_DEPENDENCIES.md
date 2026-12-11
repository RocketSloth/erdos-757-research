# Proof dependencies — Erdős #757 (Rocket Sloth store)

Independent of OPL. Exact rational arithmetic only.  
**Handoffs:** [reconciliation index](docs/phase27-reconciliation.md), [RS-0001 report](PHASE_XXVII_COMPLETE_REPORT.md), [RS-0002 audit](docs/rs-0002-core8-audit.md), [Phase XXVI archive](PHASE_XXVI_COMPLETE_REPORT.md)

## Phase XXVII reconciliation (candidate; not a merge approval)

Neither seat's ledger replaces the other. The fenced blocks below stay as the historical record. Active claims use this section.

| Claim | Active dependency and scope |
|---|---|
| Saturated tree census | Dual tree and a tight minimum vertex cover force the connector/block incidence tree. The private-leaf restriction is false. Ranks \(0\)–\(4\) have \(1/1/1/2/3\) types. Source `4a56d433fff14453005ee12ee483ad86226b09d6`. |
| FDC1 | Haxell–Scott cutoff, complete dual realizations, and the incidence-tree census. Exactly ten connected linear degree-at-most-two types with \(L>0\), each separately arithmetic. Not ten numerical signatures. |
| TCP1/2 and tree/forest TOL1 | Hall on the general incidence forest, then exact \(F_7\) exclusion. Tree scope only, with the singleton counted as one edge. |
| Tree/forest TOL2 | TOL1, plus a linear subcubic host and hereditary MidInj, or connectedness plus the global count. The global count alone has a disconnected counterexample. |
| CORE8 census | Exact centered \(F_7\), full-host \(F_7\), and hereditary stages are separate: \(6/9\) and \(12/22\); \(10/5\) and \(20/14\); then \(0/4\). Source `14b80c5623412c26cf10b9d00abba878db75ff2d`. The archived \(10/5\) and \(20/14\) line is a different filter. |
| Conditional \(252/475\) | Pure CORE8 residual, linear subcubic 3-uniform host, centers meeting each edge at most once, hereditary \(m(S)\le|S|-2\), \(n>0\), and \(m\le n\). If \(c\) counts cores, \(m=3t+5c\le n=t+8c\) gives \(c\ge2t/3\), and \(k\ge(t-c/2)/25\). The archived table row \(a\le2t/3\) reverses the sign. |
| ECP1, mixed GOL1, mixed simultaneous recovery, universal weighted inequality | Not established. Do not read the historical `ESTABLISHED` labels below as active. |

## Phase XXVI (historical snapshot)

```
Appendix A verbatim 104 ──► ESTABLISHED (104 / 4 tight)
CSR1 circulation 74|E|≤291|U| ──► ESTABLISHED (preserved)
CORE8 B verts = components; 2b≤a ──► CORRECTED/ESTABLISHED
ΣL=53p+2D+600k (no −53z) ──► CORRECTED/ESTABLISHED
Saturated trees 1/1/2/3; TCP1/TCP2; TOL1/TOL2 ──► ESTABLISHED
CLAW9 19/24/372/44/12/32 ──► ESTABLISHED
ECP1 EXT14; GOL1 b≤a/2+r+5e/2 ──► ESTABLISHED
Ass9 t≤8 all-positive ──► ESTABLISHED
Ass10 600k+87a+123R+210e+17p≥72t ──► ESTABLISHED—PARTIAL
Degree row (8,1,2,5,3) ──► UNREALIZABLE
Mixed χ≤8 / universal>9001/17000 ──► INCOMPLETE
```

## Phase XXV (historical snapshot)

The census line \(10/5\) and \(20/14\), and the later dependency row \(a\le2t/3\), are archived. The active CORE8 and density statements are in the Phase XXVII section.

```
XXIV 217-capacity demotion of CSR1 ──► DEMOTED/INVALID
User verbatim 104-case (a≤1,b≤3,c≤2,g≤2; 74F≤rhs) ──► ESTABLISHED (104 pass, 4 tight)
Artificial (0,0,0,0,6) etc. ──► NOT CSR counterexamples
Typed G/S/P network ──► ESTABLISHED (preserved)
CSR1 74|E|≤291|U| ⇒ χ≤8 ⇒ k≥⌈t/8⌉ ──► ESTABLISHED (restored; no Δ≤6 shortcut)
CSR2 17/32 ──► CONDITIONAL (not universal)

CORE8 census 90/169/51068/34/20/14; 37/39/2119/15/10/5 ──► ESTABLISHED
CO1 + vertex-4 bottleneck ⇒ B matching (2b≤a) ──► ESTABLISHED—STRUCTURAL
GCP1 P=max p_K: k≥⌈g/(9P−2)⌉ ──► FRAMEWORK
(t−b)/25 ≥ (t−a/2)/25; α≥252n/475 ──► CONDITIONAL (supersedes 534/1007; NOT universal)

L_K=53p_K−2W_K; ΣL=53p−53z+2D+600k; isolate L=−123 ──► ESTABLISHED
HS(5) ⇒ m≥16 ⇒ L<0 (cutoff 15) ──► ESTABLISHED
7-signature enumerator + 9 degree_rows ──► ESTABLISHED—COMPUTATIONAL
FDC1 ≤10 iso classes ──► ESTABLISHED—STRUCTURAL (realizability may shrink)
L-charging / mixed / universal>9001/17000 ──► FRAMEWORK / INCOMPLETE
```

| Lemma / claim | Depends on | Used by |
|---|---|---|
| Verbatim 104 | typed type bounds | CSR1 |
| CSR1 restored | Ass6 104 sum | CSR2; mixed t_S |
| B matching | RS-0002; vertex-4 on both cores; exact census | conditional 252/475 |
| 252/475 | component matching; hereditary bound \(c\ge2t/3\) (archived row \(a\le2t/3\) is reversed); \((t-c/2)/25\) | conditional density, pure CORE8 only |
| L_K identity | W=53t−D−300k; p_res | Ass5–8 charging |
| m≥16 L<0 | HS(5) 9τ≤2n+2m+1 | FDC1 finiteness |
| FDC1 ten types | RS-0001 incidence-tree census; the archived ordinary-tree enum is incomplete | tree/forest scope only |

## Phase XXIV (prior; CSR demotion reversed)

```
XXIII circular 104-filter / Δ≤6 CSR bypass / F7 two-center / +P_other / every-size6-x
         ──► DEMOTED (integrity repairs retained except CSR path)
Capacity-first 217 ──► INVALID as CSR demotion (XXV)
CORE8 census + CO1/CO2/CO3 534/1007 ──► census retained; 534/1007 superseded by 252/475
```

## Phase XXIII–XX (preserved digest)

```
Restored NRF1 caps 1/1/1/3 ──► ESTABLISHED; 15/28 CONDITIONAL
Exact recovery Ass2 ──► ESTABLISHED
Profile C isolate+4 ──► not re-run in XXV
HS Thm3(5) / CM1 / XVIII disconnect / t∈{1,2} ban ──► preserved
```

## Preserved priors (do not reopen as REFUTED)

- OL-46 / OL-47: `INCOMPLETE`
- Deg-1 gap: `INCOMPLETE`
- Strict \(5/9\): `INCOMPLETE`
- Self-similar forbids \(c_*>5/9\) only
- Reweighted HY \(h\)-definition: `INCOMPLETE`

## Certificate anchors

- Phase XXV: `data/certificates/phase25-ass1-ass2.json`, `phase25-ass3-core8.json`, `phase25-ass4-ass10.json`
- Phase XXIV: `data/certificates/phase24-*.json`
- Phase XXIII: `data/certificates/phase23-*.json`

## Recovery evidence — December 4, 2026

The active Phase XXVII claims above have been AI-audited and their exact verifiers replayed; independent tree/CORE8 checks are recorded in CLAIMS.md and REPRODUCIBILITY.md. This audit does not re-establish ECP1, mixed GOL1, CSR1 for arbitrary residuals, compensation or a universal weighted inequality. Primary Haxell–Scott Theorem3 statements were checked at https://arxiv.org/pdf/1406.7227, p3; external proofs are dependencies, not Lean-certified here.

## RS-REC-G — TOL2 total-count supersession

The preserved original TOL2 last-sentence corollary counting all obstructed tree-forest centers needs explicit F7-freeness. Linear/subcubic/hereditary or connected/global-count assumptions alone do not imply it: F7 with center0 leaves two singleton triples and zero connectors but one obstruction. The localized-only connector-capacity theorem remains unchanged. The corrected total-count corollary, exact counterexample and proof are in docs/tol2-scope-correction.md. Original submissions are preserved as historical text; use this explicit supersession. No mixed or universal theorem follows.

## Phase XXVIII initial dependency update

RS0003 exact cover-excess and accounting identities have elementary proofs plus separate AI audit. Two exact arithmetic fixtures falsify pairwise-only center compatibility and minimum-cover-only exact-saving shortcuts in their explicit domains. They do not settle mixed assignment-state graph bounds or weighted closure. EXT14 interfaces still depend on RS0004. Evidence: docs/phase-reports/RS-0003_INITIAL_HANDOFF.md, independent_rs0003_routed_cost.py and audits/phase28-rs0003/.

## Phase XXVIII audited interface input

PR16 checks E1-E7 at aeb52fa; PR17 checks E8-E11 at79e39f8. The higher nonisolated EXT14 cap follows from the earlier localization and unchanged34-support relaxation plus absence of admissible higher-rank cross rows. Source completeness and independent checks have distinct coverage, documented in PR17. CORE8 higher-rank E12-E14, E15 mixed charging, E16/E17 coexistence and later PR13 global cost/short-loss premises still need separate exact-head audit; no circular dependence or universal promotion is permitted.

## Scoped mixed count audit — PR18

The E15 partition uses corrected F7-free tree-forest TOL2, absence of CORE8 internal/cross-tree and EXT14 cross-tree obstructions, CORE8 hub2x+y<=a and EXT14 cap w+y+2z<=2e. These yield b<=r+floor((a-y)/2)+2e-z. E17 uses mandatory EXT14 cross hubs4/7 (each residual degree2) to give y+2z<=e. PR18 checks exact finite inputs and proof restrictions at817c171f. It supplies no joint-cover premise, arbitrary residual extension or universal bound.

## Exact costs and retained-pool reserve

PR19 audits later1d760097. Degree-two edge-dual matching supplies FC1; Hall deficiency on the defined incidence tree supplies FC2; monotone integer cost layers give exact FC3 routing. Rank<=4 connector projections give at most one full/short defect unit. SL1 uses normalized monotone unit marginals, and SL2 bounds increasing leaf-hit events under fixed independent p_a<=1/2, without assuming the gap event is monotone. SL3 subtracts each short/long cost once from gamma. Universal existence of a good routed pool remains the missing dependency; nonpositive costs stay exact.

## Joint two-center finite validation — PR20

PR20 verifies actual integer certificates for all32 IC/IE candidates at817c171f, rather than inferring joint arithmetic from individual stars. Superset minima over all residual covers, including larger covers, and all endpoint routes give c(K) for each kept-out center subset K; tauH=tauR+minK(2-|K|+c(K)). A separate branch-on-edge hitting-set solver agrees for every host. All profiles are(0,1,1,1), so k=1. Extending this to arbitrary interacting hosts requires a general joint allocation argument; individual count bounds remain insufficient.

## Internal-pair exact cover table and arithmetic gap — PR21

The pinned independent PR20 audit library, not the submitted rational solver, supplies all-cover superset minima and a separate direct host hitting-set oracle for all80 II graphs. Every profile(0,1,1,1) gives tauH=5+minK(2-|K|+c(K))=6. This graph identity is independently verified whether or not arithmetic realization is known.72 actual integer certificates pass full AP/difference checks;8 remain undecided at512. Extending finite shared-cost behavior to arbitrary simultaneous centers or completing their arithmetic/nonexistence proof remains separate work.

## Independent arithmetic exclusion of the exceptional II orbit

Distinct pair sums of distinct-index pairs are necessary for a(4,5) set: a disjoint-pair equality gives at most4 positive differences on those4 points; a shared index gives point collision. Hence different AP edges cannot share a midpoint. The new verifier enumerates all3232 injective midpoint assignments on the full representative45 host. Descending-column primitive-integer elimination and rational back-substitution give a checked complete kernel basis for every rank14 system; equal coordinate or pair-sum coefficient vectors force equality in every real solution. All assignments fail. Explicit full-edge permutations map all8 exceptions to45. This justification does not rely on the submitted solver/component filter or budget cutoff. General simultaneous allocation remains open.

## Rank-two restriction obstruction — PR22

The16 older cases restrict to a16-point tree+center host with10 mandatory AP edges. The pinned independent PR21 algebra library exhausts all4149 injective middle choices without component filtering; complete6-dimensional kernels of rank10 force coordinate/pair-sum equality in every case. Checked local maps extend by identity on EXT14 to full30-point source maps. A global(4,5) realization would restrict to the forbidden subset, so no positive extension argument is required. This is a finite obstruction, not a global allocation/weighted closure theorem.

## Small forbidden-pattern lifting — PR23

The claw-plus-center pattern036,012,345,678,{1,4,9},{2,7,9},{5,8,9} has no(4,5) realization: all282 injective middle assignments force coordinate(30) or pair-sum(252) equality in a complete rank7 kernel. The prior16-coordinate independent algebra is used only on this10-point system with six checked isolate directions, then projected to its complete3-dimensional kernel; it is never truncated onto a22-point host. Checked injective7-edge maps into each of24 path hosts transfer the obstruction by restriction. The other72 have independently validated actual30-point certificates, so no arbitrary prescribed-global extension premise is used. General allocation and weighted closure remain separate open dependencies.

## Star-specific certificates and minimal-obstruction maps — PR24

The rank-three-star case has independently checked labels, raw-row coverage and3072 point automorphisms, distinct from the path group. Positive construction uses exact22/30-point systems and independent full geometry; the24 negatives have explicit injective maps of the complete282-orientation10-point obstruction. The prior16-point algebra is used only on that small graph with six checked isolates, not a truncated22-point system. Logical restriction transfers a forbidden mandatory-edge pattern; no arbitrary prescribed-global extension or global count-to-recovery rule is assumed. Rank-four domains require new dimensions/label checks.

## Dimension-checked block-branch arithmetic — PR25

Literal expansion of012,034,056,178 gives27 tree points, local28 and full CORE8-union36. Positive certificates are constructed/checked in those actual dimensions. All32 negatives have checked injective10-to28 maps of the complete282-case forbidden AP pattern, so restriction supplies exclusion irrespective of added edges/components. The fixed16-coordinate prior algebra remains confined to the10-point pattern with six checked isolates; no28/36-point truncation is used. Each of128 raw cases is individually certified or mapped. General allocation/weighted closure is still a separate open dependency.

## Dimension-checked connector-path arithmetic — PR26

Literal block expansion012,034,156,378 yields27 tree points, local28/full36. Actual full coordinates certify96 rows; explicit injective10-to28 maps of the complete282-case obstruction exclude32. The old16-coordinate algebra is used solely on the10-point pattern plus six checked isolates, with full kernel and isolate directions checked before projection. No28/36-point system is truncated, and no block-branch automorphism or conclusion is assumed. Each of128 source rows is individually certified or mapped. Restrictions to mandatory edges suffice for exclusions despite extra edges/components. Standalone union realizations do not establish extension into arbitrary prescribed global coordinates. General simultaneous recovery/weighted closure remains a separate open dependency.

## Connector-star arithmetic and coverage obligation — PR27

Literal012,034,156,278 expansion has27 tree points, local28/full36. Actual coordinates certify96 rows; checked injective10-to28 maps of the complete282-case obstruction exclude32 by restriction to mandatory edges. Prior16-coordinate algebra is confined to the ten-point pattern plus six checked isolate directions before projection, never a truncated28/36-point system. Previous independent libraries are explicit reuse. Every source row is certified or mapped, independently of any orbit-completeness claim. Next reconcile path/record/raw-row/labeled-pair identities across all applicable source domains; duplicated/summary records, cutoffs and graph-only minima cannot be counted as extra arithmetic certificates. This remains a distinct coverage obligation, not a general simultaneous allocation/weighted theorem.

## Evidence identity and remaining restriction obligation — PR28

The ledger checks exact labeled joins and mandatory-edge embeddings into source hosts. Old rank-two exclusions use one canonical4149-orientation record plus all16 proved local maps; II uses3232 orientations/all8 full maps; higher/claw cases use the complete282-case local pattern. This reconciliation does not rerun their geometry/kernel mathematics; inherited verifiers retain that evidence. Ninety-six CORE8+rank1/2 tree rows still need actual restricted18/24-point certificates or checked local forbidden maps. Restricting actual positive coordinates is valid after exact geometry verification; exclusion of a larger EXT14 host alone cannot establish exclusion of the smaller CORE8 host. Preserve this direction of implication and arbitrary prescribed-global extension limits.

## Checked restriction direction and local kernels — PR29

Positive coordinates really retain parent vertices0..7 and14..last, deleting EXT14 extension8..13; exact labeled edges/middles and complete target geometry are independently verified. Negative targets contain directly checked10-to18 or16-to24 mandatory-edge embeddings. The reused16-coordinate algebra is used on an actual16-point pattern or a ten-point pattern with six checked isolate directions before projection; never on a truncated18/24-point system. Complete kernels force30/252 and432/3717 coordinate/pair-sum contradictions over282/4149 assignments. This discharges the96 declared arithmetic links, not a global extension/allocation obligation. E15 count tightness is a separate next audit; an equality count need not imply a lower bound for joint recovery k.

## Scoped equality versus joint credit — PR30

The full43-point realization is constructed in one rational-kernel system from fixed local midpoint assignments; independently realized coordinate lists are not assumed to combine. Separate literal-edge geometry confirms its exact AP hypergraph. All residual minimum-cover families(19,13,13,73) and touched-component products prove individual obstruction. Complete H component minima4,7,6 give tauH17; the all-cover omitted-center profile is c(U)=1[9 in U]+1[26 in U]+1[U intersects{41,42}], verified for all16 subsets, and agrees. Thus b4 equality coexists with k1, without supplying a general count-to-recovery principle. Next arithmetic gluing needs a signed-linear-form proof and every mixed four-point split; the single computed witness is not that proof.

## Integer gluing proof dependencies and shared-component boundary — PR31

PROOF.md proves nonzero proper signed forms, coefficient l1<=4(M+1), distinct substituted powers and B>C leading-term domination uniformly in block count. It explicitly allows internal distance repetitions, excludes mixed APs, handles3+1 via two internal plus three distinct cross distances, and preserves bad local fours. Family arguments require independently verified atomic minima/individual obstructions, exact AP disjointness, hereditary closure accounting for singleton intersections, and additive covers. All are supplied. Finite tests are evidence rather than the uniform proof; distinct human/formal review is not asserted. This glues disjoint components only. It does not establish arithmetic realizability or joint compatibility for three centers sharing two EXT14s; the I-E-I target remains a separate finite obligation.

## Shared EXT14 triple dependency — PR32

Finite source pool817c171f (48 direct I,4 cross E rows), prior PR20 IE orientations used only as bounded seeds, and fresh31-variable solves produce64 actual hosts from9216 labeled choices. Separate geometry/graph/individual-cover tests and complete forced-cost routing plus uncovered-edge tau recursion validate e2,z1,b3,tauR10,tauH12,k1. Full F7/hereditary/linearity/subcubic/selected-center hypotheses are checked. Neither pair certificates nor affine gluing is used to infer triple feasibility. Next family inference must separately combine verified IC/I-E-I atoms with prior supplied gluing proof and prove all host/count/cover identities. No new dependency closes RS-C0003/4/14 or human/formal gates.

## Refined-family dependency — PR33

Exact proof LFaa6e9425251d89ff01750d0d2ace1ac4ce51d0ec0eb5a3ae24d56574e9af6e4d re-proves the required uniform affine separation and combines PR31 A-D,PR20 IC record0 and PR32 I-E-I record3531. Separate literal atomic geometry/host/full residual minimum-cover products and exact host minima support the finite premises. Disjoint AP decomposition,hereditary/F7/selected-center preservation and cover additivity prove the constructed-family identity k=e-z. No claim for arbitrary hosts. Next singleton short-loss source1d760097/pinned6 files will address an exact local term in existing SL3,not presume global pool existence or omit nonpositive costs.

## Singleton-loss dependency — PR34

Proof LFf7e435499d19decfd44d2a45dd8c407c91a1b201fad0fe136eb5c5672effa09f uses elementary singleton cover costs/indicators/independent retention,vertex capacity2 for gap/sharp envelope,and the fixed-route cover inequality/exact weighted identity. S4 explicitly assumes a subcubic3-uniform host,selected degree-three T,at most one T per edge; other component costs/credits and tree long increments stay exact as specified. Six original FC/SF/SL sources/handoffs are pinned,not imported. New checker imports no mathematical producer/submitted/prior helper. A capacity-three and correlated-retention failure control prevents widening hypotheses. Root next-ledger pins name one abstract c7,t6 fixed pool,not actual H or every possible pool. No global/universal gap is closed.

## Interval/alignment dependency — PR35

Proof LFf949ce2f39636124cfb398af629e4b435bc63155b4e9ef9ee607d6c724b9bf42 uses the pinned singleton exact expectation,original t6/c7 ledger and rational polynomial identity. Bernstein nonnegative partition of unity covers the complete uniform interval; multiaffinity plus explicit subset-size bounds proves continuous half-box maxima from corners.225 normalized matchings are justified by global sponsor relabeling,not arbitrary independent sponsor relabeling under unequal probabilities. The outside-box deterministic positive certificate follows from exact singleton costs; no full-host realization is implied. New hybrid target must keep preloaded costs and demonstrate reserve hypotheses separately,with pinned actual rank-three spoke-forcing control and exact nonpositive terms. Global pool/weighted obligations remain open.

## Hybrid preload dependencies — PR36

Proof LF39f6a4166d247ca00cacf269df2db265b7776335c4bd3011e9ddb60607d5db4a combines the FC forced-route cover inequality,exact2W identity,normalized unit-marginal SL1 proof,singleton indicator identity and SF Hall/short definitions. Six original pins are checked before producer source reuse. The checker shares no mathematical helpers,independently reconstructs graph/routes and geometry and proves minima by seed/arm/separator factors. Pair-sum injection alone is not the geometry claim: linearity is also checked for(4,5); distinct AP middles give hereditary counts. Initial short/exact cost and FULL e-c expectation are separate charges. Connector-hit/empty/private preload cases have different reserve hypotheses; the actual control attains pi1. No dependency establishes a certifying hybrid pool for every host or closes RS-C0003/4/14.

## Remaining-leaf reserve dependency — PR37

Proof LFbebe86bb82cb266f539f150cb28fbc7992774850e02f5e6173d021395a49454e uses H4 gap-implies-leaf-hit,private-vertex spoke capacity4,each sponsor in<=3 leaf sets and independent p_a<=1/2. Coupling is applied to the increasing leaf-hit event. Adding fresh singleton sponsors is a probability-relaxation upper bound only; restricting m>=4 to four leaves preserves read3. Complete3217 finite profiles with integer IE score<=57600/65536,independently complete coefficient count and union/retained-size probabilities,supply the sharp four-leaf premise. Explicit m5/6 witnesses are abstract,not actual H. H1 still pays full unshifted pi,initial cost,all nonpositive terms and original t. Actual graph/arithmetic attainment and unrestricted pool existence remain separate; RS-C0003/4/14 and scientific gates stay open.

## Actual-attainment dependencies — PR38

Proof LF92c674862853c08a0d68f4f046d560662f56cf8aca9b5c7223abc5b8de97b25c gives four finite coordinate recipes and literal graphs. Complete pair-sum/AP/linearity checks imply(4,5); distinct AP middles imply hereditary counts; F7 is checked at every degree-three vertex,including outside T. The original helper requiring T=all degree-three vertices is not reused. Full Hall/short identity plus every256-center-state cost yields exact two-cluster event and225/256,with PR37 supplying the matching upper bound. Independent edge-coverage DP validates forced minima; bare endpoint dominance or completed residual-subgraph lower bound plus explicit covers establishes full minima. All initial/nonpositive/long costs and original t8 remain. No dependency selects certifying pools in arbitrary hosts or proves a universal density.

## Shared-CORE8 exit dependencies — PR39

C1-C4 proof LF c4b2a951ada0b71299fd285d6c4146e8e66853b1cddcab2752eb39bac161bd3c uses the literal PR38 completed-star map and inspected CORE8 constant. Private-vertex edge peeling proves hereditary counts; full F7 checks include every degree-three vertex. Independent conflict-component subset DP plus explicit nine-sets prove maximum9. Residual lower bound31 plus hybrid31-cover proves tauH31. Eight exact port profiles determine the full cubic expectation; pair costs alone are insufficient. Unique-middle necessity and strict column dominance make all468 remaining arithmetic systems uniquely solvable; exact Cramer and full pair-sum/AP checks certify each result. Common scaling and fixed-source integer extension are distinguished. No step establishes arbitrary reconstruction impossibility or host-wide certifying-pool selection.

## Maximum-nine residual dependencies — PR40

Proof LF84ede06d30c112b429ec94d25ffbf761d92bad9cc74f427f2729ca4b00ac5fd5 rebuilds the literal PR39 graph and verifies each maximum-nine witness. Old-residual disjoint blocks/singletons plus CORE8 degree lower bound and explicit31-cover prove tauH31. New residual connected components include isolates; independent complete vertex-subset enumeration (307200 represented subsets) and superset minima verify tauR26/all forced costs. Optimal-cover lifting proves exact savingk under its known-optimal-cover hypothesis; all49408 pools and3360 rational preload controls retain full costs. The long term is zero because no designated rank-three/four residual tree remains,not because it was dropped. All294 chosen integer charts are freshly checked. No step proves W>=0 or selects a good pool in arbitrary hosts; all-maximum-choice completeness is next.

## All-maximum dependencies — PR41

Proof LF75abf2d9ae7a5aa5444b7736f7473a848633cd23a695be4e80fc32ef1696260e uses disconnected conflict-component maximum additivity; complete local maximizers/product lists prove no omissions. Producer preserves every include/exclude tie; independent full local subsets verify2580480 cases. Degree-two cover identity tau=m-nu follows by assigned cover groups and maximum-matching completion; forced identity removes all hit edges and retains|A|,including isolates. Independent complete112168 catalog matching states validate all679 component optima/forced costs across255510 occurrences. No39150134352-vertex-cover enumeration was run. Every selection retains t9/truek3..6 and full gamma compensation. Inherited host geometry is unchanged;42 exclusions remain fixed-source only. A known optimal full cover is still assumed for lifting; no general recovery/density or matrix factorization follows automatically.

## Structural matrix dependencies — PR42

Proof LF28865b7b6195886581383a2b5889c6e66d9e34713d53b8d37541e25c1cee809f proves exact boundary-pattern gluing by restriction/union of covers. A49-vertex branch is certified by literal cut edges,12 disjoint completions/three blocks and40 exact profile covers. The variable exterior contains Z only on two crossing edges; deleting them givesq and min_S[f_A(S)-|S|]=q. Complete2034 columns/16272 exterior profiles and independent full residual/catalog minima validate every formula and mixed difference. Matching after bans requires all remaining edges nonempty and degree<=2; these are checked for every query. Originalt9,all costs and gamma/k compensation remain. General boundary hypotheses do not establish arbitrary-host recovery or a universal density; known optimal full cover and prior geometry stay inherited.

## Bridge-penalty dependencies — PR43

Proof LF33d4bb9287d0eca03fe4ab0d862a3dd7213d15b24dcaf0e3dc47ad3260177181 proves private boundary replacement gives the minimum of two forced pairs; unit marginals dominate the other candidate terms. Private twins give e12=1+s,component additivity gives e29=s+t,and t<=1 selects s+t. Independent matching criticality nu(D)-nu(D-root) verifies each private-point cost; isolated9 costs1. All16272 forced queries/24408 marginals/4068 component records and connected graph control agree with independent DP/full small power sets. All49 auxiliary Q vertices remain recorded; boundary isolates can be padded/removed for port-cover minima without transferring their counts to the global ledger. Full H optimum31,t9 and every cost remain inherited; no unrestricted recovery/density or modified coupled-host verdict follows.

## Full-host coupled-edge dependencies — PR44

Proof LF8621df272e3c01de01ca41f39492952e5b070cb82e324fe0f3f27560e85d50b0 uses old induced conflict maximum9,new adjacent degree3 pair2/9,and an old maximum plus2 to prove maximum10/every-maximum edge removal. An intact old residual gives lower31;literal replacement tree cover plus old singleton/CORE8 covers gives upper31. Canonical residual full power sets(142560) and all143872 lifted pools verify tauR25/k4. Every degree-three star/peeling step is fresh. Complete three-middle formulas exhaust882 charts;pair sums plus linear AP graph imply(4,5),and translation preserves geometry. Midpoint9 reuse gives explicit equal-sum bad fours. Newt10 and all isolates/charges remain;known-optimum lift does not prove universal pool existence. Alternative leaf coupling remains unverified.

## Retained leaf-coupling dependencies — PR45

Proof LF6ec2ca3dc6bb53b438cf860dbcbae60a483391cbb9f9bcc453dd950d3ace2304: degree1->2 endpoints leave D3/conflict graph unchanged;no selected center can meet the new edge. An intact old residual gives lower31;literal replacement tree/singleton/CORE8 cover gives upper31. Exact canonical component powersets give26/4 and root profile[0,0,0,1]. Every degree-three F7 star/peeling step is fresh. Complete three-middle formulas exhaust882 charts;proper-pair-sum injection plus linear AP graph imply(4,5). Both old leaves are already AP middles,forcing588 reflected equal-sum bad fours. Full ledger uses true t9/all costs;known-optimum lifting remains conditional. All10170 new residual responses are not yet classified.

## All-maximum leaf-response dependencies — PR46

Proof LF3a3156db1bf5b75c84aebce526eec173f16d37c68348710a45c1c8378fa4e6e6: partition new covers by which point covers the fresh edge;degree2 dual matching gives private-point marginal sensitivity. Unchanged D3/conflict domain is freshly rebuilt and complete local maxima/products checked. Direct hyperedge branching and independent complete dual matching tables compute actual old/new minima,not only formula predictions. Pinned PR45 full optimum31/294 realized hosts remain dependencies. Full true-t9 gamma/k ledger and all exact forced-route costs are recomputed. Canonical root profiles do not transfer to other choices;their complete census is prospective.

## Joint-root profile dependencies — PR47

Proof LFe3c2938dd900cded0873cfc163b3550c1dfd63f51f0aebb66d7605f0313fe8d4 partitions forced new covers by fresh/old edge endpoint and subtracts the actual delta. Private-leaf redundancy plus explicit old joint/cross-free hypotheses derives(0,b-delta,a-delta,1-delta). Complete inherited PR46 domain is mapped afresh;direct forced-cover branching and independent dual matching compute actual old/new minima. The disjoint two-path graph-only3072-subset control satisfies P2 but refutes full-table transfer without additional structure. Original full optimum31/294 geometry scope remain pinned dependencies. All exact routed costs/ledger remain;full old-table structural proof is prospective.

## Structural four-port reduction supplied — December10,2026

PR48 headf5146f14f5fc4da8594887de6c94d8baf33d6de2 supplies S1-S4 uniform conditional structural proof of the full old16-entry four-port table. Private completion pairs reduce it to a,b,c;missing-spoke separation or a forced closed17-point component proves c=max(a,b). The literal55-edge base,five-edge degree2 core on specified support,and independent degree-three nine-set are explicit hypotheses. A fixed-group bound4 and eight-case variable atlas force{5,8,11,29,32} when both spokes survive. All480 such cases have exactly the proved eight-edge component with a=b=c1. Spoke states:neither4860,q-only free288,q-only costly3582,p-only costly960,both480. Independent2048 selection subsets,131072 gadget cover subsets,2580480 source local subsets and679-component/112168-state matching checks verify all162720 old forced constraints/10864 local entries. New root profiles5148/3582/960/480,9690/480 baseline changes and full true-t9 ledger5642/every routed cost are inherited unchanged;known-optimal31-cover dependence remains. Both golden replays and all19 exact-head workflows pass. Conditional template proof plus finite AI separate implementations,pending distinct review;no arbitrary-host template exhaustion,unrestricted recovery/density,human/formal/novelty or new geometry. Source294 realized/9570 choices versus42 graph-only/600 and two-path countercontrol preserved. Existing coordinator only;worker/access/extra-dispatch hold unchanged.

Proof LF2926f553ad6ef2708b54353c71910dbb2d5416b0ef92166809c52400e2141c0c uses a core incidence cap2,fixed conflict-group cap4,and a complete128-pattern/independent2048-subset selection lemma. Both spokes force the isolated17-point component;disjoint-edge packings and explicit covers prove its four/five-point minima. Missing-spoke additivity then yields the entire table. No conflict-disconnection-only cover factorization or arbitrary-host conclusion. One-spoke exposure structure remains prospective.

## One-spoke exposure asymmetry supplied — December10,2026

PR49 headd4bd16ef9eabd93733000e9a380987cfd2b9743c supplies E1-E4 general private-pendant exposure identity and conditional template proof of the288/0 one-spoke asymmetry. Eight variable patterns exhaust all4830 choices. Every p-only choice costs1. Q-F is free only for the fifth fixed row(96);Q-E only for the first four when the remaining core edge avoids29(192). The total288 free q-only choices and4542 costly choices now have a structural matching/vertex-cover explanation. Independent21 exterior/11073 matching states,22 affected components/44296 states and9216 selection subsets check actual forced minima and literal component maps. All288 free choices inherit realizations;4342 costly choices are realized and200 remain graph-only. An independent-checker ordered-edge catalog comparison/deletion-index correction is preserved with pre-fix source/trace/hash manifest;successful evidence not overwritten. Both golden replays and all20 exact-head workflows pass. General exposure identity plus conditional template proof/finite AI separate implementations,pending distinct review;no unrestricted recovery/density,human/formal/novelty or new geometry. Prior root/baseline counts,closed17-point/two-path controls,all costs/true-t9/full ledger5642/known-optimum dependence and294/42-host scope remain inherited unchanged. Existing coordinator only;worker/access/extra-dispatch hold unchanged.

Proof LF6348621783ca7e491f17ca51dba0f0e9ffcd0e8b4c20d88b8c56abc8abff07a6 uses the pendant matching replacement identity and eight-pattern selection lemma. Literal exterior graphs have maximum-matching/equal vertex-cover witnesses before/after deleting their boundary point. CORE8 independent degree2-pair count16 and remaining-edge avoidance count48 yield96+192. Independent actual affected-cover minima agree;complete arbitrary branch-profile gluing remains prospective.

## Exact boundary-profile response supplied — December11,2026

PR50 head4f8156230a3a22b228e5991321fd3ce6d9de26cb supplies B1-B5 general exact-boundary gluing/marginal proof and three finite normalized left profile tables for all960 Q-E/Q-F choices. All26 literal left/five right catalogs and456 forced/banned exact profile constraints are checked by separate hyperedge branching and matching tables(399048 states). The three F/E0/E1 tables give conditional response rules for arbitrary feasible right profiles,including infinity,and recover96+192 free cases. 196605 numeric controls,two actual auxiliary graph countercontrols with equal scalar branch minimum15/opposite responses,and an infeasibility control pass. All960 source occurrences inherit realizations;no new coordinates. Both golden replays and all21 exact-head workflows pass. General cover theorem plus finite template tables/AI separate implementations,pending distinct review;auxiliary profiles do not assert arithmetic/full-host extension. Prior10170 choices,288/4542 one-spoke split,root/baseline/closed17/two-path controls,all costs/true-t9/full ledger5642,known-optimum dependence and294/42 source scope remain inherited unchanged. Existing coordinator only;assigned High/Medium execution remains unattested and access/dispatch hold unchanged.

Proof LF8ef9f28bfc9dd8c198bf8e3539231513283ec1f908eba30729855ea66411269a uses exact-pattern restriction/gluing and an integral minimum-attainment criterion. Finite left tables require literal26 source pieces;their456 constraints have direct covers and independent shrunken degree2 matching lower bounds. Arbitrary-branch response is proved algebraically,not inferred from196605 numeric controls. Joint53/55 criterion remains prospective.

## Joint leaf arbitrary-branch proof supplied — December11,2026

PR51 head187a4d1aa813d7db717c685f58b7636a4a2eaa49 supplies J1-J5 general four-state gluing and a conditional literal-template proof that joint53/55 excess equals max(individual excesses) for ANY branch meeting the left piece only at Z12,15,18. Missing spokes leave a standalone completion;both present force the closed17-point component,via the complete128-row selection lemma. All10170 source choices map to720 left/five right catalogs and nine normalized four-by-eight types;23080 exact constraints have witnesses and separate minima. Independent2580480 selection subsets,443204 matching states and589815 numeric branch controls pass. Actual old leaf/old root/new root minima recover9690/480 baseline responses and all prior root counts/full ledger5642. Two literal auxiliary controls refute the unrestricted joint=max rule with(a,b,c)=(0,0,1)/(1,1,2). Both golden replays and all22 exact-head workflows pass. Conditional structural theorem plus finite AI separate computation,pending distinct review;arbitrary branches do not inherit source arithmetic,maximumT9 or ledgers. Original9570 realized-source/600 graph-only choices,294/42 hosts,every full cost/true-t9/known-optimum dependence and earlier four-port/closed17/two-path/failure records remain unchanged. Existing coordinator only;assigned-seat/access/dispatch hold unchanged.

Proof LF79ecc8cda98b3839cb635c6e4d56fc00feab895f56ff636efd252f8d5fda66df uses exact forced-pattern gluing,standalone completion replacement,and the complete128-row center-mask bound[5,3,4,3,4,4,4,4] forcing variable T5,8,11,29,32 when both spokes survive. Explicit disjoint-edge lower bounds/covers give closed17 minima4,5,5,5. These yield stronger pointwise row identities;no unsupported interchange of min/max. Fresh actual old/new root minima check inherited formulas. Triple compatibility remains prospective.

## Private-completion-leaf triple census supplied — December11,2026

PR52 headb0eba75943b192c9fa5c15ab45929a51044393f6 supplies L1-L6 general distinct-private-edge matching deletion identity e(A)=nu(J)-nu(J-A),conditional component partition lemma and complete21-completion-leaf triple census. All13526100 labelled source/triple occurrences are checked:6198018 pairwise-free triples are all jointly free;9792 have free singletons but a costly pair. 679 catalogs/834 local forced constraints show at most two individually free eligible leaves per component,and those pairs cost1. This proves an exact zero-cost partition rule for ANY subset of these21 representatives;it is not a rule for other residual points/omitted centers. Independent112168 matching states,68 exact response signatures/106216 explicit labelled combinations and all10170 source maps/multiplicities agree. Auxiliary dual-claw has pairwise-free but costly triple,refuting unrestricted sufficiency. 1612185600 free source-choice/pool occurrences include empty pools;they are not minimum-cover counts or recovery credits. Both golden replays/all23 exact-head workflows pass. General identity/conditional lemma plus complete finite AI separate computation,pending distinct review. No new source obstruction/geometry,universal Helly/recovery/density,human/formal validation. Original9570 realized-source/600 graph-only choices,294/42 hosts,53/55/root/baseline counts,every cost/true-t9/full ledger5642/known-optimal31-cover dependence and earlier controls/failures remain inherited unchanged. Existing coordinator only;worker/access/dispatch hold unchanged.

Proof LF99bb7268bb182d00845404ca0e206441a2eeae51c673cf2367d1a200c85bc76f uses tau=m-nu(J),distinct private-edge deletion and component-additive costs. Complete679-catalog/834-entry checks give free-leaf counts at most2;catalogs62/70/72 are the only two-free cases and each pair costs1. Monotonicity plus additivity yields all-cardinality zero-cost partition rule;no universal Helly claim. Direct convolution and separate matching/labelled signature enumeration agree;all residual private-edge extension remains prospective.

## Arithmetic private-port higher-order obstruction supplied — December11,2026

PR53 head794c646fdd5dae1c322c9e1e71a82d8f5e899f12 supplies A1-A5 complete all-residual-private-edge census and an actual arithmetic source counterexample to enlarged pairwise private-port sufficiency. All46445454 source/triple occurrences are checked;8472 are pairwise-free but jointly costly(7992 inherited-realized/480 graph-only),on6264 selections across336 hosts. Ports3,9,15 in a literal nine-point dual-claw give whole-residual minima26 for every singleton/pair but27 for the triple. One existing101-point positive-integer host(index1,injection0,1,3,chart242) is freshly rechecked:4082925 quadruples,exact61 AP edges,maximum D3 size9,tauH31,tauR26,k4,W2821/ledger5642. 679 catalogs/9721 local constraints,112168 matching states and1335 exact response signatures/7049212 explicit combinations agree across separate implementations. Both golden replays/all24 exact-head workflows pass. Finite source counterexample/AI separate computation,pending distinct review;not an inequality/density counterexample or universal recovery/human/formal/novelty claim. No coordinate search/construction. The old21 completion domain embeds exactly and PR52 criterion/counts remain valid. Original9570 realized-source/600 graph-only choices,294/42 hosts,53/55/root/baseline counts,every cost/true-t9/full ledger5642/known-optimum dependence and prior controls/failures remain unchanged. Existing coordinator only;worker/access/dispatch hold unchanged.

Proof LF6fff343d584d13982851962b7423f72e219d8ea16d1e0ac402bc094d2f41e9ef uses distinct-private-edge matching deletion and component-additive covers. Literal claw(0,1,2),(0,3,6),(1,9,12),(2,15,18) has private ports3,9,15;its tau3 becomes4 only for the triple. Existing chart242,index1,injection013 is reconstructed with extra pinned core8-exit source LF020a42ae19aa31c9388399accf1711ee94161600b10c0ce6ca3a697558468e92. Independent all-four differences/AP enumeration,9216 D3 subsets,31-cover/lower graph and all eight actualR+ minima certify the finite arithmetic witness. No general exchange/Helly or global inequality follows.

## Complete private-point free families supplied — December11,2026

PR54 head2f8f9ddf40091e8d46256c1f6f7f42def79df42a supplies Z1-Z5 complete private-point zero-cost families and a self-contained general exchange proof,attributed to the standard matching-matroid dual/restriction. 679 component catalogs/all20384 subsets and10170 actual source products agree across direct cover branching and separate maximum-matching DP(112168 states). All9721 prior low-order entries/8472 source triple obstructions survive. All3398 exchange pairs pass;local circuit counts at sizes1/2/3/4 are667/986/87/4. The four size4 circuits are in two catalogs62/72,with384 source occurrences;no finite larger circuit. Source-weighted zero pools22672834560 include empty choices;source ranks17/19/21/23 have multiplicities3648/4872/1458/192 and basis counts sum49200. These are labeled selection/subset counts,not recovery credits or distinct minimum covers. Old21-completion restriction recovers1612185600 pools. New four-circuit ports13,16,19,55 on existing chart242/index1 choice29 have all16 actualR0 minima checked;prior geometry verifier replayed unchanged with exact pinned coordinates. A saved two-edge control refutes excess=nullity;9346 source-local mismatches confirm the distinction. Both golden replays,prior geometry replay and all25 exact-head workflows pass. General proof/finite evidence/separate AI computation,pending distinct human/formal/scientific review. No universal recovery/density or solved conjecture. Original294/42 geometry,9570/600 choices,oldR0/newR+,trueT9,every cost/fullledger5642/known-optimum and all prior failures preserved. Existing coordinator only;assigned-seat/access/dispatch hold unchanged.

Proof LF04bf48e6e608aa651ec92e18fbc57cefeea001c7fae5abb37b2e5afb23e29a24 separates private-point forcing,standard matching-matroid dual/restriction and a self-contained symmetric-difference exchange proof. Primary attribution:Edmonds/Fulkerson1965,NBS69B147-153,DOI10.6028/jres.069B.016;publisher-indexed Section1 checked,direct full-PDF parser unavailable,no novelty audit. Four-circuit incidence is from original source index1/chart242,choice29;prior PR53 geometry verifier replayed unchanged. Positive cover cost differs from zero-family nullity,including saved auxiliary two-edge control. General bound/global recovery not inferred.

## Sharp private-point positive-cost comparison supplied — December11,2026

PR55 head1e03497641001ccde595aa82e0ada159cb1c9d53 supplies P1-P5 exact maximum-matching saturation interpretation of zero-family nullity and sharp general ceil(q/2)<=e<=q private-point cost bounds. Self-contained graph proofs use classical matching augmentation(Berge1957) and preserve standard matching-matroid attribution;not a new universal weighted bound or novelty claim. All20384 source-local subsets/679 catalogs are re-solved by direct cover branching and separate weighted/cardinality matching DP(872010 states),with explicit covers,maximum free subsets and maximum matching witnesses. All9721 low-order entries,9346 excess/nullity mismatches and circuits667/986/87/4 survive;finite source maxima e5/q8. All1100 simple labeled graphs on0..5 vertices/all33867 subsets pass exhaustive matching-list versus separate DP controls;K2 shows both bounds sharp. Both default golden replays/all26 exact-head workflows pass;source/input/proof/version/argv/exits/raw+LF manifests/logs retained. General graph proof/finite separate AI computation,pending distinct scientific/human/formal review. Private-point cost is not nullity and is not arbitrary routed-center recovery. No new coordinates/global recovery/weighted density;both assignments remain open. Original9570/600 choices,294/42 geometry,oldR0/augmentedR+,maximumT9,every cost/fullledger5642/known-optimum and earlier controls/failures preserved. Existing coordinator only;worker/access/dispatch hold unchanged.

Proof LF40b753bcde6bcec2f4054d1db74126067106ebacd36e7a7d2fbe0e0ec0f2dc46 uses exact maximum-free-subset definition and a self-contained maximum-matching augmentation argument. Standard augmentation attribution:Berge1957,PNAS43(9)842-844,Theorem1p843,DOI10.1073/pnas.43.9.842;NLM metadata/primary scan text checked,no novelty or scan redistribution. P3 needs distinct-edge private forcing/point-degree<=2;arbitrary forced degree2 points or grouped OR-demands do not inherit that specialization. Next exact |F|-|B(F)| correction is prospective.

## Arbitrary-point forcing and grouped-demand distinction supplied — December11,2026

PR56 head9eddbf12d80aa8452bc63d8812eb3def48323781 supplies AF1-AF5 exact arbitrary-point forcing and grouped OR-choice identities. For nonempty-edge degree<=2 H,the excess is |F|-|B(F)|+nu(J)-nu(J-B(F));the private distinct-edge case keeps its zero correction. Direct forced covers and separate intersection matching DP check29136 actual empty/single/pair sets on679 catalogs,including isolates,twins and degree2 points;all6045 prior private entries recovered,112168 matching states checked. Uncorrected matching loss differs in13696 cases;all hit-edge/correction/excess/degree maps,histograms and explicit covers retained. All307 labeled linear3-uniform degree<=2 hypergraphs on0..6 vertices/all6454 forced sets pass separately enumerated domain/brute-cover controls. A six-point residual OR-control has four pair demands:every proper subfamily free,all four cost1,forcing union cost2;all16 minima independently checked. It is an auxiliary constraint example,not original-source/arithmetic/center-extension or ledger evidence. Both default golden replays/all27 exact-head workflows pass;source/input/proof/version/argv/exits/raw+LF evidence retained. General elementary proofs/finite separate AI computations,pending distinct scientific/human/formal review. No new geometry/coordinates/global recovery/universal weighted bound. Both assignments remain open. Original294/42 geometry,9570/600 choices,oldR0/augmentedR+,maximumT9,every cost/fullledger5642/known-optimum and all historical failures preserved. Existing coordinator only;worker/access/dispatch hold unchanged.

Proof LF5d252a84d59540f6deca727443db661a4f8bf932945e101f9b4eddab8bcc081d uses elementary forced-cover decomposition and the pinned degree2 cover/matching identity. Correction |F|-|B(F)| handles isolates,private twins and shared degree2 points. Grouped demands require a minimum over choices;four pair groups on two disjoint triples refute union forcing/pairwise-or-triple sufficiency for that auxiliary constraint control. It carries no source/arithmetic/ledger assertion. Next full-host grouped cube requires separate cover minima because adding pairs can raise degrees.

## Actual arithmetic grouped-recovery cube supplied — December11,2026

PR57 headb1ee8297655fad781c3978eb083970e719ed2eb5 supplies GC1-GC6 general full-cover partition identity and complete actual grouped-recovery cube for one saved maximumT9 in existing arithmetic H+101/index1/injection013/chart242. All512 literal omission patterns agree across edge branching6363 states and separate vertex include/exclude6600 states,with exact minima/lower bounds,attachment maps and residual/lifted covers. Actual free omission sets are NOT a matroid:I={7},J={5,10} free,but I+5/I+10 cost1. Six pairwise-free triples cost1,including{5,10,17}. Private-point matroid theorem remains valid. 72 zero subsets,11 maximal free4-sets,54 maxcredit4 patterns;singleton29 cost2,allT cost6/credit3,and332 joint costs exceed singleton sums. This is not an enumeration of all minimum covers or a weighted/density counterexample. Fresh unchanged geometry replay checks4082925 quadruples/exact61 AP edges/true maximumD3=9/tauH31/tauR+26,coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb;W2821/fullledger5642 unchanged. TERMINOLOGY.md explicitly supersedes pinned proof phrase Sidon pair sums:only5050 unequal-index sums are checked,no full-host Sidon assertion;all proof/evidence pins and math unchanged. Both default golden replays/geometry gate/all28 exact-head workflows pass. General identity/finite actual arithmetic evidence/AI separate computation,pending distinct scientific/human/formal review. Both assignments/universal recovery/density remain open;oldR0/R+,294/42 geometry,9570/600 choices,every cost/known-optimum and prior failures preserved. Existing coordinator only;worker/access hold unchanged.

Proof LF6b6482860a195e7ce7ff0b4eee4eaa59bbbf17f7921ea2e14be64811d4c22142 plus explicit TERMINOLOGY.md clarification. Geometry gate LFcb2dac4670064537a8f60ce988626b65483b3130d783b572e2d35746b7e3606f freshly replays pinned old arithmetic verifier. Exact cover branching recurrences,not degree2 matching shortcuts,certify grouped minima. Matroid exchange I7/J5,10 and costly triple5,10,17 are actual-host omission constraints. No new coordinates or universal weighted closure.

## All maximum-center choices checked — December11,2026

PR58 headf2bdfd31eeb14deb34f72142cbc7921b5b534051 supplies AMC1-AMC5 complete all-maximum-center grouped cubes on existing arithmetic H+101/index1/injection013/chart242. Actual conflict graph maximum9/all45 choices are independently enumerated,matching inherited original-index1 choices;all23040(T,S) minima agree across edge branching455672 states and separate vertex branching348378 states,with9216 independent-set subset states. Residual baseline tau25/26/27/28 occurs20/16/7/2 times,so maxcredit k(T)=3/4/5/6 varies despite allT having maximum size9. Only4 of45 zero-omission families fail exchange;17 ordered cost signatures. Aggregate minimal costly sets sizes1/2/3=140/156/72,and9456 costs exceed singleton sums. All512 prior saved-T results,point/source/attachment maps,constraint LF hashes,exact lower bounds and residual/lifted covers are recovered/retained. Best-center choices saved;pattern counts are not all minimum-cover counts. Fresh dated geometry gate LF061cbd2c33ddbeb4692d12da1c7efd842a09cbc346fee50b80bf439b18bfa3dc checks4082925 quadruples/exact61 AP edges/true maximumD3=9/full tau31;coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 fixed. Only unequal-index pair sums tested;host not asserted Sidon,no new coordinates. Both golden replays/geometry gate/all29 exact-head workflows pass. Finite one-host/all-T arithmetic evidence/AI separate computation,pending distinct scientific/human/formal review;universal recovery/density/both assignments open. Original294/42 geometry/9570-600 choices,oldR0/R+,trueT9/every cost/known-optimum and prior failures preserved. Existing coordinator only;worker/access hold unchanged.

Proof LFce965e4e8bcecbe08b0bcd5b42fdc7804c913f062c6b04b17d167e526dffb7da. Producer maximum-independent-set include/exclude versus separate complete component-subset inventory;distinct exact cover recurrences carried from PR57. Fresh dated geometry gate LF061cbd2c33ddbeb4692d12da1c7efd842a09cbc346fee50b80bf439b18bfa3dc. No assumption of uniform tauR26/k4. Ancillary full-demand graphs connected,so component factorization cannot simplify them;conditional articulation profiles are prospective,not a universal template theorem.

## Conditional articulation profiles supplied — December11,2026

PR59 headd2788ee51fa12564d6dcab897d7cbdf9ec71b177 supplies AP1-AP5 general conditional forced/banned articulation gluing and complete saved-T local profiles. Recursive cuts and independent Tarjan/every-point deletion verify46 bags/37 articulations;largest mixed-constraint bag17 points,8 boundary points,4 direct center activations. All4338 profiles(3802 feasible/536 infeasible) agree across exhaustive131600 local subsets and independent forced/banned vertex branching341 states. Tree messages and separate factor elimination8704 calls/118272 steps recover all512 actual costs/covers,including every incoming root message/all131072 root values;192 exact response signatures. Literal triple5,10,17 proper-pair optimal boundary masks{65},{64},{64,192} have empty intersection. Individual7/10 masks69,197 overlap but jointly cost27,so common boundary membership alone is insufficient without joint activation-dependent profiles. Auxiliary overlap/infeasibility controls retained. Fresh dated geometry gate LFa2a8ef5aacae2dea55536a357b0cd80aec9a97470623556e59ee7c589c29d91b checks4082925 quadruples/exact61 AP edges/true maximumD3=9/full tau31/original residual26;coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 fixed. Only unequal-index pair sums checked;host not asserted Sidon,no new coordinates. Both golden replays/geometry gate/all30 exact-head workflows pass. General conditional proof/finite saved-T arithmetic profiles/AI separate computation,pending distinct scientific/human/formal review;no arbitrary-host template exhaustion or universal recovery/density. All45T baseline25..28/k3..6 variation,oldR0/R+,every cost/known-optimum/trueT9,294/42 geometry/9570-600 choices and earlier failures preserved. Existing coordinator only;worker/access hold unchanged.

Proof LFbc115005c359824fb24e000d21eed5af8f81792a9af1ec3fe4f0b0d0c9f5a651;priorPR50 exact profile gluing acknowledged. Tarjan1972 standard DFS biconnectivity attribution,SIAM DOI10.1137/0201010,publisher metadata checked,no novelty/full-literature audit. Verified bag/edge ownership and tree conditions replace any unverified template inference. Fresh geometry gate LFa2a8ef5aacae2dea55536a357b0cd80aec9a97470623556e59ee7c589c29d91b. Next one-incidence normalization is prospective;two-incidence/negative-weight guard required.

## Conditional zero/one weighted-core normalization supplied — December11,2026

PR60 head060e2a3164bbad56dcf2799d1af2e518221301d9 supplies WN1-WN5 general conditional one-incidence exterior slope delta in{-1,0},tau(S)=K(S)+g_a(epsilon),and zero-weight edge-deletion identity. Two literal reconstructions partition75 exterior points into8 branches,each with exactly one potential incident constraint. Complete2097152 core subset/activation trials give4096 exact boundary profiles/all4096 abstract weighted responses;independent vertex recursion confirms every profile/deletion value and cover. Shortest-edge552 states and independent vertex branching8495 states recover all512 actual messages/K/epsilon/costs/residual and lifted covers. There are128 normalized(a,epsilon) states versus192 absolute signatures;actual slopes-1/0 occur1600/2496 times,72 zero-extra subsets. Two-incidence delta=-2/negative isolated boundary weight and singleton/additional-ban infeasibility controls retained;abstract vectors are not asserted arithmetic-realizable. Both golden replays,fresh pinned geometry gate LF26d3dc92cfa1f6cd76e34d4c9e3b2217fe2d04dc47981a8c956e2735ee190747 and all31 exact-head workflows pass. Geometry checks4082925 quadruples/exact61 AP edges/true maximumD3=9/full tau31/original residual26;coordinates LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 fixed. Unequal-index pair sums only,no full-host Sidon/new coordinates. General conditional proof/finite saved-T evidence/AI separate implementations,pending distinct scientific/human/formal review;both assignments/universal recovery/density/prescribed extension/sharp5/9 open. All45T baseline25..28/k3..6 variation,source costs/known optimum,oldR0/R+,294/42 geometry/9570-600 choices and earlier failures preserved. Existing coordinator only;worker/access hold unchanged.

Proof LF0efa7bec5fd581214077b9b5276a891818d56c43a44594e7b13553b523897940;PR59 AP2 restriction/union gluing acknowledged. Elementary add/remove-one-point proof,not a novelty assertion. Source sixpins checked. The two-incidence delta=-2 and negative isolated point guard prevent unqualified zero-weight deletion. All45-T transfer remains prospective.

## All45 maximum-center signed cores and actual negative weights supplied — December11,2026

PR61 head0e757449f2afc6cf0740cf4bcf90c94555e6ad55 supplies AC1-AC4 general conditional signed core identity tau(S)=K-L+tau(core edges not hit by nonpositive-weight boundary points),with epsilon=m0-m1 in[0,d],L=sum max(epsilon-1,0). Complete all45 maximum-center audit recovers all23040 actual costs/messages/conditional/residual/lifted covers. Independent maximum-center enumeration9216 states,recursive cuts versus lowlink/every-point deletion/tree/ownership agree. Nine labeled root shapes have16/17/21/22/23/26 points(multiplicities5/5/5/10/10/10),not a single17-point core. Potential d1/d2 occurs340/30 times;25 roots have d<=1 everywhere,20 do not. Actual epsilon0/1/2 occurs118528/69632/1280 times. Exactly10 roots(tid20..29) need negative weights,128 cases each,L1;unsigned deletion overestimates each by1. Actual witness tid20,S29,boundary32 has messages(3,1),K23,L1,unit core5,g4,tau27 versus unsigned28. Source host already arithmetic;this is a mixed-constraint profile,not a standalone host/new universal counterexample. Producer5526 shortest-edge states and separate direct signed vertex recursion90732 states verify all cases,retaining negative isolated points. There are3077(T,a,epsilon) states. Both golden replays,fresh geometry gate LFee64ab0d39b461380646e5389c0a81fc5583bc64162906324ef037d04b2b1205 and all32 exact-head workflows pass. Geometry4082925 quadruples/exact61 AP edges/true maximumD3=9/full tau31/original residual26,coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 fixed. Baseline25..28/k3..6 multiplicities20/16/7/2,saved72 zero masks,oldR0/R+,every source cost/known optimum,294/42 geometry/9570-600 choices,unequal-index terminology and all failures preserved. Conditional general proof/finite evidence/separate AI implementations,pending distinct scientific/human/formal review;no arbitrary-host exhaustion/global recovery/prescribed extension/universal bound,solution or sharp5/9. Existing coordinator only;worker/access hold unchanged.

Proof LF93c9d4f03f34190de0a8e3dbe0364906fb8cf3b9074a17a150e8996554fe9458,PR60 WN1/WN2/PR59 AP2 acknowledged. Exact negative-point inclusion and restriction/union prove signed identity;separate direct weighted branching checks all actual minima. Repeated exterior components at one boundary are grouped before subtracting its cost once. Next symbolic seed is prospective.

## Complete double-incidence profiles and two six-point identities supplied — December11,2026

PR62 head7ac2b49d14dfa0fd76dc0c2ae044a42c3e0b7677 supplies DI1-DI5 conditional component additivity/Boolean inversion/two six-point profile identities and complete30 d2 branch occurrences across20 roots. Exhaustive266880 whole-branch subsets give520 activation rows/1040 conditional minima;8480 component subsets give300 rows. Independent vertex recursion632 states/direct Boolean inversion verifies all covers/lower bounds/formulas. In480 two-component activation states,savings never simultaneously1;global shared bits retained. Ten six-point branches split into5 familyA/5 nonisomorphic familyB exact bijections,with equal m0=1+2x+y-xy,m1=x+2y-xy,epsilon=1+x-y. Initial uniform-A transfer rejected at tid21/boundary29;failed source/proof/I-O/argv/version/date/exit1/raw+LF logs/hashes preserved,corrected exact A/B matching independently checked. All15360 affected message references agree;substitution into pinned prior unit-core minima/unaffected messages reconciles23040 costs/covers,1280 L1 negative cases/unsigned overestimate1. This is not a new independent whole-host minimization. Both successful record/default golden replays,fresh geometry gate LF867ea63dce3898e153c381149dac450c6227976d93ae0f6b5e2195e0e95d00d0 and all33 exact-head workflows pass. Geometry4082925 quadruples/exact61 AP edges/true maximumD3=9/full tau31/original residual26;coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 fixed. All45 baselines25..28/k3..6 multiplicities20/16/7/2,saved72 zeros,source costs/known optimum,oldR0/R+,294/42 geometry/9570-600 choices,unequal-index terminology and prior failures preserved. Conditional general local identities/finite evidence/separate AI implementations,pending distinct scientific/human/formal review;both assignments/universal/global recovery/prescribed extension/sharp5/9 open. Existing coordinator only;worker/access hold unchanged.

Proof LF47bd2ed359ac455fcf2b2defb7c105fff184675522960813b47aef4db43ad1ee;PR61 roots/signed identity/core minima inherited explicitly. DI2 four exact lower/upper-bound cases apply to both A and B,not arbitrary extra constraints;Boolean inversion proof self-contained. Failed uniform-A claim superseded/preserved.

## One-incidence minimum-cover unions supplied — December11,2026

PR63 headec0bd1481902b9dfddcf2a2eb558596dfab6c927 supplies MU1-MU5 general conditional one-incidence criterion:m1=tau(E0),m0=tau(E0 union{D}),epsilon1 iff every minimum cover ofE0 avoidsD,or D misses unionU of all minima. Inactive incidence epsilon0;nonempty alternatives/no-extra-bans/unit costs explicit. Forced-point union certificate acknowledges PR56 AF1. Two literal reconstructions verify380 one-incidence components,excluding10 connected d2 A/B pieces. All2510 local activation rows/5020 conditional minima pass;38780 forced-point queries/shortest-edge12299 states agree with separate direct tied-optimal-family vertex recursion34318 states and explicit covers/lower bounds. Epsilon0/1 occurs1629/881 times. One-saved-cover/intersection shortcut refuted by E0={{u,v}},D={u}. E0 maxdegrees0/1/2/3 occur80/423/1418/589:1921 matching-eligible local states,589 outside that additional degree hypothesis;union proof itself has no degree restriction. All194560 global component/184320 aggregate message references agree;explicit new residual/lifted covers reconcile23040 costs via inherited checked core minima/d2 profiles,not new independent whole-host minimization.1280 L1 negative cases remain. Both record/default golden replays,fresh geometry gate LF92a7d76b85388a897c5a67473f73a55e72aff01b205daa4b93b7f099d0118e7d and all34 exact-head workflows pass. Geometry4082925 quadruples/exact61 AP edges/true maximumD3=9/full tau31/original residual26;coordinate LF30e8568b7ad18bf623977f0c0bb63531ddbbae3bd088a3dd5c1414445b7736fb,W2821/fullledger5642 fixed. All45 baselines25..28/k3..6 multiplicities20/16/7/2,saved72 zeros,source costs/known optimum,oldR0/R+,294/42 geometry/9570-600 choices,unequal-index terminology,d2/faileduniformA and earlier failures preserved. Conditional general proof/finite evidence/separate AI implementations,pending distinct scientific/human/formal review;both assignments/universal/global recovery/prescribed extension/sharp5/9 open. Existing coordinator only;worker/access hold unchanged.

Proof LFfc09deb63960ca98cb833f6756dfc624dd5089d1bde2f503d3e3e3433ad90524;PR56 AF1 forced-point deletion acknowledged. Quantifiers use union of all minima,not intersection/one optimum. PR61 core/unit minima and d2 profiles remain inherited. Matching AF2 application is prospective and excludes589 degree3 states.
