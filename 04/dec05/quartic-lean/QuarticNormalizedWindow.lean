import QuarticWindow

namespace QuarticNormalizedWindow
open QuarticWindow
variable {K : Type*} [Field K]

def spike (d : ℕ) (x : ℕ → K) : Layer K := fun a j => if a=d then x j else 0
def resp (p q u v : Layer K) (d m : ℕ) :=
  bracket (p+u) (q+v) d m-bracket p q d m

/-- A pure pair of layers at total deficit d only sees the unshifted Poisson
matrix. Its momentum entries and signs use exactly the original exponent map. -/
theorem pure_column (a b m : ℕ) (x y : ℕ → K) :
    bracket (spike a x) (spike b y) (a+b) m =
      ∑ j ∈ Finset.range 17, ∑ k ∈ Finset.range 13,
        if j+k=m+1 then term a b 0 j k*x j*y k else 0 := by
  classical
  unfold bracket
  rw [Finset.sum_eq_single a]
  · rw [Finset.sum_eq_single b]
    · rw [Finset.sum_eq_single 0]
      · simp [spike]
      · intro s hs ne
        simp [ne]
      · simp
    · intro t ht ne
      simp [spike,ne]
    · intro h; exact False.elim (h (Finset.mem_range.mpr (by omega)))
  · intro t ht ne
    simp [spike,ne]
  · intro h; exact False.elim (h (Finset.mem_range.mpr (by omega)))

theorem spike_tail (p : Layer K) (d : ℕ) (hp : Earlier p d) :
    Earlier (p-spike d (p d)) (d+1) := by
  intro a ha j
  by_cases e : a=d
  · simp [spike,e]
  · simp [spike,e,hp a (by omega) j]

theorem selected_columns (p q : Layer K) (d m : ℕ) (x y : ℕ → K) :
    bracket (spike d x) q d m + bracket p (spike d y) d m =
    (∑ j ∈ Finset.range 17, ∑ k ∈ Finset.range 13,
      if j+k=m+1 then term d 0 0 j k*x j*q 0 k else 0) +
    (∑ j ∈ Finset.range 17, ∑ k ∈ Finset.range 13,
      if j+k=m+1 then term 0 d 0 j k*p 0 j*y k else 0) := by
  have sp (z : ℕ → K) : Earlier (spike d z) d := by
    intro a ha j; simp [spike,ha.ne]
  have tail (z : Layer K) : Earlier (z-spike 0 (z 0)) 1 :=
    spike_tail z 0 (by intro a ha; omega)
  have sep (z : Layer K) : z=spike 0 (z 0)+(z-spike 0 (z 0)) := by abel
  have l := zero_before (sp x) (tail q) (d:=d) (by omega) m
  have r := zero_before (tail p) (sp y) (d:=d) (by omega) m
  conv_lhs =>
    lhs; rw [sep q,add_right,l,add_zero]
  conv_lhs =>
    rhs; rw [sep p,add_left,r,add_zero]
  exact congrArg₂ (·+·) (by simpa only [Nat.add_zero] using pure_column d 0 m x (q 0))
    (by simpa only [Nat.zero_add] using pure_column 0 d m (p 0) y)

/-- At the first differing deficit d>0, the change between normalized lifts
is exactly the same-layer matrix on the difference of their d-th columns.
The backgrounds need not agree above layer zero for this identity. -/
theorem first_difference (p q u v u' v' : Layer K) (d m : ℕ) (hd : 0<d)
    (hu : Earlier (u-u') d) (hv : Earlier (v-v') d)
    (h0 : ∀ j,u' 0 j=0) (h1 : ∀ j,v' 0 j=0) :
    resp p q u v d m-resp p q u' v' d m =
      bracket (spike d ((u-u') d)) q d m + bracket p (spike d ((v-v') d)) d m := by
  have pe : Same (p+u') p 0 := by
    intro a ha j
    have e : a=0 := by omega
    simp [e,h0]
  have qe : Same (q+v') q 0 := by
    intro a ha j
    have e : a=0 := by omega
    simp [e,h1]
  have pr := prefix_response (D:=d) (h:=0) pe qe hu hv m
  have vr := exact_first_variation (p:=p) (q:=q) (D:=d) (h:=0) hu hv hd m
  have rel : resp p q u v d m-resp p q u' v' d m =
      bracket (u-u') q d m+bracket p (v-v') d m := by
    simp only [Nat.add_zero] at pr vr
    rw [show (p+u')+(u-u')=p+u by abel,show (q+v')+(v-v')=q+v by abel,vr] at pr
    unfold resp; linear_combination pr
  rw [rel]
  have l := zero_before (spike_tail _ d hu) (show Earlier q 0 by intro a ha; omega)
    (d:=d) (by omega) m
  have r := zero_before (show Earlier p 0 by intro a ha; omega) (spike_tail _ d hv)
    (d:=d) (by omega) m
  have cut (x : Layer K) : x=spike d (x d)+(x-spike d (x d)) := by abel
  conv_lhs =>
    lhs; rw [cut (u-u'),add_left,l,add_zero]
  conv_lhs =>
    rhs; rw [cut (v-v'),add_right,r,add_zero]

/-- The first h background layers determine the entire normalized repair
through D+h. 'allowed' describes the pivot-column subspace. The only
linear-algebra input is injectivity of the actual same-layer matrix there. -/
theorem normalized {p q p' q' u v u' v' : Layer K} {D h : ℕ} (hD : 0<D)
    (hp : Same p p' h) (hq : Same q q' h)
    (e1 : Earlier u D) (e2 : Earlier v D) (e3 : Earlier u' D) (e4 : Earlier v' D)
    (allowed : ℕ → (ℕ → K) → (ℕ → K) → Prop)
    (free : ∀ d,D≤d → d≤D+h → allowed d ((u-u') d) ((v-v') d))
    (unique : ∀ d,D≤d → d≤D+h → ∀ x y,allowed d x y →
      (∀ m,m≤24 → bracket (spike d x) q d m + bracket p (spike d y) d m=0) →
      x=0 ∧ y=0)
    (rows : ∀ d,D≤d → d≤D+h → ∀ m,m≤24 → resp p q u v d m=resp p' q' u' v' d m) :
    Same u u' (D+h) ∧ Same v v' (D+h) := by
  have all (d : ℕ) : d≤D+h → (u-u') d=0 ∧ (v-v') d=0 := by
    induction d using Nat.strong_induction_on with
    | h d ih =>
      intro cap
      by_cases before : d<D
      · constructor <;> funext j <;> simp [e1 d before,e2 d before,e3 d before,e4 d before]
      have ge : D≤d := by omega
      have hu : Earlier (u-u') d := fun a ha j => congrFun (ih a ha (by omega)).1 j
      have hv : Earlier (v-v') d := fun a ha j => congrFun (ih a ha (by omega)).2 j
      apply unique d ge cap _ _ (free d ge cap)
      intro m hm
      have hp' : Same p p' (d-D) := fun a ha => hp a (by omega)
      have hq' : Same q q' (d-D) := fun a ha => hq a (by omega)
      have transfer := prefix_response hp' hq' e3 e4 m
      rw [show D+(d-D)=d by omega] at transfer
      have observation := rows d ge cap m hm
      change resp p q u' v' d m=resp p' q' u' v' d m at transfer
      rw [←transfer] at observation
      rw [←first_difference p q u v u' v' d m (by omega) hu hv (e3 0 hD) (e4 0 hD),
        observation,sub_self]
  constructor
  · intro a ha j; exact sub_eq_zero.mp (congrFun (all a ha).1 j)
  · intro a ha j; exact sub_eq_zero.mp (congrFun (all a ha).2 j)

end QuarticNormalizedWindow
#print axioms QuarticNormalizedWindow.normalized

