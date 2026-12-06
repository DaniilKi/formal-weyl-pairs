import CubicAssembly
import CubicCoordinates
import CubicRepairStep

namespace CubicRealization
open CubicSeedBridge CubicBasis CubicNormal CubicRepair CubicAssembly CubicCoordinates
open PowerSeries FormalOperatorRows LocalOperatorLimit
noncomputable section

theorem expansions {s : Shape} {a : Jet} (ha : ∀ i,allowed s i (a i))
    (fixed : ∀ i<3,a i=seed s i) (i : ℕ) :
    ∃ (p : Expansion 6 (shP i) (a i).1) (q : Expansion 9 (shQ i) (a i).2),
    p.c 6 = (if i=0 then 1 else 0) ∧ q.c 9 = (if i=0 then 1 else 0) := by
  by_cases hi : i<3
  · rw [fixed i hi]
    refine ⟨earlyP s i hi,earlyQ s i hi,?_⟩
    cases s <;> interval_cases i <;> exact ⟨rfl,rfl⟩
  · obtain ⟨v,e⟩ := (show ∃ v,a i=dirs i v by simpa [allowed,show i≠0 by omega] using ha i)
    rw [e]
    refine ⟨lateP i (by omega) v,lateQ i (by omega) v,?_⟩
    norm_num [lateP,lateQ,show i≠0 by omega,Fin.sum_univ_succ,normalPow]

theorem top_assembly {m : ℕ} {sh : ℕ → ℤ} {p : ℕ → ℚ → ℚ}
    (E : ∀ d, Expansion m (sh d) (p d)) (j : Fin (m+1))
    (h : ∀ d,(E d).c j = if d=0 then 1 else 0) :
    assemble (fun N => truncOp (fun i => atom (E i)) N) (·+10) j =
      monomial (sh 0+j.val).toNat (1:ℚ) := by
  ext n
  rw [coeff_assemble]
  unfold truncOp
  rw [Finset.sum_eq_single 0]
  · simp [atom,h]
  · intro i _ hi
    simp [atom,h,hi]
  · intro hzero
    exact False.elim (hzero (Finset.mem_range.mpr (by omega)))

theorem act_scale {m} (c : ℚ) (B : Op m) (f : PowerSeries ℚ) :
    act (fun j => c • B j) f = c • act B f := by
  simp [act,Finset.smul_sum,smul_mul_assoc]

/-- A lift retains the three prescribed shift layers and both normal expansions. -/
structure Lift (s : Shape) where
  a : Jet
  admissible : ∀ i, allowed s i (a i)
  prefix_rows : ∀ i<3, a i=seed s i
  rows : ∀ d,row a d=target s d
  P : ∀ i,Expansion 6 (shP i) (a i).1
  Q : ∀ i,Expansion 9 (shQ i) (a i).2
  ptop : ∀ d,(P d).c 6 = if d=0 then 1 else 0
  qtop : ∀ d,(Q d).c 9 = if d=0 then 1 else 0

noncomputable def lift (s : Shape) (C : CubicMatrix.Inverse s) : Lift s := by
  let h := CubicRepairStep.solve_all s C
  let a := h.choose
  have ha : ∀ i, allowed s i (a i) := h.choose_spec.1
  have fix : ∀ i<3,a i=seed s i := h.choose_spec.2.1
  choose P Q ptop qtop using expansions ha fix
  exact ⟨a,ha,fix,h.choose_spec.2.2,P,Q,ptop,qtop⟩

def Lift.A {s} (e : Lift s) : Op 6 :=
  assemble (fun N => truncOp (fun i => atom (e.P i)) N) (·+10)

def Lift.B {s} (e : Lift s) : Op 9 :=
  assemble (fun N => truncOp (fun i => atom (e.Q i)) N) (·+10)

theorem lift_unit {s} (e : Lift s) :
    e.A 6 = monomial 2 1 ∧ (scalar s)⁻¹ • e.B 9 = monomial 3 (scalar s)⁻¹ ∧
    ∀ f, act e.A (act (fun j => (scalar s)⁻¹ • e.B j) f) -
      act (fun j => (scalar s)⁻¹ • e.B j) (act e.A f) = f := by
  let A := e.A
  let B := e.B
  have pa : A 6 = monomial 2 1 := top_assembly e.P 6 e.ptop
  have qb : B 9 = monomial 3 1 := top_assembly e.Q 9 e.qtop
  refine ⟨pa,?_,?_⟩
  · change (scalar s)⁻¹ • B 9 = _; rw [qb,←map_smul]; simp
  · intro f
    change act A (act (fun j => (scalar s)⁻¹ • B j) f) - act (fun j => (scalar s)⁻¹ • B j) (act A f) = f
    have h := scalar_action e.P e.Q (scalar s) (fun d x => congrFun (e.rows d) x) f
    change act A (act B f) - act B (act A f) = scalar s • f at h
    rw [act_scale,act_scale,show act A ((scalar s)⁻¹ • act B f) =
      (scalar s)⁻¹ • act A (act B f) from (linearAct A).map_smul _ _,←smul_sub,h]
    simp [smul_smul,scalar_ne_zero]

/-- Unit-commutator operators for each of the two rational finite seeds. -/
theorem regular_pair (s : Shape) (C : CubicMatrix.Inverse s) :
    ∃ (A : Op 6) (B : Op 9),
      A 6 = monomial 2 1 ∧ B 9 = monomial 3 (scalar s)⁻¹ ∧
      ∀ f, act A (act B f) - act B (act A f) = f :=
  ⟨(lift s C).A,fun j => (scalar s)⁻¹ • (lift s C).B j,lift_unit (lift s C)⟩
end
end CubicRealization
#print axioms CubicRealization.regular_pair
