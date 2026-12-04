# Optimal star selection (minimize \(F(T)\))

**Phase:** XIX  
**Status:** sufficient-condition analysis `ESTABLISHED`; universal existence of good \(T\) `INCOMPLETE`  
**Depends on:** `global_star_elimination.md`  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass5-star-selection-audit.md`

## Layman

Among all maximal packs of pairwise non-coterminal triple-points, some packs leave a leftover that is easier for the budget than others. The score is “pack size, plus leftover bolt-clusters, minus twice the lonely points created.” Near a saturated host you need that score under about \(0.23n\). Finding a pack that good on every leftover stubborn host would finish 53% via Ass4 — but that existence is a conjecture, not a theorem. Failing the score test on a host is not the same as that host breaking the weighted inequality.

## Functional

For maximal independent \(T\subset V(G_3)\),
\[
F(T)=|T|+c(H-T)-2z(H-T),
\]
with \(c,z\) as in `global_star_elimination.md`. Weighted 53% holds on \(H\) whenever \(100 F(T)\le 64n-41m\) for some such \(T\).

## Near-saturation target

Under MidInj \(m\le n-2\), the most demanding RHS is at \(m=n-2\): need \(F\le(23n+82)/100\). Heuristic density \(\approx 0.23n\).

## Levers investigated — status

| Lever | Idea | Status |
|---|---|---|
| Min \(\|T\|\) among maximal ind. sets | Smaller \(t\) helps \(F\), but may increase \(c\) or reduce \(z\) | Tradeoff **open**; no universal min-\(t\) formula |
| Isolate-creating packs | Prefer \(T\) that isolates many stubs (\(z\uparrow\)) | Local gain **ESTABLISHED** arithmetically; global max-\(z\) **INCOMPLETE** |
| Connectivity-preserving packs | Reduce \(c\) by merging residual paths via different \(T\) | Exchange heuristics **INCOMPLETE** |
| Local exchanges | Swap \(v\in T\) for a neighbor in \(G_3\) to cut \(c\) or raise \(z\) | No complete improving theory |
| Exact residual matching | Replace HS by \(\tau\le m_{\mathrm{res}}-\nu(L)\) | Can prove weighted on a host even when \(F\) fails HS test — **method ESTABLISHED** |
| Connectors / DRC1 / OT flex | Restrict residual shape so every maximal \(T\) has small \(F\) | Partial (Ass2–3); not closed |
| Arithmetic / MidInj | Limit \(G_3\) density | Soft constraints only |

## Sufficient-condition fail ≠ weighted fail — `ESTABLISHED`

If every maximal \(T\) has \(100 F(T)>64n-41m\), the Ass4 **HS route** does not certify weighted 53% on that host. The host may still satisfy \(300\tau\le 88n+53m\) by:

- exact matching on \(H-T\) beating HS;
- a non-maximal independent set with better ledger (rarely useful — maximality gives \(\Delta\le 2\));
- other reductions (connectors, DRC1, single-vertex).

Conversely, a realizable CE (if any) must evade **all** routes: every \(T\) fails the sufficient condition **and** exact matching / connectors / deficit rigidity fail to close.

## Closure candidate (not assumed)

**Conjecture.** Every remaining irreducible MidInj linear host (Phase XVIII form, with 3-deg3 prohibition **not** assumed) admits a maximal co-AP independent \(T\) with \(100 F(T)\le 64n-41m\), or else admits a connector/\(G\ge 0\) cut, or else admits an exact-matching residual proof of weighted 53%.

**Do not treat this conjecture as a theorem.**

## Verdicts

| Claim | Status |
|---|---|
| \(F\)-sufficient condition for weighted | **ESTABLISHED** (via Ass4) |
| Near-sat \(\approx 0.23n\) threshold | **ESTABLISHED** (arith) |
| Every irreducible host has good \(T\) | **INCOMPLETE** |
| Suff-cond fail ⇒ weighted fail | **REFUTED** as implication (exact matching / other routes) |
| Realizable CE to the sufficient condition | **not found**; not a nonexistence proof |
