# Claims register — Phase XXVII recovery

Active classifications below supersede conflicting historical labels; original reports are preserved.
Evidence revision: PR #8 `3365edd2dda8445b60376f3c76df69041c1fdacd`, using exact PR #6/#5 sources.
Audit context: Codex coordinator plus one inherited-context audit agent. This is AI auditing,
with independent code implementations where specified, not independent human review or formal verification.

| ID | Statement and exact scope | Classification / audit outcome |
|---|---|---|
| RS-C0001 | Every real (4,5)-set has a Sidon subset of density at least 9/17. | General mathematical proof in external literature; historically reproduced by project; primary statement/derivation checked this recovery, not a new full audit of Henning–Yeo. |
| RS-C0002 | Public 9001/17000 lower bound. | General mathematical proof (publicly reported classification only); not independently reproduced here. Neither verified nor refuted by this audit. |
| RS-C0003 | Universal 300τ≤88n+53m. | Conjectural / outstanding proof obligation. |
| RS-C0004 | Sharp constant equals 5/9. | Conjectural; no solution claimed. |
| RS-C0005 | Exactly ten connected linear 3-uniform Δ≤2 positive-L types: eight saturated trees (including one-edge singleton), CORE8, EXT14. | Finite computational result with general reduction using Haxell–Scott; AI-audited. Original complete non-tree search replayed; independent tree census/necessary rows reproduced. |
| RS-C0006 | Centered CORE8 exclusions/leftovers are 6/9 and 12/22; full-host F7 are 10/5 and 20/14; hereditary+F7 leftovers 0/4. | Finite computational result; two implementations agree. The single-induced-edge recognition rule is refuted/superseded. |
| RS-C0007 | Pure CORE8 α≥252n/475. | Conditional theorem; AI-audited proof and exact algebra. Requires linear subcubic 3-uniform host, degree-three T with every edge meeting T at most once, pure CORE8 H−T, hereditary m(S)≤|S|−2 for |S|≥2, n>0, m≤n. |
| RS-C0008 | Saturated tree rank 0–4 counts 1/1/1/2/3. | Finite computational result; independently reproduced, supported by general dual/incidence equivalence proof. Ordinary-tree-only exhaustion is refuted. |
| RS-C0009 | Missing rank-four witness (27,13,9,365,12), connected 28-point host t=1,k=0,W=312. | Finite computational result; exact hitting-set and integer AP/(4,5) checks independently reproduced. No weighted counterexample or minimal-counterexample status. |
| RS-C0010 | TCP1/2; tree/one-edge-singleton forest TOL1. | General mathematical proofs with finite claw lemma, AI-audited within stated tree/forest scope. F7-free condition needed for the post-F7 conclusion. |
| RS-C0011 | At most one obstructed selected center localized per tree connector, with all endpoints in the tree/one-edge-singleton forest. | Conditional theorem: degree-three selected centers with each edge meeting the selected set at most once, linear subcubic host, and hereditary bound, or connectedness plus global m≤n−2. Global-count-only disconnected version refuted. |
| RS-C0012 | Individually obstructed centers pair CORE8 components in a matching. | Conditional theorem; AI-audited using exact finite lemma, linearity, Δ≤3, independent degree-three centers and hereditary bound. |
| RS-C0013 | Four surviving two-core-plus-center hosts have integer (4,5) realizations, all consuming vertex 4 in both cores. | Finite computational result; original rational search replayed; all four output certificates independently checked. No prescribed global extension claim. |
| RS-C0014 | Mixed GOL1, EXT14 localization/capacity, mixed simultaneous recovery, global χ≤8/291 estimate. | Conjectural / open. Prior ESTABLISHED labels are superseded for active use. Pairwise compatibility is insufficient. |
| RS-C0015 | 15/28 and 17/32 conditional densities and older CSR1/NRF claims. | Conditional theorem (source-reported classification); not re-audited in this recovery; not universal. |
| RS-C0016 | Self-similar upper construction supports 5/9. | General mathematical proof (source-reported construction only); not independently re-audited here. Does not prove a matching lower bound. |
| RS-C0017 | ΣL=53p+2D+600k. | General mathematical identity for independent degree-three T with edges meeting T at most once; direct substitution audited. No extra isolate subtraction. |

No claim in this recovery receives the classification Independently human-reviewed result or Formally verified result.
Full assumptions, proof texts, code, counters and evidence: audits/recovery-2026-12-04/PHASE_XXVII_COMPLETE_REPORT.md.

| RS-C0018 | Total number of obstructed centers with endpoints in the tree/singleton forest is at most its connector count. | Unqualified statement refuted/superseded by F7. Conditional theorem only with explicit F7-free host plus all independent degree-three-center, linear/subcubic, tree-forest endpoint and hereditary-or-connected/global assumptions in docs/tol2-scope-correction.md. Localized-only RS-C0011 survives. Independent delta review requested; no human/formal validation. |

## Phase XXVIII initial deliverable — AI audit of9c430fb

| ID | Statement | Classification / limits |
|---|---|---|
| RS0003-JW1 | k=max over residual covers C of satisfied centers minus cover excess; equivalently optimize routed endpoint forced-cover costs. | General mathematical proof (elementary exact identity), AI-audited under every edge meeting T at most once and the stated finite-host definitions; not human/formally certified. |
| RS0003-JW2 | All-positive arithmetic fixture has pairwise but not triple minimum-cover recovery, k2. | Finite computational result and counterexample to that specific pairwise-center shortcut; original replay and independent routed-cost/certificate checks agree. No refutation of a graph on concrete assignment states or mixed universal closure. |
| RS0003-JW3 | Nonpositive fixture has zero minimum-cover recovery yet actual k1. | Finite computational result and counterexample to minimum-cover-only equality for arbitrary residuals; independent check agrees. No weighted counterexample. |
| RS0003-JW4 | 2W=17p-72t+600k+sum(36pK-LK). | General mathematical proof (direct accounting identity), AI-audited under independent degree-three centers with at most one per edge. No closure inequality follows by identity alone. |

All four retain the source handoff assumptions and open gaps. Original author ESTABLISHED wording is not independent human/formal validation. Source report and verifier are preserved; independent audit evidence is in audits/phase28-rs0003/.

## Second hourly audit checkpoint — December4,2026

PR17 independently audits E8-E11 at source79e39f8dc7502ca3a5ec708995ef56ad362a6e38: higher EXT14 interfaces and CORE8 low-rank controls. All original replay groups pass; separate graph counts,492 patterns, two full-product classifications and7,220 hereditary controls agree. It supports the precisely scoped nonisolated EXT14 cap, without human/formal certification or simultaneous recovery. See [full audit](https://github.com/RocketSloth/erdos-757-research/pull/17). E12-E17 and later PR13 proofs remain submitted/pending distinct audit.16 internal arithmetic rows remain undecided; no numerical ledger change.

## E12-E17 independent audit checkpoint — December4,2026

PR18 audits source817c171f: all eight CORE8/tree domains have independently reproduced complete obstruction sets and zero cross obstructions; all1,572 pair candidates agree. E15 b<=r+floor((a-y)/2)+2e-z and E17 y+2z<=e are AI-audited conditional counts under the exact linear/subcubic/F7-free/hereditary/nonisolated endpoint hypotheses. They do not bound joint recovery k or close unrestricted RS-C0014/global density. No arithmetic conclusion is added for32 mixed or16 prior internal cases. Human/formal review remains separate.

## Later RS0003 proof audit — PR19

Source1d760097 FC1-FC4/SF1-SF4/SL1-SL4 is AI-audited in PR19: exact forced-cost and layered encoding identities, incidence-tree blockers, bounded rank3/4 truncation, finite actual spoke forcing, normalized unit-marginal sponsor envelope,57/64 fixed-pool retention cap and173/8 expected rank3 reserve. The proof hypotheses and independent finite coverage are explicit in that report. This does not establish a universally certifying pool, joint/global closure, new density, human review or formal verification. Previous initial-source audits remain preserved.

## Finite joint arithmetic and recovery — PR20

At submitted RS0004 source817c171f, all16 IC and16 IE combinatorial survivors now have joint integer-coordinate realizations. Independent full geometry/host checks and exact cover computations give forced extras(0,1,1,1) by kept-out center mask and recovery k=1 for each host; IC has(n,m,tauH)=(24,19,9), IE=(30,22,11). This is a finite candidate-list result, not a general packing/closure theorem.80 II pair survivors and the separate16 older undecided internal rows are untested/unresolved here. No universal ledger, human review or formal certification change.

## Finite internal-pair arithmetic limits — PR21

At source817c171f, the80 II combinatorial survivor graphs all have independently computed tauR5,tauH6,k1 and forced-extra profiles(0,1,1,1). Within512 full-host midpoint trials each,72 now have exact joint integer-coordinate certificates and8 remain undecided; zero impossible results. The8 unknown graphs are not certified arithmetic hosts. This is a finite list result, separate from PR20 mixed pairs and the older16 undecided individual/internal rows. No global packing/weighted closure, universal numerical bound, human review or formal certification follows.

## Completed finite II classification — final PR21

The initial512-budget checkpoint is preserved and superseded for its8 unknown rows. Final audit7ec3904 independently exhausts all3232 injective full-host midpoint choices of representative45, without the submitted component filter. Complete exact kernel bases force692 coordinate and2540 pair-sum collisions. These violate necessary(4,5) conditions. Explicit verified16-vertex edge maps transfer the obstruction to all8 exceptional rows. Thus the80-row II list has72 exact integer realizations and8 excluded cases. Three actual positive orientations pass as controls. This is a finite exhaustive computational result/AI audit, not human/formal certification, general closure or a universal numerical bound. The separate16 older individual/internal rows remain undecided.

## Complete finite rank-two arithmetic backlog — PR22

At research817c171f the16 older ext-rank2 tree-internal rows (raw152,153,159,160,168,169,175,176,183,184,187,188,191,192,195,196) are excluded from any(4,5) realization. Independent complete enumeration of4149 local middle assignments gives432 coordinate and3717 pair-sum obstructions, all rank10, and explicit checked maps cover all16 full source hosts. Three actual positive certificates pass geometry/algebra controls. The initial128 and4096 cutoffs are preserved but are not the proof. This closes that finite backlog; prior96 positive ext-rank2 certificates are unchanged. General recovery, higher-rank internal arithmetic, human/formal certification and the universal numerical ledger are unchanged.

## Finite rank-three-path arithmetic classification — PR23

At research817c171f, all96 admissible tree-internal path rows are classified:72 full30-point integer realizations,24 excluded by explicitly verified embeddings of a7-edge/10-point AP obstruction. Independent geometry checks1,973,160 full and73,150 local four-point subsets; all96 graph minima tauR10,tauH11,k0 are checked. The282-case minimal obstruction is complete;1037 bounded construction trials/24 then-unknown records remain preserved, not used as nonexistence proof. The distinct96 rank-three-star rows remain arithmetic-untested. This is finite computation/AI audit, not global closure, universal numerical improvement, human review or formal certification.

## Finite rank-three-star arithmetic classification — PR24

At research817c171f all96 admitted internal star rows are separately classified:72 full30-point integer realizations and24 exclusions by checked10-point forbidden-pattern embeddings. Star labels include connector{2,15,18}, not path{4,15,18}. Recomputed3072 automorphisms give four24-row orbits;260 bounded trials retain their cutoff. Independent geometry/cover/host checks and complete282-case minimal obstruction give the final verdicts, not a path transfer or cutoff inference. Excluded graphs remain nonarithmetic; rank-four/internal and general/global/universal obligations remain open. No human/formal certification or new numerical bound.

## Finite rank-four block-branch arithmetic — PR25

At research817c171f the128 admitted internal block-branch rows are classified:96 full36-point integer realizations,32 checked exclusions by injective10-point forbidden-pattern embeddings. New local28/full36 labels,2048 automorphisms and20 orbits are verified; no lower-rank transfer is assumed. Independent checks cover5,654,880 full and327,600 local four-point subsets, all128 graph hypotheses/minima tauR12,tauH13,k0 and explicit maps.1071 bounded trials/cutoffs are preserved, not nonexistence proof; complete282-case minimal obstruction supplies exclusion. Excluded graphs are not arithmetic examples. Other rank-four templates, general/global recovery, human/formal certification and the universal numerical ledger remain open/unchanged.

## Finite rank-four connector-path arithmetic — PR26

At research817c171f all128 admitted connector-path internal rows are classified:96 full36-point integer realizations and32 checked exclusions via injective10-point forbidden-pattern embeddings. Literal012,034,156,378 expansion, local28/full36 dimensions,512 automorphisms and21 orbits are independently checked for this template. Separate validation covers5,654,880 full/327,600 local four-point subsets, every raw row/map/hypothesis and exact graph tauR12,tauH13,k0. All1299 bounded trials/five cutoffs are preserved; complete282-case minimal obstruction supplies exclusion. Excluded graphs are not arithmetic examples. Connector-star arithmetic, general/global recovery, human/formal certification and the universal numerical ledger remain open/unchanged.

## Finite rank-four connector-star arithmetic — PR27

At research817c171f all128 admitted connector-star internal rows are classified:96 full36-point integer realizations and32 checked forbidden-pattern exclusions. Literal012,034,156,278 labels, local28/full36 dimensions,3072 automorphisms/11 orbits and all128 raw cases/maps are verified anew. Separate checks cover5,654,880 full/163,800 local four-point subsets and exact graph tauR12,tauH13,k0. Complete282-case obstruction supplies exclusion; all778 trials/three cutoffs are preserved. Excluded graphs are not arithmetic examples. A frozen18-file/58-record input inventory prepares coverage reconciliation but proves no census-wide coverage. Both assignments, arbitrary-rank/general/global recovery, human/formal certification and universal numerical ledger remain open/unchanged.

## Stored finite arithmetic evidence coverage — PR28

At research817c171f, PR28 reconciles 18 source files/58 records,27 canonical top-level row tables and4488 row instances:3264 filtered,1224 admitted;952 integer links,176 prior exclusion links and96 unmapped instances (32 CORE8+rank1 tree,64 CORE8+rank2 tree). Auxiliary31 summary/projection/nested-certificate records do not add canonical row counts. Labels/path/record/raw-row identity and whole-row digests are pinned; audit-list indices are not confused with raw source indices. Existing geometry and complete obstruction proofs are reused explicitly, not newly proved here. The96 gaps are missing registered evidence links, not new impossible/undecidable cases. No prior classification is withdrawn and no assignment/general/global/universal or human/formal completion follows.

## Low-rank restrictions and finite stored-table closure — PR29

All96 PR28 gap identities are now classified: rank1 has24 actual18-point integer restrictions/8 local exclusions; rank2 has48 actual24-point restrictions/16 local exclusions. Separate exact geometry583,488 four-point subsets, all labels/maps/host hypotheses and graph tauR6/H7 or8/H9,k0 pass. Complete282/4149 midpoint proofs are rerun on correctly scoped10/16-point forbidden patterns; parent nonrealizability alone is never used to exclude a smaller host. Updated coverage changes exactly96 row links/two domain summaries, preserving4392 other rows/58 record inventories and the old ledger/gaps. All1224 admitted instances in27 stored canonical tables link to1024 integer/200 excluded verdicts, zero unmapped. This is not arbitrary-rank/host completeness, assignment/global/universal closure or human/formal certification. The next E15 equality candidate remains unverified.

## Finite scoped E15 count-equality witness — PR30

One actual positive-integer(4,5) host has(n,m,t)=(43,34,4), three H components and residual TREE+CORE8+CORE8+EXT14. All four selected centers are individually obstructed, so(r,a,e,b)=(1,2,1,4),y=z0 attains the scoped E15 refined/coarse count4. Complete direct cover enumeration and16 omitted-center cost profiles/6561 endpoint routes give tauR14,tauH17,k1; weighted slack486>0. All full geometry/host/selected-center hypotheses are checked. This establishes one disconnected equality point, not connected-host/all-parameter sharpness, joint recovery, assignment completion, new numerical bounds or human/formal certification. Original E15/table/coverage sources stay intact. Affine gluing/equality-family implications remain a separate unproved next task.

## Explicit affine gluing and scoped equality families — PR31

Classification: written proof supplied/AI proof audit,pending distinct review; no novelty/human/formal certification claim. For finite integer sets A_j in[1,M], B=4M+6,f_j(x)=B^(2j)(B+x) separates proper coordinate/signed-distance forms with coefficient l1<=4M+4 by integer leading-term domination. Exact disjoint AP graphs and(4,5) iff inputs satisfy it follow, including the3+1 split. Finite checks513,144 forms/74,292 fours support but do not prove the arbitrary-M statement. Verified atoms plus explicit disjoint-hypothesis/cover proofs yield every nonnegative(r,a,e),not all zero, with a=2p+epsilon,b=t=r+p+2e,y=z0,tauR3r+6p+5e+3epsilon,tauH4r+7p+6e+3epsilon,k=e. This attains the scoped E15 expression on that slice; families are generally disconnected. Weighted slack51r+85p+350e+69epsilon>0; no universal numerical/joint/global improvement. Positive-y/z and scientific distinct review remain separate.

## Shared EXT14 triple classification — PR32

All9216 labeled I-E-I choices on two EXT14s from source817c171f are checked.64 pass graph hypotheses and all64 are connected31-point integer(4,5) hosts; remaining9152 fail degree capacity. Exact tauR10,tauH12,k1, all eight extra costs[0,1,1,2,1,1,1,2], E15 equality at e2,z1,b3 and slack453 are independently checked. Finite computation/AI audit pending distinct review; a positive-z connected count-equality point, not arbitrary connected sharpness/global recovery/universal density. Positive-y/z all-parameter construction remains prospective. Prior source1224-row coverage unchanged; no human/formal promotion or own approval.

## Refined E15 equality families — PR33

Scoped mathematical proof supplied,AI audit/checks,pending distinct review: every nonnegative r,a,e,y,z with a>=y,e>=y+2z,r+a+e>0 is attained by a positive integer(4,5) host with exact E15 b=t=r+floor((a-y)/2)+2e-z and actual k=e-z. Six literal atoms and uniform gluing,host/cover/obstruction proofs are supplied. Generally disconnected; positive slack and even positive pre-recovery ledger show this does not test low-slack pool existence.15 actual examples/9,754,613 fours and fresh six-atom minima checks support finite premises,not arbitrary-M/parameter extrapolation. No universal/human/formal/novelty/approval/merge promotion. Global recovery remains open; next singleton exact-loss target is prospective only.

## Singleton exact short loss — PR34

Scoped proofs S1-S4 supplied/AI checks,pending distinct review: exact arbitrary independent-retention singleton expectation; under vertex-capacity2 an exact nonnegative SL1-envelope gap and sharp uniform envelope at each of19 feasible(s,L) classes; conditional mixed fixed-pool ledger substitution with no double counting or dropped nonpositive costs. Complete100-pattern abstract local atlas from2187 vectors,1015 sponsor subsets and800 rational probability checks; separate1716-multiset enumeration/full-cover oracle/polynomial expansion agree. Finite maximum half-retention overpayment111/64 at pattern1998. No actual full-host attainability, certifying-pool existence, universal density, human/formal/novelty/approval/merge promotion. New interval-ledger model remains prospective and count-only.

## Abstract interval and retention alignment — PR35

Scoped proof supplied/AI checks,pending distinct review: the pinned c7,t6 fixed-request uniform ledger is<=-188 for all p in[0,1/2],by two exact rational Bernstein cells. For each triple of six-sponsor pair matchings, the[0,1/2]^6 maximum is-398+150(1+m),where m is greatest pair multiplicity. Complete normalized225 alignment cases yield32/168/25 maxima-98/52/202,with14400 corners/subset costs independently checked. This concerns the fixed abstract request model,not actual H or every route/pool. Outside-box one-center deterministic retention yields202 and conditional W>=101,so no weighted CE follows. No universal/human/formal/novelty/approval/merge promotion. Historical next target at PR35; H1-H5 is now supplied separately in PR36,pending distinct review.

## Hybrid ledger and preload reserves — PR36 H1-H5

PR36 headb24b5311a6bcc1bbf12fec8339e8f18caf47826e supplies H1-H5: exact hybrid deterministic/random fixed-route ledger, normalized incremental exposure bound with initial cost retained, exact singleton preload expectation and precise rank-three/four reserve cases. Empty rank-three preload retains the original p_a<=1/2 cap57/64 and credit173/8; connector-hit preload has gap0; private preload must keep exact pi or safe credit-44. Rank four retains130. Separate checks cover59049 local candidates/461 admitted patterns/2899 subsets/3688 rational controls and21266 tree states. The pinned actual246-point integer host has five-root deterministic preload with gap1 for all1024 remaining-center outcomes; no-preload half gap1/32. Independent literal geometry/F7/degree/selected-center checks,30135 pair sums/125 APs,1024 seed subsets/32 separators and explicit covers retain tauR77,tauH78,k14,W4873. Correct all-deterministic ledger9746 equals2W; dropping initial long gap falsely gives10346. This is an actual-host accounting counterexample,not a weighted counterexample. Both local default replays and all7 exact-head CI jobs pass,including the new proof/source-pinned check and inherited source/independent/singleton/interval/28-point regressions. Scoped proof supplied/AI audit,pending distinct review. Producer source reuse is explicit; checker imports no mathematical producer/submitted/prior helper. Original t and all initial/nonpositive/long costs remain. Existing coordinator only; assigned High/Medium execution remains unattested and specific access/extra-dispatch hold unchanged without retry/bypass/substitution/new worker/spending/approval/merge.
The full fixed-pool certificate is valid with arbitrary deterministic preload and independent random probabilities in[0,1]; rank-three173/8 reserve still needs empty preload and p_a<=1/2,or connector-hit gives gap0. Otherwise pi must remain exact or use<=1. The461-pattern atlas is local capacity only. The existing actual host disproves dropping the initial long charge; its W is positive. No new universal/human/formal/novelty or global-pool result. Historical next target at PR36; R1-R3 is now supplied in PR37,pending distinct review.

## Remaining-leaf reserves — PR37 R1-R3

PR37 headf4182fb21e9a7e04cc46500d14d46cab37a6beca supplies R1-R3 remaining-leaf reserves and sharp abstract leaf-hit maxima:1 for m0,15/16 for m1..3,225/256 for m4..6. Safe rank-three credits are-44,-13/2,917/32; connector-hit preload gives gap0/full556. Empty preload has5/6 leaves,so its fixed-pool reserve improves from173/8 to917/32 under the same independent p_a<=1/2 hypotheses. All initial short/exact and FULL long charges,original t and nonpositive components remain. Complete3217 labeled saturated four-leaf profiles have maximum57600/65536 and exactly7 bipartition maximizers,without symmetry cuts. Separate fourteen-geometric-factor domain count and union/retained-size DP represent4,522,560 Bernoulli subsets; all12,868 rational controls and7 m0..6 abstract witnesses agree. Four out-of-domain membership/load/probability/correlation controls and the actual246-point m0 gap1/9746-versus10346 control remain. Both local default replays and all8 exact-head CI workflows pass,including the new proof/source-pinned leaf checks and all inherited regressions. Scoped conditional proof with complete finite optimization/AI independent checks,pending distinct review. Sharpness is for the abstract leaf-hit relaxation; actual225/256 gap attainment,host-wide good-pool existence and universal density remain open. No mathematical producer/submitted/prior helpers are imported. Existing coordinator only; assigned High/Medium execution remains unattested and specific access/extra-dispatch hold unchanged without retry/bypass/substitution/new worker/spending/approval/merge.
This is a conditional component/probability theorem,not a new unconditional density. The finite probability model is sharp; actual225/256 gap attainment remains a separate full-host/arithmetic obligation. Coarse57/64 stays valid but weaker. Negative credits are retained. Connector/full initial/nonpositive/long charges and original t are unchanged. No human/formal/novelty or global-pool promotion.
