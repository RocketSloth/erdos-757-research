---
cursor:
  subagentId: "bc-7277b566-eae1-5d17-920e-231f0f333e66"
---

# Residue-2 deg-1 geometry (Phase VIII / Assignment 4)

**Worker**: `bc-7277b566-eae1-5d17-920e-231f0f333e66`  
**Task**: OL-38 — classify surviving deg-1 configs at \(n\equiv 2\pmod 9\) after T5/T6; analyze essential-neighbor geometry at slack 4; probe disjoint leaf packs.  
**Workspace**: no `Erdos-757-Research` checkout on this VM; theory + exact Python certificates live in the Project store.  
**Independence**: Open Problems Lab repo not used.

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 0 | Prior: original deg-1 proof | **`REFUTED`** (unchanged) |
| 1 | Prior: T5 / essential-neighbor ban for \(n\not\equiv 2\) | **`ESTABLISHED`** (unchanged) |
| 2 | Prior: T6 intersecting leaf edges banned on all CE residues | **`ESTABLISHED`** (unchanged) |
| 3 | Surviving residue-2 deg-1 configs are a **matching** of leaf-edges (pairwise vertex-disjoint; one leaf per edge; partners deg \(\ge 2\)) | **`ESTABLISHED`** |
| 4 | Pack-T5: \(t\) disjoint leaves give only \(\alpha\ge g(n)-\lceil t/9\rceil\le g(n)-1\) | **`ESTABLISHED`** (does **not** kill residue 2) |
| 5 | At residue 2: \(\alpha(H-x)=g(n)-1\), slack \(s=4\), both partners essential | **`ESTABLISHED`** (from Assignment 2) |
| 6 | \(\alpha(H-\{x,y,z\})=\alpha(H-x)-1=g(n-3)\) (drop-by-2 impossible) | **`ESTABLISHED`** |
| 7 | After deleting one partner, slack \(0\) and the other partner is **not** essential | **`ESTABLISHED`** |
| 8 | Every maximum independent set of the core \(H-\{x,y,z\}\) **blocks both** partners | **`ESTABLISHED`** |
| 9 | Double-partner deletion forces negative slack / bans deg-1 at residue 2 | **`REFUTED`** (as a killing argument) |
| 10 | Disjoint leaf packs (any \(t\)) ban deg-1 at residue 2 via T5-style restore | **`REFUTED`** (as a killing argument) |
| 11 | Full ban on deg-1 when \(n\equiv 2\pmod 9\) | **`INCOMPLETE`** |
| 12 | Delete-5 / restore-3 (or deg-2-partner essential-pair attack) closes residue 2 | **`CANDIDATE`** / **`INCOMPLETE`** (arithmetic ready; move not justified) |

---

## 0) Setup (inherited, not reopened)

\(g(n)=\lceil 5n/9\rceil\). \(H\) is a size-minimal counterexample: \(\alpha(H)=g(n)-1\), and every proper nonempty induced AP-subhypergraph obeys \(\alpha\ge g(\cdot)\). Surviving sizes: \(n\bmod 9\in\{1,2,4,6,8\}\).

Degree = 3-uniform edge-incidence degree. A **leaf** is a deg-1 vertex; its unique edge is a **leaf-edge**; the other two vertices are its **partners**.

Audited priors (do not reopen):
- Original delete-\(\{y,z\}\) “\(+1\)” proof: **`REFUTED`**.
- Repaired T5 (delete \(\{x,y\}\), restore \(x\)): no deg-1 for \(n\not\equiv 2\); at residue 2 only \(\alpha\ge g(n)-1\).
- Essential-neighbor second proof: same residue-2 gap (slack \(4\)).
- T6: two leaf-edges sharing a vertex are forbidden on **all** CE residues, including \(2\).
- Lemma 5: two leaves on the **same** edge forbidden.

Certificates written this session:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-leaf-pack-gaps.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-double-essential-beta.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-n11-leaf-census.json`
- Verifier: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_residue2_deg1_geometry.py`

---

## 1) Classification of surviving deg-1 configurations — `ESTABLISHED`

### 1.1 Statement

Let \(H\) be a size-minimal CE with \(n\equiv 2\pmod 9\), and let \(L\) be the set of deg-1 vertices (possibly empty). Then the unique leaf-edges of vertices in \(L\) are **pairwise vertex-disjoint**, and each such edge contains **exactly one** leaf. Equivalently: the leaf-edges form a matching, and every partner of a leaf has degree at least \(2\).

### 1.2 Proof

- **One leaf per edge.** If an edge had two deg-1 vertices, it would be a two-leaf pendant edge, forbidden by Lemma 5 (`ESTABLISHED`).
- **No intersecting leaf-edges.** If two distinct leaf-edges shared a vertex, T6 forbids the configuration (`ESTABLISHED`, all residues).
- Therefore distinct leaf-edges are vertex-disjoint, and partners cannot themselves be leaves.

### 1.3 Census note (non-CE, structural sanity)

On all linear 3-uniform hypergraphs with \(n=11\) and \(\le 6\) edges (enumeration capped at \(200000\) graphs), leaf instances split into Lemma-5 / T6 / matching shapes in large numbers; the matching shape is nonempty in the abstract linear category (`data/certificates/residue2-n11-leaf-census.json`). This does **not** produce a counterexample to \(\textbf{(C}_{5/9}\textbf{)}\); it only shows the classified shape is combinatorially possible.

---

## 2) Disjoint leaf packs — pack-T5 does not kill residue 2 — `ESTABLISHED` / killing claim `REFUTED`

### 2.1 Valid move

Let \(x_1,\dots,x_t\) be leaves with pairwise disjoint edges \(\{x_i,y_i,z_i\}\). Set
\[
H':=H-\{x_1,y_1,\dots,x_t,y_t\}
\]
(\(2t\) vertices deleted). If \(S\) is a maximum independent set of \(H'\), then \(S\cup\{x_1,\dots,x_t\}\) is independent in \(H\) (each leaf-edge misses its deleted partner \(y_i\)). Hence
\[
\alpha(H)\;\ge\;\alpha(H')+t\;\ge\; g(n-2t)+t.
\]

### 2.2 Ceiling identity — `ESTABLISHED`

For \(n\equiv 2\pmod 9\) and \(t\ge 1\) with \(n\ge 2t\),
\[
g(n)-\bigl(g(n-2t)+t\bigr)=\Bigl\lceil\frac{t}{9}\Bigr\rceil\ge 1.
\]
Verified exactly for all \(k\in[0,199]\), all admissible \(t\), and by the fractional identity
\[
g(n)=\Bigl\lceil a+\frac{t}{9}\Bigr\rceil+t,\qquad g(n-2t)=\lceil a\rceil,\qquad a=\frac{5(n-2t)}{9},
\]
with \(\lceil a+t/9\rceil-\lceil a\rceil=\lceil t/9\rceil\) on that residue class (0 algebraic failures for \(t\le 99\)).

### 2.3 Consequence

Pack-T5 yields only
\[
\alpha(H)\;\ge\; g(n)-\Bigl\lceil\frac{t}{9}\Bigr\rceil\;\le\; g(n)-1,
\]
compatible with the CE upper bound. **Enlarging a matching of leaves never closes residue 2 by this deletion.** The hoped-for “many disjoint leaves force \(\alpha\ge g(n)\)” argument is **`REFUTED`**.

Full-edge deletion \(H-\bigcup_i\{x_i,y_i,z_i\}\) with restore-\(t\) is even weaker. A restore of \(2t\) after deleting \(3t\) would overshoot arithmetically, but restoring a partner is **not** justified (partners have deg \(\ge 2\)).

---

## 3) Essential-neighbor geometry at slack 4 — `ESTABLISHED`

Let \(\deg(x)=1\) with unique edge \(\{x,y,z\}\), and \(n\equiv 2\pmod 9\).

### 3.1 Inherited from Assignment 2

\[
\alpha(H-x)=\alpha(H)=g(n)-1=g(n-1),\qquad s:=9\alpha(H-x)-5(n-1)=4,
\]
and both \(y,z\) lie in every maximum independent set of \(H-x\). Deleting one essential partner drops slack by \(4\) to \(s'=0\).

### 3.2 Core independence number — `ESTABLISHED`

Write \(G:=H-x\) and \(\beta:=\alpha(H-\{x,y,z\})=\alpha(G-\{y,z\})\).

- **Upper bound.** Both partners essential in \(G\) ⇒ no independent set of size \(\alpha(G)\) omits both ⇒ \(\beta\le\alpha(G)-1\).
- **Lower bound.** Size-minimality ⇒ \(\beta\ge g(n-3)\). For \(n\equiv 2\pmod 9\) one has \(g(n)-g(n-3)=2\) (certified on \(499\) values), and \(\alpha(G)=g(n)-1\), so \(g(n-3)=\alpha(G)-1\). Thus \(\beta\ge\alpha(G)-1\).

**Squeeze:** \(\beta=\alpha(G)-1=g(n-3)\). Equivalently, the drop-by-2 case \(\beta=\alpha(G)-2\) is impossible in a size-minimal CE.

Slack of the core: \(n-3\equiv 8\pmod 9\), so tight slack is \(5\), matching \(9(a-1)-5(n-3)=s+1=5\).

### 3.3 Non-transfer of essentiality — `ESTABLISHED`

In \(G-y=H-\{x,y\}\) one has slack \(0\). An essential vertex is impossible at slack \(\le 3\) (Phase VI / Assignment 2). Hence \(z\) is **not** essential in \(H-\{x,y\}\): some maximum independent set of \(H-\{x,y\}\) omits \(z\). Symmetrically, some maximum independent set of \(H-\{x,z\}\) omits \(y\).

(This is consistent with §3.2: those near-max sets that omit both partners exist in the core.)

### 3.4 Universal blocking — `ESTABLISHED`

Let \(S\) be any maximum independent set of the core \(H-\{x,y,z\}\) (size \(\beta=\alpha(G)-1\)).

- If \(S\cup\{y\}\) were independent in \(G\), it would be a maximum independent set of \(G\) omitting \(z\), contradicting essentiality of \(z\).
- Likewise \(S\cup\{z\}\) cannot be independent in \(G\).

Therefore every maximum core independent set **blocks** \(y\) and **blocks** \(z\): there exist edges \(\{y,a,b\}\) and \(\{z,c,d\}\) of \(H\) (necessarily other than the leaf-edge) with \(\{a,b\}\subseteq S\) and \(\{c,d\}\subseteq S\).

In particular both partners have degree \(\ge 2\) in \(H\) (already forced by Lemma 5) and retain at least one edge in \(G\).

### 3.5 Double-partner deletion as a killing move — `REFUTED`

The speculation “delete both essential partners, drop \(\alpha\) by \(2\), slack \(4-8=-4\)” fails because the drop is only \(1\) (§3.2). The resulting core meets \(\alpha=g(n-3)\) with slack \(5\ge 0\). So double-partner deletion does **not** forbid deg-1 at residue 2.

---

## 4) Further deletion probes — arithmetic vs justification

All identities below are for \(n\equiv 2\pmod 9\) (exact counters over many \(k\)).

| Delete \(d\) | Restore \(r\) | \(g(n)-(g(n-d)+r)\) | Kills CE if move valid? |
|---|---|---|---|
| \(2t\) | \(t\) (pack-T5) | \(\lceil t/9\rceil\ge 1\) | No |
| \(3t\) | \(t\) | \(\ge 1\) | No |
| \(4\) | \(2\) | \(1\) | No |
| \(5\) | \(2\) | \(1\) | No |
| \(5\) | \(3\) | \(0\) | **Yes, if justified** |
| \(6\) | \(3\) | \(1\) | No |

### 4.1 The delete-5 / restore-3 temptation — `CANDIDATE` / `INCOMPLETE`

Arithmetically, any justified deletion of \(5\) vertices with a genuine restore of \(3\) independent vertices would force \(\alpha\ge g(n)\) and kill residue-2 deg-1. No such move was established:

- Restoring a deg-\(\ge 2\) partner after deleting a leaf-edge is unjustified (other edges may meet the restore set).
- Two matching leaves give a clean delete-\(4\) / restore-\(2\) (gap \(1\)), short one restore of one fewer deletion.
- Using a blocking edge \(\{y,a,b\}\) to enlarge the deleted set does not, by itself, make \(a,b\) freely restorable.

### 4.2 Degree-2 partner / essential-pair attack — `CANDIDATE`

If some partner (say \(y\)) has \(\deg(y)=2\), with unique extra edge \(\{y,a,b\}\), then every maximum core independent set contains both \(a\) and \(b\), so \(a,b\) are essential in the core at slack \(5\). Slack \(5\) can afford an essential vertex (drop to slack \(1\)), and essentiality need not transfer to the second vertex of the pair — same \(\beta=\alpha-1\) phenomenon as §3. **No contradiction yet.** A sharper AP-geometry lemma on the pair \(\{a,b\}\) (linearity, midpoint roles, or a justified \(5+3\) move using \(\{x,y,a,b,\ldots\}\)) remains open.

### 4.3 AP shared-vertex roles (orientation only)

On integer APs in \([-12,12]\), pairs of 3-term APs sharing exactly one point realize all role pairs \((\mathrm{mid}/\mathrm{end})\times(\mathrm{mid}/\mathrm{end})\). This is orientation background only; no ban deduced. Status: **`INCOMPLETE`** as a reduction ingredient.

---

## 5) What is still open

1. **Full residue-2 deg-1 ban** — still **`INCOMPLETE`**. T5, essential-slack, pack-T5, and double-partner deletion all stop at the near-miss \(\alpha=g(n)-1\) or at a tight core with slack \(5\).
2. A justified move matching the delete-\(5\) / restore-\(3\) arithmetic (or better).
3. Whether the universal blocking pairs \(\{a,b\},\{c,d\}\) force extra independent-set slack in AP-hypergraphs (linearity / \(F_7\)-free / ordered midpoints).
4. Whether a residue-2 CE can carry \(t\ge 2\) matching leaves at all (pack-T5 does not forbid it; other structure might).

---

## 6) Plain-language summary

After banning shared-hub leaf pairs, any leftover deg-1 vertices at the awkward size class \(n\equiv 2\pmod 9\) must sit on completely separate triples, each with exactly one lonely point.

Deleting those lonely points together with one partner each — even many at once — always falls at least one short of the \(5/9\) ceiling in that size class. So “just take a bigger matching of leaves” does not finish the job.

Looking inside the graph after deleting one lonely point: both of its partners are mandatory in every largest AP-free set, with a tiny tolerance budget of \(4\). That budget is exactly large enough to pay for one mandatory vertex. Deleting both partners does **not** overdraw the account: the remainder meets the ceiling exactly. Every largest AP-free set in that remainder must “block” both partners by already containing both endpoints of some other triple through each partner. That blocking picture is the natural next attack surface, but it has not yet produced a contradiction.

---

## 7) Files

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md` | This audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-session-report.md` | User-facing Residue-2 section (appended) |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-leaf-pack-gaps.json` | Pack-gap + slack identity certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-double-essential-beta.json` | Beta / deletion-probe certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-n11-leaf-census.json` | \(n=11\) linear leaf-shape census |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_residue2_deg1_geometry.py` | Re-runnable exact verifier |
