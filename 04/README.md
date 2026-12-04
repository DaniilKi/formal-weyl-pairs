# Computations for formal Weyl pairs at orders (6,9) and (16,12)

The companion manuscript gives the current results. The longer proof notes in this directory retain the sequence of earlier finite approximations. For the final (16,12) proof, start at the section **An all-orders regular formal pair of orders 16 and 12** in **GCD_TWO_EDGE_TRACE.md**. For the elimination of arbitrary polynomial pairs start at **ORDER_16_12_POLYNOMIAL.md**, then **QUARTIC_POLYNOMIAL_EXCLUSION.md**.

## Reproduce selected arithmetic

Run the following in this directory. The checked environment used Python 3.12.10, SymPy 1.14.0 and python-flint 0.9.0.

~~~shell
python -B check_cubic_regular_pair.py
python -B check_cubic_all_orders.py
python -B check_quartic_last_trace_input.py
~~~

The direct differential products through distance 45 give scalars -351/56 and -6831/56 for the two rational endpoints before rescaling. Both endpoint determinant computations return degrees 30, zero polynomial, zero polynomial, and 77 in that order. The two nonzero determinants have positive nonzero Newton coefficients. The exceptional upper-face verifier checks three faces, four exact slopes and the rational factor identity. These three checks passed during preparation.

For the degree-24 seed bridge, decompress **quartic_212_certificate.cocoa5.gz** and run its contents in CoCoA 5. The script reconstructs the ideals, checks the graph condition and the six-dimensional quotient, and prints the exact slope and repair. **quartic_211_repair.txt.gz** records the characteristic-zero output. To check the uniform lower rows with variable background, create a fresh empty directory and pass its path to **check_quartic_three_input_delay.py** followed by **--vary**. These two larger computations are supplied as archived evidence and replayable input. They were not repeated during preparation.

The (16,12) induction and the exclusions over the complex polynomial ring require the mathematical arguments in the manuscript and supplementary proofs. **QuarticFormalLift.lean** contains its four auxiliary Lean lemmas. It imports Mathlib and can be checked in the pinned Lean environment distributed with the packet.
