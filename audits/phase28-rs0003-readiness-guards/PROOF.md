# Fixed precedences versus exact signed readiness

A valid cover-change schedule may depend on which preparation is already present. This audit tests a fixed precedence explanation and records the exact Boolean guards for making each change without losing credit. All physical conclusions concern the nine explicit prefix cubes.

## RG1 - exact common-precedence representation test

Let F be a nonempty family of permutations of a finite component set B. Define a strict relation P by a P b iff a precedes b in every permutation in F. As an intersection of strict total orders, P is irreflexive and transitive. Every member of F is a linear extension of P.

F equals the linear extensions of some fixed partial order Q iff F=LE(P). For necessity, every comparison in Q is shared by all orders in LE(Q)=F, so Q is contained in P. Adding comparisons can only remove linear extensions, hence LE(P) is contained in LE(Q)=F. The reverse containment was already shown. Sufficiency takes Q=P. Therefore a displayed order in LE(P) but outside F certifies failure of EVERY fixed partial-order representation of that exact family, not merely one guessed graph. This does not preclude conditional/disjunctive guards.

## RG2 - readiness and the role of signed literals

Use PC's actual component-prefix score Fscore(X)=fully recovered named centers minus actual excess, with all three physical demand pairs and signed old/new hits. For an unperformed component j define g_j(X)=[Fscore(X union{j})>=Fscore(X)] on EVERY X subset B minus{j}. A monotone one-pass schedule is exactly a maximal subset chain whose next-step guard is true. Old hits can disappear, so g_j need not be upward closed.

An all-cube guard is upward closed iff it admits an exact positive-literal DNF. Every positive conjunction/OR is monotone. Conversely, in a finite upward-closed true family, disjoin the conjunctions associated with its inclusion-minimal true sets; every true assignment contains one, and every covered superset is true. A true X contained in a false Y is an explicit counterexample to this representation. This statement concerns the full truth function, not a table where unreachable prefixes are silently treated as dont-cares.

A signed conjunction fixes some components present and some absent. It is an implicant iff all completions satisfy g_j. It is prime iff no literal can be dropped while preserving that property. All prime implicants together give an exact DNF: every true minterm can be generalized finitely to a prime implicant containing it; no implicant covers a false assignment. The empty conjunction represents constant true; the empty disjunction constant false.

## RG3 - complete finite independent audit

For the nine PC order families exhaust all408 permutations, compare common-precedence linear extensions with the210 valid orders, and retain every false-positive schedule with its first physical credit failure. Evaluate38 readiness functions:384 all-cube truth points and1566 signed ternary guard candidates. Include each prefix's independent monotone-reachability status, complete upward-closure violations and physical lost/gained pairs, centers and excess.

The producer exhausts ternary guard patterns and checks literal deletion. The independent checker reconstructs whole literal vertex covers and merges adjacent all-true minterm cubes, with separate full-candidate and truth-table checks. The merge construction is complete by induction on the number of free coordinates: each all-true cube consists of two opposite all-true half-cubes. Uncombined maximal cubes are precisely the prime implicants. Shared code supplies only pin/subprocess/evidence I/O.

## RG4 - bounds, provenance and limits

The exact domain is fixed before execution. Limits:10000 permutations,10000 guard cubes,100000 truth checks; assertions enabled. Retain complete failed fits and negative assignments, or an exact boundary if a cap prevents completeness.

Actual component profiles, exact minima/profile completeness, geometry and earlier radius/path conclusions inherit pinned sources. Whole-cover prefix scores/readiness and the fixed-precedence test are freshly checked; no geometry or arbitrary-cover minimum is recomputed. Off-domain centers remain covered. These finite readiness families do not prove universal scheduling/neutral connectivity, a low-loss distribution or the weighted inequality. Both PhaseXXVIII assignments, general global/prescribed/connected-minimal recovery and sharp5/9 remain open. Coordinator proof/computation/independent AI implementation is distinct from assigned High/Medium execution, human review, formal certification and latest-push approval.
