# Quartic proof and replay, 5 December 2026

From this directory run the pinned compiler with one job. The local wrapper reuses current objects and writes the compiler's axiom reports beside them.

```powershell
./check_local.ps1 -Module QuarticWindow,QuarticFace,QuarticFaceNormal,QuarticFaceEndpoint,QuarticColumns,QuarticMarkedFace,QuarticSignedFaces,QuarticSeedFace,QuarticTraceQuotient,QuarticTraceContinuation,QuarticTraceGrowth,QuarticOmitted,QuarticNormalizedWindow,QuarticPhysicalTrace,QuarticQuadraticProfile
python -B verify_quartic_faces.py
```

## Independent coefficient read-back

The Python replay reads the two actual terminal operators through deficit 20, checks distinct top keys, and checks both leading constants against the owning quadratic-field formulas in the recorded quartic embedding. The normalized coefficients read [1,4,6,4,1] at momenta 12 through 16 and [1,3,3,1] at momenta 9 through 12. Symbolic rational cancellation verifies the common slope factor. The archived exact responses at deficits 69,73,77,81 have relative observed-to-predicted ratios 1,1,1,1. The source compares two generalized-binomial evaluations only at nonresonant samples, and checks both vanish at three resonances. The all-index calculation is separately formalized. Replay · Owning face calculation

## Kernel check history

The initial normal-product test exposed unintended integer coefficient-field inference and an uncontrolled derivative rewrite. Explicit coefficient casts and a separate monomial product derivative lemma fixed both. The first trace cancellation test failed on a redundant unfolding step. Replacing it with two typed arithmetic equalities closed the proof. The single-job replay launched at 93% measured utilization and compiled finite normal response, the signed profile and its partner and the cross product, nonresonant quotient and sign. Their declaration reports contain only propext, Classical.choice and Quot.sound.

A later check found recursive rewriting of the momentum-16 coefficient into its own face and a large definitional reduction of restored words. The source replaces these steps with transitivity on the already-proved projection and a generic append lemma. In the continuation proof, all evaluation arguments must be explicitly embedded into the coefficient field. Verification status and the next dependency are listed in the current checkpoint.

The first omitted-row check verified the double root and the two formulas for a,b. Its top-slot calculation initially left polynomial coefficients of scalar multiples unexpanded. The revised proof expresses each of the four summands as a constant polynomial times the Euler derivative plus a constant polynomial times T. This gives the coefficient at every degree before selecting degree 27.

The fixed-prefix follow-up uses arbitrary characteristic and any d>0. It expresses the first layer of disagreement via the actual unshifted same-layer matrix, with inputs equal to the two d-th column differences. Under injectivity on the allowed pivot subspace and equal low-row responses, the adaptive repairs on backgrounds agreeing to depth h agree to depth D+h. Proof

The independent read-back also passed the rational linear bounds at seven indices through 1000. The numerator/denominator degree difference is one and their leading-coefficient ratio for the magnitude is (4/3)²⁶/4, checked symbolically. The derivation of the bounds for all indices uses the 26 individual factors. Derivation

The corrected maximum-weight proof compiled in the serial run launched at 76% utilization. QuarticMarkedFace.marked deduces both upper bounds from the raw support, normalization and low equations. It gives the signed momentum-16 coefficient and the complete partner face at every eligible layer.

The same run compiled the normalized free-column enumeration and the restored-word induction. For arbitrary restored-word length r the latter proves both the largest possible weight and its entire polynomial. Its particular word specializations supply the two seed faces under explicitly lower-weight additional terms.

The rational continuation also compiled. An arbitrary characteristic-zero coefficient field is permitted. The assumptions are an actual rational response p/q and the undivided physical trace identity at k=17+4n for every n≥0. They give a polynomial identity and the nonzero continued response at every index where q is nonzero, including resonances. The separate operator calculation which supplies that physical trace identity remains open in Lean.

The adaptive-prefix test reached the full induction after reducing the first differing layer to the selected ordinary matrix. Its residual proof errors concerned a positive-contraction sum and the equality of the zeroth layers. The final specializations also required explicit normalization of integer constants in the polynomial ring. A serial verification batch for these changes and the growth bounds was queued after the previous compiler exited. The host still reported 100% load across 16 logical processors at 16:09 local time.

At the 16:34 handoff the nine compiled module objects were each at least as recent as their sources. Their logs contained axiom reports and no proof placeholder or compiler errors. The 55 links in the current checkpoint and the two quartic notes resolved, including their anchors. The four-module supplementary replay was still waiting for processor headroom. Independent performance-counter samples at 16:16 showed 0.00% idle, and the 16:34 processor reading was 100% utilization.

## Fixed-root and finite-amplitude replay

On resumption, session 46605 was unavailable and its zero-byte growth log had no kernel receipt. No compiler or wrapper for those modules was running. The replacement serial job uses the optional low-priority mode with precompiled dependencies. It starts after measured positive headroom and launches each isolated Lean process at idle priority. The usual single-core headroom rule remains the default for ordinary builds. The first whole-core waiting wrapper was identified by its exact command and replaced before it launched a compiler.

```powershell
./check_local.ps1 -Module QuarticPhysicalTrace,QuarticSignedFaces,QuarticOmitted,QuarticNormalizedWindow,QuarticTraceGrowth -LowPriority
python -B check_quartic_fixed_trace.py
python -B check_quartic_tangent_matrix.py
python -B check_quartic_tangent_matrix.py --finite 85 89 101 129
python -B check_quartic_tangent_matrix.py --finite --extended-low 85 89 93 129
```

The rational symbol replay passed 19,845 monomial identities and 65 Laurent coefficients at each of 14 powers. The 810-column determinant divided by its degree-877 factor product is 191 modulo 1031 in all tested matrices. At inputs 85,89,97,297,305 the last tangent responses were 302,189,338,563,716 respectively. The latter two locations are beyond the archived input range. For finite amplitudes the shortened systems at 85,89,101,129 gave just 302a,189a,558a,8a, respectively, across the 99 omitted observations. The first finite-check attempt used an unavailable matrix-zero method; entrywise comparison repaired the check.

The independent expanded systems used all 853 unknowns, all 818 low rows and all omitted rows through relative 130. Their determinants at 85,89,93,129 were 939,763,585,853, respectively, with common normalized value 909. At each input D the first nonlinear input coefficient occurred at relative D and had amplitude degree two. The only surviving change among all ordinary rows was respectively 302a,189a,479a,8a at the last target. The shortened retained system had no quadratic input at D=129 because relative 129 lies after its last retained low layer 123. Both checks agree on the actual target.

Physical symbol proof · Rational matrix · Finite-amplitude construction

To test a different admissible background, the replay changed the three free entries at absolute layers 85,90,95 by 7,21,21 and verified its ordinary equations through 135. At D=85 and 97 the full finite polynomial calculation on this modified profile gave the same target slopes 302 and 338. Every other ordinary change vanished. Both solved inputs were quadratic at this place. Run `python -B check_quartic_tangent_matrix.py --finite --extended-low --shift-base 7 85 97`. These are checks at one finite place. The characteristic-zero bound and background hypotheses are in the hand proofs.

The rational face replay also verified y⁸ red_(2w−16)(y¹⁴(1+y)²)=2{y¹³(1+y)³,y¹⁰(1+y)²} symbolically with the indicated weights w,w−4. This removes the whole leading quadratic residual after the low solve and improves its full input support to relative ≥D−48. The 853-row tests include the final low corrections at offsets 124–130.

The new kernel batch launched at 97% measured CPU with one compiler. At idle scheduling priority the first module received about five seconds of CPU in four minutes. The worker then applied a Windows job limit of 2% total CPU to its own identified wrapper and compiler and used ordinary scheduling inside that cap. Other processes were untouched.

First physical-trace integration pass. The monomial reflection, fixed-root cyclic reduction, midpoint identity and leading commutator with the sixteenth root all had placeholder-free axiom reports. The finite-window trace theorem failed because its conditional remained under a local let. Its proof now reduces that let explicitly before splitting cases. The module needs a clean replay to certify all declarations together.

The compensated finite face specialization QuarticSignedFaces.aligned subsequently compiled with only propext, Classical.choice and Quot.sound. It applies to a finite change of arbitrary amplitude under the raw support, low-row and prescribed-coefficient hypotheses.

The serial job next compiled omitted-row recovery and the exact quadratic defect and fixed-prefix dependence. The first growth pass exposed an unexpanded second occurrence of the trace slope and an explicit-natural-cast mismatch. After correcting these and the finite-window trace reduction, a single-job run launched at measured 68% utilization and exited 0 for QuarticPhysicalTrace, QuarticQuadraticProfile and QuarticTraceGrowth. This checks finite-window cyclicity, fixed-root cyclic reduction, the commutator with the root under the stated symbol axioms, the finite midpoint identity, the quadratic partner profile, both coefficient extractions from actual rational binomial series, and both growth bounds. All printed declarations used only standard axioms. Trace receipt · Quadratic receipt · Growth receipt

The full coefficient replay `python -B check_quartic_tangent_matrix.py --finite --extended-low 85 113 117 121 125 129` verified the predicted low-only quadratic partner 737 modulo 1031 at all six inputs. At 113,117,121,125,129 the complete input first has a quadratic coefficient at relative D, all later lower free quadratic corrections vanish, and the last slopes are 672,957,171,600,8. The normalized determinant was 909 throughout.
