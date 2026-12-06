import QuarticFace
import QuarticWindow

namespace QuarticFaceNormal
open Polynomial Finset QuarticFace
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

structure Atom (K : Type*) where
  i : ℤ
  j : ℕ
  c : K

def wt (a : Atom K) : ℤ := a.i+2*a.j
def faceAtom (a : Atom K) (w : ℤ) : K[X] :=
  if wt a=w then monomial a.j a.c else 0
def face (p : List (Atom K)) (w : ℤ) : K[X] :=
  (p.map (fun a => faceAtom a w)).sum

/-- Weight contribution of the actual l-fold normal-order commutator term. -/
def contract (a b : Atom K) (l : ℕ) (w : ℤ) : K[X] :=
  if wt a+wt b-3*l=w then monomial (a.j+b.j-l)
    ((QuarticWindow.factor a.i a.j b.i b.j l : ℤ)*a.c*b.c) else 0
def pair (a b : Atom K) (w : ℤ) : K[X] :=
  ∑ e ∈ range 16, contract a b (e+1) w
def normal (p q : List (Atom K)) (w : ℤ) : K[X] :=
  (p.map (fun a => (q.map (fun b => pair a b w)).sum)).sum
def bounded (p : List (Atom K)) (w : ℤ) := ∀ a∈p,wt a≤w

theorem weight_identity (a b : Atom K) (l : ℕ) (h : l≤a.j+b.j) :
    a.i+b.i-l+2*((a.j+b.j-l:ℕ):ℤ)=wt a+wt b-3*l := by
  unfold wt; omega

theorem no_higher (a b : Atom K) {l : ℕ} (ha : a.j<l) (hb : b.j<l) :
    QuarticWindow.factor a.i a.j b.i b.j l=0 := by
  simp [QuarticWindow.factor,Nat.choose_eq_zero_of_lt ha,Nat.choose_eq_zero_of_lt hb]

theorem poisson_monomial (s t x y : K) (j k : ℕ) :
    poisson s t (monomial j x) (monomial k y)=
      monomial (j+k-1) ((s*k-t*j)*x*y) := by
  have term (s x y : K) (j k : ℕ) :
      C s*monomial j x*(monomial k y).derivative=monomial (j+k-1) (s*k*x*y) := by
    cases k with
    | zero => simp [derivative_monomial]
    | succ n =>
      rw [derivative_monomial_succ,C_mul_monomial,monomial_mul_monomial]
      simp only [Nat.add_succ,Nat.succ_sub_one,Nat.cast_succ]
      congr 1 <;> ring
  unfold poisson
  rw [show C t*(monomial j x).derivative*monomial k y =
        C t*monomial k y*(monomial j x).derivative by ring,
    term,term,Nat.add_comm k j,←monomial_sub]
  congr 1 <;> ring

theorem poisson_addL (s t : K) (a b c : K[X]) :
    poisson s t (a+b) c=poisson s t a c+poisson s t b c := by
  simp [poisson]; ring
theorem poisson_addR (s t : K) (a b c : K[X]) :
    poisson s t a (b+c)=poisson s t a b+poisson s t a c := by
  simp [poisson]; ring

theorem pair_top (a b : Atom K) (s t : ℤ) (ha : wt a≤s) (hb : wt b≤t) :
    pair a b (s+t-3)=poisson (s:K) (t:K) (faceAtom a s) (faceAtom b t) := by
  unfold pair
  rw [Finset.sum_eq_single 0]
  · by_cases ea : wt a=s <;> by_cases eb : wt b=t
    · simp only [faceAtom,ea,eb,ite_true,poisson_monomial,contract,Nat.zero_add,Nat.cast_one]
      simp only [sub_right_inj,ite_true]
      congr 1
      simp [QuarticWindow.factor,QuarticWindow.fall]
      unfold wt at ea eb
      subst s; subst t
      push_cast; ring
    all_goals simp [faceAtom,ea,eb,poisson,contract,show wt a+wt b-3 ≠ s+t-3 by omega]
  · intro e _ he
    simp only [contract,if_neg (show wt a+wt b-3*(↑(e+1):ℤ) ≠ s+t-3 by omega)]
  · simp

theorem normal_top (p q : List (Atom K)) (s t : ℤ) (hp : bounded p s) (hq : bounded q t) :
    normal p q (s+t-3)=poisson (s:K) (t:K) (face p s) (face q t) := by
  have right (a : Atom K) (ha : wt a≤s) (l : List (Atom K)) (hl : bounded l t) :
      (l.map (fun b => pair a b (s+t-3))).sum = poisson (s:K) (t:K) (faceAtom a s) (face l t) := by
    induction l with
    | nil => simp [face,poisson]
    | cons b l ih =>
      simp only [List.map_cons,List.sum_cons,face] at *
      rw [pair_top a b s t ha (hl b (by simp)),ih (fun b hb => hl b (by simp [hb])),
        poisson_addR]
  induction p with
  | nil => simp [normal,face,poisson]
  | cons a p ih =>
    change (q.map (fun b => pair a b (s+t-3))).sum+normal p q (s+t-3)=
      poisson (s:K) (t:K) (faceAtom a s+face p s) (face q t)
    rw [right a (hp a (by simp)) q hq,ih (fun a ha => hp a (by simp [ha])),poisson_addL]

theorem normal_above (p q : List (Atom K)) (s t w : ℤ)
    (hp : bounded p s) (hq : bounded q t) (hw : s+t-3<w) : normal p q w=0 := by
  have kill (a b : Atom K) (ha : a∈p) (hb : b∈q) : pair a b w=0 := by
    have := hp a ha
    have := hq b hb
    apply Finset.sum_eq_zero
    intro e _
    simp only [contract,if_neg (show wt a+wt b-3*(↑(e+1):ℤ) ≠ w by omega)]
  unfold normal
  apply List.sum_eq_zero
  intro x hx
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hx
  apply List.sum_eq_zero
  intro y hy
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hy
  exact kill a b ha hb

def change (p q u v : List (Atom K)) (m : ℤ) :=
  normal (p++u) (q++v) m-normal p q m

theorem change_expand (p q u v : List (Atom K)) (m : ℤ) :
    change p q u v m=normal p v m+normal u q m+normal u v m := by
  simp [change,normal,List.map_append,List.sum_append,List.sum_map_add] <;> abel

/-- A finite change obeys the same top equation as its first variation. -/
theorem change_top {p q u v : List (Atom K)} {A B : K} {w : ℤ}
    (hp : bounded p 16) (hq : bounded q 12)
    (hu : bounded u w) (hv : bounded v (w-4)) (hw : w<0)
    (fp : face p 16=C A*g^4) (fq : face q 12=C B*g^3) :
    change p q u v (w+9)=response (w:K) A B (face u w) (face v (w-4)) := by
  rw [change_expand,normal_above u v w (w-4) (w+9) hu hv (by omega),add_zero]
  have e := normal_top p v 16 (w-4) hp hv
  have f := normal_top u q w 12 hu hq
  rw [show (16:ℤ)+(w-4)-3=w+9 by omega,fp] at e
  rw [show w+12-3=w+9 by omega,fq] at f
  rw [e,f]
  push_cast <;> rfl

end
end QuarticFaceNormal
#print axioms QuarticFaceNormal.change_top
