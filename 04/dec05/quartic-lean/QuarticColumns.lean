import Mathlib.Tactic

namespace QuarticColumns

/-- Partner columns first, with momenta from 0 through 12. The first operator
has positive momenta from 1 through 16. The tags are Q=false and P=true. -/
def columns (r : ℕ) : List (Bool × ℕ) :=
  (((List.range 13).filter (fun j => (j+3)%4=r)).map (fun j => (false,j))) ++
  ((((List.range 16).map (·+1)).filter (fun j => j%4=r)).map (fun j => (true,j)))

def free (r : ℕ) := (columns r).drop (if r=0 then 7 else 6)

theorem free_columns :
    free 0=[] ∧ free 1=[(true,13)] ∧ free 2=[(true,14)] ∧
    free 3=[(true,11),(true,15)] := by decide

/-- After deficit 84 the regular-word test places no additional restriction
on a first-operator input already satisfying its weight congruence. -/
theorem regular (D j : ℕ) (i : ℤ) (hD : 84≤D) (hj : j≤16)
    (weight : 4*i+3*j=4-(D:ℤ)) : i+2*j≤0 := by omega

end QuarticColumns
#print axioms QuarticColumns.free_columns

