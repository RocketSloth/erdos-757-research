---
cursor:
  subagentId: "bc-2d60247c-51e9-540b-a766-b0e698977613"
---

# Phase VI audit: essential 00-interior vertices (Erdős #757)

**Auditor**: worker `bc-2d60247c-51e9-540b-a766-b0e698977613`  
**Task**: OL-27 — independently audit the claim that a nonblocking piece with slack \(s\in\{1,2,3\}\) has no essential 00-interior vertex; \(s=4\) is exceptional. Also verify the residue table for those slack values.

**Primary sources / context**:
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-separator-slack-audit.md` (T1–T3, slack budget, tight \(s(m)\) table)
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/two-piece-reduction-audit.md` (exactly two pieces; nonblocker with \(a-d\ge 1\))
- `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase5-user-argument-t1-t3.md`

**Status labels**: `ESTABLISHED` · `CONDITIONAL` · `INCOMPLETE` · `REFUTED`

---

## 0) Claims under audit

**Lemma (no essential 00-interior for small slack).**  
Let \(H_j\) be a piece (in particular a T2-nonblocker) with interior size \(m\), 00-count \(a=\alpha(H[B])\), and slack \(s=9a-5m\in\{1,2,3\}\). Suppose an interior vertex \(x\in B\) lies in every maximum 00-independent set. Deleting \(x\) yields \(a'=a-1\), \(m'=m-1\), and
\[
s'=9a'-5m'=s-4\in\{-3,-2,-1\}<0,
\]
contradicting the hereditary bound \(a'\ge g(m')\) (equivalently \(s'\ge 0\)) on the remaining interior. Hence no such essential \(x\) exists when \(s\le 3\). For \(s=4\) one gets \(s'=0\), so this argument does not forbid essential interiors.

**Residue table.** For \(s=9a-5m\in\{1,2,3,4\}\) (with \(a,m\) nonnegative integers, equivalently when \(a=g(m)=\lceil 5m/9\rceil\)):
\[
\begin{array}{c|cccc}
s & 1 & 2 & 3 & 4\\ \hline
m\bmod 9 & 7 & 5 & 3 & 1
\end{array}
\]

---

## 1) Setup (inherited)

Notation as in the Phase V audits. \(g(n)=\lceil 5n/9\rceil\). In a size-minimal \(\textbf{(C}_{5/9}\textbf{)}\) counterexample, every proper vertex subset induces a non-counterexample, so \(\alpha\ge g\) there.

For a piece with interior \(B\), \(|B|=m\):
- state \(00\) independent sets are exactly the independent sets of \(H[B]\), so \(a=\alpha(H[B])\);
- size-minimality of the global CE ⇒ \(a\ge g(m)\), hence slack \(s=9a-5m\ge 9g(m)-5m\ge 0\);
- an **essential 00-interior vertex** is an \(x\in B\) belonging to every maximum independent set of \(H[B]\).

The nonblocking profile \((a,a,a,d)\) is **not** used in the arithmetic below; it is Phase VI packaging (apply the lemma to leftover-slack nonblockers after T1–T2).

---

## 2) Residue table

### 2.1 Tight case \(a=g(m)\)

Write \(s_{\mathrm{tight}}(m)=9g(m)-5m\). By \(m\bmod 9=r\):

| \(r\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| \(s_{\mathrm{tight}}\) | 0 | 4 | 8 | 3 | 7 | 2 | 6 | 1 | 5 |

Inverting for \(s\in\{1,2,3,4\}\) gives exactly the claimed residues \(7,5,3,1\). Matches the Phase V tight-slack table (independently recomputed here).

| Status | `ESTABLISHED` |
|---|---|

### 2.2 General nonnegative slack of that value

If \(a=g(m)+t\) with \(t\ge 1\), then \(s=s_{\mathrm{tight}}(m)+9t\ge 9\), outside \(\{1,2,3,4\}\).  
If \(a\le g(m)-1\), then \(s\le s_{\mathrm{tight}}(m)-9\le -1<0\).

Therefore any integers \(a,m\ge 0\) with \(s=9a-5m\in\{1,2,3,4\}\) **must** satisfy \(a=g(m)\) and \(m\equiv\) the unique residue above. The “more generally” claim is pure Diophantine — no CE hypothesis needed.

Independently checked: all pairs with \(m\le 500\) and \(s\in\{1,2,3,4\}\) obey the table (222 pairs, 0 failures).

| Status | `ESTABLISHED` |
|---|---|

---

## 3) Essential-interior deletion

### 3.1 Identity \(s'=s-4\)

Essentiality ⇒ \(\alpha(H[B\setminus\{x\}])=a-1\):
- \(\ge a-1\) by deleting \(x\) from a max IS;
- \(\le a-1\) else a max IS of \(B\setminus\{x\}\) would be a max IS of \(B\) avoiding \(x\).

Set \(a'=a-1\), \(m'=m-1\). Then
\[
s'=9(a-1)-5(m-1)=(9a-5m)-4=s-4.
\]

| Status | `ESTABLISHED` |
|---|---|

### 3.2 Contradiction for \(s\in\{1,2,3\}\) (hence for all \(s\le 3\))

Hereditary bound on \(B'=B\setminus\{x\}\): \(a'\ge g(m')\), so \(s'\ge 0\).  
But \(s\in\{1,2,3\}\) ⇒ \(s'\in\{-3,-2,-1\}<0\). Contradiction.

Same arithmetic for \(s=0\): \(s'=-4<0\). So **no essential 00-interior whenever \(s\le 3\)**.

(The user’s phrasing “contradicting minimality on the remaining interior” is slightly loose: \(B'\) need not itself be a counterexample; what fires is the hereditary \(\alpha\ge g\) bound coming from size-minimality of the global CE. Content is correct.)

Residue view (why the drop is fatal): for \(s\in\{1,2,3\}\) one has \(m\equiv 7,5,3\), and in each case \(g(m)=g(m-1)\) (no ceiling jump). Dropping \(a\) by 1 therefore lands strictly below \(g(m')\).

| Status | `ESTABLISHED` (given size-minimal CE ⇒ hereditary \(g\)-bound) |
|---|---|

### 3.3 Exception \(s=4\)

Here \(s'=0\ge 0\): no contradiction. Residue \(m\equiv 1\pmod 9\) **does** jump: \(g(m)=g(m-1)+1\), so \(a'=a-1=g(m')\) exactly when \(a=g(m)\). The remaining interior can be tight; essential vertices are compatible with the slack ledger.

This shows only that **the deletion argument fails to forbid** essential interiors at \(s=4\). It does **not** construct one, nor prove one must exist.

| “\(s=4\) is exceptional for this argument” | `ESTABLISHED` |
|---|---|
| “Essential interiors exist when \(s=4\)” | `INCOMPLETE` (not claimed by the lemma; out of scope) |

---

## 4) Scope / non-issues

- **Nonblocking hypothesis**: unused in §§2–3; the lemma is about any piece’s 00-interior with the given slack. Packaging as a nonblocker lemma is fine after T2.
- **Edge-supported 2-separator / T1–T2**: background for *why* one cares about leftover \(s\in\{1,2,3,4\}\) on a nonblocker; not premises of the arithmetic.
- **Does not kill residues \(\{2,4,6,8\}\)** by itself: only forbids a particular structural feature (essential 00-vertices) on low-slack interiors.
- Ordinary Berge cuts with crossing edges: same `INCOMPLETE` caveat as Phase V (gluing formula).

---

## 5) Scoreboard

| # | Claim | Status |
|---|---|---|
| 1 | Residue table \(s=1,2,3,4\Rightarrow m\equiv 7,5,3,1\pmod 9\) when \(a=g(m)\) | `ESTABLISHED` |
| 2 | Same table for any integers with \(s=9a-5m\in\{1,2,3,4\}\) | `ESTABLISHED` |
| 3 | Essential \(x\) ⇒ \(a'=a-1\), \(s'=s-4\) | `ESTABLISHED` |
| 4 | \(s\in\{1,2,3\}\) ⇒ \(s'<0\), contradicts hereditary \(a'\ge g(m')\) | `ESTABLISHED` |
| 5 | No essential 00-interior for \(s\le 3\) (includes \(s=0\)) | `ESTABLISHED` |
| 6 | \(s=4\) exceptional (deletion gives \(s'=0\), no contradiction) | `ESTABLISHED` |
| 7 | Existence of essential interiors at \(s=4\) | `INCOMPLETE` (not claimed) |

No refutation found.

---

## 6) Plain-English summary

Think of a block’s interior as a pile of vertices with a small **tolerance budget** \(s=9a-5m\) measuring how far the biggest AP-free subset overshoots the raw \(5m/9\) line. Budgets \(1,2,3,4\) can occur only for interiors whose size is \(7,5,3,1\pmod 9\) respectively — that is pure modular arithmetic, and it matches the old tight-slack table.

Now suppose some interior vertex \(x\) is **mandatory**: every maximum AP-free subset of the interior includes \(x\). Delete it. The max AP-free count drops by exactly 1, and the tolerance budget drops by exactly 4. For budgets \(0,1,2,3\) that lands you in negative tolerance — impossible, because every smaller vertex set in a minimal counterexample still has to clear the \(5/9\) bar. So mandatory interior vertices cannot exist at slack \(\le 3\).

At slack \(4\) (interior size \(1\pmod 9\)), deleting the mandatory vertex drops the budget to \(0\) exactly, which is still legal. The ledger does not object. Whether such a mandatory vertex can actually occur in an AP-hypergraph piece is a separate question this argument does not answer.
