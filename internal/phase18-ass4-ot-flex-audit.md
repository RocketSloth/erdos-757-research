---
cursor:
  subagentId: "bc-953f4cd0-fbc1-5513-b86d-9cfcc6f06637"
---

# Phase XVIII Ass4 — Multi-vertex OT flexibility

**Lemma:** `theory/lemmas/optimal_transversal_flexibility.md`

## Integer budgets

| Config | Budget | \(300(t-1)\) | Full drop |
|---|---:|---:|---|
| \(t=2,e=3\) | 335 | 300 | Yes |
| \(t=3,e=7\) | 635 | 600 | Yes |

**No 3-regular edge in min CE:** AP of three deg-3 meets \(e=7\); full drop \(\Rightarrow\) some min \(T\) contains all three vertices of an edge — impossible (waste). **ESTABLISHED** contradiction.

Pair \(e\ge 3\Rightarrow\) joint containment in some min \(T\): **ESTABLISHED** arithmetically; compatibility with EX/OT/DRC/MidInj search for forced global contradiction: **INCOMPLETE**.
