---
cursor:
  subagentId: "bc-005278ed-97c2-52d8-a412-0283e931c2f3"
---

# Phase XX Ass1 — Residual-anchor audit

Supersedes XIX Ass6’s use of \(2n-3m+7t-2z\) as “\(p_{\mathrm{res}}\)”.

Full proof embedded in `/cursor/stores/bc-01a2351e-2815-787a-b8f0-267b562abab6/PHASE_XX_COMPLETE_REPORT.md` §3 and `theory/lemmas/residual_anchor_correction.md`.

**Correct:** \(p_{\mathrm{res}}=n_{\mathrm{live}}-m_{\mathrm{res}}=p+2t-z\); keep \(2c\le p_{\mathrm{res}}\).  
**Wrong (XIX):** \(2n_{\mathrm{live}}-3m_{\mathrm{res}}\) = deg-1 count, not anchors.  
**Cert:** `data/certificates/phase20-ass1-ass3-cm1.json`.
