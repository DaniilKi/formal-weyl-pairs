import Mathlib.Tactic

namespace CubicPolyCheck

abbrev Coeffs := List ℚ

def ev (a : Coeffs) (z : ℚ) : ℚ := a.foldr (fun c v => c + z*v) 0

def plus : Coeffs → Coeffs → Coeffs
  | [], b => b
  | a, [] => a
  | c::a, d::b => (c+d) :: plus a b

def times (c : ℚ) (a : Coeffs) : Coeffs := a.map (c*·)

def mul : Coeffs → Coeffs → Coeffs
  | [], _ => []
  | c::a, b => plus (times c b) (0 :: mul a b)

def sub (a b : Coeffs) := plus a (times (-1) b)

def pw (a : Coeffs) : ℕ → Coeffs
  | 0 => [1]
  | n+1 => mul (pw a n) a

def subst (a b : Coeffs) : Coeffs := a.foldr (fun c v => plus [c] (mul b v)) []

def total (f : ℕ → Coeffs) : ℕ → Coeffs
  | 0 => []
  | n+1 => plus (total f n) (f n)

@[simp] theorem ev_nil (z : ℚ) : ev [] z = 0 := rfl
@[simp] theorem ev_cons (a : ℚ) (b : Coeffs) (z : ℚ) : ev (a::b) z = a+z*ev b z := rfl

@[simp] theorem ev_plus (a b : Coeffs) (z : ℚ) : ev (plus a b) z = ev a z + ev b z := by
  induction a generalizing b with
  | nil => simp [plus]
  | cons c a ih => cases b <;> simp [plus,ih] <;> ring

@[simp] theorem ev_times (c : ℚ) (a : Coeffs) (z : ℚ) : ev (times c a) z = c*ev a z := by
  induction a with
  | nil => simp [times]
  | cons b a ih => simp only [times,List.map_cons,ev_cons]; change _ + z*ev (times c a) z = _; rw [ih]; ring

@[simp] theorem ev_mul (a b : Coeffs) (z : ℚ) : ev (mul a b) z = ev a z*ev b z := by
  induction a with
  | nil => simp [mul]
  | cons c a ih => simp [mul,ih]; ring

@[simp] theorem ev_sub (a b : Coeffs) (z : ℚ) : ev (sub a b) z = ev a z-ev b z := by simp [sub]; ring
@[simp] theorem ev_pw (a : Coeffs) (n : ℕ) (z : ℚ) : ev (pw a n) z = (ev a z)^n := by
  induction n with
  | zero => simp [pw]
  | succ n ih => simp [pw,ih,pow_succ]

@[simp] theorem ev_subst (a b : Coeffs) (z : ℚ) : ev (subst a b) z = ev a (ev b z) := by
  induction a with
  | nil => rfl
  | cons c a ih =>
    change ev (plus [c] (mul b (subst a b))) z = _
    simp [ih]

@[simp] theorem ev_total (f : ℕ → Coeffs) (n : ℕ) (z : ℚ) :
    ev (total f n) z = ∑ i ∈ Finset.range n, ev (f i) z := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp [total,ih,Finset.sum_range_succ]

def zeroTest (a : Coeffs) : Bool := a.all (· == 0)
theorem zeroTest_sound {a : Coeffs} (h : zeroTest a = true) (z : ℚ) : ev a z = 0 := by
  induction a with
  | nil => rfl
  | cons c a ih =>
    simp [zeroTest] at h
    rw [ev_cons,h.1,ih (by simpa [zeroTest] using h.2)]
    ring

theorem ev_pos {c : ℚ} {a : Coeffs} (hc : 0 < c) (ha : ∀ x ∈ a, 0 ≤ x) {z : ℚ} (hz : 0 ≤ z) :
    0 < ev (c::a) z := by
  have nn (l : Coeffs) (h : ∀ x ∈ l, 0 ≤ x) : 0 ≤ ev l z := by
    induction l with
    | nil => simp
    | cons x xs ih =>
      exact add_nonneg (h x (by simp)) (mul_nonneg hz (ih (fun y hy => h y (by simp [hy]))))
  exact add_pos_of_pos_of_nonneg hc (mul_nonneg hz (nn a ha))

end CubicPolyCheck
