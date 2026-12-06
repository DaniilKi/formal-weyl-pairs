import QuarticFaceNormal

namespace QuarticFaceEndpoint
open Polynomial QuarticFace QuarticFaceNormal
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

def profile (a b c e : K) : K[X] :=
  C a*X^13 + C b*X^14 + C c*X^15 + C e*X^16
def quotientFace (a b c : K) : K[X] :=
  X^10*(C a+C (b-a)*X+C (a-b+c)*X^2)

theorem quotient_exact (a b c : K) :
    g*quotientFace a b c=profile a b c (a-b+c) := by
  simp [g,quotientFace,profile,map_sub,map_add]; ring

theorem solve_faces {A B a b c e : K} (v : K[X]) (hA : A≠0) (hB : B≠0)
    (rel : 4*C A*g*v=3*C B*profile a b c e) :
    e=a-b+c ∧ v=C (3*B/(4*A))*quotientFace a b c := by
  have hp := minus_one hB rel
  simp [profile] at hp
  have he : e=a-b+c := by linear_combination hp
  refine ⟨he,?_⟩
  rw [he,←quotient_exact] at rel
  have ng : (4*C A*g : K[X]) ≠ 0 := by
    have h1 : (1+X : K[X]) ≠ 0 := by
      intro eq
      have := congrArg (Polynomial.eval (0:K)) eq
      simpa using this
    exact mul_ne_zero (mul_ne_zero (by norm_num) (by simpa using hA))
      (mul_ne_zero (pow_ne_zero _ X_ne_zero) h1)
  apply mul_left_cancel₀ ng
  rw [rel]
  have scal : (4*C A : K[X])*C (3*B/(4*A))=3*C B := by
    rw [← C_ofNat 4, ← C_ofNat 3,← C_mul,← C_mul,← C_mul]
    congr 1
    field_simp
  linear_combination -(g*quotientFace a b c)*scal

/-- No higher occupied weight can consist only of an apparent momentum-16 pivot. -/
theorem no_lone_pivot {A B e : K} {v : K[X]} (hA : A≠0) (hB : B≠0)
    (rel : 4*C A*g*v = 3*C B*(C e*X^16)) : e=0 ∧ v=0 := by
  have h := solve_faces (a:=0) (b:=0) (c:=0) v hA hB (by simpa [profile] using rel)
  simpa [quotientFace] using h

/-- Output deficits used to determine a highest face. -/
theorem row_budget (D J m : ℕ) (w w0 : ℤ)
    (weight : 4*w0=4-(D:ℤ)+5*J) (above : w0≤w) (hm : m≤24) :
    5*(m:ℤ)-4*(w+9) ≤ D+5*(16-(J:ℤ)) := by omega

/-- A later input of momentum at most 12 cannot occur at the response weight
of any marked input of momentum at least 13. -/
theorem low_momentum_below (D J d j : ℕ) (w w0 : ℤ) (late : D≤d)
    (hJ : 13≤J) (hj : j≤12) (mark : 4*w0=4-(D:ℤ)+5*J)
    (termWeight : 4*w=4-(d:ℤ)+5*j) : w<w0 := by omega

/-- The finite (nonlinear) change in the actual normal product supplies the
two faces once the selected low rows have been solved. -/
theorem normal_faces {p q u v : List (Atom K)} {w : ℤ} {A B a b c e : K}
    (hp : bounded p 16) (hq : bounded q 12)
    (hu : bounded u w) (hv : bounded v (w-4)) (hw : w<0)
    (fp : face p 16=C A*g^4) (fq : face q 12=C B*g^3)
    (hA : A≠0) (hB : B≠0) (shape : face u w=profile a b c e)
    (du : (face u w).natDegree≤16) (dv : (face v (w-4)).natDegree≤12)
    (low : ∀ n : ℕ,n≤16 → (change p q u v (w+9)).coeff (n+8)=0) :
    e=a-b+c ∧ face v (w-4)=C (3*B/(4*A))*quotientFace a b c := by
  have rel := face_equation hw du dv (fun n hn => by
    simpa only [change_top hp hq hu hv hw fp fq] using low n hn)
  rw [shape] at rel
  exact solve_faces _ hA hB rel

end
end QuarticFaceEndpoint
#print axioms QuarticFaceEndpoint.normal_faces
