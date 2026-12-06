import QuarticWindow

namespace QuarticPhysicalTrace
open Finset

/-- Equality of the two monomial Adler trace contributions after multiplication
by l!. The derivative and Laurent exponents may all be negative. -/
theorem trace_monomial (a b j k : ℤ) (l : ℕ) (momentum : j+k+1=l)
    (power : a+b+1=l) :
    QuarticWindow.fall j l * QuarticWindow.fall b l =
      QuarticWindow.fall k l * QuarticWindow.fall a l := by
  simp only [QuarticWindow.fall,←prod_mul_distrib]
  rw [←prod_range_reflect (fun e : ℕ => (k-e)*(a-e)) l]
  apply prod_congr rfl
  intro e he
  have h := mem_range.mp he
  have cast : ((l-1-e:ℕ):ℤ)=(l:ℤ)-1-e := by omega
  change (j-e)*(b-e)=(k-((l-1-e:ℕ):ℤ))*(a-((l-1-e:ℕ):ℤ))
  rw [cast]
  have x : k-((l:ℤ)-1-e)=-(j-e) := by omega
  have y : a-((l:ℤ)-1-e)=-(b-e) := by omega
  rw [x,y,neg_mul_neg]

section Contractions
variable {K : Type*} [Field K] [CharZero K]

structure Mono (K : Type*) where
  power : ℤ
  momentum : ℤ
  coeff : K

/-- The unique possible contribution to t⁻¹ ∂⁻¹ for a pair in left
normal order. The factorial normalizes the integer binomial coefficient. -/
def traceTerm (x y : Mono K) : K :=
  let n := x.momentum+y.momentum+1
  if 0≤n ∧ x.power+y.power+1=n then
    ((QuarticWindow.fall x.momentum n.toNat * QuarticWindow.fall y.power n.toNat : ℤ):K) /
      (n.toNat.factorial:K) * (x.coeff*y.coeff)
  else 0

theorem traceTerm_comm (x y : Mono K) : traceTerm x y=traceTerm y x := by
  dsimp only [traceTerm]
  rw [add_comm y.momentum x.momentum,add_comm y.power x.power]
  split_ifs with h
  · have n : (((x.momentum+y.momentum+1).toNat):ℤ)=x.momentum+y.momentum+1 :=
      Int.toNat_of_nonneg h.1
    rw [trace_monomial x.power y.power x.momentum y.momentum _ n.symm (h.2.trans n.symm),
      mul_comm x.coeff y.coeff]
  · rfl

/-- Any finite pair of relevant Laurent-symbol windows has a cyclic trace.
The two supports and their momentum bounds can differ. -/
theorem trace_windows {I J : Type*} (s : Finset I) (t : Finset J)
    (p : I → Mono K) (q : J → Mono K) :
    (∑ i ∈ s, ∑ j ∈ t, traceTerm (p i) (q j)) =
      ∑ j ∈ t, ∑ i ∈ s, traceTerm (q j) (p i) := by
  rw [sum_comm]
  apply sum_congr rfl
  intro j hj
  apply sum_congr rfl
  intro i hi
  exact traceTerm_comm _ _
end Contractions

section Ring
variable {R G : Type*} [Ring R] [AddCommGroup G]

def br (x y : R) := x*y-y*x

theorem br_mul (x y z : R) : br x (y*z)=br x y*z+y*br x z := by
  unfold br; noncomm_ring

/-- Twice the finite difference is the tangent at the doubled midpoint. -/
theorem midpoint_difference (P Q p q : R) :
    (2:R)*(br (P+p) (Q+q)-br P Q)=br p (Q+Q+q)+br (P+P+p) q := by
  unfold br; noncomm_ring

/-- Four times the midpoint background commutator, before dividing by four. -/
theorem midpoint_background (P Q p q : R) :
    br (P+P+p) (Q+Q+q)=(2:R)*(br P Q+br (P+p) (Q+q))-br p q := by
  unfold br; noncomm_ring

/-- The tangent trace depends only on the first variation p. -/
theorem fixed_root_trace (τ : R →+ G) (cyclic : ∀ x y,τ (x*y)=τ (y*x))
    (P Q p q H : R) (comm : Commute P H) :
    τ ((br p Q+br P q)*H)=τ (p*br Q H) := by
  have rot (x y z : R) : τ ((x*y)*z)=τ (y*(z*x)) := by
    rw [mul_assoc,cyclic x (y*z),mul_assoc]
  have cancel : τ ((P*q)*H)=τ ((q*P)*H) := by rw [rot,←comm.eq,mul_assoc]
  simp only [br,add_mul,sub_mul,mul_sub,map_add,map_sub,cancel,sub_self,add_zero]
  rw [rot Q p H,mul_assoc]
end Ring

/-- F a d x means that a has upper weight at most d and symbol x there.
The Laurent coefficient field supplies the commutative symbols. -/
structure SymbolRules (R K : Type*) [Ring R] [Field K] where
  F : R → ℤ → K → Prop
  one : F 1 0 1
  mul : ∀ {a b d e x y}, F a d x → F b e y → F (a*b) (d+e) (x*y)
  add : ∀ {a b d x y}, F a d x → F b d y → F (a+b) d (x+y)
  unique : ∀ {a d e x y}, F a d x → F a e y → x≠0 → y≠0 → d=e ∧ x=y
  leading : ∀ a : R, a≠0 → ∃ d x, x≠0 ∧ F a d x
  zero : ∀ {d x}, F 0 d x → x=0

variable {R K : Type*} [Ring R] [Field K] [CharZero K]
variable (S : SymbolRules R K)

theorem root_pow {L : R} {w : K} (hL : S.F L 1 w) (n : ℕ) : S.F (L^n) n (w^n) := by
  induction n with
  | zero => simpa using S.one
  | succ n ih => simpa only [pow_succ,Nat.cast_succ] using S.mul ih hL

theorem comm_power {Q L : R} {w c : K} {d : ℤ}
    (hL : S.F L 1 w) (hc : S.F (br Q L) d c) (n : ℕ) :
    S.F (br Q (L^(n+1))) (d+n) (((n:K)+1)*c*w^n) := by
  induction n with
  | zero => simpa using hc
  | succ n ih =>
    rw [pow_succ (n:=n+1),br_mul]
    have a := S.mul ih hL
    have b := S.mul (root_pow S hL (n+1)) hc
    rw [show ((n+1:ℕ):ℤ)+d=(d+n)+1 by omega] at b
    have ab := S.add a b
    convert ab using 1 <;> push_cast <;> first | ring | omega

/-- The unit commutator modulo lower weight uniquely determines the leading
symbol of the commutator with a single fixed sixteenth root. -/
theorem comm_root {Q L : R} {w C : K} (hw : w≠0) (hC : C≠0)
    (hL : S.F L 1 w) (unitFace : S.F (br Q (L^16)) 0 (-1/C)) :
    S.F (br Q L) (-15) (-1/(16*C*w^15)) := by
  have hU : (-1/C : K)≠0 := div_ne_zero (by norm_num) hC
  have nonzero : br Q L≠0 := by
    intro hz
    have cm : Commute Q L := sub_eq_zero.mp hz
    have eq : br Q (L^16)=0 := sub_eq_zero.mpr (cm.pow_right 16).eq
    rw [eq] at unitFace
    exact hU (S.zero unitFace)
  obtain ⟨d,c,hc,lead⟩ := S.leading _ nonzero
  have h := comm_power S hL lead 15
  norm_num at h
  have nc : (16*c*w^15:K)≠0 := mul_ne_zero (mul_ne_zero (by norm_num) hc) (pow_ne_zero _ hw)
  obtain ⟨ed,ec⟩ := S.unique h unitFace nc hU
  have dd : d=-15 := by omega
  have cc : c = -1/(16*C*w^15) := by
    field_simp at ec ⊢
    linear_combination ec
  rwa [←dd,←cc]

end QuarticPhysicalTrace
#print axioms QuarticPhysicalTrace.trace_monomial
#print axioms QuarticPhysicalTrace.trace_windows
#print axioms QuarticPhysicalTrace.fixed_root_trace
#print axioms QuarticPhysicalTrace.midpoint_difference
#print axioms QuarticPhysicalTrace.comm_root

