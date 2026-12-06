import CubicRealization
import RepairConsecutive
import RepairGapped

namespace CubicEndpoints
open CubicNormal CubicSeedBridge PowerSeries FormalOperatorRows

def inv : (s : Shape) → CubicMatrix.Inverse s
  | .consecutive => RepairConsecutive.certified
  | .gapped => RepairGapped.certified

/-- A named lift with the prescribed three shift layers and both normal expansions. -/
noncomputable def lift (s : Shape) : CubicRealization.Lift s :=
  CubicRealization.lift s (inv s)

/-- Exact leading coefficients and unit commutator on every rational power series. -/
theorem regular_pair (s : Shape) :
    ∃ (A : Op 6) (B : Op 9),
      A 6 = monomial 2 1 ∧ B 9 = monomial 3 (scalar s)⁻¹ ∧
      ∀ f, act A (act B f) - act B (act A f) = f :=
  CubicRealization.regular_pair s (inv s)

end CubicEndpoints
#check @CubicEndpoints.lift
#check @CubicEndpoints.regular_pair
#print axioms CubicEndpoints.regular_pair
