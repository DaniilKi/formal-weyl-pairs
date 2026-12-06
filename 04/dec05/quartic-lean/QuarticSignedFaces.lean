import QuarticMarkedFace

namespace QuarticSignedFaces
open Polynomial QuarticFace QuarticFaceNormal QuarticFaceEndpoint QuarticMarkedFace
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

/-- All three raw signs in a single identity, including zero amplitude. -/
theorem single_signs (c : K) :
    profile c 0 0 (c-0+0)=C c*(X^13+X^16) ∧
    profile 0 c 0 (0-c+0)=C c*(X^14-X^16) ∧
    profile 0 0 c (0-0+c)=C c*(X^15+X^16) := by
  refine ⟨?_,?_,?_⟩ <;> simp [profile] <;> ring

/-- The compensated highest faces of the two operators for every amplitude. -/
theorem aligned {p q u v : List (Atom K)} {D : ℕ} {w0 : ℤ} {A B c : K}
    (hp : bounded p 16) (hq : bounded q 12)
    (fp : face p 16=C A*g^4) (fq : face q 12=C B*g^3) (ha : A≠0) (hb : B≠0)
    (large : 85≤D) (mark : 4*w0=4-(D:ℤ)+5*13)
    (su : ∀ a∈u,(D:ℤ)≤deficit 4 a ∧ a.j≤16)
    (sv : ∀ b∈v,(D:ℤ)≤deficit 3 b ∧ b.j≤12)
    (free : ∀ a∈u,13≤a.j → a.j≤15 → wt a≤w0)
    (ru : reduced u) (rv : reduced v)
    (rows : ∀ w : ℤ,∀ m : ℕ,m≤24 → 5*(m:ℤ)-4*w≤84-4*w0 → (change p q u v w).coeff m=0)
    (one : (face u w0).coeff 13=c) (two : (face u w0).coeff 14=3*c)
    (three : (face u w0).coeff 15=3*c) :
    bounded u w0 ∧ bounded v (w0-4) ∧
    face u w0=C c*X^13*(1+X)^3 ∧ face v (w0-4)=C (3*B/(4*A)*c)*X^10*(1+X)^2 := by
  obtain ⟨cu,cv,top,comp⟩ := marked (J:=13) hp hq fp fq ha hb large (by decide) (by decide)
    mark su sv free ru rv rows
  have shape := shape16 u w0 (fun a ha' hw => by
    have := su a ha'; have := grade 4 a; omega)
  rw [top,one,two,three] at shape
  rw [one,two,three] at comp
  refine ⟨cu,cv,?_,?_⟩
  · rw [shape]; simp [profile,map_mul,map_add,map_sub,C_ofNat]; ring
  · rw [comp]; simp [quotientFace,map_mul,map_add,map_sub,C_ofNat]; ring

end
end QuarticSignedFaces
#print axioms QuarticSignedFaces.aligned

