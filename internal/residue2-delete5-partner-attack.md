---
cursor:
  subagentId: "bc-be144556-8a9c-51ec-9fac-65c8828ad346"
---

# Residue-2 delete-5 / partner / Ass4-bridge attack (Phase IX Ass4)

**Worker**: `bc-be144556-8a9c-51ec-9fac-65c8828ad346`  
**Task**: OL-39 — delete-5/restore-3 + deg-2 partner attack; then forced Ass4-bridge existence among disjoint leaf neighborhoods.  
**Workspace**: store-only; no OPL / research checkout.  
**Independence**: Open Problems Lab not used.

**Do not reopen**: abstract Ass3 \((R,D)\) hit-condition theorem; Ass4 conditional kill when hit-condition holds; T5/T6/pack-T5/double-partner verdicts.

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

**Cross-links**:
- Prior geometry: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`
- Ass3–4 audit: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md`
- Multi-leaf coordination (other worker): `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-multileaf-notes.md`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | \(g(n-5)+3=g(n)\) for \(n\equiv 2\pmod 9\) (delete-5/restore-3 arithmetic) | **`ESTABLISHED`** |
| 2 | Ass4: hit-condition on \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) kills all CE residues incl. 2 | **`ESTABLISHED`** (Ass3–4; not reopened) |
| 3 | Deg-2 cross-leaf bridge \(w\) ⇒ hit-condition | **`ESTABLISHED`** (Ass3–4; not reopened) |
| 4 | Deg-2 partner of a *single* leaf ⇒ essential blocking pair in the core; \(\alpha(\mathrm{core}-\{a,b\})=\alpha-1=g(n-5)\) | **`ESTABLISHED`** |
| 5 | That essential-pair drop / slack attack kills residue-2 deg-1 | **`REFUTED`** |
| 6 | Delete \(\{x,y,z,a,b\}\) restore \(\{x,y\}\) under \(\deg(y)=2\) kills residue 2 | **`REFUTED`** (gap \(1\); move schema overlaps Ass3 — restore justification left as audited Ass3 instance) |
| 7 | Simultaneous restore \(\{x,y,z\}\) after deleting the leaf edge | **`REFUTED`** (reconstructs the leaf edge) |
| 8 | Blanket third restore from \(\{a,b,z\}\) / choice-restore always available | **`REFUTED`** (linear probes + witnesses) |
| 9 | **Forced** Ass4-eligible \(w\) in every AP graph with two matching leaves + partner deg \(\ge 2\) | **`REFUTED`** |
| 10 | **Forced** cross-leaf deg-2 bridge among disjoint leaf neighborhoods (AP leaf geometry alone) | **`REFUTED`** |
| 11 | **Forced** Ass4-eligible \(w\) in every residue-2 size-minimal CE with two matching leaves | **`INCOMPLETE`** |
| 12 | Full \(\delta\ge 2\) at residue 2 | **`INCOMPLETE`** |

---

## 0) Inherited setup (not reopened)

\(g(n)=\lceil 5n/9\rceil\). Size-minimal CE: \(\alpha=g(n)-1\); hereditary \(\alpha\ge g\) on proper subsets. Surviving residues \(\{1,2,4,6,8\}\).

At \(n\equiv 2\pmod 9\), surviving deg-1 configs are a **matching** of leaf-edges (T6 + Lemma 5). Pack-T5 and double-partner deletion do **not** kill residue 2.

Ass3–4: if \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) are distinct and every edge meeting \(R\) meets \(D\), then
\[
\alpha(H)\ge g(n-5)+3=g(n)
\]
on **all** CE residues. A deg-2 vertex \(w\) with edges through \(y_1\) and through \(y_2\) supplies the hit-condition.

---

## 1) Delete-5 / restore-3 arithmetic — `ESTABLISHED`

For all \(k\in[1,199]\), \(n=9k+2\):
\[
g(n)-(g(n-5)+3)=0,\qquad g(n)-(g(n-5)+2)=1.
\]
So restore-3 after delete-5 kills; restore-2 after the same deletion does not.

Certificate: `data/certificates/residue2-delete5-restore-gaps.json` and the gap row inside `residue2-ass4-bridge-existence.json`.

---

## 2) Single-leaf deg-2 partner / essential-pair — structure `ESTABLISHED`, kill `REFUTED`

Let \(\deg(x)=1\), edge \(\{x,y,z\}\), and \(\deg(y)=2\) with unique extra edge \(\{y,a,b\}\).

From residue-2 core geometry (prior `ESTABLISHED`): every max IS of the core \(C=H-\{x,y,z\}\) blocks \(y\). With a unique blocking edge, \(\{a,b\}\) lies in **every** max IS of \(C\). Hence \(a,b\) are individually essential in \(C\) (slack \(5\)).

**Squeeze for the pair.** Essentiality ⇒ \(\alpha(C-\{a,b\})\le\alpha(C)-1\). Minimality ⇒ \(\alpha(C-\{a,b\})\ge g(n-5)\). For \(n\equiv 2\pmod 9\),
\[
g(n-3)-g(n-5)=1,
\]
so \(\alpha(C-\{a,b\})=\alpha(C)-1=g(n-5)\) (drop-by-2 impossible). Slack of \(C-\{a,b\}\) is \(6\) (tight for residue \(6\)).

After deleting one of \(\{a,b\}\), core slack becomes \(1\); Phase VI forbids essential vertices at slack \(\le 3\), so essentiality does **not** transfer to the other — same non-transfer pattern as the two leaf partners. **No contradiction.**

**Delete-5 restore-2 under \(\deg(y)=2\).** Deleting \(\{x,y,z,a,b\}\) clears both edges through \(y\) and the leaf edge; restoring \(\{x,y\}\) is the natural Ass3 instance with \(R=\{x,y\}\), \(D=\{z,a,b\}\) (or equivalently clearing). Gap \(1\) ⇒ does **not** kill residue 2. **`REFUTED` as a killing argument.**

**Delete-5 restore-3 temptations from the same deleted set.**
- Restore \(\{x,y,z\}\): **`REFUTED`** — \(\{x,y,z\}\) is an edge.
- Restore \(\{x,y,a\}\) or \(\{x,a,b\}\) blanket: **`REFUTED`** — linear probes show failures (`residue2-deg2-restore-probes.json`).
- Choice-restore of a third from \(\{a,b\}\) for every max leftover IS: **`REFUTED`** as blanket (minimal witness edges \(\{\{0,1,2\},\{1,3,4\},\{2,3,5\},\{3,6,7\},\{4,5,6\}\}\)).

---

## 3) Forced Ass4 bridge among disjoint leaf neighborhoods — main question

### 3.1 Definitions

Two matching leaves \(x_1,x_2\) with edges \(\{x_1,y_1,z_1\}\), \(\{x_2,y_2,z_2\}\) (six distinct vertices; partners deg \(\ge 2\)).

- **Ass4-eligible \(w\)** (for some partner choice \(D=\{y_1',y_2'\}\) with \(y_i'\in\{y_i,z_i\}\)): \(w\notin\{x_1,x_2\}\cup D\) such that every edge through \(w\) meets \(D\).
- **Cross-leaf deg-2 bridge**: \(\deg(w)=2\) with the two edges hitting the two distinct elements of \(D\) (one each) — the picture in Ass4 §4.3.
- **Partner-neighborhood** of leaf \(i\): vertices on edges meeting \(\{y_i,z_i\}\), excluding the two leaves.

### 3.2 What Ass3–4 already gives (not reopened)

If an Ass4-eligible \(w\) exists, the CE dies — including at residue \(2\). Deg-2 cross-leaf bridges are a sufficient geometric source of eligibility.

### 3.3 Forced by AP matching-leaf geometry alone? — `REFUTED`

Bounded census of \(H(A)\) for \(A\subset\mathbb{Z}\cap[-12,12]\) with two disjoint seed APs plus \(\le 3\) extras (15881 surviving two-matching-leaf instances with partner deg \(\ge 2\)):

| Phenomenon | Count |
|---|---|
| Has some Ass4-eligible \(w\) | 15879 |
| **No** Ass4-eligible \(w\) (any partner choice) | **2** |
| Has cross-leaf deg-2 bridge | 13143 |
| **No** cross-leaf deg-2 bridge | **2738** |

Explicit witnesses (rechecked by verifier):

- **W1** \(A=\{-14,-13,-12,-5,-2,-1,0,1,12\}\): leaves \(-13,-5\); partner pairs \(\{-14,-12\}\), \(\{-2,1\}\); no cross edge between partner pairs; **no Ass4-eligible \(w\)**.
- **W2** \(A=\{-14,-13,-12,-4,-1,0,1,2,14\}\): same pattern.
- **W3** \(A=\{-20,-19,-18,-17,-13,-12,-11,-10\}\): closed partner-neighborhoods **disjoint**, and **no** cross-leaf deg-2 bridge; however a **sibling partner** can still be Ass4-eligible (both of its edges meet the same-leaf deleted partner). This separates “neighborhood bridge” from “Ass4 hit-condition.”

**Verdict.** AP incidence + matching leaves + partner deg \(\ge 2\) does **not** force an Ass4-eligible \(w\), and does **not** force a cross-leaf deg-2 bridge. Private / separated leaf gadgets exist.

Abstract linear 3-graphs make the same point even more easily (independent private blocking edges for each partner).

### 3.4 Sibling-partner hit-condition pattern — sufficient, not forced

If \(\deg(z_1)=2\) with unique extra edge containing \(y_1\) (edge \(\{y_1,z_1,a\}\)), then for \(D=\{y_1,y_2\}\) every edge through \(z_1\) meets \(D\), so \(w=z_1\) is Ass4-eligible — **without** being a cross-leaf bridge into \(y_2\).

This is an Ass4 kill whenever that local pattern occurs for some partner choice. It is **not** forced: partners may take private extras \(\{z_1,a,b\}\) avoiding \(\{y_1,y_2\}\) (as in W1–W2).

### 3.5 Forced in a residue-2 size-minimal CE? — `INCOMPLETE`

Extra CE structure (Ass1: each leaf is a 3-point slack-4 nonblocker glued to a slack-5 blocker; essential partners; hereditary tight cores) was **not** shown to force an Ass4-eligible \(w\) among two matching leaves.

Equally open: whether a residue-2 CE can carry \(t\ge 2\) matching leaves at all. Pack-T5 does not forbid it; Ass4 forbids only the subcase with an eligible \(w\).

No CE-specific forcing proof and no CE-specific impossibility proof for “two leaves, no Ass4 \(w\)” is claimed here.

---

## 4) What this means for the residue-2 deg-1 ban

| Route | Status |
|---|---|
| Ass4 when an eligible \(w\) is present | kills (**ESTABLISHED** conditionally) |
| Force such a \(w\) from leaf/AP geometry | **REFUTED** |
| Force such a \(w\) inside residue-2 CE | **INCOMPLETE** |
| Single-leaf deg-2 essential-pair slack kill | **REFUTED** |
| Single-leaf delete-5/restore-3 without Ass4 template | **REFUTED** / unjustified |
| Full \(\delta\ge 2\) at residue 2 | **INCOMPLETE** |

The remaining pressure points are CE-specific: either force \(t=1\) (no second leaf) and kill the single-leaf blocker join another way (Ass1/Ass2 attachment arithmetic), or force an Ass4-eligible \(w\) from blocker/essential structure beyond bare AP leaf geometry.

---

## 5) Plain-language summary

The delete-5 / put-3-back move is arithmetically perfect at residue 2, and Ass3–4 gives a clean rule for when it is legal: the three restored points must only ever touch triples that already use one of the two deleted partners.

A degree-2 “bridge” between those partners would satisfy the rule — but such a bridge is **not** forced just because you have two separate lonely points in an AP set. Explicit integer examples have two matching leaves, partners of degree at least 2, and still no legal third restore point of Ass4 type. Separately, trying to finish the job with only one lonely point by deleting its deg-2 partner’s blocking pair never overdraws the slack account.

So Ass4 remains a sharp conditional weapon. Turning it into an unconditional residue-2 ban still needs a CE-specific existence theorem for the third point \(w\) (or a different kill for the single-leaf case).

---

## 6) Files

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-delete5-partner-attack.md` | This note |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-ass4-bridge-existence.json` | Bridge non-forcing witnesses + census |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-delete5-restore-gaps.json` | Delete/restore gap table |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-deg2-essential-pair.json` | Core essential-pair slack identities |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-deg2-restore-probes.json` | Linear restore probes |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_residue2_ass4_bridge.py` | Verifier (0 failures) |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md` | User-facing append |
