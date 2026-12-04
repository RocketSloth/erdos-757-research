---
cursor:
  subagentId: "bc-3e29fba0-2683-57b0-9c28-87cda826eed3"
---

# Independent audit: repaired deg-1 T5, essential neighbors, T6

**Auditor**: worker `bc-3e29fba0-2683-57b0-9c28-87cda826eed3`  
**Sources**:
- User / Phase VIII candidate statements (`docs/phase8-session-report.md`)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/deg1-n-not-2-audit.md` (original Lemma 6 / delete-\(\{y,z\}\) argument)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/minimal-counterexample-lemmas-draft.md` (CE setup, Lemmas 1–5)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/essential-interior-vertex-audit.md` (essential ⇒ slack drops by 4)
- Ceiling recomputation and linear 3-uniform enumeration on this VM

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## Headline

| Item | Status |
|---|---|
| **Original** deg-1 proof (delete \(\{y,z\}\), claim \(\alpha\ge\alpha(H')+1\)) | **`REFUTED`** (unchanged; prior audit stands) |
| **Repaired T5** (delete \(\{x,y\}\), restore \(x\)): no deg-1 when \(n\not\equiv 2\pmod 9\) | **`ESTABLISHED`** |
| Same T5 move forbids deg-1 when \(n\equiv 2\pmod 9\) | **`INCOMPLETE`** (only reaches \(g(n)-1\)) |
| **Assignment 2** (both partners essential in \(H-x\); slack kills residues \(\{1,4,6,8\}\)) | **`ESTABLISHED`** (same residue-\(2\) exception) |
| **T6 / Assignment 3** (two leaf edges sharing a hub \(v\) forbidden) | **`ESTABLISHED`** (all CE residues, incl. \(2\)) |

---

## 0) Setup (inherited)

\(g(n)=\lceil 5n/9\rceil\). \(H=H(A)\) is a size-minimal counterexample to \(\textbf{(C}_{5/9}\textbf{)}\): \(\alpha(H)\le g(n)-1\), and every proper nonempty vertex subset induces \(\alpha\ge g(\cdot)\). By Lemma 1, \(n\bmod 9\in\{1,2,4,6,8\}\) and \(g(n)=g(n-1)+1\). Degree is edge-incidence degree in the 3-uniform AP-hypergraph \(H\).

---

## 1) Original deg-1 argument — still `REFUTED`

**Claim (old Lemma 6 move).** Unique edge \(\{x,y,z\}\) with \(\deg(x)=1\); set \(H':=H-\{y,z\}\); conclude \(\alpha(H)\ge\alpha(H')+1\ge g(n-2)+1\).

**Verdict:** **`REFUTED`**, as in `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/deg1-n-not-2-audit.md`.

Reason (unchanged): \(x\) remains in \(H'\) as an isolated vertex, so a maximum independent set of \(H'\) already contains \(x\). The honest bound is only \(\alpha(H)\ge\alpha(H')\ge g(n-2)\), which equals \(g(n)-1\) off residue \(2\) and does not contradict the CE upper bound. Linear counterexamples with \(\alpha(H)=\alpha(H')\) exist.

**This audit does not reopen or soften that refutation.** The repaired move below is a different deletion.

---

## 2) Repaired Theorem T5 — `ESTABLISHED` off residue 2

### 2.1 Statement

Let \(\deg(x)=1\) with unique edge \(\{x,y,z\}\). Set \(H':=H-\{x,y\}\) (delete the leaf and **one** partner). Then
\[
\alpha(H)\;\ge\;\alpha(H')+1\;\ge\; g(n-2)+1.
\]
If \(n\not\equiv 2\pmod 9\), then \(g(n-2)+1=g(n)\), contradicting that \(H\) is a CE. Hence a size-minimal CE has \(\delta(H)\ge 2\) whenever \(n\not\equiv 2\pmod 9\).

### 2.2 Independence step — `ESTABLISHED`

Let \(S\) be a maximum independent set of \(H'\). Claim: \(S\cup\{x\}\) is independent in \(H\).

- Any edge of \(H\) contained in \(S\) would already be an edge of \(H'\), contradicting independence of \(S\).
- The only edge incident to \(x\) is \(\{x,y,z\}\). This edge meets \(S\cup\{x\}\) in at most \(\{x,z\}\) because \(y\notin S\cup\{x\}\). So it is incomplete.

Thus \(\alpha(H)\ge|S|+1=\alpha(H')+1\).

**Why this repairs the bug.** Here \(x\notin V(H')\), so adjoining \(x\) is not double-counting an isolated vertex already present in \(H'\). The old deletion kept \(x\) inside \(H'\).

Symmetric: deleting \(\{x,z\}\) instead of \(\{x,y\}\) works verbatim.

### 2.3 Minimality — `ESTABLISHED`

\(H'=H(A\setminus\{x,y\})\) (AP-hypergraphs: induced = subset hypergraph). Size-minimality ⇒ \(\alpha(H')\ge g(n-2)\). Combine with §2.2:
\[
\alpha(H)\;\ge\; g(n-2)+1.
\]

### 2.4 Ceiling arithmetic — `ESTABLISHED`

Recomputed: \(g(n)-g(n-2)=1\) for all \(n\not\equiv 2\pmod 9\), and \(=2\) when \(n\equiv 2\pmod 9\). Matches the prior audits.

Therefore:
- \(n\not\equiv 2\): \(\alpha(H)\ge g(n)\), contradiction. **`ESTABLISHED`**
- \(n\equiv 2\): \(\alpha(H)\ge g(n)-1\), compatible with CE. **`INCOMPLETE`** for forbidding deg-1 on residue \(2\)

### 2.5 Computational spot-check

On all linear 3-uniform hypergraphs with \(4\le n\le 7\) and a deg-1 vertex (14697 leaf instances), the repaired inequality \(\alpha(H)\ge\alpha(H-\{x,y\})+1\) held with **0 failures**. The old inequality \(\alpha(H)\ge\alpha(H-\{y,z\})+1\) failed in 6660 instances on the same range.

### 2.6 Scope notes (non-fatal)

- Uses only size-minimal CE + 3-uniform incidence; linearity / \(F_7\) / AP-geometry not required for T5.
- Does **not** close residue \(2\); that remains open for deg-1 (see also T6, which bans a special intersecting-leaf pattern even at residue \(2\)).

---

## 3) Assignment 2 — essential neighbors in \(H-x\) — `ESTABLISHED`

### 3.1 Claims

If a size-minimal CE has a deg-1 vertex \(x\) with unique edge \(\{x,y,z\}\), then:
1. \(\alpha(H-x)=\alpha(H)=g(n)-1=g(n-1)\);
2. both \(y\) and \(z\) are **essential** in \(H-x\) (lie in every maximum independent set of \(H-x\));
3. the tight slack \(s=9\alpha(H-x)-5(n-1)\) equals \(0,4,3,2,1\) for \(n\equiv 1,2,4,6,8\pmod 9\) respectively;
4. essential vertices are impossible at slack \(\in\{0,1,2,3\}\), so deg-1 is forbidden for \(n\in\{1,4,6,8\}\pmod 9\); residue \(2\) (slack \(4\)) is exceptional for this argument.

### 3.2 \(\alpha(H-x)=\alpha(H)\) — `ESTABLISHED`

Independent sets of \(H-x\) remain independent in \(H\), so \(\alpha(H-x)\le\alpha(H)\). Minimality ⇒ \(\alpha(H-x)\ge g(n-1)\). Lemma 1 + CE ⇒ \(\alpha(H)\le g(n)-1=g(n-1)\). Squeeze:
\[
\alpha(H-x)=\alpha(H)=g(n-1).
\]

### 3.3 Both partners essential — `ESTABLISHED`

Suppose a maximum independent set \(S\) of \(H-x\) omits \(y\). Then \(S\cup\{x\}\) is independent in \(H\): the unique \(x\)-edge \(\{x,y,z\}\) needs \(y\). Size would be \(\alpha(H)+1\), contradiction. Same for \(z\). Hence every max IS of \(H-x\) contains both \(y\) and \(z\).

Linear enumeration with \(\alpha(H-x)=\alpha(H)\): 6087 leaf instances on \(n\le 7\), **0** essentiality failures.

### 3.4 Slack table — `ESTABLISHED`

With \(\alpha(H-x)=g(n-1)\),
\[
s=9g(n-1)-5(n-1)=s_{\mathrm{tight}}(n-1).
\]
Tight-slack table (reconfirmed):

| \((n-1)\bmod 9\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| \(s_{\mathrm{tight}}\) | 0 | 4 | 8 | 3 | 7 | 2 | 6 | 1 | 5 |

For CE residues \(n\equiv 1,2,4,6,8\): \(n-1\equiv 0,1,3,5,7\) ⇒ \(s\in\{0,4,3,2,1\}\) as claimed.

### 3.5 Slack kills essential vertices for \(s\le 3\) — `ESTABLISHED`

Same arithmetic as the Phase VI essential-interior audit (applies to any hereditary \(\alpha\ge g\) host, not only piece interiors): if \(y\) is essential in \(H-x\), then
\[
\alpha(H-\{x,y\})=\alpha(H-x)-1,\qquad s'=s-4.
\]
Minimality ⇒ \(s'\ge 0\). For \(s\in\{0,1,2,3\}\) one gets \(s'<0\), contradiction.

Thus deg-1 is impossible for \(n\equiv 1,4,6,8\pmod 9\). For \(n\equiv 2\) one has \(s=4\), \(s'=0\): no contradiction.

| Subclaim | Status |
|---|---|
| Assignment 2 recovers the same ban as T5 off residue \(2\) | `ESTABLISHED` |
| Assignment 2 forbids deg-1 at residue \(2\) | `INCOMPLETE` |
| Double-essentiality automatically kills residue \(2\) (transfer of essentiality after deleting one partner) | `INCOMPLETE` / not forced (essentiality need not pass to \(H-\{x,y\}\)) |

Assignment 2 is an **independent second proof** of the T5 conclusion, not a replacement deletion. It relies on the essential-vertex slack drop (`ESTABLISHED` in the Phase VI audit) plus the CE squeeze on \(H-x\).

---

## 4) Theorem T6 / Assignment 3 — intersecting leaf edges — `ESTABLISHED`

### 4.1 Statement

Let \(x\neq w\) be deg-1 vertices with distinct edges \(\{x,v,y\}\) and \(\{w,v,z\}\) sharing the hub \(v\). Then this configuration cannot occur in a size-minimal CE (any residue).

*(Phase VIII packaging sometimes says “disjoint leaf edges”; the geometry is two leaf edges intersecting at \(v\).)*

### 4.2 Proof check — `ESTABLISHED`

Set \(H'':=H-\{x,w,v\}\). Minimality ⇒ \(\alpha(H'')\ge g(n-3)\).

Let \(S\) be a maximum independent set of \(H''\). Then \(S\cup\{x,w\}\) is independent in \(H\):
- the unique \(x\)-edge needs \(v\notin S\cup\{x,w\}\);
- the unique \(w\)-edge needs \(v\);
- no other edge contains \(x\) or \(w\);
- in particular there is no edge \(\{x,w,u\}\) unless it equals \(\{x,v,y\}\), which would force \(w\in\{v,y\}\). If \(w=y\), the two edges share two vertices; the restore set still misses \(v\), so both edges stay incomplete. (In the linear Ma–Tang class that coincidence is already forbidden.)

Hence \(\alpha(H)\ge\alpha(H'')+2\ge g(n-3)+2\).

Always \(g(n)\le g(n-3)+2\), so \(\alpha(H)\ge g(n)\), contradiction.

### 4.3 Residue sharpening — `ESTABLISHED`

On surviving CE residues \(\{1,2,4,6,8\}\) one has equality \(g(n)=g(n-3)+2\), so the bound is tight to \(g(n)\). On \(\{0,5,7\}\) the move is even stronger (\(g(n-3)+2=g(n)+1\)), but those residues are already excluded by Lemma 1.

**Includes residue \(2\)** — unlike T5 / Assignment 2.

### 4.4 Relation to Lemma 5

Lemma 5 (two leaves on a **single** pendant edge) is the same-edge special case, already `ESTABLISHED`. T6 is the **two-edge, shared-hub** companion. Both restore two leaves after deleting three vertices.

---

## 5) Scoreboard

| # | Claim | Status |
|---|---|---|
| 0 | Original delete-\(\{y,z\}\) deg-1 proof | **`REFUTED`** (preserved) |
| 1 | Repaired T5 independence \(\alpha(H)\ge\alpha(H-\{x,y\})+1\) | `ESTABLISHED` |
| 2 | T5 + ceiling ⇒ no deg-1 for \(n\not\equiv 2\pmod 9\) | **`ESTABLISHED`** |
| 3 | T5 forbids deg-1 for \(n\equiv 2\pmod 9\) | `INCOMPLETE` |
| 4 | \(g(n)-g(n-2)\in\{1,2\}\) with \(2\) iff residue \(2\) | `ESTABLISHED` |
| 5 | Assignment 2: \(\alpha(H-x)=\alpha(H)\) and both partners essential | `ESTABLISHED` |
| 6 | Assignment 2 slack table \(0,4,3,2,1\) on CE residues | `ESTABLISHED` |
| 7 | Assignment 2 ⇒ no deg-1 off residue \(2\) via essential/slack | **`ESTABLISHED`** |
| 8 | Assignment 2 closes residue \(2\) | `INCOMPLETE` |
| 9 | T6 intersecting leaf edges (shared hub) forbidden in minimal CE | **`ESTABLISHED`** |
| 10 | \(g(n)=g(n-3)+2\) on residues \(\{1,2,4,6,8\}\) | `ESTABLISHED` |

---

## 6) Plain-language summary

The old deg-1 proof deleted both partners of the lonely point and then tried to count an extra free seat that was already being used — that stays **refuted**.

The repair deletes the lonely point **together with one partner**. A best AP-free set in what’s left does not include the lonely point, so you may put it back: with that partner gone, its unique triple cannot finish. That genuine \(+1\), plus the usual ceiling jump of \(1\) when two vertices disappear, kills deg-1 vertices except when \(n\equiv 2\pmod 9\).

A second route reaches the same place: after deleting only the leaf, both partners become mandatory in every maximum AP-free set of what’s left, and the slack budget of that \((n-1)\)-vertex hypergraph is too small to afford a mandatory vertex — except again at residue \(2\), where slack is \(4\).

Separately, two different leaf-edges that share a hub cannot occur at all in a minimal counterexample: delete the two leaves and the hub, put the two leaves back, and you overshoot \(g(n)\) on every surviving residue, including \(2\).
