import Mathlib

namespace CubicAnalyticInfinity

/-- Once the three coefficient equations at a supercritical rational weight
are extracted, no lower term can occupy the face. Coefficients are complex. -/
theorem supercritical_face (s : ℚ) (hs : 5 / 7 < s) (h c e : ℂ)
    (h4 : (6 * (s : ℂ) - 2) * c = (4 * (s : ℂ) - 1) * h)
    (h2 : (12 * (s : ℂ) - 6) * e + (2 - 2 * (s : ℂ)) * h * c = h ^ 2)
    (h0 : (4 * (s : ℂ) - 2) * h * e = 0) : h = 0 ∧ c = 0 ∧ e = 0 := by
  have hn (a b : ℚ) (hab : a*s-b ≠ 0) : (a : ℂ)*(s : ℂ)-(b : ℂ) ≠ 0 := by
    exact_mod_cast hab
  have h6 := hn 6 2 (by linarith)
  have h12 := hn 12 6 (by linarith)
  have h42 := hn 4 2 (by linarith)
  norm_num at h6 h12 h42
  rcases eq_or_ne h 0 with rfl | hh
  · simp_all [mul_eq_zero]
  · have he : e = 0 := (mul_eq_zero.mp h0).resolve_left (mul_ne_zero h42 hh)
    subst e
    have hlin : (2 - 2 * (s : ℂ)) * c = h := by
      apply mul_left_cancel₀ hh
      linear_combination h2
    have hz : (4 * (s : ℂ) * (1 - 2 * (s : ℂ))) * h = 0 := by
      linear_combination -(2 - 2 * (s : ℂ)) * h4 + (6 * (s : ℂ) - 2) * hlin
    have hfac : (4 * (s : ℂ) * (1 - 2 * (s : ℂ))) ≠ 0 := by
      exact_mod_cast (show 4*s*(1-2*s) ≠ 0 from mul_ne_zero (by linarith) (by linarith))
    exact (hh ((mul_eq_zero.mp hz).resolve_left hfac)).elim

/-- Scalar elimination at critical weight, starting from the coefficients
of y^4,y^2,1 in the leading commutator. -/
theorem critical_face (a b c l : ℂ) (hl : l ≠ 0)
    (h4 : (a^2-4*b)*(a*(a^2-4*b)+16*c)=0)
    (h2 : b*(a^2-4*b)^2+4*a*c*(a^2-4*b)-96*c^2=0)
    (h0 : -3*c*((a^2-4*b)^2+32*a*c)=448*l) :
    b = 5*a^2/8 ∧ c = 3*a^3/32 ∧ a^7 = -8192*l/27 ∧ a ≠ 0 := by
  rcases mul_eq_zero.mp h4 with hd | hc
  · rw [hd] at h2
    have hcz : c = 0 := by
      by_contra hn
      simp [hn] at h2
    simp [hcz, hl] at h0
  · have hd : a^2-4*b ≠ 0 := by
      intro h
      rw [h] at hc
      have hcz : c = 0 := by linear_combination hc / 16
      simp [hcz, hl] at h0
    have hc' : c = -a*(a^2-4*b)/16 := by linear_combination hc / 16
    rw [hc'] at h2
    have prod : (a^2-4*b)^2*(b-5*a^2/8)=0 := by linear_combination h2
    have hb : b = 5*a^2/8 := sub_eq_zero.mp ((mul_eq_zero.mp prod).resolve_left (pow_ne_zero 2 hd))
    rw [hb] at hc'
    have hc'' : c = 3*a^3/32 := by linear_combination hc'
    rw [hb,hc''] at h0
    have ha : a^7 = -8192*l/27 := by linear_combination (-128/189 : ℂ)*h0
    refine ⟨hb,hc'',ha, ?_⟩
    intro h
    rw [h] at ha
    apply hl
    linear_combination (27/8192 : ℂ)*ha

/-- Numerical close of Riemann--Hurwitz for a connected two-point cover.
The input sums encode the degree formula over the two exceptional fibres. -/
theorem two_fibre_contradiction
    (g n : ℕ) (e₀ eInf : Multiset ℕ) (h₀ : 1 ∈ e₀) (hInf : eInf ≠ 0)
    (s₀ : e₀.sum = n) (sInf : eInf.sum = n)
    (rh : 2*g + e₀.card + eInf.card = 2)
    (ram : ∀ e ∈ eInf, 7 ∣ e) : False := by
  obtain ⟨a, ha⟩ := Multiset.exists_mem_of_ne_zero hInf
  obtain ⟨m, rfl⟩ := Multiset.exists_cons_of_mem ha
  obtain ⟨t, ht⟩ := Multiset.exists_cons_of_mem h₀
  rw [ht] at rh s₀
  simp only [Multiset.card_cons] at rh
  have hm : m.card = 0 := by omega
  have ht' : t.card = 0 := by omega
  simp only [Multiset.card_eq_zero] at hm ht'
  subst m
  subst t
  simp at s₀ sInf
  have h7 := ram a (by simp)
  omega

#print axioms two_fibre_contradiction
#print axioms supercritical_face
#print axioms critical_face
end CubicAnalyticInfinity
