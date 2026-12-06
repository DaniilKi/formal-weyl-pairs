import QuarticFaceEndpoint

namespace QuarticMarkedFace
open Polynomial QuarticFace QuarticFaceNormal QuarticFaceEndpoint Finset
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

def deficit (base : ℤ) (a : Atom K) := base-4*a.i-3*a.j
theorem grade (base : ℤ) (a : Atom K) :
    4*wt a=base-deficit base a+5*a.j := by unfold wt deficit; ring

theorem missing_coeff (p : List (Atom K)) (w : ℤ) (n : ℕ)
    (h : ∀ a∈p, wt a=w → a.j≠n) : (face p w).coeff n=0 := by
  induction p with
  | nil => simp [face]
  | cons a p ih =>
    change (faceAtom a w+face p w).coeff n=0
    rw [coeff_add,ih (fun a ha e => h a (by simp [ha]) e),add_zero]
    by_cases e : wt a=w
    · have ne := h a (by simp) e
      simp [faceAtom,e,coeff_monomial,ne,ne.symm]
    · simp [faceAtom,e]

theorem face_degree (p : List (Atom K)) (w : ℤ) (n : ℕ) (h : ∀ a∈p,a.j≤n) :
    (face p w).natDegree≤n := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  exact missing_coeff p w i (fun a ha _ => by have := h a ha; omega)

theorem sparse16 (p : List (Atom K)) (w : ℤ) (h : ∀ a∈p,wt a=w → a.j=16) :
    face p w=C ((face p w).coeff 16)*X^16 := by
  rw [C_mul_X_pow_eq_monomial]
  ext n
  by_cases hn : n=16
  · subst n; simp
  · rw [missing_coeff p w n (fun a ha e => by rw [h a ha e]; omega)]
    simp [coeff_monomial,hn,Ne.symm hn]

theorem shape16 (p : List (Atom K)) (w : ℤ) (h : ∀ a∈p,wt a=w → 13≤a.j ∧ a.j≤16) :
    face p w=profile ((face p w).coeff 13) ((face p w).coeff 14)
      ((face p w).coeff 15) ((face p w).coeff 16) := by
  ext n
  simp only [profile,C_mul_X_pow_eq_monomial,coeff_add,coeff_monomial]
  by_cases hb : 13≤n ∧ n≤16
  · obtain ⟨_,_⟩ := hb; interval_cases n <;> norm_num
  · rw [missing_coeff p w n (fun a ha e => by have := h a ha e; omega)]
    split_ifs <;> first | omega | ring

/-- Sparse normalized lists have no hidden zero faces. This condition also allows
multiple terms of the same weight when their momenta differ. -/
def reduced (p : List (Atom K)) := ∀ a∈p,face p (wt a)≠0

def key (a : Atom K) := (wt a,a.j)

/-- Ordinary sparse storage with distinct keys and nonzero entries satisfies
the reducedness hypothesis of the maximum-weight argument. -/
theorem coeff_at_key (p : List (Atom K)) (hd : (p.map key).Nodup)
    (a : Atom K) (ha : a∈p) : (face p (wt a)).coeff a.j=a.c := by
  induction p with
  | nil => simp at ha
  | cons b p ih =>
    simp only [List.map_cons,List.nodup_cons] at hd
    change (faceAtom b (wt a)+face p (wt a)).coeff a.j=a.c
    rw [coeff_add]
    rcases List.mem_cons.mp ha with eq | mem
    · subst b
      have miss : (face p (wt a)).coeff a.j=0 := by
        apply missing_coeff
        intro c hc ec ej
        apply hd.1
        exact List.mem_map.mpr ⟨c,hc,by simp [key,ec,ej]⟩
      simp [miss,faceAtom]
    · rw [ih hd.2 mem]
      have ne : key b≠key a := fun e => hd.1 (List.mem_map.mpr ⟨a,mem,e.symm⟩)
      by_cases h : wt b=wt a
      · have j : b.j≠a.j := fun e => ne (by simp [key,h,e])
        simp [faceAtom,h,coeff_monomial,j,j.symm]
      · simp [faceAtom,h]

theorem reduced_of_keys (p : List (Atom K)) (hd : (p.map key).Nodup)
    (hn : ∀ a∈p,a.c≠0) : reduced p := by
  intro a ha eq
  have h := coeff_at_key p hd a ha
  rw [eq,coeff_zero] at h
  exact hn a ha h.symm

/-- If the solved low rows extend through 84−4w₀, there is no excess upper
weight; the free momenta determine both polynomials at the marked weight. -/
theorem marked {p q u v : List (Atom K)} {D J : ℕ} {w0 : ℤ} {A B : K}
    (hp : bounded p 16) (hq : bounded q 12)
    (fp : face p 16=C A*g^4) (fq : face q 12=C B*g^3) (hA : A≠0) (hB : B≠0)
    (large : 85≤D) (lo : 13≤J) (hi : J≤15) (mark : 4*w0=4-(D:ℤ)+5*J)
    (su : ∀ a∈u,(D:ℤ)≤deficit 4 a ∧ a.j≤16)
    (sv : ∀ b∈v,(D:ℤ)≤deficit 3 b ∧ b.j≤12)
    (free : ∀ a∈u,13≤a.j → a.j≤15 → wt a≤w0)
    (ru : reduced u) (rv : reduced v)
    (rows : ∀ w : ℤ,∀ m : ℕ,m≤24 → 5*(m:ℤ)-4*w≤84-4*w0 → (change p q u v w).coeff m=0) :
    bounded u w0 ∧ bounded v (w0-4) ∧
    (face u w0).coeff 16 = (face u w0).coeff 13-(face u w0).coeff 14+(face u w0).coeff 15 ∧
    face v (w0-4)=C (3*B/(4*A))*quotientFace
      ((face u w0).coeff 13) ((face u w0).coeff 14) ((face u w0).coeff 15) := by
  classical
  let S := insert w0 ((u.map wt++v.map (fun b => wt b+4)).toFinset)
  have seed : w0∈S := by simp [S]
  let W := S.max' ⟨w0,seed⟩
  have top : W∈S := Finset.max'_mem _ _
  have cap {i : ℤ} (h : i∈S) : i≤W := Finset.le_max' _ _ h
  have le := cap seed
  have cu : bounded u W := by
    intro a ha
    apply cap
    simp only [S,Finset.mem_insert,List.mem_toFinset,List.mem_append,List.mem_map]
    exact Or.inr (Or.inl ⟨a,ha,rfl⟩)
  have cv : bounded v (W-4) := by
    intro b hb
    have e : wt b+4∈S := by
      simp only [S,Finset.mem_insert,List.mem_toFinset,List.mem_append,List.mem_map]
      exact Or.inr (Or.inr ⟨b,hb,rfl⟩)
    have := cap e; omega
  have members : W=w0 ∨ (∃ a∈u,wt a=W) ∨ ∃ b∈v,wt b+4=W := by
    simpa [S] using top
  have wneg : W<0 := by
    rcases members with h | ⟨a,ha,e⟩ | ⟨b,hb,e⟩
    · omega
    · have := su a ha; have := grade 4 a; omega
    · have := sv b hb; have := grade 3 b; omega
  have low (n : ℕ) (hn : n≤16) : (response (W:K) A B (face u W) (face v (W-4))).coeff (n+8)=0 := by
    rw [← change_top hp hq cu cv wneg fp fq]
    exact rows _ _ (by omega) (by omega)
  have eqn := face_equation wneg (face_degree u W 16 (fun a ha => (su a ha).2))
    (face_degree v (W-4) 12 (fun b hb => (sv b hb).2)) low
  have ew : W=w0 := by
    by_contra ne
    have hh (a : Atom K) (ha : a∈u) (ea : wt a=W) : a.j=16 := by
      have h := su a ha
      have g0 := grade 4 a
      by_cases hj : 13≤a.j
      · by_contra nh
        have := free a ha hj (by omega)
        omega
      · omega
    have shape := sparse16 u W hh
    rw [shape] at eqn
    obtain ⟨e0,v0⟩ := no_lone_pivot hA hB eqn
    have u0 : face u W=0 := shape.trans (by rw [e0]; simp)
    rcases members with e | ⟨a,ha,e⟩ | ⟨b,hb,e⟩
    · exact ne e
    · exact ru a ha (by simpa only [e] using u0)
    · apply rv b hb
      rwa [show wt b=W-4 by omega]
  have hh (a : Atom K) (ha : a∈u) (ea : wt a=W) : 13≤a.j ∧ a.j≤16 := by
    have := su a ha; have := grade 4 a; omega
  have sh := shape16 u W hh
  rw [sh] at eqn
  have result := solve_faces _ hA hB eqn
  simpa only [← ew] using And.intro cu (And.intro cv result)

end
end QuarticMarkedFace
#print axioms QuarticMarkedFace.marked
