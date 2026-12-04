---
cursor:
  subagentId: "bc-5d5cf159-981d-557a-ba0a-b1bb8ba9c28b"
---

# Phase IX Assignment 5 — slack-5 blocker search + arithmetic attachments

**Worker**: `bc-5d5cf159-981d-557a-ba0a-b1bb8ba9c28b`  
**Task**: OL-43 — targeted search for slack-5 blockers with interior profile \((a,a-1,a-1,a-1)\); trial all three Ass2 attachments; prefer rigorous failure mechanisms.  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout not used. Exact integer/`Fraction` arithmetic.  
**Ass2 N&S used**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md` (Lin / Deg1 / WS / MidInj / freshness).

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

**Sources read**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-separator-slack-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two_separator_slack-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-draft.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/erdos-757-sources.md`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Slack-5 blocker Diophantine family: \(m=9t-1\), \(a=5t\), profile \((5t,5t-1,5t-1,5t-1)\) | **`ESTABLISHED`** |
| 2 | Toolkit totals-\((6,5,5,5)\) Ma–Tang example is **not** an interior blocker | **`ESTABLISHED`** (reconfirmed) |
| 3 | Self-similar \(O\) entry/exit hinges are not slack-5 blockers | **`ESTABLISHED`** |
| 4 | Boundary edge \(\{y,z,w\}\) ⇒ all three Ass2 roles fail | **`ESTABLISHED`** |
| 5 | Ass1 join forbids a boundary edge (linearity vs leaf \(\{x,y,z\}\)) | **`ESTABLISHED`** |
| 6 | Single-pair interior cover achieving \(b=a-1\) at \(t=1\) forces a 6-point \(\alpha\le 3<g(6)\) subset | **`ESTABLISHED`** |
| 7 | Hence single-pair \(b=4\) (or \(c=4\)) is impossible inside a **size-minimal** CE | **`ESTABLISHED`** |
| 8 | Exhaustive Ma–Tang \(n=10\): **0** profiles \((5,4,4,4)\); **0** one-sided drops \(b\le 4\) or \(c\le 4\) | **`ESTABLISHED`** (finite census) |
| 9 | Same absence on all \(O\) size-10 subsets + targeted random/\(S_1\)/greedy searches | **`ESTABLISHED`** (finite searches; not a general ban) |
| 10 | Nonblocker slack-5 pieces \((5,5,5,5)\) often admit Ass2 roles when no boundary edge | **`ESTABLISHED`** (census) |
| 11 | Full unrealizability of slack-5 blockers in all \((4,5)\)-sets / all \(t\) | **`CANDIDATE`** / **`INCOMPLETE`** |
| 12 | Residue-2 deg-1 ban via Ass1+Ass2+Ass5 alone | **`INCOMPLETE`** |

**Caution.** Finite empty search ≠ incompatibility proof. Item 11 remains open as a general theorem.

---

## 0) Target object

Ass1 reduces residue-2 deg-1 to an edge-supported join of

- a slack-5 **blocker** with interior profile \((a,a-1,a-1,a-1)\), and
- a 3-point slack-4 nonblocker on the leaf \(\{x,y,z\}\).

Slack identity \(s=9a-5m=5\) forces
\[
a=5t,\qquad m=9t-1\qquad(t\ge 1),
\]
so the piece has \(n=m+2=9t+1\) vertices. The Ass1 \(k=t\) blocker is exactly this family (\(t=1\Rightarrow m=8,a=5,n=10\)).

Attachments to test on boundary \(\{y,z\}\), with Ass2 N&S:

| Role | \(x\) | Checklist |
|---|---|---|
| M | \((y+z)/2\) | freshness, Lin, Deg1/M2, WS |
| \(R_y\) | \(2y-z\) | freshness, Lin-mid, Deg1, WS (MidInj / opp. reflection ⇒ WS) |
| \(R_z\) | \(2z-y\) | symmetric |

---

## 1) Priority search results

### 1.1 Ma–Tang base-set subsets — primary

Universe
\[
A_{\mathrm{base}}=\{0,136,200,243,246,249,272,286,298,323,400,528,596,1056\}
\]
(\((4,5)\), Ma–Tang Lemma 5.1). Only eligible piece size inside the base is \(n=10\) (\(t=1\); \(t=2\) needs \(n=19>14\)).

**Census (exhaustive):** all \(\binom{14}{10}=1001\) size-10 subsets; all pairs with \(\alpha(I)=5\) (90 slack-5 rows):

| Interior profile | Count | Blocker? |
|---|---|---|
| \((5,5,5,5)\) | 82 | no (nonblocking) |
| \((5,5,5,4)\) | 8 | no (\(b=c=a\)) |
| \((5,4,4,4)\) | **0** | — |
| one-sided \(b\le 4\) or \(c\le 4\) | **0** | — |

So Ma–Tang realizes slack 5, but **never** pays the one-vertex interior tax that T2 demands of a blocker.

### 1.2 Self-similar \(O\) / \(S_1\)

\(O=\{0,49,75,83,98,101,117,119,121,159,269\}\) is \((4,5)\). Full gadget has \(m=9\), not in the slack-5 Diophantine family.

| Boundary | Interior profile | Slack | Slack-5 blocker? |
|---|---|---|---|
| entry \(\{0,269\}\) | \((6,5,5,5)\) | 9 | no |
| exit \(\{101,119\}\) | \((6,6,6,5)\) | 9 | no |

All 11 size-10 subsets of \(O\): slack-5 rows are only \((5,5,5,5)\) and \((5,5,5,4)\) — again **0** blockers. Structured \(\varphi(O)\) hinges and 4k random \(S_1\) 10-subsets: **0** blockers.

### 1.3 Targeted constrained / random search

- Exhaustive integer window \([0,18]^{10}\): no \((4,5)\) 10-sets (too dense).
- Constrained random in \([-40,80]\), 12k trials: 110 \((4,5)\) 10-sets, **0** blockers.
- Greedy \((4,5)\) pool grown in \([0,180]\): 10k random 10-subsets, **0** slack-5 profiles with \(b\le 4\) or \(c\le 4\).

### 1.4 Non-example disclaimer

The draft “profile \((a,a-1,a-1,a-1)\)” computer example with totals \((6,5,5,5)\) on
\[
V=\{243,246,249,272,286,323,400,528\},\ S=\{249,400\}
\]
has **interior** profile \((6,4,4,3)\), slack \(9\cdot 6-5\cdot 6=24\neq 5\). It is a 00-favoring piece, **not** a T2 blocker (as already flagged in the T1–T2 audit). Reconfirmed here.

---

## 2) Attachment trials (Ass2 N&S)

### 2.1 General mechanism — boundary edge — `ESTABLISHED`

**Lemma (boundary edge kills all roles).**  
If \(H(A)\) contains an edge \(\{y,z,w\}\), then by Ass2 trichotomy \(w\in\{(y+z)/2,\ 2y-z,\ 2z-y\}\). Freshness fails for that role; Lin / Lin-mid fails for the other two. Hence no Ass2 leaf attachment on \(\{y,z\}\) succeeds.

*Proof.* Trichotomy + mutual exclusion / Lin clauses from Ass2. ∎

Verified on all Ma–Tang slack-5 rows with a boundary edge: **0** role successes; N&S matches empirical.

### 2.2 Ass1 forbids boundary edges — `ESTABLISHED`

In an Ass1 join the leaf edge is \(\{x,y,z\}\). A blocker edge \(\{y,z,w\}\) would share two vertices with the leaf, contradicting linearity of \(H(A)\) (Ma–Tang Lemma 2.4 / store Cor D1).  
So Ass1 blockers are exactly in the **no-boundary-edge** regime, where §2.1 does **not** fire.

### 2.3 Census without boundary edge

On Ma–Tang slack-5 rows **without** a boundary edge (all of profile \((5,5,5,5)\)):

- Role M succeeds on 60 / 90 rows,
- \(R_y\) on 58, \(R_z\) on 60,

when Ass2 N&S holds. Failures that do occur are WS / Deg1 / MidInj⇒WS — the Ass2 checklist — not a uniform ban.

**Moral:** Ass2 attachments are often possible on slack-5 **nonblockers**. The obstruction to residue-2 deg-1 is the missing **blocking profile**, not an Ass2 filter that kills every slack-5 piece.

### 2.4 Near-miss \((5,5,5,4)\) rows

All 8 Ma–Tang \((5,5,5,4)\) rows carry a boundary edge (third point in \(I\)). Joint state \(11\) drops because that edge completes; singly, at least one of \(b,c\) stays \(5\). Attachments fail by §2.1. These are **not** Ass1-eligible blockers.

---

## 3) Recurring failure mechanisms as lemmas / conjectures

### 3.1 Single-pair cover lemma — `ESTABLISHED`

**Lemma.** Let \(|I|=8\), \(\alpha(I)=5\). Suppose \(y\notin I\) has a **unique** edge into \(I\), with pair \(\{p,q\}\subset I\), and every maximum independent set of \(I\) contains \(\{p,q\}\). Then
\[
\alpha\bigl(I\setminus\{p,q\}\bigr)\le 3 < 4 = g(6).
\]

*Proof.* Every size-5 independent set contains \(p\) and \(q\), so any independent set in \(I\setminus\{p,q\}\) has size \(\le 3\). ∎

**Corollary (minimal CE).** A size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) CE cannot contain this configuration: \(I\setminus\{p,q\}\) would be a proper induced AP-subhypergraph with \(\alpha<g\).  
Therefore, in a size-minimal Ass1 blocker at \(t=1\), a boundary vertex achieving \(b=4\) (resp. \(c=4\)) **cannot** do so via a single interior edge.

### 3.2 Shared cover pair forbidden — `ESTABLISHED`

If both \(y\) and \(z\) used the **same** single cover pair \(\{p,q\}\), edges \(\{y,p,q\}\) and \(\{z,p,q\}\) would share two vertices, contradicting linearity. So single-pair covers for \(y\) and \(z\) would need **distinct** pairs, forcing \(|\bigcap\mathrm{MIS}|\ge 4\) and \(\alpha(I\setminus C)\le 1\) on \(\le 4\) vertices — still producing subsets far below \(g\) in the minimal-CE setting.

### 3.3 Conjecture — no one-sided drop at slack 5 — `CANDIDATE`

**Conjecture A.** In every \((4,5)\)-set, if \(S=\{y,z\}\), \(|I|=8\), and \(\alpha(I)=5\), then necessarily \(b=c=5\). Equivalently: no one-sided interior tax at the unique slack-5 Diophantine slot \(t=1\).

**Evidence.** Exhaustive Ma–Tang; all \(O\) 10-subsets; random/greedy searches: **0** counterexamples. Multi-edge covers achieving a full MIS hit were never observed.

**Conjecture B (stronger).** No \((4,5)\)-set realizes interior profile \((5t,5t-1,5t-1,5t-1)\) with slack 5 for any \(t\ge 1\).

Finite empty search does **not** prove A or B. Multi-edge cover analysis for \(b=4\) in non-minimal \((4,5)\)-sets remains open.

### 3.4 What would finish residue-2 deg-1

Ass1 + Ass2 + Conjecture B\(\big|_{t=k}\) ⇒ no Ass1 join ⇒ no deg-1 in a size-minimal CE at \(n=9k+2\).  
Present status: Ass1/Ass2 ESTABLISHED; Conjecture B INCOMPLETE; single-pair half of the \(t=1\) minimal-CE case ESTABLISHED.

---

## 4) Relation to prior Phase IX assignments

| Thread | Update |
|---|---|
| Ass1 equivalence | Unchanged; realizability gap sharpened: blockers not found, and single-pair covers ruled out in minimal CEs |
| Ass2 arithmetic attachments | N&S applied as the attachment oracle; boundary-edge kill unified with Ass2 Lin/freshness |
| Ass3–4 deletion-restoration | Independent; Ass5 does not force Ass4 bridges |
| Residue-2 \(\delta\ge 2\) | Still **INCOMPLETE**; Ass5 supplies pressure on the blocker side |

---

## 5) Certificates and scripts

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-blocker-attachment-search.json` | Search + verifier dump |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-blocker-near-miss.json` | Slack-5 census / attachment samples |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/search_phase9_blocker_attachments.py` | Search driver |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_blocker_attachment_search.py` | Verifier (exit 0) |

---

## 6) Plain-language summary

The expensive “blocker” block that residue-2 lonely points would need — eight interior points, free-set size 5 with neither partner, but only 4 once either partner is taken — never showed up in the Ma–Tang 14-point set, the self-similar 11-point gadget, or targeted random \((4,5)\) searches. Slack-5 pieces exist, but they stay happy to take either partner alone.

If both partners already sit in a triple inside the blocker, Ass2 immediately forbids attaching a lonely point on that pair — but a genuine Ass1 join cannot have that triple anyway (it would share a side with the lonely triple). The real gap is the blocker shape itself.

One general kill is available: if a partner uses only a single interior triple to “tax” every largest free set, deleting that triple’s two interior points leaves a 6-point set with free-set size at most 3, under the \(5/9\) ceiling of 4 — impossible inside a smallest counterexample. Extending that to every possible multi-triple tax, and to a blanket ban on slack-5 blockers in all \((4,5)\)-sets, is still open.
