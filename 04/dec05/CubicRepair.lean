import Mathlib.Tactic

namespace CubicRepair

/-- One pair of shift polynomials, viewed by its two evaluations. -/
abbrev Layer := (ℚ → ℚ) × (ℚ → ℚ)
abbrev Jet := ℕ → Layer

/-- Distances here are divided by five. The pair of terms contributes to
shift 5(i+j)-10, acting on an arbitrary monomial exponent x. -/
def productRow (i j : ℕ) (p q : ℚ → ℚ) (x : ℚ) : ℚ :=
  p (x + 5*j - 6) * q x - q (x + 5*i - 4) * p x

def row (a : Jet) (d : ℕ) (x : ℚ) : ℚ :=
  ∑ i ∈ Finset.range (d+1), productRow i (d-i) (a i).1 (a (d-i)).2 x

def response (a b : Jet) (d : ℕ) (x : ℚ) : ℚ :=
  ∑ i ∈ Finset.range (d+1),
    (productRow i (d-i) (b i).1 (a (d-i)).2 x +
     productRow i (d-i) (a i).1 (b (d-i)).2 x)

theorem exact_response (a b : Jet) (r d : ℕ) (hb : ∀ i < r, b i = 0) (hd : d < 2*r)
    (x : ℚ) : row (a+b) d x = row a d x + response a b d x := by
  unfold row response
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  have hid := Finset.mem_range.mp hi
  by_cases h : i < r
  · simp [productRow, Pi.add_apply, hb i h]
    ring
  · have q : d-i < r := by omega
    simp [productRow, Pi.add_apply, hb (d-i) q]
    ring

theorem row_congr (a b : Jet) (d : ℕ) (h : ∀ i ≤ d, a i = b i) :
    ∀ x, row a d x = row b d x := by
  intro x
  unfold row
  apply Finset.sum_congr rfl
  intro i hi
  rw [h i (by have := Finset.mem_range.mp hi; omega), h (d-i) (Nat.sub_le _ _)]

/-- From the finite seed and one three-distance linear solve at every
stage, construct an infinite jet satisfying every actual bracket row. -/
theorem all_rows (target : ℕ → ℚ → ℚ) (allowed : ℕ → Layer → Prop) (seed : Jet)
    (admiss : ∀ i, allowed i (seed i))
    (passes : ∀ d ≤ 4, row seed d = target d)
    (solve : ∀ (r : ℕ), 3 ≤ r → ∀ a : Jet,
      (∀ d < r+2, row a d = target d) →
      (∀ i < 3, a i = seed i) →
      (∀ i, allowed i (a i)) →
      ∃ b : Jet, (∀ i, allowed i ((a+b) i)) ∧ (∀ i < r, b i = 0) ∧
        (∀ x, response a b r x = 0) ∧ (∀ x, response a b (r+1) x = 0) ∧
        (∀ x, response a b (r+2) x = target (r+2) x - row a (r+2) x)) :
    ∃ a : Jet, (∀ i, allowed i (a i)) ∧ (∀ i < 3, a i = seed i) ∧
      ∀ d, row a d = target d := by
  classical
  let Good (n : ℕ) (a : Jet) := (∀ d ≤ n+4, row a d = target d) ∧
    (∀ i < 3, a i = seed i) ∧ ∀ i, allowed i (a i)
  have step (n : ℕ) (a : Jet) (hg : Good n a) :
      ∃ a' : Jet, Good (n+1) a' ∧ ∀ i < n+3, a' i = a i := by
    let r := n+3
    have hr : 3 ≤ r := by dsimp [r]; omega
    obtain ⟨b,hallowed,hb,h0,h1,h2⟩ :=
      solve r hr a (fun d hd => hg.1 d (by dsimp [r] at hd; omega)) hg.2.1 hg.2.2
    have fixed (i : ℕ) (hi : i < r) : (a+b) i = a i := by simp [hb i hi]
    refine ⟨a+b, ⟨?_,fun i hi => (fixed i (by omega)).trans (hg.2.1 i hi), hallowed⟩,fixed⟩
    intro d hd
    by_cases h : d < r
    · exact (funext (row_congr _ _ d (fun i hi => fixed i (by omega)))).trans
        (hg.1 d (by dsimp [r] at h; omega))
    · have le : d ≤ r+2 := by dsimp [r]; omega
      funext x
      rw [exact_response a b r d hb (by omega)]
      rcases (show d = r ∨ d = r+1 ∨ d = r+2 by omega) with e | e | e
      · subst d
        rw [h0,add_zero,hg.1 r (by dsimp [r]; omega)]
      · subst d
        rw [h1,add_zero,hg.1 (r+1) (by dsimp [r]; omega)]
      · subst d
        rw [h2]
        ring
  let advance (n : ℕ) (a : {a : Jet // Good n a}) : {a : Jet // Good (n+1) a} :=
    ⟨(step n a.val a.property).choose,(step n a.val a.property).choose_spec.1⟩
  let jets : (n : ℕ) → {a : Jet // Good n a} :=
    Nat.rec ⟨seed,passes,(fun _ _ => rfl),admiss⟩ advance
  have fixes (n i : ℕ) (hi : i < n+3) : (jets (n+1)).val i = (jets n).val i :=
    (step n (jets n).val (jets n).property).choose_spec.2 i hi
  have later (i n : ℕ) (hi : i ≤ n) : (jets n).val i = (jets i).val i := by
    induction n, hi using Nat.le_induction with
    | base => rfl
    | succ n hn ih => exact (fixes n i (by omega)).trans ih
  let a : Jet := fun i => (jets i).val i
  refine ⟨a,fun i => (jets i).property.2.2 i,fun i hi => (jets i).property.2.1 i hi,?_⟩
  intro d
  exact (funext (row_congr a (jets d).val d (fun i hi => (later i d hi).symm))).trans
    ((jets d).property.1 d (by omega))

end CubicRepair

#print axioms CubicRepair.exact_response
#print axioms CubicRepair.all_rows
