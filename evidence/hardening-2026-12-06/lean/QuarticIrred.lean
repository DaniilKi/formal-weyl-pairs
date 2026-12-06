import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.NormNum.Prime
import Mathlib.Tactic.ComputeDegree

/-!
# Supplement Theorem 8 (sharpness of the rank-seven threshold): irreducibility of the quartic over Q

PAPER STATEMENT.  Second supplement to Paper 16, Theorem 8, sharpness paragraph: "we verified exactly that
this quartic `512Z^4+768Z^3+672Z^2+280Z+63` is irreducible with discriminant `2^30 3^6 7^2` and Galois
group `A_4`".  This file proves only the first of these facts: the quartic is irreducible over `Q`.

METHOD.  Gauss lemma (the polynomial is primitive, its coefficients `512` and `63` are coprime) reduces the
question to `Z[X]`.  A factorisation `Q = g h` in `Z[X]` has `deg g + deg h = 4`.  The leading coefficient
`512` is a unit modulo `5` and modulo `13`, so degrees are preserved by reduction.
* modulo `13` the quartic has no root, so no factor of degree `1` (hence none of degree `3`);
* modulo `5` the quartic is `2 (X-1) (X^3+X+1)` with `X^3+X+1` irreducible (no root), so a factor of
  degree `2` would force the irreducible cubic to divide a polynomial of degree `2`.

WHAT IS NOT MODELLED.  The discriminant and the Galois group `A_4` (exact scripts `evidence/hardening-2026-12-06/check_quartic_A4_independent.py`);
the group-theoretic half "no surjection `A_4 -> C_6`" is in `A4NoC6.lean`.  Irreducibility alone does not give `A_4`.
-/

open Polynomial

namespace QuarticIrred

instance fact_prime_five : Fact (Nat.Prime 5) := ⟨by norm_num⟩
instance fact_prime_thirteen : Fact (Nat.Prime 13) := ⟨by norm_num⟩

lemma noroot13 : ∀ y : ZMod 13, (512 * y ^ 4 + 768 * y ^ 3 + 672 * y ^ 2 + 280 * y + 63 : ZMod 13) ≠ 0 := by
  decide +kernel

lemma noroot5 : ∀ y : ZMod 5, y ^ 3 + y + 1 ≠ 0 := by
  decide +kernel

/-- the quartic `512 X^4 + 768 X^3 + 672 X^2 + 280 X + 63` over `Z`. -/
noncomputable def Q : ℤ[X] := C 512 * X ^ 4 + C 768 * X ^ 3 + C 672 * X ^ 2 + C 280 * X + C 63

lemma natDegree_Q : Q.natDegree = 4 := by
  unfold Q; compute_degree!

lemma coeff4_Q : Q.coeff 4 = 512 := by
  simp [Q, coeff_X_pow, coeff_X]

lemma coeff0_Q : Q.coeff 0 = 63 := by
  simp [Q, coeff_X_pow, coeff_X]

lemma leadingCoeff_Q : Q.leadingCoeff = 512 := by
  rw [leadingCoeff, natDegree_Q, coeff4_Q]

lemma primitive_Q : Q.IsPrimitive := by
  intro r hr
  obtain ⟨q, hq⟩ := hr
  have h4 : (512 : ℤ) = r * q.coeff 4 := by rw [← coeff4_Q, hq, coeff_C_mul]
  have h0 : (63 : ℤ) = r * q.coeff 0 := by rw [← coeff0_Q, hq, coeff_C_mul]
  have hcop : IsCoprime (512 : ℤ) 63 := by
    rw [Int.isCoprime_iff_gcd_eq_one]; norm_num
  exact hcop.isUnit_of_dvd' ⟨_, h4⟩ ⟨_, h0⟩

lemma nd_add (g h : ℤ[X]) (e : Q = g * h) : g.natDegree + h.natDegree = 4 := by
  have hg : g ≠ 0 := by
    rintro rfl
    have := natDegree_Q
    rw [e] at this
    simp at this
  have hh : h ≠ 0 := by
    rintro rfl
    have := natDegree_Q
    rw [e] at this
    simp at this
  rw [← natDegree_mul hg hh, ← e, natDegree_Q]

/-- reduction modulo a prime not dividing `512` preserves the degrees of the two factors -/
lemma map_deg (p : ℕ) [Fact p.Prime] (hp : ¬ (p : ℤ) ∣ 512) (g h : ℤ[X]) (e : Q = g * h) :
    (g.map (Int.castRingHom (ZMod p))).natDegree = g.natDegree ∧
    (h.map (Int.castRingHom (ZMod p))).natDegree = h.natDegree := by
  have hsum := nd_add g h e
  have hlc : (Int.castRingHom (ZMod p)) Q.leadingCoeff ≠ 0 := by
    rw [leadingCoeff_Q]
    intro h0
    apply hp
    have h1 : ((512 : ℤ) : ZMod p) = 0 := by simpa using h0
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd 512 p).1 h1
  have hmap := natDegree_map_of_leadingCoeff_ne_zero (Int.castRingHom (ZMod p)) hlc
  rw [natDegree_Q] at hmap
  have hne : Q.map (Int.castRingHom (ZMod p)) ≠ 0 := by
    intro h0
    rw [h0] at hmap
    simp at hmap
  have hprod : g.map (Int.castRingHom (ZMod p)) * h.map (Int.castRingHom (ZMod p))
      = Q.map (Int.castRingHom (ZMod p)) := by
    rw [e, Polynomial.map_mul]
  have hg' : g.map (Int.castRingHom (ZMod p)) ≠ 0 := by
    intro h0; apply hne; rw [← hprod, h0]; simp
  have hh' : h.map (Int.castRingHom (ZMod p)) ≠ 0 := by
    intro h0; apply hne; rw [← hprod, h0]; simp
  have h2 := natDegree_mul hg' hh'
  rw [hprod, hmap] at h2
  have h3 : (g.map (Int.castRingHom (ZMod p))).natDegree ≤ g.natDegree := natDegree_map_le
  have h4 : (h.map (Int.castRingHom (ZMod p))).natDegree ≤ h.natDegree := natDegree_map_le
  omega

/-- no factor of degree one: modulo 13 the quartic has no root. -/
lemma no_deg1 (g h : ℤ[X]) (e : Q = g * h) : g.natDegree ≠ 1 := by
  intro hg1
  obtain ⟨h1, -⟩ := map_deg 13 (by decide) g h e
  have hdeg : (g.map (Int.castRingHom (ZMod 13))).degree = 1 := by
    have hne : g.map (Int.castRingHom (ZMod 13)) ≠ 0 := by
      intro h0; rw [h0, natDegree_zero] at h1; omega
    rw [degree_eq_natDegree hne, h1, hg1]; rfl
  obtain ⟨x, hx⟩ := exists_root_of_degree_eq_one hdeg
  have hprod : (g.map (Int.castRingHom (ZMod 13))).eval x * (h.map (Int.castRingHom (ZMod 13))).eval x
      = (Q.map (Int.castRingHom (ZMod 13))).eval x := by
    rw [← eval_mul, ← Polynomial.map_mul, ← e]
  rw [IsRoot.def.mp hx, zero_mul] at hprod
  apply noroot13 x
  have : (Q.map (Int.castRingHom (ZMod 13))).eval x
      = (512 * x ^ 4 + 768 * x ^ 3 + 672 * x ^ 2 + 280 * x + 63 : ZMod 13) := by
    simp [Q]
  rw [← this, ← hprod]

lemma cubic5_irred : Irreducible (X ^ 3 + X + 1 : (ZMod 5)[X]) := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have : (X ^ 3 + X + 1 : (ZMod 5)[X]).natDegree = 3 := by compute_degree!
    simp [this]
  · intro x
    simpa [IsRoot.def] using noroot5 x

lemma Q_map5 : Q.map (Int.castRingHom (ZMod 5)) = (2 * (X - 1)) * (X ^ 3 + X + 1) := by
  have hQ : Q = 512 * X ^ 4 + 768 * X ^ 3 + 672 * X ^ 2 + 280 * X + 63 := by
    simp [Q]
  have key : Q = 2 * (X - 1) * (X ^ 3 + X + 1)
      + 5 * (102 * X ^ 4 + 154 * X ^ 3 + 134 * X ^ 2 + 56 * X + 13) := by
    rw [hQ]; ring
  have h5 : (5 : (ZMod 5)[X]) = 0 := by
    have h : (5 : ZMod 5) = 0 := by decide
    calc (5 : (ZMod 5)[X]) = C (5 : ZMod 5) := (map_ofNat C 5).symm
      _ = 0 := by rw [h, map_zero]
  rw [key]
  simp [Polynomial.map_add, Polynomial.map_mul, h5]

/-- no factor of degree two: modulo 5 the quartic is `2 (X-1) (X^3+X+1)` with the cubic irreducible. -/
lemma no_deg2 (g h : ℤ[X]) (e : Q = g * h) : g.natDegree ≠ 2 := by
  intro hg2
  obtain ⟨h1, h2⟩ := map_deg 5 (by decide) g h e
  have hsum := nd_add g h e
  have hh2 : h.natDegree = 2 := by omega
  have hprod : g.map (Int.castRingHom (ZMod 5)) * h.map (Int.castRingHom (ZMod 5))
      = (2 * (X - 1)) * (X ^ 3 + X + 1) := by
    rw [← Q_map5, ← Polynomial.map_mul, ← e]
  have hprime : Prime (X ^ 3 + X + 1 : (ZMod 5)[X]) := cubic5_irred.prime
  have hdvd : (X ^ 3 + X + 1 : (ZMod 5)[X]) ∣ g.map (Int.castRingHom (ZMod 5)) * h.map (Int.castRingHom (ZMod 5)) := by
    rw [hprod]; exact dvd_mul_left _ _
  have hmonic : (X ^ 3 + X + 1 : (ZMod 5)[X]).Monic := by monicity!
  have hcub : (X ^ 3 + X + 1 : (ZMod 5)[X]).natDegree = 3 := by compute_degree!
  have hg' : g.map (Int.castRingHom (ZMod 5)) ≠ 0 := by
    intro h0; rw [h0, natDegree_zero] at h1; omega
  have hh' : h.map (Int.castRingHom (ZMod 5)) ≠ 0 := by
    intro h0; rw [h0, natDegree_zero] at h2; omega
  rcases hprime.dvd_or_dvd hdvd with hd | hd
  · have := hmonic.natDegree_le_of_dvd hg' hd
    omega
  · have := hmonic.natDegree_le_of_dvd hh' hd
    omega

theorem Q_irreducible_int : Irreducible Q := by
  rw [irreducible_iff]
  refine ⟨?_, ?_⟩
  · intro hu
    have := natDegree_eq_zero_of_isUnit hu
    rw [natDegree_Q] at this
    omega
  · intro a b e
    have hsum := nd_add a b e
    have hunit0 : ∀ c d : ℤ[X], Q = c * d → c.natDegree = 0 → IsUnit c := by
      intro c d ecd hc
      rw [eq_C_of_natDegree_eq_zero hc] at ecd ⊢
      rw [isUnit_C]
      exact primitive_Q _ ⟨d, ecd⟩
    have hcases : a.natDegree = 0 ∨ a.natDegree = 1 ∨ a.natDegree = 2 ∨ a.natDegree = 3 ∨ a.natDegree = 4 := by
      omega
    rcases hcases with h | h | h | h | h
    · left; exact hunit0 a b e h
    · exact absurd h (no_deg1 a b e)
    · exact absurd h (no_deg2 a b e)
    · exact absurd (show b.natDegree = 1 by omega) (no_deg1 b a (by rw [e, mul_comm]))
    · right; exact hunit0 b a (by rw [e, mul_comm]) (by omega)

/-- **Supplement Theorem 8, sharpness paragraph (irreducibility half).** -/
theorem Q_irreducible_rat :
    Irreducible ((512 : ℚ[X]) * X ^ 4 + 768 * X ^ 3 + 672 * X ^ 2 + 280 * X + 63) := by
  have h := (IsPrimitive.Int.irreducible_iff_irreducible_map_cast primitive_Q).mp Q_irreducible_int
  have hm : Q.map (Int.castRingHom ℚ)
      = (512 : ℚ[X]) * X ^ 4 + 768 * X ^ 3 + 672 * X ^ 2 + 280 * X + 63 := by
    simp [Q]
  rwa [hm] at h

end QuarticIrred

#print axioms QuarticIrred.Q_irreducible_int
#print axioms QuarticIrred.Q_irreducible_rat
