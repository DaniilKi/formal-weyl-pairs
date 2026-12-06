import CubicSeedCoordinates
namespace CubicRowsEven
open CubicBasis CubicRepair CubicSeedBridge

structure Model (d : ℕ) (l : Layer) where
  p : Fin 4 → ℚ
  q : Fin 5 → ℚ
  left : ∀ x, l.1 x = ∑ k,p k*(coordP d x)^(2*k.val)
  right : ∀ x, l.2 x = ∑ k,q k*(coordQ d x)^(2*k.val+1)
  capP : d ≠ 0 → p 3=0
  capQ : d ≠ 0 → q 4=0

def directionModel (d : ℕ) (v : Vec) : Model d (dirs d v) where
  p := ![v 0,v 1,v 2,0]
  q := ![v 3,v 4,v 5,v 6,0]
  left x := by norm_num [dirs,pBasis,Fin.sum_univ_succ] <;> ring
  right x := by norm_num [dirs,qBasis,Fin.sum_univ_succ] <;> ring
  capP _ := by rfl
  capQ _ := by rfl

def core (p q : ℕ) (s u y : ℚ) :=
  (y+u)^p*(y-s)^q - (y-u)^p*(y+s)^q

theorem transformed {i j : ℕ} {a b : Layer} (A : Model i a) (B : Model j b) (y : ℚ) :
    productRow i j a.1 b.2 (point (i+j) y) =
      ∑ k, ∑ l, (A.p k*B.q l)*core (2*k.val) (2*l.val+1) (5*i-4) (5*j-6) y := by
  simp only [productRow,A.left,B.right,Finset.sum_mul,Finset.mul_sum,core]
  conv_lhs => lhs; rw [Finset.sum_comm]
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro k _
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro l _
  have ep : coordP i (point (i+j) y+5*j-6) = y+(5*j-6) := by
    unfold coordP point; push_cast; ring
  have eq : coordQ j (point (i+j) y) = y-(5*i-4) := by
    unfold coordQ point; push_cast; ring
  have er : coordQ j (point (i+j) y+5*i-4) = y+(5*i-4) := by
    unfold coordQ point; push_cast; ring
  have es : coordP i (point (i+j) y) = y-(5*j-6) := by
    unfold coordP point; push_cast; ring
  rw [ep,eq,er,es]
  ring

theorem even_product {i j : ℕ} (high : i+j ≠ 0) {a b : Layer} (A : Model i a) (B : Model j b) :
    evenRow (fun y => productRow i j a.1 b.2 (point (i+j) y)) := by
  simp only [transformed A B]
  apply even_sum
  intro k _
  apply even_sum
  intro l _
  by_cases ok : k.val+l.val ≤ 6
  · exact even_scale _ (basis_even k l ok _ _)
  · have ek : k = 3 := Fin.ext (by have := k.isLt; have := l.isLt; omega)
    have el : l = 4 := Fin.ext (by have := k.isLt; have := l.isLt; omega)
    subst k; subst l
    by_cases hi : i=0
    · have hj : j ≠ 0 := by omega
      simpa [B.capQ hj] using even_zero
    · simpa [A.capP hi] using even_zero

theorem even_row {a : Jet} (M : ∀ d, Model d (a d)) {d : ℕ} (hd : 0 < d) :
    evenRow (fun y => row a d (point d y)) := by
  unfold row
  apply even_sum
  intro i hi
  have e : i+(d-i)=d := by have := Finset.mem_range.mp hi; omega
  simpa [e] using even_product (i := i) (j := d-i) (by omega) (M i) (M (d-i))

def initialModel (s : Shape) : Model 0 (seed s 0) := by
  cases s
  · refine ⟨![-9/16,49/64,-7/32,1/64],![225/32,-4369/512,819/512,-51/512,1/512],?_,?_,by simp,by simp⟩
    · intro x; norm_num [seed,CubicFormalSeed.Consecutive.p0,coordP,Fin.sum_univ_succ] <;> ring
    · intro x; norm_num [seed,CubicFormalSeed.Consecutive.q0,coordQ,Fin.sum_univ_succ] <;> ring
  · refine ⟨![-81/16,369/64,-23/32,1/64],![225/8,-16801/512,2499/512,-99/512,1/512],?_,?_,by simp,by simp⟩
    · intro x; norm_num [seed,CubicFormalSeed.Gapped.p0,coordP,Fin.sum_univ_succ] <;> ring
    · intro x; norm_num [seed,CubicFormalSeed.Gapped.q0,coordQ,Fin.sum_univ_succ] <;> ring

noncomputable def fromAllowed {s d l} (h : allowed s d l) : Model d l := by
  by_cases hd : d=0
  · subst d
    have e : l = seed s 0 := by simpa [allowed] using h
    subst l; exact initialModel s
  · have he : ∃ v, l = dirs d v := by simpa [allowed,hd] using h
    exact he.choose_spec.symm ▸ directionModel d he.choose
end CubicRowsEven
