import CubicRepair
import OperatorLimit
import MonomialRows
import Mathlib.Tactic

namespace CubicNormal
open PowerSeries FormalOperatorRows LocalOperatorLimit CubicRepair

noncomputable section
abbrev Op (m : ℕ) := Operator ℚ m

/-- A row of shift s, expanded in the falling-factorial basis on monomials. -/
structure Expansion (m : ℕ) (s : ℤ) (p : ℚ → ℚ) where
  c : Fin (m+1) → ℚ
  support : ∀ j, s+j.val < 0 → c j = 0
  eval : ∀ n : ℕ, ∑ j, c j * (n.descFactorial j.val : ℚ) = p n

def atom {m s p} (e : Expansion m s p) : Op m :=
  fun j => monomial (s+j.val).toNat (e.c j)

def zmon (i : ℤ) (c : ℚ) : PowerSeries ℚ := monomial i.toNat c

theorem atom_action {m s p} (e : Expansion m s p) (n : ℕ) (c : ℚ) :
    act (atom e) (monomial n c) = zmon (n+s) (p n*c) := by
  have single (j : Fin (m+1)) :
      atom e j * (derivative (R := ℚ))^[j.val] (monomial n c) =
      monomial (n+s).toNat (e.c j * (n.descFactorial j.val : ℚ) * c) := by
    rw [atom,term_on_monomial,← mul_assoc]
    by_cases hj : n < j.val
    · simp [Nat.descFactorial_of_lt hj]
    by_cases hs : s+j.val < 0
    · simp [e.support j hs]
    have he : (s+(j.val:ℤ)).toNat+(n-j.val) = ((n:ℤ)+s).toNat := by omega
    rw [he]
  simp only [act,single,zmon,← map_sum,← Finset.sum_mul,e.eval]

theorem regular {m s p} (e : Expansion m s p) (n : ℕ) (h : (n:ℤ)+s < 0) : p n = 0 := by
  rw [← e.eval]
  apply Finset.sum_eq_zero
  intro j _
  by_cases hj : n < j.val
  · simp [Nat.descFactorial_of_lt hj]
  · simp [e.support j (by omega)]

theorem compose_atom {m k s u p q} (a : Expansion m s p) (b : Expansion k u q)
    (n : ℕ) :
    act (atom a) (act (atom b) (monomial n 1)) =
      zmon (n+s+u) (p ((n:ℚ)+u) * q n) := by
  rw [atom_action,mul_one]
  by_cases h : (n:ℤ)+u < 0
  · rw [regular b n h,mul_zero]
    simp [zmon,show act (atom a) 0 = 0 from (linearAct (atom a)).map_zero]
  · unfold zmon
    rw [atom_action]
    have he : (((n:ℤ)+u).toNat : ℤ) = n+u := Int.toNat_of_nonneg (by omega)
    have hq : (((n:ℤ)+u).toNat : ℚ) = (n:ℚ)+u := by exact_mod_cast he
    simp only [zmon,he,hq,add_right_comm]

def truncOp {m : ℕ} (v : ℕ → Op m) (N : ℕ) : Op m :=
  fun j => ∑ d ∈ Finset.range (N+1), v d j

theorem trunc_act {m} (v : ℕ → Op m) (N : ℕ) (f : PowerSeries ℚ) :
    act (truncOp v N) f = ∑ i ∈ Finset.range (N+1), act (v i) f := by
  simp only [act,truncOp,Finset.sum_mul]
  rw [Finset.sum_comm]

theorem act_sum {m} (a : Op m) (N : ℕ) (g : ℕ → PowerSeries ℚ) :
    act a (∑ i ∈ Finset.range (N+1),g i) = ∑ i ∈ Finset.range (N+1),act a (g i) :=
  map_sum (linearAct a) _ _

def shP (d : ℕ) : ℤ := 5*d-4
def shQ (d : ℕ) : ℤ := 5*d-6

variable {a : Jet} (P : ∀ i, Expansion 6 (shP i) (a i).1)
  (Q : ∀ j, Expansion 9 (shQ j) (a j).2)

theorem bracket_trunc (N n : ℕ) :
    linearBracket (truncOp (fun i => atom (P i)) N)
      (truncOp (fun i => atom (Q i)) N) (monomial n 1) =
      ∑ i ∈ Finset.range (N+1), ∑ j ∈ Finset.range (N+1),
        zmon ((n:ℤ)+5*(i+j)-10) (productRow i j (a i).1 (a j).2 n) := by
  unfold linearBracket
  simp only [LinearMap.sub_apply, LinearMap.comp_apply]
  change act (truncOp (fun i => atom (P i)) N)
    (act (truncOp (fun j => atom (Q j)) N) (monomial n 1)) -
    act (truncOp (fun j => atom (Q j)) N)
    (act (truncOp (fun i => atom (P i)) N) (monomial n 1)) = _
  simp only [trunc_act,act_sum]
  conv_lhs => lhs; rw [Finset.sum_comm]
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [compose_atom,compose_atom]
  have e₁ : (n:ℤ)+shP i+shQ j = n+5*(i+j)-10 := by unfold shP shQ; omega
  have e₂ : (n:ℤ)+shQ j+shP i = n+5*(i+j)-10 := by omega
  rw [e₁,e₂]
  unfold zmon productRow shP shQ
  push_cast
  rw [← map_sub]
  congr 2 <;> ring

end
end CubicNormal
#print axioms CubicNormal.bracket_trunc
