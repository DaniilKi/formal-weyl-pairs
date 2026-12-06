import QuarticFace
namespace QuarticOmitted
open Polynomial QuarticFace
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

theorem euler_coeff (T : K[X]) (n : ℕ) : (euler T).coeff n=(n:K)*T.coeff n := by
  cases n with
  | zero => simp [euler]
  | succ n => simp [euler,coeff_X_mul,coeff_derivative,mul_comm]

theorem expand_red (w : K) (T : K[X]) :
    red w T = (4*euler T-3*C w*T) + X*(12*euler T-10*C w*T) +
      X^2*(12*euler T-11*C w*T) + X^3*(4*euler T-4*C w*T) := by
  unfold red; ring

theorem top27 (w : K) (T : K[X]) (h : T.natDegree≤16) :
    (X^8*red w T).coeff 27=(64-4*w)*T.coeff 16 := by
  have vanish (n : ℕ) (hn : 16<n) : T.coeff n=0 := coeff_eq_zero_of_natDegree_lt (by omega)
  let L (a b : K) := C a*euler T-C (b*w)*T
  have lc (a b : K) (n : ℕ) : (L a b).coeff n=(a*n-b*w)*T.coeff n := by
    simp only [L,coeff_sub,coeff_C_mul,euler_coeff]; ring
  have parts : red w T=L 4 3+X*L 12 10+X^2*L 12 11+X^3*L 4 4 := by
    simp [expand_red,L,map_mul,C_ofNat]
  rw [parts]
  rw [show 27=19+8 by decide,coeff_X_pow_mul]
  simp only [coeff_add]
  have x1 (P : K[X]) : (X*P).coeff 19=P.coeff 18 := coeff_X_mul _ _
  have x2 (P : K[X]) : (X^2*P).coeff 19=P.coeff 17 := coeff_X_pow_mul P 2 17
  have x3 (P : K[X]) : (X^3*P).coeff 19=P.coeff 16 := coeff_X_pow_mul P 3 16
  rw [x1,x2,x3,lc,lc,lc,lc,vanish 17 (by decide),vanish 18 (by decide),vanish 19 (by decide)]
  norm_num <;> ring

theorem double_root (w : K) (T : K[X]) :
    (X^8*red w T).eval (-1)=0 ∧ (X^8*red w T).derivative.eval (-1)=0 := by
  constructor <;> simp [red,derivative_mul,derivative_pow]

/-- The residual at the three omitted momenta is determined by its top slot
and two evaluations at the simple root of g. -/
theorem omitted_values (a b c : K) (R : K[X])
    (val : R.eval (-1)=(C a*X^25+C b*X^26+C c*X^27).eval (-1))
    (der : R.derivative.eval (-1)=(C a*X^25+C b*X^26+C c*X^27).derivative.eval (-1)) :
    a=c-26*R.eval (-1)-R.derivative.eval (-1) ∧
    b=2*c-25*R.eval (-1)-R.derivative.eval (-1) := by
  norm_num [derivative_add,derivative_mul,derivative_X_pow] at val der
  constructor <;> rw [val,der] <;> ring

/-- A solved residual with only the three omitted momenta is determined
by its forcing and the top defect coefficient. -/
theorem recover (w : K) (T R : K[X]) (a b c : K) (hT : T.natDegree≤16)
    (residual : R+X^8*red w T=C a*X^25+C b*X^26+C c*X^27) :
    a=c-26*R.eval (-1)-R.derivative.eval (-1) ∧
    b=2*c-25*R.eval (-1)-R.derivative.eval (-1) ∧
    c=R.coeff 27+(64-4*w)*T.coeff 16 := by
  have rt := double_root w T
  have val := congrArg (Polynomial.eval (-1)) residual
  have der := congrArg (fun P : K[X] => P.derivative.eval (-1)) residual
  simp only [eval_add,rt.1,add_zero] at val
  simp only [derivative_add,eval_add,rt.2,add_zero] at der
  have ab := omitted_values a b c R (by simpa only [eval_add] using val)
    (by simpa only [derivative_add,eval_add] using der)
  have top := congrArg (fun P : K[X] => P.coeff 27) residual
  simp only [coeff_add,top27 w T hT,C_mul_X_pow_eq_monomial,coeff_monomial] at top
  exact ⟨ab.1,ab.2,by norm_num at top; exact top.symm⟩

end
end QuarticOmitted

namespace QuarticOmitted
open Polynomial QuarticFace
variable {K : Type*} [Field K] [CharZero K]

/-- The first nonlinear forcing on the compensated face is itself in the
image of the low response. Doubling avoids division in the identity. -/
theorem twice_quadratic (w b : K) :
    (X:K[X])^8*red (2*w-16) (C b*X^14*(1+X)^2)=
    2*poisson w (w-4) (X^13*(1+X)^3) (C b*X^10*(1+X)^2) := by
  unfold poisson red euler
  simp only [derivative_mul,derivative_add,derivative_pow,derivative_C,derivative_X,
    derivative_one,map_sub,map_mul,map_ofNat]
  norm_num [Polynomial.C_ofNat] <;> ring

theorem red_kernel {w : ℤ} (hw : w<0) (T : K[X]) (ht : T.natDegree≤16)
    (low : ∀ n : ℕ,n≤16 → (X^8*red (w:K) T).coeff (n+8)=0) : T=0 := by
  have hz (n : ℕ) : n≤16 → T.coeff n=0 := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro hn
      have e := low n hn
      rw [coeff_X_pow_mul,red_low _ _ _ (fun i hi => ih i hi (by omega))] at e
      exact (mul_eq_zero.mp e).resolve_left (nonresonant w hw n)
  ext n
  rw [coeff_zero]
  by_cases h : n≤16
  · exact hz n h
  · exact coeff_eq_zero_of_natDegree_lt (by omega)

/-- The seventeen solved low rows determine the complete quadratic defect,
so every omitted coefficient vanishes on this boundary weight. -/
theorem quadratic_defect (w : ℤ) (hw : w<0) (b : K) (T : K[X]) (ht : T.natDegree≤16)
    (low : ∀ n : ℕ,n≤16 →
      (X^8*red ((2*w-16:ℤ):K) T +
        poisson (w:K) ((w:K)-4) (X^13*(1+X)^3) (C b*X^10*(1+X)^2)).coeff (n+8)=0) :
    T+T= -(C b*X^14*(1+X)^2) := by
  let W : ℤ := 2*w-16
  let V : K[X] := C b*X^14*(1+X)^2
  let F := poisson (w:K) ((w:K)-4) (X^13*(1+X)^3) (C b*X^10*(1+X)^2)
  have split (M N : K[X]) : red (W:K) (M+N)=red (W:K) M+red (W:K) N := by
    simp [red,euler]; ring
  have twice : X^8*red (W:K) V=2*F := by
    simpa [W,V,F] using twice_quadratic (w:K) b
  have full : X^8*red (W:K) (T+T+V)=
      (X^8*red (W:K) T+F)+(X^8*red (W:K) T+F) := by
    rw [split,split,mul_add,mul_add,twice]; ring
  have bd : (T+T+V).natDegree≤16 := by unfold V; compute_degree <;> omega
  have zero := red_kernel (K:=K) (w:=W) (by dsimp [W]; omega) _ bd (fun n hn => by
    rw [full,coeff_add]
    have e : (X^8*red (W:K) T+F).coeff (n+8)=0 := low n hn
    rw [e,add_zero])
  exact eq_neg_of_add_eq_zero_left zero

end QuarticOmitted
#print axioms QuarticOmitted.top27
#print axioms QuarticOmitted.omitted_values
#print axioms QuarticOmitted.recover
#print axioms QuarticOmitted.twice_quadratic
#print axioms QuarticOmitted.quadratic_defect
