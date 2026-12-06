import RepairGappedBlock0
import RepairGappedBlock1
import RepairGappedBlock2
import CubicRealization
namespace RepairGapped
open CubicMatrix
theorem checked (o : Fin 3) (n h : Fin 7) : test S D H o n h = true := by
  fin_cases o <;> fin_cases n
  · exact check_0_0 h
  · exact check_0_1 h
  · exact check_0_2 h
  · exact check_0_3 h
  · exact check_0_4 h
  · exact check_0_5 h
  · exact check_0_6 h
  · exact check_1_0 h
  · exact check_1_1 h
  · exact check_1_2 h
  · exact check_1_3 h
  · exact check_1_4 h
  · exact check_1_5 h
  · exact check_1_6 h
  · exact check_2_0 h
  · exact check_2_1 h
  · exact check_2_2 h
  · exact check_2_3 h
  · exact check_2_4 h
  · exact check_2_5 h
  · exact check_2_6 h
def certified : Inverse .gapped := of_table S D H denom checked
noncomputable def formalLift : CubicRealization.Lift .gapped := CubicRealization.lift _ certified
end RepairGapped
#print axioms RepairGapped.formalLift
