import Mathlib.GroupTheory.SpecificGroups.Alternating
import Mathlib.Data.ZMod.Basic

/-!
# Supplement Theorem 8 (rank-seven step): the group-theoretic part of "no primitive 7th root of unity"

PAPER STATEMENT.  "The splitting field of the quartic `512Z^4+768Z^3+672Z^2+280Z+63` has Galois group `A_4`,
so it contains no primitive seventh root of unity (the abelianization of `A_4` has order 3, while
`Gal(Q(ζ_7)/Q)` is cyclic of order 6)."

WHAT IS MODELLED.  Only the group theory: there is no surjective homomorphism `A_4 → C_6`.  (If
`ζ_7 ∈ K` then `Q(ζ_7)/Q` is Galois, so restriction gives a surjection `Gal(K/Q) → Gal(Q(ζ_7)/Q) ≅ C_6`.)

WHAT IS NOT MODELLED.  That the Galois group of the quartic is `A_4` (checked exactly in
`evidence/hardening-2026-12-06/check_quartic_A4_independent.py` and by SymPy in the original check), and the Galois
correspondence (standard).
-/

namespace A4NoC6

/-- every cube in `A_4` is a commutator (cubes of 3-cycles are `1`, cubes of double transpositions are themselves,
and the double transpositions are commutators). -/
theorem cube_is_commutator :
    ∀ x : alternatingGroup (Fin 4), ∃ a b : alternatingGroup (Fin 4), x ^ 3 = a * b * a⁻¹ * b⁻¹ := by
  decide +kernel

theorem no_surjection_to_C6 :
    ¬ ∃ φ : alternatingGroup (Fin 4) →* Multiplicative (ZMod 6), Function.Surjective φ := by
  rintro ⟨φ, hφ⟩
  obtain ⟨x, hx⟩ := hφ (Multiplicative.ofAdd 1)
  obtain ⟨a, b, hab⟩ := cube_is_commutator x
  have h1 : φ (x ^ 3) = 1 := by
    rw [hab]
    simp [map_mul, map_inv, mul_comm, mul_left_comm, mul_assoc]
  rw [map_pow, hx] at h1
  revert h1
  decide

end A4NoC6

#print axioms A4NoC6.cube_is_commutator
#print axioms A4NoC6.no_surjection_to_C6
