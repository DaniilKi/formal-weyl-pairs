# No polynomial scalar-commutator pair of differential orders 16 and 12

**Theorem.** For \(P,Q\in\mathbb C[t][\partial_t]\) of exact differential orders \(16,12\), respectively, \([P,Q]\) cannot be a nonzero constant. Normalize such a constant by rescaling one operator. The proof uses the project's local gcd-four theorem and its global exceptional-branch exclusion. Both dependencies and this synthesis are hand proofs.

### Leading coefficient

The order-27 commutator identity gives \(p_{16}=a g^4,\ q_{12}=b g^3\) with nonzero constants and monic polynomial \(g\), by logarithmic differentiation and unique factorization. At each root of \(g\), translate the root to zero and use the [local gcd-four classification](GCD_TWO_EDGE_TRACE.md). The only possible multiplicities in \(g\) are \(1,2,12\). The [exceptional polynomial theorem](QUARTIC_POLYNOMIAL_EXCLUSION.md) removes multiplicity 12 at any point, regardless of the other roots.

Write \(D=\deg g\), and let \(s\) count its distinct roots. If \(s\ge2\), the [global residue equation](GENERAL_LEADING_COEFFICIENT.md) gives a polynomial \(A\) vanishing at all those roots, with \(A'-(g'/4g)A=1\). Since \(\deg A\ge s\ge2\), comparison at infinity forces \(\deg A=D/4\). But \(D\le2s\), a contradiction. Thus \(D=0,1,2\), and after translation \(g=t^D\), including the constant case.

### From differential orders to total degrees

Give \(t,\partial_t\) weights \(1,h\). A polynomial shift of the derivative changes \(p_{15}\) by \(16p_{16}\) times the shift polynomial. Divide with remainder to achieve \(\deg p_{15}<4D\), meaning \(p_{15}=0\) if \(D=0\). The shift preserves the scalar bracket and both leading coefficients.

For large \(h\) the unique top term of \(P\) is \(a t^{4D}\xi^{16}\). Suppose there is a first tie as \(h\) decreases at a rational \(h>1\). Its symbol is \(t^W f(Y)\), where \(W=4D+16h\), \(Y=t^{-h}\xi\), and \(f\) has degree 16 with at least two terms. Apply Guccione–Guccione–Valqui, Theorem 4.1(4), to the primitive integer weights proportional to \((1,h)\). The positive weight and scalar-partner hypotheses hold. There is a polynomial homogeneous symbol \(H\) of weight \(1+h\) whose Poisson bracket with the symbol of \(P\) equals that symbol, up to sign. [Published theorem, page 16](https://arxiv.org/pdf/1111.6100)

Write \(H=t^{1+h}B(Y)\). Polynomiality and \(2h>1+h\) give \(\deg B\le1\). Differentiating the two symbols gives
\[
 (1+h)f'B-W fB'=\pm f .
\]
Hence at every root of \(f\), the simple pole of \(f'/f\) forces \(B\) to vanish. The equation excludes \(B=0\). Thus \(f=a(Y-c)^{16}\), with \(c\ne0\) because there is a tie. The nonzero coefficient of \(Y^{15}\) would require a term of degree \(4D+h\) in \(p_{15}\), impossible. There are no ties for \(h>1\).

For generic \(h>1\), let \(t^i\xi^j\) be the top monomial of \(Q\). Its bracket with the top monomial of \(P\) must vanish at the first possible weight, since that weight is at least \(7D+28h-(1+h)>0\). Thus \(16i=4Dj\). Along this ray the weight increases with \(j\), and \(Q\) already contains \(t^{3D}\xi^{12}\) at maximal order. It follows that the two weighted degrees are \(4D+16h\) and \(3D+12h\). Taking \(h\downarrow1\) gives the exact total degrees \(4(D+4)\) and \(3(D+4)\). A tie at \(h=1\) does not affect either degree.

### Final contradiction

Use the [degree-preserving passage to a complex plane Keller pair](QUARTIC_POLYNOMIAL_EXCLUSION.md#1-two-faces-that-survive-passage-to-the-centre), here requiring only the two total degrees. The three plane degree pairs would be \((16,12),(20,15),(24,18)\). Their gcds are 4, 5 and 6. The plane gcd theorem forces each Keller map with these degrees to be an automorphism, since a counterexample requires gcd at least 16. The total degrees of a plane polynomial automorphism divide one another, whereas none of these three pairs has that property. This gives the contradiction in each case. [Plane gcd theorem](https://arxiv.org/abs/1401.1784)

The exclusions quantify over every polynomial coefficient, without an imposed degree cutoff. Regular formal operators have a different coefficient ring. The exceptional formal existence question remains open.

## A consequence across differential orders

Let the orders be \(ad,bd\) with \(a,b>1\) coprime and let the leading coefficients be scalar multiples of \(g^a,g^b\), where \(D=\deg g\). A necessary condition is \(d+D\ge16\).

Indeed the same derivative shift puts the next coefficient of \(P\) below degree \(aD\). In the first-tie proof replace \(16,4D\) by \(ad,aD\). The homogeneous auxiliary polynomial still has degree at most one in \(Y\) for \(h>1\), so the identical pole argument forbids a tie. The generic leading monomial of \(Q\) lies on the ray through \((aD,ad)\) and has endpoint \((bD,bd)\). The first possible commutator weight is positive because \((a+b)(D+dh)>1+h\). Consequently the total degrees after this single polynomial shift are \(a(d+D), b(d+D)\). Centre transfer gives those exact plane degrees. Neither divides the other, so the plane gcd bound gives the claim.

If all root multiplicities of \(g\) are at most \(d-2\), then \(D\le d-2\). Indeed if there are \(s\ge2\) distinct roots the residue equation gives \(D/d=\deg A\ge s\), whereas \(D\le(d-2)s\). For at most one root the bound is immediate. Thus for \(2\le d\le8\) this entire class is excluded, since \(2d-2<16\). The [finite exceptional-line theorem](GCD_TWO_EDGE_TRACE.md#a-finite-exceptional-set-of-order-ratio-lines-for-each-gcd) gives this multiplicity hypothesis away from finitely many affine lines in the reduced order plane for each such \(d\). For \(d=3\) the local slope classification gives it everywhere. In particular this closes the polynomial constant-leading case at (6,9) as well. The result uses the published bound and the project's hand proofs; historical priority is unassessed.
