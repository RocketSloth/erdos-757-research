# Phase X — Tight Sets and Exact-Equality Structures

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Project:** OP-Labs / Erdős #757 independent research

This file collects all Phase X user-facing responses. OL-46/OL-47 multi-pair gaps stay **preserved** (full deg-1 ban not established).

---

## Layman’s summary (start here)

Think of the \(5/9\) ceiling as a fuel budget. A *tight* set burns every last drop: independence number exactly \(5/9\) of its size (so size must be a multiple of 9). Phase IX tried to kill leftover lonely points with a general “multi-pair” inequality that did not hold. Phase X switches tools: look at the exact-equality pieces you get by deleting a lonely point with one partner. Those pieces sit flush on the \(5/9\) line, and overlapping flush pieces may constrain arithmetic harder than a generic blocker profile.

We start by auditing two candidate claims (T7/T8), then hunting whether any known construction actually contains a tight subset.

### Workspace scaffolds created (Phase X)

In the `/agent/Erdos-757-Research/` workspace, Phase X scaffolds are now in place (all **CANDIDATE/INCOMPLETE** until audits land):

- `theory/lemmas/tight_set_structure.md`
- `theory/lemmas/rooted_tight_core.md`
- `theory/conjectures/strict_five_ninths.md`

---

## Preserved Phase IX statuses (do not reopen)

| Claim | Status |
|---|---|
| T5: no deg-1 when \(n\not\equiv 2\pmod 9\) | **ESTABLISHED** |
| Ass1 forward: residue-2 deg-1 ⇔ slack-5 blocker ⨝ 3-pt nonblocker | **ESTABLISHED** |
| Conjecture A / B(\(t=1\)): no Ass1 blocker at \(n=11\) | **ESTABLISHED** |
| Multi-pair Lemmas A/B; full Conjecture B for \(t\ge 2\); full \(\delta\ge 2\) ban | **INCOMPLETE** / Step-1 **REFUTED** (OL-46/47) |

---

## Assignment roadmap

| Ass | Topic | Status |
|---|---|---|
| 1 | Audit T7 (two tight cores from deg-1 at \(n\equiv 2\)) | **audited** |
| 2 | Audit T8 (every \(H-v\) tight when \(n\equiv 1\)) | **audited** |
| 3 | Structural theory of tight sets | **audited** |
| 4 | Two overlapping tight cores + y-link matching | **audited** |
| 5 | Search for actual tight sets (sizes 9,18,27,…) | **done** — none found in searched families |
| 6 | Strengthened conjecture \(9\alpha>5n\) | **done** — open/candidate; unrefuted; true at \(n=9\) |
| 7 | Broader program (~half effort: self-similar, realizability, separators) | ongoing |

---

## Phase X effort split (guidance)

- ~50%: tight sets / tight cores (T7/T8; overlap rigidity; existence/nonexistence of tight induced subinstances).
- ~50%: Ass7 broader work:
  - self-similar `(4,5)` for all \(K\) packaging (currently only bounded checks),
  - arithmetic realizability constraints,
  - low-slack nonblocker / two-separator profiles.

As Phase X audits land under `internal/phase10-*.md`, we will incorporate their verdicts here and promote/demote statuses accordingly.

## Formal kickoff — Candidate T7 (under audit)

\(H\) size-min CE, \(n=9k+2\), \(\alpha=5k+1\), deg-1 \(x\) with edge \(\{x,y,z\}\).

Claim: \(\alpha(H-\{x,y\})=\alpha(H-\{x,z\})=5k\) on \(9k\) vertices (exact \(5/9\)). Intersection has \(9k-1\) verts, \(\alpha=5k\), slack 5.

**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-t7-t8-audit.md` (see Ass 1–2 verdict below).

## Formal kickoff — Candidate T8 (under audit)

\(H\) size-min CE, \(n=9k+1\), \(\alpha=5k\). Claim: for every vertex \(v\), \(\alpha(H-v)=5k\) (exact equality on \(9k\) verts).

---

*Coordinator note: append audit verdicts and later assignment results below.*

---

## Ass5 — Tight-set search (OL-49)

**Verdict:** no exact-tight induced subset (\(9\alpha=5|T|\)) found in Ma–Tang \(A_{\mathrm{base}}\), self-similar \(S_K\), structured layer splices, or targeted midpoint probes at \(|T|\in\{9,18,27,36\}\) (bonus \(54\)). Near-full \(S_K\) delete-2 windows sit at slack \(9\), never \(0\). Size \(9\) is independently impossible (Henning–Yeo ⇒ \(\alpha\ge 6\)). Empty search ≠ impossibility for \(k\ge 2\).

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-tight-set-search.md`  
**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase10-tight-set-search.json`  
**Script:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/search_phase10_tight_sets.py`

### Layman

A tight piece burns the whole \(5/9\) fuel budget. We looked inside every standard construction and several structured splices at sizes 9, 18, 27, 36. Nothing was flush on the line — the closest pieces still had one free point to spare. At nine points a short counting argument already forbids tightness entirely.

### Formal highlights

- Targets: \(|T|=9k\), \(\alpha=5k\). Order: Ma–Tang → \(O+\varphi\) → extremals → targeted realizability; no large unrestricted random.
- \(O\)/\(A_{\mathrm{base}}\)/\(S_1\) size-9 enums: min \(\alpha=6\).
- \(S_1,S_2,S_3\) delete-2 → sizes 18,27,36: min \(\alpha=11,16,21\) (slack \(9\)).
- Nonadjacent layer \(9+9\): \(\alpha\ge 12\) by additivity.

---

## Ass6 — Strengthened conjecture \(9\alpha>5n\) (OL-49)

**Verdict:** `OPEN` / `CANDIDATE`. Equivalent to ordinary \(5/9\) plus “no exact-tight \(9k\)-set.” True at \(n=9\) (`ESTABLISHED`). Not refuted by self-similar, Ma–Tang, or Ass5. Do **not** assume in T7/T8. Induction on \(h=\lfloor 5n/9\rfloor+1\) makes residue \(0\) a *new* jump class (CE landscape grows).

**Detail:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-strict-five-ninths.md`

### Layman

The upgrade says you never land exactly on five-ninths — only sizes that are multiples of nine could tell the two versions apart. Nine-point sets already clear the upgrade. Bigger multiples of nine are unsettled; nothing in the known examples breaks it, and nothing proves it.

### Formal highlights

- \(h(n)=g(n)\) unless \(n\equiv 0\pmod 9\), where \(h=g+1\).
- Prop A: HY + \(m\le n-2\) ⇒ no tight 9-set.
- Prop B: same HY package does **not** yield \(h\) at \(18,27,36,\ldots\).
- Pros of \(h\)-induction: would vacate T7/T8 cores. Cons: stronger, possibly false; residue-0 becomes admissible for minimal CEs to the strengthening.

---

## Assignments 1–2 audit verdict — T7 and T8 (2026-12-02, America/Chicago)

**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-t7-t8-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-t7-t8-audit.md)  
**Independence:** no Erdos-757-Research / OPL checkout. Exact arithmetic.  
**Preserved:** OL-46/47 — full deg-1 ban and multi-pair B for \(t\ge 2\) stay **INCOMPLETE**.

### Layman’s summary

**T7.** At awkward sizes, if a lonely point exists, deleting it with either partner leaves a set glued exactly to the \(5/9\) line. Those two flush pieces overlap in a slack-\(5\) core. The arithmetic is forced — but it is the same information the Ass1 blocker already encodes (actually a *weaker* fragment). Twin tight cores do **not** outgun the blocker profile as a weapon; residue-2 lonely points for \(n=20,29,\ldots\) stay open.

**T8.** One size above a multiple of nine, every single-vertex deletion from a smallest counterexample lands exactly on the \(5/9\) line, and every two-vertex deletion lands on the slack-\(5\) near-miss line. The whole vertex set is covered by overlapping flush pieces. That skeleton is real and stiff; whether it can occur (or breaks under further tight-set constraints) is not settled here.

### Verdict table — T7

| Claim | Status |
|---|---|
| \(\alpha(H-\{x,y\})=\alpha(H-\{x,z\})=5k\) on \(9k\) verts (slack \(0\)) | **ESTABLISHED** |
| Intersection \(\|I\|=9k-1\), \(\alpha(I)=5k\), slack \(5\) | **ESTABLISHED** |
| Two overlapping exact-equality induced subhypergraphs under deg-1 hyp | **ESTABLISHED** |
| Twin cores **beat** Ass1 / generic blocker-profile leverage | **REFUTED** |
| T7 finishes residue-2 deg-1 / full \(\delta\ge 2\) | **INCOMPLETE** |

### Verdict table — T8

| Claim | Status |
|---|---|
| For every \(v\): \(\alpha(H-v)=5k\) on \(9k\) verts (tight) | **ESTABLISHED** |
| Every pair: \(\alpha(H-\{v,w\})=5k\) on \(9k-1\) verts, slack \(5\) | **ESTABLISHED** |
| No essential vertex in a residue-1 size-min CE | **ESTABLISHED** |
| Overlapping-tight family forbids residue-1 CE | **INCOMPLETE** |

### Formal highlights

- **T7 sandwich.** Lower: minimality ⇒ \(\alpha(H-\{x,y\})\ge g(9k)=5k\). Upper: T5 restore of \(x\) ⇒ \(\alpha\le\alpha(H)-1=5k\). Intersection pinned by the same two bounds on \(I\subset H-\{x,y\}\).
- **T7 vs Ass1.** Twin cores give \(a=5k\) and \(b,c\le 5k-1\); Ass1’s essentiality in \(H-x\) is needed for \(b=c=d=5k-1\) and \(\alpha(H-x)=5k+1\). Residue-2 geometry §3.3 already had the slack-\(0\) one-partner deletion.
- **T8 sandwich.** \(\alpha(H-v)\le\alpha(H)=5k\) and \(\alpha(H-v)\ge g(9k)=5k\), for every \(v\). Pair deletions likewise pin to slack \(5\). Triple deletions only narrow to \(\{5k-1,5k\}\) — not forced.

### Relation update

| Thread | Status |
|---|---|
| T7 numerical claims | **ESTABLISHED** |
| T7 as stronger-than-Ass1 leverage | **REFUTED** |
| T8 every-\(H-v\)-tight + pair slack-5 | **ESTABLISHED** |
| Tight-set contradiction from T7/T8 alone | **INCOMPLETE** |
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **INCOMPLETE** (OL-46/47 preserved) |

---

## Assignment 3 — Structural theory of tight sets (2026-12-02, America/Chicago)

**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-tight-set-structure-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-tight-set-structure-audit.md)  
**Independence:** no Erdos-757-Research / OPL checkout. Exact arithmetic.  
**Preserved:** OL-46/47 — full deg-1 ban and multi-pair B for \(t\ge 2\) stay **INCOMPLETE**. Deg-1 inside hereditary-tight sets is **not** banned.  
**Workspace lemma:** `theory/lemmas/tight_set_structure.md` absent on this VM — not updated.

### Layman’s summary

A *tight* piece sits exactly on the \(5/9\) fuel line (size a multiple of nine). When it also inherits “every smaller subset meets the ceiling” — as every proper induced subset of a smallest counterexample does — a rigid checklist locks in: delete any one point and the independence number stays put; delete \(r\) points and you lose at most \(\lfloor 5r/9\rfloor\); no isolates; every component is itself tight; and any legal delete-partners / restore-leaves move must have nonpositive tax \(4\lvert R\rvert-5\lvert D\rvert\). That tax rule kills two-leaf pendants and shared-hub double leaves, but **not** ordinary lonely points (tax \(-1\)). Mixed one-point gluings and whether any concrete tight \((4,5)\) example exists stay open.

### Verdict table — hereditary-tight core

| Claim | Status |
|---|---|
| \(\lvert T\rvert\equiv 0\pmod 9\) | **ESTABLISHED** (also arbitrary tight) |
| Every vertex omitted from some MIS; \(\alpha(T-v)=\alpha(T)\) | **ESTABLISHED** |
| \(r\)-deletion drops \(\alpha\) by \(\le\lfloor 5r/9\rfloor\) (sharp) | **ESTABLISHED** |
| No isolate; components tight; \((R,D)\) budget \(\le 0\) | **ESTABLISHED** |
| Deg-1 banned in hereditary-tight | **REFUTED** as forced ban |
| Two-leaf pendant / T6 shared-hub banned | **ESTABLISHED** |
| Pure 1-separators (all \(b=a\) or all \(b<a\)) banned | **ESTABLISHED** |
| Mixed 1-separators / Berge cuts / deg-2 ban / existence | **INCOMPLETE** |

### Formal highlights

- Hereditary \(g\) is load-bearing: arbitrary tight only forces \(\lvert T\rvert\equiv 0\pmod 9\); the rest of the package needs heredity (automatic for induced tight subsets of a size-min CE).
- With \(S(T)=0\), every justified \((R,D)\) satisfies \(4r-5d\le 0\); T5’s \((1,1)\) budget \(-1\) survives; budgets \(+3,+4\) die.
- Deletion identity \(5k-g(9k-r)=\lfloor 5r/9\rfloor\) makes the floor drop bound sharp whenever the remainder meets \(g\).
- Mixed 1-separator ceil-equality profiles exist (e.g. \((m_1,m_2)=(8,9)\) at \(n=18\)); not a full separator ban.

### Relation update

| Thread | Status |
|---|---|
| Hereditary-tight core HT.1–HT.7 | **ESTABLISHED** |
| Deg-1 inside hereditary-tight | **not banned** (OL-46/47 preserved) |
| Tight-set existence / mixed separators | **INCOMPLETE** |
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **INCOMPLETE** (OL-46/47 preserved) |

---

## Assignment 4 — Rooted overlapping tight cores + y-link matchings (2026-12-02, America/Chicago)

**Detail:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-rooted-tight-core-audit.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-rooted-tight-core-audit.md)  
**Certificate:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase10-rooted-tight-core.json](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase10-rooted-tight-core.json)  
**Independence:** no Erdos-757-Research / OPL checkout. Exact arithmetic.  
**Preserved:** OL-46/47 — full deg-1 ban and multi-pair B for \(t\ge 2\) stay **INCOMPLETE**.  
**Workspace lemma:** `theory/lemmas/rooted_tight_core.md` absent on this VM — not updated.

### Layman’s summary

Delete a lonely point with one partner and you get a flush \(5/9\) piece (a tight core). The leftover partner can be skipped in some largest free set inside that piece — but every such free set is blocked from taking the *other* partner by an arithmetic triple. Those blocking triples’ opposite pairs form a matching that hits every largest free set in the overlap; swap the partners and you get a second matching. So a residue-2 lonely point is exactly two overlapping flush cores whose external partners each stab the overlap by a link-matching.

That picture is real and exact — it is the Ass1 blocker rewritten, not a stronger weapon. Each matching needs at least two pairs in a smallest counterexample; midpoint and distance rules apply; one mirrored dual-midpoint pattern under the middle-leaf role is arithmetically impossible. Forbidding *all* dual matchings at larger sizes is still the open multi-pair problem. Empty searches were not used as proofs.

### Verdict table

| Claim | Status |
|---|---|
| \(T=H-\{x,y\}\) and twin \(T'\) tight; intersection slack \(5\) | **ESTABLISHED** (T7) |
| Slack \(0\) ⇒ root partner omittable from some MIS of \(T\) | **ESTABLISHED** |
| Essentiality ⇒ every such MIS incompatible with the other partner | **ESTABLISHED** |
| Opposite pairs of partner-edges form a matching that stabs every MIS of \(I\) | **ESTABLISHED** |
| Rooted-tight-core characterization ⇔ Ass1 blocker ⇔ dual stabbing matchings | **ESTABLISHED** |
| Necessary-condition catalog (matching, MidInj, \(r\ge 2\), roles, Role-M matched dual-mid ban) | **ESTABLISHED** (necessary only) |
| Dual stabbing forbids Ass1 join at \(k=1\) | **ESTABLISHED** (via Conjecture A) |
| Same forbids Ass1 join for all \(k\ge 2\) | **INCOMPLETE** (OL-46/47; empty search ≠ proof) |
| Rooted packaging beats Ass1 / T7 as leverage | **REFUTED** |
| Full \(\delta\ge 2\) | **INCOMPLETE** |

### Formal highlights

- **Omittability.** Slack \(0\) on \(T\) forbids essential vertices (\(s'=s-4=-4\)), so some MIS of \(T\) omits \(z\).
- **Incompatibility.** Any MIS of \(T\) omitting \(z\) lies in \(I\) at size \(5k\); adding \(y\) would give a max set of \(H-x\) omitting \(z\), contradicting essentiality. Hence a \(y\)-link-pair sits inside every such set.
- **Matching.** Linearity ⇒ opposite pairs of edges through \(y\) are disjoint; they stab every MIS of \(I\) (and MISs of \(I\) coincide with MISs of \(T\) omitting \(z\), since \(\alpha(T)=\alpha(I)\)). Symmetrically for \(z\).
- **Equivalence.** Ass1 profile \((5k,5k-1,5k-1,5k-1)\) ⇔ rooted overlapping tight-core pair \((I,y,z)\) ⇔ dual stabbing matchings \(M_y,M_z\) with \(\alpha(I\cup\{y,z\})=5k+1\).
- **Forced \(r\ge 2\).** Unique cover pair ⇒ \(\alpha(I\setminus P)\le 5k-2<g(9k-3)=5k-1\) in a min CE.
- **Role-M matched dual-mid.** Under \(y=0,z=2,x=1\), mid-pairs \(\{-a,a\}\) and \(\{2-a,2+a\}\) yield a \(4\)-set with \(\le 4\) distances — forbidden in a \((4,5)\)-set. Unequal radii are not killed by this test alone.
- **Impossibility split.** \(k=1\) closed by Conjecture A; \(k\ge 2\) multi-pair remains the OL-46/47 gap. Twin cores do not bypass it.

### Relation update

| Thread | Status |
|---|---|
| Rooted / y-link translation of Ass1+T7 | **ESTABLISHED** |
| Exact characterization (Ass1 ⇔ rooted ⇔ dual matchings) | **ESTABLISHED** |
| Stronger-than-Ass1 leverage | **REFUTED** |
| \(k=1\) Ass1 unrealizability via dual stabbing | **ESTABLISHED** |
| \(k\ge 2\) simultaneous arithmetic ban | **INCOMPLETE** |
| Full \(\delta\ge 2\) / multi-pair B (\(t\ge 2\)) | **INCOMPLETE** (OL-46/47 preserved) |
