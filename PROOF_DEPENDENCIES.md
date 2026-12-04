# Proof dependencies — Erdős #757 (Rocket Sloth store)

Independent of OPL. Exact rational arithmetic only.  
**Handoffs:** [RS-0001 correction](PHASE_XXVII_COMPLETE_REPORT.md), [Phase XXVI archive](PHASE_XXVI_COMPLETE_REPORT.md)

## Phase XXVII RS-0001 supersession (pending independent review)

| Claim | Corrected dependency and scope |
|---|---|
| Saturated tree census | Dual tree and a tight minimum vertex cover force the connector/block incidence tree. Private-leaf restriction is false. |
| FDC1 | Haxell–Scott cutoff and row screen, complete dual realizations, incidence-tree census. Exactly ten abstract types, each individually arithmetic. |
| TCP1/2 | Disjoint block cover and Hall on the general incidence forest. |
| Tree/forest TOL1 | Hall on the three pairs, TCP2, exact \(F_7\) exclusion. Does not cover endpoints spread between tree and non-tree types. |
| Tree/forest TOL2 | TOL1, subcubic local capacity and hereditary MidInj (or connectedness plus global edge count). The global count alone fails in abstract disconnected hosts. |
| All-positive deficit credits | Unchanged; depend on parameters and residual deletion identities, not the erroneous shape list. No mixed recovery or density improvement from this correction. |
| Mixed GOL1 and conditional CORE8 matching | Not re-established in RS-0001; separate obstruction dependencies remain subject to audit. |

## Phase XXVI (historical snapshot)

```
Appendix A verbatim 104 ──► ESTABLISHED (104 / 4 tight)
CSR1 circulation 74|E|≤291|U| ──► ESTABLISHED (preserved)
CORE8 B verts = components; 2b≤a ──► CORRECTED/ESTABLISHED
ΣL=53p+2D+600k (no −53z) ──► CORRECTED/ESTABLISHED
Saturated trees 1/1/2/3; TCP1/TCP2; TOL1/TOL2 ──► ESTABLISHED
CLAW9 19/24/372/44/12/32 ──► ESTABLISHED
ECP1 EXT14; GOL1 b≤a/2+r+5e/2 ──► ESTABLISHED
Ass9 t≤8 all-positive ──► ESTABLISHED
Ass10 600k+87a+123R+210e+17p≥72t ──► ESTABLISHED—PARTIAL
Degree row (8,1,2,5,3) ──► UNREALIZABLE
Mixed χ≤8 / universal>9001/17000 ──► INCOMPLETE
```

## Phase XXV (new)

```
XXIV 217-capacity demotion of CSR1 ──► DEMOTED/INVALID
User verbatim 104-case (a≤1,b≤3,c≤2,g≤2; 74F≤rhs) ──► ESTABLISHED (104 pass, 4 tight)
Artificial (0,0,0,0,6) etc. ──► NOT CSR counterexamples
Typed G/S/P network ──► ESTABLISHED (preserved)
CSR1 74|E|≤291|U| ⇒ χ≤8 ⇒ k≥⌈t/8⌉ ──► ESTABLISHED (restored; no Δ≤6 shortcut)
CSR2 17/32 ──► CONDITIONAL (not universal)

CORE8 census 90/169/51068/34/20/14; 37/39/2119/15/10/5 ──► ESTABLISHED
CO1 + vertex-4 bottleneck ⇒ B matching (2b≤a) ──► ESTABLISHED—STRUCTURAL
GCP1 P=max p_K: k≥⌈g/(9P−2)⌉ ──► FRAMEWORK
(t−b)/25 ≥ (t−a/2)/25; α≥252n/475 ──► CONDITIONAL (supersedes 534/1007; NOT universal)

L_K=53p_K−2W_K; ΣL=53p−53z+2D+600k; isolate L=−123 ──► ESTABLISHED
HS(5) ⇒ m≥16 ⇒ L<0 (cutoff 15) ──► ESTABLISHED
7-signature enumerator + 9 degree_rows ──► ESTABLISHED—COMPUTATIONAL
FDC1 ≤10 iso classes ──► ESTABLISHED—STRUCTURAL (realizability may shrink)
L-charging / mixed / universal>9001/17000 ──► FRAMEWORK / INCOMPLETE
```

| Lemma / claim | Depends on | Used by |
|---|---|---|
| Verbatim 104 | typed type bounds | CSR1 |
| CSR1 restored | Ass6 104 sum | CSR2; mixed t_S |
| B matching | CO1; vertex-4; CORE8 census | 252/475 |
| 252/475 | matching; MidInj a≤2t/3; (t−a/2)/25 | conditional density |
| L_K identity | W=53t−D−300k; p_res | Ass5–8 charging |
| m≥16 L<0 | HS(5) 9τ≤2n+2m+1 | FDC1 finiteness |
| FDC1 ≤10 | Ass6 enum; trees r=1..4 | Ass8 charging |

## Phase XXIV (prior; CSR demotion reversed)

```
XXIII circular 104-filter / Δ≤6 CSR bypass / F7 two-center / +P_other / every-size6-x
         ──► DEMOTED (integrity repairs retained except CSR path)
Capacity-first 217 ──► INVALID as CSR demotion (XXV)
CORE8 census + CO1/CO2/CO3 534/1007 ──► census retained; 534/1007 superseded by 252/475
```

## Phase XXIII–XX (preserved digest)

```
Restored NRF1 caps 1/1/1/3 ──► ESTABLISHED; 15/28 CONDITIONAL
Exact recovery Ass2 ──► ESTABLISHED
Profile C isolate+4 ──► not re-run in XXV
HS Thm3(5) / CM1 / XVIII disconnect / t∈{1,2} ban ──► preserved
```

## Preserved priors (do not reopen as REFUTED)

- OL-46 / OL-47: `INCOMPLETE`
- Deg-1 gap: `INCOMPLETE`
- Strict \(5/9\): `INCOMPLETE`
- Self-similar forbids \(c_*>5/9\) only
- Reweighted HY \(h\)-definition: `INCOMPLETE`

## Certificate anchors

- Phase XXV: `data/certificates/phase25-ass1-ass2.json`, `phase25-ass3-core8.json`, `phase25-ass4-ass10.json`
- Phase XXIV: `data/certificates/phase24-*.json`
- Phase XXIII: `data/certificates/phase23-*.json`
