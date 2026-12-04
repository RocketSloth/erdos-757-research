---
cursor:
  subagentId: "bc-dc975ea2-230a-532b-936c-c2001a607044"
---

# Phase XVI Ass8 — Universal bound chase via MC1 charging

**Auditor:** worker `bc-dc975ea2-230a-532b-936c-c2001a607044`  
**Date:** 2026-12-02 (America/Chicago)

**Certificate / verifier:** `data/certificates/phase16-ot-mc1.json`, `scripts/verify_phase16_ot_mc1.py`  
**Priors:** MC1; Phase XIV \(S_K\) census; Phase XV Ass8 toolkit obstruction.

**Independence:** store-only; exact `Fraction`; no OPL. OL-46/47 **`INCOMPLETE`**.

---

## Layman

Rewriting Sidon credit as “anchors + two-hit midpoints + surplus private midpoints” does not create new credit — it just sorts the same pile. The self-similar tower still gains exactly one credit per nine new points. Across the first few tower steps that extra credit lands in different sorted piles (sometimes a new two-hit midpoint, sometimes surplus), so you cannot name one pile as the eternal +1 before proving an all-depth pattern. No charging scheme from this identity beats the tower’s one-ninth wall.

---

## Target

Prove \(p_I+e_{2,I}+E\ge n/9\), i.e. \(Q\ge n/9\), or \(Q/n\ge 501/8500+\varepsilon\).

## MC1 on named hosts (max-weight)

| Host | \(n\) | \(Q\) | \(p_I\) | \(e_{2,I}\) | \(E\) | \(Q/n\) |
|---|---|---|---|---|---|---|
| \(A_{10}\) | 10 | 4 | 4 | 0 | 0 | \(2/5\) |
| \(A_{15}\) | 15 | 7 | 4 | 1 | 2 | \(7/15\) |
| \(A_{\mathrm{base}}\) | 14 | 2 | 1 | 0 | 1 | \(1/7\) |
| \(O=S_0\) | 11 | 3 | 2 | 0 | 1 | \(3/11\) |
| Pasch | 6 | 2 | 0 | 0 | 1* | \(1/3\) |
| SMALL | 5 | 3 | — | — | — | \(3/5\) |

\*Pasch/SMALL ledgers in certificate; Type mix varies.

## \(S_K\) recurrence of MC1 summands — `ESTABLISHED` (depths \(0..3\))

Max-weight layer-DP transversals:

| \(K\) | \(n\) | \(Q\) | \(p_I\) | \(e_{2,I}\) | \(E\) | \(\Delta Q\) source |
|---|---|---|---|---|---|---|
| 0 | 11 | 3 | 2 | 0 | 1 | — |
| 1 | 20 | 4 | 2 | 1 | 1 | \(e_{2,I}+1\) |
| 2 | 29 | 5 | 2 | 1 | 2 | \(E+1\) |
| 3 | 38 | 6 | 2 | 1 | 3 | \(E+1\) |

So \(p_I\) is stable at \(2\) on these depths; the +1 credit is **not** always the same MC1 category. Phase XIV already has \(Q=3+K\) for all \(K\) from \(n,m,\tau\); MC1 splitting of that +1 is depth-dependent in the computed range.

**Before asymptotic claims about which pile carries the credit:** need an all-depth theorem identifying the summand. Status of “\(E\) eventually always takes +1”: **`INCOMPLETE`** (evidence for \(K\ge 1\to K+1\) in \(\{1,2\}\), not proved).

## Charging \(\le 9\) verts per credit — `INCOMPLETE` / no upgrade

\(S_K\) realizes \(\Delta n/\Delta Q=9\) forever, so any scheme charging at most 9 vertices per MC1 unit cannot force \(Q/n>1/9\). Gap to the \(9001/17000\) margin target remains
\[
\frac19-\frac{501}{8500}=\frac{3991}{76500}.
\]

## Claim verdicts

| Claim | Status |
|---|---|
| MC1 accounting on \(A_{\mathrm{base}},O,S_K,A_{15},A_{10}\), Pasch | **`ESTABLISHED`** (certificate) |
| \(S_K\): +1 \(Q\) per 9 verts (Phase XIV) | **`ESTABLISHED`** (preserved) |
| Single MC1 category always carries the +1 | **`REFUTED`** at depths \(0\to1\) vs \(1\to2\) |
| All-depth identification of the carrying summand | **`INCOMPLETE`** |
| MC1 ⇒ \(Q\ge n/9\) or margin past \(501/8500\) | **`REFUTED`** (identity obstruction / \(S_K\) wall) |
| Forest / Type-D / criticality / pair-sum charging past \(1/9\) | **`INCOMPLETE`** (no proof; not forced by current lemmas) |

## Investigated levers (no universal win)

- Forest paths/branches: weighted inequalities valid locally; no global 9-to-1 forcing.
- Type-D harmonics \(4v=a+b+2y\): exact; no density floor.
- Criticality / separators / pair sums: not shown to force extra \(p_I\) or \(E\) beyond constructions.

**Bottom line.** MC1 is the right bookkeeping for ordered transversals; it does not, by itself, clear the Phase XV / XIV obstruction wall.
