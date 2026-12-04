---
cursor:
  subagentId: "bc-8e82d8ea-c631-515d-bb52-c6d734549ccc"
---

# Phase XII Ass8 — Larger dependency SCC reductions

**Auditor:** worker `bc-8e82d8ea-c631-515d-bb52-c6d734549ccc`  
**Task:** OL-62 (Ass8)  
**Date:** 2026-12-02 (America/Chicago)

**Sources (context only; no OPL clone):**
- Ass6/Ass7 three-cycle audit: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-source-threecycle-audit.md`
- Phase XI geometric representation / viz: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-geometric-representation.md`
- Digraph \(D\) / anchors: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase11-anchor-rank-audit.md`
- Cycle orientation caveats: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/general-arithmetic-realizability.md`, `phase3-audit.md`
- Essential slack drop: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/essential-interior-vertex-audit.md`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout used. Exact integer / ceiling / `Fraction` arithmetic only.

**Preserved:** OL-46/47 — full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**.

**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-larger-scc-arith.json`  
**Verifier:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase12_larger_scc.py`  
**Viz:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/phase12-source-c4-structural.html`, `phase12-source-c4-geometric.html`

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `HYPOTHESIS`

---

## 0) Layman’s summary

Ass7 snipped a source 3-knot of midpoints by making its three external hinges mandatory and blowing the leftover slack on residues \(\{1,6,8\}\). Ass8 asks what happens for bigger source knots — directed 4+-cycles and multi-cycle SCCs.

The combinatorial lever changes. On a directed \(k\)-cycle you can isolate up to \(\lfloor k/2\rfloor\) midpoints at once after deleting the rest of the knot, so the leftover Sidon capacity drops by that many — **not** just by \(1\). For \(k=4\) that drop is \(2\). On residues where deleting four vertices only lowers the \(g\)-floor by \(2\), capacity cannot fall that far: source directed 4-cycles are impossible on \(\{1,6,8\}\). On \(\{2,4\}\) the floor drops by \(3\), the ledger balances, and the cut does not kill the knot.

The Ass7 “external hinge is mandatory” trick does **not** automatically extend: after a drop of \(2\) or more, restoring two midpoints no longer overshoots. Closed midpoint blocks (no external arcs) and chorded multi-cycle SCCs behave like the same isolation budget as \(C_4\) when that budget is \(2\). Algebraically, a directed source cycle only forces a \(k\)-sum identity \(\sum X=\sum A\), **not** a weak-Sidon-forbidden 2-sum (that is the private-midpoint orientation, a different gadget). Pictures: structural layouts break midpoint equations; exact barycentric placements keep them; some 1D labelings create accidental pair-sum collisions that are not forced by the equation matrix.

No size \(k\) bans **all** jump residues by this cut. Lonely-point / multi-pair gaps stay open.

---

## 1) Setup (Ass6 facts reused)

Digraph \(D\): midpoint \(\to\) its two endpoints. Midpoints out-degree \(2\); anchors out-degree \(0\). Nontrivial SCCs ⊆ midpoints. Condensation is a DAG; source SCCs exist. For a source midpoint-SCC \(C\): no external midpoint is incident to \(C\); the only edges meeting \(C\) are \(\{e_v:v\in C\}\) (Ass6 Facts 1–6, **`ESTABLISHED`**).

Assume size-minimal CE: \(n\bmod 9\in\{1,2,4,6,8\}\), \(\alpha(H)=a:=g(n)-1\), \(S=9a-5n=S_{\mathrm{CE}}\in\{-5,-1,-2,-3,-4\}\).

---

## 2) Structure of source SCCs of size \(k\ge 2\)

### Lemma S1 — internal out-degree pattern — `ESTABLISHED`

For \(D[C]\) to be strongly connected, every \(v\in C\) has at least one out-neighbor in \(C\). Hence each \(v\) has internal out-degree \(d^{\mathrm{int}}(v)\in\{1,2\}\) and external out-degree \(d^{\mathrm{ext}}(v)=2-d^{\mathrm{int}}(v)\in\{0,1\}\). Writing \(e_{\mathrm{ext}}=\sum d^{\mathrm{ext}}\),
\[
e_{\mathrm{ext}}\in\{0,1,\dots,k\}.
\]

### Lemma S2 — extremals exist — `ESTABLISHED`

- **Max \(e_{\mathrm{ext}}=k\):** directed \(k\)-cycle (one internal out each) with one external partner arc each.  
- **Min \(e_{\mathrm{ext}}=0\):** closed midpoint blocks (both outs internal). Enumerated for \(k=4,5\): strong configs exist at every \(e_{\mathrm{ext}}\) from \(0\) to \(k\) (cert: `structure_enum`).

### Lemma S3 — minimum distinct external vertices (directed cycle) — `ESTABLISHED`

For the pure directed \(k\)-cycle gadget, adjacent edges already share a vertex of \(C\), so linearity forces adjacent partners distinct. The partner-conflict graph is \(C_k\), hence at least \(\chi(C_k)=2\) (even \(k\)) or \(3\) (odd \(k\)) **distinct** external vertices. Nonadjacent edges may share a partner. (Arc count \(e_{\mathrm{ext}}=k\) is unchanged; distinctness can be smaller than \(k\).)

### Multi-cycle SCCs — `ESTABLISHED` (examples)

A \(C_4\) with a chord (one vertex sending both outs inside) is strong with \(e_{\mathrm{ext}}=3\). Closed block: \(e_{\mathrm{ext}}=0\), and path-to-anchor **fails** (Phase XI G.5 / Ass2 AR.6).

---

## 3) Isolation bound after component removal

### Lemma I1 — surviving gadget edges — `ESTABLISHED`

Let \(S\subseteq C\). In \(H-(C\setminus S)\), a gadget edge \(e_v\) (\(v\in S\)) survives iff both endpoints of \(e_v\) lie in \(S\cup(V\setminus C)\). For the directed cycle with one external partner each, that happens iff the cycle-successor of \(v\) also lies in \(S\).

### Lemma I2 — isolation number \(\lfloor k/2\rfloor\) — `ESTABLISHED`

If \(S\) contains no two consecutive vertices of the directed cycle, then no gadget edge survives and every \(v\in S\) is isolated in \(H-(C\setminus S)\). Max such \(|S|=\lfloor k/2\rfloor\). Hence
\[
\alpha(K)\le a-\Big\lfloor\frac{k}{2}\Big\rfloor,\qquad K:=H-C.
\]
Matches Ass7 for \(k=3\) (\(\alpha(K)\le a-1\)). For \(k=4\): \(\alpha(K)\le a-2\).

### Lemma I3 — closed / chorded isolation — `ESTABLISHED` (computed)

Isolation number = max \(S\subseteq C\) such that every \(v\in S\) has an out-neighbor in \(C\setminus S\). Cert: directed \(C_k\) gives \(\lfloor k/2\rfloor\); closed block on \(4\) midpoints gives \(2\); \(C_4\)+chord gives \(2\).

### Lemma I4 — slack at the isolation upper bound — `ESTABLISHED`

If \(\alpha(K)=a-r\) with \(r=\lfloor k/2\rfloor\),
\[
s(K)=9(a-r)-5(n-k)=S-9r+5k.
\]
Checked on all jump \(n\in[k+1,2000]\).

| \(k\) | \(r\) | \(s_{\mathrm{upper}}\) | Ban via \(\alpha\)-gap / \(s<0\) | Essential lever (\(r=1,s\le 3\)) |
|---|---:|---|---|---|
| 3 | 1 | \(S+6\in\{1,5,4,3,2\}\) | none | **\(\{1,6,8\}\)** (Ass7) |
| 4 | 2 | \(S+2\in\{-3,1,0,-1,-2\}\) | **\(\{1,6,8\}\) \(\alpha\)-gap** | n/a |
| 5 | 2 | \(S+7\in\{2,6,5,4,3\}\) | none | n/a |
| 6 | 3 | \(S+3\in\{-2,4,1,0,-1\}\) | **\(\{1,8\}\)** \(\alpha\)-gap | n/a |

On \(k=4\), residues \(\{1,6,8\}\) have \(g(n)-g(n-4)=2\), so \(g(n-4)=a-1>a-2\ge\alpha(K)\) — hard contradiction. Residues \(\{2,4\}\) have \(g\)-drop \(3\), pinning \(\alpha(K)=a-2\) with \(s\in\{1,0\}\) — **no** contradiction.

---

## 4) Essential partners do **not** generalize — `REFUTED` as automatic extension

### Proposition E — Ass7 essentiality needs \(r=1\) — `ESTABLISHED`

Omitting one external partner \(A_v\) permits restoring at least the two midpoints \(\{v,\mathrm{succ}(v)\}\) into a max IS of \(K\) (same local edge check as Ass7). That yields size \(\alpha(K)+2\). Overshooting \(a\) requires \(\alpha(K)\ge a-1\), i.e. isolation drop \(r\le 1\). For \(k\ge 4\), \(r\ge 2\), so \(\alpha(K)+2\le a\) — **no essentiality contradiction**.

Thus the Ass7 “three partners essential + slack \(\le 3\)” ban is special to size \(3\). Larger cycles that are banned use the isolation/\(g\)-drop gap instead.

---

## 5) Directed \(k\)-cycle bans

### Theorem (source directed 4-cycle) — `ESTABLISHED`

In a size-minimal CE, a source SCC that is a directed 4-cycle (one external partner arc each) is impossible when \(n\bmod 9\in\{1,6,8\}\).

*Proof.* Lemmas I2–I4: \(\alpha(K)\le a-2\) but \(g(n-4)=a-1\) on those residues. ∎

### Probe \(n\equiv 2,4\pmod 9\) for \(k=4\) — `INCOMPLETE`

Same cut: \(\alpha(K)=a-2\), \(s(K)=S+2\in\{1,0\}\). No contradiction. Essential-partner strengthening unavailable (Prop. E).

### Theorem (source directed 6-cycle on \(\{1,8\}\)) — `ESTABLISHED`

Isolation drop \(3\); on \(\{1,8\}\) the \(g\)-drop vs upper bound yields \(\alpha\)-gap. Residues \(\{2,4,6\}\) remain open for this cut.

### Source directed 5-cycle — `INCOMPLETE` (no ban from this cut)

\(s_{\mathrm{upper}}=S+7\ge 2\) on all jump residues; no \(\alpha\)-gap in the certified range.

### Closed block / chorded \(C_4\) (iso \(=2\)) — `ESTABLISHED` (same residue ban)

Same isolation drop \(2\) on \(4\) midpoints ⇒ same \(\{1,6,8\}\) ban by \(\alpha\)-gap; probe \(\{2,4\}\). Closed blocks additionally lack path-to-anchor / unique barycentric weights.

---

## 6) Forced vector sums vs projection-accidental equalities

### Theorem V1 — directed source cycle forces a \(k\)-sum, not a 2-sum — `ESTABLISHED`

Equations \(2X_i=X_{i+1}+A_i\) sum to \(\sum_i X_i=\sum_i A_i\). Row-span check over \(\mathbb Q\): **no** nontrivial distinct-pair 2-sum form \(\sigma_{p,q;r,s}\) lies in \(W=M\) for \(k\in\{3,4,5,6\}\) (cert: `forced_2sums_W_count=0`). Contrast: private-midpoint loose \(C_3\) **does** force \(b+d=c+f\) (Phase III / XI G.3).

So the Ass7/Ass8 source-cycle gadget is **not** the arithmetic-forbidden private orientation; weak Sidon alone does not ban it.

### Theorem V2 — midpoint equations in exact affine / barycentric mode — `ESTABLISHED`

Under path-to-anchor (true for the directed cycle with external partners as anchors): unique nonnegative barycentric weights; simplex embedding preserves \(P_\mu=\tfrac12(P_b+P_c)\) exactly (`Fraction`). Cert: `midpoint_geom_ok=true` for \(k=3..6\).

### Structural vs barycentric layout — `ESTABLISHED` (methodology)

| Mode | Midpoint equations | Role |
|---|---|---|
| **Structural** (layered digraph drawing) | **Fail** (all 4 edges on source \(C_4\) viz) | Topology only |
| **Geometric / barycentric** (exact affine weights) | **Hold** | Correct carrier of linear identities |
| **1D linear projection** of barycentric | Midpoints hold; Sidon lives here | Phase XI G.4 |
| Euclidean lengths in the plot | **Not** Sidon-relevant | do not use |

Viz (hypothesis only):  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/phase12-source-c4-structural.html`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/phase12-source-c4-geometric.html`

### Projection-accidental equalities — `ESTABLISHED` (examples)

Equalities true for a particular 1D anchor labeling but **not** for all solutions of \(Mx=0\) (equivalently not in \(W\)):

- Anchors \((A_0,A_1,A_2,A_3)=(0,1,2,4)\): injective extension with several accidental 2-sums (e.g. patterns counted in cert; sample includes pairs involving both midpoints and partners).  
- Anchors \((0,1,3,7)\): injective, **zero** accidental 2-sums among 4-subsets.  
- Generic binary-weight projection of the simplex embedding: \(0\) accidental for \(k\le 5\); \(k=6\) showed \(1\) in the cert run.

**Rule:** only \(W\)-membership (or identity of barycentric weight vectors) counts as forced; a collision seen in one plot or one labeling is accidental unless it lifts.

---

## 7) Component removal vs universal bound

### Verdict U — no universal jump-residue ban from this family — `ESTABLISHED`

Across \(k=3..12\), the combined ban set (isolation \(\alpha\)-gap / negative \(s_{\mathrm{upper}}\), plus Ass7 essential lever for \(k=3\)) **never** covers all of \(\{1,2,4,6,8\}\). Residues \(\{2,4\}\) survive every directed-cycle isolation cut in this range; \(k=5\) bans nothing; \(k=6\) bans only \(\{1,8\}\).

Larger source SCCs therefore **do not** yield a universal constant improvement over Ass7’s residue-restricted ban. Component removal remains a **residue-sensitive** CE filter, not a replacement for a global \(5/9\) argument.

Improving the universal HY / redundant-constraint floor (Ass2/Ass4) is a separate track and is not advanced by these SCC cuts alone.

---

## 8) Scoreboard

| # | Claim | Status |
|---|---|---|
| S.1–S.3 | Source SCC out-degree pattern; \(e_{\mathrm{ext}}\in[0,k]\); min \(0\) / max \(k\); partner \(\chi(C_k)\) | **`ESTABLISHED`** |
| I.1–I.4 | Isolation \(\lfloor k/2\rfloor\); slack \(S-9r+5k\) | **`ESTABLISHED`** |
| E | Essential partners auto-extend to \(k\ge 4\) | **`REFUTED`** |
| T4 | Ban source directed \(C_4\) on \(\{1,6,8\}\) | **`ESTABLISHED`** |
| T4p | Same ban on \(\{2,4\}\) | **`INCOMPLETE`** |
| T5 | Ban source directed \(C_5\) via this cut | **`INCOMPLETE`** (no contradiction) |
| T6 | Ban source directed \(C_6\) on \(\{1,8\}\) | **`ESTABLISHED`** |
| C/Ch | Closed block / chord iso \(2\) ⇒ same \(\{1,6,8\}\) ban | **`ESTABLISHED`** |
| V1 | Directed cycle: \(k\)-sum forced; no 2-sum in \(W\) | **`ESTABLISHED`** |
| V2 | Exact barycentric midpoints hold; structural midpoints fail | **`ESTABLISHED`** |
| V3 | Projection-accidental 2-sums exist / are not forced | **`ESTABLISHED`** |
| U | Universal all-residue ban via larger SCCs | **`REFUTED`** / none found |
| OL-46/47 | full \(\delta\ge 2\) / multi-pair B | **`INCOMPLETE`** preserved |

---

## 9) What this does *not* do

1. Does not forbid source \(C_4\) (or closed iso-\(2\) blocks) at \(n\equiv 2,4\pmod 9\).  
2. Does not arithmetically forbid directed source cycles in weak Sidon sets.  
3. Does not restore Ass7 essential-partner logic for \(k\ge 4\).  
4. Does not improve a universal (residue-blind) constant beyond existing HY/redundancy work.  
5. Does not finish OL-46/47 / strict \(5/9\).  
6. Does not treat visual patterns as proofs.

---

## 10) OL-46/47 preservation checklist

| Item | Status |
|---|---|
| Full \(\delta\ge 2\) / deg-1 ban at residue 2 | **`INCOMPLETE`** (untouched) |
| Multi-pair Conjecture B, \(t\ge 2\) | **`INCOMPLETE`** (untouched) |
| Strict \(9\alpha>5n\) | **`INCOMPLETE`** (untouched) |
| Ass7 / Ass8 residue bans | new CE filters only; do not close OL-46/47 |

---

## 11) File outputs

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase12-larger-scc-reductions.md` | this audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase12-larger-scc-arith.json` | arithmetic / geometry cert |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase12_larger_scc.py` | verifier |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/phase12-source-c4-structural.html` | structural viz |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/media/phase12-source-c4-geometric.html` | barycentric viz |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase12-session-report.md` | user-facing append |
