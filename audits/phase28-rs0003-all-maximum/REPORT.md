# All maximum-nine choices: selection dependence in every host

The complete10170 maximum-set choices across336 shared-CORE8 graphs refute
residual tau/k invariance in every host. tauR can be25,26,27,28 and k3,4,5,6;
the previous supplied canonical choice had26/4 in each graph. Every maximum
choice still has2..5 isolates,so none gives an all-positive-L residual.
Known optimal31-covers lift to exact ledger5360=2W for every choice. These
finite results do not prove arbitrary-host recovery or universal density.
AI independent implementations,pending distinct review; no human/formal or
novelty certification. Both assignments remain open.

[PROOF.md](PROOF.md) supplies X1-X3: maximum-set product completeness,
degree-two dual matching/forced-cover identities,and exact selection and
charge consequences. Source PR40 3a468aea89046e510976427618cefba328831e9b
and six pinned next sources. No prior mathematical helper is imported or
executed. Coordinates and host graphs are unchanged;294 verified realized
graphs contribute9570 selections,42 graph-only prescribed-source exclusions
contribute600. Prior integer geometry is inherited,not10170 new realizations.

## Domain, minima and exact evidence

The fixed10-vertex conflict component has maximum4 with5 maxima. Variable
12/13-vertex components have maximum5 with2,3,5,6,8,9 or12 maxima. Explicit
local lists and full Cartesian products give per-host counts10,15,25,30,40,
45,60 for78,36,32,72,16,58,44 hosts respectively. Producer include/exclude
recursion preserves all ties; checker independently visits2580480 local
vertex subsets. No symmetry pruning,cutoff or unclassified selection.

The679 literal component catalog entries cover255510 occurrences with
33360 isolates. Maximum component size27,maximum edge count13. Producer
hyperedge branching and independent dual matching DP agree on all minima
and every lifted forced cost. Checker visits112168 catalog matching states,
equivalent to5970396 expanded occurrence states. It does NOT enumerate the
39150134352 expanded vertex-cover subsets. X2/X2F prove why the exact
matching method suffices,including isolated points and unhit edges.

| tauR | k | selections | realized selections | sum gamma | sum L |
|---:|---:|---:|---:|---:|---:|
|25|3|3648|3648|4514|-1440|
|26|4|4872|4392|3914|-840|
|27|5|1458|1338|3314|-240|
|28|6|192|192|2714|360|

Spectra{25,26,27},{25,26,27,28},{26,27} occur52,170,114 times. Explicit
minimum/maximum selection witnesses and the prior canonical witness index
are stored in every case. Best k is6 for170 hosts and5 for166; worst k3
for222 and4 for114. Isolate counts2/3/4/5 occur3390/2460/2400/1920 times.
All numeric component signatures are inventories,not isomorphism assertions.

Each full optimal cover C gives D=T minus C and explicit least-covered-
endpoint routes. Direct branching and independently computed forced dual
minima show saving exactlyk. Originalt9 and every component cost remain:
sum gamma-954+600k=5360. Structural-credit change compensates the changing
k. The lift requires a known optimal full cover; no noncircular universal
pool theorem follows. Previous preload/half/omission/arithmetic/28-point
controls remain in the inherited workflows and original artifacts.

## Reproduction and next structural question

Inspected Python3.12.16,stdlib,assertions enabled,isolated processes:

```bash
python3 -I -B scripts/construct_rs0003_all_maximum.py
python3 -I -B scripts/verify_rs0003_all_maximum.py
```

First --record captures and both default golden replays pass with exit0
and empty stderr; --record refuses overwrite. Manifests retain full source/
input/proof/executable/version/argv/exit/raw+LF hashes. Proof and three
executable pins are checked by new CI,with eleven inherited workflows;
hosted exact-head results are recorded on the review PR.

Next: derive and independently audit the5-by-q maximum-choice tau/charge
matrices. Test additive factorization through exact mixed differences and
explain any interaction with literal residual edges/dual matchings,not
just repeated census values. next-selection-matrix-inputs.json pins six
sources and states prospective acceptance. No factorization theorem or
extension beyond this fixed family is supplied here. Worker/access/cost/
scientific-review/merge boundaries are unchanged; no new worker or phase.
