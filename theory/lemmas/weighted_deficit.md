# Weighted deficit for minimal counterexamples

**Phase:** XVIII  
**Status:** deficit calculus `ESTABLISHED`; structural constraints on \(H-v\) `ESTABLISHED` (conditional on min CE)  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass2-deficit-audit.md`

## Layman

If a bolt system breaks the 53% budget, measure the breach by a positive integer deficit \(D\). Deleting one triple-point drops the budget by a controlled amount, so the leftover system is almost tight — its spare change is \(53-D\), at most 52. That pins the leftover into a narrow numerical band.

## Definition

For a linear \(3\)-uniform host \(H\) set
\[
D(H):=300\tau(H)-88n-53m.
\]
The weighted inequality is \(D(H)\le 0\). A **weighted CE** has \(D(H)>0\). A **minimal CE** minimizes \(n\), then \(m\), among realizable AP-hypergraphs with \(D>0\).

## Degree-3 deletion — `ESTABLISHED`

Let \(H\) be a minimal weighted CE and \(v\) a degree-\(3\) vertex (so \(e(\{v\})=3\)). Write \(H'=H-v\) (delete \(v\) and its three edges). Then \(n'=n-1\), \(m'=m-3\), and
\[
\tau(H)\le 1+\tau(H').
\]
Minimality \(\Rightarrow D(H')\le 0\), i.e. \(300\tau(H')\le 88(n-1)+53(m-3)\). Combining,
\begin{align*}
300\tau(H)
&\le 300+300\tau(H')
\le 300+88n-88+53m-159
=88n+53m+53.
\end{align*}
Since \(D(H)=300\tau-88n-53m>0\),
\[
\boxed{1\le D(H)\le 53.}
\]
Moreover \(\tau(H')=\tau(H)-1\) (else \(D(H)\le 0\) from the display with a stricter drop), and the **slack** of \(H'\) satisfies
\[
\mathrm{slack}(H'):=88(n-1)+53(m-3)-300\tau(H')=53-D(H)\in\{0,1,\ldots,52\}.
\]

## Constraints on \(H-v\)

| Constraint | Reason | Status |
|---|---|---|
| \(D(H')\le 0\) and \(\mathrm{slack}(H')\le 52\) | above | **ESTABLISHED** |
| No isolate in \(H'\) | an isolate costs \(88\) on the ledger while slack\(\le 52\) | **ESTABLISHED** (see DRC note) |
| No component of \(H'\) with slack \(>52\) | additivity of slack; total slack \(\le 52\) | **ESTABLISHED** |
| \(\Delta(H)\le 3\), no \(G\ge 0\) cut in \(H\) | Phase XVII reduction | **ESTABLISHED** (prior) |

## Verdicts

| Claim | Status |
|---|---|
| \(1\le D\le 53\) for deg-3 deletion in min CE | **ESTABLISHED** |
| \(\tau(H-v)=\tau-1\), slack\(=53-D\in[0,52]\) | **ESTABLISHED** |
| Universal nonexistence of weighted CE | **INCOMPLETE** |
