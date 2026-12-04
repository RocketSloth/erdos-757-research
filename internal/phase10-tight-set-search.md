---
cursor:
  subagentId: "bc-f0ee18ea-fa02-59db-a1c5-2ee48fcf4fd6"
---

# Phase X Ass5 — Search for exact-tight induced sets (\(9\alpha=5|T|\))

**Status:** `NOT_FOUND_IN_SEARCHED_FAMILIES` (empty search ≠ impossibility)  
**Date:** 2026-12-02 (America/Chicago)  
**Independence:** exact integer / `Fraction` arithmetic; no OPL / Erdos-757-Research checkout on this VM (store-only).  
**Certificate:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/data/certificates/phase10-tight-set-search.json`  
**Script:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/scripts/search_phase10_tight_sets.py`

---

## Layman

A *tight* piece is a \((4,5)\)-set whose free-set size is exactly five-ninths of its size. That forces the size to be a multiple of 9, and the free-set size to be exactly \(5,10,15,20,\ldots\). Phase X wants to know whether any such piece actually appears inside the known constructions (or easy targeted builds). We hunted at sizes 9, 18, 27, 36 (and a bonus 54) inside Ma–Tang’s 14-point set, the self-similar \(O+\varphi\) tower, and some structured splices. **None were tight.** Closest near-misses still sat **one free point above** the \(5/9\) line (slack \(9\)).

---

## Formal definition

An induced subset \(T\subseteq A\) (equivalently a \((4,5)\)-set \(T\)) is **exact-tight** if
\[
|T|=9k\quad\text{and}\quad \alpha\bigl(H(T)\bigr)=5k
\]
for some integer \(k\ge 1\), i.e. \(9\alpha(H(T))=5|T|\).  
Slack: \(S(T):=9\alpha-5|T|\). Tight ⟺ \(S=0\) with \(|T|\equiv 0\pmod 9\).

Search order (as assigned): Ma–Tang → self-similar \(O+\varphi\) → documented extremals → targeted realizability. **No large unrestricted random search.**

---

## Constructions used

| Family | Size | \(\alpha\) | Slack \(9\alpha-5n\) | \((4,5)\) |
|---|---:|---:|---:|---|
| Ma–Tang \(A_{\mathrm{base}}\) | 14 | 8 (exact enum) | 2 | yes |
| \(S_K=\bigcup_{i=0}^K\varphi^i(O)\) | \(11+9K\) | \(7+5K\) (DP + closed form) | **8** (all \(K\)) | yes (\(K\le 3\) rechecked; \(K=0,1\) bit-matched) |
| Fibonacci prefixes | 9–27 | — | — | **no** under Ma–Tang \((4,5)\) (recorded; not used as host) |

Base gadget:
\[
O=\{0,49,75,83,98,101,117,119,121,159,269\},\qquad \varphi(x)=101+\tfrac{18}{269}x.
\]
Self-similar \(\alpha\) computed by the 2-terminal gadget DP of `internal/self-similar-analysis-draft.md`, revalidated here: full \(S_K\) matches \(7+5K\); random delete-2 samples on \(S_1\) match bit enumeration.

---

## Search results (exact)

### Size 9 (target \(\alpha=5\))

| Universe | Enum | \((4,5)\) counted | \(\alpha\) hist | min \(\alpha\) | min slack | tight |
|---|---:|---:|---|---:|---:|---:|
| \(O\) delete-2 | 55 | 55 (hereditary) | \(\{6:23,7:32\}\) | 6 | 9 | **0** |
| \(A_{\mathrm{base}}\) 9-subsets | 2002 | 2002 | \(\{6:118,7:1388,8:496\}\) | 6 | 9 | **0** |
| \(S_1\) 9-subsets | 167960 | 167960 | \(\{6:590,7:36008,8:100941,9:30421\}\) | 6 | 9 | **0** |
| Each layer of \(S_2\) (≅\(O\)) | \(3\times 55\) | — | same as \(O\) | 6 | 9 | **0** |

**Literature lock at \(n=9\).** Henning–Yeo + Ma–Tang \(m\le n-2\) gives
\[
17\tau\le 5\cdot 9+3\cdot 7=66\implies \tau\le 3\implies \alpha\ge 6.
\]
So **no** \((4,5)\)-set of size 9 is tight (`ESTABLISHED`, independent of the computer search). Tao \(C_{5b}\) page / SK2026 also list \(f(9)=6\).

### Size 18 (target \(\alpha=10\))

| Universe | Enum | \(\alpha\) hist | min \(\alpha\) | min slack | tight |
|---|---:|---|---:|---:|---:|
| \(S_1\) delete-2 (gadget DP) | 190 | \(\{11:40,12:150\}\) | 11 | 9 | **0** |
| Two-layer windows \(L_i\cup L_{i+1}\) del-2 | \(3\times 190\) | \(\{11:40,12:150\}\) each | 11 | 9 | **0** |
| Nonadjacent \(9+9\) from \(L_0,L_2\) | \(55^2\) (via additivity) | \(\{12:529,13:1472,14:1024\}\) | 12 | 18 | **0** |

Nonadjacent additivity: no cross-layer AP edges ⇒ \(\alpha(A_9\cup B_9)=\alpha(A_9)+\alpha(B_9)\); since \(\min\alpha(\text{layer-}9)=6\), sum \(\ge 12>10\).

### Size 27 (target \(\alpha=15\))

| Universe | Enum | \(\alpha\) hist | min \(\alpha\) | min slack | tight |
|---|---:|---|---:|---:|---:|
| \(S_2\) delete-2 (DP) | 406 | \(\{16:58,17:348\}\) | 16 | 9 | **0** |

### Size 36 (target \(\alpha=20\))

| Universe | Enum | \(\alpha\) hist | min \(\alpha\) | min slack | tight |
|---|---:|---|---:|---:|---:|
| \(S_3\) delete-2 (DP); parent \((4,5)\) verified | 703 | \(\{21:76,22:627\}\) | 21 | 9 | **0** |

### Bonus size 54 (target \(\alpha=30\))

| Universe | Enum | \(\alpha\) hist | min \(\alpha\) | min slack | tight |
|---|---:|---|---:|---:|---:|
| \(S_5\) delete-2 (DP) | 1540 | \(\{31:112,32:1428\}\) | 31 | 9 | **0** |

### Pattern for \(S_K\) delete-2

Full \(S_K\) has slack \(8\). Deleting two vertices yields sizes \(9(K+1)+2\) wait — \(|S_K|-2=9K+9=9(K+1)\).  
If \(\alpha\) drops by \(1\), new slack \(=9(\alpha-1)-5(n-2)= (9\alpha-5n)+1=9\).  
If \(\alpha\) dropped by \(2\), slack would hit \(0\) (tight). **Observed hist never shows a drop of \(2\)** — only \(\alpha\) or \(\alpha-1\). So these near-full induced subsets are systematically **slack-9**, never tight.

### Targeted realizability (size 9)

- All \(O\) delete-2: min \(\alpha=6\), **0** tight (matches table).
- Midpoint-augmentation from Sidon seeds \(\{0,1,4,10,18\}\), \(\{0,1,4,9,15\}\), \(\{0,2,6,10,17\}\), \(\{0,1,3,7,12\}\), \(\{0,1,4,6,13\}\): choosing 4 pair-midpoints to build a 9-set produced **0** \((4,5)\) realizations in these seeds (hence 0 tight).

No coordinates / AP-hypergraphs / MIS certificates to save — **no hits**.

---

## What was *not* searched

- Unrestricted random \((4,5)\)-sets at these sizes.
- Exhaustive \(S_K\) subsets at large codimension (e.g. all 18-subsets of \(S_2\), \(\binom{29}{18}\) too large under the “no large unrestricted” rule).
- Full classification of all \((4,5)\)-sets of size \(18,27,36\).

---

## Verdict (Ass5)

| Claim | Status |
|---|---|
| Exact-tight induced \(T\) found in Ma–Tang / self-similar / targeted probes at \(|T|\in\{9,18,27,36,54\}\) | **`NOT FOUND`** |
| No \((4,5)\)-set of size 9 is tight | **`ESTABLISHED`** (HY + \(m\le n-2\)) |
| No tight set exists at \(18,27,36\) | **`OPEN`** (search negative only) |

**Empty search ≠ impossibility** for \(k\ge 2\).
