import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Group.ForwardDiff
import Mathlib.Algebra.Polynomial.Degree.Defs
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
# Finite arithmetic behind Paper 04 (Sections 2 and 4) and Supplement Theorem 6

TRUST BOUNDARY.  Every declaration below is a statement about natural numbers, rationals or a
polynomial over `ℚ`.  None of them says anything about differential operators.  Each docstring
names the sentence of the paper whose arithmetic it checks.

* `eval_pos_of_forward_differences`, `eval_eq_zero_of_forward_differences`:
  Paper 04, Section 2, "Why finitely many rational calculations certify all n".  If a
  polynomial `P` of degree at most `m` has forward differences `Δ^k P(0) ≥ 0` for `k ≤ m` and
  `P(0) > 0` then `P(n) > 0` for every natural `n`; if all `Δ^k P(0) = 0` then `P(n) = 0` for every `n`.
  (The paper substitutes `r = 15 + 5n` and uses the binomial basis; this is exactly the Newton expansion.)
* `det_degree_bounds`: NUMERAL IDENTITIES ONLY (3*9+3*6 = 45 etc.): the four degree bounds 45, 51, 96, 141 from 9 per P-column
  and 6 per Q-column, as arithmetic; it says nothing about any determinant.
* `residue_degree_contradiction`, `small_D`, `total_degrees_not_dvd`, `gcd_total_degrees`,
  `general_degrees_not_dvd`, `mult_bound`, `bound_class`:  Paper 04, Section 4 (pure arithmetic of the
  exclusion at (16,12) and at the orders (6,9)).
* `fifth_root_contradiction`:  Supplement Theorem 6, last step (rotation argument).
-/

open Polynomial Finset
open scoped fwdDiff

namespace Arith04

/-! ## Newton expansion and the "finitely many values certify all n" principle -/

/-- `Δ` lowers the degree bound: `P(x+1) - P(x)` has degree at most `m` if `P` has degree at most `m+1`. -/
theorem natDegree_taylor_sub_le (P : ℚ[X]) (m : ℕ) (hP : P.natDegree ≤ m + 1) :
    (taylor 1 P - P).natDegree ≤ m := by
  rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [coeff_sub, taylor_coeff]
  rcases Nat.lt_or_ge (m + 1) N with h | h
  · rw [hasseDeriv_eq_zero_of_lt_natDegree P N (by omega),
      coeff_eq_zero_of_natDegree_lt (by omega)]
    simp
  · have hN' : N = m + 1 := by omega
    subst hN'
    have hH : (hasseDeriv (m + 1) P).natDegree ≤ 0 := by
      have := natDegree_hasseDeriv_le P (m + 1)
      omega
    rw [Polynomial.eq_C_of_natDegree_le_zero hH, eval_C, hasseDeriv_coeff]
    simp

theorem fwdDiff_one_eval (P : ℚ[X]) :
    Δ_[(1 : ℚ)] (fun y : ℚ => P.eval y) = fun y : ℚ => (taylor 1 P - P).eval y := by
  funext y
  simp [fwdDiff, taylor_eval]

/-- `m+1` forward differences annihilate a polynomial of degree at most `m`. -/
theorem fwdDiff_iter_vanish (m : ℕ) :
    ∀ P : ℚ[X], P.natDegree ≤ m → ∀ x : ℚ, (Δ_[(1 : ℚ)]^[m + 1] (fun y : ℚ => P.eval y)) x = 0 := by
  induction m with
  | zero =>
    intro P hP x
    rw [Polynomial.eq_C_of_natDegree_le_zero hP]
    simp [fwdDiff]
  | succ m ih =>
    intro P hP x
    rw [Function.iterate_succ_apply, fwdDiff_one_eval]
    exact ih (taylor 1 P - P) (natDegree_taylor_sub_le P m hP) x

/-- Gregory–Newton expansion of a polynomial of degree at most `m` at the natural number `n`. -/
theorem newton_expansion (P : ℚ[X]) (m : ℕ) (hP : P.natDegree ≤ m) (n : ℕ) :
    P.eval (n : ℚ) =
      ∑ k ∈ range (m + 1), (n.choose k : ℚ) * (Δ_[1]^[k] P.eval) 0 := by
  have h := shift_eq_sum_fwdDiff_iter (1 : ℚ) P.eval n 0
  simp only [zero_add, nsmul_eq_mul, mul_one] at h
  rw [h]
  have hzero : ∀ k, m < k → (Δ_[1]^[k] P.eval) 0 = 0 := by
    intro k hk
    obtain ⟨j, rfl⟩ : ∃ j, k = j + (m + 1) := ⟨k - (m + 1), by omega⟩
    rw [Function.iterate_add_apply]
    have h0 : (Δ_[(1 : ℚ)]^[m + 1] (fun y : ℚ => P.eval y)) = fun _ => 0 :=
      funext (fwdDiff_iter_vanish m P hP)
    have hfix : Function.IsFixedPt (Δ_[(1 : ℚ)] : (ℚ → ℚ) → (ℚ → ℚ)) (fun _ => 0) := by
      show fwdDiff (1 : ℚ) (fun _ : ℚ => (0 : ℚ)) = fun _ => 0
      funext x; simp [fwdDiff]
    rw [h0, Function.iterate_fixed hfix]
  have hc : ∀ k, n < k → (n.choose k : ℚ) = 0 := by
    intro k hk; simp [Nat.choose_eq_zero_of_lt hk]
  have e1 : ∑ k ∈ range (n + 1), (n.choose k : ℚ) * (Δ_[1]^[k] P.eval) 0
      = ∑ k ∈ range (n + m + 1), (n.choose k : ℚ) * (Δ_[1]^[k] P.eval) 0 := by
    apply Finset.sum_subset
    · intro k hk; simp only [mem_range] at hk ⊢; omega
    · intro k hk hk'
      simp only [mem_range] at hk hk'
      rw [hc k (by omega)]; simp
  have e2 : ∑ k ∈ range (m + 1), (n.choose k : ℚ) * (Δ_[1]^[k] P.eval) 0
      = ∑ k ∈ range (n + m + 1), (n.choose k : ℚ) * (Δ_[1]^[k] P.eval) 0 := by
    apply Finset.sum_subset
    · intro k hk; simp only [mem_range] at hk ⊢; omega
    · intro k hk hk'
      simp only [mem_range] at hk hk'
      rw [hzero k (by omega)]; simp
  rw [e1, e2]

/-- If `P(0) > 0` and all forward differences `Δ^k P(0)` (`k ≤ m`) are nonnegative, `P(n) > 0` for all `n`. -/
theorem eval_pos_of_forward_differences (P : ℚ[X]) (m : ℕ) (hP : P.natDegree ≤ m)
    (h0 : 0 < P.eval 0) (hk : ∀ k ≤ m, 0 ≤ (Δ_[1]^[k] P.eval) 0) (n : ℕ) :
    0 < P.eval (n : ℚ) := by
  rw [newton_expansion P m hP n, Finset.sum_range_succ']
  have hs : 0 ≤ ∑ k ∈ range m, (n.choose (k + 1) : ℚ) * (Δ_[1]^[k + 1] P.eval) 0 := by
    apply Finset.sum_nonneg
    intro k hk'
    have := hk (k + 1) (by simp only [mem_range] at hk'; omega)
    positivity
  simp only [Nat.choose_zero_right, Nat.cast_one, one_mul, Function.iterate_zero, id_eq]
  linarith

/-- If all forward differences `Δ^k P(0)` (`k ≤ m`) vanish, `P(n) = 0` for all `n`. -/
theorem eval_eq_zero_of_forward_differences (P : ℚ[X]) (m : ℕ) (hP : P.natDegree ≤ m)
    (hk : ∀ k ≤ m, (Δ_[1]^[k] P.eval) 0 = 0) (n : ℕ) : P.eval (n : ℚ) = 0 := by
  rw [newton_expansion P m hP n]
  apply Finset.sum_eq_zero
  intro k hk'
  rw [hk k (by simp only [mem_range] at hk'; omega)]; simp

/-! ## Degree bounds of the four determinants -/

/-- 9 per P-column and 6 per Q-column: the bounds 45, 51, 96, 141 of Paper 04, Section 2. -/
theorem det_degree_bounds :
    3 * 9 + 3 * 6 = 45 ∧ 3 * 9 + 4 * 6 = 51 ∧ (3 * 9 + 4 * 6) + (3 * 9 + 3 * 6) = 96 ∧
      (3 * 9 + 4 * 6) + 2 * (3 * 9 + 3 * 6) = 141 := by
  norm_num

/-! ## Section 4: exclusion arithmetic -/

/-- `s ≥ 2` distinct roots, `deg A ≥ s`, `deg A = D/4`, `D ≤ 2 s` (multiplicities at most 2):
contradiction (Paper 04, Section 4, residue equation `A' - (g'/4g) A = 1`). -/
theorem residue_degree_contradiction (s D a : ℕ) (hs : 2 ≤ s) (hA : s ≤ a) (hD : D = 4 * a)
    (hmult : D ≤ 2 * s) : False := by omega

/-- With at most one distinct root and multiplicities at most 2, `D ∈ {0,1,2}`. -/
theorem small_D (s D : ℕ) (hs : s ≤ 1) (hmult : D ≤ 2 * s) : D = 0 ∨ D = 1 ∨ D = 2 := by omega

/-- For the plane degree pairs `(4(D+4), 3(D+4))` neither degree divides the other. -/
theorem total_degrees_not_dvd (D : ℕ) :
    ¬ (4 * (D + 4) ∣ 3 * (D + 4)) ∧ ¬ (3 * (D + 4) ∣ 4 * (D + 4)) := by
  have hpos : 0 < D + 4 := by omega
  constructor
  · rw [Nat.mul_dvd_mul_iff_right hpos]; omega
  · rw [Nat.mul_dvd_mul_iff_right hpos]; omega

/-- ... and their gcd is `D + 4` (4, 5, 6 for `D = 0, 1, 2`; 16 for `D = 12`). -/
theorem gcd_total_degrees (D : ℕ) : Nat.gcd (4 * (D + 4)) (3 * (D + 4)) = D + 4 := by
  rw [Nat.gcd_mul_right]; norm_num

/-- The three cases `D = 0,1,2` have gcd below 16, so the plane gcd bound makes the Keller map an automorphism. -/
theorem small_gcd_below_sixteen (D : ℕ) (h : D = 0 ∨ D = 1 ∨ D = 2) : D + 4 < 16 := by omega

/-- The extension to orders `(ad, bd)`: total degrees `a(d+D), b(d+D)` with `a, b > 1` coprime:
neither divides the other (Paper 04, Section 4, "Extension to orders (6,9)", with `(a,b) = (2,3)`). -/
theorem general_degrees_not_dvd (a b d D : ℕ) (ha : 1 < a) (hb : 1 < b) (hcop : Nat.Coprime a b)
    (hpos : 0 < d + D) :
    ¬ (a * (d + D) ∣ b * (d + D)) ∧ ¬ (b * (d + D) ∣ a * (d + D)) := by
  constructor
  · rw [Nat.mul_dvd_mul_iff_right hpos]
    intro h
    have := Nat.Coprime.eq_one_of_dvd hcop h
    omega
  · rw [Nat.mul_dvd_mul_iff_right hpos]
    intro h
    have := Nat.Coprime.eq_one_of_dvd hcop.symm h
    omega

/-- gcd of the total degrees `a(d+D), b(d+D)` is `d + D` when `a, b` are coprime. -/
theorem general_gcd (a b d D : ℕ) (hcop : Nat.Coprime a b) :
    Nat.gcd (a * (d + D)) (b * (d + D)) = d + D := by
  rw [Nat.gcd_mul_right, hcop.gcd_eq_one, one_mul]

/-- If all root multiplicities are at most `d - 2` (`d ≥ 1`) and there are `s ≥ 2` distinct roots with
`D / d = deg A ≥ s`, contradiction: `D ≤ (d-2) s < d s ≤ d A = D`. -/
theorem mult_bound (d D s A : ℕ) (hd : 1 ≤ d) (hs : 2 ≤ s) (hA : s ≤ A) (hDA : D = d * A)
    (hmult : D ≤ (d - 2) * s) : False := by
  rcases Nat.lt_or_ge d 2 with h | h
  · have : d = 1 := by omega
    subst this
    simp at hmult hDA
    omega
  · obtain ⟨e, rfl⟩ : ∃ e, d = e + 2 := ⟨d - 2, by omega⟩
    simp only [Nat.add_sub_cancel] at hmult
    have h1 : e * s ≤ e * A := Nat.mul_le_mul_left e hA
    have h2 : (e + 2) * A = e * A + 2 * A := by ring
    omega

/-- For `2 ≤ d ≤ 8` and `D ≤ d - 2` one has `d + D < 16` (necessary condition `d + D ≥ 16` fails). -/
theorem bound_class (d D : ℕ) (h2 : 2 ≤ d) (h8 : d ≤ 8) (hD : D ≤ d - 2) : d + D < 16 := by omega

/-- The chain at `(6,9)` (revised Paper 04, Section 4): all roots simple (`D ≤ s`), and for `s ≥ 2` the residue
equation gives `D = 3 A`, `s ≤ A`.  Then `D ∈ {0,1}`. -/
theorem chain69_D (s D A : ℕ) (hD : D ≤ s) (hs : 2 ≤ s → s ≤ A ∧ D = 3 * A) : D = 0 ∨ D = 1 := by
  by_cases h : 2 ≤ s
  · obtain ⟨h1, h2⟩ := hs h
    omega
  · omega

/-- For `D ∈ {0,1}` the plane degrees `(2(3+D), 3(3+D))` = `(6,9)` or `(8,12)` do not divide one another and have gcd below 16. -/
theorem chain69_degrees (D : ℕ) (hD : D = 0 ∨ D = 1) :
    ¬ (2 * (3 + D) ∣ 3 * (3 + D)) ∧ ¬ (3 * (3 + D) ∣ 2 * (3 + D)) ∧ Nat.gcd (2 * (3 + D)) (3 * (3 + D)) < 16 := by
  rcases hD with rfl | rfl <;> decide

/-! ## Supplement Theorem 6, last step -/

/-- Rotation argument: `ζ` a primitive fifth root of unity, `η³ = ζ²`, and the elliptic multiplier
`ε` of order dividing 2, 4 or 6 (so `ε¹² = 1`).  Then `η = ε` is impossible. -/
theorem fifth_root_contradiction {K : Type*} [Field K] {ζ η ε : K} (hζ : IsPrimitiveRoot ζ 5)
    (hε : ε ^ 12 = 1) (hη : η ^ 3 = ζ ^ 2) (heq : η = ε) : False := by
  subst heq
  have h5 : ζ ^ 5 = 1 := hζ.pow_eq_one
  have h12 : (η ^ 3) ^ 4 = 1 := by rw [← pow_mul]; exact hε
  rw [hη, ← pow_mul] at h12
  -- ζ^8 = 1 and ζ^5 = 1 give ζ^3 = 1, then ζ^6 = 1 and ζ^5 = 1 give ζ = 1
  have h3 : ζ ^ 3 = 1 := by
    have : ζ ^ 8 = ζ ^ 5 * ζ ^ 3 := by ring
    rw [h5, one_mul] at this
    rw [← this]; exact h12
  have h1 : ζ = 1 := by
    have h6 : ζ ^ 6 = 1 := by rw [show 6 = 3 * 2 by rfl, pow_mul, h3, one_pow]
    have : ζ ^ 6 = ζ ^ 5 * ζ := by ring
    rw [h5, one_mul] at this
    rw [← this]; exact h6
  exact hζ.ne_one (by norm_num) h1

end Arith04

#print axioms Arith04.newton_expansion
#print axioms Arith04.eval_pos_of_forward_differences
#print axioms Arith04.eval_eq_zero_of_forward_differences
#print axioms Arith04.det_degree_bounds
#print axioms Arith04.residue_degree_contradiction
#print axioms Arith04.total_degrees_not_dvd
#print axioms Arith04.gcd_total_degrees
#print axioms Arith04.general_degrees_not_dvd
#print axioms Arith04.general_gcd
#print axioms Arith04.mult_bound
#print axioms Arith04.bound_class
#print axioms Arith04.chain69_D
#print axioms Arith04.chain69_degrees
#print axioms Arith04.fifth_root_contradiction
