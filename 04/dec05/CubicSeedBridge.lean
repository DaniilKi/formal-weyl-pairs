import CubicRepair
import CubicFormalSeed

namespace CubicSeedBridge
open CubicRepair

inductive Shape where
  | consecutive | gapped
  deriving DecidableEq

def scalar : Shape → ℚ
  | .consecutive => -351/56
  | .gapped => -6831/56

def target (s : Shape) (d : ℕ) : ℚ → ℚ := fun _ => if d=2 then scalar s else 0

def seed : Shape → Jet
  | .consecutive, 0 => (CubicFormalSeed.Consecutive.p0, CubicFormalSeed.Consecutive.q0)
  | .consecutive, 1 => (CubicFormalSeed.Consecutive.p5, CubicFormalSeed.Consecutive.q5)
  | .consecutive, 2 => (CubicFormalSeed.Consecutive.p10, CubicFormalSeed.Consecutive.q10)
  | .consecutive, 3 => (CubicFormalSeed.Consecutive.p15, CubicFormalSeed.Consecutive.q15)
  | .consecutive, 4 => (CubicFormalSeed.Consecutive.p20, CubicFormalSeed.Consecutive.q20)
  | .gapped, 0 => (CubicFormalSeed.Gapped.p0, CubicFormalSeed.Gapped.q0)
  | .gapped, 1 => (CubicFormalSeed.Gapped.p5, CubicFormalSeed.Gapped.q5)
  | .gapped, 2 => (CubicFormalSeed.Gapped.p10, CubicFormalSeed.Gapped.q10)
  | .gapped, 3 => (CubicFormalSeed.Gapped.p15, CubicFormalSeed.Gapped.q15)
  | .gapped, 4 => (CubicFormalSeed.Gapped.p20, CubicFormalSeed.Gapped.q20)
  | _, _ => 0

theorem product_eq (i j : ℕ) (p q : ℚ → ℚ) (x : ℚ) :
    productRow i j p q x = CubicFormalSeed.bracketRow (5*i-4) (5*j-6) p q x := by
  simp only [productRow, CubicFormalSeed.bracketRow, add_sub_assoc]

theorem seed_passes (s : Shape) (d : ℕ) (hd : d ≤ 4) : row (seed s) d = target s d := by
  funext x
  cases s <;> interval_cases d
  · have h := CubicFormalSeed.Consecutive.distance0 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Consecutive.distance5 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Consecutive.distance10 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Consecutive.distance15 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Consecutive.distance20 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Gapped.distance0 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Gapped.distance5 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Gapped.distance10 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Gapped.distance15 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h
  · have h := CubicFormalSeed.Gapped.distance20 x
    norm_num at h
    norm_num [row, product_eq, seed, target, scalar, Finset.sum_range_succ]
    linear_combination h

theorem scalar_ne_zero (s : Shape) : scalar s ≠ 0 := by cases s <;> norm_num [scalar]

end CubicSeedBridge
#print axioms CubicSeedBridge.seed_passes
