import RepairConsecutiveData
namespace RepairConsecutive
open CubicMatrix
set_option maxRecDepth 65536
set_option maxHeartbeats 0
theorem check_0_0 (h : Fin 7) : test S D H 0 0 h = true := by
  fin_cases h <;> decide +kernel
theorem check_0_1 (h : Fin 7) : test S D H 0 1 h = true := by
  fin_cases h <;> decide +kernel
theorem check_0_2 (h : Fin 7) : test S D H 0 2 h = true := by
  fin_cases h <;> decide +kernel
theorem check_0_3 (h : Fin 7) : test S D H 0 3 h = true := by
  fin_cases h <;> decide +kernel
theorem check_0_4 (h : Fin 7) : test S D H 0 4 h = true := by
  fin_cases h <;> decide +kernel
theorem check_0_5 (h : Fin 7) : test S D H 0 5 h = true := by
  fin_cases h <;> decide +kernel
theorem check_0_6 (h : Fin 7) : test S D H 0 6 h = true := by
  fin_cases h <;> decide +kernel
end RepairConsecutive
#print axioms RepairConsecutive.check_0_6
