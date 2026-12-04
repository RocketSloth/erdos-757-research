---
cursor:
  subagentId: "bc-3b39bb0d-0c57-55a3-b068-fe3bc2f9a0c8"
---

# Adversarial audit — claimed full deg-1 ban in size-minimal CE

**Auditor**: `bc-3b39bb0d-0c57-55a3-b068-fe3bc2f9a0c8`  
**Task**: OL-46 — independent attack on T5 + Ass1 + Conjecture B ⇒ \(\delta\ge 2\) in every size-minimal CE.  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout not used. Exact integer arithmetic only.  
**Sources attacked**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-t-ge-2.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-slack5-blocker-conjectures.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md`
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/docs/phase9-session-report.md`
- Prior: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/repaired-deg1-t5-t6-audit.md`
- Certificates/scripts under `data/certificates/phase9-slack5-blocker-t-ge-2.json`, `scripts/verify_phase9_slack5_blocker_t_ge_2.py`

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

---

## Headline scoreboard

| # | Claimed step | Claimed status | **Audit** |
|---|---|---|---|
| 1 | T5: no deg-1 when \(n\not\equiv 2\pmod 9\) | ESTABLISHED | **`ESTABLISHED`** |
| 2 | Ass1 forward: residue-2 deg-1 in min CE ⇒ slack-5 blocker ⨝ 3-pt nonblocker | ESTABLISHED | **`ESTABLISHED`** |
| 3a | Single-pair half of B in min CE, all \(t\ge 1\) | ESTABLISHED | **`ESTABLISHED`** |
| 3b | Conjecture A / B at \(t=1\) (all \((4,5)\)) | ESTABLISHED | **`ESTABLISHED`** (prior; not reopened) |
| 3c | **Lemma A**: stabbed concurrent cover \(\Rightarrow\alpha(I)\ge\alpha(R)+2\) | ESTABLISHED | **`INCOMPLETE`** |
| 3d | Multi-pair ⇒ residual \(R\) exactly tight in min CE | ESTABLISHED | **`INCOMPLETE`** (needs A) |
| 3e | **Lemma B**: two concurrent pairs + tight \(R\) \(\Rightarrow\alpha(I)\ge\alpha(R)+3\) | ESTABLISHED | **`INCOMPLETE`** |
| 3e′ | Lemma B Step-1 intermediate: \(\alpha(I_0)\in\{a_0+2,a_0+3,a_0+4\}\) always | claimed in proof | **`REFUTED`** (explicit witness) |
| 3f | Multi-pair half of B in min CE for all \(t\ge 2\) | ESTABLISHED | **`INCOMPLETE`** |
| 3g | Conjecture B in min CE for all \(t\ge 1\) | ESTABLISHED | **`INCOMPLETE`** (\(t=1\) OK; \(t\ge 2\) multi-pair open) |
| 4 | No deg-1 in **any** size-minimal CE | ESTABLISHED | **`INCOMPLETE`** |
| 4′ | No deg-1 in min CE for \(n\not\equiv 2\), and for \(n=11\) (\(k=1\)) | (implied piece) | **`ESTABLISHED`** |
| 5 | Conjecture B in full \((4,5)\) for \(t\ge 2\) | INCOMPLETE | **`INCOMPLETE`** (unchanged; agreed) |

**Bottom line.** The claimed chain closes deg-1 off residue \(2\) and at \(n=11\). It does **not** presently close residue \(2\) for \(k\ge 2\) (\(n=20,29,\ldots\)). Lemmas A/B are the break: the writeups over-claim; an intermediate Step-1 bound in Lemma B is false; residual tightness and the multi-pair theorem inherit the gaps. No counterexample to the *lemma statements* was found, so they remain unproved candidates, not refuted theorems.

---

## 0) Claimed chain (as packaged)

1. T5 ⇒ deg-1 only possible at \(n\equiv 2\pmod 9\).
2. Ass1 forward ⇒ every such deg-1 in a size-minimal CE is a slack-5 blocker of profile \((5k,5k-1,5k-1,5k-1)\) joined to a 3-point slack-4 nonblocker.
3. Conjecture B in size-minimal CE (single-pair + Lemmas A/B multi-pair) ⇒ that blocker profile never occurs.
4. Therefore \(\delta\ge 2\) in every size-minimal CE.

Exact arithmetic rechecked for all identities used below (\(g\), Diophantine slack \(5\), residual \(g(9t-5)=5t-2\), single-pair \(g(9t-3)=5t-1\), tight-\(R\) slack \(7\), Ass1 sandwich). All numerical identities hold for \(t,k\in[1,40]\).

---

## 1) Step 1 — T5 — `ESTABLISHED`

Prior audit `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/repaired-deg1-t5-t6-audit.md` stands.

- Delete \(\{x,y\}\), restore \(x\): \(\alpha(H)\ge g(n-2)+1\).
- \(g(n)-g(n-2)=1\) iff \(n\not\equiv 2\pmod 9\); \(=2\) iff residue \(2\) (recomputed on this VM).
- Off residue \(2\): contradiction to CE. On residue \(2\): only reaches \(g(n)-1\).

No attack found. Original delete-\(\{y,z\}\) argument remains `REFUTED` and is not used.

---

## 2) Step 2 — Ass1 forward — `ESTABLISHED`

Prior audit `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-equivalence-audit.md` stands under adversarial re-read.

| Subclaim | Audit |
|---|---|
| 3-pt piece profile \((1,1,1,0)\), slack \(4\), deficit \(1\) | `ESTABLISHED` |
| \(\|I\|=9k-1\), \(\alpha(H[I])=5k\) (minimality + safe add of \(x\)) | `ESTABLISHED` |
| Essential partners ⇒ profile \((5k,5k-1,5k-1,5k-1)\), slack \(5\) | `ESTABLISHED` |
| Edge-supported 2-separator; exactly two pieces in min CE | `ESTABLISHED` (uses audited two-piece reduction) |
| Forward equivalence | `ESTABLISHED` |
| Converse ⇒ automatic *minimal* CE | `REFUTED` as automatic (prior; correct) |

**Not claimed by Ass1 alone:** realizability of the blocker, or a deg-1 ban. Ass1 reduces residue-2 deg-1 to the blocker profile.

---

## 3) Step 3 — Conjecture B in size-minimal CE

### 3.1 Single-pair half — `ESTABLISHED`

If \(b=a-1\) via a unique cover pair \(P\), then \(\alpha(I\setminus P)\le a-2=5t-2\).  
\(|I\setminus P|=9t-3\), \(g(9t-3)=5t-1\). So \(\alpha<g\) on a proper subset — forbidden in a size-minimal CE.

Exact for all \(t\ge 1\). No gap.

### 3.2 Conjecture A / B at \(t=1\) — `ESTABLISHED` (inherited)

Concurrent \(r\ge 2\) on \(\|I\|=8\) forces \(\alpha\ge 6\); single-pair banned even in all \((4,5)\) by hereditary \(n\le 7\). Profile \((5,4,4,4)\) impossible. Not reopened here; needed only for \(k=1\).

### 3.3 Lemma A — `INCOMPLETE`

**Statement (candidate).** Stabbing by two concurrent pairs \(\Rightarrow\alpha(R)\le a-2\).

**Easy half** \(\alpha(R)\le a-1\): `ESTABLISHED` (a MIS of \(R\) would avoid both pairs).

**Hard half** (ban \(\alpha(R)=a-1\)): proof as written fails.

#### Gap A1 — unjustified extension

In §1.2 subcase \(W\subset R\): \(M=P_1\cup W\), \(|W|=a-2\), assume \(\alpha(R)=a-1\). Text says:

> Extend \(J'\) to a MIS \(J=J'\cup\{u\}\) of \(R\) (possible as \(\alpha(R)=|J'|+1\)).

False logic. \(\alpha(R)=|W|+1\) guarantees *some* independent set of size \(a-1\), not that **this** \(W\) sits inside a maximum set. \(W\) may be a maximal non-maximum independent set. For \(t=1\) with the impossible slot \(\alpha(R)=4=|R|\) the residual is edgeless so every size-\(3\) set extends; for \(t\ge 2\) (\(|R|=13,22,\ldots\)) the extension step is not justified.

#### Gap A2 — non-exhaustive “surviving roles”

After the shared-\(u\) link, double mid-\(u\) is correctly WS-banned (certificate: \(0\) WS survivors among \(8625\) integer instances — that sub-bit is fine). The remaining midpoint-role branches are dismissed by “same toolkit as \(t=1\)” / four named constructions producing size \(a+1\). No finite branch tree for general \(a\), no invariant that scales the \(t=1\) list, no reduction to an \(8\)-set. Handwave ≠ proof.

#### Gap A3 — certificates out of range

Sanity search restricts to residual size \(4..8\). For Ass1 at \(k=t\ge 2\) one needs \(|R|=9t-5\ge 13\). Monte Carlo with \(0\) lift-\(1\) stabbed samples on small \(R\) does not establish Lemma A at the relevant sizes. (Certificate hist does show lift \(=2\) stabbed survivors — consistent with sharpness of \(\ge 2\), not a proof.)

**Verdict on Lemma A:** statement not refuted; proof **`INCOMPLETE`**. Downgrade from claimed `ESTABLISHED`.

### 3.4 Residual tightness corollary — `INCOMPLETE`

Corollary \(\alpha(R)=g(|R|)=5t-2\) needs Lemma A’s upper bound plus min-CE hereditary lower bound. Arithmetic \(g(9t-5)=5t-2\) and slack-of-tight-\(R\) \(=7\) are correct. Logical status tracks A: **`INCOMPLETE`**.

### 3.5 Lemma B — `INCOMPLETE` (Step-1 intermediate `REFUTED`)

**Statement (candidate).** Two concurrent opposite pairs + tight \(R\) (\(\alpha(R)=g(|R|)\), \(|R|\ge 4\)) \(\Rightarrow\alpha(I)\ge\alpha(R)+3\).

**Base \(|R|=4\):** reduces to Conjecture A’s EE-2 / ME-edge analysis. **`ESTABLISHED`** as a base case.

**General \(|R|\):** proof broken.

#### Gap B1 — Step-1 crude bound is false

Text claims: for \(I_0=\mathrm{core}\cup J\) with \(J\in\mathrm{MIS}(R)\),  
\(\alpha(I_0)\in\{a_0+2,a_0+3,a_0+4\}\).

Justification: EE/ME theorem on \(\mathrm{core}\cup Q\) (\(|Q|=4\)) gives a size-\(6\) witness, then “extend by \(J\setminus Q\)” / “delete at most two obstruction hits.”

**Counterexample to that intermediate claim** (exact, \((4,5)\)):

\[
\mathrm{core}=\{3,6,11,22\},\qquad J=\{-71,-45,-17,40,41,83\},
\]
ambient \(\{0\}\cup\mathrm{core}\cup J\) is \((4,5)\) (WS + every \(4\)-subset has \(\ge 5\) distances). Rays \(\{0,3,6\}\) and \(\{0,11,22\}\) are the concurrent EE edges. \(J\) is AP-free, \(\alpha(J)=6\), but
\[
\alpha(\mathrm{core}\cup J)=7=a_0+1.
\]
So lift \(1\) occurs. The “always \(\ge a_0+2\)” Step-1 claim is **`REFUTED`**.

(Note: this \(J\) is not a *tight* residual — \(g(6)=4<6\) — so it does not refute Lemma B’s conclusion under the tightness hypothesis. It does refute the written bridge from the \(8\)-set theorem to a general \(+2\) floor.)

#### Gap B2 — “at most two obstruction hits” unjustified

Fallback \(\mathrm{core}\cup U\) (\(|U|=2\)) has absolute size \(6\). For \(a_0>4\), reaching \(a_0+2\) requires retaining almost all of \(J\setminus Q\). Cross edges from core into \(J\) can force arbitrarily many deletions; no lemma bounds the hit count by \(2\).

#### Gap B3 — Step-3 “adapt verbatim” from \(t=1\)

Boosting the boundary case \(\alpha(I_0)=a_0+2\) by a point \(v\in B=R\setminus J\) cites named EE-2 / ME-edge constructions with \(J\setminus\{\mathrm{omit}\}\) in place of a \(3\)-set. For large AP-free \(J\setminus\{\mathrm{omit}\}\) the obstruction taxonomy is not shown to be the same finite list as for \(|R_3|=3\). Same scaling failure as A2.

#### Gap B4 — certificates

Tight-\(R\) lift hist \(\{3:8,\,4:355\}\) and base \(253/253\) are Monte Carlo on small residuals (search code: \(Rsize\in[4,8]\)). No coverage of \(|R|\ge 13\). Empirically supportive of the *statement*, not a proof.

**Verdict on Lemma B:** conclusion unrefuted but unproved for \(|R|>4\); proof **`INCOMPLETE`**; Step-1 intermediate **`REFUTED`**.

### 3.6 Multi-pair theorem — further structural hole — `INCOMPLETE`

Even granting A/B for \(r=2\), the writeup says: for any multi-pair cover \(r\ge 2\), pick two pairs and apply A/B on \(R=I\setminus(P_1\cup P_2)\).

**Gap M1 — stabbing for \(r\ge 3\).** Lemma A requires that the *chosen two* pairs stab every MIS of \(I'\). The tax \(b=a-1\) only gives that the *full* matching \(P_1,\dots,P_r\) stabs. If \(r\ge 3\), a MIS may contain \(P_3\) and omit both \(P_1\) and \(P_2\). Then A’s hypothesis fails for that pair choice, and residual tightness is not obtained. The \(t=1\) note handled \(r\ge 3\) by a separate small-set argument; no analogue for general \(t\) appears in the multi-pair theorem.

So the multi-pair half is incomplete for \(r=2\) (A/B gaps) and separately incomplete for \(r\ge 3\) (stabbing mismatch).

### 3.7 Conjecture B in min CE, all \(t\) — `INCOMPLETE`

| Piece | Status |
|---|---|
| \(t=1\) (from A) | `ESTABLISHED` |
| Single-pair, all \(t\) | `ESTABLISHED` |
| Multi-pair, \(t\ge 2\) | `INCOMPLETE` |
| Full B in min CE for all \(t\) | `INCOMPLETE` |

---

## 4) Step 4 — full deg-1 ban — `INCOMPLETE`

**Valid fragment:**

\[
\begin{align*}
n\not\equiv 2 &\xrightarrow{\mathrm{T5}} \text{no deg-1},\\
n=11\ (k=1) &\xrightarrow{\mathrm{Ass1+B}(t=1)} \text{no deg-1}.
\end{align*}
\]

**Invalid as presently proved:**

\[
n=9k+2,\ k\ge 2 \quad\text{— multi-pair B gaps; deg-1 ban `INCOMPLETE`.}
\]

Ass1 forward is not the weak link: every min-CE deg-1 *would* be an Ass1 blocker join. The missing piece is unrealizability of that blocker for \(t=k\ge 2\) inside a size-minimal CE.

Session-report claim “No deg-1 in size-minimal CE (T5 + Ass1+B) / `ESTABLISHED`” and the matching scoreboard rows in `phase9-slack5-blocker-t-ge-2.md` are **over-claims**. Honest status: **`INCOMPLETE`**.

---

## 5) What would close the gap

Minimum repairs (any one path):

1. **Re-prove Lemma A** without assuming \(W\) extends: e.g. work with a maximum \(J\) maximizing \(|J\cap W|\), or derive \(\alpha(R)\le a-2\) from stabbed EE/ME structure by reduction to an \(8\)-set / induction on \(|R|\).
2. **Re-prove Lemma B** without the false \(I_0\) floor: use tightness of \(R\) essentially (edge into every MIS) from the start; do not pass through “always \(\alpha(I_0)\ge a_0+2\)”.
3. **Handle \(r\ge 3\)** separately (force \(\alpha\ge a+1\) from three concurrent pairs, or reduce to a stabbed two-pair subinstance).
4. Or bypass A/B: different kill of Ass1 blockers for \(t\ge 2\) (Ass2 role incompatibility, deletion-restoration with forced \(w\), etc.).

Until then, treat Lemmas A/B and multi-pair B as **`CANDIDATE`/`INCOMPLETE`**, not established.

---

## 6) Independence / method notes

- No OPL or `Erdos-757-Research` lemma files consulted for this verdict.
- Exact `ceil` arithmetic for all \(g\)/slack identities.
- Explicit \((4,5)\) witness for the Lemma B Step-1 refutation constructed and checked (WS + distance count + independence numbers) on this VM.
- Prior `ESTABLISHED` tags for T5, Ass1 forward, Conjecture A/\(B|_{t=1}\), single-pair half accepted after adversarial re-read; A/B for \(t\ge 2\) rejected as established.

---

## 7) Plain-language summary

Off the awkward sizes, lonely points were already banned. At the smallest awkward size (\(11\) points), the expensive blocker those lonely points need cannot exist — that part holds. The new argument tried to ban the same blocker at every larger awkward size by saying “two partner-triples leave a leftover set glued exactly to the \(5/9\) ceiling, and then the free-set jumps by three.” The ceiling-pin and the jump-by-three lemmas are not proved: one proof step assumes every large almost-maximum free set extends by one point (false in general), and another claims a free-set floor that an explicit eleven-point configuration violates. Random checks on small leftovers never saw a counterexample to the *conclusions*, but that is not a proof for the large leftovers residue-\(2\) actually needs. So “every smallest counterexample has minimum degree \(\ge 2\)” remains open for \(n=20,29,\ldots\).
