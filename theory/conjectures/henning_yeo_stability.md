# Henning–Yeo slack and stability

**Phase:** XVII–XVIII  
**Status:** identities `ESTABLISHED`; linear-slack forcing `INCOMPLETE`  
**Ass7 audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass7-hy-audit.md`

## Layman

Henning–Yeo leaves spare change \(J\). Rewriting Sidon size in terms of anchors and that spare change shows that beating 9/17 — and especially reaching 53% — needs spare change that grows with the number of points. Near a saturated host the weighted 53% budget is strictly hungrier than HY, so a weighted counterexample would need almost no HY spare change.

## Identities

Write \(J:=5n+3m-17\tau\ge 0\) (HY) and \(p:=n-m\). Then
\[
17\alpha=9n+3p+J.
\]

### Weighted deficit link (Ass7) — `ESTABLISHED`

With weighted deficit \(D:=300\tau-88n-53m\),
\[
\boxed{17D=4n-m-300J.}
\]
Hence a weighted CE (\(D>0\)) forces
\[
J<\frac{4n-m}{300}.
\]
Near MidInj saturation \(m=n-2\): \((4n-m)/300=(3n+2)/300\approx n/100\). So any weighted CE that is nearly MidInj-saturated must be HY-near-equality (\(J=O(n/100)\)).

External stability reference: Henning–Yeo DOI `10.1007/s00373-021-02285-x` (store: forbids F7 = AG(2,3)−2, not the Fano plane).

### Density thresholds

\[
\alpha\ge\frac{53}{100}n\quad\Longleftrightarrow\quad 3p+J\ge\frac{n}{100},
\]
\[
3p+J\ge\frac{n}{1000}\quad\Longrightarrow\quad\alpha\ge\frac{9001}{17000}n.
\]
Target forms \(3p+J\ge n/100\) or \(\ge(1/1000+\varepsilon)n\) remain unproved. Finite slack is **not** a linear guarantee.

## Relation to \(300\tau\le 88n+53m\)

Near saturation \(m=n-2\), a HY-tight host (\(J=0\)) exceeds the weighted RHS by \((3n+2)/17>0\). HY alone does **not** imply weighted 53% near saturation.

## Stability near HY equality

| Regime | \(3p+J\) | Density vs 53% | Status |
|---|---|---|---|
| Forced MidInj \(p=2\), \(J=O(1)\) | \(O(1)\) | \(\to 9/17\) or \(9001/17000\), not 53% | **ESTABLISHED** obstruction for “anchors only” |
| Weighted CE \(\Rightarrow J<(4n-m)/300\) | near sat \(\approx n/100\) | must be HY-near-tight | **ESTABLISHED** |
| \(S_K\) | \(20+4K=\Theta(n)\) | \(\to 5/9>53/100\) | **ESTABLISHED** |
| Linear positive slack theorem | \(3p+J=\Omega(n)\) | would give 53% or beat \(9001/17000\) | **INCOMPLETE** |

## Priority

Prefer mechanisms that produce **positive linear** slack \(3p+J=\Omega(n)\) over constant-credit improvements. Phase XVIII prioritizes DRC/irreducible closure over a pure HY-stability route; no finite-slack substitute for a linear guarantee is claimed.
