import QuarticFaceNormal

namespace QuarticSeedFace
open Polynomial QuarticFace QuarticFaceNormal
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

/-- Ordinary normal multiplication on the right by u^x v^k, contraction l. -/
def child (a : Atom K) (x : ℤ) (k l : ℕ) : Atom K :=
  ⟨a.i+x-l,a.j+k-l,a.c*(((-1:ℤ)^l*(a.j.choose l)*QuarticWindow.fall x l : ℤ):K)⟩
def children (a : Atom K) (l : ℕ) := [child a 2 1 l,child a 4 0 l]
def step (a : Atom K) := children a 0 ++ (List.range a.j).flatMap (fun e => children a (e+1))
def expand (p : List (Atom K)) := p.flatMap step

theorem child_wt (a : Atom K) (x : ℤ) (k l : ℕ) (hl : l≤a.j) :
    wt (child a x k l)=wt a+x+2*k-3*l := by
  simp only [child,wt]; omega

theorem step_bound (a : Atom K) : bounded (step a) (wt a+4) := by
  intro b hb
  simp only [step,List.mem_append,List.mem_flatMap,List.mem_range] at hb
  rcases hb with hb | ⟨e,he,hb⟩
  · simp [children] at hb
    rcases hb with rfl|rfl <;> rw [child_wt _ _ _ _ (by omega)] <;> omega
  · simp [children] at hb
    rcases hb with rfl|rfl <;> rw [child_wt _ _ _ _ (by omega)] <;> omega

theorem step_symbol (a : Atom K) (w : ℤ) (ha : wt a≤w) :
    face (step a) (w+4)=faceAtom a w*(1+X) := by
  have tail : face ((List.range a.j).flatMap (fun e => children a (e+1))) (w+4)=0 := by
    unfold face
    apply List.sum_eq_zero
    intro p hp
    obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hp
    obtain ⟨e,he,hb⟩ := List.mem_flatMap.mp hb
    have he' := List.mem_range.mp he
    have lt : wt b<w+4 := by
      simp [children] at hb
      rcases hb with rfl|rfl <;> rw [child_wt _ _ _ _ (by omega)] <;> omega
    simp [faceAtom,lt.ne]
  have splitF (l r : List (Atom K)) : face (l++r) (w+4)=face l (w+4)+face r (w+4) := by
    simp [face]
  rw [step,splitF,tail,add_zero]
  simp only [children,face,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,add_zero]
  have w1 : wt (child a 2 1 0)=wt a+4 := by rw [child_wt _ _ _ _ (by omega)]; omega
  have w2 : wt (child a 4 0 0)=wt a+4 := by rw [child_wt _ _ _ _ (by omega)]; omega
  simp only [faceAtom,w1,w2,add_left_inj]
  by_cases eq : wt a=w
  · simp [eq,child,QuarticWindow.fall,mul_add,←C_mul_X_pow_eq_monomial,pow_succ]; ring
  · simp [eq]

theorem expand_props (p : List (Atom K)) (w : ℤ) (h : bounded p w) :
    bounded (expand p) (w+4) ∧ face (expand p) (w+4)=face p w*(1+X) := by
  constructor
  · intro b hb
    obtain ⟨a,ha,hb⟩ := List.mem_flatMap.mp hb
    have := step_bound a b hb
    have := h a ha
    omega
  · induction p with
    | nil => simp [face,expand]
    | cons a p ih =>
      have hf := step_symbol a w (h a (by simp))
      have ht := ih (fun b hb => h b (by simp [hb]))
      change face (step a++expand p) (w+4)=(faceAtom a w+face p w)*(1+X)
      have splitF (l r : List (Atom K)) : face (l++r) (w+4)=face l (w+4)+face r (w+4) := by simp [face]
      rw [splitF,hf,ht,add_mul]

def word (a : Atom K) : ℕ → List (Atom K)
  | 0 => [a]
  | r+1 => expand (word a r)

/-- Uniform restored-word face. The source uses a=(i-4r,j,c). -/
theorem word_props (a : Atom K) (r : ℕ) :
    bounded (word a r) (wt a+4*r) ∧
    face (word a r) (wt a+4*r)=monomial a.j a.c*(1+X)^r := by
  induction r with
  | zero =>
    simp [word,bounded,face,faceAtom]
  | succ r ih =>
    have e := expand_props _ _ ih.1
    rw [ih.2] at e
    simpa [word,Nat.cast_succ,pow_succ,mul_assoc,mul_add,add_assoc] using e

theorem background_pair (A B : K) :
    face (word (⟨-24,12,A⟩ : Atom K) 4) 16=C A*g^4 ∧
    face (word (⟨-18,9,B⟩ : Atom K) 3) 12=C B*g^3 := by
  constructor
  · have e := (word_props (⟨-24,12,A⟩ : Atom K) 4).2
    change face _ 16=_ at e
    rw [e,←C_mul_X_pow_eq_monomial,g]; ring
  · have e := (word_props (⟨-18,9,B⟩ : Atom K) 3).2
    change face _ 12=_ at e
    rw [e,←C_mul_X_pow_eq_monomial,g]; ring

theorem restored_strict (i : ℤ) (j r : ℕ) (c : K) (bound : ℤ)
    (h : i+2*j<bound) (b : Atom K) (hb : b∈word ⟨i-4*r,j,c⟩ r) :
    wt b<bound := by
  have e := (word_props (⟨i-4*r,j,c⟩ : Atom K) r).1 b hb
  unfold wt at e ⊢; dsimp at e; omega

theorem lower_face (p : List (Atom K)) (w : ℤ) (h : ∀ a∈p,wt a<w) : face p w=0 := by
  unfold face
  apply List.sum_eq_zero
  intro q hq
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hq
  simp [faceAtom,(h a ha).ne]

theorem seed_with_lower (A B : K) (p q : List (Atom K))
    (hp : ∀ a∈p,wt a<16) (hq : ∀ b∈q,wt b<12) :
    face (word (⟨-24,12,A⟩ : Atom K) 4++p) 16=C A*g^4 ∧
    face (word (⟨-18,9,B⟩ : Atom K) 3++q) 12=C B*g^3 := by
  have f (l r : List (Atom K)) (w : ℤ) (h : ∀ a∈r,wt a<w) : face (l++r) w=face l w := by
    calc
      _ = face l w + face r w := by simp only [face,List.map_append,List.sum_append]
      _ = _ := by rw [lower_face r w h,add_zero]
  exact ⟨(f _ p 16 hp).trans (background_pair A B).1,
    (f _ q 12 hq).trans (background_pair A B).2⟩

end
end QuarticSeedFace
#print axioms QuarticSeedFace.word_props
#print axioms QuarticSeedFace.background_pair
