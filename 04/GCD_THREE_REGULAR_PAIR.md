# A regular formal pair of orders six and nine with vanishing leading coefficients

**Polynomiality update.** The [global obstruction](GCD_THREE_POLYNOMIAL_OBSTRUCTION.md) proves that neither formal construction can have both operators polynomial. It applies to every order-(6,9) scalar-commutator pair with a leading zero.

## Theorem

There exist \(P,Q\in\mathbb Q[[t]][\partial_t]\) of orders six and nine such that \([P,Q]=1\), with leading coefficients \(t^2\) and a nonzero rational multiple of \(t^3\), respectively. There are constructions at both adjoint-symmetric indicial endpoints below. Thus the unrestricted local assertion that both leading coefficients of a regular scalar pair must be units is false, already at order gcd three. The coefficients produced by the proof are formal power series. Polynomiality and a rank-one Weyl counterexample do not follow.

The proof is an exact finite arithmetic certificate followed by an induction. The induction constructs compatible coefficients at every distance. The finite arithmetic uses rational operations and polynomial degree bounds.

## Shift calculus and symmetry

Write \(E=t\partial_t\). A term \(t^s f(E)\) sends \(t^n\) to \(f(n)t^{n+s}\). Denote its coefficient in a commutator with \(t^u g(E)\) by
\[
D_{s,u}(f,g)(X)=f(X+u)g(X)-g(X+s)f(X).
\]
The formal adjoint takes \(t\) to \(t\), \(\partial_t\) to \(-\partial_t\), and reverses products. On a shift coefficient it sends \(f(X)\) to \(f(-1-s-X)\). Thus a self-adjoint coefficient is even in \(2X+1+s\), and a skew-adjoint coefficient is odd in that variable.

Take \(P\) self-adjoint and \(Q\) skew-adjoint. Call their terms of shifts \(r-4\) and \(r-6\) distance \(r\). Keep only distances divisible by five. A pair of distances \(i,j\) contributes to commutator distance \(i+j\), of shift \(i+j-10\). At distance zero \(P,Q\) have orders \(6,9\); at all positive distances we use orders at most \(4,7\). The commutator is self-adjoint. At every positive distance its coefficient has degree at most 12: the maximum order is \(6+7-1=4+9-1=12\). It is therefore determined by its seven values at \(y=0,\ldots,6\), where \(y=2X+1+(r-10)\), since these give distinct \(y^2\).

## Starting operators through distance 20

Use either of the two following endpoints. The table gives the extra roots after the compulsory ones of \(P_0\) and \(Q_0\), namely \((X)_4\) and \((X)_6\).

| Shape | \(\eta\) | Extra roots for \(P_0\) | Extra roots for \(Q_0\) | Initial scalar \(\lambda\) |
|---|---:|---|---|---:|
| Consecutive | \(1/2\) | \(\eta,\eta+2\) | \(\eta,\eta+2,\eta+4\) | \(-351/56\) |
| Gapped | \(-3/2\) | \(\eta,\eta+6\) | \(\eta,\eta+4,\eta+8\) | \(-6831/56\) |

The [seed recurrence](check_cubic_symmetric.py) gives rational polynomial operators through distance 20 using its parameter \(z=0\). For clarity, it first constructs self-adjoint \(P,V\) of orders \(6,4\) and puts \(Q=[P,V]/2\), discarding distances greater than 20. The initial monic polynomial \(A\) of \(P\) has the listed roots. The initial shift \(-2\) coefficient of \(V\) is \((X)_2(X-1/2)^2/2\) in the consecutive case and \((X)_2(X+3/2)(X-5/2)/2\) in the gapped case. At distance five the two free coefficients of \(V\) in the symmetric basis are \(1,0\). The program solves rational linear equations for the remaining seed coefficients. No symbolic assumption about solvability at higher distances is used.

Three finite facts are needed: the seed bracket is \(\lambda\) through distance 20, the leading coefficients are exactly \(t^2,t^3\), and all seed coefficients are regular. The [independent product check](check_cubic_regular_pair.py) reconstructs the operators in ordinary \(t^i\partial^j\) notation, checks nonnegative \(i\), and verifies these facts by the Leibniz product formula. This also fixes the normalization and sign of the scalar.

## The three successive distances used for a repair

For a correction at distance \(r\ge15\) use seven coordinates. The three \(P\)-directions are the powers \(0,2,4\) of \(2X+1+r-4\); the four \(Q\)-directions are the powers \(1,3,5,7\) of \(2X+1+r-6\). Let \(B(r,k)\) be the \(7\times7\) matrix giving the change in output at distance \(r+k\) from the correction paired with fixed seed distance \(k\). Its columns are the seven evaluations of \(D_{r-4,k-6}(F,Q_k)\) or \(D_{k-4,r-6}(P_k,G)\), as appropriate. Only \(k=0,5,10\) is used. Write \(M_r=B(r,0)\); a subscript \(6\) on rows or columns below means the first six in the stated order.

For each endpoint the following four identities/inequalities hold for **every** \(r=15+5n,\ n\ge0\).

1. The leading \(6\times6\) minor of \(M_r\) is nonzero.
2. \(\det M_r=0\).
3. The following \(13\times13\) determinant vanishes:
\[
\det\begin{pmatrix}
 M_r[6,:]&0\\
 B(r,5)&M_{r+5}[:,6]
\end{pmatrix}=0.
\]
4. The following \(19\times19\) determinant is nonzero:
\[
\det\begin{pmatrix}
 M_r[6,:]&0&0\\
 B(r,5)[6,:]&M_{r+5}[6,6]&0\\
 B(r,10)&B(r+5,5)[:,6]&M_{r+10}[:,6]
\end{pmatrix}\ne0.
\]

**Why finitely many rational calculations certify all \(n\).** At evaluation node \(y\), put \(X=(y+9-r-k)/2\). The arguments of the centered correction powers are then independent of \(r\). An entry in a \(P\)-column has degree at most nine in \(r\) from \(Q_k\), and a \(Q\)-column entry has degree at most six from \(P_k\). This bounds the degrees of the four determinants by \(45,51,96,141\), also after substituting \(r=15+5n\). The [all-orders certificate](check_cubic_all_orders.py) evaluates each polynomial at \(n=0\) through its degree bound using exact rational determinants. Its forward differences give all coefficients in the basis \(\binom{n}{j}\). For both endpoints the second and third determinants have every coefficient zero. The first and fourth have degrees 30 and 77, strictly positive constant coefficients, and every other coefficient nonnegative. Since \(\binom{n}{j}\ge0\) for integers \(n\ge0\), the required nonvanishing follows for the entire progression.

## Induction and formal limit

Suppose the coefficients give the required commutator through distance \(R-5\), where \(R\ge25\) is a multiple of five. Start with \(R=25\) and put \(r=R-10\). Alter all seven coordinates at \(r\), the first six at \(r+5\), and the first six at \(R\). Terms before \(r\) are unchanged. No two alterations interact through \(R\), since \(2r>R\), and all other interactions through \(R\) use only the permanent seed distances \(0,5,10\).

Use determinant 4 to solve for the 19 alterations, requiring zero change in the first six rows at \(r,r+5\) and cancellation of the entire residual at \(R\). The seventh row at \(r\) also stays fixed by facts 1–2. At \(r+5\) the relevant 13-column matrix in fact 3 has rank exactly 12: its first twelve rows are independent by the two invertible leading minors from fact 1. Thus zero change in those twelve forces zero change in its last row as well. No intervening distances outside the multiples of five can occur. This completes the induction.

Each coefficient at a fixed distance is altered in at most three successive repairs. Their stabilized values define formal operators: the differential orders stay bounded, and the coefficient valuations of added terms tend to infinity with \(r\). Each commutator row depends on finitely many distances and is preserved by all sufficiently late repairs. Therefore \([P,Q]=\lambda\) exactly. Replacing \(Q\) by \(Q/\lambda\) proves the theorem. This is a formal construction; it requires no analytic convergence.

## Recovering an exact order-four solution of the double equation

Use the pair before dividing \(Q\) by \(\lambda\), and set \(V_{\rm exact}=Q^2-P^3\). Now \([P,V_{\rm exact}]=2\lambda Q\). Its candidate shifts begin at \(-12,-7,-2\) and then increase by five. The shift \(-12\) cancels by \(Q_0^2=P_0^3\), directly from the listed roots with their translates. At \(-7\), a surviving coefficient \(f\) would have to commute in lowest shift with \(P_0\); comparison of the next-to-leading term requires \(4\deg f=6\cdot7\), impossible. Shift \(-2\) must survive to produce the \(-6\) term of \(2\lambda Q\). Its polynomial has degree four and leading coefficient \(\lambda/2\): for degree \(j\), the top multiplier in its bracket with \(P_0\) is \(4j-12\), and the right side has degree nine with leading coefficient \(2\lambda\).

If \(V_{\rm exact}\) had differential order \(n>4\) with leading coefficient \(w\), the order-\(n+5\) coefficient of its bracket with \(P\) would vanish. This gives \(6t^2w'-2ntw=0\), forcing valuation \(n/3\). The resulting shift \(-2n/3<-2\) is impossible. Hence \(V_{\rm exact}\) has order four, and dividing it by \(\lambda^2\) gives \([P,[P,V_{\rm exact}/\lambda^2]]=2\) over the rationals. If the particular monic normalization of the earlier equivalence is desired, choose \(\alpha^{10}\lambda=1\), substitute \((t,\partial_t)\mapsto(\alpha t,\alpha^{-1}\partial_t)\), and multiply the two original operators by \(\alpha^4,\alpha^6\), respectively. Their bracket is then one with leading coefficients exactly \(t^2,t^3\), and their square-minus-cube gives the order-four operator with leading term \(t^2\partial_t^4/2\).

## Reproduction and scope

From this directory, run the following with Python and SymPy:

1. \(\texttt{python -B check_cubic_all_orders.py}\) checks the four polynomial determinant statements, including the degree bounds used for interpolation as justified above.
2. \(\texttt{python -B check_cubic_regular_pair.py}\) checks both seeds and successive actual repairs through distance 45 by direct differential multiplication. Its \(\texttt{verify_lifts}\) function returns finite rational approximants to any requested multiple-of-five distance at least 25.

The finite examples serve as independent implementation checks; the determinant certificate and induction give the all-orders statement. The [earlier gcd-three exclusions](GCD_THREE_LOW_ROWS.md) concern different parameters or restricted early choices. The gcd-two and homogeneous-centralizer results remain compatible with this construction. The separate rank-two Weyl theorem uses polynomial operators and a different proof.

### Why the symmetric endpoints were tried

An additional [finite exclusion certificate](check_cubic_double.py) tests the double equation with all lower coefficients free. Normalize the top coefficient of \(P\) to \(t^2\): for an initial \(p_6=t^2(1+O(t))\), solve \(p_6(t)f'(t)^6=f(t)^2\) by integrating \((f^{2/3})'=(2/3)p_6^{-1/6}\), with \(f=t+O(t^2)\). Conjugation by a regular unit then removes terms of degree two and higher in the order-five coefficient, using the change \(6t^2h'\) from a gauge \(\exp(h)\). These operations preserve the endpoint. The forced order-four coefficient of \(V\) is now \(t^2/2\). Its order-three coefficient is a constant multiple of \(t\): the higher Taylor monomial \(t^j\) contributes a factor \((6j-6)(6j-10)\) in the order-thirteen row and the already fixed higher coefficients are homogeneous. Thus every positive-distance \(P,V\) correction has degree at most four and two, respectively. No adjoint hypothesis is imposed in this exclusion.

At \(\eta=1/3\), both the gapped shape and the consecutive shape with \(c=0\) in \(V_0=W(E/2+c)\) fail. The program solves all linear pivots through distance ten and keeps every nonpivot as a polynomial variable. It multiplies residual equations by monomials to weight ten and constructs a rational linear combination equal to a nonzero constant. The ranks without and with the constant column are \(16,17\) for the gapped shape and \(24,25\) for the specified consecutive shape. Consequently all higher choices are excluded at those inputs. The special half-integer endpoints of the theorem escape these contradictions.

## One unknown on the symmetric five-shift branch (3 December 2026)

Normalize both leading constants to one, leaving the bracket scalar free. For either endpoint any partner within the stated symmetry must equal
\[
 Q=(P^{3/2})_+ .
\]
Here the plus sign discards negative differential orders. Work over the formal Laurent field in t. The square root S with leading term t times the third derivative is unique by descending order: the multiplier for each new coefficient is 2t. Under t going to a primitive fifth root times t, P has character 1 (characters are written additively modulo five) and S has character 3 by uniqueness. Thus the differential part of PS has character 4, as does Q. Its commutator with P has order at most four, because PS commutes with P and its omitted tail has order at most minus one. The difference of the two proposed partners has order j below nine and bracket of order at most four. Its leading coefficient w would satisfy 6t²w' = 2jtw, so w is a constant times t to the power j/3. Integral Laurent exponents require j = 0, 3, or 6. Their leading shifts are 0, -2, or -4, none congruent to 4 modulo five. This proves uniqueness. The argument uses the five-shift restriction; adjoint symmetry is unnecessary for uniqueness.

Consequently the entire remaining condition on P is that its forced partner be regular and the computed bracket be a nonzero scalar. For polynomial P the square-root calculation uses only Laurent polynomials, so regularity makes the partner polynomial automatically. Only square-root orders three down through minus six are needed, regardless of coefficient degrees. The known infinite formal solutions pass the equation exactly. A polynomial solution with these endpoints would omit the derivative by the existing iterated-commutator criterion.

The [exact seed test](check_cubic_forced_partner.py) takes P alone from each distance-20 polynomial seed. Both forced partners are polynomial, agree with the recorded Q through shift 14, and reproduce its nonzero scalar at shift zero. For each, the first additional nonzero commutator term occurs at shift 15 (distance 25). Thus neither stored P already works, even if one allows every higher partner coefficient of the specified symmetry to change. Subsequent work excludes every finite correction in this branch by the [single-generator obstruction](LOWEST_SHIFT_CENTRE_LINE.md) and excludes arbitrary shifts at orders (6,9) with a leading zero by the [infinity argument](GCD_THREE_POLYNOMIAL_OBSTRUCTION.md).

## Finite Gevrey order of the two formal pairs

For either constructed pair, each scalar coefficient series \(f(t)=\sum f_Nt^N\) satisfies
\[
 |f_N|\le C A^N(N!)^{15}
\]
for constants \(C,A>0\). Here Gevrey order refers to the exponent on the factorial of the Taylor coefficient index. This is an upper bound for the specified construction. Convergence and optimal growth remain open.

**Size of a repair.** Number steps by \(n=R/5\ge5\), and let \(U_n\) be the vector of 19 corrections inserted at distances \(5(n-2),5(n-1),5n\), in the centered bases used above. The construction is identical to the preceding one. Its matrix has nine columns of polynomial degree at most nine in \(n\) and ten of degree at most six. Each cofactor has degree at most \(141-6=135\). The determinant has certified degree 77 and is nonzero at every step. The maximum row sum of the inverse is therefore \(O(n^{58})\), increasing the constant for any initial steps.

**Residual before correction.** At a fixed evaluation node, each bracket term is a product of two shift polynomials evaluated at arguments of size \(O(n)\). A seed polynomial has degree at most six on the first side and nine on the second. A correction has respective degrees at most four and seven. Thus each product is bounded by a constant times \((1+n)^{15}\) times the product of the input coordinate norms, using 1 for a fixed seed. There are \(O(n)\) products: distances sum to \(5n\), and at most three earlier repairs contribute at each distance. For \(n>8\) there is no seed-only term. A term with one repair \(i\) has \(5\le i<n\). Two earlier repairs \(i,j\) contributing to this residual satisfy \(i+j\le n+4\), since their contributions have distances at least \(5(i-2),5(j-2)\).

**Factorial majorant.** Put \(l=n-4\). Inductively bound \(\|U_i\|\le B^{i-4}((i-4)!)^{75}\), \(B\ge1\). A single earlier index costs at most \(B^l((l-1)!)^{75}\). For two earlier indices the positive integers \(i-4,j-4\) sum to at most \(l\); their factorial product is at most \((l-1)!\), by the binomial formula. The same bound therefore holds for a two-input term. Multiplying by the evaluation, counting and inverse-matrix bounds gives
\[
 \|U_n\|\le K(1+n)^{74} B^l((l-1)!)^{75}.
\]
Since \(K(1+n)^{74}\le l^{75}\) eventually, the induction closes after choosing \(B\) to cover finitely many initial steps. The threshold is independent of \(B\).

**Conversion to Taylor coefficients.** A coefficient at distance \(5s\) is a sum of at most three repairs with \(n=s,s+1,s+2\), plus the finite seed. Conversion from the bounded-degree centered basis to falling factorials costs only a fixed polynomial in \(1+s\). At differential index \(j\), the Taylor exponent is \(N=5s-4+j\) or \(5s-6+j\), with \(j\le9\). The inequality \((s!)^5\le(5s)!\) and the bounded difference between \(N\) and \(5s\) yield the displayed order 15 after absorbing fixed polynomials in an exponential. Scaling the second operator by its fixed nonzero scalar preserves the estimate. The proof uses the previously certified determinant degree and gives no positive lower bound on coefficient growth.
