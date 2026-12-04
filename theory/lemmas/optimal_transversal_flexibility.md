# Multi-vertex optimal-transversal flexibility

**Phase:** XVIII; **Ass1 demotion XIX**  
**Status:** budget lemma `ESTABLISHED`; forced-containment corollaries `ESTABLISHED`; **no-3-deg3-edge prohibition `INCOMPLETE`** (Phase XIX adversarial audit); CE-obstruction search `INCOMPLETE`  
**Audit (XVIII):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-ass4-ot-flex-audit.md`  
**Adversarial audit (XIX):** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase19-ass1-3deg3-adversarial-audit.md`

## Layman

If you delete several points at once from a near-counterexample, the budget you free up is \(88\) per point plus \(53\) per bolt you kill. When that refund is large enough to pay for almost a full drop of the hitting-set size, some cheapest hitting set is forced to contain the whole deleted pile.

## Budget lemma — `ESTABLISHED`

Let \(H\) be a minimal weighted CE, \(D=D(H)\in[1,53]\). For \(X\subset V\), \(|X|=t\ge 1\), write \(e(X)\) for the number of edges meeting \(X\), and \(H-X\) for the residual (delete \(X\) and all edges meeting \(X\)). Then \(\tau(H)\le t+\tau(H-X)\), so the drop \(\delta:=\tau(H)-\tau(H-X)\) satisfies \(1\le\delta\le t\) (lower bound: else \(D(H)\le 0\) by minimality-style ledger comparison — more precisely \(\delta\ge 1\) when \(X\) meets a critical structure; unconditionally \(\delta\le t\)).

Ledger under minimality of \(H\) (so \(D(H-X)\le 0\)):
\[
300\tau(H)\le 300\delta+300\tau(H-X)\le 300\delta+88(n-t)+53(m-e(X)).
\]
Rearrange with \(D=300\tau-88n-53m>0\):
\[
D+88t+53e(X)\le 300\delta\le 300t.
\]
In particular
\[
\boxed{300\bigl(\tau-\tau(H-X)\bigr)\ge D+88t+53e(X).}
\]

### Full-drop threshold

If \(88t+53e(X)\ge 300(t-1)\), then \(300\delta\ge D+88t+53e(X)>88t+53e(X)\ge 300(t-1)\), so \(\delta>t-1\). Since \(\delta\le t\) is an integer, \(\delta=t\): some minimum transversal of \(H\) contains \(X\).

Integer check of the threshold: \(88t+53e\ge 300t-300\Leftrightarrow 53e\ge 212t-300\Leftrightarrow e\ge\lceil(212t-300)/53\rceil\).

## Corollaries — `ESTABLISHED` (arithmetic)

| Config | \(t\) | \(e\ge\) | Budget \(88t+53e\) | \(300(t-1)\) | Full drop? |
|---|---:|---:|---:|---:|---|
| Any deg-\(\ge 2\) pair with \(e(X)\ge 3\) | 2 | 3 | \(\ge 335\) | 300 | **Yes** |
| Three deg-\(3\) verts with \(e\ge 7\) | 3 | 7 | \(\ge 635\) | 600 | **Yes** |
| One AP of three deg-\(3\) verts (three deg-3 on a common edge: \(e=1+2+2+2=7\)) | 3 | 7 | 635 | 600 | **Yes** (containment) |

**AP-of-three-deg-3 — flexibility only.** If \(\{u,v,w\}\) is an edge and \(\deg(u)=\deg(v)=\deg(w)=3\), then \(e(X)=7\) and budget \(635\ge 600\), so some minimum transversal contains all three vertices of that edge. **This is not by itself a contradiction:** a transversal may contain an entire hyperedge. Phase XIX diagnostic \(A\) (n=15, m=7, unique min \(T=\{0,1,2\}\)) **REFUTES** the general claim “min transversal cannot contain a full 3-deg3 edge.” Under min-CE / DRC1 / edge-critical hypotheses, no valid replacement contradiction was found (retainer-\(G\) forbids leaf-rich realizations only). Hence **“no 3-deg3 edge in min weighted CE” is `INCOMPLETE`** — do not rely on it until independently ESTABLISHED. Keep the full-drop containment statement.

**Pair with \(e\ge 3\).** Any two vertices of degree \(\ge 2\) that together meet \(\ge 3\) edges are jointly contained in some min transversal.

## Compatibility pressure — `INCOMPLETE` as universal obstruction

Forced full-drop pairs/triples must be checked against:

- EX/OT exchange lemmas (Phase XV–XVI),
- edge-criticality + DRC1,
- MidInj (\(m\le n-2\)),
- pair-sum / weak Sidon uniqueness,
- Ass6 combined-credit reductions.

Search for an unavoidable forbidden configuration (AP-of-three-deg-3 prohibition demoted to `INCOMPLETE` in XIX; extend to retainer-\(G\), connector, and residual-redundancy variants) is underway; no complete unavoidable set yet.

### Retained-vertex / residual-edge generalization

If \(R\) is retained (every edge meeting \(R\) already meets \(X\)) and \(q\) residual edges are jointly removable in \(H-X\), replace \(e(X)\) by \(e(X)+q\) in the credit (cf. Ass6 \(G=53(e+q)-212|D|+88|R|\)). Threshold audits remain integer-exact; realizability of the extremal patterns is the bottleneck.

## Verdicts

| Claim | Status |
|---|---|
| Budget inequality \(300\delta\ge D+88t+53e\) | **ESTABLISHED** |
| Threshold \(\Rightarrow\) some min \(T\supseteq X\) | **ESTABLISHED** |
| Three deg-3 on one AP ⇒ some min \(T\supseteq X\) | **ESTABLISHED** |
| No 3-regular edge (three deg-3 on one AP) in min CE | **INCOMPLETE** (XIX demotion; waste argument fallacious) |
| General “min \(T\) cannot contain a full edge” | **REFUTED** (XIX diagnostic) |
| Pair \(e\ge 3\Rightarrow\) joint containment | **ESTABLISHED** |
| Unavoidable-pattern closure from OT flex | **INCOMPLETE** |
