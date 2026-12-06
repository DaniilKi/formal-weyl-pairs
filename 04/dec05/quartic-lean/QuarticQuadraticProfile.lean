import QuarticOmitted
import QuarticFaceEndpoint

namespace QuarticQuadraticProfile
open Polynomial QuarticFace QuarticFaceEndpoint QuarticOmitted
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

/-- A lone possible first-operator pivot and the low equations determine
the complete second-degree partner at the quadratic boundary weight. -/
theorem low_only (w : ℤ) (hw : w<0) (A B b e : K) (hA : A≠0) (hB : B≠0)
    (V : K[X]) (hv : V.natDegree≤12)
    (low : ∀ n : ℕ,n≤16 →
      (X^8*red ((2*w-16:ℤ):K) (defect A B (C e*X^16) V)+
        poisson (w:K) ((w:K)-4) (X^13*(1+X)^3) (C b*X^10*(1+X)^2)).coeff (n+8)=0) :
    e=0 ∧ V=C (-b/(8*A))*X^11*(1+X) := by
  let V0 : K[X] := C (-b/(8*A))*X^11*(1+X)
  have hu : (C e*X^16 : K[X]).natDegree≤16 := by compute_degree
  have orig := quadratic_defect w hw b _ (degree_bound hu hv) low
  have scalar : (8*C A:K[X])*C (-b/(8*A))= -C b := by
    calc
      _ = C (8*A*(-b/(8*A))) := by simp [map_mul,C_ofNat]
      _ = -C b := by rw [show 8*A*(-b/(8*A))= -b by field_simp, map_neg]
  have known : 4*C A*g*V0+4*C A*g*V0= -(C b*X^14*(1+X)^2) := by
    unfold V0 g
    linear_combination (X^14*(1+X)^2)*scalar
  unfold defect at orig
  have double : (2:K[X])*(4*C A*g*(V-V0)-3*C B*(C e*X^16))=0 := by
    linear_combination orig-known
  have rel := sub_eq_zero.mp ((mul_eq_zero.mp double).resolve_left (by norm_num))
  obtain ⟨he,hd⟩ := no_lone_pivot hA hB rel
  exact ⟨he,sub_eq_zero.mp hd⟩

end
end QuarticQuadraticProfile
#print axioms QuarticQuadraticProfile.low_only

