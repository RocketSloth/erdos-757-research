---
cursor:
  subagentId: "bc-76f1b082-5256-53dd-9981-65b0a71a2e58"
---

# OL-47 — Multi-pair Conjecture B: lemma repair / honest demotion

**Worker**: `bc-76f1b082-5256-53dd-9981-65b0a71a2e58`  
**Task**: OL-47 — repair Lemmas A/B gaps from the full deg-1 ban audit, or demote cleanly.  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout not used. Exact integer arithmetic only.  
**Authoritative gaps**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-full-deg1-ban-audit.md`  
**Over-claimed source**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-t-ge-2.md`

**Do not reopen**: T5; Ass1 forward; single-pair B; Conjecture A / B(\(t=1\)); no deg-1 at \(n=11\).

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

---

## Headline scoreboard

| # | Claim | Prior claim | **Repair verdict** |
|---|---|---|---|
| 1 | Lemma A easy half: stabbed two-pair \(\Rightarrow\alpha(R)\le a-1\) | ESTABLISHED | **`ESTABLISHED`** (only when the *chosen* two pairs stab) |
| 2 | Lemma A hard half / full statement | ESTABLISHED | **`INCOMPLETE`** (statement **`CANDIDATE`**, unrefuted) |
| 3 | Residual tightness in min CE (\(\alpha(R)=g(\|R\|)=5t-2\)) | ESTABLISHED | **`INCOMPLETE`** (needs A hard half + stabbing) |
| 4 | Lemma B Step-1: \(\alpha(I_0)\ge a_0+2\) always | used as bridge | **`REFUTED`** (explicit \((4,5)\) witness) |
| 5 | Corrected Step-1: \(\alpha(I_0)\ge a_0+2\) when \(a_0\le 4\) (from 8-set thm) | — | **`ESTABLISHED`** |
| 6 | Lemma B base \(\|R\|=4\) | ESTABLISHED | **`ESTABLISHED`** (unchanged; = Conjecture A EE-2/ME-edge) |
| 7 | Lemma B for \(\|R\|>4\) | ESTABLISHED | **`INCOMPLETE`** (statement **`CANDIDATE`**) |
| 8 | \(r\ge 3\) stabbing reduction to two pairs | implicit | **`INCOMPLETE`** |
| 9 | Multi-pair half of B in min CE, \(t\ge 2\) | ESTABLISHED | **`INCOMPLETE`** |
| 10 | Conjecture B in min CE for all \(t\) | ESTABLISHED | **`INCOMPLETE`** (\(t=1\) + single-pair OK; multi-pair open) |
| 11 | Full \(\delta\ge 2\) in every size-minimal CE | ESTABLISHED | **`INCOMPLETE`** (T5 + \(n=11\) closed; \(k\ge 2\) open) |

**Bottom line.** No repaired `ESTABLISHED` multi-pair proof is obtained. The audit gaps stand after adversarial re-check and an attempted repair pass. Lemma B’s written Step-1 floor is **`REFUTED`**. Lemmas A/B *conclusions* remain unrefuted **`CANDIDATE`**s. Multi-pair Conjecture B in size-minimal CE for \(t\ge 2\) is honestly **`INCOMPLETE`**.

---

## 0) Scope of attempted repair

Tried, in order:

1. Fix Gap A1 by a max-overlap / linear-3-uniform maximality argument forcing \(W\) to extend.
2. Replace false Step-1 with a tightness-first argument for Lemma B.
3. Close the \(r\ge 3\) stabbing mismatch by a three-pair lift or reduction.

None of (1)–(3) produced a complete proof at Ass1 sizes (\(\|R\|=9t-5\ge 13\)). Empirical Monte Carlo on \(\|R\|\le 8\) still finds **no** stabbed lift-\(1\) sample and **no** tight-\(R\) lift \(\le 2\), so the *statements* stay plausible — but that is not a proof.

---

## 1) Lemma A — demotion

### 1.1 Statement (candidate, unchanged)

If two concurrent opposite pairs \(P_1,P_2\) stab every MIS of \(I'\supseteq P_1\cup P_2\), with \(R=I'\setminus(P_1\cup P_2)\) and \(a=\alpha(I')\), then \(\alpha(R)\le a-2\).

### 1.2 Easy half — `ESTABLISHED`

If \(\alpha(R)\ge a\), a MIS of \(R\) is a MIS of \(I'\) containing neither cover pair, contradicting stabbing. Hence \(\alpha(R)\le a-1\).

**Caveat (feeds Gap M1):** this requires that the *chosen* two pairs stab. It is not free for an arbitrary pair-subset of an \(r\ge 3\) cover.

### 1.3 Hard half — still `INCOMPLETE`

#### Gap A1 — MIS-extension (unfixed)

Written proof: from \(M=P_1\cup W\), \(\|W\|=a-2\), \(\alpha(R)=a-1\), assert “extend \(W\) to a MIS \(J=W\cup\{u\}\)”.

False in general: \(\alpha(R)=\|W\|+1\) guarantees *some* independent set of size \(a-1\), not that **this** \(W\) sits in one. \(W\) may be maximal non-maximum.

**Repair attempt.** In a linear \(3\)-uniform hypergraph, non-extension of \(W\) means every \(u\in R\setminus W\) lies in an edge \(\{u,w_1,w_2\}\subseteq\{u\}\cup W\). Taking a MIS \(J\) maximizing \(\|J\cap W\|\) yields an augmenting \(Y=W\setminus J\), \(Z=J\setminus W\) with \(\|Z\|=\|Y\|+1\ge 1\), and every \(z\in Z\) meets \(Y\) in a blocking edge. This is a genuine 3-uniform augmenting structure, but converting it into a size-\((a+1)\) independent set *inside* \(I'\) (using the concurrent EE/ME core and MidInj/WS) was not completed: the branch tree still depends on how the blocking edges interact with the forced core-to-\(J\) links. No reduction to a finite \(t=1\) list was obtained.

**Empirical note (not a proof):** among thousands of stabbed EE samples with \(\|R\|\in[4,8]\), **\(0\)** had lift \(1\), so the hard-half hypothesis never arose in-range; Gap A1 remains a live proof hole for \(\|R\|\ge 13\).

#### Gap A2 — non-exhaustive midpoint roles (unfixed)

After the shared-\(u\) link, double mid-\(u\) is correctly WS-banned (prior certificate: \(0\) WS survivors). Remaining mid-role branches are still dismissed by “same toolkit as \(t=1\)” / four named constructions. No finite branch tree for general \(a\), no invariant reducing to an \(8\)-set. Handwave ≠ proof.

#### Gap A3 — certificate range (unfixed)

Sanity searches use \(\|R\|\le 8\); Ass1 at \(t\ge 2\) needs \(\|R\|\ge 13\). Empty lift-\(1\) counts on small \(R\) do not establish Lemma A.

### 1.4 Verdict A

| Piece | Status |
|---|---|
| Easy half (under two-pair stabbing) | `ESTABLISHED` |
| Hard half / full Lemma A | `INCOMPLETE` |
| Lemma A as a theorem | **not established**; statement **`CANDIDATE`** |

---

## 2) Residual tightness — demotion

**Claimed corollary.** In a size-minimal CE Ass1 blocker with multi-pair cover, \(\alpha(R)=g(9t-5)=5t-2\) for \(R=I\setminus(P_1\cup P_2)\).

**Arithmetic (exact, \(t=1..40\))** — `ESTABLISHED`:
\[
g(9t-5)=5t-2,\qquad 9(5t-2)-5(9t-5)=7.
\]

**Logic** — `INCOMPLETE`:
- Upper bound \(\alpha(R)\le a-2\) needs Lemma A hard half.
- Even the easy upper bound \(\alpha(R)\le a-1\) needs the chosen pairs to stab (fails for naïve \(r\ge 3\) pair choice; §4).
- Lower bound \(\alpha(R)\ge g(|R|)\) is fine in size-minimal CE.

So tightness remains **`INCOMPLETE`**.

---

## 3) Lemma B — Step-1 refuted; general case demoted

### 3.1 Statement (candidate)

Two concurrent opposite pairs + residual \(R\) with \(\alpha(R)=g(|R|)\), \(\|R\|\ge 4\) \(\Rightarrow\alpha(I)\ge\alpha(R)+3\).

### 3.2 Base \(\|R\|=4\) — `ESTABLISHED`

Reduces to Conjecture A’s EE-2 / ME-edge analysis (do not reopen). Here \(a_0=g(4)=3\le 4\), so the corrected Step-1 floor applies and matches the known \(\alpha\ge 6=a_0+3\).

### 3.3 Written Step-1 — `REFUTED`

**False claim:** for \(I_0=\mathrm{core}\cup J\), \(J\in\mathrm{MIS}(R)\), always \(\alpha(I_0)\in\{a_0+2,a_0+3,a_0+4\}\).

**Witness** (exact \((4,5)\), verified on this VM):

\[
\mathrm{core}=\{3,6,11,22\},\qquad J=\{-71,-45,-17,40,41,83\},
\]
ambient \(\{0\}\cup\mathrm{core}\cup J\) is \((4,5)\) (every \(4\)-subset has \(\ge 5\) distances; linear 3APs). Concurrent EE rays \(\{0,3,6\}\), \(\{0,11,22\}\). \(J\) is AP-free, \(\alpha(J)=6\), but
\[
\alpha(\mathrm{core}\cup J)=7=a_0+1.
\]

So lift \(1\) occurs. The “always \(\ge a_0+2\)” bridge is **`REFUTED`**.

**Note:** \(J\) is *not* tight (\(g(6)=4<6\)), so this does **not** refute Lemma B’s conclusion under tightness. It kills the written proof route.

Certificate: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-multipair-lemma-repair.json`.

### 3.4 Corrected Step-1 — `ESTABLISHED` (weak)

From the ESTABLISHED EE/ME \(8\)-set theorem: if \(\|J\|\ge 4\) and \(Q\subset J\), \(\|Q\|=4\), then \(\alpha(\mathrm{core}\cup Q)\ge 6\). Hence \(\alpha(I_0)\ge 6\). In particular:

- if \(a_0\le 4\), then \(\alpha(I_0)\ge 6\ge a_0+2\);
- if \(a_0\ge 5\), **no** floor \(\alpha(I_0)\ge a_0+2\) follows by extending a size-\(6\) witness by \(J\setminus Q\) (“delete at most two obstruction hits” is unjustified — Gap B2), and the floor is false in general by §3.3.

Under the *extra* hypothesis that \(R\) is tight, whether \(\alpha(I_0)\ge a_0+2\) always holds is **`CANDIDATE`/`INCOMPLETE`** (small tight samples showed lifts \(\ge 3\) for \(I_0\), but coverage is thin for \(\|R\|\ge 6\) and empty for Ass1 sizes).

### 3.5 Gaps B2–B3 — unfixed

- **B2:** cross edges from core into large \(J\) can force arbitrarily many deletions; no lemma caps hits at \(2\).
- **B3:** boosting the boundary case \(\alpha(I_0)=a_0+2\) via \(v\in B=R\setminus J\) still cites \(t=1\) named constructions with \(J\setminus\{\mathrm{omit}\}\) in place of a \(3\)-set; obstruction taxonomy is not shown to be the same finite list for large AP-free sets.

### 3.6 Verdict B

| Piece | Status |
|---|---|
| Step-1 as written (\(+2\) always) | **`REFUTED`** |
| Corrected Step-1 (\(a_0\le 4\)) | **`ESTABLISHED`** |
| Base \(\|R\|=4\) | **`ESTABLISHED`** |
| General \(\|R\|>4\) under tightness | **`INCOMPLETE`** / statement **`CANDIDATE`** |

---

## 4) \(r\ge 3\) stabbing hole — `INCOMPLETE`

Even granting Lemmas A/B for a *stabbed* two-pair subinstance, the multi-pair theorem as written says: pick any two cover pairs and apply A/B on \(R=I\setminus(P_1\cup P_2)\).

**Gap M1.** The one-sided tax \(b=a-1\) only guarantees that the *full* matching \(P_1,\dots,P_r\) stabs every MIS of \(I\). If \(r\ge 3\), some MIS may contain \(P_3\) and omit both \(P_1\) and \(P_2\). Then:

- Lemma A’s stabbing hypothesis fails for that pair choice;
- even the easy half \(\alpha(R)\le a-1\) can fail;
- residual tightness is not obtained.

The \(t=1\) argument handled \(r\ge 3\) by a separate small-set case (\(\|I\|=8\)). No analogue for general \(t\) appears. A correct multi-pair theorem must either:

- force \(\alpha(I)\ge a+1\) directly from three concurrent pairs, or
- prove that some two-pair submatching still stabs (or still yields a usable residual bound), or
- reduce \(r\ge 3\) to an \(8\)-set / inductive core.

None of these is established here. Status: **`INCOMPLETE`**.

---

## 5) Multi-pair half / Conjecture B / \(\delta\ge 2\) — honest status

| Claim | Status |
|---|---|
| Single-pair half of B in min CE, all \(t\) | `ESTABLISHED` (do not reopen) |
| Conjecture A / B at \(t=1\) | `ESTABLISHED` (do not reopen) |
| Multi-pair half of B in min CE, \(t\ge 2\) | **`INCOMPLETE`** |
| Conjecture B in min CE for all \(t\) | **`INCOMPLETE`** |
| No deg-1 at \(n=11\) | `ESTABLISHED` (Ass1 + B(\(t=1\)); do not reopen) |
| No deg-1 off residue \(2\) | `ESTABLISHED` (T5; do not reopen) |
| No deg-1 in every size-minimal CE | **`INCOMPLETE`** (\(k\ge 2\) open) |
| Conjecture B in full \((4,5)\) for \(t\ge 2\) | `INCOMPLETE` (prior; unchanged) |

The Ass1 blocker profile remains unrealizable at \(t=1\) and single-pair-banned for all \(t\) in min CE. Multi-pair unrealizability for \(t\ge 2\) is **not** proved.

---

## 6) What would close the gap (unchanged minimum paths)

1. Re-prove Lemma A without assuming \(W\) extends (max-overlap + complete EE/ME branch tree, or reduction to an \(8\)-set / induction on \(\|R\|\)).
2. Re-prove Lemma B without the false \(I_0\) floor — use tightness (edge into every MIS) from the start.
3. Handle \(r\ge 3\) separately.
4. Or bypass A/B: different kill of Ass1 blockers for \(t\ge 2\).

Until then: Lemmas A/B and multi-pair B are **`CANDIDATE`/`INCOMPLETE`**, not established. The prior `ESTABLISHED` tags in `phase9-slack5-blocker-t-ge-2.md` for rows 3–7 and the \(\delta\ge 2\) remark are **over-claims**; this note and the session-report append supersede them.

---

## 7) Certificates

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-multipair-lemma-repair.json` | Step-1 witness, diophantine, demotion labels |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_multipair_lemma_repair.py` | Verifier |

---

## 8) Plain-language summary

The multi-pair argument that was supposed to ban the expensive residue-2 blocker at every size does not hold as written. One proof step assumed every almost-largest free subset of the leftover set extends by a point — that is not justified. Another claimed that gluing the partner’s two triples onto a largest free leftover always jumps the free-set size by at least two; an explicit eleven-point configuration jumps by only one, so that step is false. A third hole: with three or more partner-triples, you cannot always ignore all but two of them and keep the same stabbing property. The *conclusions* (leftover pinned to the \(5/9\) ceiling; free-set jumps by three when pinned) were not counterexampled on small leftovers, but they are unproved for the large leftovers that actually appear. So the blocker ban for \(n=20,29,\ldots\) and the full “minimum degree \(\ge 2\) in every smallest counterexample” claim stay open; only the off-residue ban and the \(n=11\) case remain closed.
