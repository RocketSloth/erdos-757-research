import Lean

/- Starter algebra only. This is NOT a proof of the weighted bound or Erdős #757. -/
theorem weighted_implies_density (n m tau : Int)
    (hm : m ≤ n) (h : 300 * tau ≤ 88 * n + 53 * m) :
    100 * (n - tau) ≥ 53 * n := by
  omega

#print axioms weighted_implies_density
