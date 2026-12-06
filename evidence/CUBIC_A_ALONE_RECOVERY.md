# The single unshifted coefficient a generates the seed differential field

For **both** analytic (6,9) seeds, their entire coefficient differential field F equals `K=ℂ(t)⟨a⟩`. Thus also `F=ℂ(t)⟨p₄⟩=ℂ(t)⟨q₇⟩` in ordinary left-normal coordinates, since `p₄=a+6` and `q₇=(3/2)ta+r(t)`. The result is degree one, strengthening [the single-slot finiteness certificate](CUBIC_SINGLE_OBSERVABILITY.md). A compact differential rational formula is not extracted here.

### All possible origin branches and resonances

Take any K-embedding of the finite separable field F into the algebraic closure of `ℂ((t))`, extending the original embedding on K. It preserves differentiation. Its entire triple has a finite Puiseux grid. The [local zero analysis](CUBIC_ZERO_FRACTIONAL_POLE.md) gives bounded normalized Euler slots using only local Puiseux expansions and the three physical identities, and classifies every distance-zero triple. In `x=E−1/2` it gives `R=x³+p x+q/x`, `q=0` or `q=−16−4p`. Its order-six face is `R(x−2)R(x)`, order-nine face `R(x−4)R(x−2)R(x)`, and order-four face `xR(x)/2`. The terms are written with their exterior powers `t^(−4),t^(−6),t^(−2)` stripped. The `E⁴` coefficient of the order-six face determines p from the known a(0).

Here is how the [resonance replay](check_cubic_single_conjugates.py) proves exhaustion on **arbitrary** finite Puiseux grids. At the first unsupported positive exponent r, previous layers cannot produce the new exponent additively. The fixed a has no entry there. The ordinary `S₈,S₆,S₄` variations from `S=Q²−P³` then give the homogeneous 3-by-2 indicial matrix for `t²δb,t⁴δc` computed by the same Euler probe as in the [jet Jacobian proof](CUBIC_SINGLE_OBSERVABILITY.md). This matrix has polynomial entries of degree at most ten by the ordinary derivative loss. Factor the gcd of its maximal minors over ℚ to list all possible positive rational roots. If P has no new term, neither can Q by positive-part recovery. For a V-only perturbation `t^(r−2)v(E)` commuting with P₀, its leading commutator coefficient requires `6(r−2)+4deg v=0`. The polynomial v is centered even with degree zero or two, so add `r=2,2/3` to the screen. At each candidate compute the kernel in the eight centered slots with a fixed, using all three commutator equations. This yields the following table; every listed kernel has dimension one.

| Seed | p | q | Positive first free grades |
|---|---:|---:|---|
| Consecutive actual | −1/4 | 0 | 2, 3, 4, 5 |
| Consecutive alternative | −1/4 | −15 | 2 |
| Gapped actual | −17/4 | 1 | 2, 3, 5 |
| Gapped alternative | −17/4 | 0 | 2, 4 |

In particular there are no noninteger first exponents. Applying the same argument to a first noninteger exponent after integer layers eliminates fractional Puiseux departures of the triple. Grade two in every line of the table is solely a scalar addition to V. It can be set to zero during all bracket calculations: V occurs only in commutators there, and ultimately its actual additive constant is fixed by `λV=Q²−P³`. This normalization loses no P,Q alternatives.

### The opposite q fails

Neither alternate branch can produce odd powers through grade 14: its free grades are even, the physical scalar enters at grade ten, and the known order-four coefficient of P has zero grade-five entry. At the first possible odd grade 15 the lower-product forcing is zero. The full nine-column commutator matrix, now allowing a to vary as well, has rank nine on both alternative faces; the whole grade must vanish. But the actual fourth-degree coefficients of the repaired Euler P row at 15 are `5504/8298241875` and `−1010316992/16994132439375` respectively, both nonzero. This excludes both alternatives irrespective of the free even layers.

### The actual q has a unique full lift with prescribed a

Use the centered basis for the three operators. At grade n solve the eight columns for the remaining unknowns after prescribing the fourth-degree P slot from the known input. Choose independent rows and columns over ℚ. At a resonant grade 3,4,5 choose the free coordinate to equal its actual value plus an indeterminate `d₃,d₄,d₅`, omitting grade four for the gapped seed. Retain every residual equation after solving the pivot system. The [exact nonlinear replay](check_cubic_single_conjugate_jets.py) convolves the already solved layers by the Euler multiplication law and takes the reduced Gröbner basis after each grade. It uses the **repaired** physical coefficients of the analytic seeds. It neither sets a free coordinate to its actual value nor assumes the conjugate has fivefold symmetry.

At grade ten the cumulative ideals are respectively `(d₃,d₄,d₅²+2d₅)` and `(d₃,d₅²+2d₅)`. Hence a second value `d₅=−2` genuinely survives this finite compatibility test, and remains through grade fourteen. At fifteen the ideals become `(d₃,d₄,d₅)` and `(d₃,d₅)`. Every embedding now agrees with the actual P,Q through this grade. A later first difference would solve the same homogeneous indicial equations, which have no rational root above five. Once P is fixed, both Q and V are fixed by their exact recovery formulas. Thus every algebraic embedding is the identity, proving `F=K`. This is a statement about these particular analytic seeds, not arbitrary solutions with the same leading operator orders.
