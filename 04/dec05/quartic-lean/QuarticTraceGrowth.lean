import QuarticTraceQuotient
import Mathlib.RingTheory.PowerSeries.Binomial

namespace QuarticTraceGrowth
open QuarticTraceQuotient

/-- Comparison term by term in two positive rising products. -/
theorem compare_rise {x y b : ℚ} (hy : 0<y) (lo : y≤x) (hb : 1≤b) (hi : x≤b*y) (n : ℕ) :
    rising y n≤rising x n ∧ rising x n≤b^n*rising y n := by
  induction n with
  | zero => simp [rising]
  | succ n ih =>
    have yp := rising_pos hy n
    have hx := lt_of_lt_of_le hy lo
    have xp := rising_pos hx n
    have bp : 0<b := by linarith
    have q : y+(n:ℚ)≤x+n := by linarith
    have r : x+(n:ℚ)≤b*(y+n) := by nlinarith [mul_nonneg (sub_nonneg.mpr hb) (Nat.cast_nonneg (α:=ℚ) n)]
    simp only [rising,pow_succ]
    constructor
    · exact mul_le_mul ih.1 q (by positivity) xp.le
    · calc
        _ ≤ (b^n*rising y n)*(b*(y+n)) := mul_le_mul ih.2 r (by positivity) (by positivity)
        _ = _ := by ring

/-- The scaled slope has linear size, uniformly at resonances too. -/
theorem linear_bounds (k : ℕ) :
    ((k:ℚ)+28)/4 ≤ -clean k ∧ -clean k ≤ (((k:ℚ)+28)/4)*(4/3)^26 := by
  let y := exponent k+1
  have hy : 0<y := by dsimp [y,exponent]; positivity
  have lo : y≤(k:ℚ)+2 := by dsimp [y,exponent]; linarith [Nat.cast_nonneg (α:=ℚ) k]
  have hi : (k:ℚ)+2≤(4/3)*y := by dsimp [y,exponent]; linarith
  have b := compare_rise hy lo (by norm_num : (1:ℚ)≤4/3) hi 26
  have pos : 0<4*rising y 26 := mul_pos (by norm_num) (rising_pos hy _)
  have last : rising ((k:ℚ)+2) 27 = rising ((k:ℚ)+2) 26*((k:ℚ)+28) := by
    change _*((k:ℚ)+2+26)=_; ring
  change _ ≤ -(-rising ((k:ℚ)+2) 27/(4*rising y 26)) ∧ -(-rising ((k:ℚ)+2) 27/(4*rising y 26)) ≤ _
  rw [neg_div,neg_neg,last]
  constructor
  · apply (le_div_iff₀ pos).2
    have e := mul_le_mul_of_nonneg_right b.1 (show 0≤(k:ℚ)+28 by positivity)
    linarith only [e]
  · apply (div_le_iff₀ pos).2
    have e := mul_le_mul_of_nonneg_right b.2 (show 0≤(k:ℚ)+28 by positivity)
    linarith only [e]

theorem inverse_bound (k : ℕ) : 0 < 1/(-clean k) ∧ 1/(-clean k) ≤ 4/((k:ℚ)+28) := by
  have h := (linear_bounds k).1
  have cp := neg_pos.mpr (clean_negative k)
  constructor
  · positivity
  · apply (div_le_div_iff₀ cp (by positivity : 0<(k:ℚ)+28)).2
    linarith

end QuarticTraceGrowth
#print axioms QuarticTraceGrowth.linear_bounds
#print axioms QuarticTraceGrowth.inverse_bound

namespace QuarticTraceSymbols
open QuarticTraceQuotient PowerSeries
noncomputable section

theorem choose_recur (x : ℚ) (n : ℕ) :
    ((n:ℚ)+1)*chooseQ x (n+1)=x*chooseQ (x-1) n := by
  unfold chooseQ
  rw [show x-((n+1:ℕ):ℚ)+1=x-n by push_cast; ring,
    show x-1-(n:ℚ)+1=x-n by ring,rising,rising]
  have pos := rising_pos (by norm_num : (0:ℚ)<1) n
  have nz : (1:ℚ)+n≠0 := by positivity
  field_simp [ne_of_gt pos,nz]
  ring

theorem choose_bridge (x : ℚ) (n : ℕ) : Ring.choose x n=chooseQ x n := by
  induction n generalizing x with
  | zero => simp [chooseQ,rising]
  | succ n ih =>
    have h := Ring.choose_smul_choose x (n:=n+1) (k:=1) (by omega)
    have step : ((n:ℚ)+1)*Ring.choose x (n+1)=x*Ring.choose (x-1) n := by
      simpa [nsmul_eq_mul] using h
    apply mul_left_cancel₀ (show (n:ℚ)+1≠0 by positivity)
    rw [step,choose_recur,ih]

/-- Put X=Z⁻¹ and remove the leading integer power of Z. -/
def unitSeries (r : ℚ) : PowerSeries ℚ := rescale (-1:ℚ) (binomialSeries ℚ r)

theorem unit_coeff (r : ℚ) (n : ℕ) : coeff n (unitSeries r)=(-1:ℚ)^n*chooseQ r n := by
  simp [unitSeries,choose_bridge]

theorem unit_add (r s : ℚ) : unitSeries (r+s)=unitSeries r*unitSeries s := by
  simp [unitSeries]

theorem unit_nat (n : ℕ) : unitSeries (n:ℚ)=(1-X)^n := by
  simp [unitSeries,rescale_X,sub_eq_add_neg]

theorem unit_pow (x : ℚ) (n : ℕ) : unitSeries x^n=unitSeries ((n:ℚ)*x) := by
  induction n with
  | zero => simp [unitSeries]
  | succ n ih => rw [pow_succ,ih,Nat.cast_succ,add_mul,one_mul,unit_add]

/-- Coefficient extraction from the two actual formal power-series products.
The trace sees degree k+1 in the first and k+28 in the second. -/
theorem both_coefficients (n : ℕ) :
    let k:=16+n
    coeff (k+1) ((1-X)^13*unitSeries (3/4)^n)=(-1:ℚ)^(k+1)*numerator k ∧
    coeff (k+28) ((1-X)^27*unitSeries (3/4)^k)=(-1:ℚ)^(k+28)*detector k := by
  dsimp only
  constructor
  · rw [←unit_nat 13,unit_pow,←unit_add,unit_coeff]
    unfold numerator
    congr 2
    unfold exponent
    push_cast
    ring
  · rw [←unit_nat 27,unit_pow,←unit_add,unit_coeff]
    unfold detector
    congr 2
    unfold exponent
    push_cast
    ring

end
end QuarticTraceSymbols
#print axioms QuarticTraceSymbols.both_coefficients

