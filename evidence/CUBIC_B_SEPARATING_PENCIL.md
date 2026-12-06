# A determinant formula for the unshifted coefficient \(b\)

For either recorded analytic seed set \(a_i=E^ia,\ E=t\,d/dt,\ L=\lambda t^{10}\), where the monic commutator is \(\lambda=-351/56\) or \(-6831/56\). The construction below specifies two multiplication matrices \(T,X\) over \(k_9=\mathbb Q(t,a_0,\ldots,a_9)\) using only those inputs. On the actual germ it gives

\[
 \boxed{\displaystyle b=
 \frac{\operatorname{tr}\!\left(X\,\operatorname{adj}(a_{10}I-T)\right)}
 {t^2\chi'(a_{10})}},\qquad \chi(Z)=\det(ZI-T),\quad \chi'(a_{10})\ne0 .
\]

The matrices need no input value of \(b,c\), or any of their derivatives. The polynomial generators and the small chart determinants were computed on both seeds. The full multiplication matrices and the expanded numerator and denominator on the two actual fibres have not been computed. [Exact equation generator](cubic_b_equations.py) · [Matrix and adjugate routines](cubic_b_norm.py)

## Thirteen polynomials and a constant coefficient

Use the twelve coordinates \(x=(b_0,\ldots,b_7,c_0,\ldots,c_3)\), with \(b_i=E^i(t^2 b), c_i=E^i(t^4c)\) on solutions. Let \(S_h\) be Euler row \(h\) of \(t^{12}(Q^2-P^3)\), subtracting \(L/2\) at \(h=4\). Construct \(Q=(P^{3/2})_+\) by canceling the Euler orders 17 down to 9 in \(Q^2-P^3\) with degree-nine top fixed to one after the exterior shift. The binomial Ore rule in the equation generator performs these products in the polynomial ring over \(\mathbb Q\).

From \(S_8=0\) solve for \(c_4\), and from \(ES_8=0\) solve for \(c_5\). Both multipliers are \(21/16\). From \(E^2S_8=S_6=0\) solve for \(b_8,c_6\) with the [constant determinant \(1/64\)](CUBIC_A_FINITE_COMPANION.md#explicit-elimination-with-a-fixed). This defines the polynomial vector field \(\Delta\) with \(\Delta b_7=b_8,\Delta c_3=c_4\), shift by one on earlier coordinates and input jets, and \(\Delta L=10L\). The generator verifies \(\Delta c_4=c_5,\Delta c_5=c_6\). Substituting \(b_8,\ldots,b_{10},c_4,\ldots,c_8\) into \(S_4\) gives \(H_0\). Set \(H_i=\Delta^i H_0\) through \(i=12\).

An exact polynomial identity reduces the input order. \(H_0,\ldots,H_{11}\) involve only \(a_0,\ldots,a_9\), and

\[
 \partial_{a_{10}}H_{12}=-(H_0+L/2)/4 .
\]

No higher \(a\)-jet occurs. Write \(N=8H_{12}|_{a_{10}=0}\). On \(H_0=0\), the last residual is \((N-L a_{10})/8\). The twelve equation sizes in sparse monomials are \(388,546,803,1119,1575,2168,2984,4029,5491,7356,9874,13141\). The pencil numerator \(N\) has 17,435 terms. These identities are checked before any specialization.

## The actual minors

Put \(J=\det(\partial H_i/\partial x_j)_{0\le i,j<12}\), in the coordinate and row order above. The leading term of \(J\) on each germ is

| Seed | Leading term |
|---|---|
| Consecutive | \(t^{95}\,467747959048540285890839311479375/17392749966727571308544\) |
| Gapped | \(-t^{80}\,13847532252694853069194041602977496775/28975843343152971776\) |

One calculation differentiates the twelve explicit polynomials. Another takes the Schur complement of the thirty eliminated jets in the 42-column fractional-root matrix. They give the same signed leading units. Repaired input layers through 20 suffice because the successive pivot ranks in \(t^5\) are \((0,6,5,1)\) and \((3,2,7)\). The direct replay also checks all twelve equations and \(N=L a_{10}\) on each prefix. Adding row \(H_{12}\) and column \(a_{10}\) gives a concrete 13-by-13 minor equal to \(-LJ/8\) on the chart, of orders 105 and 90. [Independent determinant calculations and controls](cubic_b_separation.py)

## Why the pencil separates the value of \(b\)

Define the finite algebra

\[
 A=k_9[x,y]/(H_0,\ldots,H_{11},\,yJ-1).
\]

Every geometric point is simple and isolated by its invertible Jacobian. Hence \(A\) is a finite product of finite separable field extensions. The actual point survives by the displayed minors. The earlier weighted Bézout proof bounds \(\dim_{k_9}A\) by 123,816, since the twelve weights and variable budgets are unchanged. Direct monomial enumeration gives weighted degrees 14 through 25 in the twelve unknowns. The ordinary total degrees are \(3,3,4,4,4,4,5,5,5,5,6,6\), which give the weaker product bound 51,840,000. Let \(T\) multiply by \(N/L\) and \(X\) multiply by \(b_0\) in this ordinary finite algebra.

To prove that the eigenvalue \(a_{10}\) is simple, extend scalars to \(K=\mathbb C(t)\langle a\rangle\) and place any geometric point above that eigenvalue in the algebraic closure of \(\mathbb C((t))\). Extend \(E\) to its finite algebraic coordinates. Differentiating \(H_i(x)=0\) by this derivation and comparing with \(\Delta H_i\) gives

\[
  0=H_{i+1}(x)+\sum_j (\partial_{x_j} H_i)(x)
                  \big(E x_j-(\Delta x_j)(x)\big),\qquad 0\le i\le11 .
\]

The first eleven successor rows vanish by definition of \(A\). The twelfth vanishes since \(N/L=a_{10}\). Invertibility of \(J\) now forces all twelve coordinates to follow the polynomial vector field. Thus \(S_8=S_6=S_4=0\) hold as differential identities.

These are sufficient physical identities. The positive-part construction gives \(\operatorname{ord}(Q^2-P^3)\le8\). Self-adjointness and the three rows give order four and leading coefficient \(\lambda t^2/2\). If \(C=[P,Q]\), then \([P,Q^2-P^3]=CQ+QC\). The left side has order at most nine, with order-nine coefficient \(2\lambda t^3\). Since \(Q\) has top \(t^3D^9\), the anticommutator forces \(C=\lambda\). Setting \(V=(Q^2-P^3)/\lambda\) gives both auxiliary brackets and the prescribed order-four divergence form.

The [reader's fixed-\(a\) branch calculation](../formal/CUBIC_A_ALONE_RECOVERY.md), with its [independent origin audit](../formal/CUBIC_A_ALONE_INDEPENDENT_AUDIT.md), applies here to **every** such geometric point. Its hypotheses are a Puiseux triple, the physical identities, the prescribed tops and scalar, and the fixed input \(a\). It first bounds the stripped coefficients, then exhausts the origin faces and resonances and rejects the reflected alternative at grade 15. None of these steps requires the point to have been an embedding of the original coefficient field. Consequently all points with the selected value of \(N/L\) coincide with the actual triple, including its twelve jet coordinates. Abstract field equality \(F=K\) alone would allow other physical solution components. Simplicity of \(A\) gives multiplicity one as well.

Over the algebraic closure the multiplication matrices are diagonal in the point basis. At the unique selected point, the corresponding entry of \(\operatorname{adj}(a_{10}I-T)\) is the product of \(a_{10}-T_i\) over all other points. This product equals \(\chi'(a_{10})\) and is nonzero. Every other diagonal entry vanishes. Taking the two traces gives the stated rational formula. Other eigenvalues may coincide with each other.

Replacing \(X\) by multiplication by \(c_0\) and \(t^2\) by \(t^4\) recovers \(c\). The pencil is defined over rational constants. Moreover \(\chi(a_{10})=0\) is separable at the selected root, so \(a_{11}=-(E_{\rm coeff}\chi)(a_{10})/\chi'(a_{10})\). Here \(E\) on coefficients takes \(k_9\) into \(k_9(a_{10})\). This proves differential closure and rational reconstruction of the whole triple over \(\mathbb Q(t)(a_0,\ldots,a_{10})\).

## Replay and computation boundary

From the repository root run

~~~powershell
python -B research/astra-dec05/modules/cubic_b_equations.py
python -B research/astra-dec05/modules/cubic_b_separation.py
python -B research/astra-dec05/modules/cubic_b_norm.py
~~~

The norm implementation forms standard monomials of the localized ideal, reduces multiplication by \(N/L,b_0\), and evaluates the adjugate numerator by a characteristic-polynomial recurrence. Its `cubic_pencil(t, lam, a_jets, domain)` accepts \(a_0,\ldots,a_9\) in an exact coefficient field. `norm_pair(T, X, Z)` returns the numerator and \(\chi'(Z)\). Substitute \(Z=a_{10}\) and divide by \(t^2\). A tested control removes a double point by the localization and reconstructs a nontrivial coordinate at one of two simple points. Another control has two distinct simple roots before differentiation and one after it. A collision makes the proposed denominator vanish as predicted.

For the actual symbolic computation use the field of the specialized input jets. A calculation with independent input indeterminates requires a separate specialization check. The unselected quotient dimension, characteristic polynomial and expanded rational expression have not been evaluated. The [direct selected quotient](CUBIC_SELECTED_FIBRE.md) now gives its reduced basis in actual germ coordinates. The executable generators, selected eigenvalue, separator, and denominator are fixed.

For a shorter direct calculation adjoin \(N/L-a_{10}\) to the localized ideal at the outset, now over \(k_9(a_{10})\). The proof of simplicity shows that this quotient has dimension exactly one. The ordinary normal form of \(b_0/t^2\) is the desired rational value. The routine `selected_b(t, lam, a_jets, domain)` implements this version and the selected-fibre reduction passes the two-point control with the additional doubled root.

There is also a terminating identity test in the specialized coefficient field, even if the relations among the first ten input jets are unknown. The [nine-row triangular construction](CUBIC_A_FINITE_COMPANION.md#a-finite-list-sufficient-for-rational-reconstruction) gives a finite rational presentation of a polynomial vector field whose actual solution includes these germs. Retain *all* low coordinates through weight nine. Their \(E\)-derivatives are given by shifts or the invertible weight-ten system. Only fixed rational functions of \(t\) occur as denominators. Adjoin their inverses to the polynomial coordinate ring, with the usual inverse derivative. This yields an effective finitely generated differential ring over \(\mathbb Q\) mapping to the seed Laurent germs; no defining ideal of the seed is needed.

To test a polynomial \(f\) on the seed, form the ascending ideals \((f,Ef,\ldots,E^n f)\) in this ring. Noetherianity and effective ideal membership eventually give \(E^m f=\sum_{i<m}r_i E^i f\). Along the seed this is a monic homogeneous linear identity whose coefficients have computable Laurent lower bounds and recursively available Taylor coefficients. Include the leading coefficient 1 and take the lowest occupied power \(t^\ell\) among the coefficients, so \(\ell\le0\). Reading only through grade zero suffices to determine it. The coefficient there gives a nonzero indicial polynomial \(I(s)\). Any nonzero \(f\) must have leading integer exponent among its roots, since \(E(t^s)=s t^s\). Checking through the largest eligible integer root determines whether \(f=0\); if there is none the value is zero. Fractions reduce to numerator and denominator tests. This supplies a mathematical zero-test for the exact arithmetic required by the multiplication-matrix algorithm. Its cost on a full Gröbner calculation has not been measured. The toy equation \(Ey=m y,\ y=t^m\) has indicial root \(m\) at arbitrarily late order, illustrating why a predetermined short Taylor truncation is insufficient.
