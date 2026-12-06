import FormalOperatorRows

namespace LocalOperatorLimit
open PowerSeries FormalOperatorRows

variable {K : Type*} [Field K]
noncomputable section

abbrev Operator (K : Type*) [Field K] (m : ℕ) := Fin (m+1) → PowerSeries K

/-- A coefficient of the action reads the operator through n and the input through n+m. -/
theorem act_congr {m n : ℕ} {a b : Operator K m} {f g : PowerSeries K}
    (hop : ∀ j i, i ≤ n → coeff i (a j) = coeff i (b j))
    (hin : ∀ i ≤ n+m, coeff i f = coeff i g) :
    coeff n (act a f) = coeff n (act b g) := by
  simp only [act, map_sum, coeff_mul, coeff_iterate_derivative]
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro i hi
  have h := Finset.mem_antidiagonal.mp hi
  have hj := j.isLt
  rw [hop j i.1 (by omega), hin (i.2 + j.val) (by omega)]

/-- For a bracket at output n, order-m coefficients are needed through n+k,
and order-k coefficients through n+m. The test input is arbitrary. -/
theorem bracket_congr {m k n : ℕ} {a a' : Operator K m} {b b' : Operator K k}
    (ha : ∀ j i, i ≤ n+k → coeff i (a j) = coeff i (a' j))
    (hb : ∀ j i, i ≤ n+m → coeff i (b j) = coeff i (b' j))
    (f : PowerSeries K) :
    coeff n (act a (act b f) - act b (act a f)) =
      coeff n (act a' (act b' f) - act b' (act a' f)) := by
  simp only [map_sub]
  congr 1
  · apply act_congr (fun j i hi => ha j i (by omega))
    intro t ht
    exact act_congr (fun j i hi => hb j i (by omega)) (fun _ _ => rfl)
  · apply act_congr (fun j i hi => hb j i (by omega))
    intro t ht
    exact act_congr (fun j i hi => ha j i (by omega)) (fun _ _ => rfl)

/-- Treat the input test as a linear map. This reduces a row to finitely
many unit monomials, uniformly at both possible orders of composition. -/
def linearAct {m : ℕ} (a : Operator K m) : PowerSeries K →ₗ[K] PowerSeries K where
  toFun := act a
  map_add' f g := by
    have iter (n : ℕ) : (derivative (R := K))^[n] (f+g) =
        (derivative (R := K))^[n] f + (derivative (R := K))^[n] g := by
      induction n with
      | zero => rfl
      | succ n ih => simp only [Function.iterate_succ_apply', ih, map_add]
    simp only [act, iter, mul_add, Finset.sum_add_distrib]
  map_smul' c f := by
    have iter (n : ℕ) : (derivative (R := K))^[n] (c • f) =
        c • (derivative (R := K))^[n] f := by
      induction n with
      | zero => rfl
      | succ n ih => simp only [Function.iterate_succ_apply', ih, Derivation.map_smul]
    simp only [act, iter, mul_smul_comm, Finset.smul_sum,
      RingHom.id_apply]

def linearBracket {m k : ℕ} (a : Operator K m) (b : Operator K k) :
    PowerSeries K →ₗ[K] PowerSeries K :=
  (linearAct a).comp (linearAct b) - (linearAct b).comp (linearAct a)

theorem row_from_monomials {m k n : ℕ} (a : Operator K m) (b : Operator K k)
    (h : ∀ i ≤ n+m+k, coeff n (linearBracket a b (monomial i 1)) =
      coeff n (monomial i (1 : K))) (f : PowerSeries K) :
    coeff n (linearBracket a b f) = coeff n f := by
  let N := n+m+k
  let g := ∑ i ∈ Finset.range (N+1), coeff i f • monomial i (1 : K)
  have hfg (i : ℕ) (hi : i ≤ N) : coeff i f = coeff i g := by
    simp [g, map_sum, coeff_monomial, Finset.mem_range.mpr (Nat.lt_succ_of_le hi)]
  have left : coeff n (act a (act b f)) = coeff n (act a (act b g)) := by
    apply local_action
    intro i hi
    exact local_action _ _ _ (fun j hj => hfg j (by dsimp [N]; omega))
  have right : coeff n (act b (act a f)) = coeff n (act b (act a g)) := by
    apply local_action
    intro i hi
    exact local_action _ _ _ (fun j hj => hfg j (by dsimp [N]; omega))
  have gpass : coeff n (linearBracket a b g) = coeff n g := by
    simp only [g, map_sum, map_smul]
    apply Finset.sum_congr rfl
    intro i hi
    rw [h i (Nat.le_of_lt_succ (Finset.mem_range.mp hi))]
  change coeff n (act a (act b f) - act b (act a f)) = _
  rw [map_sub, left, right, ← map_sub]
  exact gpass.trans (hfg n (by dsimp [N]; omega)).symm

/-- Assemble genuine power-series coefficients from the selected stages of finite jets. -/
def assemble {m : ℕ} (jets : ℕ → Operator K m) (stage : ℕ → ℕ) : Operator K m :=
  fun j => PowerSeries.mk (fun i => coeff i (jets (stage i) j))

theorem coeff_assemble {m : ℕ} (jets : ℕ → Operator K m) (stage : ℕ → ℕ)
    (i : ℕ) (j : Fin (m+1)) :
    coeff i (assemble jets stage j) = coeff i (jets (stage i) j) := by
  simp [assemble]

/-- A stabilized jet tower satisfying each coefficient of the bracket from
some stage onward gives actual bounded-order operators with exact unit bracket. -/
theorem unit_bracket_at_limit {m k : ℕ} (a : ℕ → Operator K m) (b : ℕ → Operator K k)
    (stage : ℕ → ℕ) (mono : Monotone stage)
    (ha : ∀ j i t, stage i ≤ t → coeff i (a t j) = coeff i (a (stage i) j))
    (hb : ∀ j i t, stage i ≤ t → coeff i (b t j) = coeff i (b (stage i) j))
    (pass : ∀ n, ∃ s, ∀ t ≥ s, ∀ f : PowerSeries K,
      coeff n (act (a t) (act (b t) f) - act (b t) (act (a t) f)) = coeff n f) :
    ∀ f, act (assemble a stage) (act (assemble b stage) f) -
      act (assemble b stage) (act (assemble a stage) f) = f := by
  intro f
  ext n
  obtain ⟨s, hs⟩ := pass n
  let t := max s (stage (n + max m k))
  have later {i : ℕ} (hi : i ≤ n + max m k) : stage i ≤ t :=
    (mono hi).trans (le_max_right _ _)
  have he := bracket_congr (a := a t) (a' := assemble a stage)
    (b := b t) (b' := assemble b stage) (n := n)
    (fun j i hi => (ha j i t (later (hi.trans (Nat.add_le_add_left (le_max_right m k) n)))).trans
      (coeff_assemble a stage i j).symm)
    (fun j i hi => (hb j i t (later (hi.trans (Nat.add_le_add_left (le_max_left m k) n)))).trans
      (coeff_assemble b stage i j).symm) f
  exact he.symm.trans (hs t (le_max_left _ _) f)

theorem unit_bracket_from_monomial_jets {m k : ℕ} (a : ℕ → Operator K m) (b : ℕ → Operator K k)
    (stage : ℕ → ℕ) (mono : Monotone stage)
    (ha : ∀ j i t, stage i ≤ t → coeff i (a t j) = coeff i (a (stage i) j))
    (hb : ∀ j i t, stage i ≤ t → coeff i (b t j) = coeff i (b (stage i) j))
    (pass : ∀ n, ∃ s, ∀ t ≥ s, ∀ i ≤ n+m+k,
      coeff n (linearBracket (a t) (b t) (monomial i 1)) = coeff n (monomial i (1 : K))) :
    ∀ f, act (assemble a stage) (act (assemble b stage) f) -
      act (assemble b stage) (act (assemble a stage) f) = f := by
  apply unit_bracket_at_limit a b stage mono ha hb
  intro n
  obtain ⟨s,hs⟩ := pass n
  exact ⟨s,fun t ht => row_from_monomials (a t) (b t) (hs t ht)⟩

end
end LocalOperatorLimit

#print axioms LocalOperatorLimit.unit_bracket_at_limit
#print axioms LocalOperatorLimit.unit_bracket_from_monomial_jets
