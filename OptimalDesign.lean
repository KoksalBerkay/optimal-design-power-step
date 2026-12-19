import Init

namespace OptimalDesign

def initialNumerator (L : Nat) : Nat := 4 * (L^2 + 1)
def unsafeNumerator (L k : Nat) : Nat := (1 + k)^2 * (L^2 + k^2)
def unsafeDenominator (L k : Nat) : Nat := (L*k)^2

-- The two sides are cross-products with positive denominators.
theorem initial_exact :
    initialNumerator 64 * 1024 = 4097 * 64^2 := by decide

theorem unsafe_exact :
    unsafeNumerator 64 256 * 65536 =
      1122833 * unsafeDenominator 64 256 := by decide

theorem loss_increases : 4097 * 65536 < 1122833 * 1024 := by decide

theorem endpoint_exact :
    (2 * 65^2 : Nat) * 2048 = 4225 * 64^2 := by decide

theorem endpoint_improves : 4225 * 1024 < 4097 * 2048 := by decide

-- Here k is the ratio w'_1/w'_2 under the update; cubing checks
-- the 2/3 exponent for q=2, L=64. The endpoint ratio is L itself.
theorem unsafe_weight_ratio : (256 : Nat)^3 = (64^2)^2 := by decide

theorem endpoint_weight_ratio : (64 : Nat)^2 = 64^2 := by rfl

-- Scalar two-term form of the q=2 trace gap with r1=r+d, r2=r.
theorem two_term_gap (a b r d : Nat) :
    (a * (r + d) * (r + d) + b * r * r) * (a + b) =
      (a * (r + d) + b * r) * (a * (r + d) + b * r) + a * b * d * d := by
  simp only [Nat.add_mul, Nat.mul_add]
  ac_rfl

#print axioms initial_exact
#print axioms unsafe_exact
#print axioms loss_increases
#print axioms endpoint_exact
#print axioms endpoint_improves
#print axioms unsafe_weight_ratio
#print axioms endpoint_weight_ratio
#print axioms two_term_gap

end OptimalDesign
