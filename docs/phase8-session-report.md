# Phase VIII — Repaired Degree-One Reduction (session report)

**Audience:** Rocket Sloth  
**Date:** 2026-12-02 (America/Chicago)  
**Project:** OP-Labs / Erdős #757 independent research

This file collects the user-facing responses and research status for Phase VIII.

---

## Layman’s summary (start here)

We previously tried to ban “degree-one” vertices (a point that sits in only one 3-term AP). That first proof had a real bug: it deleted two points and then pretended to gain an extra free seat that wasn’t actually free. An independent audit correctly **refuted** that argument. That refutation stays on the record.

Phase VIII’s **repaired deletion** is now audited and **established** (except at residue 2):

1. Take the lonely point \(x\) and **one** of its two partners \(y\).
2. Delete \(\{x,y\}\).
3. Take a best AP-free set in what’s left.
4. Put \(x\) back. With \(y\) gone, \(x\)’s unique AP cannot complete, so \(x\) is safe to add.

That gives one guaranteed extra point. For sizes whose remainder mod 9 is \(1,4,6,8\), that extra point reaches the \(5/9\) ceiling and contradicts “counterexample.” Residue \(2\) still only reaches the near-miss value, so deg-1 remains open there under this move alone.

A second proof via essential neighbors is likewise **established** off residue 2. Two leaf-edges that share a hub are **banned on every** surviving residue, including 2.

---

## Audit verdicts (ESTABLISHED / REFUTED)

| Claim | Status |
|---|---|
| Original deg-1 proof (delete \(\{y,z\}\), claim \(+1\)) | **REFUTED** (preserved) |
| Repaired **T5** (delete \(\{x,y\}\), restore \(x\)): no deg-1 when \(n\not\equiv 2\pmod 9\) | **ESTABLISHED** |
| Deg-1 ban when \(n\equiv 2\pmod 9\) via T5 / essential neighbors | **INCOMPLETE** (open) |
| Essential-neighbor second proof (off residue 2) | **ESTABLISHED** |
| **T6**: intersecting leaf edges (shared hub) forbidden on all CE residues | **ESTABLISHED** |

Evidence (audit): repaired \(+1\) held in 14697/14697 linear leaf instances (\(n\le 7\)); old \(+1\) failed 6660 times; essential-neighbor claim held in 6087 \(\alpha\)-equal cases.

Full write-ups (project store):

- User summary: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase8-repaired-degree-one.md`
- Audit: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/repaired-deg1-t5-t6-audit.md`

---

## Formal statements

### Background

- \(g(n)=\lceil 5n/9\rceil\).
- \(H=H(A)\) is a **size-minimal counterexample**: \(\alpha(H)=g(n)-1\), and every proper nonempty induced AP-subhypergraph obeys the bound.
- Surviving residues for minimal CEs: \(n\bmod 9\in\{1,2,4,6,8\}\).

### Historical note (must remain)

**Original deg-1 argument (delete both \(y\) and \(z\), then claim \(\alpha\ge\alpha(H')+1\)):** **REFUTED**  
See `/cursor/stores/self/internal/deg1-n-not-2-audit.md`.

### Theorem T5 (repaired deg-1) — ESTABLISHED

Let \(x\) have unique edge \(\{x,y,z\}\). Let \(H'=H-\{x,y\}\). Then
\[
\alpha(H)\ge\alpha(H')+1\ge g(n-2)+1.
\]
If \(n\not\equiv 2\pmod 9\), then \(g(n-2)+1=g(n)\), contradiction.

**Conclusion:** a size-minimal CE has \(\delta(H)\ge 2\) unless \(n\equiv 2\pmod 9\).

### Second proof (essential neighbors) — ESTABLISHED off residue 2

If deg-1 \(x\) exists, then \(\alpha(H-x)=a=\alpha(H)\), and both \(y,z\) are essential in \(H-x\). Slack of \(H-x\) is \(0,4,3,2,1\) for residues \(1,2,4,6,8\). Essential vertices are impossible for slack \(0\)–\(3\), recovering the same ban off residue \(2\). Residue 2 (slack 4) remains open.

### Theorem T6 (intersecting leaf edges) — ESTABLISHED

Distinct deg-1 vertices with edges \(\{x,v,y\}\) and \(\{w,v,z\}\) sharing \(v\): delete \(\{x,w,v\}\), restore \(x,w\) to get \(\alpha(H)\ge g(n-3)+2=g(n)\) on residues \(\{1,2,4,6,8\}\).

---

## Relation to other Phase work

| Thread | Status |
|---|---|
| Edge-supported 1-separator ban | ESTABLISHED (audited) |
| Two-separator T1–T4 | ESTABLISHED (audited) |
| Boundary-cover / deletion inequalities | ESTABLISHED (audited) |
| Essential interior for nonblocker slack \(\le3\) | ESTABLISHED (audited) |
| Original deg-1 ban | REFUTED |
| Repaired deg-1 T5 | **ESTABLISHED** (\(n\not\equiv 2\)) |
| Essential-neighbor second proof | **ESTABLISHED** (\(n\not\equiv 2\)) |
| Intersecting leaf edges T6 | **ESTABLISHED** (all residues) |
| Residue-2 leaf structures | OPEN → partially classified (see Residue-2 section) |
| 3-point nonblocker join arithmetic | OPEN |

---

## Next steps

1. Promote T5/T6 to ESTABLISHED in workspace lemmas (toolkit).
2. Attack residue-2 blocking-pair / delete-5·restore-3 geometry (deg-1 ban still open at residue 2).
3. Resume Phase VII arithmetic join / nonblocker compatibility.

---

## Append: workspace packaging (superseded)

Toolkit earlier recorded T5/T6 as CANDIDATE pending audit. Audit has now landed; statuses above supersede that packaging note.

---

## Residue-2 deg-1 geometry (Assignment 4)

**Date:** 2026-12-02 (America/Chicago)  
**Detail audit:** [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md)

Prior ESTABLISHED / REFUTED verdicts above are **not** reopened.

### Layman’s summary

At the awkward sizes \(n\equiv 2\pmod 9\), lonely (deg-1) points are still not ruled out. After the shared-hub ban (T6), any such lonely points must sit on **completely separate** triples — a matching of leaf-edges, each with exactly one lonely endpoint.

Taking many such lonely points at once and deleting each with one partner still falls short of the \(5/9\) ceiling (always by at least \(1\)). So “more leaves” does not finish the proof.

After deleting one lonely point, both partners are mandatory in every largest AP-free set, with tolerance budget exactly \(4\). That budget pays for one mandatory vertex and leaves a tight remainder. Deleting **both** partners does **not** break the budget — the remainder meets the ceiling exactly — but every largest AP-free set in that remainder must already block both partners via other triples. That blocking picture is the next pressure point; it has not yet produced a contradiction.

### Verdict table (Residue-2 assignment)

| Claim | Status |
|---|---|
| Surviving deg-1 configs = matching of leaf-edges (partners deg \(\ge 2\)) | **ESTABLISHED** |
| Pack-T5 / disjoint leaves force \(\alpha\ge g(n)\) at residue 2 | **REFUTED** (only reaches \(g(n)-\lceil t/9\rceil\)) |
| \(\alpha(H-\{x,y,z\})=\alpha(H-x)-1=g(n-3)\); drop-by-2 impossible | **ESTABLISHED** |
| Double-partner deletion bans deg-1 at residue 2 | **REFUTED** (as a killing argument) |
| Every max core IS blocks both partners | **ESTABLISHED** |
| Full deg-1 ban when \(n\equiv 2\pmod 9\) | **INCOMPLETE** |
| Delete-5 / restore-3 (or deg-2-partner attack) closes the gap | **CANDIDATE** / **INCOMPLETE** |

### Formal highlights

- **Classification.** Lemma 5 + T6 ⇒ leaf-edges of a residue-2 CE form a matching; each edge has one leaf; partners have deg \(\ge 2\).
- **Pack gap.** For \(n\equiv 2\pmod 9\), \(g(n)-(g(n-2t)+t)=\lceil t/9\rceil\ge 1\) (exact; verifier in store).
- **Slack-4 geometry.** \(s(H-x)=4\); both partners essential; core \(H-\{x,y,z\}\) is tight at \(g(n-3)\) with slack \(5\); essentiality does not transfer after deleting one partner; every max core IS blocks both partners.
- **Certificates.** Exact JSON under `data/certificates/residue2-*.json`; script `scripts/verify_residue2_deg1_geometry.py` (0 failures).

### Relation update

| Thread | Status |
|---|---|
| Residue-2 leaf **classification** after T6 | **ESTABLISHED** |
| Residue-2 leaf packs as a killing tool | **REFUTED** |
| Residue-2 essential core / blocking | **ESTABLISHED** (structure); ban still **INCOMPLETE** |
| Full \(\delta\ge 2\) at residue 2 | **INCOMPLETE** |

---

## Residue-2 update pointer (Phase IX Ass4 follow-up)

**Date:** 2026-12-02 (America/Chicago)

Ass3–4 later established delete-5/restore-3 **conditionally** (hit-condition / deg-2 bridge). Forced existence of an Ass4-eligible bridge among disjoint leaf neighborhoods is **REFUTED** as a consequence of AP matching-leaf geometry alone, and remains **INCOMPLETE** for size-minimal residue-2 CEs. Single-leaf deg-2 essential-pair kill is **REFUTED**.

User-facing write-up: [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md) (Assignment 4 follow-up).  
Detail: [/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-delete5-partner-attack.md](/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-delete5-partner-attack.md).

Prior verdicts in this file are unchanged.
