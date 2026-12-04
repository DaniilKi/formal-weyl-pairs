# Polynomial obstruction for orders six and nine

**Theorem.** In the complex polynomial Weyl algebra, a scalar-commutator pair of differential orders six and nine has constant leading coefficients (the scalar is assumed nonzero). In particular neither of the two [formal constructions](GCD_THREE_REGULAR_PAIR.md) can terminate. This theorem concerns a fixed order pair and uses the workspace local results cited below.

### From an arbitrary leading zero to a single double zero

Suppose the order-six leading coefficient has a zero. By the top commutator equation and unique factorization the two leading coefficients, after constant rescaling, are \(A^2,A^3\) with \(A\) polynomial. The [local slope theorem](GCD_TWO_EDGE_TRACE.md) at **each** complex zero gives valuation two for \(A^2\). Thus \(A\) is square-free. Choose one zero and apply the [corrected-difference theorem](GCD_THREE_LOW_ROWS.md) there. It constructs an order-four \(V\) by subtracting constant multiples of \(P^i Q^j\), \(2i+3j<6\), from \(Q^2-P^3\). Consequently \(V\) is polynomial globally. Local normalization of the leading constants can be effected by rescaling the operators, taking \(A\) to have derivative one at the chosen root. Differential order is unchanged by completion.

Writing \([P,Q]=\kappa\), replace \(Q\) by \([P,V]/(2\kappa)\). This changes it only by an affine polynomial in \(P\), since the subtractions involving \(Q\) have \(j=1,\ i\le1\). Divide \(V\) by \(\kappa\). Now \([P,V]=2Q\), and the new \(Q\) still has leading coefficient \(A^3\) and bracket \(\kappa\). If \(w\) is the leading coefficient of \(V\), the order-nine equation gives
\[
3A w'-4A'w=A^2 .
\]
At a simple root, evaluation gives \(w=0\); substituting \(w=A u\) and evaluating again gives \(u=0\) at every root. Therefore \(w=A^2 v\) with polynomial \(v\), and \(3A v'+2A'v=1\). Its left side has degree \(\deg A+\deg v-1\), because the top multiplier \(3\deg v+2\deg A\) is positive. Hence \(A\) is linear. Translate its zero to the origin and rescale \(P,Q,V\) by constants preserving \([P,V]=2Q\) to make their leading coefficients \(t^2,t^3,t^2/2\), respectively. For \(A=a t\) these rescalings are \(a^{-2},a^{-3},a^{-1}\).

### The first face at infinity

Use the polynomial Weyl automorphism \(\partial\mapsto\partial+f(t)\). It adds \(6t^2 f\) to the order-five coefficient of \(P\). Polynomial division lets us arrange that this coefficient has degree at most one.

Give \(t,\partial\) weights \(1,h\) with \(h>0\). Symbols are commutative polynomials in \(t,\xi\), and the bracket at weight \(w_P+w_V-1-h\) is \(\{p,v\}=p_\xi v_t-p_t v_\xi\), by the product rule. If some coefficient of \(P\) has degree greater than two, there is a largest positive tie \(h=\max_{(i,j),\, j<6}(i-2)/(6-j)\) over its support. Above this tie the unique symbol of \(P\) is \(t^2\xi^6\).

For generic weights above the tie the top term of \(Q\) must commute in symbols with \(t^2\xi^6\), since the scalar is strictly lower. A monomial commuting with it has exponents \((k,3k)\). The order bound nine and the presence of \(t^3\xi^9\) force the latter to win. For \(V\), an overweight term above \(2+4h\) would likewise commute in symbols with \(P\), since \([P,V]=2Q\) has weight \(3+9h\). Its order is at most three, so \(k\le1\), too small to be overweight. By continuity these three weights extend to the tie.

At the tie write \(z=\xi t^{-h}\) and the symbols as \(t^{2+6h}p(z), t^{3+9h}q(z), t^{2+4h}G(z)\); fractional powers may be used in the calculation. The scalar bracket forces \(3p'q-2pq'=0\). Monicity gives \(p=F^2,\ q=F^3\) for a monic cubic \(F\). The equation \([P,V]=2Q\) now gives
\[
(2+4h)F'G-(1+3h)FG'=F^2.
\]
The quartic \(G\) has leading coefficient \(1/2\). At a root of \(F\) of multiplicity \(e\), if \(G\) had multiplicity \(l<e\), the left side would have order \(e+l-1<2e\) and nonzero multiplier \((2+4h)e-(1+3h)l\). Thus \(F\mid G\). Put \(G=FL\) with \(L\) linear. Then
\[
(1+h)F'L=[1+(1+3h)L']F .
\]
At each distinct root of \(F\), comparison of multiplicities forces \(L\) to vanish there. Hence \(F=(z-c)^3\). At a genuine tie \(c\ne0\), so \(p=(z-c)^6\) has a nonzero \(z^5\) term. Its coefficient would require a monomial of order five and \(t\)-degree \(2+h>2\), contradicting the polynomial gauge. This rules out every positive tie, without a degree cutoff.

### Fourier contradiction

All coefficients of \(P\) now have degree at most two. For every generic \(h>0\) its unique symbol remains \(t^2\xi^6\); the same monomial argument forces \(Q\) to have weight \(3+9h\). Taking \(h\downarrow0\) bounds all its coefficient degrees by three. Under the Fourier automorphism \(t\mapsto\partial,\ \partial\mapsto-t\), the operators therefore have orders exactly two and three. The first leading coefficient is a polynomial of degree exactly six, from the term \(t^2\partial^6\); all other terms contribute strictly lower powers to that coefficient. At a complex root this contradicts the [coprime-order local unit theorem](GENERAL_LEADING_COEFFICIENT.md). This finishes the proof.

The argument excludes polynomial realizations of the vanishing-leading-coefficient branch even with arbitrary earlier free coefficients and without adjoint symmetry. It does not decide the constant-leading-coefficient case or rank one in general. Independent review remains open.
