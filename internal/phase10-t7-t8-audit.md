---
cursor:
  subagentId: "bc-fb35a6f2-71a4-584c-b86a-e2b94264f64c"
---

# Phase X Assignments 1–2 — Independent audit of candidate theorems T7 and T8

**Auditor**: `bc-fb35a6f2-71a4-584c-b86a-e2b94264f64c`  
**Task**: OL-48 — audit T7 (deg-1 twin tight cores at \(n\equiv 2\)) and T8 (every \(H-v\) tight at \(n\equiv 1\)).  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout **not** used. Exact integer arithmetic only.  
**Preserved (OL-46/47)**: full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**. Do not claim \(\delta\ge 2\) in every size-minimal CE.

**Priors read (store only)**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase10-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-full-deg1-ban-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-multipair-lemma-repair.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-repaired-degree-one.md`

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| T7.1 | Under size-min CE + deg-1 \(x\) at \(n=9k+2\): \(\alpha(H-\{x,y\})=\alpha(H-\{x,z\})=5k\) on \(9k\) verts (exact \(5/9\), slack \(0\)) | **`ESTABLISHED`** |
| T7.2 | Intersection \(I=V\setminus\{x,y,z\}\) has \(\|I\|=9k-1\), \(\alpha(I)=5k\), slack \(5\) | **`ESTABLISHED`** |
| T7.3 | Twin overlapping exact-equality induced subhypergraphs exist under the deg-1 hypothesis | **`ESTABLISHED`** |
| T7.4 | Twin-core packaging **beats** Ass1 / generic blocker-profile leverage as a killing tool | **`REFUTED`** |
| T7.5 | T7 alone (or T7+Ass1 packaging) finishes residue-2 deg-1 / full \(\delta\ge 2\) | **`INCOMPLETE`** (OL-46/47 preserved) |
| T8.1 | Under size-min CE at \(n=9k+1\), \(\alpha=5k\): for **every** \(v\), \(\alpha(H-v)=5k\) on \(9k\) verts (tight) | **`ESTABLISHED`** |
| T8.2 | Every pair \(v\neq w\): \(\alpha(H-\{v,w\})=5k\) on \(9k-1\) verts, slack \(5\) | **`ESTABLISHED`** |
| T8.3 | No essential vertex in a residue-1 size-min CE | **`ESTABLISHED`** |
| T8.4 | Overlapping-tight family forces a contradiction / forbids residue-1 CE | **`INCOMPLETE`** |

**Bottom line.** Both **numerical sandwiches** are correct and forced. T7 is a clean rephrase of the T5 one-partner deletion plus the Ass1 core sandwich; it does **not** improve on the Ass1 blocker profile as leverage. T8 forces an \(n\)-fold family of overlapping tight \(9k\)-sets (every codimension-1 and codimension-2 subset pinned), which is a strong structural constraint — but no contradiction from that family alone is established here.

---

## 0) Notation

\(g(n)=\lceil 5n/9\rceil\). Slack of an induced set with independence number \(a\) on \(m\) vertices: \(s=9a-5m\). A set is **tight** / **exact-equality** when \(a=5m/9\) (hence \(m\equiv 0\pmod 9\) and \(s=0\)).

Size-minimal CE: \(\alpha(H)=g(n)-1\), and every proper nonempty induced AP-subhypergraph obeys \(\alpha\ge g(\cdot)\). Surviving residues: \(\{1,2,4,6,8\}\).

Exact identities used below were recomputed for all \(k\in[1,40]\) (and spot-checked to \(200\)):

| Identity | Value |
|---|---|
| \(g(9k+2)=5k+2\), CE \(\alpha=5k+1\) | holds |
| \(g(9k)=5k\), \(s(5k,9k)=0\) | holds |
| \(g(9k-1)=5k\), \(s(5k,9k-1)=5\) | holds |
| \(g(9k+1)=5k+1\), CE \(\alpha=5k\), \(S_{\mathrm{CE}}=-5\) | holds |
| \(g(9k-2)=5k-1\) | holds |

---

## 1) Candidate T7 — twin tight cores from deg-1

### 1.1 Statement

Let \(H\) be a size-minimal CE with \(n=9k+2\), \(\alpha(H)=5k+1\), and \(\deg(x)=1\) with unique edge \(\{x,y,z\}\). Then:

1. \(\alpha(H-\{x,y\})=\alpha(H-\{x,z\})=5k\) on \(9k\) vertices (exact \(5/9\)).
2. Writing \(I=V\setminus\{x,y,z\}\), one has \(\|I\|=9k-1\), \(\alpha(I)=5k\), slack \(5\).
3. Thus \(H-\{x,y\}\) and \(H-\{x,z\}\) are two overlapping exact-equality induced subhypergraphs whose intersection is the slack-\(5\) core \(I\).

### 1.2 Proof of T7.1 — `ESTABLISHED`

**Lower bound.** Size-minimality ⇒ \(\alpha(H-\{x,y\})\ge g(n-2)=g(9k)=5k\).

**Upper bound (T5 restore).** Let \(S\) be a maximum independent set of \(H-\{x,y\}\). Then \(S\cup\{x\}\) is independent in \(H\) (unique \(x\)-edge needs \(y\)). Hence
\[
\alpha(H)\;\ge\;\alpha(H-\{x,y\})+1\implies\alpha(H-\{x,y\})\;\le\;\alpha(H)-1=5k.
\]
**Sandwich:** \(\alpha(H-\{x,y\})=5k\). Symmetrically \(\alpha(H-\{x,z\})=5k\). Slack \(9\cdot 5k-5\cdot 9k=0\).

This is exactly the T5 one-partner deletion evaluated on residue \(2\), where the move reaches the CE value rather than a contradiction (Phase VIII; do not reopen).

### 1.3 Proof of T7.2 — `ESTABLISHED`

\(\|I\|=n-3=9k-1\).

**Lower:** minimality ⇒ \(\alpha(I)\ge g(9k-1)=5k\).

**Upper:** \(I\subset V(H-\{x,y\})\), so \(\alpha(I)\le\alpha(H-\{x,y\})=5k\).

**Sandwich:** \(\alpha(I)=5k\), slack \(9\cdot 5k-5(9k-1)=5\).

(Alternative upper bound via safe add of \(x\) to a MIS of \(I\): Ass1 equivalence audit §2.1; same number.)

### 1.4 Relation to Ass1 blocker — does T7 beat it? — `REFUTED` as stronger leverage

Write \(A_y:=V\setminus\{x,y\}=I\cup\{z\}\) and \(A_z:=I\cup\{y\}\). T7 says both are tight of size \(9k\), intersecting in the slack-\(5\) set \(I\).

**Ass1 already gives more.** Forward Ass1 (`ESTABLISHED`) equips \(H-x=I\cup\{y,z\}\) with the **blocker profile**
\[
(a,b,c,d)=(5k,\,5k-1,\,5k-1,\,5k-1)
\]
and \(\alpha(H-x)=5k+1\). In particular:

| Fact | From twin cores alone | From Ass1 blocker |
|---|---|---|
| \(\alpha(I)=5k\) | yes | yes |
| \(\alpha(I\cup\{y\})=5k\) ⇒ \(b\le 5k-1\) | yes | yes, and \(b=5k-1\) |
| \(\alpha(I\cup\{z\})=5k\) ⇒ \(c\le 5k-1\) | yes | yes, and \(c=5k-1\) |
| \(\alpha(I\cup\{y,z\})=5k+1\) and \(d=5k-1\) | **no** | **yes** (essentiality of \(y,z\) in \(H-x\)) |

So the twin-core package is a **fragment** of Ass1: it recovers the diagonal \(a=5k\) and the one-sided inequalities \(b,c\le a-1\), but not the exact drops or the joint-boundary value \(d\). Residue-2 geometry §3.3 already recorded the slack-\(0\) one-partner deletion and non-transfer of essentiality — same content as T7.1–T7.2.

**Verdict on “beats generic blocker profile leverage”:** **`REFUTED`**. T7 does not supply a stronger killing invariant than the Ass1 profile; it is a useful *viewpoint* (two overlapping tight \(9k\)-sets) for Phase X tight-set theory, not a leverage upgrade.

### 1.5 What T7 does **not** close — `INCOMPLETE`

- Existence of a residue-2 deg-1 size-min CE for \(k\ge 2\) remains open (OL-46/47: multi-pair B incomplete; Lemma B Step-1 `REFUTED`).
- T7 is an implication *under* the deg-1 hypothesis; it does not ban that hypothesis.
- Overlapping tight cores + Ass2 attachment filters still do not yield a full unrealizability proof for Ass1 blockers at \(t\ge 2\).

**Preserve:** no claim of full \(\delta\ge 2\) from T7.

---

## 2) Candidate T8 — every vertex deletion is tight at residue 1

### 2.1 Statement

Let \(H\) be a size-minimal CE with \(n=9k+1\) and \(\alpha(H)=5k\). Then for every vertex \(v\),
\[
\alpha(H-v)=5k
\]
on \(9k\) vertices (exact \(5/9\), slack \(0\)).

### 2.2 Proof — `ESTABLISHED`

**Upper.** Every independent set of \(H-v\) is independent in \(H\), so \(\alpha(H-v)\le\alpha(H)=5k\).

**Lower.** Size-minimality ⇒ \(\alpha(H-v)\ge g(n-1)=g(9k)=5k\).

**Sandwich:** \(\alpha(H-v)=5k\), slack \(0\). No special degree hypothesis; applies to **every** \(v\).

(Note: T5 already bans deg-1 at residue \(1\); if a residue-1 CE exists it has \(\delta\ge 2\). T8 is about the tight-deletion geometry of that hypothetical CE.)

### 2.3 Forced overlapping restrictions — `ESTABLISHED` / further kill `INCOMPLETE`

**Pair deletions (ESTABLISHED).** For \(v\neq w\),
\[
\alpha(H-\{v,w\})\;\le\;\alpha(H-v)=5k,\qquad\alpha(H-\{v,w\})\;\ge\;g(9k-1)=5k.
\]
Hence every codimension-\(2\) induced set has \(\alpha=5k\) and slack \(5\) on \(9k-1\) vertices — the same Diophantine slot as an Ass1 blocker *interior*, but with **no** designated boundary profile.

**No essential vertices (ESTABLISHED).** If \(v\) lay in every MIS of \(H\), then \(\alpha(H-v)=\alpha(H)-1=5k-1<g(9k)\), contradicting minimality. Equivalently: every vertex is omitted from some maximum independent set.

**Triple deletions (partial).** On \(9k-2\) verts, \(g(9k-2)=5k-1\), while \(\alpha\le 5k\). So
\[
\alpha(H-\{u,v,w\})\;\in\;\{5k-1,\,5k\}
\]
with slack \(1\) or \(10\) respectively — **not** pinned. Status: values open; no contradiction.

**Global picture.** A residue-1 size-min CE would carry:

- \(n\) overlapping tight \(9k\)-sets \(\{H-v\}_{v\in V}\);
- \(\binom{n}{2}\) overlapping slack-\(5\) sets of size \(9k-1\).

That is a rigid combinatorial skeleton (Phase X tight-set theory is the natural next tool). Whether it is unrealizable in \((4,5)\) AP-hypergraphs — or whether it forces a budget overdraw via deletion-restoration — is **`INCOMPLETE`**. In particular T8 alone does **not** forbid residue-1 CEs.

### 2.4 Small case sketch (\(k=1\), \(n=10\)) — orientation only

CE would need \(\alpha=5\). Every \(9\)-subset tight with \(\alpha=5\); every \(8\)-subset has \(\alpha=5\) (slack \(5\)). This sits in the same numerical slot as the Ass1 \(t=1\) interior (\(\|I\|=8\), \(\alpha=5\)), where Conjecture A/B(\(t=1\)) bans the *blocker profile* \((5,4,4,4)\) but **allows** nonblocker slack-\(5\) shapes. T8 does not by itself promote those \(8\)-sets into blockers. No ban deduced here.

---

## 3) Cross-comparison and Phase X implications

| Feature | T7 (residue 2 + deg-1) | T8 (residue 1, all \(v\)) |
|---|---|---|
| Tight \(9k\)-sets | **two** (partners of the leaf) | **every** \(H-v\) (\(n\) of them) |
| Slack-\(5\) cores on \(9k-1\) | one distinguished \(I=V\setminus\{x,y,z\}\) | every pair-deletion |
| Extra structure | Ass1 blocker profile on \(H-x\) (stronger) | no boundary profile forced |
| Kills the ambient CE class? | no (`INCOMPLETE`) | no (`INCOMPLETE`) |

**Program note.** T7 motivates studying *pairs* of overlapping tight sets that differ by a single vertex (the unmatched partner). T8 forces a *Steiner-like* cover of the vertex set by tight hypergraphs. Assignment 3 (structural theory of tight sets) and Assignment 4 (two overlapping tight cores + \(y\)-link matching) are the correct next attacks; neither T7 nor T8 is itself a finished ban.

---

## 4) OL-46/47 preservation checklist

| Preserved claim | Status left untouched |
|---|---|
| T5: no deg-1 off residue \(2\) | `ESTABLISHED` |
| Ass1 forward equivalence | `ESTABLISHED` |
| Conjecture A / B(\(t=1\)); no deg-1 at \(n=11\) | `ESTABLISHED` |
| Multi-pair Lemmas A/B; Conjecture B for \(t\ge 2\) in min CE | `INCOMPLETE` / Step-1 `REFUTED` |
| Full \(\delta\ge 2\) in every size-minimal CE | `INCOMPLETE` |

T7/T8 audits do **not** reopen or “complete” the multi-pair gap.

---

## 5) Independence / method

- No OPL or `Erdos-757-Research` lemma files consulted for the verdicts.
- All \(g\)/slack identities verified by exact `ceil` arithmetic on this VM for \(k=1..40\).
- Logical sandwiches use only size-minimality + the audited T5 restore (for T7 upper bounds) + the trivial monotonicity \(\alpha(H-v)\le\alpha(H)\) (for T8).
- Comparison to Ass1 uses the store equivalence audit’s profile definitions; no new blocker unrealizability claimed.

---

## 6) Plain-language summary

**T7.** If a smallest counterexample at the awkward sizes has a lonely point, deleting that point together with either partner leaves a set that sits *exactly* on the \(5/9\) line (nine-times-\(k\) points, five-times-\(k\) free). Those two exact pieces overlap in everything except the two partners, and the overlap is forced to the near-miss budget (slack \(5\)). That picture is real — but it is essentially the same information the earlier “blocker” analysis already had, and it does **not** outgun that blocker profile as a weapon. Lonely points at larger awkward sizes stay open.

**T8.** At sizes one above a multiple of nine, *every* single-point deletion from a smallest counterexample lands exactly on the \(5/9\) line, and every two-point deletion lands on the slack-\(5\) near-miss line. So the whole vertex set is covered by overlapping flush pieces. That is a stiff skeleton; whether it can actually occur in an AP-hypergraph (or whether it breaks under further tight-set constraints) is not settled by this audit.
