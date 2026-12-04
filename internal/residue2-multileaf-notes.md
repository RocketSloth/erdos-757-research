---
cursor:
  subagentId: "bc-bcfbf6d8-b318-5d21-93d2-6cbee02e18da"
---

# Residue-2 multi-leaf / delete-5 coordination notes (Phase IX Ass4)

**Worker**: `bc-bcfbf6d8-b318-5d21-93d2-6cbee02e18da`  
**Purpose**: append/update multi-leaf notes without editing the prior worker’s  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/residue2-deg1-geometry.md`  
(cross-link only; that file’s frontmatter belongs to `bc-7277b566-…`).

**Full Ass3–4 audit**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-deletion-restoration-audit.md`

---

## Bridge to prior delete-5 / restore-3 temptation

From `residue2-deg1-geometry.md` §4.1 (status there: `CANDIDATE` / `INCOMPLETE`):

> Arithmetically, any justified deletion of \(5\) vertices with a genuine restore of \(3\) independent vertices would force \(\alpha\ge g(n)\) and kill residue-2 deg-1.

**Phase IX update.**

| Layer | Prior status | Updated status |
|---|---|---|
| Arithmetic \(g(n-5)+3=g(n)\) on CE residues | ready / noted | **`ESTABLISHED`** (exact; 500 vals/residue) |
| Abstract justification template (Ass3 hit-condition) | missing | **`ESTABLISHED`** |
| Concrete Ass4 instance \(R=\{x_1,x_2,w\}\), \(D=\{y_1,y_2\}\) | not formulated | **`ESTABLISHED`** conditionally |
| Forced existence of eligible \(w\) in every res-2 deg-1 CE | open | still **`INCOMPLETE`** |

So the “temptation” is now a **theorem schema**: the missing piece is no longer arithmetic or the abstract restore lemma — it is a structure theorem producing \(w\) (or another budget-\(\ge 0\) restore).

---

## Multi-leaf scoreboard (residue 2)

| Config | \((r,d)\) | budget | Res-2 effect | Status |
|---|---|---|---|---|
| One leaf T5 | \((1,1)\) | −1 | gap \(+1\); no kill | `ESTABLISHED` (incomplete ban) |
| Pack \(t\ge 1\) matching leaves | \((t,t)\) | \(-t\) | gap \(\lceil t/9\rceil\ge 1\); no kill | killing claim `REFUTED` |
| Ass4 two leaves + covered \(w\) | \((3,2)\) | \(+2\) | gap \(0\); kills | `ESTABLISHED` **if** hit-condition |
| Deg-2 \(w\) bridge between partners \(y_1,y_2\) | realizes Ass4 | — | kills when present | `CANDIDATE` presence |
| T6 shared hub (banned shape) | \((2,1)\) | \(+3\) | would kill; config forbidden | `ESTABLISHED` ban |

---

## What “deg-2 \(w\) bridging two leaf partners” means

Matching leaves \(x_1,x_2\) with edges \(\{x_1,y_1,z_1\}\), \(\{x_2,y_2,z_2\}\) (disjoint by T6).  
Vertex \(w\notin\{x_1,x_2,y_1,y_2\}\) has \(\deg(w)=2\), edges \(e_1\ni y_1\) and \(e_2\ni y_2\).

Then every edge through \(\{x_1,x_2,w\}\) meets \(D=\{y_1,y_2\}\), Ass4 applies, CE dies — **including** at \(n\equiv 2\pmod 9\).

**Not claimed:** that \(z_1=z_2\), that \(w\in\{z_1,z_2\}\), or that blocking pairs from a *single* leaf’s core (§3.4 of the geometry note) automatically yield such a cross-leaf bridge.

---

## Open hooks (do not mark established)

1. Can a residue-2 CE carry \(t\ge 2\) matching leaves **without** an Ass4-eligible \(w\)?
2. Can single-leaf blocking / deg-2-partner geometry (`residue2-deg1-geometry.md` §4.2) be rewritten as some \((R,D)\) with budget \(\ge 0\)?
3. Is there a cheaper forced move than Ass4 (e.g. \((r,d)=(2,1)\) outside the T6 shape)?

---

## Certificates

- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-deletion-restoration-slack.json`
- Prior: `residue2-leaf-pack-gaps.json`, `residue2-double-essential-beta.json` (unchanged; Ass4 fills the delete5_restore3 arithmetic row with a justification schema)
