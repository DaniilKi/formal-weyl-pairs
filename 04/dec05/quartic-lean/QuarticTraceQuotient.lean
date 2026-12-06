import Mathlib.Tactic
import QuarticFormalLift

namespace QuarticTraceQuotient
open Finset

def rising (x : ℚ) : ℕ → ℚ
  | 0 => 1
  | n+1 => rising x n*(x+n)
theorem rising_add (x : ℚ) (m n : ℕ) :
    rising x (m+n)=rising x m*rising (x+m) n := by
  induction n with
  | zero => simp [rising]
  | succ n ih =>
    rw [Nat.add_succ,rising,ih,rising]
    push_cast; ring

theorem rising_head (x : ℚ) (n : ℕ) :
    rising x (n+1)=x*rising (x+1) n := by
  simpa only [Nat.add_comm 1 n,rising,Nat.cast_one,Nat.cast_zero,add_zero,one_mul] using
    rising_add x 1 n

theorem rising_pos {x : ℚ} (hx : 0<x) (n : ℕ) : 0<rising x n := by
  induction n with
  | zero => norm_num [rising]
  | succ n ih => rw [rising]; positivity

theorem rising_ne {x : ℚ} {n : ℕ} (h : ∀ i<n,x+i≠0) : rising x n≠0 := by
  induction n with
  | zero => norm_num [rising]
  | succ n ih => exact mul_ne_zero (ih (fun i hi => h i (by omega))) (h n (by omega))

/-- Generalized binomial coefficient; both products run upwards. -/
def chooseQ (x : ℚ) (n : ℕ) := rising (x-n+1) n / rising 1 n
def exponent (k : ℕ) : ℚ := 1+3*(k:ℚ)/4
/-- The scale C_P is kept separate so the calculation is over Q. -/
def clean (k : ℕ) : ℚ := -rising ((k:ℚ)+2) 27 / (4*rising (exponent k+1) 26)
def numerator (k : ℕ) := chooseQ (exponent k) (k+1)
def detector (k : ℕ) := chooseQ (exponent k+26) (k+28)

/-- A cross-product identity, valid even when both trace binomials vanish. -/
theorem cross (k : ℕ) : (k:ℚ)*numerator k = 16*clean k*detector k := by
  let a := exponent k
  let x : ℚ := a-(k:ℚ)-1
  have hx : x= -(k:ℚ)/4 := by dsimp [x,a,exponent]; ring
  have hn : numerator k = rising (x+1) (k+1)/rising 1 (k+1) := by
    unfold numerator chooseQ; congr 2; dsimp [x,a]; push_cast; ring
  have hd : detector k = x*rising (x+1) (k+1)*rising (a+1) 26 /
        (rising 1 (k+1)*rising ((k:ℚ)+2) 27) := by
    unfold detector chooseQ
    have base : exponent k+26-((k+28:ℕ):ℚ)+1=x := by dsimp [x,a]; push_cast; ring
    rw [base]
    have u := rising_add x (k+2) 26
    have v := rising_add 1 (k+1) 27
    rw [show k+28=(k+2)+26 by omega,u,
      show (k+2)+26=(k+1)+27 by omega,v,rising_head x (k+1)]
    rw [show x+((k+2:ℕ):ℚ)=a+1 by dsimp [x]; push_cast; ring,
      show (1:ℚ)+((k+1:ℕ):ℚ)=(k:ℚ)+2 by push_cast; ring]
  have h1 := ne_of_gt (rising_pos (by norm_num : (0:ℚ)<1) (k+1))
  have h2 := ne_of_gt (rising_pos (by positivity : 0<(k:ℚ)+2) 27)
  have h3 := ne_of_gt (rising_pos (show 0<a+1 by dsimp [a,exponent]; positivity) 26)
  rw [hn,hd]
  change _=16*(-rising ((k:ℚ)+2) 27/(4*rising (a+1) 26))*_
  field_simp [h1,h2,h3]
  rw [hx]
  ring

theorem detector_ne {k : ℕ} (h : k%4≠0) : detector k ≠ 0 := by
  apply div_ne_zero _ (ne_of_gt (rising_pos (by norm_num) _))
  apply rising_ne
  intro i _ eq
  dsimp [exponent] at eq
  push_cast at eq
  have e : (k:ℚ)=4*(i:ℚ) := by linarith
  have : k=4*i := by exact_mod_cast e
  omega

theorem trace_ratio {k : ℕ} (h : k%4≠0) :
    (k:ℚ)/16*numerator k/detector k = clean k := by
  apply (div_eq_iff (detector_ne h)).2
  linear_combination cross k / 16

theorem clean_negative (k : ℕ) : clean k<0 := by
  unfold clean
  have p := rising_pos (show 0<(k:ℚ)+2 by positivity) 27
  have q := rising_pos (show 0<exponent k+1 by unfold exponent; positivity) 26
  exact div_neg_of_neg_of_pos (neg_lt_zero.mpr p) (by positivity)

end QuarticTraceQuotient
#print axioms QuarticTraceQuotient.cross
#print axioms QuarticTraceQuotient.trace_ratio
#print axioms QuarticTraceQuotient.clean_negative
