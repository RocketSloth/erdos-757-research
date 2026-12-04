# Phase IX session report (live)

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Scope:** Phase IX kickoff — OL-32 (3-point nonblocker join incompatibility) + OL-33 (two-vertex deletion resilience / delete–restore moves).  

This document is the single place where we record Phase IX progress and next steps. It intentionally **does not** restate the full Phase III–VIII history except where needed; those statuses remain as previously audited/refuted.

---

## 0) What changed in Phase IX (today)

- **Ass1 equivalence audit**, **Ass2 arithmetic attachment audit**, and **Ass3–4 deletion-restoration / multi-leaf audits** landed in this report (below) and under `internal/phase9-*.md`.
- Workspace packaging update: the Ass2 audit is now promoted in `/agent/Erdos-757-Research/theory/lemmas/arithmetic_attachment_roles.md`, with audit copy at `/agent/Erdos-757-Research/verification/audits/phase9-arithmetic-attachment-audit.md` and bookkeeping updates in the workspace `PROOF_DEPENDENCIES.md` / `RESEARCH_STATUS.md` / `RESEARCH_LOG.md`.
- Store audits (independent of OPL / workspace checkout):
  - `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md`
  - `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md`
  - `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md`
  - `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-multileaf-notes.md`
- Older workspace scaffolding paths under `/agent/Erdos-757-Research/...` may exist on other VMs; this store-only run did not depend on them.

---

## 1) Current “known good” background (do not reopen)

- **Two-separator slack theorems T1–T4** (edge-supported 2-separator ⇒ 00-maximizing; unique blocker; residue-1 ban; exactly two pieces) are **ESTABLISHED (AUDITED)** in the workspace.
- **Boundary-cover / deletion inequalities** (Phase VII) are **ESTABLISHED (AUDITED)**.
- **Original** deg-1 ceiling reduction (“delete both partners, claim +1”) is **REFUTED** and remains on record.
- **Repaired Phase VIII results** are integrated in the workspace (T5 established off residue 2; essential-neighbor second proof off residue 2; T6 intersecting leaf-edges banned on all CE residues incl. 2; residue-2 deg-1 remains open in full generality).

Residue-2 geometry update (store):  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`

Phase IX explicitly **does not reopen T5/T6**; we use them only as context constraints.

---

## 2) OL-32: 3-point nonblocker join incompatibility (current plan)

### 2.1 The object

The “3-point nonblocker” piece is an AP triple \(P=\{u,m,v\}\) with \(u<m<v\) and \(u+v=2m\), used as an edge-supported 2-separator piece with boundary \(S=\{u,v\}\) and interior \(\{m\}\).

It has interior profile \((a,b,c,d)=(1,1,1,0)\) and slack \(s=4\). It is compatible with `(4,5)` vacuously because \(|P|=3\).

### 2.2 Why it matters

Under audited T4, a minimal counterexample with an edge-supported 2-separator decomposes into:
- one blocker piece, and
- one deficit nonblocker piece.

If the nonblocker is this 3-point piece, it would be the “most degenerate” leftover-slack witness.

### 2.3 Arithmetic attachment roles (the three canonical points)

For a boundary pair \((u,v)\), the canonical arithmetic points are:

- \(m=(u+v)/2\) (midpoint, when integral),
- \(2u-v\) and \(2v-u\) (reflections).

They are the unique third vertices that complete the 3APs:

- \(u,m,v\),
- \((2u-v),u,v\),
- \(u,v,(2v-u)\).

The Phase IX idea is to show that if the nonblocker piece is exactly \(\{u,m,v\}\), then the blocker piece’s necessary AP structure around \(u\) or \(v\) forces an incompatibility involving these three arithmetic points, yielding one of:

- non-linearity (two edges share two vertices),
- an edge-supportedness failure (a crossing edge meeting both interiors),
- or a `(4,5)` violation on a small 4-subset involving \(\{u,v,m\}\) and one attachment vertex.

**Status update (Ass2):** trichotomy + mutual exclusion + per-role N&S for \((4,5)+\deg(x)=1\) are **ESTABLISHED**; full slack-5 blocker ban via these filters alone is **INCOMPLETE**. See Assignment 2 section below.

---

## 3) OL-33: deletion–restoration (“resilience”) programs

The overall template is:

- delete \(d\) vertices → by minimality, get \(\alpha\ge g(n-d)\);
- prove a restoration lemma guaranteeing \(\alpha(H)\ge \alpha(H')+r\);
- if \(g(n-d)+r\ge g(n)\), contradict counterexample status.

Phase IX goal: find a **correct** restoration lemma beyond the already established isolated-vertex / intersecting-leaves patterns, ideally one that uses:

- minimum degree conditions, or
- the boundary conflict cover inequality / slack bookkeeping, or
- realizability constraints of AP-hypergraphs.

**Status update (Ass3–4):** abstract deletion-restoration + global slack \(S\) is **ESTABLISHED**; Ass4 multi-leaf delete-5/restore-3 is **ESTABLISHED** conditionally (hit-condition / deg-2 bridge), with forced existence still **INCOMPLETE**. See Assignment 3–4 sections below.

---

## 4) Minimal targeted computation (allowed) vs large searches (avoid)

We are avoiding large random searches. Phase IX computation should be narrowly scoped to:

- small “attachment role” sanity checks (enumerate small integer configurations producing the three roles),
- checking candidate inequalities on tiny induced subinstances as counterexample-finders for overstrong claims,
- producing small certificates (hashable JSON outputs) when needed.

---

## 5) Next concrete steps

1) Assignment 2: three arithmetic attachments on the Ass1-equivalent slack-5 blocker join.
2) Force an Ass4-eligible \(w\) (or another budget-\(\ge 0\) restore) inside every residue-2 deg-1 CE — the remaining gap after Ass3–4.
3) Assignment 5: targeted slack-5 blocker search / attachment trials (realizability).

# Phase IX — Unifying Leaf Structures and Arithmetic Compatibility

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Project:** OP-Labs / Erdős #757 independent research

This file collects all Phase IX user-facing responses. Audits may still be running; statuses distinguish **claimed**, **under audit**, and **established**.

---

## Layman’s summary (start here)

Phase VIII fixed the degree-one bug for most sizes. The leftover awkward sizes are those with \(n \equiv 2 \pmod 9\): think of a 11-point set (\(k=1\)), where the \(5/9\) ceiling wants 6 free points but a counterexample would only have 5.

At those sizes, a lonely point \(x\) (in exactly one triple \(\{x,y,z\}\)) looks a lot like gluing a tiny “three-point nonblocker” onto a bigger “blocker” piece whose boundary is exactly the two partners \(y,z\). Phase IX starts by checking whether that picture is *exactly* the same problem as the earlier separator “can I attach \(\{0,1,2\}\) to a slack-5 blocker?” question.

If the equivalence holds, then solving three-point join arithmetic *is* solving the residue-2 deg-1 gap — one problem, not two.

---

## Formal kickoff (Assignment 1 — under audit)

### Setup

Let \(H\) be a size-minimal CE with \(n=9k+2\), \(\alpha(H)=5k+1\). Let \(\deg(x)=1\) with unique edge \(\{x,y,z\}\).

**Claimed three-point piece** \(H[\{x,y,z\}]\) (boundary \(\{y,z\}\)):

| Quantity | Claimed value | Status |
|---|---|---|
| Interior size \(m\) | \(1\) | under audit |
| Boundary profile | \((1,1,1,0)\) | under audit |
| Slack | \(4\) | under audit |
| Joint-boundary deficit | \(1\) | under audit |

**Claimed large piece** \(H-x\) with boundary \(\{y,z\}\), interior \(I=V\setminus\{x,y,z\}\):

| Quantity | Claimed value | Status |
|---|---|---|
| \(|I|\) | \(9k-1\) | under audit |
| \(\alpha(H[I])\) | \(5k\) (sandwich via minimality + safe add of \(x\)) | under audit |
| Boundary profile | \((5k,5k-1,5k-1,5k-1)\) | under audit |
| Slack | \(5\) | under audit |

**Equivalence claim (candidate):** every deg-1 vertex in a size-minimal CE produces precisely a slack-5 blocker joined to a three-point slack-4 nonblocker. Converse: such a join preserving \((4,5)\) and edge-supported gluing need not automatically be a *minimal* CE; distinguish counterexample vs minimal CE carefully.

**Audit destination:** `/cursor/stores/self/internal/phase9-equivalence-audit.md` (pending).

---

## Phase IX roadmap (status)

| Assignment | Topic | Status |
|---|---|---|
| 1 | Equivalence deg-1 ↔ slack-5 blocker + 3-pt nonblocker | **audited** (see Ass1 verdict below) |
| 2 | Three arithmetic attachments \((y+z)/2\), \(2y-z\), \(2z-y\) | **audited** (see Ass2) |
| 3 | General deletion-and-restoration theorem + global slack \(S\) | **audited** (see below) |
| 4 | Multi-leaf \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) reduction | **audited** (conditional; see below) |
| 5 | Targeted slack-5 blocker search + attachment trials | **audited** (see Ass5 below) |
| 6 | Outstanding research (self-similar, realizability, separators) | ongoing |

---

## Inherited established facts (do not reopen)

- T5: no deg-1 when \(n\not\equiv 2\pmod 9\) (**ESTABLISHED**)
- T6: intersecting leaf edges forbidden on all CE residues (**ESTABLISHED**)
- Residue-2 leaf edges form a matching (**ESTABLISHED**)
- Pack-T5 / double-partner deletion do **not** kill residue 2 (**REFUTED** as killing args)
- Original deg-1 delete-\(\{y,z\}\) \(+1\) (**REFUTED**)

See [Phase VIII session report](/cursor/stores/self/docs/phase8-session-report.md).

---

*Coordinator note: append audit verdicts and later assignment results below as they land.*

---

## Assignment 1 audit verdict (2026-12-02, America/Chicago)

**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md)  
**Independence:** no Erdos-757-Research checkout; Open Problems Lab not used.

### Layman’s summary

Take the smallest awkward size: \(n=11\) (\(k=1\)). The \(5/9\) ceiling wants \(7\) free points; a counterexample has only \(6\).

A lonely point \(x\) sits in exactly one triple \(\{x,y,z\}\). Split the graph at the two partners \(\{y,z\}\):

- The tiny side is just that triple. You may keep \(x\) with neither partner, or with exactly one; you cannot keep \(x\) with both. Counts: interior profile \((1,1,1,0)\), slack \(4\), shortfall \(1\) when both partners are taken.
- The big side (everything except \(x\)) has \(8\) interior points and independence number exactly \(5\). Both partners are mandatory in every largest free set of that side, forcing the expensive “blocker” profile \((5,4,4,4)\) with slack exactly \(5\).

Glue them along \(\{y,z\}\) and every switch position gives free-set size \(6\) — one under the ceiling. So a residue-2 deg-1 vertex *is* the earlier “attach a three-point nonblocker to a slack-5 blocker” picture.

Run the glue the other way: any such attachment with those profiles and no crossing edges is automatically a counterexample to the ceiling. It is **not** automatically a *smallest* counterexample — smaller bad subsets could already exist. Whether a real \((4,5)\) AP-blocker of that shape exists at all remains open; the equivalence collapses two open questions into one, it does not close them.

### Claimed quantities — audited

**Three-point piece** \(H[\{x,y,z\}]\), boundary \(\{y,z\}\):

| Quantity | Claimed | Status |
|---|---|---|
| Interior size \(m\) | \(1\) | **ESTABLISHED** |
| Boundary profile | \((1,1,1,0)\) | **ESTABLISHED** |
| Slack | \(4\) | **ESTABLISHED** |
| Joint-boundary deficit | \(1\) | **ESTABLISHED** |

**Large piece** \(H-x\), boundary \(\{y,z\}\), interior \(I=V\setminus\{x,y,z\}\):

| Quantity | Claimed | Status |
|---|---|---|
| \(\|I\|\) | \(9k-1\) | **ESTABLISHED** |
| \(\alpha(H[I])\) | \(5k\) (minimality + safe add of \(x\)) | **ESTABLISHED** |
| Boundary profile | \((5k,5k-1,5k-1,5k-1)\) | **ESTABLISHED** |
| Slack | \(5\) | **ESTABLISHED** |

### Equivalence scoreboard

| Claim | Status |
|---|---|
| \(\{y,z\}\) is an edge-supported 2-separator with pieces \(\{x\}\) and \(I\) | **ESTABLISHED** |
| In a size-minimal CE, exactly two pieces (I is a single blocker) | **ESTABLISHED** |
| Forward: every deg-1 in a min CE = slack-5 blocker ⨝ 3-pt slack-4 nonblocker | **ESTABLISHED** |
| Converse: such a join (profiles + edge-supported) has \(\alpha=g(n)-1\) (is a CE) | **ESTABLISHED** |
| Converse: such a join is automatically a *size-minimal* CE | **REFUTED** (as automatic) |
| AP/(4,5) realizability of the slack-5 blocker profile | **INCOMPLETE** |
| Full residue-2 deg-1 ban via this equivalence alone | **INCOMPLETE** |

### Roadmap update

| Assignment | Topic | Status |
|---|---|---|
| 1 | Equivalence deg-1 ↔ slack-5 blocker + 3-pt nonblocker | **audited — forward ESTABLISHED; converse CE yes / minimal CE no** |
| 2 | Three arithmetic attachments \((y+z)/2\), \(2y-z\), \(2z-y\) | **audited — trichotomy/N&S ESTABLISHED; full slack-5 ban INCOMPLETE** |
| 3 | General deletion-and-restoration theorem + global slack \(S\) | **audited — ESTABLISHED** (see below) |
| 4 | Multi-leaf \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) reduction | **audited — conditional ESTABLISHED; forced \(w\) INCOMPLETE** |
| 5 | Targeted slack-5 blocker search + attachment trials | **audited** (see Ass5 below) |
| 6 | Outstanding research (self-similar, realizability, separators) | ongoing |

---

## Assignment 2 — Three arithmetic leaf attachments (audited)

**Date:** 2026-12-02 (America/Chicago)  
**Detail audit:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md)  
**Independence:** no Erdos-757-Research checkout; Open Problems Lab not used. Workspace stub `theory/lemmas/arithmetic_attachment_roles.md` absent on this VM.

### Layman’s summary

Fix the two partners of a lonely point. There are only three places that lonely point can sit and still form an arithmetic triple with them: smack in the middle, or mirrored outside either partner. You cannot occupy two of those three addresses at once without wrecking the local difference condition.

For each address there is a short exact checklist — the partner pair is not already a triple in the blocker, the new point does not accidentally form a second triple, and no pair-sum repeats — that is necessary and sufficient to keep a full \((4,5)\) set with the new point truly degree one. Mirror attachments also forbid using that partner as a midpoint elsewhere in the blocker.

The checklist is sharp (each item fails on its own tiny witness). It does **not** yet prove that a slack-5 Ass1 blocker can never pass it: small abstract \((4,5)\) hosts realize all three roles. Residue-2 deg-1 is now “which role, if any, can a slack-5 blocker satisfy?”, not an unclassified glue.

### Verdict table

| Claim | Status |
|---|---|
| Trichotomy: leaf completions \(=\{(y+z)/2,\ 2y-z,\ 2z-y\}\) | **ESTABLISHED** |
| Affine normalization to \(\{0,1\}\) / \(\{0,2\}\) legitimate | **ESTABLISHED** |
| Mutual exclusion of the three completions in a \((4,5)\) extension | **ESTABLISHED** |
| Role M N&S: Lin + Deg1(M2) + WS (M1 free from weak Sidon) | **ESTABLISHED** |
| Role \(R_y\)/\(R_z\) N&S: Lin-mid + Deg1 + WS (MidInj & opposite reflection ⇒ WS) | **ESTABLISHED** |
| Freshness \(x\notin A\) | **ESTABLISHED** |
| Role \(R_y\) ⇒ blocker edges through \(y\) are endpoint-only | **ESTABLISHED** |
| Full incompatibility of every role with Ass1 slack-5 blockers | **INCOMPLETE** |
| Essentiality / universal blocking forces an N&S violation | **INCOMPLETE** |

### Formal highlights

- **Trichotomy.** \(\{x,y,z\}\) is a 3AP iff \(x\) is the midpoint or either exterior reflection; the three values are distinct for \(y\neq z\).
- **Role M.** \(A^+\) is a \((4,5)\) deg-1 leaf attachment iff reflections of the boundary miss \(A\), no \(p\in A\) has \(2p-x\in A\), and \(\sigma_2(A)\cap(A+x)=\emptyset\).
- **Role \(R_y\).** Same shape with residual Lin = \((y+z)/2\notin A\); MidInj-at-\(y\) and \(2z-y\notin A\) are implied by the sum condition.
- **Ass1 filter.** Every residue-2 deg-1 CE join must satisfy exactly one role’s N&S on its slack-5 blocker.

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-arithmetic-attachment.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_arithmetic_attachment.py` (0 failures)

---

## Assignment 3 — Deletion-and-restoration + global slack \(S\) (audited)

**Date:** 2026-12-02 (America/Chicago)  
**Detail audit:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md)

### Layman’s summary

All the “delete some partners, put lonely points back” proofs are one machine. You pick a restore set \(R\) and a delete set \(D\). Rule: every triple that touches \(R\) must also hit \(D\). Then a best AP-free set in what’s left, plus all of \(R\), is AP-free in the original — so you gain \(\lvert R\rvert\) free points after shrinking by \(\lvert R\rvert+\lvert D\rvert\).

The tax on the counterexample’s slack account is the integer \(4\lvert R\rvert-5\lvert D\rvert\). A minimal counterexample has a fixed debt \(S\) depending only on \(n\bmod 9\). Residue \(2\) is the richest survivor (\(S=-1\)); anything with tax \(\ge 0\) overdraws every counterexample size, while ordinary deg-1 (tax \(-1\)) exactly fills the residue-2 account and stops one short of the ceiling.

### Verdict table

| Claim | Status |
|---|---|
| Hit-condition ⇒ \(\alpha\ge\alpha(H-R-D)+\lvert R\rvert\ge g(n-\lvert R\rvert-\lvert D\rvert)+\lvert R\rvert\) | **ESTABLISHED** |
| Necessary budget \(4\lvert R\rvert-5\lvert D\rvert\le S\) | **ESTABLISHED** |
| Exact \(S_{\mathrm{CE}}\) on residues \(\{1,2,4,6,8\}\): \(-5,-1,-2,-3,-4\) | **ESTABLISHED** |
| T5 / T6 / Lemma 5 / pack-T5 / isolated vertex unify as \((R,D)\) instances | **ESTABLISHED** |
| Catalog of configs (budget vs residue / exact gaps) | **ESTABLISHED** |

### Formal highlights

- **Theorem (deletion-restoration).** If \(R\cap D=\emptyset\) and every edge meeting \(R\) meets \(D\), then \(\alpha(H)\ge g(n-r-d)+r\) under size-minimality (\(r=\lvert R\rvert\), \(d=\lvert D\rvert\)).
- **Slack.** \(S=9\alpha(H)-5n\). For a size-minimal CE, \(S=S_{\mathrm{CE}}(n)=s_{\mathrm{tight}}(n)-9\).
- **Budget.** Justified moves satisfy \(4r-5d\le S\); overdraw ⇒ contradiction.
- **Unification.** T5 \((1,1)\) budget \(-1\); T6 / Lemma 5 \((2,1)\) budget \(+3\); pack-\(t\) budget \(-t\).

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-deletion-restoration-slack.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_deletion_restoration.py` (0 failures)

---

## Assignment 4 — Multi-leaf \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) (audited)

**Date:** 2026-12-02 (America/Chicago)  
**Detail audit:** same Ass3 file above  
**Coordination notes:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-multileaf-notes.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-multileaf-notes.md)  
(Cross-links prior delete-5 work in `internal/residue2-deg1-geometry.md` §4.1; that file not overwritten.)

### Layman’s summary

The delete-5 / restore-3 move that residue-2 needed arithmetically now has a clean justification template: two lonely points \(x_1,x_2\) plus a third point \(w\) whose every triple already uses one of the deleted partners \(y_1,y_2\). When that happens, you get three free points back after deleting five, which hits the \(5/9\) ceiling on **every** awkward size — including residue \(2\).

The catch: such a \(w\) is not forced yet. A degree-2 bridge between the two partners would do the job, but we do not yet prove every leftover configuration contains one. So Ass4 is a sharp conditional weapon, not a finished ban on deg-1 at residue \(2\).

### Verdict table

| Claim | Status |
|---|---|
| Hit-condition on \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) ⇒ \(\alpha\ge g(n-5)+3=g(n)\) on all CE residues incl. \(2\) | **ESTABLISHED** (conditional) |
| Exact identity \(g(n-5)+3=g(n)\) on surviving residues | **ESTABLISHED** |
| Deg-2 \(w\) bridging partners \(y_1,y_2\) ⇒ hit-condition | **ESTABLISHED** |
| Such a \(w\) (or Ass4) forced in every residue-2 deg-1 CE | **INCOMPLETE** |
| Ass4 alone finishes \(\delta\ge 2\) at residue \(2\) | **INCOMPLETE** |

### Formal highlights

- Budget \(4\cdot 3-5\cdot 2=+2>S_{\mathrm{CE}}\) on every surviving residue (including \(S=-1\) at residue \(2\)).
- Matching leaves supply the hit-condition for \(x_1,x_2\) once one partner each is deleted; \(w\) is the extra obligation.
- Generalization template: justified \((r,d)\) with budget \(\ge 0\) overdraws residue \(2\); forced instances beyond T6/Lemma 5 remain open.

### Relation update

| Thread | Status |
|---|---|
| Abstract deletion-restoration + \(S\) | **ESTABLISHED** |
| Delete-5 / restore-3 arithmetic | **ESTABLISHED** |
| Delete-5 / restore-3 as forced residue-2 kill | **INCOMPLETE** (needs eligible \(w\)) |
| Full \(\delta\ge 2\) at residue \(2\) | still **INCOMPLETE** |

---

## Assignment 4 follow-up — Forced Ass4 bridge among leaf neighborhoods

**Date:** 2026-12-02 (America/Chicago)  
**Detail notes:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-delete5-partner-attack.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-delete5-partner-attack.md)  
**Abstract Ass3–4 theorem:** not reopened (conditional kill stands).

### Layman’s summary

Ass4 says: if you have two lonely points and a third point whose every triple already uses one of two deleted partners, residue 2 dies. The natural third point would be a degree-2 bridge between those partners.

That bridge is **not** forced by AP leaf geometry alone. There are explicit integer sets with two separate lonely triples, partners of degree at least 2, and still no Ass4-legal third restore point. So “two leaves ⇒ bridge ⇒ contradiction” does not close from local AP structure. Whether a genuine residue-2 counterexample with two leaves must still grow such a \(w\) (from blocker/essential constraints) remains open. Single-leaf deg-2 partner slack tricks also fail to kill.

### Verdict table

| Claim | Status |
|---|---|
| Delete-5 / restore-3 arithmetic \(g(n-5)+3=g(n)\) at residue 2 | **ESTABLISHED** |
| Ass4 conditional kill when hit-condition holds | **ESTABLISHED** (prior audit; unchanged) |
| Cross-leaf deg-2 bridge ⇒ hit-condition | **ESTABLISHED** (prior audit; unchanged) |
| Single-leaf deg-2 partner ⇒ essential core pair; drop-by-2 impossible | **ESTABLISHED** |
| Essential-pair / delete-5·restore-2 kills residue-2 deg-1 | **REFUTED** |
| Forced Ass4-eligible \(w\) from AP matching-leaf geometry alone | **REFUTED** (witnesses W1–W2) |
| Forced cross-leaf deg-2 bridge among disjoint leaf neighborhoods | **REFUTED** |
| Forced Ass4 \(w\) in every residue-2 size-minimal CE with two matching leaves | **INCOMPLETE** |
| Full \(\delta\ge 2\) at residue 2 | **INCOMPLETE** |

### Formal highlights

- Census (bounded \(A\subset[-12,12]\), \(\le 3\) extras): \(15881\) surviving two-matching-leaf AP instances; \(2\) with no Ass4-eligible \(w\); \(2738\) with no cross-leaf deg-2 bridge.
- Sibling partner \(z_1\) can be Ass4-eligible without being a cross-leaf bridge (W3); neighborhood-disjointness \(\neq\) Ass4-failure.
- Simultaneous restore \(\{x,y,z\}\) after deleting a leaf edge is impossible (reconstructs the edge).

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-ass4-bridge-existence.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-delete5-restore-gaps.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/residue2-deg2-essential-pair.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_residue2_ass4_bridge.py` (0 failures)

### Relation update

| Thread | Status |
|---|---|
| Ass4 conditional weapon | **ESTABLISHED** (unchanged) |
| Force Ass4 \(w\) via AP leaf neighborhoods | **REFUTED** |
| Force Ass4 \(w\) via CE-only structure | **INCOMPLETE** |
| Single-leaf deg-2 essential-pair kill | **REFUTED** |
| Full residue-2 \(\delta\ge 2\) | **INCOMPLETE** |

---

## Assignment 5 — Slack-5 blocker search + three attachments (audited)

**Date:** 2026-12-02 (America/Chicago)  
**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-blocker-attachment-search.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-blocker-attachment-search.md)  
**Ass2 N&S oracle:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md)  
**Independence:** no Erdos-757-Research checkout; Open Problems Lab not used. Exact arithmetic.

### Layman’s summary

Residue-2 lonely points need a special “blocker” block on the two partners: eight interior points with free-set size 5 when both partners are omitted, but only 4 once either partner is taken (slack exactly 5). That shape never appeared in the Ma–Tang 14-point set, the self-similar 11-point gadget, or targeted random \((4,5)\) searches. Slack-5 pieces exist, but they stay willing to take either partner alone.

If the partners already share a triple inside the block, Ass2 forbids attaching a lonely point — and Ass1 already rules that out by linearity. The real gap is the blocker profile itself. One general kill is proved: a partner that taxes every largest free set with only a single interior triple would leave a 6-point subset under the \(5/9\) ceiling, impossible in a smallest counterexample. A blanket ban on all slack-5 blockers remains open (finite empty search ≠ proof).

### Verdict table

| Claim | Status |
|---|---|
| Slack-5 blocker Diophantine family \(m=9t-1\), \(a=5t\) | **ESTABLISHED** |
| Toolkit totals-\((6,5,5,5)\) example ≠ interior blocker | **ESTABLISHED** |
| Self-similar \(O\) entry/exit not slack-5 blockers | **ESTABLISHED** |
| Boundary edge \(\{y,z,w\}\) ⇒ all three Ass2 roles fail | **ESTABLISHED** |
| Ass1 join forbids boundary edge (linearity) | **ESTABLISHED** |
| Single-pair MIS cover at \(t=1\) ⇒ 6-point \(\alpha\le 3<g(6)\); banned in size-minimal CE | **ESTABLISHED** |
| Exhaustive Ma–Tang \(n=10\): 0 profiles \((5,4,4,4)\); 0 one-sided \(b\) or \(c\) drops | **ESTABLISHED** (finite census) |
| Same absence on \(O\) 10-subsets + targeted random/\(S_1\)/greedy searches | **ESTABLISHED** (finite; not a general ban) |
| Nonblocker slack-5 pieces often admit Ass2 roles (no boundary edge) | **ESTABLISHED** |
| Full unrealizability of slack-5 blockers for all \((4,5)\) / all \(t\) | **INCOMPLETE** / **CANDIDATE** |
| Residue-2 \(\delta\ge 2\) via Ass1+Ass2+Ass5 alone | **INCOMPLETE** |

### Formal highlights

- Target profile \((a,a-1,a-1,a-1)\) with \(9a-5m=5\) ⇒ \(a=5t\), \(m=9t-1\) (Ass1 \(k=t\)).
- Ma–Tang slack-5 census: 82×\((5,5,5,5)\) + 8×\((5,5,5,4)\); **0** blockers; **0** one-sided drops.
- \(O\) entry \((6,5,5,5)\) / exit \((6,6,6,5)\), slack 9 — wrong Diophantine slot.
- Ass2 attachments applied per role (Lin, Deg1, WS, MidInj, freshness); N&S matched empirical on all MT slack-5 rows.
- Conjecture A: \(\alpha(I)=5\) on \(|I|=8\) ⇒ \(b=c=5\) in every \((4,5)\)-set. Conjecture B: no slack-5 blocker for any \(t\).

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-blocker-attachment-search.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-blocker-near-miss.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/search_phase9_blocker_attachments.py`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_blocker_attachment_search.py` (0 failures)

### Relation update

| Thread | Status |
|---|---|
| Ass1 realizability of slack-5 blocker | still **INCOMPLETE**; pressure increased (no examples; single-pair cover banned in min CE) |
| Ass2 attachment N&S | **ESTABLISHED** (used as oracle; unchanged) |
| Boundary-edge attachment kill | **ESTABLISHED** |
| Conjecture: no \((5,4,4,4)\) in any \((4,5)\)-set | **CANDIDATE** |
| Full residue-2 \(\delta\ge 2\) | still **INCOMPLETE** |

---

## Assignment 5 follow-up — Conjectures A and B (audited)

**Date:** 2026-12-02 (America/Chicago)  
**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-conjectures.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-conjectures.md)  
**Independence:** no Erdos-757-Research checkout; Open Problems Lab not used. Exact arithmetic.

### Layman’s summary

The blocker shape that residue-2 lonely points need at the smallest awkward size is impossible. If eight interior points have free-set size exactly five, neither partner can tax that down to four. A tax would require the partner’s arithmetic triples to stab every largest free set; those opposite pairs form a matching. One pair leaves a six-point subset under the \(5/9\) ceiling (banned in every \((4,5)\)-set, not just smallest counterexamples). Two or more pairs, forced to share the partner as a common completion, always leave a free six-set among the eight — so the free-set size was never only five. Hence there is no one-sided drop, and the full blocker profile \((5,4,4,4)\) cannot occur. Larger Diophantine copies still ban the single-pair tax in smallest counterexamples; the multi-pair tax at larger sizes remains open.

### Verdict table

| Claim | Status |
|---|---|
| Hereditary \(\alpha\ge g\) on every \((4,5)\)-set with \(n\le 7\) | **ESTABLISHED** |
| Ray / mid-pair non-extension in \((4,5)\)-sets | **ESTABLISHED** |
| Single-pair MIS cover at \(t=1\) impossible in all \((4,5)\) (upgrade) | **ESTABLISHED** |
| Concurrent \(r\ge 2\) cover on \(\|I\|=8\) \(\Rightarrow\) \(\alpha(I)\ge 6\) | **ESTABLISHED** |
| **Conjecture A**: \(\alpha(I)=5\) on \(\|I\|=8\) \(\Rightarrow\) \(b=c=5\) | **ESTABLISHED** |
| **Conjecture B** at \(t=1\): no profile \((5,4,4,4)\) | **ESTABLISHED** (from A) |
| **Conjecture B** for all \(t\ge 2\) (full \((4,5)\)) | **INCOMPLETE** |
| **Conjecture B** for \(t\ge 2\) in size-minimal CE (multi-pair half) | **CANDIDATE** / **INCOMPLETE** |
| Residue-2 \(\delta\ge 2\) via Ass1+Ass2+A/B | **INCOMPLETE** (\(k=1\) blocker unrealizable; full \(k\) open) |

### Formal highlights

- Covering argument: linear \(e_{\max}\) cannot hit every \(g(n)\)-subset for \(n\le 7\).
- Weak Sidon / distance count: \(\{0,a,2a\}\) admits no third point \(x\) forming \(\{a,2a,x\}\) inside a \((4,5)\)-set (symmetrically for mid-pairs).
- One-sided drop \(b\le 4\) \(\Leftrightarrow\) concurrent matching-stab of MIS at \(y\); \(r=1\) banned; \(r\ge 2\) lifts \(\alpha(I)\) to \(\ge 6\).
- Case analysis EE / ME constructive independent sets of size \(6\) (certificate coverage \(100\%\)).

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-slack5-blocker-conjectures.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_slack5_blocker_conjectures.py` (0 failures)

### Relation update

| Thread | Status |
|---|---|
| Ass5 Conjecture A | **ESTABLISHED** |
| Ass5 Conjecture B (\(t=1\)) | **ESTABLISHED** |
| Ass5 Conjecture B (\(t\ge 2\)) | **INCOMPLETE** / multi-pair **CANDIDATE** in min CE |
| Ass1 realizability of slack-5 blocker | **REFUTED** at \(t=1=k\); open for \(k\ge 2\) |
| Ass2 attachment N&S | **ESTABLISHED** (unchanged) |
| Full residue-2 \(\delta\ge 2\) | still **INCOMPLETE** |

---

## Assignment 5 follow-up — Conjecture B for \(t\ge 2\) (audited)

**Date:** 2026-12-02 (America/Chicago)  
**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-t-ge-2.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-t-ge-2.md)  
**Independence:** no Erdos-757-Research checkout; Open Problems Lab not used. Exact arithmetic.

### Layman’s summary

The blocker shape that residue-2 lonely points would need is impossible in a smallest counterexample at every size, not just the smallest awkward one. The one-triple tax was already illegal. For a multi-triple tax, the partner’s arithmetic triples leave a residual set forced to sit exactly at the \(5/9\) ceiling; once that happens, the same concurrent-triple geometry that killed the eight-point case lifts the free-set size by three rather than two — one above the blocker budget. So the blocker never forms. Combined with the earlier equivalence (every lonely point in a smallest counterexample *is* such a blocker join) and the off-residue degree-one ban, every smallest counterexample has minimum degree at least two.

### Verdict table

| Claim | Status |
|---|---|
| Single-pair half of B in size-minimal CE for all \(t\) | **ESTABLISHED** (prior; unchanged) |
| Lemma A: concurrent stabbed cover \(\Rightarrow\alpha(I)\ge\alpha(R)+2\) | **ESTABLISHED** |
| Multi-pair cover in min CE \(\Rightarrow\) residual \(R\) exactly tight | **ESTABLISHED** |
| Lemma B: two concurrent pairs + tight \(R\) \(\Rightarrow\alpha(I)\ge\alpha(R)+3\) | **ESTABLISHED** |
| **Multi-pair half of B in size-minimal CE for \(t\ge 2\)** | **ESTABLISHED** |
| **Conjecture B in size-minimal CE for all \(t\ge 1\)** | **ESTABLISHED** |
| No Ass1 deg-1 in size-minimal CE (any \(k\)) | **ESTABLISHED** |
| No deg-1 in size-minimal CE (T5 + Ass1+B) | **ESTABLISHED** |
| Conjecture B in full \((4,5)\) generality for \(t\ge 2\) | **INCOMPLETE** |

### Formal highlights

- Stabbing forbids \(\alpha(R)=a\); shared-\(u\) double mid-\(u\) links of a forced \(J=J'\cup\{u\}\) extension are WS-forbidden; remaining midpoint roles produce size \(a+1\) by the EE/ME construction toolkit.
- Min-CE hereditary then pins \(\alpha(R)=g(9t-5)=5t-2\).
- Tight residual always carries an edge into each MIS; the EE-2 / ME-edge case analysis of Conjecture A upgrades the lift from \(+2\) to \(+3\).
- Ass1 forward equivalence + B in min CE \(\Rightarrow\) no deg-1 at residue \(2\); with T5, \(\delta\ge 2\) in every size-minimal CE.

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-slack5-blocker-t-ge-2.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_slack5_blocker_t_ge_2.py` (0 failures)

### Relation update

| Thread | Status |
|---|---|
| Ass5 Conjecture A | **ESTABLISHED** (unchanged) |
| Ass5 Conjecture B (\(t=1\)) | **ESTABLISHED** (unchanged) |
| Ass5 Conjecture B multi-pair in min CE (\(t\ge 2\)) | **ESTABLISHED** |
| Ass5 Conjecture B full \((4,5)\) for \(t\ge 2\) | **INCOMPLETE** |
| Ass1 slack-5 blocker in size-minimal CE | **REFUTED** (all \(t\)) |
| Residue-2 / full \(\delta\ge 2\) in size-minimal CE | **ESTABLISHED** (T5 + Ass1 forward + B) |

---

## OL-46 — Full deg-1 ban audit (adversarial, independent)

**Date:** 2026-12-02 (America/Chicago)  
**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-full-deg1-ban-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-full-deg1-ban-audit.md)  
**Independence:** no Erdos-757-Research / OPL checkout. Exact arithmetic.

### Layman’s summary

Off residue \(2\), lonely points stay banned (T5). At \(n=11\), the Ass1 blocker is unrealizable (Conjecture A/B). The claimed jump to “no lonely points in *any* smallest counterexample” fails: Lemmas A/B that ban multi-pair blockers for \(t\ge 2\) are not proved — one intermediate floor is false on an explicit \((4,5)\) set — so residue \(2\) for \(n=20,29,\ldots\) remains open.

### Verdict table

| Claim | Status |
|---|---|
| T5: no deg-1 when \(n\not\equiv 2\pmod 9\) | **ESTABLISHED** |
| Ass1 forward: residue-2 deg-1 ⇒ slack-5 blocker ⨝ 3-pt nonblocker | **ESTABLISHED** |
| Single-pair half of B in min CE (all \(t\)) | **ESTABLISHED** |
| Conjecture A / B at \(t=1\) | **ESTABLISHED** |
| Lemma A (stabbed lift \(\ge 2\)) | **INCOMPLETE** |
| Multi-pair residual tightness in min CE | **INCOMPLETE** |
| Lemma B (tight residual lift \(\ge 3\)) | **INCOMPLETE** |
| Lemma B Step-1 intermediate \(\alpha(I_0)\ge a_0+2\) always | **REFUTED** |
| Multi-pair half of B in min CE for \(t\ge 2\) | **INCOMPLETE** |
| No deg-1 in min CE at \(n=11\) | **ESTABLISHED** |
| No deg-1 in **every** size-minimal CE | **INCOMPLETE** |

### Relation correction (overrides the ESTABLISHED rows just above for \(\delta\ge 2\) / multi-pair B)

| Thread | Corrected status |
|---|---|
| Ass5 Conjecture B multi-pair in min CE (\(t\ge 2\)) | **INCOMPLETE** (was over-claimed ESTABLISHED) |
| Ass1 slack-5 blocker in size-minimal CE for all \(t\) | **INCOMPLETE** for \(t\ge 2\) (only \(t=1\) REFUTED/unrealizable) |
| Full \(\delta\ge 2\) in every size-minimal CE | **INCOMPLETE** (T5 + \(n=11\) closed; \(k\ge 2\) open) |

---

## OL-47 — Multi-pair Lemma A/B repair / demotion

**Date:** 2026-12-02 (America/Chicago)  
**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-multipair-lemma-repair.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-multipair-lemma-repair.md)  
**Audit input:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-full-deg1-ban-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-full-deg1-ban-audit.md)  
**Independence:** no Erdos-757-Research / OPL checkout. Exact arithmetic.

### Layman’s summary

Tried to repair the multi-pair blocker ban for larger awkward sizes. The leftover-ceiling lemma and the jump-by-three lemma still have no complete proof: the “almost-max free set always extends by one” step stays unjustified, and the written “always jump by at least two after gluing the two triples” step is false on an explicit eleven-point example (jump by one). With three or more partner-triples you also cannot always keep just two of them and preserve stabbing. No repaired full proof landed. Honest status: multi-pair Conjecture B for \(t\ge 2\) in min CE remains **INCOMPLETE**; full minimum-degree \(\ge 2\) for every smallest counterexample stays open at \(n=20,29,\ldots\). Off-residue T5 and the \(n=11\) case are untouched.

### Verdict table

| Claim | Status |
|---|---|
| Lemma A easy half (two-pair stabbing \(\Rightarrow\alpha(R)\le a-1\)) | **ESTABLISHED** |
| Lemma A hard half / full statement | **INCOMPLETE** (statement **CANDIDATE**) |
| Residual tightness in min CE | **INCOMPLETE** |
| Lemma B Step-1 \(\alpha(I_0)\ge a_0+2\) always | **REFUTED** (witness \(\mathrm{core}=\{3,6,11,22\}\), \(J=\{-71,-45,-17,40,41,83\}\)) |
| Corrected Step-1: \(+2\) floor when \(a_0\le 4\) only | **ESTABLISHED** |
| Lemma B base \(\|R\|=4\) | **ESTABLISHED** (unchanged) |
| Lemma B for \(\|R\|>4\) | **INCOMPLETE** (statement **CANDIDATE**) |
| \(r\ge 3\) stabbing reduction | **INCOMPLETE** |
| Multi-pair half of B in min CE, \(t\ge 2\) | **INCOMPLETE** |
| Conjecture B in min CE for all \(t\) | **INCOMPLETE** |
| Full \(\delta\ge 2\) in every size-minimal CE | **INCOMPLETE** |

### Formal highlights

- Gap A1 unfixed: max-overlap / linear-3-uniform augmenting attempt did not close EE/ME branches for general \(a\).
- Step-1 refutation verified: ambient is \((4,5)\); \(\alpha(J)=6\); \(\alpha(\mathrm{core}\cup J)=7\).
- Correct replacement for Step-1: from the \(8\)-set theorem alone, \(\alpha(I_0)\ge 6\), hence \(\ge a_0+2\) only for \(a_0\le 4\); no general \(+2\) floor.
- Gap M1: full matching stabs; a two-pair subset need not when \(r\ge 3\).
- Diophantine identities \(g(9t-5)=5t-2\), tight-\(R\) slack \(7\) reconfirmed for \(t=1..40\).

### Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-multipair-lemma-repair.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_multipair_lemma_repair.py`

### Relation update

| Thread | Status |
|---|---|
| Ass5 Conjecture B multi-pair in min CE (\(t\ge 2\)) | **INCOMPLETE** (demotion confirmed; no repair) |
| Lemma A / residual tightness / Lemma B general | **INCOMPLETE** / **CANDIDATE** |
| Lemma B Step-1 intermediate | **REFUTED** |
| T5; Ass1 forward; single-pair B; A/B(\(t=1\)); no deg-1 at \(n=11\) | **ESTABLISHED** (untouched) |
| Full \(\delta\ge 2\) in every size-minimal CE | **INCOMPLETE** |
