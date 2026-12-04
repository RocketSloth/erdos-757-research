---
cursor:
  subagentId: "bc-dc975ea2-230a-532b-936c-c2001a607044"
---

# Phase XVI Ass7 — Weighted transversal exchanges

**Auditor:** worker `bc-dc975ea2-230a-532b-936c-c2001a607044`  
**Date:** 2026-12-02 (America/Chicago)

**Certificate / verifier:** `data/certificates/phase16-ot-mc1.json`, `scripts/verify_phase16_ot_mc1.py`  
**Priors:** OT1/OT2; Phase XV EX1.

**Independence:** store-only; exact integers; no OPL. OL-46/47 **`INCOMPLETE`**.

---

## Layman

If two singleton-private owners in a max-weight transversal share an outsider, the exchange lemma already forces a third bolt through both owners. Swapping the two owners for that outsider plus the third bolt’s leftover point keeps a valid same-size hitting set. Weight-maximality then says the two owners together outweigh the replacement pair. That inequality, read with midpoint roles, yields concrete linear constraints along private-forest branches.

---

## Setup

\(C\) max-weight essential min transversal. Singleton-private \(c,d\) share outsider \(x\) on unique privates \(e_c,e_d\). EX1 ⇒ edge \(f=\{c,d,w\}\).

### Proposition (valid exchange) — `ESTABLISHED`

\(C':=(C\setminus\{c,d\})\cup\{x,w\}\) is a transversal of size \(\tau\).

*Proof.* \(\lvert C'\rvert=\tau\). Take any edge \(e\).
- If \(e\) meets \(C\setminus\{c,d\}\), done.
- If \(e\cap C\subseteq\{c,d\}\): private cases \(e=e_c\) or \(e_d\) contain \(x\); the pair case \(e=f\) contains \(w\); no other edge meets \(C\) only inside \(\{c,d\}\) by uniqueness of privates and EX1/linearity. ∎

Certificate: all three pairs among \(\{1094,1202,1272\}\) on \(A_{10}\) (shared \(x=0\)) yield valid \(C'\).

### Corollary (weight inequality) — `ESTABLISHED`

\(W(C)\ge W(C')\) ⇒ \(c+d\ge x+w\).

---

## Midpoint role classification — `ESTABLISHED`

Private edges under OT1 have mid in \(I\) (Type S) or the owner is multi-private. For the forced \(f=\{c,d,w\}\):

| Midpoint of \(f\) | Relation | Inequality sharpening |
|---|---|---|
| \(w\) | \(2w=c+d\) | \(c+d\ge x+w\) ⇒ \(w\ge x\) (with \(c+d=2w\)) |
| \(c\) | \(2c=d+w\) | \(w=2c-d\); if \(c<d\) then combine with \(c+d\ge x+w\) |
| \(d\) | \(2d=c+w\) | \(w=2d-c\); if \(c<d\) then \(d\le 2c-x\) |

**Derivation of \(d\le 2c-x\)** when \(w=2d-c\) and \(c<d\):  
\(c+d\ge x+(2d-c)\) ⇒ \(2c-x\ge d\).

On \(A_{10}\): pair \((1094,1202)\) has force-mid \(1094=c\), so \(w=2c-d=986\); inequality \(2296\ge 986\) holds strictly.

---

## Extensions — partial / `INCOMPLETE` as bound methods

- **Private-forest paths:** chaining OT1 endpoint inequalities along an increasing directed path gives telescoping bounds; no uniform \(Q\)-credit proved.
- **Branches / groups:** at a deg-\(d\) root, \(\binom{d}{2}\) pair exchanges fire; summing \(c_i+c_j\ge x+w_{ij}\) over pairs is valid but overcounts; no closed density gain.
- **Min-weight dual:** \(c+d\le x+w\) for min-weight \(C\).
- **Secondary objectives:** lexicographic (max \(W\), then max second moment, etc.) not developed.

### Coverage check

Every AP affected by deleting \(\{c,d\}\) is either a private through \(x\), the forced \(f\), or already hit by \(C\setminus\{c,d\}\) — covered in the exchange proof.

| Claim | Status |
|---|---|
| Valid \(\{c,d\}\to\{x,w\}\) exchange | **`ESTABLISHED`** |
| \(c+d\ge x+w\) under max-weight | **`ESTABLISHED`** |
| Midpoint role inequalities (incl. \(d\le 2c-x\)) | **`ESTABLISHED`** |
| Forest-wide density upgrade from weighted exchanges | **`INCOMPLETE`** |
