# Weighted 53% transversal bound (Erdős #757)

**Phase:** XVII–XX  
**Status:** `HYPOTHESIS` / \(\Delta\le 2\) case `ESTABLISHED`; \(t=1\) maximal pack forbidden `ESTABLISHED` (XX); irreducible subcubic `INCOMPLETE`  
**Store:** independent of OPL; exact rationals only.  
**Primary handoff:** `PHASE_XX_COMPLETE_REPORT.md`  
**XVIII report:** `docs/phase18-session-report.md`

## Layman

Classical Henning–Yeo says a conflict-hitting set cannot be too large relative to vertices and bolts. Replacing its 9/17 density by 53% means asking for a slightly stronger linear budget on the same ingredients. Degree-4 bolts sit exactly on the break-even line for that budget, so high-degree points can be deleted without breaking the inequality. Known constructions (including the self-similar tower) still obey the stronger budget; what remains is to clear the stubborn low-degree core.

## Candidate inequality

\[
\boxed{300\,\tau\le 88n+53m.}
\]

Equivalently \(\tau\le\tfrac{22}{75}n+\tfrac{53}{300}m\).

### Consequence under MidInj \(m\le n-2\) (\(n\ge 2\))

\[
\tau\le\frac{141n-106}{300},\qquad
\alpha=n-\tau\ge\frac{159n+106}{300}=\frac{53}{100}n+\frac{106}{300}.
\]

So the inequality implies the universal density lower bound \(\alpha\ge 53n/100\) (plus a positive constant).

### Family embedding

For target density \(c\in(0,1]\),
\[
\tau\le\Bigl(1-\frac{4c}{3}\Bigr)n+\frac{c}{3}m.
\]
At \(c=9/17\) recover HY \(17\tau\le 5n+3m\); at \(c=53/100\) recover the candidate; at \(c=5/9\) get \(27\tau\le 7n+5m\) (sufficient for \(5/9\), possibly stronger).

Every member of the family satisfies \(a+4b=1\) with \(a=1-4c/3\), \(b=c/3\).

## Verdicts

| Claim | Status |
|---|---|
| Cleared form \(\Leftrightarrow\) family at \(c=53/100\) | **ESTABLISHED** |
| \(m\le n-2\Rightarrow\alpha\ge 53n/100+106/300\) | **ESTABLISHED** (conditional on inequality) |
| Deg-\(\ge 4\) reduction preserves family inequalities | **ESTABLISHED** (`weighted_reduction_theorem`) |
| Known constructions obey \(300\tau\le 88n+53m\) | **ESTABLISHED** (finite census; \(S_K\) slack \(245+69K\)) |
| All linear \(\Delta\le 2\) hosts obey the inequality | **ESTABLISHED** (XVIII Ass1, HS Thm3(5)) |
| Inequality holds for all realizable AP-hypergraphs | **INCOMPLETE** (irreducible \(\Delta=3\) open) |
| Universal \(\alpha\ge 53n/100\) | **INCOMPLETE** (needs irreducible closure) |
| Self-similar refutes \(5/9\) lower bound | **REFUTED** as a claim (only forbids \(>5/9\)) |
| Realizable weighted CE found | **No** (Ass8; abstract F7 unrealizable) |

## Distinction (Ass1)

- **CE to the weighted inequality:** some realizable \(H\) with \(300\tau>88n+53m\).
- **CE to 53% density:** some \((4,5)\)-set with \(\alpha/n<53/100\).

HY-tight saturated hosts would violate the weighted form (gap \((3n+2)/17\)), but none of the store constructions are HY-tight. A weighted CE need not be a density CE if \(m\ll n-2\).

## Dependencies

- Reduction theorem: `theory/lemmas/weighted_reduction_theorem.md`
- Credit catalog: `theory/lemmas/reduction_credit_catalog.md`
- HY stability: `theory/conjectures/henning_yeo_stability.md`
- Cert: `data/certificates/phase17-weighted-53.json`
