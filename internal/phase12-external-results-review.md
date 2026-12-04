---
cursor:
  subagentId: "bc-db87289d-d2cd-59ba-8d1b-4af63f59ea82"
---

# Phase XII external results review (no OPL clone)

**Date:** 2026-12-02 (America/Chicago)  
**Scope requested:** Choi “aixiv 2611.03584” + Zenodo “24651310” finite \(f(n)\)/forbidden hypergraphs; erdosproblemaday self-similar “all-depth \((4,5)\)” vs our Ass7 all-\(K\) obligation.

## 0) Executive summary

- **Self-similar all-depth \((4,5)\) appears externally “VERIFIED”.** The erdosproblemaday review page for Problem 757 states that for **every** depth \(K\), the self-similar family \(S_K=\bigcup_{i=0}^K \varphi^i(O)\) is a \((4,5)\)-set and has \(h(S_K)=7+5K\), \(|S_K|=11+9K\), giving \(c\le 5/9\). This includes a **proof sketch** via a fixed point \(L\) and a valuation/level argument reducing checks to a finite depth (they mention \(K\le 12\)), plus heavy brute-force cross-checking at large depths.
  - **Relevance:** this is precisely the missing “Ass7 all-\(K\) \((4,5)\)” item in our workspace. It is currently *external* (not yet ported into our workspace as a proof).
- **Zenodo records exist for small-\(n\) computational classifications and some exact \(f(n)\) values (not necessarily the requested ID).** We found multiple late-2026 Zenodo records about #757, including a brute-force classification of small \(n\) and a construction proving \(f(30)=17\).
- **The requested Choi / Zenodo IDs were not located as stated.** Searches did not find a Choi arXiv/aiXiv preprint “2611.03584” about #757 nor a Zenodo record “24651310” about #757. The closest match for “aiXiv 2611.03584/03585 Choi” appears to concern **Erdős #647**, not #757. So this may be a mis-citation.

## 1) erdosproblemaday: verified self-similar all-depth family

**Source:** `https://erdosproblemaday.com/submission/7bkzb8` (Our review · 2026-10-19; “VERIFIED — c ≤ 5/9”).  

Claims stated there (paraphrased faithfully):

- For every depth \(K\):
  - \(|S_K|=11+9K\),
  - \(S_K\) is a \((4,5)\)-set (i.e. every 4-subset has \(|B-B|\ge 11\)),
  - the largest Sidon subset size is exactly \(7+5K\).
- They report exhaustive integer checks of \((4,5)\) for \(K\le 12\) and very deep brute-force checks of additive-relation localization, plus two independent solvers for the Sidon number up to \(K\le 8\).
- The “every depth by proof” paragraph describes a fixed-point/level representation:
  - with \(L=\frac{27169}{251}\) the fixed point of \(\varphi\),
  - a representation \(251(p-L)=(18/269)^j(251x-27169)\) for \(p=\varphi^j(x)\),
  - and a valuation/level-shifting argument: any additive relation needs two points at its deepest level and is nonzero at its shallowest; size bounds then limit the span (they mention “ten levels”); shifting levels preserves relations, so checking depth 12 covers all depths.

**How this interacts with our workspace status:**

- In-workspace we have:
  - full proof of **3AP localization** (no cross-layer 3AP edges) for all \(K\),
  - DP proof of \(h(S_K)=7+5K\) for all \(K\) once localization is assumed, and
  - only **finite evidence** for \((4,5)\) for all \(K\) (checked \(K\le 6\), plus kdiff=5 witness structure evidence).
- The erdosproblemaday verification (if adopted/ported) would close the remaining “\((4,5)\) for all \(K\)” gap.

**Recommendation (for Rocket Sloth):**

- Treat this as **external imported claim** for now (cite as an external verified result), *or* port the proof into `theory/known_results/self_similar_analysis.md` as an internal proof obligation: formalize their fixed-point/level representation and show that any 4-subset with two independent distance collisions would force a cross-layer additive relation contradicting the level bound.  
- Our new evidence (`self-similar-45-kdiff5-witnesses-*`) suggests a plausible intermediate lemma: kdiff=5 witnesses spanning ≥3 layers must involve overlap points; the level argument might prove that lemma generally.

## 2) Zenodo / other external finite results found (high-signal)

### 2.1 Karam Gill (Zenodo `10.5281/zenodo.24521013`, 2026-11-24)

**Title:** “A 30-point extremizer and compact constructions for Erdős Problem 757”  
**Key items from the Zenodo page text:**

- Proves **\(f(30)=17\)** by giving a 30-point \((4,5)\)-set with Sidon number 17 (ratio \(17/30<4/7\)).
- Proves a family at every depth: \((4,5)\)-sets of size \(12+9k\) with Sidon number \(7+5k\).
- Mentions an exact verifier zip (Python ≥3.10, stdlib-only) for all finite calculations.
- Includes a localization observation: for weak Sidon sets, \((4,5)\) is equivalent to AP-triples being pairwise-intersecting in ≤1 vertex (linearity), i.e. the “weak Sidon + linearity” equivalence.
- Defines \(B^+=B\cup\{2q\}\) where \(q=269\) and \(B=O\) is our 11-point block, and \(S_k^+=B^+\cup\bigcup_{j=1}^k \varphi^j(B)\). (So it extends the self-similar family by an extra point in the outer layer only.)

**Relevance to us:** provides another “all depths” construction (shifted size class), and uses the same block/φ machinery. Might inform the “critical cores” program by giving explicit saturated examples and a localizing congruence proof.

### 2.2 Rustam Salavatov / fortunto2 (Zenodo `10.5281/zenodo.23494596` page; software DOI shows `10.5281/zenodo.23544792`, 2026-10-21)

**Title:** “Erdős Problem #757: no (4,5)-set with Sidon ratio below 4/7 on fewer than 25 points, and the 14-point classification”

From the Zenodo page text:

- Computer-assisted negative results for small \(n\): no \((4,5)\)-set with
  - \((n,h)\in\{(16,\le 9),(18,\le 10),(20,\le 11),(22,\le 12),(23,\le 13)\}\).
- Classification claim: every 14-point \((4,5)\)-set with \(h=8\) has exactly 12 3APs and one of 9 hypergraph types.
- Mentions “exact rank test for realisability” for linear 3-graphs.

**Relevance to us:** strengthens the “no small counterexample shapes” narrative and supports that certain small \(n\) cases are fully computationally settled externally. Also flags “realisability tests” as a key tool; relevant to Phase XI/Phase XII dependency-component + linear-algebra pipeline.

### 2.3 Jonathan Clark (Zenodo `10.5281/zenodo.24547831`, version v3, 2026-11-26)

**Title:** “A short proof that \(f(18)=11\), \(f(20)=12\) and \(f(22)=13\) in Erdős Problem #757”

From the Zenodo page text:

- Gives a human-checkable proof of lower bounds using Henning–Yeo Theorem 6 with strict clause and component decomposition (plus Ma–Tang facts).
- Gives explicit upper-bound constructions via gluing.
- Notes prior computational establishment of some values and positions this as a proof-style derivation.

**Relevance to us:** consistent with our Phase XI/Phase XII theme: keeping constant terms and component-wise tracking matters at \(n=20,22\), exactly our “midpoint-saturated” regime.

## 3) The requested Choi/Zenodo IDs: what we found (and didn’t)

### 3.1 “Choi aiXiv 2611.03584”

**Correction (Phase XIII kickoff):** `aixiv.online/abs/2611.03584` **does** list a Kenny Choi preprint explicitly about **Erdős Problem 757**, titled “Finite Extremal Values and Forbidden Configurations for Erdős Problem 757,” with source “Zenodo `10.5281/zenodo.24651310`”.

- aiXiv page: `https://aixiv.online/abs/2611.03584`
- It claims (per aiXiv abstract) independent reproduction of finite values \(f(16),f(18),f(20),f(22)\), and \(f(30)=17\) using an explicit 30-point construction + Henning–Yeo, plus a classification of “17 minimal forbidden progression hypergraphs through 8 edges.”

**Caveat:** this is an external, non-peer-reviewed, AI-assisted deposit; we have not audited its proofs/code in this Project. Treat as a lead, not a dependency, until independently checked.

### 3.2 “Zenodo 24651310”

The aiXiv page above points to Zenodo record id `24651310` as the source of the Choi preprint. We have not yet fetched its artifacts via Zenodo API and reproduced any of its checks.

**Conclusion:** the record likely exists (per aiXiv), but remains **unaudited** here.

## 4) Action items for Phase XII / Ass7

1. **Decide import policy:** cite the erdosproblemaday all-\(K\) \((4,5)\) verification as an external theorem vs port the proof sketch into our workspace.
2. **Portable proof skeleton for all-\(K\) \((4,5)\):**
   - formalize the “fixed point \(L\)” representation for \(\varphi\),
   - show any distance-collision pattern across layers implies a cross-layer additive relation,
   - prove the “bounded span ⇒ finite check” lemma (shift-level argument),
   - run a small deterministic finite check inside our codebase as a reproducible certificate (analogous to AP-localization).
3. **Optional:** incorporate Gill’s \(B^+\) extension as an additional test family for the Phase XII critical-core machinery (saturated, bounded degree, explicit witnesses).

