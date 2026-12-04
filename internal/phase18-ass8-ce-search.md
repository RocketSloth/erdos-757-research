---
cursor:
  subagentId: "bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637"
---

# Phase XVIII Ass8 — Structural search for weighted CEs

## Layman

Among small bolt systems written on paper, the only budget-breakers found are F7-type configurations that cannot sit on a number line as genuine APs. Every known real construction still obeys the budget.

## Search summary

| Scope | Result |
|---|---|
| Exact enum linear subcubic no-isolate \(n\le 8\), \(m\le 6\) (filtered) | Abstract hits = F7-type (\(n=7,m=5,\tau=3,D=19\)) and none for \(n=8\) |
| Random build \(n\le 12\), \(m\le n-2\), \(\sim 4.6\cdot 10^4\) checked hosts | Hits factor as F7-component \(+\) slack fillers (e.g. F7 + single edge \(\Rightarrow D=2\)) |
| AP-realizability of F7-type (midpoint assignment + WS + exact edge set) | **No realization found** — failure reason: non-AP-realizable / HY-forbidden |
| Known store hosts \(A_{\mathrm{base}},O,\mathrm{Pasch},A_{10},S_K\), paths, claws | All \(D<0\) |

## Failure reasons for abstract CEs

1. **F7 = AG(2,3)−2 type:** \(17\tau=51>5n+3m=50\) violates HY; not AP-realizable under MidInj+WS in exhaustive midpoint search.
2. **Disconnected composites:** positive \(D\) inherited from an F7 block; same obstruction.
3. **No oriented/realizable CE** in the searched range.

## Unavoidable-pattern note

Ass4 already forbids three deg-3 on one edge in a *minimal* CE. Ass8 did not find a realizable host that is simultaneously DRC1-irreducible and \(D>0\).

## Limits

Search is finite (\(n\le 12\) random / \(n\le 8\) exact). Not a proof of nonexistence. Viz / self-similar credit studies deferred per mission.
