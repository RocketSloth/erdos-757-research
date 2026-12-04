# Small-deficit residual rigidity

**Phase:** XIX  
**Status:** deficit–credit link `ESTABLISHED`; full residual classification at \(D\le 18\) `INCOMPLETE`  
**Depends on:** XVIII deficit + DRC1 + Ass5 slack ban; XIX connector config (1)  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass7-deficit-rigidity-audit.md`

## Layman

A counterexample’s breach of the 53% budget is a positive integer at most 53. If the host contains even one “two triple-points joined by a single connector” gadget, that breach is at most 18. The leftover after deleting those two points is then squeezed into a very tight spare-change band — still edge-critical, still free of long low-degree chains — and that rigidity is the place to look for a final contradiction. The squeeze is real; the final contradiction is not yet written.

## Recap (XVIII) — `ESTABLISHED`

For min CE \(H\) and deg-3 \(v\):
\[
1\le D(H)\le 53,\qquad \tau(H-v)=\tau-1,\qquad \mathrm{slack}(H-v)=53-D\in[0,52].
\]
DRC1: \(H-v\) edge-critical. Ass5: no nontrivial \(\Delta\le 2\) component with \(\ge 2\) edges in \(H-v\). No isolates in \(H-v\).

## Connector config (1) ⇒ \(D\le 18\) — `ESTABLISHED`

From `degree_two_connectors.md`: two pairwise-nonadjacent deg-3 centers joined by \(\ge 1\) connector give a cut with \(G\ge -18\). For any cut with credit \(G\) and residual obeying the weighted inequality,
\[
D(H)\le -G.
\]
At the config-(1) floor \(G=-18\): \(\boxed{D(H)\le 18}\), hence \(\mathrm{slack}(H-v)=53-D\ge 35\) for every deg-3 \(v\).

## General negative-credit cuts — `ESTABLISHED`

For a deletion of \(d\) vertices, \(r\) retainers, \(e\) edges meeting the deleted set, with \(G=53e-212d+88r<0\) and residual \(K\) satisfying \(D(K)\le 0\):
\[
D(H)\le -G.
\]
If additionally the residual is forced into an edge-critical / isolate-free / no-nontrivial-\(\Delta\le 2\) shape (generalizing DRC1+Ass5 from \(d=1\) to multi-vertex cuts), the spare change \(-G-D\) relative to a full reclaim sits in
\[
[0,-G-D]
\]
when comparing multi-vertex ledgers — **equality cases need case-by-case matching** (INCOMPLETE as a general meta-theorem).

## Residual after drop-by-2 (config 1) — partial

Delete \(D=\{u,w\}\) two nonadj deg-3 + retainer connector \(x\), \(e=6\), \(r=1\), \(G=-18\). Residual \(K=H-D-\{x\}\):

| Property | Forced? | Status |
|---|---|---|
| \(D(K)\le 0\) | Yes (min CE) | **ESTABLISHED** |
| \(\tau(H)=\tau(K)+2\) | Yes if \(D>0\) and ledger tight enough; from Ass2-style: drop exactly \(d\) when \(D>-G\) fails… actually from \(D\le -G=18\) and positivity, drop-exact is the typical case when \(D>0\) | **partial** |
| Edge-critical \(K\) | Analog of DRC1 for 2-deletion: jointly removable edges in \(K\) would yield fewer-edge CE | **ESTABLISHED** in outline (same ED+minimality ledger as DRC1); write as **DRC2 candidate** |
| Isolate-free \(K\) | Need \(88>\mathrm{slack}(K)\). Slack of \(K\) is at most \(-G-D\le 18-1=17\) if \(D\ge 1\) and \(D(K)=0\)? Careful: slack\((K)= -D(K)\ge 0\). From the lift, \(\mathrm{slack}(K)=-D(K)\ge D(H)+G\) when \(\tau\) drops by exactly 2: \(\mathrm{slack}(K)=D+G\) wait signs… Audit: if \(\tau=\tau(K)+2\) and \(D(K)\le 0\), then \(D(H)\le -G\). If \(D(K)=0\) and \(\tau\) exact, \(D(H)=-G=18\). Isolates in \(K\) cost 88 > any small slack — **forbids isolates when slack\((K)<88\)**, always true if \(D(K)=0\) and we only know nonnegativity. More precisely: an isolate in \(K\) with \(D(K)\le 0\) produces a smaller CE after isolate deletion + restore, same as XVIII — **ESTABLISHED** no isolates in \(K\) whenever \(K\) is a min-CE residual with \(D(K)\le 0\) and the isolate-deletion ledger applies (coefficient \(a>0\)). |
| No nontrivial \(\Delta\le 2\) multi-edge comp | XVIII Ass5: such comps have slack \(>52\). If \(\mathrm{slack}(K)\le 18\) (when \(D\ge 0\) and \(G=-18\) forces tight band), then **forbidden** | **ESTABLISHED** when \(\mathrm{slack}(K)\le 52\) |

## Further contradictions — `INCOMPLETE`

At \(D\le 18\) with a config-(1) pair present, \(K\) is tightly constrained (edge-critical, isolate-free, only single-edge \(\Delta\le 2\) comps + possibly denser deg-3 remnants). Closing a contradiction in all such residuals is open — this is a primary remaining obstruction for Ass9 D.

## Verdicts

| Claim | Status |
|---|---|
| \(1\le D\le 53\) (XVIII) | **ESTABLISHED** |
| Config (1) ⇒ \(D\le 18\) | **ESTABLISHED** |
| \(D\le -G\) for negative-credit cuts | **ESTABLISHED** |
| Residual after config (1) inherits criticality / no big \(\Delta\le 2\) slack | **Partial ESTABLISHED** |
| Full contradiction at \(D\le 18\) | **INCOMPLETE** |
