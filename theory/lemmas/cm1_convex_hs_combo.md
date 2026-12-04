# CM1 — Convex Haxell–Scott combination (Phase XX Ass2)

**Phase:** XX  
**Status:** inequality `ESTABLISHED` (conditional on a chosen maximal star pack \(T\)); universal weighted close `INCOMPLETE`  
**External:** Haxell–Scott, arXiv:1406.7227, Theorem 3 (3) and (5)  
**Depends on:** XIX Ass4 global stars (HS5 lift); XVIII \(\tau\le m-\nu(L)\); XX Ass1 residual anchors

## Layman

Two matching lower bounds on the leftover bolt-overlap graph can be blended. One is the cubic-leaning HS (5) already lifted to \(9\tau\le 2n+2m+F\). The other is HS (3). Five copies of the first plus one of the second cancel the star-pack size and leave a single inequality CM1 whose only shape penalty involves leftover components and a few degree counts. When the leftover is connected enough, CM1 already clears 53%. That still needs a good pack to exist.

## Residual line-graph parameters

Let \(T\) be maximal co-AP independent, \(t=|T|\), residual \(H-T\) with \(\Delta\le 2\), \(m_{\mathrm{res}}=m-3t\), \(z\) isolates, \(n_{\mathrm{live}}=n-t-z\), and \(L=L(H_{\mathrm{live}})\). Write:

- \(b_i\) = number of degree-\(i\) vertices of \(L\) for \(i\in\{1,2,3\}\),
- \(c_1\) = number of isolated vertices of \(L\) (= single-edge components of \(H_{\mathrm{live}}\)),
- \(c\) = total number of components of \(L\) (= edge-components of \(H_{\mathrm{live}}\)),
- \(c_{\mathrm{nt}}=c-c_1\) = nontrivial components,
- \(\ell=|E(L)|\),
- \(m_{\mathrm{res}}=c_1+b_1+b_2+b_3\).

## HS Theorem 3 statements (external)

For a subcubic graph \(G\) with \(c(G)\) components (Haxell–Scott arXiv:1406.7227 Thm 3):
\begin{align}
\nu(G)&\ge n_2/2+n_1/2-c/2,\tag{1}\\
\nu(G)&\ge n_2/3+2n_1/3-c,\tag{2}\\
\nu(G)&\ge n_3/4+n_2/2+n_1/4-c/2,\tag{3}\\
\nu(G)&\ge 7n_3/16+3n_2/8+3n_1/16-c/8,\tag{4}\\
\nu(G)&\ge 4n_3/9+n_2/3+2n_1/9-c/9.\tag{5}
\end{align}
Isolated vertices (deg 0) are components with \(n_1=n_2=n_3=0\) and \(\nu=0\); they contribute only through the \(-c\) terms.

## Nontrivial form of (3) — `ESTABLISHED`

Apply (3) to the nontrivial part of \(L\) (delete isolated \(L\)-vertices). Then \(c(G)=c_{\mathrm{nt}}\) and
\[
4\nu(L)\ge b_3+2b_2+b_1-2c_{\mathrm{nt}}=b_3+2b_2+b_1-2(c-c_1).
\]
(The isolated \(L\)-vertices contribute \(\nu=0\).)

## Transversal lift with singletons — `ESTABLISHED`

Always \(\tau(H-T)\le m_{\mathrm{res}}-\nu(L)\) (XVIII). Hence
\[
4\tau(H-T)\le 4m_{\mathrm{res}}-(b_3+2b_2+b_1)+2(c-c_1).
\]
Substitute \(b_1+b_2+b_3=m_{\mathrm{res}}-c_1\):
\begin{align*}
4m_{\mathrm{res}}-b_3-2b_2-b_1+2c-2c_1
&=4m_{\mathrm{res}}-(m_{\mathrm{res}}-c_1)-b_2+2c-2c_1\\
&=3m_{\mathrm{res}}-b_2+2c-c_1.
\end{align*}
So
\[
\boxed{4\tau(H-T)\le 3m_{\mathrm{res}}-b_2+2c-c_1.}
\]

**Empty residual.** If \(m_{\mathrm{res}}=0\) then \(\tau(H-T)=0\) and the display is \(0\le 0\).

**Disconnected.** Already encoded by \(c\) and \(c_1\).

## Lift through \(T\) — `ESTABLISHED`

\(\tau(H)\le t+\tau(H-T)\) and \(m_{\mathrm{res}}=m-3t\) give
\[
4\tau\le 4t+3(m-3t)-b_2+2c-c_1=3m-5t-b_2+2c-c_1.
\]
\[
\boxed{4\tau(H)\le 3m-5t-b_2+2c-c_1.}
\]

## HS5 (Phase XIX Ass4) — `ESTABLISHED`

From HS (5) on each residual edge-component (including single-edge equality cases):
\[
9\tau(H-T)\le 2n_{\mathrm{live}}+2m_{\mathrm{res}}+c,
\]
hence
\[
\boxed{9\tau(H)\le 2n+2m+t+c-2z.}\tag{HS5}
\]

## CM1 combination — `ESTABLISHED`

Compute \(5\cdot(\mathrm{HS5})+(4\tau\text{ inequality})\):
\begin{align*}
5(9\tau)&\le 5(2n+2m+t+c-2z),\\
4\tau&\le 3m-5t-b_2+2c-c_1.
\end{align*}
Sum:
\[
49\tau\le 10n+10m+5t+5c-10z+3m-5t-b_2+2c-c_1.
\]
The \(t\) terms cancel, and
\[
\boxed{49\tau\le 10n+13m+7c-10z-b_2-c_1.}\tag{CM1}
\]

### Coefficient audit

| Term | Source | Coeff in CM1 |
|---|---|---|
| \(n\) | \(5\times 2\) from HS5 | \(10\) |
| \(m\) | \(5\times 2\) from HS5 \(+\,3\) from (3)-lift | \(13\) |
| \(c\) | \(5\times 1\) from HS5 \(+\,2\) from (3)-lift | \(7\) |
| \(z\) | \(5\times(-2)\) from HS5 | \(-10\) |
| \(b_2\) | \(-1\) from (3)-lift | \(-1\) |
| \(c_1\) | \(-1\) from (3)-lift | \(-1\) |
| \(t\) | \(5\times 1-5\) | \(0\) (cancels) |

Inequality directions: both summands are upper bounds on multiples of \(\tau\); summing preserves \(\le\). Singletons enter only as \(c_1\) in the (3)-lift (and as part of \(c\) in HS5). No assumption that \(L\) is connected beyond the component counters.

## Weighted sufficiency — `ESTABLISHED` (arith)

CM1 implies weighted \(300\tau\le 88n+53m\) whenever
\[
\frac{300}{49}(10n+13m+7c-10z-b_2-c_1)\le 88n+53m,
\]
i.e.
\[
300(10n+13m+7c-10z-b_2-c_1)\le 49\cdot 88\,n+49\cdot 53\,m=4312n+2597m,
\]
\[
300(7c-10z-b_2-c_1)\le 1312n-1303m=9n+1303p,
\]
where \(p=n-m\). So
\[
\boxed{300(7c-10z-b_2-c_1)\le 9n+1303p}\quad\Rightarrow\quad\text{weighted 53% via CM1.}
\]

### Connected residual / tiny penalty

If \(c\le 1\) and the nonpositive terms \(-10z-b_2-c_1\le 0\) are dropped (worst case \(z=b_2=c_1=0\), \(c=1\)):
\[
49\tau\le 10n+13m+7,\qquad\alpha=n-\tau\ge\frac{39n-13m-7}{49}.
\]
Under MidInj \(m\le n-2\) and \(n\ge 2\):
\[
\alpha\ge\frac{39n-13(n-2)-7}{49}=\frac{26n+19}{49}.
\]
Asymptotic density \(26/49\approx 0.530612>53/100\). Exact finite: \((26n+19)/49\ge 53n/100\) iff \(2600n+1900\ge 2597n\) iff \(3n+1900\ge 0\), always.

**Status:** this clears weighted 53% **on hosts admitting a maximal \(T\) with \(c\le 1\)** (and the dropped terms not hurting — they only help). **Not universal** until every remaining min-CE candidate admits such a \(T\) (or satisfies the general sufficiency \(300(7c-10z-b_2-c_1)\le 9n+1303p\)).

## Other convex HS combos

Any nonnegative combination \(\lambda_5\cdot(\mathrm{HS5})+\lambda_3\cdot(4\tau\text{-ineq})\) with \(\lambda_5,\lambda_3\ge 0\) yields a valid upper bound on \(\tau\). The ratio \(5:1\) is the unique solution that cancels \(t\) while keeping integer coefficients from one copy of the cleared (3)-lift and an integer multiple of HS5. Other ratios leave a \(t\) remainder (usable when \(t\) is small). Combinations with HS (1)(2)(4) are possible but not needed for CM1 as stated. Full attribution: HS bounds from Haxell–Scott arXiv:1406.7227 Thm 3; transversal matching from XVIII; HS5 lift from XIX Ass4; \(t\)-cancellation and sufficiency arithmetic Phase XX.

## Verdicts

| Claim | Status |
|---|---|
| \(4\tau(H-T)\le 3m_{\mathrm{res}}-b_2+2c-c_1\) | **ESTABLISHED** |
| \(4\tau\le 3m-5t-b_2+2c-c_1\) | **ESTABLISHED** |
| CM1 \(49\tau\le 10n+13m+7c-10z-b_2-c_1\) | **ESTABLISHED** |
| Sufficiency \(300(7c-10z-b_2-c_1)\le 9n+1303p\) | **ESTABLISHED** |
| \(c\le 1\Rightarrow\alpha\ge(26n+19)/49\) | **ESTABLISHED** (conditional on such \(T\)) |
| Every min CE admits good \(T\) for CM1 | **INCOMPLETE** |
