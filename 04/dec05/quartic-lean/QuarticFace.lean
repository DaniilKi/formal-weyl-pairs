import Mathlib.Tactic
import Mathlib.Algebra.Polynomial.Derivative

namespace QuarticFace
open Polynomial
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

def g : K[X] := X^3*(1+X)
def poisson (s t : K) (p q : K[X]) := C s*p*q.derivative-C t*p.derivative*q
def defect (A B : K) (u v : K[X]) := 4*C A*g*v-3*C B*u
def response (w A B : K) (u v : K[X]) :=
  poisson 16 (w-4) (C A*g^4) v + poisson w 12 u (C B*g^3)
def euler (p : K[X]) := X*p.derivative
def red (w : K) (T : K[X]) :=
  (1+X)^2 * (4*(1+X)*euler T - C w*(3+4*X)*T)

theorem factor_response (w A B : K) (u v : K[X]) :
    response w A B u v = X^8 * red w (defect A B u v) := by
  unfold response poisson red defect euler g
  simp only [derivative_mul,derivative_add,derivative_sub,derivative_pow,derivative_C,
    derivative_X,derivative_one,derivative_ofNat,map_sub,map_ofNat]
  norm_num [Polynomial.C_ofNat] <;> ring

theorem euler_Xpow (n : ℕ) (p : K[X]) :
    euler (X^n*p)=X^n*(C (n:K)*p+euler p) := by
  cases n with
  | zero => simp [euler]
  | succ n =>
    simp only [euler,derivative_mul,derivative_X_pow_succ,Nat.cast_succ,map_add,map_one]
    ring

theorem red_low (w : K) (T : K[X]) (n : ℕ) (h : ∀ i<n,T.coeff i=0) :
    (red w T).coeff n=(4*(n:K)-3*w)*T.coeff n := by
  obtain ⟨p,rfl⟩ := X_pow_dvd_iff.mpr h
  have shift (q : K[X]) : (X^n*q).coeff n=q.coeff 0 := by
    simpa using coeff_X_pow_mul q n 0
  have fac : red w (X^n*p) = X^n*((1+X)^2*
      (4*(1+X)*(C (n:K)*p+euler p)-C w*(3+4*X)*p)) := by
    rw [red,euler_Xpow]; ring
  rw [fac,shift,shift]
  simp [euler,coeff_zero_eq_eval_zero] <;> ring

/-- Low momenta alone force the entire defect to vanish. The weight need only
avoid 4n/3 for n in the indicated degree range. -/
theorem defect_zero (w A B : K) (u v : K[X])
    (bound : (defect A B u v).natDegree ≤ 16)
    (nr : ∀ n : ℕ,n≤16 → 4*(n:K)-3*w ≠ 0)
    (low : ∀ n : ℕ,n≤16 → (response w A B u v).coeff (n+8)=0) :
    defect A B u v=0 := by
  have hz (n : ℕ) : n≤16 → (defect A B u v).coeff n=0 := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro hn
      have e := low n hn
      rw [factor_response,coeff_X_pow_mul,red_low _ _ _ (fun i hi => ih i hi (by omega))] at e
      exact (mul_eq_zero.mp e).resolve_left (nr n hn)
  ext n
  rw [coeff_zero]
  by_cases h : n≤16
  · exact hz n h
  · exact coeff_eq_zero_of_natDegree_lt (by omega)

theorem degree_bound {A B : K} {u v : K[X]} (hu : u.natDegree ≤ 16) (hv : v.natDegree ≤ 12) :
    (defect A B u v).natDegree ≤ 16 := by
  unfold defect g
  compute_degree <;> omega

theorem nonresonant (w : ℤ) (hw : w<0) (n : ℕ) :
    (4*(n:K)-3*(w:K)) ≠ 0 := by
  exact_mod_cast (show 4*(n:ℤ)-3*w ≠ 0 by omega)

/-- Both root multiplicities and the partner face follow from the selected low rows. -/
theorem face_equation {A B : K} {u v : K[X]} {w : ℤ} (hw : w<0)
    (hu : u.natDegree ≤ 16) (hv : v.natDegree ≤ 12)
    (low : ∀ n : ℕ,n≤16 → (response (w:K) A B u v).coeff (n+8)=0) :
    4*C A*g*v = 3*C B*u :=
  sub_eq_zero.mp (defect_zero _ _ _ _ _ (degree_bound hu hv) (fun n _ => nonresonant w hw n) low)

theorem minus_one {A B : K} {u v : K[X]} (hB : B ≠ 0)
    (h : 4*C A*g*v=3*C B*u) : u.eval (-1)=0 := by
  have e := congrArg (Polynomial.eval (-1)) h
  simp [g] at e
  rcases e with e|e <;> simp_all

end
end QuarticFace
#print axioms QuarticFace.face_equation
#print axioms QuarticFace.minus_one
