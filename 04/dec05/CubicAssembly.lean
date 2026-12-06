import CubicNormal
namespace CubicAssembly
open CubicNormal CubicRepair LocalOperatorLimit FormalOperatorRows PowerSeries

/-- Only one antidiagonal can contribute to a fixed monomial matrix entry. -/
theorem select_diag (N d : ℕ) (hd : d ≤ N) (F : ℕ → ℕ → ℚ) :
    (∑ i ∈ Finset.range (N+1), ∑ j ∈ Finset.range (N+1),
      if i+j=d then F i j else 0) = ∑ i ∈ Finset.range (d+1),F i (d-i) := by
  trans ∑ i ∈ Finset.range (N+1), if i ≤ d then F i (d-i) else 0
  · apply Finset.sum_congr rfl
    intro i hi
    by_cases he : i ≤ d
    · have unique (j : ℕ) : i+j=d ↔ d-i=j := by omega
      simp [he,unique,show d-i < N+1 by omega]
    · simp [he,show ∀ j : ℕ,i+j≠d by intro j; omega]
  · symm
    apply Finset.sum_subset_zero_on_sdiff (Finset.range_mono (by omega : d+1≤N+1))
    · intro i hi
      have hn := (Finset.mem_sdiff.mp hi).2
      simp [show ¬i≤d by simp at hn; omega]
    · intro i hi
      simp [show i≤d by have := Finset.mem_range.mp hi; omega]

theorem coeff_zmon (i : ℤ) (c : ℚ) (n : ℕ) (h : i < 0 → c = 0) :
    coeff n (zmon i c) = if (n:ℤ)=i then c else 0 := by
  by_cases hn : 0 ≤ i
  · simp only [zmon, coeff_monomial]
    by_cases eq : n=i.toNat
    · simp [eq, Int.toNat_of_nonneg hn]
    · simp [eq,show (n:ℤ)≠i by omega]
  · simp [zmon,h (by omega)]

variable {a : Jet} (P : ∀ i, Expansion 6 (shP i) (a i).1)
  (Q : ∀ j, Expansion 9 (shQ j) (a j).2)

include P Q in
theorem term_underflow (i j n : ℕ) (h : (n:ℤ)+5*(i+j)-10 < 0) :
    productRow i j (a i).1 (a j).2 n = 0 := by
  have one {m k : ℕ} {s u : ℤ} {p q : ℚ → ℚ} (A : Expansion m s p) (B : Expansion k u q)
      (hh : (n:ℤ)+u+s < 0) : p ((n:ℚ)+u)*q n = 0 := by
    by_cases hq : (n:ℤ)+u < 0
    · rw [regular B n hq,mul_zero]
    · have he := Int.toNat_of_nonneg (show 0 ≤ (n:ℤ)+u by omega)
      have eq : (((n:ℤ)+u).toNat:ℚ) = (n:ℚ)+u := by exact_mod_cast he
      rw [← eq,regular A _ (by omega),zero_mul]
  have l := one (P i) (Q j) (by unfold shP shQ; omega)
  have r := one (Q j) (P i) (by unfold shP shQ; omega)
  simp only [shP,shQ] at l r
  push_cast at l r
  simpa only [productRow,add_sub_assoc, l,r,sub_self] using
    (show (a i).1 ((n:ℚ)+(5*j-6))*(a j).2 n -
      (a j).2 ((n:ℚ)+(5*i-4))*(a i).1 n = 0 from by rw [l,r,sub_self])

theorem bracket_entry (lam : ℚ) (rows : ∀ d x, row a d x = if d=2 then lam else 0)
    (N n k : ℕ) (hN : n+10 ≤ N) :
    coeff n (linearBracket (truncOp (fun i => atom (P i)) N)
      (truncOp (fun i => atom (Q i)) N) (monomial k 1)) =
      lam * coeff n (monomial k (1:ℚ)) := by
  rw [bracket_trunc]
  have ce (i j : ℕ) := coeff_zmon ((k:ℤ)+5*(i+j)-10)
    (productRow i j (a i).1 (a j).2 k) n (term_underflow P Q i j k)
  simp only [map_sum,ce]
  by_cases hex : ∃ d : ℕ, (n:ℤ)=k+5*d-10
  · obtain ⟨d,hd⟩ := hex
    have dn : d ≤ N := by omega
    have eq (i j : ℕ) : ((n:ℤ)=k+5*(i+j)-10) ↔ i+j=d := by omega
    simp only [eq]
    rw [select_diag N d dn]
    change row a d k = _
    rw [rows,coeff_monomial]
    by_cases e : d=2
    · subst d; simp [show n=k by omega]
    · simp [e,show n≠k by omega]
  · have eq (i j : ℕ) : (n:ℤ)≠k+5*(i+j)-10 := by
      intro h; apply hex; exact ⟨i+j,by push_cast; exact h⟩
    have ne : n≠k := by intro h; apply hex; exact ⟨2,by omega⟩
    simp [eq,coeff_monomial,ne]

theorem stable {m : ℕ} {b : ℤ} {q : ℕ → ℚ → ℚ}
    (A : ∀ d : ℕ, Expansion m (5*(d:ℤ)-b) (q d)) (bound : b ≤ 10)
    (j : Fin (m+1)) (i N : ℕ) (hn : i+10 ≤ N) :
    coeff i (truncOp (fun d => atom (A d)) N j) =
    coeff i (truncOp (fun d => atom (A d)) (i+10) j) := by
  simp only [truncOp,map_sum]
  symm
  apply Finset.sum_subset_zero_on_sdiff (Finset.range_mono (Nat.succ_le_succ hn))
  · intro d hd
    have h := (Finset.mem_sdiff.mp hd).2
    simp only [Finset.mem_range,not_lt] at h
    simp [atom,coeff_monomial,show i ≠ (5*(d:ℤ)-b+j.val).toNat by omega]
  · intros; rfl

/-- Concrete left-normal operators for any admissible expanded shift jet. -/
theorem scalar_action (lam : ℚ) (rows : ∀ d x, row a d x = if d=2 then lam else 0) :
    ∀ f, linearBracket
      (assemble (fun N => truncOp (fun i => atom (P i)) N) (·+10))
      (assemble (fun N => truncOp (fun i => atom (Q i)) N) (·+10)) f = lam • f := by
  intro f
  ext n
  let N := n+25
  have hcon := bracket_congr (n := n)
    (a := truncOp (fun i => atom (P i)) N)
    (a' := assemble (fun N => truncOp (fun i => atom (P i)) N) (·+10))
    (b := truncOp (fun i => atom (Q i)) N)
    (b' := assemble (fun N => truncOp (fun i => atom (Q i)) N) (·+10))
    (fun j i hi => (stable (b:=4) P (by decide) j i N (by dsimp [N]; omega)).trans
      (coeff_assemble (fun N => truncOp (fun d => atom (P d)) N) (·+10) i j).symm)
    (fun j i hi => (stable (b:=6) Q (by decide) j i N (by dsimp [N]; omega)).trans
      (coeff_assemble (fun N => truncOp (fun d => atom (Q d)) N) (·+10) i j).symm) f
  refine hcon.symm.trans ?_
  let g := ∑ i ∈ Finset.range (n+16), coeff i f • monomial i (1:ℚ)
  have hfg (i : ℕ) (hi : i ≤ n+15) : coeff i f = coeff i g := by
    simp [g,map_sum,coeff_monomial,Finset.mem_range.mpr (show i<n+16 by omega)]
  let A := truncOp (fun i => atom (P i)) N
  let B := truncOp (fun i => atom (Q i)) N
  have hbf : coeff n (linearBracket A B f) = coeff n (linearBracket A B g) := by
    change coeff n (act A (act B f)-act B (act A f)) = _
    change _ = coeff n (act A (act B g)-act B (act A g))
    simp only [map_sub]
    congr 1 <;> apply local_action <;> intro i hi <;>
      apply local_action <;> intro j hj <;> exact hfg j (by omega)
  change coeff n (linearBracket A B f) = _
  rw [hbf,show coeff n (lam • f) = lam*coeff n f by simp, hfg n (by omega)]
  simp only [g,map_sum,map_smul,smul_eq_mul,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [bracket_entry P Q lam rows N n i (by dsimp [N]; omega)]
  ring

end CubicAssembly
#print axioms CubicAssembly.scalar_action
