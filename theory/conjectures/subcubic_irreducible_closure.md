# Subcubic irreducible closure for weighted 53%

**Phase:** XVIII; updated XIX–XX  
**Status:** narrowed target `ESTABLISHED` (XIX–XX corrections); full closure `INCOMPLETE`  
**Depends on:** XVII–XX lemmas  
**Primary handoff:** `PHASE_XX_COMPLETE_REPORT.md`

## Layman

After all the peeling rules, a stubborn counterexample — if one exists — must be a degree-at-most-3 bolt system where every leftover after deleting a triple-point is still load-bearing and has no long degree-2 necklace. Phase XVIII also claimed such a host never puts three triple-points on one bolt; Phase XIX demoted that claim (bad waste argument). Closing the conjecture means proving no remaining host can break the 53% budget — via global star packs, connector networks, small-deficit rigidity, or a repaired 3-deg3 argument.

## Irreducible form (min weighted CE)

A size-minimal realizable CE \(H\) to \(300\tau\le 88n+53m\) satisfies:

| Property | Source | Status |
|---|---|---|
| \(\Delta\le 3\), no isolates, MidInj \(m\le n-2\) | XVII | **ESTABLISHED** |
| No \(G\ge 0\) cut (incl. \(q\)-redundant form) | XVII + XVIII Ass6 | **ESTABLISHED** |
| Edge-critical for the weighted inequality | XVII | **ESTABLISHED** |
| For every deg-\(3\) \(v\): \(H-v\) edge-critical (DRC1) | XVIII Ass3 | **ESTABLISHED** |
| \(\mathrm{slack}(H-v)\in[0,52]\); no isolates in \(H-v\) | XVIII Ass2–3 | **ESTABLISHED** |
| No \(\Delta\le 2\) component with \(m\ge 2\) in \(H-v\) | XVIII Ass5 | **ESTABLISHED** |
| No edge of three deg-\(3\) vertices | XVIII Ass4 / XIX Ass1 | **INCOMPLETE** (demoted) |
| Full-drop pairs with \(e\ge 3\) lie in some min transversal | XVIII Ass4 | **ESTABLISHED** |
| Three deg-3 on one edge ⇒ some min \(T\) contains all three | XVIII/XIX | **ESTABLISHED** (flexibility only) |
| \(\Delta\le 2\) hosts themselves obey weighted 53% | XVIII Ass1 | **ESTABLISHED** |
| Connector graph on nonadj deg-3 = matching + isolates | XIX Ass3 | **ESTABLISHED** |
| Config (2)–(4) connector patterns forbidden | XIX Ass2 | **ESTABLISHED** |
| Config (1) present ⇒ \(D\le 18\) | XIX Ass2/7 | **ESTABLISHED** |
| Residual anchors \(p_{\mathrm{res}}=p+2t-z\) (not deg-1) | XX Ass1 | **ESTABLISHED** |
| CM1 \(49\tau\le 10n+13m+7c-10z-b_2-c_1\) | XX Ass2 | **ESTABLISHED** |
| Maximal \(\lvert T\rvert=1\) forbidden | XX Ass4 | **ESTABLISHED** |
| Maximal \(\lvert T\rvert=2\) forbidden | XX Ass5 | **CONDITIONAL** |

## Missing theorem (exact gap)

**Conjecture (irreducible closure).** Every realizable MidInj linear host satisfying the table above (without assuming the demoted 3-deg3 ban) admits either:

1. a maximal co-AP independent \(T\) with \(100 F(T)\le 64n-41m\) (Ass4 sufficient condition), or an exact-matching residual proof of weighted 53%; or
2. a \(G\ge 0\) connector / combined cut; or
3. a small-deficit residual contradiction at \(D\le 18\) (when config (1) is present); or
4. a repaired, non-fallacious ban on 3-deg3 edges under DRC1,

contradicting irreducibility — hence no weighted CE exists.

## Why global-star / connector routes do not yet close (Ass9 D)

- **Global stars:** Ass4 gives a clean sufficient condition on \(F(T)\); Ass5 does not prove every remaining host admits a good \(T\). Suff-cond fail ≠ weighted fail (exact matching may still work).
- **Connectors:** Matching structure is forced on nonadj pools, and configs (2)–(4) are banned, but direct-AP evasion (centers sharing edges) and hosts with no config-(1) pair remain. Config (1) only caps \(D\le 18\) — rigidity not finished.
- **3-deg3:** OT flex forces containment; waste contradiction **REFUTED** as general logic; CE-restricted ban **INCOMPLETE**.

## What is NOT claimed

- Bookkeeping alone does not prove weighted 53%.
- Abstract F7-type hosts with \(D>0\) exist but are **not** AP-realizable; they do not refute the conjecture for realizable AP-hypergraphs.
- Self-similar \(S_K\) does not refute a \(5/9\) lower bound.
- No new unconditional constant \(>9001/17000\).

## Verdicts

| Claim | Status |
|---|---|
| Narrowed irreducible form (XIX-corrected) | **ESTABLISHED** |
| Closure / no weighted CE | **INCOMPLETE** |
| Universal \(300\tau\le 88n+53m\) | **INCOMPLETE** |
| Universal \(\alpha\ge 53n/100\) | **INCOMPLETE** |
