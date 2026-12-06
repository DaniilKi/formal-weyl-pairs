import Mathlib.Tactic

namespace QuarticWindow
open Finset

variable {K : Type*} [Field K]
abbrev Layer (K : Type*) := ℕ → ℕ → K

/-- Exponent of u in the terminal monomial of layer a, momentum j.
Only admitted momenta are populated by the normalized construction. -/
def expo (base a j : ℕ) : ℤ := ((base:ℤ)-a-3*j)/4

def fall (n : ℤ) (l : ℕ) : ℤ := ∏ e ∈ range l, (n-e)

/-- Coefficient of the l-fold contraction in [u^i v^j,u^x v^k], [v,u]=-1. -/
def factor (i : ℤ) (j : ℕ) (x : ℤ) (k l : ℕ) : ℤ :=
  (-1:ℤ)^l * ((j.choose l:ℤ)*fall x l - (k.choose l:ℤ)*fall i l)

def term (a b s j k : ℕ) : K :=
  (factor (expo 4 a j) j (expo 3 b k) k (s+1) : ℤ)

/-- Actual terminal bracket coefficient of deficit d, momentum m.
Contraction l=s+1 costs 7s layers. All orders beyond 16 vanish. -/
def bracket (p q : Layer K) (d m : ℕ) : K :=
  ∑ a ∈ range (d+1), ∑ b ∈ range (d+1), ∑ s ∈ range 16,
  ∑ j ∈ range 17, ∑ k ∈ range 13,
    if a+b+7*s=d ∧ j+k=m+(s+1) then term a b s j k * p a j * q b k else 0

def Earlier (p : Layer K) (D : ℕ) := ∀ a < D, ∀ j,p a j=0
def Same (p p' : Layer K) (h : ℕ) := ∀ a ≤ h, ∀ j,p a j=p' a j

theorem add_left (p v q : Layer K) (d m : ℕ) :
    bracket (p+v) q d m=bracket p q d m+bracket v q d m := by
  simp only [bracket,Pi.add_apply,mul_add,add_mul,← Finset.sum_add_distrib]
  repeat' apply Finset.sum_congr rfl; intro _ _
  split_ifs <;> ring

theorem add_right (p q w : Layer K) (d m : ℕ) :
    bracket p (q+w) d m=bracket p q d m+bracket p w d m := by
  simp only [bracket,Pi.add_apply,mul_add,← Finset.sum_add_distrib]
  repeat' apply Finset.sum_congr rfl; intro _ _
  split_ifs <;> ring

theorem zero_before {p q : Layer K} {A B d : ℕ} (hp : Earlier p A) (hq : Earlier q B)
    (hd : d<A+B) (m : ℕ) : bracket p q d m=0 := by
  unfold bracket
  repeat' apply Finset.sum_eq_zero; intro _ _
  split_ifs with e
  · rename_i a _ b _ s _ j _ k _
    rcases (show a<A ∨ b<B by omega) with h | h
    · simp [hp a h j]
    · simp [hq b h k]
  · rfl

/-- A fixed late variation has exactly the same finite response on any two trunks
agreeing through h. This holds even when D ≤ h and quadratic terms survive. -/
theorem prefix_response {p p' q q' v w : Layer K} {D h : ℕ}
    (hp : Same p p' h) (hq : Same q q' h) (hv : Earlier v D) (hw : Earlier w D)
    (m : ℕ) :
    bracket (p+v) (q+w) (D+h) m-bracket p q (D+h) m =
    bracket (p'+v) (q'+w) (D+h) m-bracket p' q' (D+h) m := by
  have zp : Earlier (p-p') (h+1) := fun a ha j => sub_eq_zero.mpr (hp a (by omega) j)
  have zq : Earlier (q-q') (h+1) := fun a ha j => sub_eq_zero.mpr (hq a (by omega) j)
  have l := zero_before zp hw (d:=D+h) (by omega) m
  have r := zero_before hv zq (d:=D+h) (by omega) m
  have ep : p = p'+(p-p') := by abel
  have eq : q = q'+(q-q') := by abel
  simp only [add_left,add_right]
  conv_lhs => rw [show bracket p w (D+h) m = bracket p' w (D+h) m by
                    conv_lhs => rw [ep,add_left,l,add_zero]]
  rw [show bracket v q (D+h) m = bracket v q' (D+h) m by
       conv_lhs => rw [eq,add_right,r,add_zero]]
  ring

theorem exact_first_variation {p q v w : Layer K} {D h : ℕ}
    (hv : Earlier v D) (hw : Earlier w D) (hh : h<D) (m : ℕ) :
    bracket (p+v) (q+w) (D+h) m-bracket p q (D+h) m =
      bracket v q (D+h) m + bracket p w (D+h) m := by
  simp only [add_left,add_right,zero_before hv hw (d:=D+h) (by omega) m]
  ring

/-- All contractions contributing to a row have the prescribed layer weight. -/
theorem grading {i x : ℤ} {j k a b s : ℕ}
    (hp : (4:ℤ)-4*i-3*j=a) (hq : (3:ℤ)-4*x-3*k=b) :
    -4*(i+x-(s+1))-3*((j:ℤ)+k-(s+1)) = a+b+7*s := by linarith

end QuarticWindow
#print axioms QuarticWindow.prefix_response
#print axioms QuarticWindow.exact_first_variation
