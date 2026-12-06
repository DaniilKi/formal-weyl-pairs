# LOCAL verification — 5 December 2026

**Final cubic receipt.** On 5 December 2026 at 15:08 Toronto time, the pinned Lean 4.35.0-rc3 compiler (commit `470d5ce1400764999581fd26d5d72b00d990b0f4`) compiled both named lifts and `CubicEndpoints.regular_pair`. The compiler output prints the theorem and its complete axiom dependencies: `propext`, `Classical.choice`, and `Quot.sound`. Each of the six arithmetic modules used `decide +kernel` for 49 polynomial identities. The six blocks took 14 minutes 30 seconds from the first launch to the final block receipt, including load checks. Instantiated theorem · Prefix and operator construction · Consecutive lift · Gapped lift

From the Math workspace root, these commands read the owning evidence and write no bytecode. Python 3.12, SymPy 1.14.0 and python-flint 0.9.0 were used.

```powershell
python -B research/astra-dec05/formal/cubic_ranks.py
python -B research/astra-dec05/formal/quartic_slice.py
python -B conjecture-E/agent3/check_quartic_uniform_minor.py
python -B conjecture-E/agent3/check_quartic_index_formula.py
python -B conjecture-E/agent3/check_quartic_last_trace_input.py
```

The cubic replay reads the exact rational seeds directly from Lean. It checks ten initial polynomial identities, both sets of four determinant polynomials, every weighted cofactor bound and two groups of 147 polynomial identities. The quartic slice replay checks the ordered columns in two complete residue cycles and the dimension budget. The period-four proof and fixed functions are in the quartic argument.

The three owning quartic checks respectively reproduced the four symbolic minor formulas, the characteristic-zero slope ratios at inputs 69,73,77,81 and all 54 archived modular slopes at 1031, and the three exact upper faces with the rational factor identity. The seed ideal through 212 and the long varied-background certificates were read through the owning proof; their expensive computations were not rerun here.

Use the already built package libraries and pinned Lean 4.35.0-rc3 from the Math workspace root.

```powershell
$leanExe = "$env:LOCALAPPDATA/CodexMathLean/lean-4.35.0-rc3-windows/bin/lean.exe"
$ownerLib = (Resolve-Path conjecture-E/agent3/lean/.lake/build/lib/lean).Path
$depLibs = Get-ChildItem conjecture-E/agent3/lean/.lake/packages -Directory |
    ForEach-Object { Join-Path $_.FullName '.lake/build/lib/lean' } |
    Where-Object { Test-Path $_ }
$env:LEAN_PATH = (@($ownerLib) + @($depLibs)) -join ';'
& $leanExe -j 1 research/astra-dec05/formal/CubicRepair.lean
& $leanExe -j 1 research/astra-dec05/formal/OperatorLimit.lean
& $leanExe -j 1 research/astra-dec05/formal/QuarticWords.lean
```

All three sources compiled. Lean printed only `propext`, `Classical.choice` and `Quot.sound` for the cubic and operator-limit declarations, and only `propext` and `Quot.sound` for the four quartic word declarations.

At the first checkpoint, `CubicRepair.all_rows` accepted the linear solve as a hypothesis, and `OperatorLimit.unit_bracket_from_monomial_jets` accepted stabilized coefficients and finite monomial tests. The integration below supplies the centered degree and parity conditions, the concrete repair action, and the shift-to-normal limit. The growth and differential-algebra arguments remain hand proofs.

## Cubic integration replay

The two reduced inverse tables have polynomial denominators of degrees 18 and 22 in the raw distance minus 15. Regenerate their readable rational coefficient lists and the coordinate expansions in this directory, then check all 294 polynomial identities directly from the Lean literals:

```powershell
python -B generate_seed_rows.py
python -B generate_normal_coordinates.py
python -B verify_newton.py
python -B export_cubic_inverse.py
python -B verify_exported_inverse.py
```

The last command passed for both seeds. The file `check_local.ps1` supplies the pinned dependency paths, writes only in the local `.checked` directory, waits for CPU headroom, and compiles one module at a time. See the checkpoint for which stages have passed Lean.

From the formal directory, the complete dependency order for the two cubic seeds is

```powershell
./check_local.ps1 -Module CubicRepair,OperatorLimit,CubicSeedBridge,CubicNormal,CubicPolyCheck,CubicBasis,CubicSeedCoordinates,CubicMatrix,CubicAssembly,CubicRowsEven,CubicFalling,CubicEarly,CubicNewton,CubicCoordinates,CubicRepairStep,CubicRealization,RepairConsecutiveData,RepairGappedData,RepairConsecutiveBlock0,RepairConsecutiveBlock1,RepairConsecutiveBlock2,RepairGappedBlock0,RepairGappedBlock1,RepairGappedBlock2,RepairConsecutive,RepairGapped,CubicEndpoints
```

The declaration `CubicRealization.Lift` retains the three fixed layers, the full row equation, and both falling-factorial expansions. `CubicEndpoints.regular_pair` is the fully instantiated theorem.

First integration pass on 5 December. Both centered seed families and the seven-node interpolation lemma compiled. The revised `CubicMatrix.of_table` compiled after rewriting both nested finite sums under their binders. The first assembly pass checked the antidiagonal selection and exposed an omitted proof-only parameter and a natural/integer index inference error. Both were corrected in the source; the next assembly pass must confirm the whole file.

The first normal-coordinate pass discharged all twelve seed-to-normal expansions, and identified two finite-sum unfolding failures and a 200,000-heartbeat limit in the degree-seven Newton identity. The generator now separates fixed early expansions, polynomial identities and their application. The degree-seven identity has a larger local heartbeat budget. Its proof still requires a successful replay. The even-row proof also exposed the orientation of one transposed finite sum; the source now swaps the first product.

Second assembly pass. The antidiagonal formula for bracket coefficients and the stabilization bound passed their tactic checks. The compiler isolated two remaining interface errors in the signed-shift simplification and in inference of the assembled coefficient family. Their arguments are now explicit. Both reduced data modules compiled, including the global denominator inequalities.

The first concrete repair-action pass accepted the centered single-block formula, the matrix-times-vector calculation at the seven nodes, and interpolation to every rational argument. The remaining errors were confined to spike indexing, explicit casts, and rewriting the inverse coordinate change. Those arguments were replaced by typed equalities in `CubicRepairStep.lean`. They still require replay.

Newton read-back passed for all 36 literal coefficient polynomials through degree seven. At fixed degree k both sides have degree at most k in the monomial exponent n; the k+1 exact evaluations in Q[s] establish the bivariate identity. This independent replay covers the timed-out degree-seven Lean test.

The limit theorem uses classical choice for an admissible continuation. Its endpoint specifies the fixed prefix, the leading coefficients, and the action on all formal inputs. A growth bound for a particular choice of repairs needs the extra estimates in the hand proof; growth is absent from the Lean endpoint.

The next single-job run compiled `CubicAssembly.scalar_action` and `CubicRepairStep.solve_all`. Each axiom report listed exactly `propext`, `Classical.choice`, and `Quot.sound`. This closes the general actual-matrix repair and the shift-to-normal limit, with the table identities as the arithmetic input.

The generic combined theorem `CubicRealization.regular_pair` passed with the three standard axioms. Arithmetic blocks were separated to preserve completed checks. The consecutive table has 120 nonzero numerators with 3,259 listed coefficients (at most 85 decimal digits). The gapped table has 120 with 3,739 coefficients (at most 91 digits). The kernel-only check of the first 49 identities started at 93% measured CPU with `lean -j 1`.

The first consecutive block completed in 116 seconds of wall time, with all 49 identities accepted by kernel reduction. The second started at 77% measured CPU.
The second consecutive block completed in 128 seconds. The third started at 90% measured CPU.
All three consecutive blocks compiled. The first gapped block started at 54% measured CPU.
The first gapped block passed kernel reduction. The second started at 25% measured CPU.
The second gapped block passed kernel reduction. The final 49 identities started at 93% measured CPU.
The final gapped block completed. All six block modules have compiled, covering 294 parameter-polynomial identities by kernel reduction.

Final integrity check. All 27 local Lean modules in the endpoint dependency closure had current compiled objects, including the six arithmetic blocks. All 40 proof and replay links in the checkpoint and its three notes resolved, including section anchors. The independent read-backs again verified every one of the 294 inverse identities and all 36 Newton coefficient polynomials.

Coordinator replay, 5 December 2026. Recompiled CubicEndpoints.lean against the existing compiled dependency closure with the pinned compiler using one job. Exit 0. Both shape cases are covered by regular_pair. Its printed axioms were propext, Classical.choice and Quot.sound. This replay reused the six compiled arithmetic blocks.
