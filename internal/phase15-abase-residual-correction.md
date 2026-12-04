---
cursor:
  subagentId: "bc-3578b928-358c-5b1c-b773-ba77cc9b83ae"
---

# Phase XV Ass7 — A_base residual deficiency witness correction

**Auditor:** worker `bc-3578b928-358c-5b1c-b773-ba77cc9b83ae`  
**Task:** OL-79 (Ass7)  
**Date:** 2026-12-02 (America/Chicago)

**Priors (store only; no OPL):**
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase14-session-report.md` Ass4
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-residual-matching-audit.md` (Ass4; **not reopened**)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase14-matching-deficiency-audit.md` (Ass3; **not reopened**)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase14-ass4-residual-matching.json`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase14_ass4_residual_matching.py`

**Independence:** no Open Problems Lab / `Erdos-757-Research` checkout. Exact integer arithmetic only.

**Preserved:** Ass3 MD / Ass4 RM theorems remain **`ESTABLISHED`** / RM.3 **`REFUTED`** as stated. OL-46/47 **`INCOMPLETE`**.

---

## Headline verdict

| Hypothesis | Status |
|---|---|
| More deletions than “one triple” | **`CONFIRMED`** — witness has \(t=3\) (three size-3 groups) |
| Wrong \(p_{\mathrm{live}}\) | **`REJECTED`** — \(p_{\mathrm{live}}=p+3t+4u-n_{\mathrm{iso}}=2+9-5=6\) |
| Impossible \(d_{\mathrm{res}}=3\) under Ass3 | **`REJECTED`** — Ass3 on live residual allows \(\lfloor 6/2\rfloor=3\) |

**Bottom line.** The Ass4 blind-refute numbers \((d_{\mathrm{res}},p_{\mathrm{live}})=(3,6)\) are **arithmetically correct**. The apparent clash with “\(p=2\) ⇒ deleting one triple ⇒ \(p_{\mathrm{live}}\le 5\)” is a **naming / abbreviation** issue: the witness packs **three** edge-disjoint size-3 groups, not one. Ass3/Ass4 theorems are untouched; cert/script/session language clarified.

---

## 0) Layman’s summary

Ass4 said: on Ma–Tang’s 14-point set, if you scoop out three clumps of three bolts each, three leftover bolts sit with no shared numbers, so you cannot pair any of them — three leftovers against an original “two free hinges” budget. That looks like cheating until you recount hinges on the leftovers: nine numbers still carry those three bolts, so six free hinges remain, and three leftovers is exactly half of six. Scooping out only **one** clump never breaks the original half-of-two budget on this set. The old shorthand “\(A_{\mathrm{base}}\) triple” sounded like one clump; it meant three.

---

## 1) What Ass4 claimed

From Ass4 RM.3 / cert `blind_p_counterexample` (legacy name `A_base_triple_size3`):

- Host \(A_{\mathrm{base}}\): \(n=14\), \(m=12\), \(p=2\).
- Packing: centers \(\{0,200,246\}\), **\(t=3\)**, \(u=0\).
- Residual: \(m_{\mathrm{res}}=3\), \(\nu=0\), \(d_{\mathrm{res}}=3>\lfloor p/2\rfloor=1\).
- Live recount: \(p_{\mathrm{live}}=6\), \(\lfloor p_{\mathrm{live}}/2\rfloor=3\) (sharp).

Ass4 theorems RM.1–RM.9 stay as audited. Only the witness packaging language needed tightening.

---

## 2) Check the three hypotheses

### H1 — More deletions — `CONFIRMED`

Identity (Ass4): \(p_{\mathrm{live}}=p+3t+4u-n_{\mathrm{iso}}\).

| Packing | \(t,u\) | Edge deletions | \(p_{\mathrm{live}}\) budget |
|---|---:|---:|---|
| One size-3 group | \(1,0\) | \(3\) | \(\le p+3=5\) |
| One size-4 group | \(0,1\) | \(4\) | \(\le p+4=6\) |
| **Witness** | \(3,0\) | \(9\) | \(\le p+9=11\) |

Exact witness ledger:

| Field | Value |
|---|---|
| Packed edges at \(0\) | \(\{0,136,272\},\{0,298,596\},\{0,528,1056\}\) |
| Packed edges at \(200\) | \(\{0,200,400\},\{200,243,286\},\{200,249,298\}\) |
| Packed edges at \(246\) | \(\{243,246,249\},\{246,272,298\},\{246,323,400\}\) |
| Residual edges | \(\{136,596,1056\},\{249,286,323\},\{272,400,528\}\) |
| \(n_{\mathrm{live}}\) | \(9\) |
| \(n_{\mathrm{iso}}\) | \(5\) (isolates \(\{0,200,243,246,298\}\)) |
| \(p_{\mathrm{live}}\) | \(9-3=6=2+9-5\) |
| Residual conflicts | none (\(\nu=0\)) |

Single size-3 scan on \(A_{\mathrm{base}}\) (10 packings): **max \(p_{\mathrm{live}}=5\)**, **0** blind \(\lfloor p/2\rfloor\) violations. So the user’s “one triple ⇒ \(p_{\mathrm{live}}\le 5\)” rule is correct — and **does not apply** to this witness.

### H2 — Wrong \(p_{\mathrm{live}}\) — `REJECTED`

Direct recount: nine live vertices, three residual edges, surplus \(6\). Identity check passes. Tutte–Berge on the live residual equals \(d_{\mathrm{res}}=3\); Ass3 component-cap / odd-bound ledgers: \(0\) failures.

### H3 — Impossible \(d_{\mathrm{res}}=3\) under Ass3 — `REJECTED`

Ass3 MD.5 applies to the **live residual host** with surplus \(p_{\mathrm{live}}\), not the original \(p\):
\[
d_{\mathrm{res}}\le\Bigl\lfloor\frac{p_{\mathrm{live}}}{2}\Bigr\rfloor=\Bigl\lfloor\frac{6}{2}\Bigr\rfloor=3.
\]
The original-host facts MD.6–MD.7 (\(p=2\) ⇒ \(\mathrm{def}\le 1\); one conflict deletion cannot split \(G\)) govern the **unpacked** host, not an arbitrary residual after nine edge deletions. Blind reuse of \(\lfloor p/2\rfloor\) on \(G_{\mathrm{res}}\) remains correctly **`REFUTED`**.

---

## 3) Alternate (simpler) blind witness

Full deg-4 star at center \(0\) (\(t=0,u=1\)):

- \(m_{\mathrm{res}}=8\), \(\nu=3\), \(d_{\mathrm{res}}=2>\lfloor 2/2\rfloor=1\);
- \(n_{\mathrm{iso}}=1\), \(p_{\mathrm{live}}=5\), \(\lfloor 5/2\rfloor=2\) (sharp).

Same RM.3 refute with a **single** large group and \(p_{\mathrm{live}}\le p+4\). Recorded in cert as `blind_p_counterexample_fullstar_alternate`.

---

## 4) What was changed (no theorem reopen)

| Artifact | Action |
|---|---|
| Ass3 / Ass4 theorem status | **unchanged** |
| `internal/phase14-residual-matching-audit.md` | **not edited** (other auditor; cross-linked here) |
| `scripts/verify_phase14_ass4_residual_matching.py` | witness renamed/clarified; full-star alternate + single-\(t=1\) scan; identity asserts |
| `data/certificates/phase14-ass4-residual-matching.json` | regenerated with explicit groups / \(n_{\mathrm{iso}}\) / clarification block |
| `docs/phase14-session-report.md` Ass4 finite note | patched to say \(t=3\) |
| `docs/phase15-session-report.md` | Ass7 section + inventory |

---

## 5) Ass8 leftovers (Phase XIV) — note only

From Phase XIV Ass8 inventory, still open **without** reopening ESTABLISHED Ass8 rows:

- All-depth Ass2-twin \(P/n\to 0\) for \(S_K\) (**`INCOMPLETE`**; needs structural \(q_{\max}=o(n)\)).
- RH parameter \(h\) definition in store extracts (**`INCOMPLETE`**); \(h=0\) remains **`CONDITIONAL`**.
- Universal \(Q\ge n/9\) / beat \(9001/17000\) (**`INCOMPLETE`**; shared with Ass4/Ass6).
- Phase XIV Ass7 dual Plotly viz — deferred (math prioritized).

No Ass8 claim status changed this batch.

---

## 6) OL-46/47

**`INCOMPLETE`** preserved. This correction is witness hygiene only.
