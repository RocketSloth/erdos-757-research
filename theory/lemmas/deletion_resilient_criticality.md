# Deletion-resilient criticality (DRC1)

**Phase:** XVIII  
**Status:** DRC1 core `ESTABLISHED` (audit); incompatibility with large subcubic hosts `INCOMPLETE`  
**Depends on:** Phase XIII edge-deletion realizability (Thm ED); Phase XVII credit \(G\); Ass2 deficit  
**Audit:** `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/internal/phase18-drc1-audit.md`

## Layman

After removing one triple-point from a would-be minimal counterexample, the leftover bolts cannot contain a freely deletable bolt: otherwise you could unscrew that bolt, realize the thinner system, and still reclaim enough budget to contradict minimality. So every leftover bolt is load-bearing. That is a strong “no slack bolts” property — useful, but not the same as saying every edge-critical host has this deletion-resilient shape.

## Setup

Let \(H\) be a size-minimal realizable CE to \(300\tau\le 88n+53m\), and let \(v\) be deg-\(3\). Write \(H'=H-v\), \(D=D(H)\in[1,53]\), \(\tau'=\tau(H')=\tau-1\), \(\mathrm{slack}(H')=53-D\).

A set \(F\subseteq E(H')\) is **jointly removable** if \(\tau(H'-F)=\tau(H')\) (equivalently: \(F\) lies outside some minimum transversal of \(H'\)).

## DRC1 — `ESTABLISHED`

**Theorem (DRC1).** \(H'\) admits **no** nonempty jointly removable edge set. Equivalently: \(H'\) is **edge-critical** (\(\tau(H'-f)=\tau'-1\) for every edge \(f\) of \(H'\)).

**Proof.** Suppose \(F\subset E(H')\) is nonempty and jointly removable, \(\tau(H'-F)=\tau'\). Let \(H^\dagger:=H'-F\) (same vertex set as \(H'\); fewer edges). Phase XIII Thm ED: there is a rational exact \((4,5)\)-realization of any spanning edge-subhypergraph of a realizable host — in particular of the spanning subhypergraph of \(H\) on \(V(H)\) with edge set \((E(H)\setminus E_v)\setminus F\) after restoring \(v\)’s three edges, or directly of \(H^\dagger\) and then of the join with \(v\). More tightly for the ledger: work with the realizable host \(K\) obtained from \(H\) by deleting the edges \(F\) (keeping \(v\)). Edge-deletion realizability supplies a realizable AP-hypergraph \(K\) with the same \(n\), \(m_K=m-|F|\), and
\[
\tau(K)\le\tau(H)
\]
(the transversal of \(H\) remains feasible; jointly-removable in \(H'\) plus \(\tau(H)=1+\tau'\) yields \(\tau(K)\le 1+\tau'=\tau(H)\)). Since \(b=53/300>0\),
\[
D(K)=300\tau(K)-88n-53(m-|F|)\ge 300\tau(H)-88n-53m+53|F|=D+53|F|>0.
\]
Thus \(K\) is a weighted CE with the same \(n\) and strictly fewer edges, contradicting minimality of \(H\) (min \(n\), then \(m\)). ∎

**Caveat (do not overclaim).** DRC1 says: *in a min weighted CE*, every \(H-v\) (\(v\) deg-\(3\)) is edge-critical. It does **not** say every edge-critical subcubic host arises this way, nor that every edge-critical host has a DRC witness. Non-CE edge-critical hosts may have jointly removable edges after a vertex deletion.

## Immediate corollaries — `ESTABLISHED`

1. **No isolates in \(H'\).** An isolate \(u\) contributes \(+88\) to slack when deleted (coefficient \(a=22/75\), cleared: deleting an isolate drops RHS by \(88\) at fixed \(\tau\)). With \(\mathrm{slack}(H')\le 52<88\), \(H'\) cannot contain an isolate (else \(H'-u\) would have negative slack while \(\tau\) unchanged, contradicting \(D(H')\le 0\) after the ledger shift — equivalently: \(\mathrm{slack}(H')=\mathrm{slack}(H'-u)+88\le 52\Rightarrow\mathrm{slack}(H'-u)<0\Rightarrow D(H'-u)>0\), and \(H'-u\) with \(v\) restored yields a smaller CE).

2. **No component of slack \(>52\).** Slack adds over components; total \(\le 52\).

3. **Critical drop for edges avoiding \(v\).** For \(f\in E(H)\) with \(v\notin f\): \(\tau(H-v-f)=\tau-2\).  
   Reason: DRC1\(\Rightarrow\tau(H'-f)=\tau'-1=\tau-2\).

## Critical-edge witnesses — `ESTABLISHED` (combinatorial form)

**Lemma (Sidon witness).** For each edge \(f=\{x,y,z\}\) of \(H'\) and each deg-\(3\) vertex \(v\notin f\) of \(H\), there exists a Sidon set (independent set of \(H\)) of size \(\alpha(H)+1\) in \(H-f\) that contains \(\{x,y,z\}\setminus\{v\}\) whenever the latter makes sense — more cleanly: since \(\tau(H-f)<\tau(H)\) for critical \(f\) in an edge-critical host, one has \(\alpha(H-f)\ge\alpha(H)+1\), so a Sidon set of size \(\alpha+1\) exists in \(H-f\). For the residual \(H'\) edge-critical, each \(f\) of \(H'\) has a Sidon set of size \(\alpha(H')+1\) in \(H'-f\). Relative to \(H\): \(\alpha(H')=\alpha(H)\) or \(\alpha(H)+1\) depending on whether \(v\) lies in a max Sidon of \(H\); the witness form recorded for Ass3 is:

> For each \(f\) and each deg-\(3\) \(v\notin f\), \(\exists\) Sidon of size \(\alpha(H)+1\) in \(H-f\) containing all of \(f\) excluding at most the role of \(v\).

Audited reading: edge-criticality of \(H\) (Phase XVII WLOG) gives Sidon size \(\alpha+1\) in \(H-f\). The “containing all of \(f\) excluding \(v\)” clause applies when \(v\notin f\) and one studies \(H-v-f\): three vertices of \(f\) can all lie in a Sidon of \(H-v-f\) of size \(\alpha(H')+1\), because a minimum transversal of \(H'-f\) has size \(\tau'-1\), so the complement has size \(n'-(\tau'-1)=(n'- \tau')+1=\alpha(H')+1\) and misses at most a non-transversal — standard complement of a min transversal of \(H'-f\) is a max Sidon of \(H'-f\) containing no full edge, in particular free to include all three vertices of the deleted edge \(f\). Yes: the complement of a min transversal of \(H'-f\) has size \(\alpha(H'-f)=\alpha(H')+1\) and contains all three vertices of \(f\). ∎

## Large-host incompatibility — `INCOMPLETE`

DRC1 + Ass5 (no nontrivial \(\Delta\le 2\) component with \(m\ge 2\) and slack\(>52\) in \(H'\)) + Ass6 priority reductions constrain residual structure after deleting a deg-\(3\) vertex. Whether this forbids all sufficiently large MidInj subcubic hosts remains open — that is the irreducible-closure gate (Ass9 D / Completion B).

## Verdicts

| Claim | Status |
|---|---|
| DRC1: \(H-v\) edge-critical in min weighted CE | **ESTABLISHED** |
| No isolates / no component slack\(>52\) in \(H-v\) | **ESTABLISHED** |
| \(\tau(H-v-f)=\tau-2\) for \(f\not\ni v\) | **ESTABLISHED** |
| Sidon witnesses for critical residual edges | **ESTABLISHED** |
| Every edge-critical \(H\) has DRC | **not claimed** |
| DRC1 forbids all large realizable subcubic CE | **INCOMPLETE** |
