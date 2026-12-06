import CubicBasis

namespace CubicSeedCoordinates
open CubicRepair CubicBasis CubicSeedBridge
def v : Shape → ℕ → Vec
  | .consecutive, 1 => ![(33/7:ℚ), (9/14:ℚ), (0:ℚ), (369/112:ℚ), (999/224:ℚ), (27/224:ℚ), (0:ℚ)]
  | .consecutive, 2 => ![(-3042/20825:ℚ), (-717/41650:ℚ), (-3/41650:ℚ), (-22149/2380:ℚ), (-592533/666400:ℚ), (-3249/333200:ℚ), (-9/666400:ℚ)]
  | .consecutive, 3 => ![(2492654/2766080625:ℚ), (3312719/116175386250:ℚ), (344/8298241875:ℚ), (164237193/1290837625:ℚ), (2332056437/619602060000:ℚ), (3003349/206534020000:ℚ), (43/5532161250:ℚ)]
  | .consecutive, 4 => ![(-9987955957171/984676434393093750:ℚ), (-159624622854817/673518681124876125000:ℚ), (-198399633923/673518681124876125000:ℚ), (-3343048045528621/997805453518335000:ℚ), (-30895028671890353/513157090380858000000:ℚ), (-38344426566109/256578545190429000000:ℚ), (-198399633923/3592099632666006000000:ℚ)]
  | .gapped, 1 => ![(-15/7:ℚ), (9/14:ℚ), (0:ℚ), (-2223/112:ℚ), (279/224:ℚ), (27/224:ℚ), (0:ℚ)]
  | .gapped, 2 => ![(216646/23275:ℚ), (2119771/2932650:ℚ), (1259/418950:ℚ), (23193749/65170:ℚ), (546772649/15640800:ℚ), (3117721/7820400:ℚ), (1259/2234400:ℚ)]
  | .gapped, 3 => ![(-1217302500254/16994132439375:ℚ), (-918298309/390669711250:ℚ), (-63144812/16994132439375:ℚ), (-574403665326/59628534875:ℚ), (-55315633160337/181270746020000:ℚ), (-227271944091/181270746020000:ℚ), (-15786203/22658843252500:ℚ)]
  | .gapped, 4 => ![(-832562932833952341191/41742752938246704093750:ℚ), (-5460919146296305537/12217391103877084125000:ℚ), (-9446017935385319/17272863284791739625000:ℚ), (-416570196889252397093/67463035051711845000:ℚ), (-22958521583503539959131/205502783695983774000000:ℚ), (-372567661016540579267/1335768094023894531000000:ℚ), (-9446017935385319/92121937518889278000000:ℚ)]
  | _, _ => 0
theorem admit_seed (s : Shape) (d : ℕ) : allowed s d (seed s d) := by
  cases d with
  | zero => simp [allowed]
  | succ n =>
    simp only [allowed, Nat.succ_ne_zero, if_false]
    refine ⟨v s (n+1),?_⟩
    by_cases hn : n ≤ 3
    · cases s <;> interval_cases n
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Consecutive.p5,CubicFormalSeed.Consecutive.q5] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Consecutive.p10,CubicFormalSeed.Consecutive.q10] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Consecutive.p15,CubicFormalSeed.Consecutive.q15] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Consecutive.p20,CubicFormalSeed.Consecutive.q20] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Gapped.p5,CubicFormalSeed.Gapped.q5] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Gapped.p10,CubicFormalSeed.Gapped.q10] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Gapped.p15,CubicFormalSeed.Gapped.q15] <;> ring
      · ext x <;> norm_num [seed,v,dirs,pBasis,qBasis,coordP,coordQ,Fin.sum_univ_succ,CubicFormalSeed.Gapped.p20,CubicFormalSeed.Gapped.q20] <;> ring
    · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le (show 4 ≤ n by omega)
      cases s <;> simp [Nat.add_comm 4 k, seed,v,dirs_zero, Nat.add_assoc]
end CubicSeedCoordinates
#print axioms CubicSeedCoordinates.admit_seed
