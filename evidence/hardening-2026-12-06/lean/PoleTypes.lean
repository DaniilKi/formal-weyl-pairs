import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# Supplement Theorem 9: finite enumeration of local pole types

PAPER STATEMENT (Supplement, Theorem 9, first sentence of its proof sketch and the displayed list):
the possible local types at a pole are the nine adjoint-symmetric closed semimodules of the numerical
semigroup `⟨4,6,9⟩` (gaps `1,2,3,5,7,11`), with `A_6 = (e)_6 + α₂ (e)_2 (e-4)_2 + β₄ e(e-5) + γ₆`
and `(α₂,β₄,γ₆)` one of nine triples, and `ν = -α₂/6 ∈ {1,3,4,5,6,7,10,14}` for the nonordinary types.

WHAT IS MODELLED.  A semimodule `S ⊆ ℕ` with `0 ∈ S`, cofinite, `S + {4,6,9} ⊆ S` is `ℕ ∖ H` for a
hole set `H ⊆ {1,2,3,5,7,11}` (the gaps), coded as a bit mask `H < 4096` (bit `k` set = `k ∈ H`).  For each
`m ∈ {4,6,9}` the "roots" are `{k - |H| : k ∈ S, k - m ∉ S}` (negative arguments count as not in `S`).  The type is
*adjoint symmetric* if for every `m` there are exactly `m` roots and `x ↦ m-1-x` maps the root list into itself (the roots are pairwise distinct and the map is injective, so it permutes them).
`classification` states that exactly nine masks pass, `triples` states the polynomial identity for `A_6`
(as an identity of integer polynomials) for each of the nine, and `nu_values` the set of `ν`.

WHAT IS NOT MODELLED.  Everything that is not finite arithmetic: that a pole of an actual coefficient has
such a type (face argument, indicial calculation), the identification of `α₂` with the pole coefficient
`-6ν t*²`, and existence of any pole.  This is exactly the status of the exact computation in the paper.
-/

open Polynomial

namespace PoleTypes

/-- membership of `k` in the semimodule `ℕ ∖ H` -/
def inS (H k : ℕ) : Bool := !(H.testBit k)

/-- `k - m` as a membership test, negative arguments are not in `S` -/
def inSsub (H k m : ℕ) : Bool := if m ≤ k then inS H (k - m) else false

/-- number of holes -/
def g (H : ℕ) : ℕ := (List.range 12).countP (fun k => H.testBit k)

/-- closed: `S + {4,6,9} ⊆ S` (tested for all `k < 12`; beyond that nothing is a hole) -/
def closedB (H : ℕ) : Bool :=
  (List.range 12).all fun k => (!inS H k) || (inS H (k + 4) && inS H (k + 6) && inS H (k + 9))

/-- roots (as integers `k - g`) for the generator `m` -/
def roots (H m : ℕ) : List ℤ :=
  ((List.range (12 + m)).filter fun k => inS H k && !inSsub H k m).map fun k => (k : ℤ) - (g H : ℤ)

def symB (H m : ℕ) : Bool :=
  (roots H m).length == m &&
    (roots H m).all fun x => (roots H m).contains ((m : ℤ) - 1 - x)

def goodB (H : ℕ) : Bool := closedB H && symB H 4 && symB H 6 && symB H 9

/-- the allowed hole masks: subsets of the gaps `{1,2,3,5,7,11}` (`2222 = 2+4+8+32+128+2048`) -/
def masks : List ℕ := (List.range 4096).filter fun H => H &&& 2222 == H

theorem masks_length : masks.length = 64 := by decide +kernel

/-- the nine hole sets `∅, {1}, {1,3}, {2,3}, {1,2,5}, {1,3,5}, {1,2,3,7}, {1,3,5,7}, {1,2,3,5,7,11}` -/
def nine : List ℕ := [0, 2, 10, 12, 38, 42, 142, 170, 2222]

/-- Exactly the nine listed hole sets give closed adjoint-symmetric semimodules. -/
theorem classification : masks.filter goodB = nine := by decide +kernel

/-- the closed (not necessarily symmetric) semimodules: 17 of them, as in the research replay -/
theorem closed_count : (masks.filter closedB).length = 17 := by decide +kernel

/-- the semigroup `⟨4,6,9⟩` has exactly the gaps `1,2,3,5,7,11` -/
theorem gaps : (List.range 12).filter (fun n => !((List.range 4).any fun a => (List.range 3).any fun b =>
    (List.range 2).any fun c => 4 * a + 6 * b + 9 * c == n)) = [1, 2, 3, 5, 7, 11] := by
  decide

/-! ## The nine triples -/

local notation "ff6" => (X * (X - 1) * (X - 2) * (X - 3) * (X - 4) * (X - 5) : ℤ[X])

/-- `(e)_6 + α e(e-1)(e-4)(e-5) + β e(e-5) + γ` -/
noncomputable def A6 (α β γ : ℤ) : ℤ[X] :=
  ff6 + C α * (X * (X - 1) * (X - 4) * (X - 5)) + C β * (X * (X - 5)) + C γ

/-- product of `(e - r)` over a list of integer roots -/
noncomputable def prodRoots (l : List ℤ) : ℤ[X] := (l.map fun r => X - C r).prod

theorem t1 : prodRoots [0, 1, 2, 3, 4, 5] = A6 0 0 0 := by simp [prodRoots, A6]; ring
theorem t2 : prodRoots [-1, 1, 2, 3, 4, 6] = A6 (-6) (-36) (-144) := by
  simp [prodRoots, A6]; ring
theorem t3 : prodRoots [-2, 0, 2, 3, 5, 7] = A6 (-18) (-36) 0 := by simp [prodRoots, A6]; ring
theorem t4 : prodRoots [-2, -1, 2, 3, 6, 7] = A6 (-24) 36 504 := by simp [prodRoots, A6]; ring
theorem t5 : prodRoots [-3, 0, 1, 4, 5, 8] = A6 (-30) 0 0 := by simp [prodRoots, A6]; ring
theorem t6 : prodRoots [-3, -1, 1, 4, 6, 8] = A6 (-36) 144 576 := by simp [prodRoots, A6]; ring
theorem t7 : prodRoots [-4, 0, 1, 4, 5, 9] = A6 (-42) 0 0 := by simp [prodRoots, A6]; ring
theorem t8 : prodRoots [-4, -2, 0, 5, 7, 9] = A6 (-60) 720 0 := by simp [prodRoots, A6]; ring
theorem t9 : prodRoots [-6, -2, 2, 3, 7, 11] = A6 (-84) 756 5544 := by simp [prodRoots, A6]; ring

/-- the root lists in the statements above are exactly the computed `roots H 6` of the nine hole sets -/
theorem roots6_nine :
    nine.map (fun H => roots H 6) =
      [[0, 1, 2, 3, 4, 5], [-1, 1, 2, 3, 4, 6], [-2, 0, 2, 3, 5, 7], [-2, -1, 2, 3, 6, 7],
       [-3, 0, 1, 4, 5, 8], [-3, -1, 1, 4, 6, 8], [-4, 0, 1, 4, 5, 9], [-4, -2, 0, 5, 7, 9],
       [-6, -2, 2, 3, 7, 11]] := by decide

/-- `ν = -α₂/6` over the nine triples (the ordinary type `α₂ = 0` is removable).  NOTE: this maps over a literal
    list of the eight non-ordinary values of `α₂`; the list agrees with `t2`-`t9` and `roots6_nine` (checked by hand,
    not derived from them in Lean). -/
theorem nu_values :
    ([-6, -18, -24, -30, -36, -42, -60, -84] : List ℤ).map (fun a => -a / 6) = [1, 3, 4, 5, 6, 7, 10, 14] := by
  decide

end PoleTypes

#print axioms PoleTypes.classification
#print axioms PoleTypes.closed_count
#print axioms PoleTypes.roots6_nine
#print axioms PoleTypes.t9
#print axioms PoleTypes.nu_values
