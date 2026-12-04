# Phase V user candidate argument (T1–T3) — verbatim reconstruction for audit

Source: Rocket Sloth Phase V message (2026-12-02). This is the argument to audit; do not treat as established.

## Setup

- \(g(n)=\lceil 5n/9\rceil\)
- \(H\) minimal-cardinality counterexample: \(\alpha(H)=g(n)-1\)
- Edge-supported 2-separator \(B=\{u,v\}\); pieces \(H_i\); \(m_i\) interiors; \(n=2+\sum m_i\)
- Interior counts (do NOT count boundary): \(a_i,b_i,c_i,d_i\) for states 00,10,01,11
- \(\alpha(H)=\max(\sum a_i,\ 1+\sum b_i,\ 1+\sum c_i,\ 2+\sum d_i)\)
- Minimality: \(a_i\ge\lceil 5m_i/9\rceil\)

## T1 claim (00 maximizing for ALL surviving residues, including \(n\equiv 2\))

For \(n\bmod 9\in\{1,4,6,8\}\): \(g(n-2)=g(n)-1\), so \(\sum a_i=\alpha(H)\).

Exceptional case \(n=9k+2\): \(\alpha(H)=5k+1\), \(\sum m_i=9k\).

Suppose \(\sum a_i=5k\). Then \(a_i\ge 5m_i/9\) and sum equality force \(a_i=5m_i/9\) for every \(i\).

Minimality on full piece: \(\alpha(H_i)\ge\lceil 5(m_i+2)/9\rceil=a_i+2\).

Since \(b_i,c_i,d_i\le a_i\), this forces \(d_i=a_i\) for every piece.

Then \(\alpha(H)\ge 2+\sum d_i=5k+2\), contradiction.

Hence \(\sum a_i=5k+1\) also in the \(n\equiv 2\) case, so 00 is maximizing.

## Slack

\(s_i=9a_i-5m_i\). Using T1: \(\sum s_i=9\alpha(H)-5(n-2)\).

Claimed total slack table for residues of minimal counterexamples:

| n mod 9 | total slack |
|---|---|
| 1 | 5 |
| 2 | 9 |
| 4 | 8 |
| 6 | 7 |
| 8 | 6 |

Always <10.

## T2 unique blocking piece

If \(b_i<a_i\), then induced on interiors+\(u\) (exclude \(v\)) has \(\alpha=\max(a_i,1+b_i)=a_i\ge 5(m_i+1)/9\), hence \(s_i\ge 5\). Same if \(c_i<a_i\).

Total slack <10 ⇒ at most one piece with \(s_i\ge 5\).

Some piece must have \(b_i<a_i\) else retaining \(u\) gives \(\alpha(H)+1\). Same for \(c_i\). So both blocks occur in unique \(H_*\).

For others: \(b_i=c_i=a_i\). For \(H_*\): \(b_*<a_*\) and \(c_*<a_*\).

Full piece minimality + \(s_*<10\) ⇒ \(a_*<5(m_*+2)/9\) ⇒ \(\alpha(H_*)\ge a_*+1\), forcing 11-state to achieve ≥\(a_*+1\), and with \(d_*\le\min(b_*,c_*)\) get \(b_*=c_*=d_*=a_*-1\).

Profile: blocking \((a_*,a_*-1,a_*-1,a_*-1)\); others \((a_i,a_i,a_i,d_i)\) with \(d_i\le a_i\).

## T3: no 2-separator when \(n\equiv 1\pmod 9\)

Total slack 5 ⇒ \(s_*=5\), other \(s_i=0\). Zero-slack nonblocking pieces: \(a_i=5m_i/9\), full piece ⇒ \(\alpha(H_i)\ge a_i+2\) ⇒ \(d_i=a_i\). But \(d_*=a_*-1\). Then 11-glue: \(\alpha(H)\ge 2+\sum d_i=2+\sum a_i-1=\alpha(H)+1\). Contradiction.
