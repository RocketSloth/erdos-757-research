# Conditional one-paid-pivot activation theorem

The nine literal readiness systems have alternative preparations for one paid cover change. This theorem describes that action protocol exactly, including which prefixes and complete orders are feasible. It assumes the protocol; it does not prove that an arbitrary arithmetic host supplies one.

## PA1 - exact protocol and feasible prefixes

Let U be any finite set of free actions, p a distinct paid pivot, and G a finite family of subsets of U. Set g(X)=1 iff some A in G is contained in X. Every unused free action is always enabled. An unused p is enabled precisely when g(X)=1, where X is the set of completed free actions. Each action is used at most once. After p is used, the remaining free actions remain enabled. This is an abstract activation model; literal cover applicability also requires that its guards match exact nondecreasing recovery credit.

The reachable prefix sets are exactly
F={X:X subset U} union {X union{p}:X subset U and g(X)=1}.
Every free X is reachable. If X contains a preparation group, perform X then p to obtain the corresponding paid prefix. Conversely, if p was enabled earlier at Y contained in X, monotonicity gives g(X)>=g(Y)=1. This proves equality, including empty G (p never enabled) and an empty preparation (p always enabled).

F contains empty, is accessible and is closed under union. Remove p from a nonempty paid prefix, or any element from a free prefix, to prove accessibility. If a union contains p, one of its paid operands already has a preparation group; the union retains that group. If it contains no p it is free. These are action-prefix properties, not a center-set matroid claim.

## PA2 - completion by every enabled-action policy

The full action set U union{p} is feasible iff g(U)=1. Under this assumption, any feasible prefix can be completed by any policy that repeatedly chooses a distinct currently enabled unused action: if a free action is missing, some enabled action exists; if no free action is missing and p remains, g(U)=1 enables p. The action count strictly increases and the finite process cannot stop before full completion. No fairness or independence between preparation groups is needed. If g(U)=0, monotonicity makes g identically false and only free prefixes are feasible; full completion must not be claimed.

## PA3 - exact complete-order count

Write n=|U|. In a uniformly counted permutation of U union{p}, event E_A says p occurs after all members of A. It has frequency1/(|A|+1): all relative orders on A union{p} occur equally often, and p must be last. For a nonempty indexed subfamily J of G, the intersection of its events is E_union(J). Inclusion-exclusion therefore gives
N=(n+1)! sum_{empty!=J subset G} (-1)^(|J|+1)/(1+|union_{A in J} A|).
This uses intersections, not independence of the events. Empty G gives N=0; an empty preparation makes the union event certain. Redundant groups are allowed by the formula; a minimal positive family is used for the finite controls.

An independent exact count conditions on the free set X before p:
N=sum_{X subset U} g(X) |X|! (n-|X|)!.
For each X the two factorials order its prefix and remaining suffix. A subset dynamic program over action sets, and direct permutation enumeration, supply separate checks. A general proof is PA1-PA3; bounded examples do not establish applicability to arbitrary hosts.

## PA4 - literal binding, finite domain and limits

Rebind all nine source protocols to actual component covers and all THREE demand pairs. Retain all198 invalid literal schedules. In the abstract control domain enumerate every Boolean truth table on0..4 free actions:sum_n 2^(2^n)=65814 candidate tables. Filter upward closure completely without assuming its census. For every accepted guard check the exact reachable-prefix family, accessibility, union closure, terminal/full-completion condition and inclusion-exclusion/subset-DP/permutation counts. Constant false/true guards, overlapping preparation groups and unused actions remain in the domain.

Limits:100000 candidate tables,10million subset checks,100000 permutations and100000 rational terms per implementation. Assertions enabled; preserve exact limits/boundaries, commands/version/SHAs/dates/exits/raw-LF logs. Component minima/profile completeness, geometry and earlier radius/guard audits inherit pinned sources; no new geometry or arbitrary-cover minimum is claimed.

The one-paid protocol is local and conditional. The earlier actual two-copy obstruction already forbids universal one-global-payment saturation. Both PhaseXXVIII assignments, host-wide protocol existence/compatibility/weighted low-loss closure, prescribed/connected-minimal recovery and sharp5/9 remain open. Coordinator proof/computation/independent AI implementation is distinct from assigned High/Medium execution, human review, formal certification and latest-push approval.
