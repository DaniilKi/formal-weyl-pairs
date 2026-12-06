import CubicBasis
import CubicPolyCheck

namespace CubicMatrix
open CubicRepair CubicBasis CubicSeedBridge CubicPolyCheck

/-- Entries at one evaluation node. R is the unscaled input distance. -/
def interaction (s : Shape) (R : ℚ) (k : ℕ) (y : ℚ) (c : Fin 7) : ℚ :=
  let a : ℚ := 5*k-4
  let b : ℚ := 5*k-6
  let x := (y+9-R-5*k)/2
  if c.val<3 then (y+b)^(2*c.val)*(seed s k).2 x -
       (y-b)^(2*c.val)*(seed s k).2 (x+R-4)
  else (y-a)^(2*(c.val-3)+1)*(seed s k).1 (x+R-6) -
       (y+a)^(2*(c.val-3)+1)*(seed s k).1 x

def atBlock (s : Shape) (r : ℕ) (o t : Fin 3) (n c : Fin 7) : ℚ :=
  if t.val≤o.val then interaction s (5*(r+t.val)) (o.val-t.val) n.val c else 0

/-- The complete three-block right-inverse specification. All coefficient
matrices act on centered monomials 1,y²,...,y¹². -/
structure Inverse (s : Shape) where
  w : ℕ → Fin 3 → Fin 7 → Fin 7 → ℚ
  cancels : ∀ r ≥ 3, ∀ o n h,
    ∑ t, ∑ c, atBlock s r o t n c * w r t c h =
      if o.val=2 then (n.val:ℚ)^(2*h.val) else 0

structure SeedTable (s : Shape) where
  p : ℕ → Coeffs
  q : ℕ → Coeffs
  p_eval : ∀ k < 3, ∀ x, ev (p k) x = (seed s k).1 x
  q_eval : ∀ k < 3, ∀ x, ev (q k) x = (seed s k).2 x

/-- Polynomial parameter z is R₀-15. Ratios in the table carry no
division involving z. -/
def entry {s} (S : SeedTable s) (o t n c : ℕ) : Coeffs :=
  if t≤o then
    let k := o-t
    let a : ℚ := 5*k-4
    let b : ℚ := 5*k-6
    let R : Coeffs := [15+5*t,1]
    let x : Coeffs := times (1/2) (sub [n+9-5*(k:ℚ)] R)
    if c<3 then sub (times (((n:ℚ)+b)^(2*c)) (subst (S.q k) x))
      (times (((n:ℚ)-b)^(2*c)) (subst (S.q k) (sub (plus x R) [4])))
    else sub (times (((n:ℚ)-a)^(2*(c-3)+1)) (subst (S.p k) (sub (plus x R) [6])))
      (times (((n:ℚ)+a)^(2*(c-3)+1)) (subst (S.p k) x))
  else []

theorem entry_eval {s} (S : SeedTable s) (r : ℕ) (o t : Fin 3) (n c : Fin 7) :
    ev (entry S o t n c) (5*(r:ℚ)-15) = atBlock s r o t n c := by
  by_cases hot : t.val ≤ o.val
  · have hk : o.val-t.val < 3 := by have := o.isLt; omega
    simp only [entry,atBlock,hot,if_true,interaction]
    have R : ev [15+5*(t.val:ℚ),1] (5*(r:ℚ)-15) = 5*((r:ℚ)+t.val) := by simp; ring
    split <;> simp only [ev_sub,ev_times,ev_subst,ev_plus,ev_cons,ev_nil,mul_zero,add_zero,
      S.p_eval _ hk,S.q_eval _ hk,Nat.cast_add] <;> ring_nf
  · simp [entry,atBlock,hot]

def columnProduct {s} (S : SeedTable s) (H : ℕ → ℕ → ℕ → Coeffs)
    (o n h : ℕ) : Coeffs :=
  total (fun t => total (fun c => mul (entry S o t n c) (H t c h)) 7) 3

def test {s} (S : SeedTable s) (D : Coeffs) (H : ℕ → ℕ → ℕ → Coeffs)
    (o n h : ℕ) : Bool :=
  zeroTest (sub (columnProduct S H o n h)
    (if o=2 then times ((n:ℚ)^(2*h)) D else []))

def of_table {s} (S : SeedTable s) (D : Coeffs) (H : ℕ → ℕ → ℕ → Coeffs)
    (nz : ∀ z : ℚ, 0 ≤ z → ev D z ≠ 0)
    (checked : ∀ (o : Fin 3) (n h : Fin 7), test S D H o n h = true) : Inverse s where
  w r t c h := ev (H t c h) (5*(r:ℚ)-15) / ev D (5*(r:ℚ)-15)
  cancels r hr o n h := by
    let z : ℚ := 5*(r:ℚ)-15
    have denom := nz z (by dsimp [z]; exact_mod_cast (show (0:ℤ) ≤ 5*(r:ℤ)-15 by omega))
    have he := zeroTest_sound (checked o n h) z
    simp only [test,ev_sub,sub_eq_zero,columnProduct,ev_total,ev_mul] at he
    simp only [← mul_div_assoc,← Finset.sum_div]
    apply (div_eq_iff denom).2
    simp_rw [← Fin.sum_univ_eq_sum_range] at he
    simp only [z,entry_eval] at he
    split_ifs at he ⊢ <;> simp_all [z,ev_times]

end CubicMatrix
