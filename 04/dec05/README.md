# Rational formal-pair endpoint

With elan and Git installed, run `lake build CubicEndpoints` in this folder. The manifest pins the dependencies; the first build requires them locally or via their listed Git remotes. The file kernel-receipt.txt records the owning workspace build. CubicEndpoints.regular_pair covers both shapes, all rational series inputs and the stated leading coefficients. It does not assert polynomiality or analytic convergence.

The companion hand arguments are global-face-proof.md, global-gcd-three.md and local-cubic-obstruction.md. The copies retain the original workspace-relative citations. In the research workspace the originals are under research/astra-dec05/global-gcd3 and research/astra-dec05/referee, respectively.

For a separate arithmetic read-back install python-flint and SymPy, then run `python -B verify_exported_inverse.py` here. The program reads the two Lean data tables and checks all 294 identities. The three hand-proof files link to the included local reduction and the referee replays. Some historical references lead to the larger research workspace.
