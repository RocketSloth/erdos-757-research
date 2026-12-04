---
cursor:
  subagentId: "bc-af843a4b-3386-549a-85e0-8df74e55c5ae"
---

# Phase XIV Ass6 — Construction grouping census

**Auditor:** worker `bc-af843a4b-3386-549a-85e0-8df74e55c5ae`  
**Task:** OL-75 (Ass6)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-grouping-equivalence-audit.md` (Ass1–2)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` (Ass3)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md` (Ass4)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/self-similar-analysis-allK-writeup.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase13-affine-critical-families-audit.md` (twins / scaled joins)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-tight-set-search.md` (near-miss slack)

**Certificate / scripts:**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass6-construction-grouping.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/census_phase14_ass6_construction_grouping.py`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass6_construction_grouping.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer / `Fraction` arithmetic only.

**Preserved:** OL-46/47 remain **`INCOMPLETE`**.

**Status labels:** `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED` · `NOT CLAIMED`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| CG.1 | Named-host ledger \((n,m,p,\alpha,\nu,\mathrm{def},t,u,b,d,Q,d_{\mathrm{res}})\) | **`ESTABLISHED`** |
| CG.2 | Self-similar \(Q(S_K)=3+K\) for \(K\le 3\) (closed form all \(K\)) | **`ESTABLISHED`** |
| CG.3 | One net \(Q\)-credit per 9 new vertices along \(S_K\) | **`ESTABLISHED`** |
| CG.4 | Recurring optimal grouping pattern \((t,u,b,d)=(0,K+1,2(K+1),K+1)\) via lifted transversal | **`ESTABLISHED`** |
| CG.5 | \(S_K\) approaches \(5/9\) from above: \(Q/n\to 1/9\), slack \(9\alpha-5n=8\) | **`ESTABLISHED`** |
| CG.6 | \(A_{\mathrm{base}}\) / affine twin: \(Q=2\), fully critical, \(\mathrm{def}=0\) | **`ESTABLISHED`** |
| CG.7 | Scaled join \(A\cup(3A+D)\): \(Q/n=1/7=\alpha\)-density of \(A_{\mathrm{base}}\) | **`ESTABLISHED`** |
| CG.8 | \(Q=2\alpha-n\) invariant under edge deletion (Ass2 twin) | **`ESTABLISHED`** |
| CG.9 | No forced singleton edges on named hosts (singleton in *every* opt. grouping) | **`ESTABLISHED`** (finite census) |
| CG.10 | Critical singleton centers exist where Ass5 predicts (some opt. grouping) | **`ESTABLISHED`** (witnesses; Ass5 owns the iff) |
| CG.11 | Universal \(Q\ge n/9\) / beat \(9001/17000\) margin from census | **`INCOMPLETE`** |
| CG.12 | Finishes OL-46/47 | **not claimed** |

**Bottom line.** Every store construction sits strictly above the \(5/9\) \(Q\)-line, but the self-similar tower drives \(Q/n\to 1/9\) with **exactly one net credit per 9 vertices** — so the grouping ledger sees the same asymptotic wall as the DP. No named host beats the \(A_{\mathrm{base}}\) density \(4/7\) in \(Q/n\) among fully critical examples; scaled joins preserve \(1/7\). OL-46/47 stay open.

---

## 0) Layman’s summary

Take each known bolt-pattern and pack its bolts into star-clumps (the Ass2 grouping). Read off how many free hinges, how many leftover unpaired bolts after matching, and the single score \(Q\). Ma–Tang’s 14-point set scores \(Q=2\). The self-similar tower starts at \(Q=3\) and gains **exactly one** more point of score for every nine new numbers glued on — forever approaching, but never falling to, the five-ninths line. Stretching or joining copies of \(A_{\mathrm{base}}\) keeps the same score-per-vertex. No construction in the store forces a bolt to sit alone in *every* best packing, though critical bolts do sit alone in *some* best packing (Ass5).

---

## 1) Census table (exact)

| Host | \(n\) | \(m\) | \(p\) | \(\alpha\) | \(\nu(G)\) | \(\mathrm{def}\) | \((t,u,b,d)\) | \(Q\) | \(Q/n\) | \(\alpha/n\) | slack \(9\alpha-5n\) |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|---|---:|
| \(A_{\mathrm{base}}\) | 14 | 12 | 2 | 8 | 6 | 0 | \((2,0,2,2)\)* | 2 | \(1/7\) | \(4/7\) | 2 |
| \(A_{\mathrm{base}}\) affine \(2x+1\) | 14 | 12 | 2 | 8 | 6 | 0 | \((2,0,2,2)\) | 2 | \(1/7\) | \(4/7\) | 2 |
| \(O=S_0\) | 11 | 9 | 2 | 7 | 4 | 1 | \((0,1,2,1)\)† | 3 | \(3/11\) | \(7/11\) | 8 |
| \(S_1\) | 20 | 18 | 2 | 12 | 9 | 0 | \((0,2,4,2)\) | 4 | \(1/5\) | \(3/5\) | 8 |
| \(S_2\) | 29 | 27 | 2 | 17 | 13 | 1 | \((0,3,6,3)\) | 5 | \(5/29\) | \(17/29\) | 8 |
| \(S_3\) | 38 | 36 | 2 | 22 | 18 | 0 | \((0,4,8,4)\) | 6 | \(3/19\) | \(11/19\) | 8 |
| scaled join \(A\cup(3A+5000)\) | 28 | 24 | 4 | 16 | 12 | 0 | \((4,0,4,4)\) | 4 | \(1/7\) | \(4/7\) | 4 |
| Pasch | 6 | 4 | 2 | 4 | 2 | 0 | \((0,0,2,0)\) | 2 | \(1/3\) | \(2/3\) | 6 |
| SMALL \(\{0,2,3,6,10\}\) | 5 | 2 | 3 | 4 | 1 | 0 | \((0,0,1,0)\) | 3 | \(3/5\) | \(4/5\) | 11 |
| near-miss \(O\setminus\{0,49\}\) | 9 | 5 | 4 | 6 | 2 | 1 | \((0,0,2,1)\)* | 3 | \(1/3\) | \(2/3\) | 9 |

\*One optimal grouping (others exist; \(Q\) invariant).  
†Lifted-\(O\) transversal pattern; \(O\) also admits \((1,0,3,0)\) and \((1,1,0,2)\) with the same \(Q=3\).

All rows satisfy \(\alpha=(n+Q)/2\) and \(Q=p+m-2\tau=2\alpha-n\). Matching: bitset DP for \(m\le 24\); for \(S_2,S_3\) use Ass3 with \(p=2\) ⇒ \(\mathrm{def}=m\bmod 2\) (certificate cross-checks \(S_0,S_1\) bitset).

**Residual packing.** Best enumerated charge recovers \(\chi_{\mathrm{opt}}=Q-p\) on all named seeds with complete packing search; on \(S_{K\ge 1}\) greedy packings also hit \(\chi_{\mathrm{opt}}\) (e.g. \(S_1\): \(\chi=2\); \(S_2\): \(\chi=3\); \(S_3\): \(\chi=4\)).

---

## 2) Self-similar recurrence — CG.2–CG.5

Localization ⇒ \(H(S_K)\) is \(K+1\) copies of \(H(O)\) glued on a 2-point overlap, no cross-layer edges. Hence
\[
n=11+9K,\qquad m=9(K+1),\qquad p=2,\qquad \alpha=7+5K,\qquad \tau=4(K+1).
\]
Charge:
\[
Q=p+m-2\tau=2+9(K+1)-8(K+1)=3+K.
\]
Per-layer increments: \(\Delta n=9\), \(\Delta m=9\), \(\Delta\tau=4\), \(\Delta Q=9-8=1\).

| Claim | Status |
|---|---|
| One net \(Q\)-credit per 9 vertices | **`ESTABLISHED`** |
| \(Q/n=(3+K)/(11+9K)\to 1/9\) | **`ESTABLISHED`** |
| \(\alpha/n\to 5/9\) from above; slack \(9\alpha-5n=8\) constant | **`ESTABLISHED`** |

**Recurring grouping pattern.** Lifting the essential min transversal \(\{49,75,83,117\}\) of \(O\) through \(\varphi^i\) yields, for each \(K\le 3\), an optimal grouping with
\[
(t,u,b,d)=\bigl(0,\,K+1,\,2(K+1),\,K+1\bigr).
\]
Check: \(m=4u+2b+d=9(K+1)\), \(k=u+b+d=4(K+1)=\tau\), \(Q=2+2u-d=3+K\). Same pattern extends to all \(K\) by the layerwise lift (no new AP edges). Other optimal splits exist on the seed (certificate patterns); the lifted pattern is the **canonical recurring** one.

---

## 3) \(A_{\mathrm{base}}\), twins, scaled joins — CG.6–CG.8

- \(A_{\mathrm{base}}\): fully edge-critical (\(q_{\max}=0\)), \(Q=2\), \(\mathrm{def}(G)=0\). Affine image \(2A+1\) identical ledger.
- Edge deletion preserves \(Q=2\alpha-n\) (isolates counted in \(p_{\mathrm{full}}=n-m_{\mathrm{core}}\)). Ass2 twin of \(O\): \(m:9\to 7\), \(p_{\mathrm{full}}:2\to 4\), \(Q\) stays \(3\).
- Scaled join \(A\cup(3A+5000)\): \(n=28\), \(m=24\), \(p=4\), \(\alpha=16\), \(Q=4\), \(Q/n=1/7\) — same density as \(A_{\mathrm{base}}\). \(\mathrm{def}=0\).

Ass7 cores of \(S_K\) (store): \(p_{\mathrm{core}}\in\{3,4\}\) with \(Q\) still \(2\alpha-n=3+K\) on the ambient vertex set; peeling the fringe does **not** improve \(Q/n\) toward a uniform margin past \(1/9\).

---

## 4) Singletons / blockers / near-misses — CG.9–CG.10

**Forced singletons** (edge that is a size-1 part in *every* sampled optimal grouping): **none** on \(A_{\mathrm{base}}\), \(O\), Pasch, SMALL, or the \(n=9\) near-miss.

**Critical singleton centers** (Ass5 direction: critical edge appears as singleton in *some* optimal grouping): present on \(A_{\mathrm{base}}\) (11 centers across patterns), \(O\)/\(S_0\) (6), and the near-miss (7). Pasch has no critical edges in the core sense of individual criticality with \(q_{\max}=1\) removable fringe — optimal groupings are pure pairs \((b,d)=(2,0)\), no singletons.

**Tight / blocker candidates.** Phase X search found no exact-tight \(9\alpha=5n\) induced set. Census near-miss: \(O\setminus\{0,49\}\) has \(n=9\), \(\alpha=6\), slack \(9\), \(Q=3\ge n/9=1\). Slack-5 blocker profiles remain unrealized (Phase IX); no blocker host enters the \(Q\)-ledger as a \(5/9\)-tight example.

---

## 5) What Ass6 does *not* do

1. Does **not** prove universal \(Q\ge n/9\) or \(Q/n\ge 501/8500+\delta\).
2. Does **not** finish OL-46/47 / strict \(5/9\).
3. Does **not** replace Ass5’s criticality characterization (only records witnesses).
4. Matching on \(S_{K\ge 2}\) uses Ass3 \(p=2\) parity rather than bitset; pattern/\(Q\) identities do not depend on an explicit matching certificate beyond \(\mathrm{def}=m\bmod 2\).

---

## 6) Independence / OL preservation

Store Ass1–4 + Phase XIII self-similar / affine audits only. Exact `Fraction` / integers. No OPL. OL-46/47: **`INCOMPLETE`**.
