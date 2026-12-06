# Convergence at the two symmetric cubic endpoints

**Theorem (hand proof).** Both rational pairs of differential orders (6,9) in the Lean endpoint have holomorphic coefficient germs on $|t|<10^{-5}$ after embedding the rationals in the complex numbers. In the Taylor-coefficient convention of the previous bound, their optimal nonnegative Gevrey exponent is zero. The minimum radius for the two operators is the same by reciprocal fractional-power recovery. A later exact tail majorant increases the bounds to 0.5173 and 0.5165 respectively. The exterior rescaling argument proves both radii finite. Their values remain open. The polynomial exclusion still applies.

## Three coefficient functions and their differential equations

Use the monic partner before division by the nonzero scalar $\lambda=[P,Q]$, equal to $-351/56$ or $-6831/56$. Write $\partial=d/dt$. Every self-adjoint $P$ on this slice has the unique triangular form
\[
 P=\partial^3t^2\partial^3+\partial^2 a(t)\partial^2+\partial b(t)\partial+c(t).
\]
Subtract the displayed order-six term, then the symmetric operators formed from the successive even leading coefficients. A nonzero self-adjoint remainder has even order. Thus $a,b,c$ are the three unconstrained coefficient functions before imposing the string equation. Differential transcendence minimality is a different question.

Form $S$ with leading term $t\partial^3$ and $S^2=P$ in the Laurent pseudodifferential algebra. The differential partner is $B=(PS)_+$. This fractional-power identity holds for the selected pairs. It yields explicit finite differential equations for $a,b,c$. Start with $S=t\partial^3$ and, for $j=2,1,\ldots,-6$, add the term $(\operatorname{coeff}_{\partial^{j+3}}(P-S^2)/(2t))\partial^j$. Use the ordinary Leibniz rule with generalized binomial coefficients. The resulting $B=(PS)_+$ is sufficient. The three equations are the coefficients of $\partial^4,\partial^2,\partial^0$ in $[P,B]-\lambda$. Indeed $[P,B]$ has order at most four by the negative-order tail of $PS$. The unique square root satisfies $S^*=-S$ by uniqueness of the root with prescribed leading term and $P^*=P$. The adjoint preserves negative order, so $B^*=-B$ and $[P,B]$ is self-adjoint. Successively killing its three even coefficients kills its odd coefficients too. This finite recursion specifies the differential polynomials over $\mathbb Q(t)$ without long expansions. It applies with the indicated leading terms, shifts, and regularity conditions.

For an explicit coefficient presentation let $p_j=[\partial^j]P$. In descending order these are
\[
 (p_6,p_5,p_4,p_3,p_2,p_1,p_0)=(t^2,6t,6+a,2a',a''+b,b',c).
\]
Set $s_3=t$. At stage $j=2,\ldots,-6$ use
\[
 2t s_j=p_{j+3}-\sum_{u,v=j+1}^3 {u\choose k}s_u s_v^{(k)},\qquad k=u+v-j-3.
\]
Use $p_i=0$ outside the list and omit terms with $k<0$. For $0\le s\le9$ compute
\[
 b_s=\sum_{r=0}^6\sum_{v=-6}^3 {r\choose k}p_r s_v^{(k)},\qquad k=r+v-s.
\]
Then for $h=4,2,0$ the differential equations on the three functions are
\[
 \sum_{r=0}^6\sum_{s=0}^9
 \left({r\choose k}p_r b_s^{(k)}-{s\choose k}b_s p_r^{(k)}\right)
 =\lambda\,\mathbf1_{h=0},\qquad k=r+s-h.
\]
Here $b_s$ are the partner coefficients, distinct from the single function $b(t)$ in $P$. For example the recursion begins with $s_2=3/2$, $s_1=(a+3/4)/(2t)$, $b_9=t^3$ and $b_8=27t^2/2$. Denominators containing $t$ explain why ordinary nonsingular initial-value theory on these equations alone does not prove convergence.

## Restoring the square-minus-cube operator

Use $V=(Q^2-P^3)/\lambda$. The exact identities are
\[
 [P,Q]=\lambda,\qquad [P,V]=2Q,\qquad [Q,V]=3P^2 .
\]
The order calculation gives order four for $V$, with leading coefficient $t^2/2$. In detail, orders $4<j<18$ would give a homogeneous equation $6t^2w'-2jtw=0$ for its leading coefficient. The exponent $j/3$ must be integral and the shift $-2j/3$ must be $-2$ modulo five. There is no such $j$ in this interval, and the two monic order-18 terms cancel. The order-nine coefficient in $[P,V]=2Q$ then gives $6t^2w'-8tw=2t^3$, whose unique integral Laurent solution is $w=t^2/2$. The operator is self-adjoint, regular and has shifts $5n-2$ with $n\ge0$ (shifts below $-2$ in that congruence class are impossible for a regular order-four operator).

The augmented unknowns $P,Q,V$ have orders $m=6,9,4$, initial shifts $s_m=-4,-6,-2$, and top centered coefficients $c_m=2^{-6},2^{-9},2^{-5}$ respectively. Write the shift $d+s_m$ polynomial in $y=2X+1+d+s_m$, where $X$ is the monomial exponent and $d=5n$. In positive layers the three possible lists of degrees $j$ are $(0,2,4)$, $(1,3,5,7)$, $(0,2)$. The leading coefficients are fixed and the adjoint fixes parity. Thus there are nine unknown centered coefficient series in $z=t^5$. The last six are auxiliary functions determined by the original three.

## Highest-derivative matrix at the singular point

For a pair of input monomials with centered degrees $i,j$ and shifts $s,u$, the output in its own centered coordinate is
\[
 (y+u)^i(y-s)^j-(y-u)^i(y+s)^j .
\]
For the uncommuted product keep only the first term. For frequency $d=5n>0$, multiply a variation of column $(m,j)$ by $d^{m-j}$, and divide an output coefficient of degree $h$ for the pair $(m,l)$ by $d^{m+l-h}$. This normalization has a literal Euler differential interpretation below.

For the part linear in layer $d$, evaluate at $y=dX$ and divide the output polynomial by $d^{m+l}$. Only the top degree of the constant layer survives as $d\longrightarrow\infty$. Write $D_m(X)=(X+1)^m-(X-1)^m$. With $U_m(X)$ the polynomial of normalized column variations, the three limiting output polynomials are
\[
 c_m D_m U_l-c_l D_l U_m,\qquad (m,l)=(6,9),(6,4),(9,4).
\]
The right-hand terms $2Q$ and $3P^2$ have orders 9 and 12, one below the normalization weights 10 and 13, respectively. The scalar affects only distance 10. Thus they contribute zero to this matrix.

The three $D_m$ have no common root over $\mathbb C$. At a common zero, $(X+1)/(X-1)$ would have orders dividing 6,9,4, hence equal one; neither $1$ nor $-1$ is a zero. The displayed kernel relations make the three ratios $U_m/(c_mD_m)$ one rational function. Its denominator divides the common gcd and hence is constant. Each $U_m$ has degree at most $m-2$, whereas $D_m$ has degree $m-1$. Therefore all $U_m$ vanish. The highest-derivative matrix has full column rank nine on **both** seeds, using only their top coefficients. For the two-operator equation alone the gcd of $D_6,D_9$ is $D_3$ up to a nonzero scalar. Multiplying $D_6/D_3,D_9/D_3$ by $X$ gives an allowed nonzero pair after restoring the $c_m$ factors. Discarding the square-minus-cube information would leave an apparent free direction.

## Direct convergence proof on the actual coefficients

Let $u_n$ be the maximum absolute centered coefficient in layer $d=5n$ divided by $d^{m-j}$ for its own column. The normalized matrix for the layer-$d$ linear terms depends only on the three constant layers. It converges coefficientwise to the injection just proved. Some fixed nine-row minor therefore has a uniformly bounded inverse for all sufficiently large $n$.

For a term at positive layers $a,b\ge1$ with $a+b=n$, the two coefficients are bounded by $u_a(5a)^{m-i}$ and $u_b(5b)^{l-j}$. The coefficient of $y^h$ in the translated product is bounded by $C(5n)^{i+j-h}$ if nonzero. This bounds the normalized product by $C u_a u_b$, since $a,b\le n$. Only finitely many degree choices occur. The same calculation bounds the $P^2$ products on the right, with one extra inverse power of $5n$. All terms involving one constant layer already belong to the linear matrix. The scalar has finite support. Hence for $n$ sufficiently large
\[
 u_n\le C\sum_{a=1}^{n-1}u_a u_{n-a}.
\]
Choose a polynomial $H$ with nonnegative coefficients, zero constant, and coefficients dominating the finite initial segment. The solution at zero of $G=H+C G^2$ is holomorphic (or use its explicit square-root formula). Its coefficients majorize $u_n$ by induction. Multiplication by a fixed power of $n$ preserves positive radius. Converting each centered polynomial to the falling-factorial basis introduces only polynomial factors in $n$ because the order is bounded. Replacing $z$ by $t^5$ and shifting each Taylor index by a bounded integer preserves positive radius as well. The commutator identity holds as an identity of holomorphic germs because it is already true in their Taylor series.

## Euler system and Newton slopes

For every column express the centered series as its constant layer plus $\delta^{m-j}H_{m,j}$, with $\delta=5z\,d/dz$ and $H_{m,j}(0)=0$. On positive modes the inverse exists, with multiplier $(5n)^{-(m-j)}$. These primitives are initially only formal. Expanding the translated-product formula expresses each output coefficient as a finite differential polynomial in these nine functions. A term of $y$-degree $h$ has total Euler derivative order at most $k_h=m+l-h$: if $\alpha+\beta=i+j-h$ translations supply powers of the shifts, their exponents distribute as derivatives on the opposite factors. Constants in the shifts can only lower the derivative order. The two right-hand sides satisfy the same bound, strictly for the positive-frequency highest symbol.

Select nine rows realizing the full-rank minor and put $M=\max k_h$ for them. Apply $\delta^{M-k_h}$ to each selected equation. The resulting analytic differential system has common order $M$. At $z=0$ on the zero jets of $H$, its Jacobian in $\delta^M H$ is the invertible limiting matrix above. Indeed linearizing on a single mode replaces $\delta$ by $5n$, and padding multiplies the row by the missing power. All positive jets of the background vanish at zero. The analytic implicit function theorem gives $\delta^M H=F(z,H,\ldots,\delta^{M-1}H)$ near the initial jet. Padding need only preserve implications for the selected formal solution.

With $Y=(H,\delta H,\ldots,\delta^{M-1}H)$ the resulting first-order system is $\delta Y=\Phi(z,Y)$ with $\Phi$ holomorphic. Its variational system along the selected solution is Euler regular singular. In the Euler convention its differential-module Newton slopes are all zero, including after $z=t^5$. For instance the companion first-order matrix preserves the standard power-series lattice under $\delta$, and its characteristic indicial polynomial is monic of full system rank. No positive slope remains. This supplies a regular-singular realization for the coefficient equations; a nonminimal scalar differential consequence can have further extraneous slopes. The direct majorant proves convergence without any nonresonance hypothesis or external summability theorem. No irregular Stokes obstruction to local Taylor convergence occurs for either seed. Analytic continuation away from the origin is a separate problem.

The exact indicial calculation and lattice proof give the selected minor, the degree-21 indicial determinant at each seed, the numerical radius bound, and the passage of slope zero to the original three-function variational module. The replay also reconstructs the differential partner from P alone and checks all three physical commutators through distance 30. Output

The proof is mathematical, without a Lean verification of this analytic implication. The Lean endpoint supplies formal existence. Independent review of the analytic argument is pending.
