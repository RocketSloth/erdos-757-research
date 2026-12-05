# Reproduce Phase XXVII recovery

We replayed the published repairs and checked key finite results with separate implementations. All five runs passed with empty stderr. These checks support the scoped audit; they do not certify the universal conjecture.

Inspected sources are pinned to PR #6 `4a56d433fff14453005ee12ee483ad86226b09d6` and PR #5 `14b80c5623412c26cf10b9d00abba878db75ff2d`; their script bytes in PR #8 `3365edd2dda8445b60376f3c76df69041c1fdacd` match. Python 3.12.16, standard library only, Windows 11, Git 2.56.0. No installs, random seeds, external inputs, network or unknown remote scripts are needed. Sources were fully inspected before execution; the two original scripts contain no file writes, subprocesses or network access. The replay harness launches only the pinned local scripts and saves evidence. Keep assertions enabled; never use `-O` or `-OO`. Use `-I -B` as below. Modern Python 3.10+ is needed for strict zip and math.lcm (3.12 is the tested version).

From a clean checkout of the recovery PR's exact head:

```bash
python3 -I -B scripts/reproduce_phase27_recovery.py --output audits/recovery-replay
python3 -I -B scripts/independent_phase27_incidence.py
python3 -I -B scripts/independent_phase27_core8.py --witness-json audits/recovery-replay/rs0002-full.stdout.txt
```

On Windows, replace `python3` with the configured Python executable, using PowerShell's `&` for a quoted path. The Codex bundled Python was used; no owner setup was needed. Shell `python` pointed at an inaccessible Windows Store alias, so it was not used. The managed checkout outside this task's writable roots required extra filesystem access; recovery instead uses the already-cloned workspace repository.

The harness checks normalized local source bytes against these SHA-256 pins before running and verifies historical stdout hashes. Historical source commit IDs are attribution, not a runtime Git-object requirement. Git blobs use LF; Windows checkouts may use CRLF. Both raw and normalized hashes are recorded, and normalized bytes must hash to the pin.

| Source | Git-blob SHA-256 |
|---|---|
| RS0001 original | `e1ade22e61fdb81b68c51396d2da0569d700df4cf5937384a6642cdd1faee5d0` |
| RS0002 original | `7639cbeb4b9cb4b1af597d42eef328eded7537e760eb9e2b11b713b56eb26d3c` |

| Run | Exit | LF stdout SHA-256 |
|---|---:|---|
| RS0001 original | 0 | `8c39478ffd08c0e3dab8e3c963708a4fb7968d9314772d863684e53a77e1b035` |
| RS0002 full | 0 | `3dc2ba2df687a8b77628e98fc0f1fa0830460b9e51bee26360ebe7abaeba12cd` |
| RS0002 combinatorial | 0 | `a03b776c7f848c7377afa29b924bf5b84915c27eb4e69d8ced8ed1e280a2145d` |
| Independent incidence | 0 | `3e54c84644c5b426d9cb4cf184b9169a4a4e653616ce41932b93a39baf366aab` |
| Independent CORE8 | 0 | `1ac73709004aa33fa379a1f46c00311374c4c74f2952eeda3fe4fd58a69e3b64` |

Full stdout/stderr, exact commands, versions, durations, exits and raw/LF hashes: `audits/recovery-2026-12-04/{replay-manifest.json,independent-manifest.json,*.stdout.txt,*.stderr.txt}`. Source/output inventory: `artifact-sha256.json`. `github-snapshot.json` and `head-checks.json` record the remote state before submission; a fresh checkout must refresh GitHub. An empty legacy commit-status list appears as `pending` in the combined API even when check-runs passed; do not label that as failed CI. PR8's exact-regression-audit and research-integrity succeeded; PR4's lean-starter-build is unrelated to certifying these results.

Independent incidence code enumerates subsets of connector triples and canonicalizes connector permutations, computes tau by hitting-set recursion, and checks all 4-subsets of the published integer witnesses. Independent CORE8 code enumerates 3-subsets of free pairs, scans cover masks, detects F7 by five-edge subsets and degree signatures, tests all vertex subsets for the hereditary inequality, and checks all four integer certificates directly. It imports no original research code. The seven-vertex degree signature criterion is valid in a linear 3-graph: the unique degree-three vertex has three disjoint endpoint pairs; each remaining edge meets each pair once and the two remaining edges partition the six endpoints.

Limits: independent non-tree graph enumeration and every TCP/TOL finite row were not separately reimplemented; the inspected complete original search was replayed and audited. Independent CORE8 arithmetic checks validate output certificates, not a second implementation of rational-kernel orientation search. No unrestricted theorem follows from finite experiments. External Haxell–Scott and Henning–Yeo theorems remain literature dependencies. No Lean proof or independent human review was performed. Original flawed scripts/certificates stay archived and must not be treated as active verification.

## Source-export portability correction (RS-REC-F)

PR12 finding discussion_r4802070960 identified a runtime dependency on historical non-ancestor Git objects. The harness no longer invokes Git. Run `python3 -I -B scripts/test_recovery_replay_portability.py` to reproduce all three modes in an export without .git and verify modified source is rejected before execution. The regression passed on Python3.12.16 and is required by CI. Earlier replay manifests remain unchanged historical records.

## Phase XXVIII RS0003 initial audit

Source commit9c430fb8e453303418c9a45d2294789ccd663c15; exact baseline7ff8dae. Fully inspect source before execution, stdlib only and assertions enabled. Commands: `python3 -I -B scripts/verify_rs0003_joint_witness.py` and `python3 -I -B scripts/independent_rs0003_routed_cost.py --source scripts/verify_rs0003_joint_witness.py`. Python3.12.16 replay exit0/empty stderr, original LF output c8e92ee919096c3d2383e691e4ace157d768c4db8ab11f55a5e02bbf2d3c8c98. Exact independent argv/version/source/output hashes and full outputs in audits/phase28-rs0003/. The separate implementation reads only a pinned literal coordinate certificate with ast.literal_eval, enumerates routed endpoint costs from all local covers, and checks arithmetic certificates; no source algorithm import. Results validate those two instances and elementary identities, not an unrestricted closure theorem.

## Higher EXT14 audit replay — PR17

At pinned PR17 source06ab9e57439cbc676a6576cb7d09bd0cb59f27bc, run `python -I -B scripts/independent_rs0004_higher.py audits/phase28-rs0004` and `python -I -B scripts/test_rs0004_hereditary_matching.py`. Python3.12.16, standard library, assertions enabled, exits0 and empty stderr. Independent source LF c0e20357a3bb04e112eb3da0f2b1f2da75875b693b0cb966f0387a4eaf4fe566; stdout LF bf3d18af1882579ba7bd145783ca3e13b813785f62f40341c43d24872d08a4b5. Four fully inspected original E8-E11 command groups also reproduce exactly. Full commands/version/limits/raw+LF evidence are in audits/phase28-rs0004-higher-independent/ on that PR. Independent full-product exhaustion covers one rank3 and one rank4 representative; the remaining templates rely on inspected/replayed source and reviewed equivalence. Later CORE8/E15/E16-E17 source and PR13 proofs are outside this pin.

## E12-E17 replay and independent check — PR18

Source817c171f was fully inspected and all five command groups reproduced on Python3.12.16 -I -B, exits0, empty stderr and exact LF matches. PR18 audit source d41d9ed3d2095e48a566ba51817ad05238235def adds `python -I -B scripts/independent_rs0004_mixed.py audits/phase28-rs0004`. It imports no submission algorithm, exhausts all8 global cover products and checks1,572 pairs. Source LF814b9e0ba9d7b28882f5d480c6037871d1650e549049a27bb053c3ba3b205daf; stdout LFc4635f3b4340f0c9e3a435df1efadd0a26f69a5362e4ccbc84b12877c764b8c1. Full commands, input/source/output raw+LF hashes, version and limits are retained under audits/phase28-rs0004-mixed-independent/ in PR18. No arithmetic classification was run.

## Later RS0003 audit replay — PR19

At PR19 audit source2bcbeb0647722cd2e866fe21c4830ce8522b8ce2, the three fully inspected `verify_rs0003_{forced_cover,spoke_forcing,short_loss}.py` scripts reproduce their published LF outputs on Python3.12.16 -I -B, exits0 and empty stderr. Run the separate `scripts/independent_rs0003_proof_checks.py audits/phase28-rs0003-proof-independent`; it imports no submission algorithms. Source LF03c08c5fc203741e6f6e39569f0dc15fdbdff9b769da28ad52c4f873163de795; stdout LFe9d5458657fd6bc376c578a70ec5affb03e66328001d30490e9f639f82fcdabf. Exact commands, inputs, version, exits and raw/LF records are retained on PR19. Coverage includes16,682 small-component loads,20,545 tree states,519,840 marginals and three integer hosts; general proof review and finite coverage remain distinct.

## Mixed-pair joint arithmetic — PR20

Audit head3b82f4a0975406af02beef6086c9097e1e64ebe0 freezes research817c171f. Run `python3 -I -B scripts/replay_rs0004_mixed_arithmetic.py` then `python3 -I -B scripts/independent_rs0004_mixed_arithmetic.py`. Python3.12.16 stdlib, assertions enabled, exits0 and empty stderr. Source/output pins, exact argv, version and raw/LF hashes are in audits/phase28-rs0004-mixed-arithmetic. Replay stdout LF087a4d5315fcfb3ee1b3ecbfaf5d1240dc91f7ea1141537dd7a62385eb1c44d3; separate source LF22d93d0185f298071e5887cda7cf13013b2e6f91fd51b0467876c0dd89f92cd8 and stdout LFf95a6c6648e6db3a422ae8c7562292bdf62c240bc8b873aa2e965585ddfcf38d. Source/input pins are checked before execution; CI pins both new scripts and compares full outputs.32 witnesses,300 tested orientations,608,496 four-point checks and exact host/route minima; no negative or universal arithmetic classification.

## Internal-pair bounded arithmetic — PR21

At audit headeeda25a2f5963ea01bb51a147dc4ad5664d55acf, run `python3 -I -B scripts/replay_rs0004_internal_pairs.py` then `python3 -I -B scripts/independent_rs0004_internal_pairs.py`. Python3.12.16 stdlib, assertions on, exits0 and empty stderr. Full source/input/argv/version/raw+LF evidence is in audits/phase28-rs0004-internal-pairs. Replay source LF9fc5fa467ffdca06d1920d57436a05693bd309d3a4bd435ea99958c1f8c8972b; stdout LF05d80110d7cfd43dcacbd0561ce231e9ef9bea89207cc0b8eec7939af3e9a910. Separate checker LFa4b5ceb074cc926a6fd2aed573b0c43cf384b41e020050b1455f3d08a067aeb4; stdout LF38e7663cdc4a2c04588d7a0dd7e405d61574fda46707af636cf65454a1608bde. The checker explicitly reuses the SHA-pinned independent PR20 library22d93d0, imports no submitted solver and is not a third independent team.4540 full-host trials:72 integer,8 undecided at512;131,040 four-point subsets checked. All80 graph minima verified separately from arithmetic status.

## Complete exceptional-II obstruction — final PR21

At final audit7ec3904f7319b389826f903ec40b7a5600046c5c also run `python3 -I -B scripts/replay_rs0004_internal_pair45.py` and `python3 -I -B scripts/prove_rs0004_internal_pair_obstruction.py`. Both exit0 with empty stderr on Python3.12.16. The first exhausts3200 submitted component-filtered orientations under4096 budget; the independent second enumerates all3232 full-host injective orientations, records every rank/reason/obstruction and8 explicit edge maps, and checks three positive controls. Full logs and manifests preserve sources/inputs/argv/version/exits/raw+LF hashes beside the unchanged initial512 pass. Independent source LF1cebebd63ca56cb75554fd583a40782ca2fbccd7229e39abdd614e3db22a412f; full stdout LF93310df2c42faea3515dc5bc6a3a73fb900b9a007cf4f92016d72719597843ce. Independent code imports no submission solver. No search-cutoff nonexistence claim is used.

## Rank-two internal arithmetic exclusion — PR22

At audit eb582728d361839a4e82bcf3510d21aba45e530d run `python3 -I -B scripts/probe_rs0004_rank2_4096.py`, `python3 -I -B scripts/replay_rs0004_rank2_remaining.py` and `python3 -I -B scripts/prove_rs0004_rank2_remaining.py`. Python3.12.16 stdlib, assertions on, exits0 and empty stderr. Sources, exact argv/version/input/output raw+LF hashes and full obstruction logs/maps are in audits/phase28-rs0004-rank2-arithmetic. Independent source LF517fcd7cf2c95644dfbb960cd9ca02030f07f2a1abd2721c2a9257078ca741c4; stdout LFb752c267eb095925edbfae74e48f5091c0d18059541995096d52a79d6377280f. It explicitly reuses the pinned independent1cebebd library, imports no submitted solver and is not a third team. All4149 assignments,16 maps and5460 positive-control four-point checks are retained; no cutoff nonexistence inference.

## Rank-three-path arithmetic — PR23

Audit c3393abf5902882dde757d60f27563d84da63dc8: run `python3 -I -B scripts/replay_rs0004_rank3_path_arithmetic.py` and `python3 -I -B scripts/independent_rs0004_rank3_path_arithmetic.py`. Python3.12.16 stdlib, assertions enabled, exits0 and empty stderr. Full coordinates,14 bounded orbit searches,96 raw-row records/maps,282 minimal obstructions and manifests are in audits/phase28-rs0004-rank3-path-arithmetic. Construction stdout LF4a6e5f6bacf81d1424e06f6599c6e8276dfbe6f271a001e3187fb56bb16408a6; separate checker LF757210d76660ad27c22c0e479cfd461e1805d025f7a66b2c05dda94197abe16c and stdout LFed4f0c7d56e24e0a9c284d705c97d59fdba83ced462e22442b470fabb6f0563a. Exact source/input/argv/version/exits/raw+LF pins are retained. Reused prior independent libraries are explicit, not a third team; the checker imports no submitted solver or producer geometry helper.

## Rank-three-star arithmetic — PR24

Audit f839a443a885cf829b24234429add32697a23888: run `python3 -I -B scripts/replay_rs0004_rank3_star_arithmetic.py` and `python3 -I -B scripts/independent_rs0004_rank3_star_arithmetic.py`. Python3.12.16 stdlib, assertions enabled, exits0 and empty stderr. Full coordinates,4 orbit searches/260 trials,96 raw-row records/maps and282 minimal obstructions are retained under audits/phase28-rs0004-rank3-star-arithmetic with exact source/input/argv/version/exits/raw+LF hashes. Construction stdout LF2620ebc50c92b9ec0d9f9d17af9de70eca9708429693a8549d607514b52cd8ab; separate checker LF116c2578ad37fb6d8fca5dec7705bed57b14dabe505a84c42a2ba7d77e909201 and stdout LFeece52354a9e43177fdf05a5c3e0569cd5f5a121a967c9b113b870bf425b9b07. Prior independent libraries are pinned and reused explicitly, not a third team. No blind transfer of path maps/coordinates.

## Rank-four block-branch arithmetic — PR25

Audit1bae4631a5dc93532671b7987e16445a5107af6b: run `python3 -I -B scripts/replay_rs0004_rank4_block_arithmetic.py` and `python3 -I -B scripts/independent_rs0004_rank4_block_arithmetic.py`. Python3.12.16 stdlib, assertions enabled, exits0/empty stderr. Exact source/input/argv/version/exits/raw+LF evidence,20 searches/1071 trials,128 raw rows/maps,96 full coordinates and282 minimal obstructions are under audits/phase28-rs0004-rank4-block-arithmetic. Construction stdout LFfde1ab2ad9c43d0731373ad9cfc6ded7cd635a9a36ee602b36a0c710966175d4; separate checker LF0b072f40a2222e40ccbd8d92d9726feeb93c154a3827f1956b0af7fc549b2748 and stdout LF7c1fc9f22f3181d90bd230c4fcc7865541c7629d22f8a95eb2196f8e857e66b0. Prior independent libraries are explicitly pinned/reused, not a third team; actual28/36 dimensions and every source row are checked.

## Rank-four connector-path arithmetic — PR26

Audit5e4f86268f7a08bd3de5532ce63ccdbfa1d23a90: run `python3 -I -B scripts/replay_rs0004_rank4_path_arithmetic.py` and `python3 -I -B scripts/independent_rs0004_rank4_path_arithmetic.py`. Python3.12.16 stdlib, assertions enabled, both default replays exit0. Exact source/input/version/argv/exits/raw+LF manifests,21 searches/1299 trials,128 raw rows/maps,96 full coordinates and282 obstruction cases are under audits/phase28-rs0004-rank4-path-arithmetic. Producer stdout LFa80913a3ba92f756f03127dfc3240d63f9ab21bbabae706db3f0039cd83ea323; checker source LF88817f31e782aaa50e3d36893317791c2941c92457e789d0e8f699bfe1b040d9; checker stdout LFd4afcba32736257de8e50e13f8d40887191c04f496a145a6ad3efeeeaa12e254. Prior independent libraries are explicitly pinned/reused; actual28/36-point dimensions and every case are checked. New CI pins all3 new source files before replay.

## Rank-four connector-star arithmetic — PR27

Auditdf35f47c5b9fcd078dfbe8cde4d8170847ee97e1: run `python3 -I -B scripts/replay_rs0004_rank4_star_arithmetic.py` and `python3 -I -B scripts/independent_rs0004_rank4_star_arithmetic.py`. Python3.12.16 stdlib, assertions enabled, both default replays exit0/empty stderr. Source/input/version/argv/exits/raw+LF manifests,11 searches/778 trials,128 source rows/maps,96 full coordinates and282 obstruction cases are under audits/phase28-rs0004-rank4-star-arithmetic. Producer source LF228f9b6d8ea220f3a7a71a68de1b4bd913ae77dba9eaf933abb883f40a448f8b, stdout LF9c95023186fb192e9ed075b7cd46a1bfb33f396daad3c7b9db6a7f5b114ef7d8; checker source LFa6425ce394379913d456307470349af6ca17363789d9a8645ef908311a44df62, stdout LF3552c4e324ac7520302de910a872fec9f97a7f93ce2192f0b9ee3643cc1c59be. CI pins all3 new sources. Frozen next-coverage-inputs.json LF849e4607709d53f23b4091d2a919c30f7929a1260658e5692a9ab05de268f46b lists18 source files/58 JSONL records at817c171f; all hashes match, with no source-directory diff. Inventory is not a coverage proof.

## Frozen coverage ledger — PR28

Audit5b61dea2f002d09826ec3281d6852a0f67b65e25: `python3 -I -B scripts/reconcile_rs0004_coverage.py`, Python3.12.16 stdlib/assertions enabled, default exit0/empty stderr. Source LF98495cc23a4494c7fb8ef78232516344f84956ed89999a26c2cde91d0bc75aed;36-input pins LFdae6772c98a8e211f2ea57ac9c2a0607e0d9910de3275959786205a23f70c788; complete4574-line ledger LF0b046745e846d78b07c017dc79668eba969a7c1c83c5c46c4396acf6583b1eb2;96-row gap list LFc883ae7261e9775421a35ea3faaa7e0d497b1fb7dacdc4c8d50187c9c4204b29. Manifest records actual interpreter/version/argv/exits/source/input/stdout/stderr raw+LF hashes. Golden ledger/gap bytes are compared in full; all58 source records and4488 canonical rows accounted. Identity/provenance audit only, zero new geometry/exclusion proofs. Prior mathematical checks remain separate inherited CI jobs.

## CORE8 low-rank arithmetic and coverage — PR29

Audit1e156c832863b6d6650f651a847932433281f9d7: run `python3 -I -B scripts/restrict_rs0004_core_low.py`, `python3 -I -B scripts/verify_rs0004_core_low.py`, then `python3 -I -B scripts/update_rs0004_core_low_coverage.py`. Python3.12.16 stdlib/assertions enabled; all default exits0/empty stderr. Nine base inputs plus stage-specific logs, actual interpreter/version/argv/exits and source/input/stdout/stderr raw+LF hashes are retained underaudits/phase28-rs0004-core-low-arithmetic. Producer LF3956b40dcf8aa6eb287501c4e4bb73a3c6cf3debf9f054669fa6ed11cf5efcf5; checker LF7cb5263ef5dddd4e914a4a805a66454f75faca088bfcad9a56171e5e5ea856c4; certificates LFb3351f67852df58e0d77836e098978c56fd34efd575dcf5b32a7386c9b806e04; separate proof/geometry LFd1aced3cae4be2da242574c8f98d31a24246ff1a2e7d9e8f95942ffc3627a8d9; updated coverage LFc87afaf74ad978ce73910b830c68a389b48ba9714d0aeacf29e4c14c9f339537. Empty remaining-gaps file compared exactly; all original source/prior coverage artifacts unchanged. New shared module is CLI/evidence I/O only, prior independent algebra/cover code explicitly reused.

## Full arithmetic E15 equality audit — PR30

Audit7e7561f0eace1cde3127a71eafd4b16c6c445d79: run `python3 -I -B scripts/construct_rs0004_e15_equality.py` then `python3 -I -B scripts/verify_rs0004_e15_equality.py`. Python3.12.16 stdlib/assertions enabled; both default exits0/empty stderr. Six frozen inputs plus the construction log are SHA-pinned before use. Actual interpreter/version/argv/exits/source/input/stdout/stderr raw+LF manifests and complete coordinates/cover/hit-mask/profile evidence are underaudits/phase28-rs0004-e15-equality. Constructor LF8d9379958575d87e4724955148b91ba7ca64aa9fe6e4047346c9e7bac2ee0229; checker LF739e0faa52e30066066db80013851f3a02e208f32e883eb6adc12069e82cec04; construction LFf0572863aeb6c414143a563e44356a0868bbb604acc93cc031acdf99267aad5e; separate stdout LF0290baf0c148cf2f8702efa7d249882e82c5dd36bb06ac4e10a2524ed5ef1d48. New source-pinned CI runs both; shared new code is I/O only, prior independent cover library explicitly reused. No old source/coverage artifact changes.

## Affine gluing proof checks and history preservation — PR31

Audit693e1cefc0b2fdc0367b9acc1c11ff071f1c8b70: `python3 -I -B scripts/construct_rs0004_gluing.py` then `python3 -I -B scripts/verify_rs0004_gluing.py`. Python3.12.16 stdlib/assertions enabled, both default exits0/empty stderr. Proof LF2c7a6ba44b762b9c570da71c7ad3d1668cfbbcb526d383b7078e72ed22b8b8d7; constructor LFc5ab3f1b1b75f00816ead3e19cfa052c328672c1d5dcd7b2745350a22f22ad8d; checker LF9b8b4fcab1dc83a963710a9b4549ff636223700f2123cad095dafb21bb4633a8; construction LF60d99c246e5c4d5fb5924644542a0b1c6f94e3ceb9f90a3f0b5fbe5a5209f5f1; separate output LF6dcd198be952beac10e73947c66232375ac8c1ed29cee214aa1bf7b19e0c96c1. Named finite domains/controls/actual family coordinates/covers and actual interpreter/version/argv/exits/raw+LF manifests are underaudits/phase28-rs0004-affine-gluing. Four frozen base inputs; shared new code is I/O only. The previous49452-character public issue10 body throughPR30 is preserved exactly in audits/coordination-2026-12-05/issue10-through-PR30.snapshot.json and LF-normalized Markdown; manifest verifies equality/hashes before compacting current status. Comments untouched. Next I-E-I pool pins/raw indices are in next-iei-inputs.json there; no triple verdict yet.

## Shared EXT14 triples — PR32

At6b7acf875b40c7f0e77ac70c0e2f41da6ecc94e8, run python3 -I -B scripts/construct_rs0004_iei.py then scripts/verify_rs0004_iei.py. Inspected code, Python3.12.16 stdlib/assertions, both default replays exit0/empty stderr and compare full bytes. Exact sources/inputs/argv/version/raw+LF evidence under audits/phase28-rs0004-iei-triples. Construction LF7702449c81b28024b2c0592f4025d87b0a8e938e02fda62a545da251f31af0f3; independent LFd004839d1d921aa26cdad407420c73dab40d5bea11035a5647f4fea89364a134. All9216 rows,64 coordinates,112 full-host trials,2,013,760 fours,3,400,320 five-edge subsets and exact covers/profiles retained. Separate checker imports no producer/submitted solver, explicitly reuses pinned independent cover/matching library22d93d0. CI pins all3 new executable files and runs both commands; finite domain and exclusions are exact, no prescribed-host/global claim.
