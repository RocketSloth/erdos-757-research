# Exact profile exchanges and certified local traps

A greedy profile tuple can stop below the best known recovery credit. This audit tests whether changing one or two literal component covers repairs the gap. A complete local no-improvement certificate is different from a proof of global optimality.

## EX1 — exact exchange accounting

Use CE1's finite hypergraph H, degree-three center set T with each edge meeting T at most once, residual components R_j, named subset A of eligible centers, and literal component-cover profiles D_jp with excess c_jp. All three actual residual pairs at every t in A must be retained. For a current tuple p put
h_ti=sum_j 1[D_j,p_j intersects P_ti], S={t in A: all three h_ti>0}, F=|S|-sum_j c_j,p_j.
For a block B of changed components, replace each p_j by q_j. The new counts satisfy
h'_ti=h_ti+sum_{j in B}(1[D_j,q_j intersects P_ti]-1[D_j,p_j intersects P_ti]).
Thus the exact credit change is
Delta F=sum_{t in A}(product_{i=1}^3 1[h'_ti>0]-product_{i=1}^3 1[h_ti>0])-sum_{j in B}(c_j,q_j-c_j,p_j).
This is subtraction of the same literal indicators and costs. It assumes neither additive recoverability of centers nor a matroid nor pairwise-to-global compatibility. Both tuples give the CE1 full cover D union(T minus S), of size tau(R)+|T|-F, so an improvement lowers this witnessed full-cover size by Delta F.

## EX2 — deterministic strict improvement and termination

All profiles in this finite audit have excess in {0,1}. With k components, -k<=F<=|A|. Accept only exchanges with positive integer Delta F. Consequently any sequence has at most |A|+k strict steps. No zero-score cycling is permitted. For arbitrary nonnegative integer profile costs, replace k in this bound by the sum of maximum listed local costs.

At a state enumerate all single-component alternatives p_j!=current_j. Choose the largest new score, breaking ties by (component,profile) in ascending order. Apply it only if it improves F; repeat until the full single scan has no improvement. If the inherited finite optimum is not reached, enumerate all unordered pairs j<l and all alternatives with both profiles changed. Choose the largest score, ties by (j,l,profile_j,profile_l), and accept only a strict improvement. Restart singles after an accepted two-component exchange. Stop at the inherited optimum or when a complete two-component scan has no improvement. The latter, together with the immediately preceding single scan, proves local optimality for the entire listed radius-two neighborhood only.

For profile counts P_j the exact single domain size is sum_j(P_j-1), and the two domain size is sum_{j<l}(P_j-1)(P_l-1). Enumeration is lexicographic, unquotiented and untruncated unless explicitly marked resource-capped. A canonical per-candidate JSON line stores [j,p,new_score] for singles or [j,l,p,q,new_score] for pairs. Each scan certificate gives the SHA256 of this complete ordered stream, count, score histogram, maximum and deterministic best replacement. The independent checker re-enumerates the full stream with different score logic and verifies every value through this digest, not merely the best candidate.

## EX3 — independent finite audit

Start from all 60 exact CE tuples: five named factor domains plus the actual 200-point two-copy type10 host, five tilts/two orders. Search all listed cost-zero/one profiles even if the starting tilt was zero; this is a new deterministic search, not a positive-support CE step. The producer evaluates EX1 with per-pair component contribution deltas. The independent checker reconstructs whole residual covers as vertex bitsets, tests all actual pairs and recomputes all excesses. It also checks every accepted state and full edge-cover witness. Only immutable-pin/subprocess/evidence I/O is shared.

Retain every starting/final gap, scan, accepted move and terminal tuple. Global finite optima, profile completeness/minima and arithmetic geometry inherit pinned PS/BC/AG/CE audits; they are not newly recomputed here. A locally maximal tuple below that inherited optimum is a finite trap for this precise search, not a new global lower bound. Resource limits: five million candidate evaluations in each implementation, 128 accepted strict moves per start, maximum exchange block two. If a cap is reached, preserve the scanned prefix and exact next lexicographic candidate plus unstarted inputs; claim no completeness beyond that prefix.

## EX4 — limits and next obligation

The general statements above are conditional accounting, neighborhood completeness and termination lemmas. They do not show that radius-two local optima are globally optimal, that any bounded exchange radius suffices on arbitrary hosts, or that original weighted thresholds follow. In particular the already verified two-copy host has eight connected components, positive W5148/fullledger10296 and required credit -11; it is not low-slack or connected-minimal evidence. Geometry, maximum-center and hereditary checks are inherited from PR99, not rerun.

Both Phase XXVIII assignments, arbitrary-host weighted/global/prescribed/connected-minimal recovery and sharp5/9 remain open. Coordinator proof/computation/independent AI implementation is distinct from assigned High/Medium desktop execution, independent human review, formal certification and latest-push approval. No universal bound or solved conjecture is claimed.
