# Complete small profile landscapes and neutral-path certificates

A tuple can resist every strict one- or two-component improvement while still reaching a better tuple through neutral changes. This audit separates the size of a simultaneous improving block from the length of a sequence of neutral single-component moves. All conclusions about the two landscapes are finite.

## NL1 — complete product and exact score

Use the pinned PS component-cover tables for (tid,B)=(14,14) and (39,391). Keep every component, including singleton-profile components and residual isolates. For radices P_j, index a tuple p by sum_j p_j product_{l>j} P_l. The ordinary product order is exactly the mixed-radix index order; there are product_j P_j tuples, with no symmetry cut or profile pruning. Those sizes are13824 and196608.

For a tuple form the union D of its literal local covers. For every named center t in the domain retain all THREE actual demand pairs. Set S={t: D hits each of its three pairs} and F=|S|-sum_j c_j,p_j. CE1's full cover is D union(T minus S), where all off-domain centers are retained. Its size is tau(R)+|T|-F. The producer ORs precomputed pair-hit masks; the independent checker instead ORs literal vertex-cover bitsets and directly intersects the three actual pairs. The entire product's score table and histograms are recomputed, not inferred from prior optimum values. This is a new finite profile-table optimum, not a new minimum-cover search over arbitrary covers of H.

## NL2 — minimal simultaneous improving block

For a saved trap p0 let d(p,p0) count component coordinates where the profile indices differ. Exhaust every p in the product and record the joint histogram of (F(p),d(p,p0)). The smallest distance among tuples with F(p)>F(p0) is exactly the minimal number of simultaneous component replacements yielding a strict improvement in this listed table domain: every such replacement has precisely that Hamming support, and the complete enumeration excludes smaller supports. List all nearest improving tuple indices, their counts and literal full-cover witnesses. A displayed improving tuple alone supplies an upper bound, not this lower bound.

## NL3 — two path questions and shortest-path certification

Vertices are all profile tuples; a graph edge changes exactly one component to another listed profile. For a starting score b distinguish:
(a) paths in the induced graph F>=b;
(b) directed paths whose every step has new F>=old F.
These graph definitions differ. For the particular target ANY vertex with F>b, however, existence and shortest distance agree. Given an (a) path, truncate at its first vertex with score>b. Every earlier score is exactly b, so this truncated path is a (b) path. Conversely a (b) path starting at b stays in F>=b. The same argument preserves the length of a shortest path to this first-improvement target. It does not apply to a prescribed higher target, a specified optimum on a larger landscape, or arbitrary comparisons of reachable components.

Run and record both searches separately. Breadth-first search is complete on the explicit finite graph; it discovers vertices by nondecreasing edge distance. Therefore the first strictly higher vertex has shortest path length. A path contains every tuple and literal cover/selected-center/cost witness, with each edge changing exactly one component. A second implementation finds the minimum distance by level-wise graph search and independently checks every reported path. If no higher vertex is reachable, exhaustive reachable-set closure gives the negative certificate; a truncated or capped search does not.

## NL4 — finite scope, resources and provenance

Start from both distinct PR101 terminal tuples in each small model (four starts total), retaining all original CE identities and the earlier50 radius-two trap runs. Complete table rows are [tid,index,score,distance_to_first_trap,distance_to_second_trap], in fixed order. Hashes, complete score/joint histograms, all optimum indices, all nearest improving indices and witnesses are retained. Component minima/profile completeness and original host geometry inherit pinned prior audits; the score table and path/radius questions are freshly checked. No new geometry/full-host minimum-cover computation is claimed.

Bounds per implementation:2million scored tuples,250000 stored table states per model and16million total neighbor lookups. Preserve an exact cursor and frontier if capped; claim no completeness for an unfinished product or graph search. Assertions remain enabled. All source, proof, input13+34 pins, exact commands/version/timestamps/exits/raw-LF logs are retained.

These finite results do not establish universal neutral connectivity, a bounded exchange radius, low-loss distributions, the arbitrary-host weighted inequality or sharp5/9. The original H101 has positive slack; the earlier actual two-copy host is disconnected and positive-slack too. Both PhaseXXVIII assignments, global/prescribed/connected-minimal closure and distinct mathematical/human/formal/latest-push acceptance remain open. This is coordinator proof/computation/independent AI implementation, not assigned High/Medium desktop execution.
