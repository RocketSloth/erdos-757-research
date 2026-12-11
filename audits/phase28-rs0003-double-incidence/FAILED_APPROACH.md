# Rejected uniform six-point template

Producer attempt1 stopped with exit1 at the bijection assertion for tid21/boundary29. It had assumed all six-point branches were relabelings of family A. The actual residual{29,98,99},x32 pairs{29,95}/{96,97},y35 pairs{95,96}/{97,98} has a different activation-preserving template:the y-neighbor96 of the endpoint95 is not in the residual triple. The assertion prevented a false bijection from being certified. This was a failed template-transfer assumption,not a floating-point or timeout result.

Original producer/I/O/proof bytes are preserved in attempt1-sources with equality hashes in attempt1-sources-manifest.json. certificates-attempt1.json and its stdout/stderr retain the exact Python/executable/version/argv/date/exit/source hashes. To reproduce the rejection,use an isolated base0e757449f2afc6cf0740cf4bcf90c94555e6ad55 checkout,restore the archived files at their original paths,retain the dated gate/input pins,and run python3 -I -B scripts/construct_rs0003_double_incidence.py --emit. No historical source is overwritten here.

The corrected proof handles two nonisomorphic activation-preserving families with equal four-state profiles. Every occurrence carries a complete exact bijection to A or B,independently checked. The original unqualified claim is superseded;the failed record stays public.
