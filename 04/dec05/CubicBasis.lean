import CubicSeedBridge

namespace CubicBasis
open CubicRepair CubicSeedBridge

abbrev Vec := Fin 7 → ℚ
def value (v : Vec) (y : ℚ) : ℚ := ∑ j, v j * y^(2*j.val)
def evenRow (f : ℚ → ℚ) : Prop := ∃ v, ∀ y, f y = value v y
def coordP (d : ℕ) (x : ℚ) := 2*x+5*d-3
def coordQ (d : ℕ) (x : ℚ) := 2*x+5*d-5
def point (d : ℕ) (y : ℚ) := (y+9-5*d)/2

def pBasis (d : ℕ) (j : Fin 7) (x : ℚ) : ℚ :=
  if j.val < 3 then (coordP d x)^(2*j.val) else 0
def qBasis (d : ℕ) (j : Fin 7) (x : ℚ) : ℚ :=
  if j.val < 3 then 0 else (coordQ d x)^(2*(j.val-3)+1)
def dirs (d : ℕ) (v : Vec) : Layer :=
  (fun x => ∑ j,v j*pBasis d j x, fun x => ∑ j,v j*qBasis d j x)

def allowed (s : Shape) (d : ℕ) (l : Layer) : Prop :=
  if d=0 then l = seed s 0 else ∃ v, l = dirs d v

theorem dirs_add (d : ℕ) (u v : Vec) : dirs d (u+v) = dirs d u + dirs d v := by
  ext x <;> simp [dirs,add_mul,Finset.sum_add_distrib]
theorem dirs_zero (d : ℕ) : dirs d 0 = 0 := by ext x <;> simp [dirs]

theorem even_zero : evenRow (fun _ => 0) := ⟨0,by simp [value]⟩

theorem even_sum {α : Type*} (S : Finset α) (f : α → ℚ → ℚ)
    (hf : ∀ i ∈ S, evenRow (f i)) : evenRow (fun y => ∑ i ∈ S,f i y) := by
  classical
  let v (i : α) := if hi : i ∈ S then (hf i hi).choose else 0
  refine ⟨∑ i ∈ S,v i,?_⟩
  intro y
  simp only [value,Finset.sum_apply,Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i hi
  simpa [v,hi,value] using (hf i hi).choose_spec y

theorem even_scale (c : ℚ) {f : ℚ → ℚ} (h : evenRow f) : evenRow (fun y => c*f y) := by
  obtain ⟨v,hv⟩ := h
  exact ⟨fun j => c*v j,fun y => by simp only [hv,value,Finset.mul_sum,mul_assoc]⟩

/-- Parity and the order cap for a single centered bracket. -/
theorem basis_even (i : Fin 4) (j : Fin 5) (h : i.val+j.val ≤ 6) (s u : ℚ) :
    evenRow (fun y => (y+u)^(2*i.val)*(y-s)^(2*j.val+1) -
       (y-u)^(2*i.val)*(y+s)^(2*j.val+1)) := by
  fin_cases i <;> fin_cases j
  · refine ⟨![(-2:ℚ)*u^0*s^1, 0, 0, 0, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^0*s^3, (-6:ℚ)*u^0*s^1, 0, 0, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^0*s^5, (-20:ℚ)*u^0*s^3, (-10:ℚ)*u^0*s^1, 0, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^0*s^7, (-42:ℚ)*u^0*s^5, (-70:ℚ)*u^0*s^3, (-14:ℚ)*u^0*s^1, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^0*s^9, (-72:ℚ)*u^0*s^7, (-252:ℚ)*u^0*s^5, (-168:ℚ)*u^0*s^3, (-18:ℚ)*u^0*s^1, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^2*s^1, (4:ℚ)*u^1*s^0 + (-2:ℚ)*u^0*s^1, 0, 0, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^2*s^3, (-6:ℚ)*u^2*s^1 + (12:ℚ)*u^1*s^2 + (-2:ℚ)*u^0*s^3, (4:ℚ)*u^1*s^0 + (-6:ℚ)*u^0*s^1, 0, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^2*s^5, (-20:ℚ)*u^2*s^3 + (20:ℚ)*u^1*s^4 + (-2:ℚ)*u^0*s^5, (-10:ℚ)*u^2*s^1 + (40:ℚ)*u^1*s^2 + (-20:ℚ)*u^0*s^3, (4:ℚ)*u^1*s^0 + (-10:ℚ)*u^0*s^1, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^2*s^7, (-42:ℚ)*u^2*s^5 + (28:ℚ)*u^1*s^6 + (-2:ℚ)*u^0*s^7, (-70:ℚ)*u^2*s^3 + (140:ℚ)*u^1*s^4 + (-42:ℚ)*u^0*s^5, (-14:ℚ)*u^2*s^1 + (84:ℚ)*u^1*s^2 + (-70:ℚ)*u^0*s^3, (4:ℚ)*u^1*s^0 + (-14:ℚ)*u^0*s^1, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^2*s^9, (-72:ℚ)*u^2*s^7 + (36:ℚ)*u^1*s^8 + (-2:ℚ)*u^0*s^9, (-252:ℚ)*u^2*s^5 + (336:ℚ)*u^1*s^6 + (-72:ℚ)*u^0*s^7, (-168:ℚ)*u^2*s^3 + (504:ℚ)*u^1*s^4 + (-252:ℚ)*u^0*s^5, (-18:ℚ)*u^2*s^1 + (144:ℚ)*u^1*s^2 + (-168:ℚ)*u^0*s^3, (4:ℚ)*u^1*s^0 + (-18:ℚ)*u^0*s^1, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^4*s^1, (8:ℚ)*u^3*s^0 + (-12:ℚ)*u^2*s^1, (8:ℚ)*u^1*s^0 + (-2:ℚ)*u^0*s^1, 0, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^4*s^3, (-6:ℚ)*u^4*s^1 + (24:ℚ)*u^3*s^2 + (-12:ℚ)*u^2*s^3, (8:ℚ)*u^3*s^0 + (-36:ℚ)*u^2*s^1 + (24:ℚ)*u^1*s^2 + (-2:ℚ)*u^0*s^3, (8:ℚ)*u^1*s^0 + (-6:ℚ)*u^0*s^1, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^4*s^5, (-20:ℚ)*u^4*s^3 + (40:ℚ)*u^3*s^4 + (-12:ℚ)*u^2*s^5, (-10:ℚ)*u^4*s^1 + (80:ℚ)*u^3*s^2 + (-120:ℚ)*u^2*s^3 + (40:ℚ)*u^1*s^4 + (-2:ℚ)*u^0*s^5, (8:ℚ)*u^3*s^0 + (-60:ℚ)*u^2*s^1 + (80:ℚ)*u^1*s^2 + (-20:ℚ)*u^0*s^3, (8:ℚ)*u^1*s^0 + (-10:ℚ)*u^0*s^1, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^4*s^7, (-42:ℚ)*u^4*s^5 + (56:ℚ)*u^3*s^6 + (-12:ℚ)*u^2*s^7, (-70:ℚ)*u^4*s^3 + (280:ℚ)*u^3*s^4 + (-252:ℚ)*u^2*s^5 + (56:ℚ)*u^1*s^6 + (-2:ℚ)*u^0*s^7, (-14:ℚ)*u^4*s^1 + (168:ℚ)*u^3*s^2 + (-420:ℚ)*u^2*s^3 + (280:ℚ)*u^1*s^4 + (-42:ℚ)*u^0*s^5, (8:ℚ)*u^3*s^0 + (-84:ℚ)*u^2*s^1 + (168:ℚ)*u^1*s^2 + (-70:ℚ)*u^0*s^3, (8:ℚ)*u^1*s^0 + (-14:ℚ)*u^0*s^1, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^4*s^9, (-72:ℚ)*u^4*s^7 + (72:ℚ)*u^3*s^8 + (-12:ℚ)*u^2*s^9, (-252:ℚ)*u^4*s^5 + (672:ℚ)*u^3*s^6 + (-432:ℚ)*u^2*s^7 + (72:ℚ)*u^1*s^8 + (-2:ℚ)*u^0*s^9, (-168:ℚ)*u^4*s^3 + (1008:ℚ)*u^3*s^4 + (-1512:ℚ)*u^2*s^5 + (672:ℚ)*u^1*s^6 + (-72:ℚ)*u^0*s^7, (-18:ℚ)*u^4*s^1 + (288:ℚ)*u^3*s^2 + (-1008:ℚ)*u^2*s^3 + (1008:ℚ)*u^1*s^4 + (-252:ℚ)*u^0*s^5, (8:ℚ)*u^3*s^0 + (-108:ℚ)*u^2*s^1 + (288:ℚ)*u^1*s^2 + (-168:ℚ)*u^0*s^3, (8:ℚ)*u^1*s^0 + (-18:ℚ)*u^0*s^1],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^6*s^1, (12:ℚ)*u^5*s^0 + (-30:ℚ)*u^4*s^1, (40:ℚ)*u^3*s^0 + (-30:ℚ)*u^2*s^1, (12:ℚ)*u^1*s^0 + (-2:ℚ)*u^0*s^1, 0, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^6*s^3, (-6:ℚ)*u^6*s^1 + (36:ℚ)*u^5*s^2 + (-30:ℚ)*u^4*s^3, (12:ℚ)*u^5*s^0 + (-90:ℚ)*u^4*s^1 + (120:ℚ)*u^3*s^2 + (-30:ℚ)*u^2*s^3, (40:ℚ)*u^3*s^0 + (-90:ℚ)*u^2*s^1 + (36:ℚ)*u^1*s^2 + (-2:ℚ)*u^0*s^3, (12:ℚ)*u^1*s^0 + (-6:ℚ)*u^0*s^1, 0, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^6*s^5, (-20:ℚ)*u^6*s^3 + (60:ℚ)*u^5*s^4 + (-30:ℚ)*u^4*s^5, (-10:ℚ)*u^6*s^1 + (120:ℚ)*u^5*s^2 + (-300:ℚ)*u^4*s^3 + (200:ℚ)*u^3*s^4 + (-30:ℚ)*u^2*s^5, (12:ℚ)*u^5*s^0 + (-150:ℚ)*u^4*s^1 + (400:ℚ)*u^3*s^2 + (-300:ℚ)*u^2*s^3 + (60:ℚ)*u^1*s^4 + (-2:ℚ)*u^0*s^5, (40:ℚ)*u^3*s^0 + (-150:ℚ)*u^2*s^1 + (120:ℚ)*u^1*s^2 + (-20:ℚ)*u^0*s^3, (12:ℚ)*u^1*s^0 + (-10:ℚ)*u^0*s^1, 0],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · refine ⟨![(-2:ℚ)*u^6*s^7, (-42:ℚ)*u^6*s^5 + (84:ℚ)*u^5*s^6 + (-30:ℚ)*u^4*s^7, (-70:ℚ)*u^6*s^3 + (420:ℚ)*u^5*s^4 + (-630:ℚ)*u^4*s^5 + (280:ℚ)*u^3*s^6 + (-30:ℚ)*u^2*s^7, (-14:ℚ)*u^6*s^1 + (252:ℚ)*u^5*s^2 + (-1050:ℚ)*u^4*s^3 + (1400:ℚ)*u^3*s^4 + (-630:ℚ)*u^2*s^5 + (84:ℚ)*u^1*s^6 + (-2:ℚ)*u^0*s^7, (12:ℚ)*u^5*s^0 + (-210:ℚ)*u^4*s^1 + (840:ℚ)*u^3*s^2 + (-1050:ℚ)*u^2*s^3 + (420:ℚ)*u^1*s^4 + (-42:ℚ)*u^0*s^5, (40:ℚ)*u^3*s^0 + (-210:ℚ)*u^2*s^1 + (252:ℚ)*u^1*s^2 + (-70:ℚ)*u^0*s^3, (12:ℚ)*u^1*s^0 + (-14:ℚ)*u^0*s^1],?_⟩
    intro y
    norm_num [value,Fin.sum_univ_succ] <;> ring
  · norm_num at h
/-- Coefficient vectors in the even basis are identified by seven distinct nodes. -/
theorem even_ext {f g : ℚ → ℚ} (hf : evenRow f) (hg : evenRow g)
    (h : ∀ i : Fin 7, f i.val = g i.val) : ∀ y, f y = g y := by
  obtain ⟨v,hv⟩ := hf
  obtain ⟨w,hw⟩ := hg
  have h0 := h 0
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h0
  have h1 := h 1
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h1
  have h2 := h 2
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h2
  have h3 := h 3
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h3
  have h4 := h 4
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h4
  have h5 := h 5
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h5
  have h6 := h 6
  norm_num [hv,hw,value,Fin.sum_univ_succ] at h6
  have he : v=w := by
    funext i
    fin_cases i
    · change v 0 = w 0
      linear_combination (1/1:ℚ)*h0 + (0/1:ℚ)*h1 + (0/1:ℚ)*h2 + (0/1:ℚ)*h3 + (0/1:ℚ)*h4 + (0/1:ℚ)*h5 + (0/1:ℚ)*h6
    · change v 1 = w 1
      linear_combination (-5369/3600:ℚ)*h0 + (12/7:ℚ)*h1 + (-15/56:ℚ)*h2 + (10/189:ℚ)*h3 + (-1/112:ℚ)*h4 + (2/1925:ℚ)*h5 + (-1/16632:ℚ)*h6
    · change v 2 = w 2
      linear_combination (37037/64800:ℚ)*h0 + (-1769/2100:ℚ)*h1 + (4469/13440:ℚ)*h2 + (-4969/68040:ℚ)*h3 + (643/50400:ℚ)*h4 + (-19/12600:ℚ)*h5 + (479/5443200:ℚ)*h6
    · change v 3 = w 3
      linear_combination (-44473/518400:ℚ)*h0 + (1039/7560:ℚ)*h1 + (-33853/483840:ℚ)*h2 + (3011/136080:ℚ)*h3 + (-625/145152:ℚ)*h4 + (121/226800:ℚ)*h5 + (-139/4354560:ℚ)*h6
    · change v 4 = w 4
      linear_combination (1001/172800:ℚ)*h0 + (-971/100800:ℚ)*h1 + (59/10752:ℚ)*h2 + (-151/72576:ℚ)*h3 + (601/1209600:ℚ)*h4 + (-41/604800:ℚ)*h5 + (31/7257600:ℚ)*h6
    · change v 5 = w 5
      linear_combination (-91/518400:ℚ)*h0 + (1/3360:ℚ)*h1 + (-29/161280:ℚ)*h2 + (41/544320:ℚ)*h3 + (-1/48384:ℚ)*h4 + (1/302400:ℚ)*h5 + (-1/4354560:ℚ)*h6
    · change v 6 = w 6
      linear_combination (1/518400:ℚ)*h0 + (-1/302400:ℚ)*h1 + (1/483840:ℚ)*h2 + (-1/1088640:ℚ)*h3 + (1/3628800:ℚ)*h4 + (-1/19958400:ℚ)*h5 + (1/239500800:ℚ)*h6
  simp [hv,hw,he]
end CubicBasis
