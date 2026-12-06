import RepairConsecutiveData
namespace RepairConsecutive
open CubicMatrix
set_option maxRecDepth 65536
set_option maxHeartbeats 0
theorem check_1_0 (h : Fin 7) : test S D H 1 0 h = true := by
  fin_cases h <;> decide +kernel
theorem check_1_1 (h : Fin 7) : test S D H 1 1 h = true := by
  fin_cases h <;> decide +kernel
theorem check_1_2 (h : Fin 7) : test S D H 1 2 h = true := by
  fin_cases h <;> decide +kernel
theorem check_1_3 (h : Fin 7) : test S D H 1 3 h = true := by
  fin_cases h <;> decide +kernel
theorem check_1_4 (h : Fin 7) : test S D H 1 4 h = true := by
  fin_cases h <;> decide +kernel
theorem check_1_5 (h : Fin 7) : test S D H 1 5 h = true := by
  fin_cases h <;> decide +kernel
theorem check_1_6 (h : Fin 7) : test S D H 1 6 h = true := by
  fin_cases h <;> decide +kernel
end RepairConsecutive
#print axioms RepairConsecutive.check_1_6
