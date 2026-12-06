import CubicNewton
import CubicEarly
namespace CubicCoordinates
open CubicNormal CubicRepair CubicBasis CubicSeedBridge Polynomial
noncomputable section
def lateP (d : ℕ) (hd : 3 ≤ d) (v : Vec) :
    Expansion 6 (shP d) (dirs d v).1 where
  c j := ∑ i : Fin 7, if i.val < 3 then v i*normalPow (2*i.val) (shP d) j else 0
  support j h := by unfold shP at h; omega
  eval n := by
    simp only [dirs,Finset.sum_mul]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : i.val < 3
    · simp only [hi,if_true,mul_assoc,← Finset.mul_sum]
      rw [expansionP (2*i.val) (by have := i.isLt; omega) (shP d) n]
      simp [pBasis,coordP,shP,hi,  show 2*(n:ℚ)+(5*d-4)+1 = 2*n+5*d-3 by ring] <;> split_ifs <;> omega
    · simp [pBasis,hi,show ¬ i.val < 3 by omega]
def lateQ (d : ℕ) (hd : 3 ≤ d) (v : Vec) :
    Expansion 9 (shQ d) (dirs d v).2 where
  c j := ∑ i : Fin 7, if 3 ≤ i.val then v i*normalPow (2*(i.val-3)+1) (shQ d) j else 0
  support j h := by unfold shQ at h; omega
  eval n := by
    simp only [dirs,Finset.sum_mul]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : 3 ≤ i.val
    · simp only [hi,if_true,mul_assoc,← Finset.mul_sum]
      rw [expansionQ (2*(i.val-3)+1) (by have := i.isLt; omega) (shQ d) n]
      simp [qBasis,coordQ,shQ,hi, show ¬ i.val < 3 by omega, show 2*(n:ℚ)+(5*d-6)+1 = 2*n+5*d-5 by ring] <;> split_ifs <;> omega
    · simp [qBasis,hi,show i.val < 3 by omega]
end
end CubicCoordinates
#print axioms CubicCoordinates.lateQ
