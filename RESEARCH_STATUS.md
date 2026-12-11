# Research status — Erdős #757 (independent, Rocket Sloth)

**Updated:** 2026-12-10 (America/Chicago), Phase XXVIII coordination
**Current records:** [research state](RESEARCH_STATE.md), [handoff](HANDOFF.md), [queue](QUEUE.md).
**Historical handoffs:** [reconciliation index](docs/phase27-reconciliation.md); [RS-0001 report](PHASE_XXVII_COMPLETE_REPORT.md) (proof seat only); [RS-0002 audit](docs/rs-0002-core8-audit.md); [Phase XXVI archive](PHASE_XXVI_COMPLETE_REPORT.md)

Phase XXVII corrections were integrated through PR12 at main7ff8dae06904443f896085ba1aa87e5ef28cc8cf; the original P1/P2 review threads are resolved. Phase XXVIII research and audit PRs remain under review. The constant \(5/9\) remains the research target, not a theorem. Current worker execution is described in RESEARCH_STATE.md; historical checkpoints below are not live activity claims.

## Integrated corrections

### RS-0001 — incidence trees

- Ordinary-tree enumeration is incomplete at rank four: its eligible counts are \(1/1/1/2/2\). The general incidence-tree census has rank \(0\)–\(4\) counts \(1/1/1/2/3\), including the witness \((n,m,\tau,W,L)=(27,13,9,365,12)\).
- That witness is the whole residual of a connected subcubic \((4,5)\)-host with one maximal selected center and \(k=0\). The host slack is \(W=312>0\). It is not a weighted counterexample.
- TCP1/2 and tree/forest TOL1 lift to the full tree/singleton-forest class. TOL2 needs hereditary MidInj, or connectedness together with the global edge count. The global count alone fails on an explicit disconnected host.
- Active verifier: `scripts/verify_rs0001_incidence_trees.py`, source pinned at `4a56d433fff14453005ee12ee483ad86226b09d6`. `scripts/verify_phase26_integrity_tcp_tol.py` and `data/certificates/phase26-integrity-tcp-tol.json` stay archived.

### RS-0002 — CORE8 census

- Centered \(F_7\) exclusions/leftovers are \(6/9\) (CORE8 + singleton) and \(12/22\) (two CORE8s). Full-host \(F_7\) counts are \(10/5\) and \(20/14\). After the hereditary edge bound, \(0\) and \(4\) rows remain. The four cross rows have exact integer realizations and use vertex 4 in both cores.
- The counts \(10/5\) and \(20/14\) match a different filter. They do not validate the archived single-induced-edge shortcut.
- Under a linear subcubic 3-uniform host, degree-three centers that meet each edge at most once, hereditary \(m(S)\le|S|-2\) for \(|S|\ge2\), and a pure CORE8 residual, component matching gives \(k\ge(t-c/2)/25\). With \(n>0\) and \(m\le n\), this is the existing conditional \(\alpha\ge252n/475\). Here \(c\) counts CORE8 components. From \(m=3t+5c\le n=t+8c\), the relation is \(c\ge2t/3\). The archived dependency row \(a\le2t/3\) reverses that sign and is not the premise of this argument.
- Active verifier: `scripts/audit_rs0002_core8.py`, source pinned at `14b80c5623412c26cf10b9d00abba878db75ff2d`. `scripts/verify_phase25_ass3_core8.py` and `data/certificates/phase25-ass3-core8.json` stay archived.

Mixed GOL1, general EXT14 port recovery, mixed simultaneous recovery, and a universal weighted inequality are not established by these corrections.

## Universal bounds

| Bound | Status |
|---|---|
| Unconditional in-store | \(9/17\) |
| Public starred | \(9001/17000\) (publicly reported, not independently reproduced) |
| Universal density \(>9001/17000\) | `INCOMPLETE` |
| Universal \(300\tau\le 88n+53m\) | `INCOMPLETE` |
| Conditional NRF2 \(15/28\) | `ESTABLISHED—CONDITIONAL` |
| Conditional CSR2 \(17/32\) | `ESTABLISHED—CONDITIONAL` (not universal) |
| Target \(5/9\) | research target, not a theorem |
| Conditional CORE8 matching \(252/475\) | `ESTABLISHED—CONDITIONAL` on the pure CORE8 hypotheses above (not universal) |

## Completion

| Tier | Status |
|---|---|
| **A** weighted 53% | **No** |
| **B** density \(>9001/17000\) | **No** |
| **C** realizable weighted CE | **No** |
| **D** integrity + TCP/TOL/ECP/GOL + recovery identity | **Partial:** tree/forest TCP/TOL repaired; ECP1, mixed GOL1, and mixed recovery not re-established |

## Phase XXVI pack (historical snapshot; these labels are not the active index)

| Item | Status |
|---|---|
| Verbatim Appendix A 104 | `ESTABLISHED` |
| TCP1/TCP2 / TOL1/TOL2 | historical `ESTABLISHED`; active tree/forest scope is RS-0001 |
| CLAW9 19/24/372/44/12/32 | `ESTABLISHED` (retained numerical tuple) |
| ECP1 / GOL1 | historical label; not re-established |
| ΣL=53p+2D+600k (no −53z) | `ESTABLISHED` |
| Ass9 t≤8 all-positive exclusion | `ESTABLISHED` |
| Ass10 deficit-reduction identity | `ESTABLISHED—PARTIAL` |
| Mixed χ≤8 / 291 global | `INCOMPLETE` |
| Degree row (8,1,2,5,3) | `UNREALIZABLE` |
| OL-46 / OL-47 | `INCOMPLETE` |
| Do not call \(17/32\) or \(252/475\) universal | policy |

## Public constants

| Constant | Notes |
|---|---|
| Public starred lower | \(9001/17000\) — do not call invalid |
| Best unconditional | \(9/17\) |

## Recovery audit — December 4, 2026

This branch adds an AI mathematical/computational audit of exact PR8/PR6/PR5 revisions. See RESEARCH_STATE.md and CLAIMS.md. Both repairs reproduced, including independent code for tree enumeration/witnesses and CORE8 finite counts/certificates; original PR1 threads stay open. Accepted main remains scaffold; no PR merged. Historical baseline wording is not a fresh full reproduction of all literature dependencies. No universal gain or formal/human certificate.

## RS-REC-G — TOL2 total-count supersession

The preserved original TOL2 last-sentence corollary counting all obstructed tree-forest centers needs explicit F7-freeness. Linear/subcubic/hereditary or connected/global-count assumptions alone do not imply it: F7 with center0 leaves two singleton triples and zero connectors but one obstruction. The localized-only connector-capacity theorem remains unchanged. The corrected total-count corollary, exact counterexample and proof are in docs/tol2-scope-correction.md. Original submissions are preserved as historical text; use this explicit supersession. No mixed or universal theorem follows.

## Historical Phase XXVIII launch snapshot

PhaseXXVII is integrated at7ff8dae. RS0003 initial9c430fb has an independent AI/computational audit; mixed recovery remains open. RS0004 has an active Medium desktop claim. Hourly local coordination and current HANDOFF/QUEUE/RESEARCH_STATE supersede older candidate/launch labels above. Finite shortcut counterexamples do not solve or refute the universal conjecture.

## Autonomous checkpoint — December4,2026

The second hourly coordination submitted a separate E8-E11 audit as PR17, preserving the finite/conditional scope and exact evidence. Later PR13 source1d760097 and PR15 source817c171f remain distinct audit obligations. The desktop Medium seat saved its bounded E15 handoff; additional mathematical dispatch is held while linked background activity/models cannot be independently confirmed. New commits demonstrate submitted progress, not verified running seats. The hourly coordinator remains active; no new worker, spending, approval or merge. Numerical ledger and all global recovery gaps remain unchanged.

## Third hourly checkpoint

PR17 broad regression completed successfully. New PR18 independently audits E12-E17 at817c171f, including the scoped individual-obstruction count and pair-incidence refinement, with no numerical-ledger or global-recovery promotion. Original and separate verifiers pass locally. The32 mixed arithmetic candidates and prior16 internal undecided cases remain distinct. A specific browser-origin access denial blocks worker-status inspection; no bypass was attempted, and repository audit work continues. Additional worker dispatch remains held pending access approval and verified capacity.

## Fourth hourly checkpoint

All4 PR18 jobs completed successfully. PR19 independently audits later RS0003 source1d760097 and adds CI for its actual new verifiers, which the source inherited baseline jobs did not exercise. Source replays and separate cost/state/geometry/retention checks pass. The fixed-pool reserve is supported in its exact scope; host-wide existence and the universal weighted inequality remain open. The previously requested authentication-origin approval is still pending; no retry or unchanged notification was made, and repository audit work continued.

## Fifth hourly checkpoint

No new research source/main commits or issue comments were found at refresh. The existing coordinator advanced exact validation of the submitted32 IC/IE pair candidates, published in PR20: all jointly integer-realizable, all exact k=1, with separate geometry/cover checks. All4 PR20 CI jobs pass at the exact audit head. This does not resume or attest an assigned desktop model; the prior specific worker-status approval remains pending and was not retried or re-notified. Next finite target is80 II survivors, with16 older internal rows kept undecided. Global recovery and the universal weighted inequality remain open.

## Sixth hourly checkpoint

Refreshed main/PRs/issues/comments/findings: no new research source or main commits, no inline findings, prior checks green. PR21 adds bounded arithmetic validation of all80 II graphs at817c171f:72 integer certificates,8 undecided at512 trials each,4540 trials total. Separate actual geometry checks and exact cover computations pass; all80 graphs have k1, without certifying arithmetic for8 unknown rows. CI pending at this entry. Next:8 unresolved II rows, keeping the older16 separate. The existing access request remains unanswered and was not retried or re-notified; additional desktop dispatch remains held while coordinator repository work continues.

## Sixth checkpoint completion of the exceptional orbit

Advanced beyond the initial72-positive/8-unknown pass, preserving it in full. The8 exceptional rows form one verified edge-isomorphism orbit. A distinct exact algebra implementation checks all3232 injective full-host midpoint assignments and proves a forced coordinate or pair-sum collision in every case. Final PR21 therefore classifies this80-row list as72 realizable and8 excluded from(4,5) integer realization, with full evidence and controls. Local checks pass; all5 PR21 CI jobs pass at exact final head7ec3904, including full source regression and the new exhaustive obstruction checks. The older16 undecided rows remain a separate next target; global closure and scientific review gates remain open.

## Seventh hourly checkpoint

No new research/main heads, claims or inline findings were found; prior checks remain green. PR22 resolves the16 older rank-two internal arithmetic rows by a complete independent4149-orientation obstruction with checked maps and positive controls, preserving failed128/4096 bounded attempts. Local checks pass; all6 PR22 CI jobs pass at exact head eb58272, including the complete rank-two obstruction and full source regression. Next finite target is the96 admissible internal rank-three-path rows with arithmetic untested. No human/formal/universal promotion or merge. Existing worker-status approval remains unanswered and was not retried or re-notified; additional desktop dispatch stays held while coordinator computation continues.

## Eighth hourly checkpoint

No new main/research heads, claims or inline findings; previous CI stays green. PR23 classifies the96 internal rank-three-path rows with72 full integer certificates and24 complete forbidden-pattern exclusions. Separate geometry, complete minimal obstruction, explicit maps and graph-cover checks pass locally; all7 PR23 CI jobs pass at exact head c3393ab, including the new path certificates/obstruction embeddings and full source regression. The next distinct96 rank-three-star rows are inventoried, arithmetic untested. No assignment/global/universal completion or human/formal promotion. Prior specific worker-status approval remains unanswered; no retry or repeated alert, no additional desktop dispatch/model claim.

## Ninth hourly checkpoint

Main/research heads, claims and inline findings remain unchanged; previous checks green. PR24 separately classifies96 rank-three-star internal rows:72 full integer certificates and24 complete forbidden-pattern exclusions. Star-specific3072 automorphisms, literal labels and all96 individual records/maps/geometry/graph minima are checked. Local replays pass; all8 PR24 CI jobs pass at exact head f839a44, including new star certificates/obstruction embeddings and full source regression. Next128 internal rank-four block-branch rows remain arithmetic-untested. No global/universal completion, human/formal promotion or merge; prior specific worker-status approval remains unanswered, without retry/repeated alert or extra dispatch/model claim.

## Tenth hourly checkpoint

Main/research heads, claims and inline findings are unchanged; previous checks green. PR25 classifies all128 rank-four block-branch internal rows:96 full36-point integer certificates and32 checked forbidden-pattern exclusions. New labels/dimensions/orbits, all raw rows/maps/graph hypotheses/minima and direct geometry pass locally; all9 PR25 CI jobs pass at exact head1bae463, including new block-branch certificates/obstruction embeddings and full source regression. Next128 connector-path internal rows remain arithmetic-untested. No general/global/universal completion, human/formal promotion or merge. Prior specific worker-status approval remains unanswered, with no retry/repeated alert or extra dispatch/model claim.

## Eleventh hourly checkpoint — December 5, 2026

Accepted main7ff8dae and research1d760097/817c171f remain unchanged. PR26 classifies all128 rank-four connector-path internal rows:96 full36-point integer certificates and32 checked forbidden-pattern exclusions. Literal labels, dimensions,512 automorphisms/21 orbits, all128 raw rows/maps/hypotheses/minima and direct geometry pass locally; all10 PR26 CI jobs pass at exact head5e4f862, including new connector-path certificates/obstruction embeddings and full source regression. All1299 trials and five cutoffs are preserved separately from complete exclusion proof. Next128 connector-star rows remain arithmetic-untested. Both assignments, global/universal closure and scientific review gates stay open. No assigned desktop model/worker is attested; existing access/dispatch hold remains unchanged without retry or repeated alert.

## Twelfth hourly checkpoint — December 5, 2026

Accepted main7ff8dae and submitted1d760097/817c171f remain unchanged; no new claims/findings, prior checks green. PR27 classifies all128 connector-star internal rows:96 full36-point certificates and32 checked forbidden-pattern exclusions. New labels/dimensions/3072 automorphisms/11 orbits, all128 raw cases/maps/graph minima and direct geometry pass locally; all11 PR27 CI jobs pass at exact headdf35f47, including new connector-star certificates/obstruction embeddings and full source regression. All778 trials/three cutoffs remain distinct from complete exclusion proof. Next census-wide raw-row coverage reconciliation has a frozen18-file/58-record input inventory; coverage completeness remains unproved. No assignment/global/universal or human/formal completion. Existing worker-status access/dispatch hold remains unchanged without retry or repeated alert; no assigned desktop model/worker is attested.

## Thirteenth hourly checkpoint — December 5, 2026

Accepted main7ff8dae and submitted1d760097/817c171f unchanged, no new claims/findings, prior checks green. PR28 reconciles 18 source files/58 records,27 canonical top-level row tables and4488 row instances:3264 filtered,1224 admitted;952 integer links,176 prior exclusion links and96 unmapped instances (32 CORE8+rank1 tree,64 CORE8+rank2 tree). All36 input pins, exact identity joins, dimensions and exclusion embeddings pass; all12 PR28 CI jobs pass at exact head5b61dea, including labeled coverage reconciliation and all inherited mathematical checks. Next actual18/24-point restrictions or local forbidden maps for those96 gaps. Unmapped is evidence coverage, not an arithmetic verdict; prior results/global open obligations and numerical ledger stay unchanged. Existing desktop access/dispatch hold remains unanswered, without retry/repeated alert or assigned-model execution claim.

## Fourteenth hourly checkpoint — December 5, 2026

Accepted main7ff8dae and submitted1d760097/817c171f unchanged; no new worker claims/findings, previous checks green. PR29 resolves all96 CORE8+rank1/2 gaps:72 actual integer restrictions/24 direct local exclusions. Separate full geometry583,488 fours and complete4431 midpoint cases pass with correctly scoped kernels and explicit source maps. Stored27-table coverage now1024 integer/200 excluded/zero unmapped among1224 admitted row instances. All three local replays pass; all13 PR29 CI jobs pass at exact head1e156c8, including the new restriction/local-proof/coverage pipeline and all inherited checks. Next E15 count-equality candidate(r,a,e,b)=(1,2,1,4),y=z0 is unverified and needs actual full-host geometry/hypotheses/individual-cover/tau-k audit. No assignment/global/universal or human/formal completion. Prior desktop access/dispatch hold unchanged, without retry/repeated alert or assigned-model claim.

## Fifteenth hourly checkpoint — December 5, 2026

Accepted main7ff8dae and submitted1d760097/817c171f unchanged; no new worker claims/findings, prior checks green. PR30 verifies an actual43-point integer host attaining scoped E15 count b4 at(r,a,e)=(1,2,1),y=z0. Separate full geometry/hypotheses and complete covers/profile checks give tauR14,tauH17,k1,weighted slack486>0. Two local replays pass; all14 PR30 CI jobs pass at exact head7e7561f, including the full equality-witness audit and all inherited checks. This is one disconnected equality point. Next affine gluing B=4M+6,A'_j=B^(2j)(B+A_j) remains unproved; require proper signed-form/mixed-four-point analysis before family claims. Stored finite coverage/numerical ledger and all global/universal/review obligations remain unchanged/open. Existing desktop access/dispatch hold unchanged, no retry/repeated alert or assigned-model claim.

## Sixteenth hourly checkpoint — December 5, 2026

Accepted main7ff8dae and submitted1d760097/817c171f unchanged; no new worker claims/findings, previous checks green. PR31 supplies the uniform affine gluing proof and scoped E15 y=z0 parameterwise equality families, pending distinct review. Separate finite audit checks513,144 signed forms/74,292 small-domain fours and13 actual examples/3,551,767 fours; preserved controls show translation alone fails and bad local fours remain bad. Two local replays pass; all15 PR31 CI jobs pass at exact head693e1ce, including proof-pinned affine checks and all inherited verifiers. Generally disconnected families have b=r+floor(a/2)+2e,k=e and positive weighted slack; global/numerical ledger unchanged. Next9216 labeled I-E-I triples,target e2,z1,b3,n31 unverified. Prior issue body archived verbatim before compacting current status. Access/dispatch hold unchanged, no retry/repeated alert or assigned-model claim.

## Seventeenth hourly checkpoint — shared EXT14 triples

PR32 head6b7acf875b40c7f0e77ac70c0e2f41da6ecc94e8 completes the9216 labeled I-E-I triple pool:3600 linear,64 degree-capacity,64 full graph survivors and64 actual connected31-point integer(4,5) hosts. Separate checks cover2,013,760 fours/3,400,320 five-edge subsets, full hereditary/selected-center/individual-obstruction hypotheses and exact tauR10,tauH12,k1 with profile[0,1,1,2,1,1,1,2]. Each attains scoped E15 at(r,a,e,y,z,b)=(0,0,2,0,1,3),weighted slack453>0. Both local default replays pass,112 tested full-host midpoint assignments; all16 PR32 CI jobs pass at exact head6b7acf8, including full labeled triple geometry/recovery and inherited verifiers. Finite exact computation/AI audit pending distinct review, not arbitrary prescribed extension or global/universal recovery. Prior PR31 supplies affine gluing and y=z0 parameterwise equality proof,pending distinct review; all15 PR31 checks passed. Next: precise positive-y/z equality-family proof and actual mixed examples using pinned IC/I-E-I and previous atoms; prospective only. Existing coordinator computation only, assigned desktop models/access/dispatch hold unchanged without retry/bypass or extra worker/spending.

## Eighteenth hourly checkpoint — refined E15 family proof

PR33 heade44b54669b513bbd1ecff301e8bda6a550c1921f supplies the refined E15 equality-family proof for all nonnegative r,a,e,y,z with a>=y,e>=y+2z,r+a+e>0. Six verified atoms and uniform integer affine gluing give b=t=r+floor((a-y)/2)+2e-z,k=e-z. Proof supplied/AI audit,pending distinct review; generally disconnected,no prescribed extension or arbitrary-host recovery. Separate checks freshly verify six literal atoms/exact minima,15 actual examples up to89 points over9,754,613 family/46,571 atomic fours,2149 feasible algebra controls and5 invalid controls. Both local default replays pass; all17 PR33 CI jobs pass at exact heade44b546, including proof-pinned refined family checks and all inherited verifiers. Prior PR32 all16 checks pass at6b7acf8. Weighted slack51r+85p+350q+419y+453z+69epsilon>0; pre-recovery SL3 ledger also positive,so these families do not test the hard low-slack regime. Count-equality target supplied; next bounded coordinator audit returns to RS0003 singleton-rich exact short losses,with complete local capacity atlas and no host-wide pool inference. Existing worker-access/extra-dispatch hold unchanged, no retry/bypass, model substitution, additional worker/spending, approval or merge.

## Nineteenth hourly checkpoint — singleton exact-loss proof

PR34 head28188a17755208ac633e9f8ab1e5371537c1b7cf supplies singleton exact-loss proofs S1-S4: arbitrary independent retention formula, exact nonnegative SL1 envelope gap, sharp uniform local(s,L) envelope and fixed-pool mixed-ledger substitution without double counting. Complete2187-vector atlas:100 local capacity patterns,2087 rejects,1015 sponsor subsets,19 parameter classes; separate1716-multiset enumeration/all-cover oracle/full polynomial expansion and800 rational controls agree. At half retention maximum local overpayment111/64 (exact81/64,envelope3),not a full-host attainability claim. Both local default replays pass; all5 PR34 CI jobs pass at exact head28188a1, including proof-pinned singleton checks and inherited original/independent regressions. Scoped proof supplied/AI checks,pending distinct review. Local capacity is not full-host/arithmetic realizability or a universally certifying pool. Duplicate/cubic/correlated-retention/out-of-capacity and exact nonpositive controls retained; original t,other costs/credits/long increments stay in the ledger. Assigned High/Medium execution remains unattested; worker-access/extra-dispatch hold unchanged without retry/substitution/new worker/spending/approval/merge.

## Twentieth hourly checkpoint — exact interval and alignment proof

PR35 head6cede1f31a7c81c63b5a7c7cff5b58382ec8db17 supplies the exact abstract ledger proof:two rational Bernstein cells certify uniform B(p)<=-188 for every p in[0,1/2],preserving the inconclusive coarse certificate and shifted negative control. Full[0,1/2]^6 retention optimization over225 normalized sponsor alignments has maxima-98/52/202 for32/168/25 cases,controlled by repeated-pair multiplicity. Separate coefficient re-expansion,455-edge-triple matching enumeration,14400 exact subset costs/corner ledgers and675 noncorner rational controls agree; no mathematical helper imports. Both local default replays and all6 PR35 CI jobs pass at6cede1f,including pinned new proof/interval/alignment checks and inherited regressions. Scoped proof supplied/AI checks,pending distinct review. These are abstract fixed requests/counts,not actual full hosts or all-route impossibility. A deterministic one-candidate outside-box route already gives ledger202 in this pure model (conditional W>=101),so no weighted counterexample follows. Original t,nonpositive costs,reserve probability hypotheses and scientific gates remain. Existing coordinator only; assigned desktop models/access/extra-dispatch hold unchanged without retry/substitution/new worker/spending/approval/merge.

## Hybrid preload checkpoint — December5,2026

PR36 headb24b5311a6bcc1bbf12fec8339e8f18caf47826e supplies H1-H5: exact hybrid deterministic/random fixed-route ledger, normalized incremental exposure bound with initial cost retained, exact singleton preload expectation and precise rank-three/four reserve cases. Empty rank-three preload retains the original p_a<=1/2 cap57/64 and credit173/8; connector-hit preload has gap0; private preload must keep exact pi or safe credit-44. Rank four retains130. Separate checks cover59049 local candidates/461 admitted patterns/2899 subsets/3688 rational controls and21266 tree states. The pinned actual246-point integer host has five-root deterministic preload with gap1 for all1024 remaining-center outcomes; no-preload half gap1/32. Independent literal geometry/F7/degree/selected-center checks,30135 pair sums/125 APs,1024 seed subsets/32 separators and explicit covers retain tauR77,tauH78,k14,W4873. Correct all-deterministic ledger9746 equals2W; dropping initial long gap falsely gives10346. This is an actual-host accounting counterexample,not a weighted counterexample. Both local default replays and all7 exact-head CI jobs pass,including the new proof/source-pinned check and inherited source/independent/singleton/interval/28-point regressions. Scoped proof supplied/AI audit,pending distinct review. Producer source reuse is explicit; checker imports no mathematical producer/submitted/prior helper. Original t and all initial/nonpositive/long costs remain. Existing coordinator only; assigned High/Medium execution remains unattested and specific access/extra-dispatch hold unchanged without retry/bypass/substitution/new worker/spending/approval/merge.

## Remaining-leaf reserve checkpoint — December5,2026

PR37 headf4182fb21e9a7e04cc46500d14d46cab37a6beca supplies R1-R3 remaining-leaf reserves and sharp abstract leaf-hit maxima:1 for m0,15/16 for m1..3,225/256 for m4..6. Safe rank-three credits are-44,-13/2,917/32; connector-hit preload gives gap0/full556. Empty preload has5/6 leaves,so its fixed-pool reserve improves from173/8 to917/32 under the same independent p_a<=1/2 hypotheses. All initial short/exact and FULL long charges,original t and nonpositive components remain. Complete3217 labeled saturated four-leaf profiles have maximum57600/65536 and exactly7 bipartition maximizers,without symmetry cuts. Separate fourteen-geometric-factor domain count and union/retained-size DP represent4,522,560 Bernoulli subsets; all12,868 rational controls and7 m0..6 abstract witnesses agree. Four out-of-domain membership/load/probability/correlation controls and the actual246-point m0 gap1/9746-versus10346 control remain. Both local default replays and all8 exact-head CI workflows pass,including the new proof/source-pinned leaf checks and all inherited regressions. Scoped conditional proof with complete finite optimization/AI independent checks,pending distinct review. Sharpness is for the abstract leaf-hit relaxation; actual225/256 gap attainment,host-wide good-pool existence and universal density remain open. No mathematical producer/submitted/prior helpers are imported. Existing coordinator only; assigned High/Medium execution remains unattested and specific access/extra-dispatch hold unchanged without retry/bypass/substitution/new worker/spending/approval/merge.

## Actual sharp-gap attainment checkpoint — December5,2026

PR38 head9f231c182fc31ff7a67d2f44ba12d3e8496b6c8c supplies actual225/256 rank-three gap attainment in four connected positive-integer(4,5) hosts,including all-positive residuals at n101/113. Star bare/completed(n,m,tauR,tauH,k,W)=(53,34,7,14,1,2266)/(101,58,31,31,8,2662); path bare/completed=(57,34,7,14,1,2618)/(113,62,35,35,8,2730),all with original t8. Every third spoke,unchosen endpoint,coordinate and cover is explicit. T8 is maximal/maximum but not all20/18 degree-three vertices; all76 possible F7 stars and216580 nine-subsets in2 conflict graphs are checked. Separate literal graphs,14352 pair sums,453472 triples/188 APs,injective middles,linearity/degree/connectedness,vertex-cover DP and exact endpoint/residual decompositions validate1024 center subsets/32 rational controls. All four actual gaps equal225/256 at half retention,attaining conditional credit917/32. Completed-star private half ledger-2491/16 does not certify,but same-route deterministic subpool gives1124 and alternative exits give5324=2W; completed path gives5460. This is not negative W or all-route/pool failure. Repeated-matching arithmetic and missing-third-spoke failures retained. Both default replays and all9 exact-head CI workflows pass,including new proof/script-pinned actual-host checks and inherited regressions. Finite constructive proof/AI independent checks,pending distinct review; no universal density/human/formal/novelty claim. Existing coordinator only; assigned High/Medium execution/access/extra-dispatch hold unchanged without retry/bypass/new worker/model/spending/approval/merge.

## Shared-CORE8 exit classification — December5,2026

PR39 head6e4a6fcbce01ca46a1b6a2f5ad713dc12fb2750d supplies the complete336 labeled three-port CORE8 substitution census. All graphs have n100,m60,t8,tauR=tauH31,k8,W2680 and pass full linear/subcubic/connected/F7/hereditary checks. Original T8 is maximal but NOT maximum in every graph; maximum9 and explicit nine-set witnesses are independently checked. All9072 forced/ban profiles and81648 middle cells are exact. Arithmetic294 injections admit positive rational fixed-source extensions (thus integer hosts after common scaling),66 admit integer extensions without changing95 source values;42 exclusions are prescribed-source only (30 no middle,12 sole-cell bad-four witnesses). The468 survivor systems are invertible;84 integer/372 rational valid cells and12 pair exclusions. Independent cover/independence/Cramer/geometry checks cover7602 F7 stars and20160 peeling steps. Graph pairwise-zero/triple-positive cases96 include72 arithmetic-realized cases. Yet a hybrid route has zero excess and ledger5360=2W in all336; private half ledger-1915/16 and actual225/256 gap do not establish weighted/all-pool failure. Both isolated golden replays and all10 exact-head CI workflows pass. Finite constructive proof/AI independent implementations,pending distinct review; no universal density/human/formal/novelty claim. Existing coordinator only; assigned High/Medium execution remains unattested under unchanged access/extra-dispatch hold.

## Maximum-nine residuals and exact cover lifting — December5,2026

PR40 head3a468aea89046e510976427618cefba328831e9b supplies fresh maximum-T9 residuals for all336 supplied witness choices. Every residual has n91,m33,tauR26,k4,sum gamma3914,sum L-840; old T8 tauR31/k8 cannot be reused. All8496 labeled components include768 isolates,5376 singleton triples,1680 two-edge components,96 six-point and240 seven-point three-edge components,and336 positive nine-point four-edge components. Every case has17 positive-L components and essential negative-L components. Independent complete cover enumeration represents307200 component subsets, with fresh conflict-component maximum9 checks and separate tauH31 lower/upper witnesses. The elementary optimal-cover lifting identity gives explicit routes for D=T minus C and exact savingk4,assuming an already known optimal full31-cover. All49408 subset-pool costs and3360 exact probability/preload controls agree; full ledger5360=2W and half ledgers3635..4160 remain positive. Initial/nonpositive/isolate costs,originalt9 and zero long term remain; wrong old-t/k and omitted-cost rules are explicit controls. Fresh integer geometry checks cover294 realized cases (66 scale1),separate from42 graph-only prescribed-source exclusions. Both isolated default replays and all11 exact-head workflows pass. Finite constructive proof/AI independent implementations plus elementary conditional lifting identity,pending distinct review; one supplied maximum choice per graph,not all maxima. No noncircular universal pool/density/human/formal/novelty claim. Existing coordinator only; assigned High/Medium/access/extra-dispatch hold unchanged.

## All maximum-nine selections and failed invariance — December5,2026

PR41 head5a9bc8eac3d891db0585a407c52438c48ac97caf completes all10170 maximum-nine selections across336 fixed shared-CORE8 graphs. Residual tauR/k vary in EVERY graph: tauR25/26/27/28,k3/4/5/6 occur3648/4872/1458/192 times. Spectra{25,26,27},{25,26,27,28},{26,27} occur52/170/114 times; previous canonical26/4 remains valid for its own choices. Every selection has2..5 isolates; no maximum selection has an all-positive-L residual. Known optimal31-cover lifts give5360=2W for all choices, retaining originalt9/every cost; changing structural credit compensates changingk. The known-optimum hypothesis does not prove universal pool existence. Producer include/exclude ties/full products and independent2580480 local subset checks establish completeness. 679 literal catalog components cover255510 occurrences/33360 isolates; independent112168 catalog dual matching states and exact forced formulas verify all minima. Expanded5970396 dual states are distinguished from UNEXECUTED39150134352 vertex-cover subsets; no27-point power-set claim. Inherited294 realized graphs contribute9570 selections;42 prescribed-source graph-only cases contribute600,not arbitrary nonrealizability. Both isolated golden replays and all12 exact-head workflows pass. Finite constructive proof/AI separate implementations with written degree-two matching identities,pending distinct review; no universal density/human/formal/novelty claim. Existing coordinator only; assigned High/Medium/access/extra-dispatch hold unchanged.

## Structural boundary matrices and nonadditivity — December5,2026

PR42 head77bf3e14a168d081db6e210b3130a7f093d64fe9 supplies Y1-Y3 conditional exact boundary gluing and complete structural5-by-q matrices. Cut(1,9,12),(2,15,18); fixed49-vertex27-edge branch meets exterior at Z12,15,18. Four fixed rows have profiles12+|S|,fifth constant15. Every variable column has a=tau(A_j),q=tau(Q_j),where Q removes the two crossing edges. All first four matrix rows are12+a_j,fifth15+q_j; d=a-q in0..2. This structural proof uses literal partitions/profile lower bounds,not conflict disconnection alone. All2034 columns,40 branch/16272 exterior exact force/ban profiles and10170 entries are independently checked. Mixed tau0/1/2 counts9546/528/96;114 additive matrices,126 with{0,1},96 with{0,1,2}. All222 nonadditive hosts are inherited realized cases; 114 additive hosts contain72 realized/42 graph-only. Case1 gives actual mixed witnesses1 at(4,3),2 at(4,5). Isolate differences0; k/gamma/L differencesDelta,-600Delta,+600Delta preserve full ledger5360=2W with originalt9/every cost. Producer direct hyperedge branching and independent787 cached labeled matching tables/138122 states agree. Both golden replays and all13 exact-head workflows pass. General conditional boundary identity plus finite AI separate implementations,pending distinct review; known optimal31-cover and294/42 scope unchanged,no unrestricted recovery/density/human/formal/novelty or new geometry claim. Existing coordinator only; worker/access/extra-dispatch hold unchanged.

## Forced-pair bridge penalties and matching sensitivity — December5,2026

PR43 heada9436cd1e1a84de85a1e20ede80336960582fa79 proves J1-J4: the six-term bridge penalty equals min(eQ{1,2},eQ{9,2}); private-twin/component factorization and private-point matching sensitivity explain all2034 interfaces. Ports1/2 are private twins,9 is in a different component. Full three-port forced-cost tables have only three types with penalties0/1/2 in96/528/1410 columns. All16272 explicit forced minima,24408 marginals and4068 port-component checks agree with independent670 labeled matching tables/21338 states. There are1914 realized-host/120 graph-only-host columns under unchanged294/42 scope. Actual realized case1 columns5/3/0 witness all penalties. Wrong fixed twin-pair and twin-singleton rules fail on96/528 columns. A connected linear degree2 graph-only control,checked over288 cover subsets,shows separation is necessary; no arithmetic/global-counterexample claim. Both default golden replays and all14 exact-head workflows pass. Conditional general local proof plus finite AI independent implementations,pending distinct review; originalt9,known full optimum31,every charge and full ledger5360 unchanged. No unrestricted recovery/density/human/formal/novelty or new geometry claim. Existing coordinator only; worker/access/extra-dispatch hold unchanged.

## Full-host coupled-port edge and maximum absorption — December5,2026

PR44 head383aa0d4d5b2ba5cbf2b0daff513d080feed3eb7 completes all336 full-host additions(2,9,100) and882 prescribed charts. All graphs pass full constraints and have n101,m61,tauH31,W2821. Maximum degree-three size rises9 to10; every maximum set contains one new port2/9 and REMOVES the added edge. This all-maxima statement is proved by old9 upper/new adjacent-pair bound plus explicit ten-set,not all-maxima enumeration. The intended retained residual coupling fails despite arithmetic success. All294 chosen realized sources have positive integer midpoint extensions preserving old100 values; another294 valid negative charts become positive by common translation of ALL101 points;294 reflected charts have explicit bad-four exclusions. 588 valid real charts pass5050 pair-sum/exact61-AP checks. Source42 graph-only cases remain separate,not arbitrary reconstruction failures. One canonical T10 per graph has nR91,mR31,tauR25,k4,sum gamma4302,sum L-1122,all9840 components/1776 isolates retained. Independent142560 cover subsets,143872 lifted pools,1680 rational controls,8274 F7 stars and20496 peeling steps agree. Full ledger5642=2W,half3617..3842,retains originalt10/every cost;known-optimum31 lifting stays conditional. Both golden replays and all15 exact-head workflows pass. Finite constructive proof/AI independent implementations,pending distinct review;no unrestricted recovery/density/human/formal/novelty claim. Existing coordinator only;worker/access/extra-dispatch hold unchanged.

## Retained leaf coupling and joint root cost — December10,2026

PR45 head5d3c21ddfa92b45b16ca16ba355b4df2b95fca88 supplies the original-host leaf addition(53,55,100) for all336 graphs and882 prescribed charts. Degree1 leaves become degree2 and fresh100 has degree1;D3/conflict graph and maximum9 are unchanged. EVERY maximum set retains the edge,by a structural proof. Full constraints,n101/m61/tauH31/W2821 are checked. All294 chosen realized source hosts admit positive integer midpoint extensions preserving old100 values;588 reflected candidates have explicit bad-four witnesses. Source42 graph-only hosts remain separate,not arbitrary reconstruction exclusions. ONE canonical T9 per host has nR92/mR34/tauR26/k4,sum gamma4196/sum L-1122,all8160 components including768 isolates. New100 lies in the retained7-point component with root30/31 forced excess[0,0,0,1]. This genuine joint cost does not obstruct all routes. Independent344832 component-cover subsets,80896 lifted pools,1680 rational controls,7602 F7 stars and20496 peeling steps agree. Full ledger5642=2W and half3617..3992 retain originalt9/every cost;known-optimum31 lifting stays conditional. Both isolated default golden replays pass,including the December10 publication replay under updated bundled Python3.12.16;all16 exact-head workflows pass. Finite constructive proof/AI independent implementations,pending distinct review;no unrestricted recovery/density,human/formal or novelty claim. Existing coordinator only;worker/access/extra-dispatch hold unchanged.
