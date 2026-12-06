import Mathlib.Tactic

namespace QuarticWords

/-- Coefficient of t^m in (t² D - t⁻²)^j t^n on Laurent monomials.
The derivative term comes from exponent m-1, the multiplication term from m+2. -/
def word : ℕ → ℤ → ℤ → ℤ
  | 0, n, m => if m = n then 1 else 0
  | j+1, n, m => (m-1) * word j n (m-1) - word j n (m+2)

theorem below (j : ℕ) (n m : ℤ) (h : m < n-2*j) : word j n m = 0 := by
  induction j generalizing m with
  | zero => simp [word, show m ≠ n by omega]
  | succ j ih =>
    simp only [word, ih (m-1) (by push_cast at h; omega),
      ih (m+2) (by push_cast at h; omega), mul_zero, sub_zero]

theorem lowest (j : ℕ) (n : ℤ) : word j n (n-2*j) = (-1 : ℤ)^j := by
  induction j with
  | zero => simp [word]
  | succ j ih =>
    simp only [word, Nat.cast_succ]
    rw [below j n _ (by omega), show n-2*((j:ℤ)+1)+2 = n-2*j by omega, ih]
    ring

/-- Multiplication by u^i=t^(-i) reads the original coefficient at m+i.
Weight base equals 4 for P, 3 for Q and 0 for the residual. -/
theorem invisible {base d i n m : ℤ} {j : ℕ}
    (weight : d = base + 5*j - 4*(i + 2*j))
    (late : base + 5*j + 4*(m-n) < d) : word j n (m+i) = 0 := by
  apply below
  omega

/-- A normalized residual past deficit 135+4s is invisible through ordinary shift s. -/
theorem residual_invisible {d i n m s : ℤ} {j : ℕ} (order : j ≤ 27)
    (weight : d = 5*j - 4*(i+2*j))
    (late : 135+4*s < d) (shift : m-n ≤ s) : word j n (m+i) = 0 := by
  apply invisible (base := 0) (d := d) (by simpa using weight)
  omega

theorem first_invisible {d i n m s : ℤ} {j : ℕ} (order : j ≤ 16)
    (weight : d = 4 + 5*j - 4*(i+2*j))
    (late : 84+4*s < d) (shift : m-n ≤ s) : word j n (m+i) = 0 := by
  apply invisible weight
  omega

theorem partner_invisible {d i n m s : ℤ} {j : ℕ} (order : j ≤ 12)
    (weight : d = 3 + 5*j - 4*(i+2*j))
    (late : 63+4*s < d) (shift : m-n ≤ s) : word j n (m+i) = 0 := by
  apply invisible weight
  omega

end QuarticWords

#print axioms QuarticWords.lowest
#print axioms QuarticWords.first_invisible
#print axioms QuarticWords.partner_invisible
#print axioms QuarticWords.residual_invisible
