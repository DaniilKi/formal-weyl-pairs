import CubicNormal
import CubicSeedCoordinates
namespace CubicCoordinates
open CubicNormal CubicRepair CubicBasis CubicSeedBridge Polynomial
noncomputable section
def fall (n : ℕ) (x : ℚ) := (descPochhammer ℚ n).eval x
theorem fall_nat (j n : ℕ) : fall j n = (n.descFactorial j : ℚ) :=
  descPochhammer_eval_eq_descFactorial ℚ n j
theorem fall_zero (x : ℚ) : fall 0 x = 1 := by simp [fall]
theorem fall_succ (j : ℕ) (x : ℚ) : fall (j+1) x = fall j x*(x-j) := by
  simp [fall,descPochhammer_succ_right] <;> ring
end
end CubicCoordinates
