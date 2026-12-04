---
cursor:
  subagentId: "bc-47f50672-83c3-544d-875a-17d6ebbd3f50"
---

# Phase XVII Ass1–3 — Weighted 53% inequality, family, reduction credit

**Auditor:** worker `bc-47f50672-83c3-544d-875a-17d6ebbd3f50`  
**Task:** OL-84 (Ass1–3)  
**Date:** 2026-12-02 (America/Chicago)

**Certificate / verifier:**  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase17-weighted-53.json`  
`/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase17_weighted_53.py`

**Independence:** no OPL. Exact `Fraction` / integer arithmetic only.

**Preserved:** OL-46/47 `INCOMPLETE`; self-similar does **not** refute \(5/9\) lower bound.

---

## 0) Layman

We tested a slightly richer hitting-set budget aimed at 53% Sidon density. High-degree points peel cleanly. Every named construction in the store still fits the budget (the self-similar tower with growing spare change). The budget is *not* a free gift from classical Henning–Yeo: a perfectly tight classical host at maximum bolt count would overshoot it. No such tight host appears among known examples.

---

## Ass1 — CE search for \(300\tau\le 88n+53m\)

### Hosts checked

`A_base`, `O`, `Pasch`, `SMALL`, `A10`, \(S_K\) for \(K=0..5\).

All have nonnegative weighted slack. Closed form on \(S_K\):
\[
88n+53m-300\tau=245+69K\ge 245.
\]

### Distinction

| Refutation type | Meaning | Found? |
|---|---|---|
| Weighted CE | \(300\tau>88n+53m\) on realizable AP-host | **No** in census |
| Density CE | \(\alpha/n<53/100\) on a \((4,5)\)-set | **No** (known ratios \(\ge 4/7\) or \(\to 5/9\)) |

HY-tight saturated hosts would be weighted CEs (gap \((3n+2)/17\)), but are absent from the census.

| Claim | Status |
|---|---|
| Census: no weighted CE among listed hosts | **ESTABLISHED** |
| Weighted inequality universal | **INCOMPLETE** |
| 53% density refuted by construction | **REFUTED** as a claim (no such construction) |

---

## Ass2 — Family and deg-≥4 reduction

For \(c\in\{9/17,53/100,5/9,9001/17000\}\):
\[
a=1-\tfrac{4c}{3},\quad b=\tfrac{c}{3},\quad a+4b=1.
\]
At \(c=53/100\): \(300\tau\le 88n+53m\); under \(m\le n-2\), \(\alpha\ge 53n/100+106/300\).

**Theorem.** \(a,b\ge 0\), \(a+4b\ge 1\) ⇒ deg-≥4 deletion preserves \(\tau\le an+bm\).

Compatibility: all census hosts satisfy the 53% point \((a,b)=(22/75,53/300)\).

| Claim | Status |
|---|---|
| Family identities + HY/53%/5/9 specializations | **ESTABLISHED** |
| Deg-≥4 preservation | **ESTABLISHED** |
| Construction compatibility at 53% | **ESTABLISHED** |

---

## Ass3 — Exact reduction credit

Hypothesis: \(D\) sacrificed, \(R\) retained, every edge meeting \(R\) meets \(D\), \(e=\#\{edges\mid\cap D\neq\emptyset\}\), \(K=H-D-R\).

Then \(\tau\le\tau_K+d\), and for \(c=53/100\),
\[
G=53e-212d+88r\ge 0
\]
implies reducibility in a min CE for the weighted inequality.

Audited samples: deg4 \(G=0\); deg5 \(G=53\); \(G=35\) and \(G=70\) arithmetic witnesses; leaf with \(R=\emptyset\) has \(G=-159\) (not a nonnegative reduction).

General \(c\): \(G_c=be-(1-a)d+ar\).

| Claim | Status |
|---|---|
| Formula \(G\) / \(G_c\) + deg4 boundary | **ESTABLISHED** |
| Full gadget catalog for all subcubic patterns | **INCOMPLETE** (Ass4) |
