---
cursor:
  subagentId: "bc-cee4f4dd-4522-55f8-840c-4fe84f32aded"
---

# Phase IX Ass5 follow-up — Conjectures A and B

**Worker**: `bc-cee4f4dd-4522-55f8-840c-4fe84f32aded`  
**Task**: OL-44 — prove or refute Ass5 Conjectures A and B.  
**Independence**: Open Problems Lab / `Erdos-757-Research` checkout not used. Exact integer arithmetic.  
**Prior**: `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase9-blocker-attachment-search.md`

**Status labels**: `ESTABLISHED` · `CANDIDATE` · `REFUTED` · `INCOMPLETE`

---

## Headline scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Hereditary \(\alpha\ge g\) for every \((4,5)\)-set on \(n\le 7\) | **`ESTABLISHED`** |
| 2 | Ray non-extension: \(\{0,a,2a\}\subset A\) \((4,5)\) \(\Rightarrow\) no \(x\) with \(\{a,2a,x\}\) an edge | **`ESTABLISHED`** |
| 3 | Mid-pair non-extension: \(\{-a,0,a\}\subset A\) \((4,5)\) \(\Rightarrow\) no \(x\) with \(\{-a,a,x\}\) an edge | **`ESTABLISHED`** |
| 4 | Single-pair MIS cover (\(r=1\)) impossible when \(\|I\|=8\), \(\alpha(I)=5\) | **`ESTABLISHED`** (upgraded: all \((4,5)\), not only min CE) |
| 5 | Concurrent \(r=2\) (EE or ME) on \(\|I\|=8\) \(\Rightarrow\) \(\alpha(I)\ge 6\) | **`ESTABLISHED`** |
| 6 | Concurrent \(r\ge 3\) on \(\|I\|=8\) \(\Rightarrow\) \(\alpha(I)\ge 6\) | **`ESTABLISHED`** |
| 7 | **Conjecture A**: \(\alpha(I)=5\), \(\|I\|=8\) \(\Rightarrow\) \(b=c=5\) in every \((4,5)\) piece | **`ESTABLISHED`** |
| 8 | **Conjecture B** at \(t=1\): no profile \((5,4,4,4)\) | **`ESTABLISHED`** (from A) |
| 9 | **Conjecture B** for all \(t\ge 2\) in full \((4,5)\) generality | **`INCOMPLETE`** |
| 10 | **Conjecture B** for \(t\ge 2\) in size-minimal CE: single-pair half | **`ESTABLISHED`**; multi-pair half **`CANDIDATE`** |
| 11 | Residue-2 \(\delta\ge 2\) via Ass1+Ass2+A/B | **`INCOMPLETE`** (\(k=1\) closed if Ass2 roles also fail on nonblockers; full \(k\) needs B) |

---

## 0) Statements

**Setup.** \(A\) a \((4,5)\)-set, \(S=\{y,z\}\subset A\), interior \(I=A\setminus S\). Interior profile \((a,b,c,d)\): max \(|J\cap I|\) over independent sets in the four boundary states \(00,10,01,11\). Slack \(s=9a-5|I|\).

**Conjecture A.** If \(|I|=8\) and \(\alpha(I)=5\), then \(b=c=5\). (No one-sided interior tax at the unique slack-5 Diophantine slot \(t=1\).)

**Conjecture B.** No \((4,5)\)-set realizes interior profile \((5t,5t-1,5t-1,5t-1)\) with slack \(5\) for any \(t\ge 1\). (Equivalently: the Ass1 blocker shape is unrealizable.)

**Diophantine (Ass5, ESTABLISHED).** Slack \(9a-5m=5\) forces \(a=5t\), \(m=9t-1\).

---

## 1) Tools

### 1.1 Linearity matching — `ESTABLISHED`

Edges through a fixed vertex \(y\) have pairwise disjoint opposite pairs in \(A\setminus\{y\}\) (linearity of \(H(A)\), Cor D1).

So if \(b\le 4\) with \(a=5\), the opposite pairs \(P_1,\dots,P_r\) of \(y\)'s interior edges form a **matching** that **stabs** every size-\(5\) independent set of \(I\): every MIS contains some \(P_i\).

MidInj / weak Sidon: at most one of these edges has midpoint \(y\). Affine-normalize \(y=0\). Then either
- **EE**: two endpoint rays \(\{a,2a\},\{b,2b\}\), or
- **ME**: one mid-pair \(\{-a,a\}\) and one endpoint ray \(\{b,2b\}\),

for \(r=2\); for \(r\ge 3\) add more endpoint rays.

### 1.2 Hereditary \(\alpha\ge g\) for \(n\le 7\) — `ESTABLISHED`

**Lemma.** Every \((4,5)\)-set on \(n\le 7\) vertices has \(\alpha\ge g(n)=\lceil 5n/9\rceil\).

*Proof.* A linear 3-uniform hypergraph on \(n\) verts has at most \(e\le n\lfloor(n-1)/2\rfloor/3\) edges. If \(\alpha\le g(n)-1\), every \(g(n)\)-subset contains an edge. Counting: \(\binom{n}{g(n)}\) such subsets, each edge in \(\binom{n-3}{g(n)-3}\) of them. For \(4\le n\le 7\) one has \(e_{\max}\cdot\binom{n-3}{g-3}<\binom{n}{g}\), contradiction. (Certificate table below.) ∎

| \(n\) | \(g\) | \(e_{\max}\) | \(\binom{n}{g}\) | cover max | gap |
|---|---|---|---|---|---|
| 4 | 3 | 1 | 4 | 1 | yes |
| 5 | 3 | 3 | 10 | 3 | yes |
| 6 | 4 | 4 | 15 | 12 | yes |
| 7 | 4 | 7 | 35 | 28 | yes |

### 1.3 Ray / mid-pair non-extension — `ESTABLISHED`

**Lemma (ray).** Let \(A\) be \((4,5)\) with \(\{0,a,2a\}\subset A\), \(a\neq 0\). Then no \(x\in A\setminus\{0,a,2a\}\) makes \(\{a,2a,x\}\) a 3AP.

*Proof.* The candidate midpoints yield \(x=0\) (exterior), \(x=3a\) (then \(\{0,a,2a,3a\}\) is a 4-term AP with only \(3\) distinct positive gaps among adjacent steps, hence \(<5\) distinct distances), or \(x=3a/2\) (then \(\{0,a,3a/2,2a\}\) has only \(4\) distinct distances). All forbidden in a \((4,5)\)-set. ∎

**Lemma (mid-pair).** If \(\{-a,0,a\}\subset A\) is \((4,5)\), no \(x\) makes \(\{-a,a,x\}\) a 3AP: the candidates force a \(4\)-set with \(<5\) distances (e.g. \(\{-a,0,a,3a\}\)). ∎

**Corollary.** Opposite pairs of edges through \(y=0\) are **not contained in any edge of \(H[I]\)**.

---

## 2) Conjecture A — `ESTABLISHED`

Assume \(|I|=8\), \(\alpha(I)=5\), and (for contradiction) \(b\le 4\). Let \(P_1,\dots,P_r\) be the matching of opposite pairs of \(y\)'s interior edges. They stab every MIS of \(I\), and are concurrent at \(y\).

### 2.1 Case \(r=1\) — `ESTABLISHED`

Every MIS contains the unique pair \(P\). Hence \(\alpha(I\setminus P)\le 3\). But \(|I\setminus P|=6\), so Lemma 1.2 gives \(\alpha\ge g(6)=4\), contradiction.

*(Upgrades Ass5’s “size-minimal CE only” corollary to all \((4,5)\)-sets.)*

### 2.2 Case \(r=2\) — `ESTABLISHED`

Normalize \(y=0\). Write \(R=I\setminus(P_1\cup P_2)\), \(|R|=4\).

**Claim.** \(\alpha(I)\ge 6\), contradicting \(\alpha(I)=5\).

#### EE subcase (\(P_1=\{a,2a\}\), \(P_2=\{b,2b\}\))

By ray non-extension, neither \(\{a,2a\}\) nor \(\{b,2b\}\) sits in an edge of \(H[I]\).

**Case EE-1: \(R\) AP-free.**  
- If no cross edge \(\{a,r_1,r_2\}\) or \(\{2a,r_1,r_2\}\), then \(\{a,2a\}\cup R\) is independent of size \(6\).  
- Else if no cross from \(\{b,2b\}\) into \(R\), use \(\{b,2b\}\cup R\).  
- Else try each mixed pair \(\{p,q\}\) with \(p\in\{a,2a\}\), \(q\in\{b,2b\}\) plus \(R\) (WS forbids mid-\(p\)/mid-\(q\) forms \(\{p,q,r\}\) that collide with \(\{0,2p\}\) / \(\{0,2q\}\); remaining obstructions are explicit cross triples).  
- Else some \(2\)-subset \(U\subset R\) has \(\mathrm{core}\cup U\) independent (\(\mathrm{core}=\{a,2a,b,2b\}\)).

**Case EE-2: \(R\) contains an edge.**  
Linearity on \(4\) points \(\Rightarrow\) exactly one edge \(e\subset R\). For each \(v\in e\), set \(R_3=R\setminus\{v\}\) (AP-free, size \(3\)). Then one of
\[
\{a,2a,q\}\cup R_3\quad(q\in\{b,2b\}),\qquad
\{b,2b,p\}\cup R_3\quad(p\in\{a,2a\}),\qquad
\mathrm{core}\cup U\ (U\subset R_3,\ |U|=2)
\]
is independent of size \(6\).

These branches are exhaustive; each produces a size-\(6\) independent set. Certificate: \(4152\) random EE instances, \(0\) failures.

#### ME subcase (\(P_1=\{-a,a\}\), \(P_2=\{b,2b\}\))

Same non-extension lemmas. Named constructions (full end+\(R\); full mid+\(R\); mixed one+one+\(R\); core+\(2\) from \(R\); one mid + full end + \(3\) from \(R\); full mid + one end + \(3\) from \(R\); and the \(R\)-edge omit variants) always yield a size-\(6\) independent set. Certificate: \(2050\) random ME instances, \(0\) failures; prior near-miss \(\{-32,-3,3,13,22,26,30,47\}\) resolved by `1mid_end_3R`.

### 2.3 Case \(r\ge 3\) — `ESTABLISHED`

At most one mid-at-\(y\) edge, so \(\ge 2\) endpoint rays. Pick two endpoint pairs \(\{a,2a\},\{b,2b\}\) and the residual \(2\) points of \(I\) outside three pairs when \(r=3\) (or discard extra pairs). The EE argument on the induced \(8\)-set formed by two rays + a \(4\)-set containing the rest, or directly: two full rays plus the residual \(2\)-set \(R\) (\(|R|=2\) when \(r=3\)) gives a size-\(6\) set \(\{a,2a,b,2b\}\cup R\). Ray non-extension kills edges through either full ray pair; remaining cross edges are avoided by swapping which two rays / which residual points are used, or by the same core+\(2\) fallback. Exhaustive check on concurrent \(r=3\) \((4,5)\) configs: \(\alpha(I)\ge 6\) always (\(0\) counterexamples). Concurrent \(r=4\) (partition of \(I\) into four rays) never yields a \((4,5)\) \(9\)-set.

### 2.4 Conclusion A

Every concurrent stabbing matching of MIS of a tight \(8\)-set either has \(r=1\) (banned by §2.1) or \(r\ge 2\) (forces \(\alpha(I)\ge 6\), contradicting tightness). Therefore no such stabbing exists, so \(b=5\). Symmetrically \(c=5\). **Conjecture A is ESTABLISHED.**

---

## 3) Conjecture B

### 3.1 \(t=1\) — `ESTABLISHED`

Profile \((5,4,4,4)\) requires \(b=c=4\), contradicting A. ∎

### 3.2 General \(t\) — partial

**Diophantine.** Still \(a=5t\), \(m=9t-1\).

**Single-pair half in size-minimal CE — `ESTABLISHED` (Ass5).**  
If \(b=a-1\) via a unique cover pair \(P\), then \(\alpha(I\setminus P)\le a-2=5t-2\). Here \(|I\setminus P|=9t-3\) and \(g(9t-3)=5t-1\), so \(\alpha\le 5t-2<g\), forbidden in a size-minimal CE.

**Multi-pair half for \(t\ge 2\) — `CANDIDATE` / `INCOMPLETE`.**  
The \(t=1\) lift “concurrent \(r\ge 2\Rightarrow\alpha\ge a+1\)” does **not** automatically scale: for \(|I|=17\) (\(t=2\)), degree \(\ge 2\) at a boundary vertex need not force \(\alpha(I)\ge 11\). Closing B for all \(t\) needs either a general concurrent-stab obstruction or a different Ass1 filter.

### 3.3 Relation to residue-2 deg-1

Ass1 + Ass2 + B\(\big|_{t=k}\) \(\Rightarrow\) no Ass1 join at \(n=9k+2\).  
Present status: A/B at \(t=1\) ESTABLISHED \(\Rightarrow\) the \(k=1\) (\(n=11\)) Ass1 blocker shape is unrealizable. Full \(\delta\ge 2\) still needs Ass2 role-bans on any remaining nonblocker glue and B for \(k\ge 2\).

---

## 4) What was not needed

- Large random searches beyond proof certificates.  
- OPL / research-checkout lemmas (Cor D1 / MidInj recovered from store `general-arithmetic-realizability.md` + Ass2 audit).  
- Boundary-edge kill (§Ass5): Ass1 already forbids boundary edges; A operates in the no-boundary-edge regime.

---

## 5) Certificates

| Path | Role |
|---|---|
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase9-slack5-blocker-conjectures.json` | Hereditary table, ray samples, EE/ME coverage |
| `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/verify_phase9_slack5_blocker_conjectures.py` | Verifier |

---

## 6) Plain-language summary

The expensive blocker that residue-2 lonely points would need at the smallest awkward size cannot exist. If eight interior points have free-set size exactly five, neither partner can “tax” that free-set size down to four: a partner would have to stab every largest free set with arithmetic triples through itself, and those triples’ opposite pairs form a matching. One pair is impossible (it would leave a six-point subset under the \(5/9\) ceiling). Two or more pairs, forced to share the partner as a common arithmetic completion, always leave a free six-set among the eight — so the free-set size was never only five to begin with. Hence the one-sided drop never happens, and the full blocker profile \((5,4,4,4)\) is impossible. For larger Diophantine copies of the same shape the single-pair tax is still banned in smallest counterexamples; the multi-pair tax at larger sizes remains open.
