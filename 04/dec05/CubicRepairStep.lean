import CubicMatrix
import CubicRowsEven

namespace CubicRepairStep
open CubicBasis CubicRepair CubicRowsEven CubicMatrix CubicSeedBridge

def spike (r : ℕ) (l : Layer) : Jet := fun i => if i=r then l else 0

def bump (r : ℕ) (w : Fin 3 → Vec) : Jet :=
  ∑ t : Fin 3, spike (r+t.val) (dirs (r+t.val) (w t))

theorem response_sum {ι : Type*} [Fintype ι] (a : Jet) (b : ι → Jet) (d : ℕ) (x : ℚ) :
    response a (∑ t,b t) d x = ∑ t,response a (b t) d x := by
  simp only [response,productRow,Finset.sum_apply, Prod.fst_sum,Prod.snd_sum,
    Finset.sum_mul,Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
  rw [Finset.sum_comm]

theorem response_spike (a : Jet) (r d : ℕ) (l : Layer) (x : ℚ) :
    response a (spike r l) d x =
      if r≤d then productRow r (d-r) l.1 (a (d-r)).2 x +
        productRow (d-r) r (a (d-r)).1 l.2 x else 0 := by
  unfold response
  rw [Finset.sum_add_distrib]
  have one : ∀ i ∈ Finset.range (d+1),
      productRow i (d-i) ((spike r l) i).1 (a (d-i)).2 x =
      if i=r then productRow r (d-r) l.1 (a (d-r)).2 x else 0 := by
    intro i hi; by_cases h : i=r <;> simp [spike,h,productRow]
  have two : ∀ i ∈ Finset.range (d+1),
      productRow i (d-i) (a i).1 ((spike r l) (d-i)).2 x =
      if r≤d ∧ i=d-r then productRow (d-r) r (a (d-r)).1 l.2 x else 0 := by
    intro i hi
    have hid := Finset.mem_range.mp hi
    by_cases h : d-i=r
    · have e : i=d-r := by omega
      simp [spike,e,show d-(d-r)=r by omega,show r≤d by omega]
    · simp [spike,h,productRow,show ¬(r≤d ∧ i=d-r) by omega]
  rw [Finset.sum_congr rfl one,Finset.sum_congr rfl two]
  by_cases h : r≤d
  · simp [h,show r<d+1 by omega,show d-r<d+1 by omega,Finset.sum_ite_irrel]
  · simp [h,show ¬r<d+1 by omega]

theorem branch_block (s : Shape) (r k : ℕ) (v : Vec) (y : ℚ) :
    productRow r k (dirs r v).1 (seed s k).2 (point (r+k) y) +
      productRow k r (seed s k).1 (dirs r v).2 (point (r+k) y) =
      ∑ c, v c*interaction s (5*(r:ℚ)) k y c := by
  simp only [productRow,dirs,Finset.sum_mul,Finset.mul_sum,← Finset.sum_sub_distrib,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro c _
  unfold pBasis qBasis interaction
  by_cases hc : c.val<3 <;> simp only [hc,if_true,if_false,mul_zero,zero_mul,sub_zero,zero_sub,
    add_zero,zero_add]
  all_goals simp only [point,coordP,coordQ,Nat.cast_add] <;> ring_nf

theorem node_response (s : Shape) (r : ℕ) (a : Jet) (fixed : ∀ i<3,a i=seed s i)
    (w : Fin 3 → Vec) (o : Fin 3) (y : Fin 7) :
    response a (bump r w) (r+o.val) (point (r+o.val) y.val) =
      ∑ t, ∑ c, w t c * atBlock s r o t y c := by
  rw [bump,response_sum]
  apply Finset.sum_congr rfl
  intro t _
  rw [response_spike]
  by_cases h : t.val≤o.val
  · have e : r+o.val-(r+t.val)=o.val-t.val := by omega
    have f : r+o.val = r+t.val+(o.val-t.val) := by omega
    simp only [show r+t.val≤r+o.val by omega,if_true,e,fixed (o.val-t.val) (by have := o.isLt; omega),
      atBlock,h,Nat.cast_add]
    conv_lhs => rw [f]
    simpa only [Nat.cast_add] using branch_block s (r+t.val) (o.val-t.val) (w t) y.val
  · simp [show ¬r+t.val≤r+o.val by omega,atBlock,h]

theorem bump_allowed (s : Shape) (r : ℕ) (hr : 3≤r) (w : Fin 3 → Vec)
    (a : Jet) (ha : ∀ d, allowed s d (a d)) :
    ∀ d, allowed s d ((a+bump r w) d) := by
  intro d
  by_cases h : ∃ t : Fin 3,d=r+t.val
  · obtain ⟨t,rfl⟩ := h
    have nz : r+t.val ≠ 0 := by omega
    obtain ⟨v,hv⟩ := (show ∃ v,a (r+t.val)=dirs (r+t.val) v by simpa only [allowed,if_neg nz] using ha (r+t.val))
    have one (u : Fin 3) : r+t.val=r+u.val ↔ u=t := by simp [Fin.ext_iff,eq_comm]
    have eb : bump r w (r+t.val) = dirs (r+t.val) (w t) := by
      simp only [bump,Finset.sum_apply,spike,one]
      simp
    simp only [allowed,if_neg nz,Pi.add_apply,hv,eb]
    exact ⟨v+w t,(dirs_add _ _ _).symm⟩
  · have no (t : Fin 3) : d ≠ r+t.val := fun e => h ⟨t,e⟩
    simpa [bump,Finset.sum_apply,spike,no] using ha d

theorem even_response (s : Shape) (r : ℕ) (hr : 3≤r) (a : Jet)
    (ha : ∀ d, allowed s d (a d)) (w : Fin 3 → Vec) (o : Fin 3) :
    evenRow (fun y => response a (bump r w) (r+o.val) (point (r+o.val) y)) := by
  have low (i : ℕ) (hi : i<r) : bump r w i=0 := by
    simp [bump,Finset.sum_apply,spike,show ∀ t : Fin 3, i≠r+t.val by intro t; omega]
  have e := even_row (fun d => fromAllowed ((bump_allowed s r hr w a ha) d)) (d:=r+o.val) (by omega)
  obtain ⟨v,hv⟩ := e
  obtain ⟨z,hz⟩ := even_row (fun d => fromAllowed (ha d)) (d:=r+o.val) (by omega)
  refine ⟨v-z,fun y => ?_⟩
  have he := exact_response a (bump r w) r (r+o.val) low (by have := o.isLt; omega) (point (r+o.val) y)
  have vy : row (a+bump r w) (r+o.val) (point (r+o.val) y) = value v y := hv y
  have zy : row a (r+o.val) (point (r+o.val) y) = value z y := hz y
  rw [vy,zy] at he
  change response a (bump r w) (r+o.val) (point (r+o.val) y) = value (v-z) y
  have vals : value (v-z) y = value v y-value z y := by
    simp [value,sub_mul,Finset.sum_sub_distrib]
  rw [vals]
  linarith

theorem solve_all (s : Shape) (C : Inverse s) :
    ∃ a : Jet, (∀ i,allowed s i (a i)) ∧ (∀ i<3,a i=seed s i) ∧
      ∀ d,row a d=target s d := by
  apply all_rows (target s) (allowed s) (seed s) (CubicSeedCoordinates.admit_seed s) (seed_passes s)
  intro r hr a _ fixed ha
  obtain ⟨v,hv⟩ := even_row (fun d => fromAllowed (ha d)) (d:=r+2) (by omega)
  let w (t : Fin 3) (c : Fin 7) := ∑ h,-v h*C.w r t c h
  have nodes (o : Fin 3) (y : Fin 7) :
      response a (bump r w) (r+o.val) (point (r+o.val) y.val) =
        if o.val=2 then -(value v y.val) else 0 := by
    rw [node_response s r a fixed]
    simp only [w,Finset.sum_mul]
    conv_lhs => enter [2,t]; rw [Finset.sum_comm]
    rw [Finset.sum_comm]
    simp only [mul_assoc, mul_comm (C.w _ _ _ _) _, ← Finset.mul_sum, C.cancels r hr]
    split_ifs <;> simp [value,Finset.sum_neg_distrib]
  have atAny (o : Fin 3) : ∀ y, response a (bump r w) (r+o.val) (point (r+o.val) y) =
      if o.val=2 then -value v y else 0 := by
    apply even_ext (even_response s r hr a ha w o)
    · by_cases e : o.val=2
      · simpa [e] using even_scale (-1) (show evenRow (value v) from ⟨v,fun _ => rfl⟩)
      · simpa [e] using even_zero
    · exact nodes o
  have inv (n : ℕ) (x : ℚ) : point n (2*x-9+5*n)=x := by unfold point; ring
  refine ⟨bump r w,bump_allowed s r hr w a ha,?_,?_,?_,?_⟩
  · intro i hi
    simp [bump,Finset.sum_apply,spike,show ∀ t : Fin 3, i≠r+t.val by intro t; omega]
  · intro x; simpa [inv] using atAny 0 (2*x-9+5*r)
  · intro x
    let y : ℚ := 2*x-9+5*(r+1:ℕ)
    have h : response a (bump r w) (r+1) (point (r+1) y) = 0 := atAny 1 y
    rwa [show point (r+1) y = x from inv _ _] at h
  · intro x
    let y : ℚ := 2*x-9+5*(r+2:ℕ)
    have e : point (r+2) y = x := inv _ _
    have h : response a (bump r w) (r+2) (point (r+2) y) = -value v y := atAny 2 y
    have hh : row a (r+2) (point (r+2) y) = value v y := hv y
    rw [e] at h hh
    simp only [target, if_neg (show r+2 ≠ 2 by omega), zero_sub, h, hh]
end CubicRepairStep
#print axioms CubicRepairStep.solve_all
