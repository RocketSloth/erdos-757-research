---
cursor:
  subagentId: "bc-94c55e4d-0cef-55d6-b240-4aafb2b9453a"
---

# Phase X Assignment 4 — Rooted overlapping tight cores and y-link matchings

**Worker**: `bc-94c55e4d-0cef-55d6-b240-4aafb2b9453a`  
**Task**: OL-51 — two overlapping tight cores + y-link matchings; exact rooted-tight-core characterization; seek arithmetic impossibility (not from empty search).  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout **not** used. Exact integer / `Fraction` arithmetic only.  
**Preserved (OL-46/47)**: full deg-1 ban and multi-pair Conjecture B for \(t\ge 2\) remain **`INCOMPLETE`**. Lemma B Step-1 remains **`REFUTED`**. Do not claim \(\delta\ge 2\) in every size-minimal CE.

**Priors read (store only)**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-t7-t8-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase10-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-repaired-degree-one.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-conjectures.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-multipair-lemma-repair.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-arithmetic-attachment-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/essential-interior-vertex-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/general-arithmetic-realizability.md`

**Workspace lemma**: `theory/lemmas/rooted_tight_core.md` — **absent** on this VM (no research checkout). Not updated.

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| RTC.1 | Under residue-2 deg-1 hyp: \(T=H-\{x,y\}\) tight (\(\|T\|=9k\), \(\alpha=5k\)); twin \(T'=H-\{x,z\}\) likewise; \(I=T\cap T'\) slack \(5\) | **`ESTABLISHED`** (T7) |
| RTC.2 | Slack \(0\) on \(T\) ⇒ \(z\) omittable from some MIS of \(T\) | **`ESTABLISHED`** |
| RTC.3 | Essentiality of \(y,z\) in \(H-x\) ⇒ every MIS of \(T\) omitting \(z\) is incompatible with adding \(y\) | **`ESTABLISHED`** |
| RTC.4 | MISs of \(I\) = MISs of \(T\) omitting \(z\); every such set blocks both \(y\) and \(z\) | **`ESTABLISHED`** |
| RTC.5 | Opposite pairs of \(y\)-edges into \(I\) form a matching \(M_y\) (linearity); \(M_y\) stabs every MIS of \(I\) | **`ESTABLISHED`** |
| RTC.6 | Symmetrically \(M_z\) stabs every MIS of \(I\) | **`ESTABLISHED`** |
| RTC.7 | Exact rooted-tight-core characterization: Ass1 blocker ⇔ twin tight cores + essentiality ⇔ dual stabbing link-matchings | **`ESTABLISHED`** |
| RTC.8 | Necessary conditions catalog (matching, MidInj, non-extension, \(r\ge 2\), role filters, Role-M matched dual-mid ban) | **`ESTABLISHED`** (as necessary; not jointly sufficient for a ban) |
| RTC.9 | Dual stabbing + arithmetic constraints forbid Ass1 join at \(k=1\) | **`ESTABLISHED`** (via Conjecture A) |
| RTC.10 | Same package forbids Ass1 join for all \(k\ge 2\) | **`INCOMPLETE`** (OL-46/47 preserved; empty search ≠ proof) |
| RTC.11 | Rooted packaging **beats** Ass1 / T7 as killing leverage | **`REFUTED`** |
| RTC.12 | Full \(\delta\ge 2\) in every size-minimal CE | **`INCOMPLETE`** |

**Bottom line.** The rooted-tight-core / y-link-matching language is an **exact rephrase** of the Ass1 twin-core + essentiality picture (T7’s overlapping flush \(9k\)-sets plus the blocker off-diagonals). The translation to dual stabbing matchings is forced and clean. Necessary AP conditions (linearity matching, MidInj, ray/mid non-extension, forced \(r\ge 2\), role filters, and a new Role-M matched dual-mid \((4,5)\) obstruction) are recorded. Simultaneous impossibility for all \(k\) is **not** obtained: \(k=1\) is already closed by Conjecture A; \(k\ge 2\) remains the multi-pair gap. Twin tight cores do **not** outgun Ass1.

---

## 0) Notation and setup

\(g(n)=\lceil 5n/9\rceil\). Slack of an induced set with independence number \(a\) on \(m\) vertices: \(s=9a-5m\). **Tight** means \(a=5m/9\) (hence \(m\equiv 0\pmod 9\) and \(s=0\)).

\(H\) size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) CE, \(n=9k+2\), \(\alpha(H)=5k+1\), \(\deg(x)=1\) with unique edge \(\{x,y,z\}\). Write
\[
T:=H-\{x,y\}=I\cup\{z\},\qquad T':=H-\{x,z\}=I\cup\{y\},\qquad I:=V\setminus\{x,y,z\}.
\]
Ass1 / T7 (ESTABLISHED): \(\|T\|=\|T'\|=9k\), \(\alpha(T)=\alpha(T')=5k\) (slack \(0\)); \(\|I\|=9k-1\), \(\alpha(I)=5k\) (slack \(5\)); \(\alpha(H-x)=5k+1\) with both \(y,z\) **essential** in \(H-x\); interior profile \((5k,5k-1,5k-1,5k-1)\).

A **\(y\)-link** is an edge \(\{y,a,b\}\) of \(H\) with \(\{a,b\}\subset I\); its **link-pair** is \(\{a,b\}\). Write \(M_y\) for the set of all \(y\)-link-pairs (symmetrically \(M_z\)).

Certificates: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase10-rooted-tight-core.json`  
Verifier: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase10_rooted_tight_core.py`

---

## 1) From hereditary tightness to dual stabbing matchings

### 1.1 Omittability of \(z\) in \(T\) — `ESTABLISHED` (RTC.2)

\(T\) has slack \(0\). An essential vertex of \(T\) would drop slack by \(4\) to \(s'=-4<0\), contradicting hereditary \(\alpha\ge g\) on \(T\) minus that vertex (Phase VI essential-interior audit; same identity as the essential-neighbor second proof). Hence some MIS \(S\) of \(T\) omits \(z\).

### 1.2 Incompatibility with \(y\) — `ESTABLISHED` (RTC.3)

Let \(S\) be any MIS of \(T\) with \(z\notin S\). Then \(S\subseteq I\) and \(\|S\|=5k\). If \(S\cup\{y\}\) were independent in \(H-x\), it would be a size-\((5k+1)\) independent set of \(H-x\) omitting \(z\), contradicting essentiality of \(z\). Therefore some edge through \(y\) meets \(S\) in two vertices: a \(y\)-link-pair \(P\subseteq S\).

### 1.3 Identification with MISs of \(I\) — `ESTABLISHED` (RTC.4)

Since \(\alpha(T)=\alpha(I)=5k\), no MIS of \(I\) can be extended by \(z\) (else \(\alpha(T)\ge 5k+1\)). Thus every MIS of \(I\) is a MIS of \(T\) omitting \(z\), and conversely. Combined with §1.2 and the symmetric argument for \(z\)-links: **every MIS of \(I\) contains some pair from \(M_y\) and some pair from \(M_z\)**.

(This recovers residue-2 geometry §3.4 universal blocking, phrased through the tight core \(T\).)

### 1.4 Linearity ⇒ matching — `ESTABLISHED` (RTC.5–RTC.6)

Edges through a fixed vertex share only that vertex (linearity of \(H(A)\), Ma–Tang / store Cor D1). Hence the link-pairs in \(M_y\) are pairwise disjoint: \(M_y\) is a **matching** in \(I\). It **stabs** every MIS of \(I\). Symmetrically for \(M_z\).

Write \(r_y:=\|M_y\|\), \(r_z:=\|M_z\|\). Both are \(\ge 1\) (partners have deg \(\ge 2\) in \(H\), and universal blocking forces at least one interior edge each).

---

## 2) Exact rooted-tight-core characterization — `ESTABLISHED` (RTC.7)

### 2.1 Definition

A **rooted overlapping tight-core pair** at scale \(k\ge 1\) is a triple \((I,y,z)\) of distinct data (\(y\neq z\), \(y,z\notin I\)) in a \(3\)-uniform AP-hypergraph such that:

1. \(\|I\|=9k-1\), \(\alpha(I)=5k\);
2. \(T_z:=I\cup\{z\}\) and \(T_y:=I\cup\{y\}\) are both **tight**: \(\alpha(T_z)=\alpha(T_y)=5k\);
3. Writing \(G:=I\cup\{y,z\}\), one has \(\alpha(G)=5k+1\) and both \(y,z\) are essential in \(G\).

The **root** of \(T_z\) is \(z\) (omittable in \(T_z\), but every \(z\)-omitting MIS of \(T_z\) is \(y\)-blocked). Symmetrically \(y\) roots \(T_y\).

### 2.2 Equivalence theorem

**Theorem.** For \(\|I\|=9k-1\) and vertices \(y\neq z\) outside \(I\), the following are equivalent:

| Label | Statement |
|---|---|
| (A) | Ass1 blocker: interior profile of \(G=I\cup\{y,z\}\) is \((5k,5k-1,5k-1,5k-1)\) with \(\alpha(G)=5k+1\) |
| (B) | Rooted overlapping tight-core pair \((I,y,z)\) as in §2.1 |
| (C) | \(\alpha(I)=5k\), \(\alpha(G)=5k+1\), and both matchings \(M_y,M_z\) stab every MIS of \(I\) |

*Proof sketch.*  
(A)⇒(B): T7 sandwiches give tightness of \(T_y,T_z\); Ass1 supplies essentiality and \(\alpha(G)=5k+1\).  
(B)⇒(C): §1.1–1.4 (omittability from slack \(0\); incompatibility from essentiality; matching from linearity).  
(C)⇒(A): Stabbing by \(M_y\) ⇒ no MIS of \(I\) is compatible with \(y\) alone ⇒ \(b\le 5k-1\); symmetrically \(c\le 5k-1\). With \(\alpha(G)=5k+1\) and \(a=5k\), the four-state max forces \(d=5k-1\) and \(b=c=5k-1\) exactly as in the Ass1 equivalence audit §2.2. ∎

**Corollary (leverage).** The rooted / y-link packaging is **not** a stronger invariant than Ass1. Combined with T7.4 (`REFUTED` as stronger-than-Ass1 leverage): RTC.11 **`REFUTED`**.

---

## 3) Necessary conditions (user Ass4 catalog) — `ESTABLISHED` as necessary (RTC.8)

These are forced by (C) + \((4,5)\) / linearity / MidInj / attachment roles. Satisfying them does **not** prove a CE exists; violating any forbids that subconfiguration.

| # | Condition | Source | Status |
|---|---|---|---|
| N1 | \(M_y\), \(M_z\) are matchings in \(I\) | linearity | `ESTABLISHED` |
| N2 | Both stab every MIS of \(I\) | §1 | `ESTABLISHED` |
| N3 | MidInj: \(\le 1\) mid-edge at \(y\) (resp. \(z\)) | weak Sidon (two mid-pairs share sum \(2y\)) | `ESTABLISHED` |
| N4 | Link-pairs are **not** contained in any edge of \(H[I]\) | ray / mid-pair non-extension (Conjecture A toolkit) | `ESTABLISHED` |
| N5 | \(r_y,r_z\ge 2\) in a size-minimal CE | single-pair tax: \(r=1\) ⇒ \(\alpha(I\setminus P)\le 5k-2<g(9k-3)=5k-1\) | `ESTABLISHED` |
| N6 | \(2r_y\le 9k-1\) (and same for \(r_z\)) | matching packing | `ESTABLISHED` |
| N7 | Leaf attachment uses exactly one of roles M / \(R_y\) / \(R_z\) with that role’s N&S | Ass2 trichotomy | `ESTABLISHED` |
| N8 | Role \(R_y\) ⇒ every \(y\)-link has \(y\) as **endpoint** (no mid-at-\(y\) blocker edge) | Ass2 CE partner corollary | `ESTABLISHED` |
| N9 | **Role M + matched dual mid**: if \(y=0,z=2,x=1\) and mid-pairs \(\{-a,a\}\) at \(y\) and \(\{2-a,2+a\}\) at \(z\), then \(\{-a,a,2-a,2+a\}\) has \(\le 4\) distances ⇒ not \((4,5)\) | algebraic 4-diff count (certificate) | `ESTABLISHED` |
| N10 | Unequal-radius dual mids under Role M are **not** killed by N9 alone | explicit Fraction witnesses with \(\ge 5\) diffs | `ESTABLISHED` (as non-ban) |

**Single-pair arithmetic (N5).** For all \(k\in[1,40]\): \(g(9k-3)=5k-1\) and the stabbed residual upper bound is \(5k-2\), gap exactly \(1\). Same identity as Ass5/Ass1 single-pair half of Conjecture B.

**Role-M matched dual-mid (N9).** For every tested nonzero rational \(a\), the four-set has \(\le 4\) distinct pairwise distances (algebraically the diff set is \(\{2\|a\|,\,2,\,2+2\|a\|,\,\|2-2\|a\|\|\}\)). This forbids one concrete overlapping-mid configuration under Role M; it does **not** forbid all dual matchings.

---

## 4) Seeking simultaneous impossibility — honest split

### 4.1 \(k=1\) — `ESTABLISHED` (RTC.9)

At \(\|I\|=8\), \(\alpha(I)=5\), Conjecture A (Phase IX, ESTABLISHED) says no concurrent stabbing matching of MIS exists at all. Hence (C) is impossible, so no Ass1 blocker / rooted tight-core pair exists at \(k=1\). Residue-2 deg-1 at \(n=11\) remains banned via Ass1+A/B(\(t=1\)).

### 4.2 \(k\ge 2\) multi-pair — `INCOMPLETE` (RTC.10)

N5 forces \(r_y,r_z\ge 2\). Closing the configuration then requires a multi-pair concurrent-stab obstruction at \(\|I\|=9k-1\ge 17\). That is exactly the OL-46/47 gap:

- Lemma A hard half: **`INCOMPLETE`** / **`CANDIDATE`**
- Lemma B Step-1: **`REFUTED`**
- Multi-pair Conjecture B in min CE: **`INCOMPLETE`**

The twin-tight-core viewpoint (§2) does not supply a new reduction that bypasses those lemmas: by RTC.7 it is equivalent to Ass1.

**Method ban.** No unrealizability claim for \(k\ge 2\) is drawn from empty computational search. Certificate searches that return zero samples are recorded only as orientation, never as proof.

### 4.3 What *was* newly ruled out without search

| Subconfiguration | Verdict |
|---|---|
| Role M + reflection-matched mid-at-\(y\) and mid-at-\(z\) | **`ESTABLISHED`** forbidden (N9) |
| \(r_y=1\) or \(r_z=1\) in min CE | **`ESTABLISHED`** forbidden (N5) |
| Two mid-edges at the same boundary vertex | **`ESTABLISHED`** forbidden (N3) |
| Full dual \(r\ge 2\) stabbing at \(k\ge 2\) | **`INCOMPLETE`** |

### 4.4 Full \(\delta\ge 2\) — `INCOMPLETE` (RTC.12)

Preserved. T5 closes all residues except \(2\); \(n=11\) closed; \(k\ge 2\) needs multi-pair B or another kill.

---

## 5) Relation to T7 / Ass1 / Phase IX Ass4

| Thread | Relation |
|---|---|
| T7 twin tight cores | RTC.1 is T7; Ass4 adds essentiality → dual stabbing matchings |
| Ass1 blocker profile | Equivalent to rooted characterization (RTC.7) |
| Phase IX Ass4 (multi-leaf delete-5/restore-3) | **Different** Ass4: bridge \(w\) among matching leaves. Do not conflate |
| Conjecture A/B | \(k=1\) kill reused; multi-pair gap reused (not reopened as established) |
| Ass2 roles | Supply N7–N9 filters on top of the matching picture |

---

## 6) OL-46/47 preservation checklist

| Preserved claim | Status left untouched |
|---|---|
| T5: no deg-1 off residue \(2\) | `ESTABLISHED` |
| Ass1 forward equivalence | `ESTABLISHED` |
| Conjecture A / B(\(t=1\)); no deg-1 at \(n=11\) | `ESTABLISHED` |
| Multi-pair Lemmas A/B; Conjecture B for \(t\ge 2\) in min CE | `INCOMPLETE` / Step-1 `REFUTED` |
| Full \(\delta\ge 2\) in every size-minimal CE | `INCOMPLETE` |

---

## 7) Independence / method

- No OPL or `Erdos-757-Research` lemma files consulted for verdicts.
- All \(g\)/slack/single-pair identities verified exactly for \(k=1..40\).
- Role-M matched dual-mid ban: exact `Fraction` 4-diff algebra + sampled confirmation.
- Logical sandwiches use only T7, Ass1 essentiality, linearity, MidInj/WS, and hereditary slack-\(0\) omittability.
- Workspace path `theory/lemmas/rooted_tight_core.md` absent — no file written there.

---

## 8) Plain-language summary

After deleting a lonely point with one partner, what remains sits exactly on the \(5/9\) line — a flush “tight core.” The leftover partner can be left out of some largest free set in that core, but every such free set is blocked from accepting the *other* partner by an arithmetic triple. Those blocking triples’ opposite pairs form a matching that hits every largest free set in the overlap. The same happens with the partners swapped. So a residue-2 lonely point is exactly the same picture as two overlapping flush cores whose external partners each stab the overlap by a matching of link-pairs.

That translation is exact — it is the Ass1 blocker in different clothes, not a stronger weapon. The matchings must have at least two pairs each in a smallest counterexample; they obey midpoint and distance constraints; one special “mirrored midpoints under the middle-leaf role” pattern is arithmetically impossible. Forbidding *all* such dual matchings at larger sizes is still the same open multi-pair problem as before. Empty computer searches were not used as proofs.

---

## 9) Files

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-rooted-tight-core-audit.md` | This audit |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase10-session-report.md` | User-facing Ass4 verdict (appended) |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase10-rooted-tight-core.json` | Exact identity + N9 certificate |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase10_rooted_tight_core.py` | Re-runnable verifier |
