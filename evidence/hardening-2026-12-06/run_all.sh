#!/bin/bash
# Self-contained replay of the exact computations of Paper 16 and its two supplements.
# Needs Python 3.12, python-flint 0.9, sympy 1.14. Run from this folder:  bash run_all.sh
# Each script prints its own result; a non-zero exit is reported and the run ends with FAILURES.
cd "$(dirname "$0")"
fail=0
run() {
  echo "=== $*"
  s=$(date +%s)
  out=$(python -B -X utf8 "$@" 2>&1); rc=$?
  echo "$out" | tail -n ${TAILN:-12}
  echo "--- exit $rc, $(( $(date +%s) - s )) s"
  [ $rc -ne 0 ] && fail=1
}
run check_cubic_single_observability.py        # Supplement Table 2 (Theorem 1)           ~10 s
run check_coefficient_ordinary_jet_rank.py     # Supplement Theorem 3 (order <= 10)       ~5 s
run check_cubic_pole_types.py                  # Supplement Theorem 9 (nine pole types)   <1 s
run check_cubic_rapid_chords.py                # Supplement Theorem 8 (rapid chords, A4)  ~5 s
run check_cubic_single_conjugate_jets.py       # Supplement Theorem 2 (F = K_a, branch exclusion)
run cubic_b_equations.py                       # Supplement Theorem 2 (determinant formula for b: equations)
run cubic_b_separation.py                      # ... chart minors J
run cubic_b_norm.py                            # ... multiplication-matrix toy control
run check_cubic_puiseux.py                  # Supplement Lemma F(B) (nine types, research replay)  ~2 s
run toy_trace_formula.py                       # Supplement Theorem 2 (trace formula on a toy etale algebra)
run check_quartic_A4_independent.py          # Supplement Theorem 8 (quartic irreducible, A4, no 7th root; independent)  <1 s
[ "${SKIP_SLOW:-0}" = "1" ] || run indep_lemmaF.py 0 1 2 3   # Lemma F(B), independent (types 0-3)  ~8 min
[ "${SKIP_SLOW:-0}" = "1" ] || run indep_lemmaF.py 4 5 6 7 8 # Lemma F(B), independent (types 4-8 and the control)  ~10 min
[ "${SKIP_SLOW:-0}" = "1" ] || run indep_table2.py   # Supplement Table 2, independent implementation (pure Python)  ~8 min
[ $fail -eq 0 ] && echo "ALL REPLAYS PASSED (exit 0 each)" || echo "SOME REPLAY FAILED"
exit $fail
