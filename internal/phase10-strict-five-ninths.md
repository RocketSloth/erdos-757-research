---
cursor:
  subagentId: "bc-f0ee18ea-fa02-59db-a1c5-2ee48fcf4fd6"
---

# Phase X Ass6 — Strengthened conjecture \(9\alpha>5n\)

**Status:** `OPEN` / **not assumed true**; **not refuted** by known constructions or Ass5 search  
**Date:** 2026-12-02 (America/Chicago)  
**Independence:** exact arithmetic; no OPL dependency  
**Companion Ass5:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase10-tight-set-search.md`

---

## Layman

The ordinary \(5/9\) ceiling says “you always get at least five free points per nine.” The *strengthened* version says “you never land *exactly* on five-ninths — you always keep a little leftover.” For sizes that are not multiples of nine the two statements are the same. The only new content is: **there is no exact-tight set of size \(9,18,27,\ldots\)**. At nine points this is already proved by a standard transversal inequality. At larger multiples of nine it is open. Known upper-bound constructions (self-similar \(5/9\) tower, Ma–Tang \(4/7\) seed) never touch exact equality on a multiple of nine; they do not refute the strengthening.

---

## Formal statement

Let \(A\) be a \((4,5)\)-set, \(n=|A|\), \(\alpha=\alpha(H(A))\).

**Strengthened conjecture \((C_{5/9}^+)\).**
\[
9\alpha > 5n \qquad\text{i.e.}\qquad \alpha \ge \Bigl\lfloor\frac{5n}{9}\Bigr\rfloor + 1.
\]

Write \(g(n)=\lceil 5n/9\rceil\) (ordinary pointwise form) and
\[
h(n)=\Bigl\lfloor\frac{5n}{9}\Bigr\rfloor+1.
\]

### Equivalence with ordinary ceiling

- If \(n\not\equiv 0\pmod 9\), then \(5n/9\notin\mathbb Z\), so \(h(n)=g(n)\). **Same bound.**
- If \(n=9k\), then \(g(9k)=5k\) and \(h(9k)=5k+1\). **Strengthening asks \(\alpha\ge 5k+1\)**, i.e. forbids exact-tight sets.

So \((C_{5/9}^+)\) ⟺ ordinary \((C_{5/9})\) + “no exact-tight \((4,5)\)-set of size \(9k\)”.

**Do not assume true.** A single exact-tight example refutes \((C_{5/9}^+)\) while leaving ordinary \((C_{5/9})\) intact.

---

## Evidence from constructions (no refutation)

| Construction | \(n\) | \(\alpha\) | \(9\alpha-5n\) | \(h(n)\) | Meets \(9\alpha>5n\)? |
|---|---:|---:|---:|---:|---|
| \(S_K\) (self-similar) | \(11+9K\equiv 2\) | \(7+5K\) | **8** | \(7+5K\) | yes (equality in \(h\)-form) |
| \(A_{\mathrm{base}}\) | 14 | 8 | 2 | 8 | yes |
| Ass5 near-full deletes \(S_K\setminus 2\) pts | \(9(K+1)\) | \(\ge 5(K+1)+1\) | \(\ge 9\) | \(5(K+1)+1\) | yes in all enumerated cases |

Self-similar family realizes the **ordinary** ceiling with equality at every residue-\(2\) size, with constant slack \(8>0\). It never produces \(n\equiv 0\pmod 9\), so it cannot refute \((C_{5/9}^+)\).

Ma–Tang’s \(c_*\le 4/7\) seed has slack \(2>0\).

Ass5 exhaustive checks in these families at \(n\in\{9,18,27,36,54\}\): **0** exact-tight examples; delete-2 windows sit at slack \(9\).

---

## Partial theorems

### Proposition A — no tight 9-set (`ESTABLISHED`)

Every \((4,5)\)-set on \(9\) vertices has \(\alpha\ge 6\).

*Proof.* \((4,5)\Rightarrow\) weak Sidon ⇒ \(m\le n-2=7\) (Ma–Tang Lemmas 2.4–2.5) and \(H\) is linear \(F_7\)-free. Henning–Yeo / Ma–Tang Thm 5.3:
\[
17\tau\le 5n+3m\le 45+21=66\implies \tau\le 3\implies \alpha=n-\tau\ge 6.
\]
Thus \(9\alpha\ge 54>45=5n\). ∎

Consistent with published \(f(9)=6\) (Tao \(C_{5b}\) page citing SK2026).

### Proposition B — HY+\(m\le n-2\) fails to prove strengthening for \(n=18,27,36,\ldots\)

With worst-case \(m=n-2\),
\[
\alpha \ge n-\Bigl\lfloor\frac{5n+3(n-2)}{17}\Bigr\rfloor.
\]
Exact check:

| \(n\) | HY lower | \(g(n)\) | \(h(n)\) | HY ⇒ \(h\)? |
|---:|---:|---:|---:|---|
| 9 | 6 | 5 | 6 | **yes** |
| 18 | 10 | 10 | 11 | no |
| 27 | 15 | 15 | 16 | no |
| 36 | 20 | 20 | 21 | no |
| ≥54 | ≤ ordinary−1 | … | … | no (even ordinary needs sharper tools) |

So the off-the-shelf transversal inequality that kills \(n=9\) **does not** promote to a general proof of \((C_{5/9}^+)\).

---

## Seeking refutations (literature / constructions)

Checked against accessible sources in `internal/erdos-757-sources.md` and Tao \(C_{5b}\):

1. **Self-similar \(5/9\) upper bound** — approaches \(5/9\) from above with slack \(8\); no residue-\(0\) tight example.
2. **Ma–Tang \(4/7\)** — slack \(2\) at \(n=14\); small-\(n\) \(f(n)\) table on Tao’s page for \(6\le n\le 15\) and selected odd \(n\le 21\) never lists a value with \(9f(n)=5n\) (the only multiple of 9 in that range is \(n=9\), where \(f(9)=6>5\)).
3. **GL95 Fibonacci upper bound \(3/5\)** — Fibonacci prefixes fail the Ma–Tang \((4,5)\) test in our checker; not a valid refutation host under the present formalization.
4. **Ass5 computer search** — no tight induced subset in the assigned families.

**No refutation found.** Absence of refutation ≠ proof.

---

## Induction framework: pros / cons vs ceiling \(g\)

Minimal-CE induction for ordinary \((C_{5/9})\) uses \(g(n)=\lceil 5n/9\rceil\) and the jump rule \(g(n)=g(n-1)+1\) precisely on residues \(\{1,2,4,6,8\}\) (`internal/minimal-counterexample-lemmas-draft.md`).

### Pros of switching the working lower bound to \(h(n)=\lfloor 5n/9\rfloor+1\)

1. **Kills exact-tight cores at source.** Candidates T7/T8 (Phase X) manufacture residue-\(0\) pieces with \(\alpha=5k\) on \(9k\) verts. Under \(h\), those pieces are already illegal — no need for overlapping-core matching theory if the strengthening is true.
2. **Same as \(g\) off multiples of 9.** All existing residue-restricted CE lemmas that never use \(n\equiv 0\) transfer verbatim.
3. **Matches extremal slack in \(S_K\).** Self-similar sets meet \(h(n)\) with equality at every \(K\), so \(h\) is sharp infinitely often (on residue 2), just as \(g\) is.
4. **Clean Diophantine:** \(S=9\alpha-5n\ge 1\) uniformly, rather than \(S\ge 0\) with sporadic zeros.

### Cons / risks

1. **Strictly stronger — may be false.** A hypothetical \((4,5)\)-set with \(|T|=18\), \(\alpha=10\) is allowed by ordinary \(g\) and by \(c_*=5/9\), but refutes \(h\). Ass5 did not find one; that is not a proof of nonexistence.
2. **Induction on residue 0 is harder, not easier.** For ordinary \(g\), \(n=9k\) is a *non-jump* size (\(g(9k)=g(9k-1)\)), already excluded as a minimal CE size. Under \(h\), \(h(9k)=5k+1\) and \(h(9k-1)=5k\), so residue 0 **becomes a jump residue** for \(h\). Minimal CEs to \((C_{5/9}^+)\) *could* sit at \(n\equiv 0\pmod 9\), with \(\alpha=5k=h(n)-1\). The CE landscape **grows**, not shrinks.
3. **No HY free lunch past \(n=9\).** Proposition B.
4. **Upper-bound constant unaffected.** Both \(g\) and \(h\) are compatible with \(c_*\le 5/9\); strengthening is about finite exact equality, not the liminf.
5. **Risk of circularity with T7/T8.** Using \(h\) to dismiss tight cores assumes the conjecture those cores were meant to help prove.

### Practical recommendation

Treat \((C_{5/9}^+)\) as a **separate candidate**, not as a drop-in replacement for \(g\) in the minimal-CE machine:

- Keep ordinary \(g\)-induction for the main \(5/9\) program.
- Use Ass5-style existence pressure + structural constraints on residue-0 sets as a **side channel** (if no tight cores exist, T7/T8 become vacuous rather than contradictory).
- Do **not** promote “slack \(\ge 1\) always” to `ESTABLISHED`.

---

## Scoreboard

| Item | Status |
|---|---|
| \((C_{5/9}^+)\): \(9\alpha>5n\) for all \((4,5)\)-sets | **`OPEN` / `CANDIDATE`** |
| Equivalent to “no exact-tight \(9k\)-set” beyond ordinary \(g\) | **`ESTABLISHED`** (arithmetic) |
| No tight 9-set | **`ESTABLISHED`** (HY) |
| Refuted by a known construction | **`NO`** |
| Ass5 search produced a refutation | **`NO`** |
| Safe to assume in Phase X T7/T8 arguments | **`NO`** |

---

## Formal summary

\[
\boxed{\;(C_{5/9}^+)\;\text{remains open; true at }n=9;\text{ unrefuted; not assumed.}\;}
\]
