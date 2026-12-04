# Zero-surplus owners

**Status:** `ESTABLISHED` (Type S / Type D; surplus bounds).  
**Phase:** XVI Ass6.  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase16-ot1-ot3-mc1-audit.md`  
**Priors:** MC1, OT1, MidInj.

## Layman

When an owner contributes no surplus midpoint credit, it is either a single private bolt with midpoint outside (Type S), or exactly two privates — one centered at the owner, one with outside midpoint (Type D). Three or more privates always create surplus. Owners that are neither S nor D cannot outnumber the total surplus, which cannot exceed \(Q\).

## Formal

**Definition.** \(E_c=r(c)-1\).

**Theorem.** Under max-weight essential \(C\):
- \(E_c=0\) ⇒ Type **S** (\(\lvert\mathrm{Priv}\rvert=1\), mid in \(I\), owner largest) or Type **D** (two privates: mid \(c\) and mid in \(I\)).
- \(\lvert\mathrm{Priv}(c)\rvert\ge 3\) ⇒ \(E_c\ge 1\).
- \(\#\{c\notin S\cup D\}\le E\le Q\).

**Type D harmonic.** \(2c=a+b\), \(2v=c+y\) ⇒ \(4v=a+b+2y\).

**Type S.** Oriented private \(y<v<c\).

**Non-claim.** Dependency paths in the private forest need not terminate at unmatched (\(p_I\)) points without further proof.
