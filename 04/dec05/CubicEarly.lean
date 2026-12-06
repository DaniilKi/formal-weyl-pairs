import CubicFalling
namespace CubicCoordinates
open CubicNormal CubicRepair CubicBasis CubicSeedBridge Polynomial
noncomputable section
def earlyP (shape : Shape) (d : ℕ) (hd : d < 3) :
    Expansion 6 (shP d) (seed shape d).1 := by
  cases shape <;> interval_cases d
  · refine ⟨![(0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (21/4:ℚ), (6:ℚ), (1:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shP] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Consecutive.p0,fall_zero,fall_succ] <;> ring
  · refine ⟨![(51/7:ℚ), (54/7:ℚ), (18/7:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shP] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Consecutive.p5,fall_zero,fall_succ] <;> ring
  · refine ⟨![(-4842/4165:ℚ), (-17712/20825:ℚ), (-4374/20825:ℚ), (-96/4165:ℚ), (-24/20825:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shP] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Consecutive.p10,fall_zero,fall_succ] <;> ring
  · refine ⟨![(0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (-11/4:ℚ), (6:ℚ), (1:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shP] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Gapped.p0,fall_zero,fall_succ] <;> ring
  · refine ⟨![(3/7:ℚ), (54/7:ℚ), (18/7:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shP] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Gapped.p5,fall_zero,fall_succ] <;> ring
  · refine ⟨![(1208938/23275:ℚ), (5805264/162925:ℚ), (1430698/162925:ℚ), (40288/41895:ℚ), (10072/209475:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shP] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Gapped.p10,fall_zero,fall_succ] <;> ring
def earlyQ (shape : Shape) (d : ℕ) (hd : d < 3) :
    Expansion 9 (shQ d) (seed shape d).2 := by
  cases shape <;> interval_cases d
  · refine ⟨![(0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (231/8:ℚ), (177/4:ℚ), (27/2:ℚ), (1:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shQ] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Consecutive.q0,fall_zero,fall_succ] <;> ring
  · refine ⟨![(0:ℚ), (369/8:ℚ), (4617/28:ℚ), (3699/28:ℚ), (270/7:ℚ), (27/7:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shQ] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Consecutive.q5,fall_zero,fall_succ] <;> ring
  · refine ⟨![(-630423/3332:ℚ), (-14824377/41650:ℚ), (-1402029/5950:ℚ), (-1557063/20825:ℚ), (-106677/8330:ℚ), (-25713/20825:ℚ), (-198/2975:ℚ), (-36/20825:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shQ] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Consecutive.q10,fall_zero,fall_succ] <;> ring
  · refine ⟨![(0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (-105/8:ℚ), (129/4:ℚ), (27/2:ℚ), (1:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shQ] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Gapped.q0,fall_zero,fall_succ] <;> ring
  · refine ⟨![(0:ℚ), (-207/8:ℚ), (351/4:ℚ), (2979/28:ℚ), (270/7:ℚ), (27/7:ℚ), (0:ℚ), (0:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shQ] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Gapped.q5,fall_zero,fall_succ] <;> ring
  · refine ⟨![(565371/76:ℚ), (132269121/9310:ℚ), (23360517/2450:ℚ), (71220123/23275:ℚ), (34437531/65170:ℚ), (8350399/162925:ℚ), (27698/9975:ℚ), (5036/69825:ℚ), (0:ℚ), (0:ℚ)],?_,?_⟩
    · intro j h; fin_cases j <;> norm_num [shQ] at *
    · intro n; simp only [← fall_nat]; norm_num [Fin.sum_univ_succ,seed,CubicFormalSeed.Gapped.q10,fall_zero,fall_succ] <;> ring
end
end CubicCoordinates
#print axioms CubicCoordinates.earlyP
