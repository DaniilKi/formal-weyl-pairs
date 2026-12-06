import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases

/-!
# Arithmetic steps of the second supplement to Paper 16 (single-coefficient recovery)

Trust boundary: these lemmas are the purely arithmetic steps; none of the differential,
Picard-Vessiot or analytic content is modelled.

* `residue_contradiction`: Theorem 5, step 4 / "origin residue count".  The fractional layer
  at zero gives `a(0) = 2p - 1/4` with `v_7(p) <= -2` (research note CUBIC_ZERO_FRACTIONAL_POLE); the
  residue theorem on `a dt/t` over the cover `z^7 = t` gives `a(0) = -23/28 + (4/7) N` with
  `N = sum of the pole multiplicities nu` an integer.  Writing `p = u / (49 w)` with integers `u, w`,
  `7 ∤ u`, `w ≠ 0` (this is `v_7(p) <= -2`, with equality exactly when `7 ∤ w`), the two expressions never agree.  In the supplement (Theorem 5 step 4) the
  hypothesis `7 ∤ u` comes from the origin certificate `49 a(0) ≡ -2 n^2/k^2 (mod 7)`, `7 ∤ n, k`.
* `seven_not_dvd_factorial`: Theorem 8(c) support: `7 ∤ n!` for `n ≤ 6`, so no Weyl group of a
  reductive subgroup of `GL_n`, `n ≤ 6`, (embedded in `S_n`) has order divisible by `7`.
* `jet_counts`: Theorem 3: NUMERAL IDENTITIES ONLY, `142 - 132 = 10` and the superseded principal-symbol count
  `54 - 38 = 16`; no jet, rank or field is modelled.
-/

/-- Origin residue count (Supplement Theorem 5, step 4). -/
theorem residue_contradiction (u w N : ℤ) (hu : ¬ (7 : ℤ) ∣ u) (hw : w ≠ 0) :
    (2 * ((u : ℚ) / (49 * (w : ℚ))) - 1 / 4) ≠ -23 / 28 + 4 * (N : ℚ) / 7 := by
  intro h
  have hw' : (w : ℚ) ≠ 0 := by exact_mod_cast hw
  have h1 : (8 * (u : ℚ)) = 112 * ((N : ℚ) - 1) * (w : ℚ) := by
    field_simp at h
    linarith
  have h2 : 8 * u = 112 * (N - 1) * w := by exact_mod_cast h1
  apply hu
  refine ⟨2 * (N - 1) * w, ?_⟩
  linarith [h2]

/-- `7` divides no factorial `n!` with `n ≤ 6`. -/
theorem seven_not_dvd_factorial (n : ℕ) (hn : n ≤ 6) : ¬ (7 ∣ Nat.factorial n) := by
  interval_cases n <;> decide

theorem jet_counts : 142 - 132 = 10 ∧ 54 - 38 = 16 := by norm_num

#print axioms residue_contradiction
#print axioms seven_not_dvd_factorial
#print axioms jet_counts
