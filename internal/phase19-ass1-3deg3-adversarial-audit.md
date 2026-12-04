---
cursor:
  subagentId: "bc-f04c567e-12e3-5ca8-ba92-1d395dbd16ab"
---

# Phase XIX Ass1 — Adversarial audit of 3-deg3-edge prohibition

**Prior claim (Phase XVIII Ass4):** no edge of three deg-3 vertices in a minimal weighted CE.  
**Status after audit:** prohibition demoted to **INCOMPLETE**. OT budget + full-drop forcing remain **ESTABLISHED**.  
**Lemma update:** `theory/lemmas/optimal_transversal_flexibility.md`

## Layman

Phase XVIII argued: a bolt with three triple-points frees enough budget that some cheapest hitting set must contain all three points — and then said that is impossible because a hitting set should pick only one point of that bolt. The second step is wrong. A hitting set is allowed to contain a whole bolt; it just does not need to. A concrete 15-point example has a unique cheapest hitting set that is exactly the three triple-points of one bolt. So the bare “waste” contradiction is false in general. Under the stronger minimal-counterexample hypotheses the forced containment still holds, but no valid extra contradiction was found — DRC1, edge-criticality, and deficit do not by themselves finish the job. Keep the flexibility budget; do not rely on the prohibition until a correct argument appears.

## Fallacy pinpoint (Phase XVIII text)

Quoted structure from `optimal_transversal_flexibility.md` / `internal/phase18-ass4-ot-flex-audit.md`:

1. Three deg-3 verts on one edge ⇒ \(e(X)=7\), budget \(88\cdot3+53\cdot7=635\ge 300\cdot2=600\).
2. Full-drop threshold ⇒ some min transversal \(T\supseteq X\).
3. **Invalid step:** “no minimum transversal can contain all three vertices of an edge (size waste).”

Step 3 confuses “must hit the edge” with “may not contain the edge.” Containment of an entire hyperedge is permitted for a transversal. That alone is **not** a contradiction.

## Diagnostic host (user-supplied) — `ESTABLISHED` by exact check

\[
A=\{0,1,2,100,200,1000,2000,10000,19999,100000,199999,1000000,1999998,10000000,19999998\}.
\]

| Quantity | Value |
|---|---:|
| \(n\) | 15 |
| \(m\) (3-term APs) | 7 |
| Unique pair sums | 105 (\(=\binom{15}{2}\)) — weak Sidon |
| Sidon / MidInj marker | \((4,5)\); \(m=7\le n-2=13\) |
| \(\Delta\) | 3 |
| \(\tau\) | 3 |
| Unique min transversal | \(T=\{0,1,2\}\) |
| \(\alpha\) | 12 |
| Deg of \(0,1,2\) | all 3 |
| Edge \(\{0,1,2\}\)? | yes |
| \(D=300\tau-88n-53m\) | \(-791\) (obeys weighted; not a CE) |

**APs:**
\((0,1,2),\ (0,100,200),\ (0,1000,2000),\ (1,10000,19999),\ (1,100000,199999),\ (2,1000000,1999998),\ (2,10000000,19999998)\).

**Verdict:** This **REFUTES** the general claim “a minimum transversal cannot contain a full 3-deg3 edge.” It does **not** refute a prohibition restricted to DRC1 / edge-critical / minimal weighted-CE hosts (this \(A\) has many deg-1 leaves and large negative deficit).

## What remains ESTABLISHED from OT flex

| Claim | Status |
|---|---|
| Budget \(300(\tau-\tau(H-X))\ge D+88t+53e(X)\) | **ESTABLISHED** |
| Threshold \(88t+53e\ge 300(t-1)\) ⇒ some min \(T\supseteq X\) | **ESTABLISHED** |
| Three deg-3 on one edge ⇒ \(e=7\), full drop, some min \(T\supseteq X\) | **ESTABLISHED** |
| Pair \(e\ge 3\) ⇒ joint containment | **ESTABLISHED** |

## Attempted repairs under min-CE hypotheses — all **INCOMPLETE**

### Edge-criticality of \(H\)

If some min \(T\supseteq e=\{u,v,w\}\) and \(H\) is edge-critical, then \(\tau(H-e)=\tau-1\), so some \(T'\) of size \(\tau-1\) misses \(e\) entirely and hits every other edge. Coexistence of a full-containment min transversal and an avoiding near-transversal is standard for critical edges — **no contradiction**.

### Inclusion-minimality of min transversals

Cardinality-minimum ⇒ inclusion-minimal, so each of \(u,v,w\in T\) has a \(T\)-private edge. Those private edges cannot be the common edge \(e\), hence are external stubs. Consistent with deg 3 — **no contradiction**.

### DRC1 / no isolates in \(H-v\)

DRC1 forces: after deleting one deg-3 vertex, no isolates. Hence stub vertices on that vertex’s external edges have degree \(\ge 2\). This **removes** the leaf-heavy retainer surplus that makes the diagnostic reducible, but does not by itself forbid the 3-deg3 edge.

### Retainer credit on \(X\) (combined \(G\))

For \(d=3\), \(e=7\): \(G=88r+53q-265\). Irreducible CE forbids any valid \((R,q)\) with \(G\ge 0\). In particular \(r\ge 4\) (or \(r=3,q\ge 1\), etc.) would forbid the configuration. Leaf-rich realizations (diagnostic: \(r=12\)) are reducible. Under DRC1, deg-1 stubs are banned after single deletions, so large automatic \(r\) is not forced. Whether every MidInj + DRC1 realization of a 3-deg3 edge still admits some \(G\ge 0\) cut (via connectors / residual \(q\)) is **open** — that would be a new theorem, not the Phase XVIII waste argument.

### Deficit band

\(1\le D\le 53\) and slack\((H-v)=53-D\) constrain residuals but supply no direct prohibition of the edge type.

## Classification

| Claim | Correct status |
|---|---|
| General “min \(T\) cannot contain a full edge” | **REFUTED** (diagnostic) |
| Phase XVIII waste contradiction | **fallacious** (method) |
| “No 3-deg3 edge in min weighted CE” | **INCOMPLETE** (not ESTABLISHED; not REFUTED) |
| OT flex budget + full-drop forcing | **ESTABLISHED** (keep) |

**Rule for later assignments:** Do **not** rely on the 3-deg3-edge prohibition until independently ESTABLISHED by a non-fallacious argument.

## Script check

Exact enumeration run in-session (Python): AP list, degrees, unique pair sums, unique min transversal \(\{0,1,2\}\), \(\alpha=12\), \(D=-791\).
