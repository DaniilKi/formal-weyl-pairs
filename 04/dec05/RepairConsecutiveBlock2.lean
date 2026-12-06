import RepairConsecutiveData
namespace RepairConsecutive
open CubicMatrix
set_option maxRecDepth 65536
set_option maxHeartbeats 0
theorem check_2_0 (h : Fin 7) : test S D H 2 0 h = true := by
  fin_cases h <;> decide +kernel
theorem check_2_1 (h : Fin 7) : test S D H 2 1 h = true := by
  fin_cases h <;> decide +kernel
theorem check_2_2 (h : Fin 7) : test S D H 2 2 h = true := by
  fin_cases h <;> decide +kernel
theorem check_2_3 (h : Fin 7) : test S D H 2 3 h = true := by
  fin_cases h <;> decide +kernel
theorem check_2_4 (h : Fin 7) : test S D H 2 4 h = true := by
  fin_cases h <;> decide +kernel
theorem check_2_5 (h : Fin 7) : test S D H 2 5 h = true := by
  fin_cases h <;> decide +kernel
theorem check_2_6 (h : Fin 7) : test S D H 2 6 h = true := by
  fin_cases h <;> decide +kernel
end RepairConsecutive
#print axioms RepairConsecutive.check_2_6
