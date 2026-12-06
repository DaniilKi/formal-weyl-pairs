import QuarticTraceQuotient

namespace QuarticTraceContinuation
open Polynomial QuarticTraceQuotient
variable {K : Type*} [Field K] [CharZero K]
noncomputable section

def riseP (p : K[X]) : ℕ → K[X]
  | 0 => 1
  | n+1 => riseP p n*(p+C (n:K))

theorem eval_rise {p : K[X]} {t : K} {x : ℚ} (h : p.eval t=(x:K)) (n : ℕ) :
    (riseP p n).eval t=(rising x n:K) := by
  induction n with
  | zero => simp [riseP,rising]
  | succ n ih => simp [riseP,rising,ih,h]

def numP : K[X] := -riseP (X+2) 27
def denP : K[X] := 4*riseP (2+C ((3/4:ℚ):K)*X) 26

theorem eval_num (k : ℕ) : (numP : K[X]).eval (k:K) = ((-rising ((k:ℚ)+2) 27:ℚ):K) := by
  unfold numP
  rw [eval_neg,eval_rise (p:=(X+2:K[X])) (t:=(k:K)) (x:=(k:ℚ)+2) (by simp)]
  simp only [Rat.cast_neg]

theorem eval_den (k : ℕ) : (denP : K[X]).eval (k:K) = ((4*rising (exponent k+1) 26:ℚ):K) := by
  unfold denP
  rw [eval_mul,eval_rise (p:=(2+C ((3/4:ℚ):K)*X:K[X])) (t:=(k:K)) (x:=exponent k+1)
    (by simp [exponent]; ring)]
  simp

theorem ratio (k : ℕ) : ((denP : K[X]).eval (k:K)) ≠ 0 ∧
    (numP : K[X]).eval (k:K) / ((denP : K[X]).eval (k:K)) = (clean k:K) := by
  rw [eval_num,eval_den]
  have h := rising_pos (show 0<exponent k+1 by unfold exponent; positivity) 26
  constructor
  · exact_mod_cast (show (4:ℚ)*rising (exponent k+1) 26≠0 by positivity)
  · unfold clean; push_cast; rfl

/-- Only the nonresonant class k=17 mod 4 is needed. The conclusion holds at
every input where the given rational response has a nonzero denominator. -/
theorem from_trace (p q : K[X])
    (trace : ∀ n : ℕ,let k:=17+4*n
      p.eval (k:K)*(detector k:K)=q.eval (k:K)*(((k:ℚ)/16*numerator k:ℚ):K)) :
    p*denP=q*numP := by
  let f : ℕ → K := fun n => ((17+4*n:ℕ):K)
  have inj : Function.Injective f := by
    intro a b hab
    change ((17+4*a:ℕ):K)=((17+4*b:ℕ):K) at hab
    have h : 17+4*a=17+4*b := by exact_mod_cast hab
    omega
  apply Polynomial.eq_of_infinite_eval_eq _ _ ((Set.infinite_range_of_injective inj).mono ?_)
  rintro x ⟨n,rfl⟩
  let k := 17+4*n
  have nr : k%4≠0 := by dsimp [k]; omega
  have det : (detector k:K) ≠ 0 := by exact_mod_cast detector_ne nr
  have tr := trace n
  change p.eval (k:K)*(detector k:K)=q.eval (k:K)*(((k:ℚ)/16*numerator k:ℚ):K) at tr
  have rr : (k:ℚ)/16*numerator k=clean k*detector k :=
    (div_eq_iff (detector_ne nr)).mp (trace_ratio nr)
  rw [rr,Rat.cast_mul,←mul_assoc] at tr
  have eq := mul_right_cancel₀ det tr
  change (p*denP).eval (k:K)=(q*numP).eval (k:K)
  have R := ratio (K:=K) k
  have nm := (div_eq_iff R.1).mp R.2
  rw [eval_mul,eval_mul,eq,nm]; ring

theorem at_index (p q : K[X]) (ident : p*denP=q*numP) (k : ℕ) (hq : q.eval (k:K)≠0) :
    p.eval (k:K)/q.eval (k:K)=(clean k:K) ∧ p.eval (k:K)≠0 := by
  have R := ratio (K:=K) k
  have eq := congrArg (Polynomial.eval (k:K)) ident
  simp only [eval_mul] at eq
  have h : p.eval (k:K)/q.eval (k:K)=(numP : K[X]).eval (k:K)/(denP : K[X]).eval (k:K) :=
    (div_eq_div_iff hq R.1).mpr (eq.trans (mul_comm _ _))
  have hn : (clean k:K) ≠ 0 := by exact_mod_cast (ne_of_lt (clean_negative k))
  rw [R.2] at h
  exact ⟨h,fun hz => hn (by rw [←h,hz,zero_div])⟩

end
end QuarticTraceContinuation
#print axioms QuarticTraceContinuation.from_trace
#print axioms QuarticTraceContinuation.at_index
