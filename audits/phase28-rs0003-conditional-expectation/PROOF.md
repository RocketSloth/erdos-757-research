# Conditional profile witnesses without a matroid assumption

A minimum residual cover need not satisfy all three pairs at a center. This lemma turns explicitly listed cover choices into an exact expected credit and a deterministic full cover. It is conditional on the input profile tables. It supplies no theorem that a good distribution always exists.

## CE1 — exact model and pointwise cover

Let H be a finite 3-uniform hypergraph, T a set of degree-three vertices with every edge meeting T at most once, and R=H-T. Write its vertex-disjoint connected components, including isolates, as R_j. All three actual pairs P_t1,P_t2,P_t3 of each t in T must be retained. Fix A subset T, the named centers eligible for omission; T minus A will remain in the cover.

For each j supply a finite nonempty list of literal covers D_jp of R_j, a known exact baseline tau_j=tau(R_j), and nonnegative integer excess c_jp=|D_jp|-tau_j. No completeness of these tables is needed for this lower bound. Draw one profile per component independently from an explicitly supplied probability mass function mu_j; within a component, point choices and pair hits can be arbitrarily correlated. Put D=union_j D_jp and S={t in A: D intersects all three P_ti}. Define F=|S|-sum_j c_jp. Then D union (T minus S) covers every edge of H: residual edges are covered locally; an edge at a retained center meets that center; an edge at an omitted center meets its actual pair. Since the components and T are disjoint, its size is tau(R)+|T|-F. Thus the global recovery credit Q_H=tau(R)+|T|-tau(H) is at least F, and at least E(F). Maximizing only over these profile tables may give a weaker value than Q_H.

## CE2 — eight-term probability with local correlations preserved

For U subset {1,2,3}, let a_jt(U)=sum_p mu_j(p) 1[D_jp intersects union_{i in U} P_ti trivially]. Let E_ti be the event that pair i is unhit by D. The probability of intersection_{i in U} E_ti is product_j a_jt(U), by independence across components only. Inclusion-exclusion gives
Pr(t in S)=sum_{U subset {1,2,3}} (-1)^|U| product_j a_jt(U).
Consequently E(F)=sum_{t in A} Pr(t in S)-sum_j sum_p mu_j(p)c_jp. This is an exact equality for F, and a lower bound for Q_H. Applying independence to the three pair events within one component is unjustified.

An independent computation can instead aggregate each component's joint three-bit pair-hit mask, convolve these distributions by bitwise OR, and read the mass at 111. This retains all within-profile correlations and uses at most eight mask states.

## CE3 — deterministic conditional expectation

Choose any order of the components. Condition previously fixed components on their chosen profiles. For the next component, evaluate the conditional expectation of F after setting it to each profile with strictly positive mu_j(p). The current expectation is their probability-weighted average, so the largest is at least the current expectation. Fix the least indexed maximizing positive-support profile. Repeat. At the end no randomness remains; the integer F is at least the initial expectation and hence at least its ceiling. CE1 supplies the literal full cover. Zero-probability profiles are never needed or selected. This argument does not assume a grouped-center matroid, pairwise-to-global compatibility, or a common one-payment budget.

Let k be the number of components, a=|A| and P the total number of profiles. After local hit-mask preprocessing, a straightforward evaluation costs O(8ak) exact rational operations. Enumerating every candidate once per component costs O(8akP) operations and O(8aP+k+P) storage excluding optional trace output. Rational bit complexity depends on the explicitly encoded probabilities and their products. These bounds are in explicit input size; no compact profile-table construction is supplied for arbitrary hosts.

## CE4 — finite audit and limitations

Use the five pinned paid-support models (tid,B)=(0,319),(10,383),(14,14),(35,447),(39,391), their 419 cost-zero/one profiles (220 zero,199 paid), plus a literal relabeling of the type10 tables to the previously verified 200-point host. For each component give each profile weight lambda^cost, normalized locally, with lambda in {0,1/64,1/16,1/4,1}. At lambda=0 support precisely the zero-cost profiles. Run component-index and decreasing incident named-center count then index orders: exactly 60 runs. Preserve every conditional candidate value, weighted-average identity, maximizing choice, monotone trace, final residual/full cover, selected centers, actual excess, and gap to the inherited finite optimum. Independently recompute all probabilities by OR convolution, not the producer's inclusion-exclusion, and check every candidate and final edge.

Profiles and finite optima inherit pinned prior exact audits; the new checker validates literal cover/packing witnesses and graph identity, not new minimum-cover searches or new geometry. The two-copy graph is bound to PR99's actual integer host through exact edge/label equality. Its maximum centers/heredity/geometry are inherited, not rerun. Its weighted threshold is -11 whereas actual Q is 6 and W=5148>0; it is not a low-slack stress test. Failed tilts/greedy outcomes must be retained rather than asserting equality with the optimum.

The open universal task is to justify local distributions or structural rules with E(F)>=ceil((300tau(R)+300|T|-88n-53m)/300) under the original host hypotheses, including any connected/minimal assumptions used. CE1-CE3 do not establish the existence of such distributions. Both assignments, general weighted/global/prescribed recovery and sharp 5/9 remain open. This is coordinator proof/computation/AI audit, pending distinct mathematical/human/formal/latest-push review. No new universal bound or conjecture solution is claimed.
