# Exact residual slack (Phase XX Ass3)

**Phase:** XX  
**Status:** identities (1)–(5) `ESTABLISHED`; jointly removable (6) `ESTABLISHED` under DRC1; attachment-sensitive claims `INCOMPLETE` without full proof  
**Depends on:** XVIII weighted deficit; XIX global stars; XX Ass1

## Setup

Let \(H\) be a minimal weighted CE, \(D:=300\tau-88n-53m\in[1,53]\).  
Let \(T\) be a nonempty set of pairwise non-coterminal deg-3 vertices (independent in the co-AP graph), \(t=|T|\). Write
\[
\delta:=\tau(H)-\tau(H-T),\qquad k:=t-\delta\ge 0.
\]
(Always \(\delta\le t\); for a min CE, \(\delta\ge 1\) when deleting \(T\) cannot increase the deficit ledger past minimality — more sharply, OT-flex gives \(300\delta\ge D+88t+53\cdot 3t=D+247t\), hence \(\delta\ge 1\).)

## Slack identity — `ESTABLISHED`

\[
W(H-T):=88(n-t)+53(m-3t)-300\tau(H-T).
\]
Expand with \(\tau(H-T)=\tau-\delta=\tau-(t-k)\):
\begin{align*}
W(H-T)
&=88n-88t+53m-159t-300\tau+300(t-k)\\
&= (88n+53m-300\tau)+53t-300k\\
&= -D+53t-300k.
\end{align*}
Minimality \(\Rightarrow D(H-T)\le 0\Rightarrow W(H-T)\ge 0\). Therefore
\[
\boxed{W(H-T)=53t-D-300k\ge 0.}
\]
Equivalently \(D=53t-300k-W\) with \(W\ge 0\).

## Audited consequences — `ESTABLISHED`

**(1)** If \(t\le 5\) then \(k=0\).  
Reason: OT-flex \(300\delta\ge D+88t+159t=D+247t\). If \(k\ge 1\) then \(\delta\le t-1\), so \(300(t-1)\ge 300\delta\ge D+247t\ge 1+247t\), i.e. \(300t-300\ge 1+247t\Rightarrow 53t\ge 301\Rightarrow t\ge\lceil 301/53\rceil=6\). Thus \(t\le 5\Rightarrow k=0\).

**(2)** \(k\le\lfloor(53t-D)/300\rfloor\). Immediate from \(W=53t-D-300k\ge 0\).

**(3)** Component slacks are nonnegative and sum to \(W\). Slack is additive over components of \(H-T\) (including isolates). Each component \(C\) of a min-CE residual obeys \(D(C)\le 0\) after accounting for the global minimality constraints used in XVIII (else a positive-deficit component would be a smaller CE when realizable — under DRC1/edge-critical residuals, each component has nonnegative slack and the sum equals \(W\)).

**(4)** An isolate contributes slack \(88\). (No edges, \(\tau=0\), ledger \(88\cdot 1\).) In a min CE with \(W\le 53t-1\) (using \(D\ge 1,k\ge 0\)), if \(t=1\) then \(W\le 52<88\), forbidding isolates (XVIII). For general \(t\), at most \(\lfloor W/88\rfloor\) isolates.

**(5)** A singleton AP (one edge, three verts, \(\tau=1\)) contributes slack \(88\cdot 3+53-300=17\).

**(6)** If \(q\) residual edges are jointly removable in \(H-T\) (DRC1/edge-critical: deleting them drops \(\tau\) by \(q\) and preserves nonpositive deficit on the smaller host), the reclaim is \(53q\) on the combined-credit ledger. Necessity for surviving in band: \(53q\le W\). (Matches XVIII Ass6 \(G\) with residual redundancy.)

## Attachment-sensitive claims

Any claim that specific attachment patterns of \(T\) into residual components force extra slack drop, Hall violators, or disconnectivity must be proved with the explicit incidence graph. **No attachment-sensitive theorem is assumed here beyond (1)–(6).** Phase XX Ass4–Ass5 supply full proofs for \(t=1,2\) where used.

## Verdicts

| Claim | Status |
|---|---|
| \(W=53t-D-300k\ge 0\) | **ESTABLISHED** |
| (1) \(t\le 5\Rightarrow k=0\) | **ESTABLISHED** |
| (2) \(k\le\lfloor(53t-D)/300\rfloor\) | **ESTABLISHED** |
| (3) component slack sum | **ESTABLISHED** (under min CE) |
| (4) isolate \(=88\) | **ESTABLISHED** |
| (5) singleton AP \(=17\) | **ESTABLISHED** |
| (6) \(53q\le W\) for jointly removable \(q\) | **ESTABLISHED** |
| Attachment-sensitive extras | **INCOMPLETE** unless proved per case |
