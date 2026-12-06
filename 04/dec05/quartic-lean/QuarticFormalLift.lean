import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace QuarticFormalLift

/-- Combining the three upper-face contributions gives the effective trace factor. -/
theorem traceFactor (k : ℚ) (hk : 17 ≤ k) :
    (37*k^2 + 120*k + 128)/(3*(k+4)*(3*k+8))
    - 3*((7*k+16)/(3*(k+4))) + 3 =
    ((k-8)*(k-4))/(3*(k+4)*(3*k+8)) := by
  have h₁ : k + 4 ≠ 0 := by linarith
  have h₂ : 3*k + 8 ≠ 0 := by linarith
  field_simp
  ring

/-- Nonresonant evaluations identify rational responses at regular indices. -/
theorem extendResponse {K : Type*} [Field K] (p q a b : Polynomial K) (s : Set K)
    (hs : s.Infinite)
    (h : ∀ x ∈ s, p.eval x * b.eval x = a.eval x * q.eval x)
    (z : K) (hq : q.eval z ≠ 0) (hb : b.eval z ≠ 0) :
    p.eval z / q.eval z = a.eval z / b.eval z := by
  have e : p*b = a*q := Polynomial.eq_of_infinite_eval_eq _ _ (hs.mono (by
    intro x hx
    simpa using h x hx))
  apply (div_eq_div_iff hq hb).2
  simpa using congrArg (Polynomial.eval z) e

/-- A polynomial curve with constant derivative gives an exact finite change. -/
theorem finiteChange {K : Type*} [Field K] [CharZero K] (p : Polynomial K) (m w : K)
    (h : p.derivative = Polynomial.C m) : p.eval w = p.eval 0 + m*w := by
  let q := p - Polynomial.C m * Polynomial.X
  have hd : q.derivative = 0 := by simp [q,h]
  have hc := Polynomial.eq_C_of_natDegree_eq_zero (Polynomial.derivative_eq_zero.mp hd)
  have ew : q.eval w = q.coeff 0 := by simpa using congrArg (Polynomial.eval w) hc
  have ez : q.eval 0 = q.coeff 0 := by simpa using congrArg (Polynomial.eval 0) hc
  have he := ew.trans ez.symm
  simpa [q, sub_eq_iff_eq_add] using he

/-- If each correction eventually fixes each input and each row only reads
a finite initial segment, the diagonal limit satisfies every row. -/
theorem rowsAtLimit {α : Type*} (x : ℕ → ℕ → α)
    (row : ℕ → (ℕ → α) → Prop) (reads : ℕ → ℕ) (settled : ℕ → ℕ)
    (stable : ∀ i n, settled i ≤ n → x (n+1) i = x n i)
    (localRow : ∀ d a b, (∀ i < reads d, a i = b i) → row d a → row d b)
    (passes : ∀ d n, d ≤ n → row d (x n)) :
    ∀ d, row d (fun i => x (settled i) i) := by
  have eqLater (i n : ℕ) (h : settled i ≤ n) : x n i = x (settled i) i := by
    induction n, h using Nat.le_induction with
    | base => rfl
    | succ n h ih => exact (stable i n h).trans ih
  intro d
  let n := max d ((Finset.range (reads d)).sup settled)
  apply localRow d (x n) _ _ (passes d n (le_max_left _ _))
  intro i hi
  apply eqLater
  exact le_trans (Finset.le_sup (f := settled) (Finset.mem_range.mpr hi)) (le_max_right _ _)

#print axioms traceFactor
#print axioms extendResponse
#print axioms finiteChange
#print axioms rowsAtLimit
end QuarticFormalLift
