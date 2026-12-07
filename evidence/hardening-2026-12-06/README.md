# Replay bundle: exact computations of Paper 16 and its two supplements

Self-contained: every script here reads only files in this folder (the Lean seed `CubicFormalSeed.lean` is a copy of the file of the same name in the Lean closure of `CubicEndpoints.regular_pair`; the research script that read it from a repository path was patched to read this copy, change recorded in `CHANGES.txt`). No network access.

Requirements: Python 3.12, python-flint 0.9.0, sympy 1.14.0 (versions used on 6 December 2026). The independent scripts `indep_table2.py` and `check_quartic_A4_independent.py` need only the standard library, except that the A4 script uses sympy for the factorisation.

Run everything: `bash run_all.sh` (about 9 minutes; `SKIP_SLOW=1 bash run_all.sh` skips the 8-minute independent rank implementation and takes about 1 minute). Each script prints its parameters and its result; `run_all.sh` ends with `ALL REPLAYS PASSED` or `SOME REPLAY FAILED` and exits non-zero on failure.

| Script | Statement | Expected final lines (exact) |
|---|---|---|
| `check_cubic_single_observability.py` | Supplement Table 2 (Theorem 1), research implementation | six rows: `fixed a cap 21 depth 4 ranks 119 165 ... increment 46`, `b ... 167 215 ... 48`, `c cap 24 depth 5 ranks 193 249 ... 56` (consecutive); `a depth 3 ranks 76 122 ... 46`, `b depth 4 123 171 ... 48`, `c depth 5 196 252 ... 56` (gapped) |
| `indep_table2.py` | same rows, independent implementation | `PASS`, same ranks; repaired `p15` leading coefficients `5504/8298241875` and `-1010316992/16994132439375`; `lambda` `-351/56`, `-6831/56` |
| `check_coefficient_ordinary_jet_rank.py` | Theorem 3 (trdeg <= 10) | `Consecutive rational pivot counts [126, 5, 1] cotangent dimension at most 10`; `Gapped rational pivot counts [129, 3] cotangent dimension at most 10` |
| `check_cubic_pole_types.py` | Theorem 9 | nine adjoint-symmetric of seventeen closed semimodules; nine triples as in the paper |
| `check_cubic_rapid_chords.py` | Theorem 8 chord-gcd computations | passes (exit 0) |
| `check_cubic_puiseux.py` | Lemma F(B) (Supplement Theorem 5, step 2): no non-integral first resonance at a finite nonzero point, nine types; research replay | exit 0; per type the minor factors and `nonlinear factors and full ranks`; ends with `ordinary-type layer 8 output and stacked ranks 0 0` |
| `indep_lemmaF.py [type indices]` | same statement, independent implementation (sympy and Fractions; ordinary adjoint-parity form of the perturbations; all coefficient rows) | per type `non-integral rank drops: []`; with types 7 8 also `positive control, ordinary type: kernel dimension at r = {1: 0, 2: 3, 3: 1, 4: 4, 6: 4}` and `PASS` (about 110 s per type; the script run without arguments takes about 17 minutes) |
| `toy_trace_formula.py` | Supplement Theorem 2, trace formula for b on a toy etale algebra | PASS |
| `check_quartic_A4_independent.py` | Theorem 8: the quartic `512Z^4+768Z^3+672Z^2+280Z+63` is irreducible, discriminant `2^30 3^6 7^2`, Galois group A4 | `PASS` |
| `check_cubic_single_conjugate_jets.py` | Theorem 2 (F = K_a; branch exclusion at grade 15) | branch tables, exit 0 |
| `cubic_b_equations.py`, `cubic_b_separation.py`, `cubic_b_norm.py` | Theorem 2, determinant formula for b | `equation sizes [388, 546, ..., 13141]`; leading coefficients `467747959048540285890839311479375/17392749966727571308544` (order 95) and `-13847532252694853069194041602977496775/28975843343152971776` (order 80); `localized width 2 selected denominator 2*t` |

The remaining `check_*.py` and `audit_*.py` files are the other replay scripts that the research notes cite for Paper 16 (jets, observability, coefficient correspondence, prime prefix, convergence); they are included but not run by `run_all.sh` unless listed above.

What this bundle does not contain: the Lean closure of Paper 04 (the 30 source files are `04/dec05/` of the repository, with the receipt `lean/out/CubicEndpoints.out`; a from-source recompilation of 21 of the 30 modules was done, the last nine were not), the CoCoA certificate for the (16,12) pair, and the hand proofs.

Reference run of 6 December 2026 (this machine): `logs/replay_bundle_run.log`; logs of the other runs in `logs/` and `logs/rerun/`; compiler outputs of the Lean files in `lean/out/`.

## Lean files (folder `lean/`)

The Lean files of the hardening pass (`Arith04.lean`, `Arith16.lean`, `A4NoC6.lean`, `PoleTypes.lean`, `QuarticIrred.lean`) are self-contained apart from Mathlib (Lean 4.35.0-rc3): compile each with `lake env lean File.lean` inside a project that has Mathlib; expected output is the `#print axioms` lines listing `propext`, `Classical.choice`, `Quot.sound` or a subset (`A4NoC6.lean` also prints two unused-simp-argument linter warnings; there are no errors in any receipt; the receipts in `lean/out/` also contain the first line written by the resource gate script, a path of the machine on which they were produced, and a last line `leanrun: exit 0`). `CubicEndpoints_final_audit_file.lean` is the last file of the 30-file chain of Paper 04 (`04/dec05` in the repository); it needs the compiled chain, see `FIDELITY.md`, which also says what each statement does and does not model. The from-source recompilation of the chain is complete: 21 of the 30 modules were recompiled from source in the hardening pass and the last nine on 6 December 2026 (each exit 0, standard axioms, no `sorry`; log `logs/recompile_69_closure.log`, receipts in `logs/recompile_69/`). This is a compile, not an independent kernel replay. A scratch file `PT_eval.lean` of the working folder, which has no receipt, is not part of this bundle.
