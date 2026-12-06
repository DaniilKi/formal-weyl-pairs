# Analytic continuation and algebraicity of two order-(6,9) string-equation germs

Daniil Kiselev · Working manuscript for review

**Abstract.** Two specified formal pairs of ordinary differential operators of orders six and nine define holomorphic germs at zero. We obtain explicit lower bounds on their Taylor radii by a convolution majorant. Their local spectral equations have semisimple monodromy of order two at every energy. We also give a hand argument that each operator has a coefficient transcendental over the rational function field. A separate maximum-modulus argument gives finite Taylor radii and a fivefold orbit of singularities on each first boundary circle. Their locations and local types remain open.

## The two germs

Let $D=d/dt$ and use $[P,Q]=PQ-QP$. We study the consecutive and gapped rational seeds of Paper 04. We use the raw partner when writing a nonzero seed commutator and rescale it to obtain the unit relation. The leading coefficient of the order-six operator is $t^2$; the two normalized order-nine coefficients are respectively $-56t^3/351$ and $-56t^3/6831$ in the convention of the [Lean endpoint](evidence/CubicEndpoints.lean). Fixing the seed and the specified repair matters throughout.

The algebraic input is the coefficientwise formal construction. The analytic issue arises precisely at its singular leading coefficient. The consecutive and gapped germs converge on the open disks of radii $5173/10000$ and $1033/2000$, respectively. The stronger assertion about algebraic functions uses two further ingredients: exclusion of fractional powers at finite nonzero points, and forced sevenfold ramification at infinity. An independent calculation in ordinary derivatives verifies the finite-point exclusion. Section 4 treats infinity; Section 5 explains how the two local results force transcendence.

Schwarz assumes coprime orders and a monic partner in the formal classification (p. 1). Here the orders have common divisor three, and both leading coefficients vanish at the Taylor point. Dividing by a power of the coordinate changes the regular local problem. This comparison locates the difference in hypotheses; historical priority for the combined results remains open. [Schwarz, On the solutions to the string equation](https://arxiv.org/abs/hep-th/9109015)

## 1. Convergence of the fixed formal solutions

**Theorem (hand proof).** Both rational pairs of differential orders (6,9) in the [Lean endpoint](evidence/CubicEndpoints.lean) have holomorphic coefficient germs on $|t|<10^{-5}$ after embedding the rationals in the complex numbers. In the Taylor-coefficient convention of [the previous bound](evidence/CUBIC.md), their optimal nonnegative Gevrey exponent is zero. The minimum radius for the two operators is the same by reciprocal fractional-power recovery. A [later exact tail majorant](evidence/CUBIC_RADIUS_TAIL.md) increases the bounds to 0.5173 and 0.5165 respectively. Section 6 proves finiteness. The exact radii remain open. The polynomial exclusion still applies.

### Three coefficient functions and their differential equations

Use the monic partner before division by the nonzero scalar $\lambda=[P,Q]$, equal to $-351/56$ or $-6831/56$. Write $\partial=d/dt$. Every self-adjoint $P$ on this slice has the unique triangular form
\[
 P=\partial^3t^2\partial^3+\partial^2 a(t)\partial^2+\partial b(t)\partial+c(t).
\]
Subtract the displayed order-six term, then the symmetric operators formed from the successive even leading coefficients. A nonzero self-adjoint remainder has even order. Thus $a,b,c$ are the three unconstrained coefficient functions before imposing the string equation. Differential transcendence minimality is a different question.

Form $S$ with leading term $t\partial^3$ and $S^2=P$ in the Laurent pseudodifferential algebra. The differential partner is $B=(PS)_+$. This [fractional-power identity](evidence/GCD_THREE_REGULAR_PAIR.md#one-unknown-on-the-symmetric-five-shift-branch-3-december-2026) holds for the selected pairs. It yields explicit finite differential equations for $a,b,c$. Start with $S=t\partial^3$ and, for $j=2,1,\ldots,-6$, add the term $(\operatorname{coeff}_{\partial^{j+3}}(P-S^2)/(2t))\partial^j$. Use the ordinary Leibniz rule with generalized binomial coefficients. The resulting $B=(PS)_+$ is sufficient. The three equations are the coefficients of $\partial^4,\partial^2,\partial^0$ in $[P,B]-\lambda$. Indeed $[P,B]$ has order at most four by the negative-order tail of $PS$. The unique square root satisfies $S^*=-S$ by uniqueness of the root with prescribed leading term and $P^*=P$. The adjoint preserves negative order, so $B^*=-B$ and $[P,B]$ is self-adjoint. Successively killing its three even coefficients kills its odd coefficients too. This finite recursion specifies the differential polynomials over $\mathbb Q(t)$ without long expansions. It applies with the indicated leading terms, shifts, and regularity conditions.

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

### Restoring the square-minus-cube operator

Use $V=(Q^2-P^3)/\lambda$. The exact identities are
\[
 [P,Q]=\lambda,\qquad [P,V]=2Q,\qquad [Q,V]=3P^2 .
\]
The [order calculation](evidence/GCD_THREE_REGULAR_PAIR.md#induction-and-formal-limit) gives order four for $V$, with leading coefficient $t^2/2$. In detail, orders $4<j<18$ would give a homogeneous equation $6t^2w'-2jtw=0$ for its leading coefficient. The exponent $j/3$ must be integral and the shift $-2j/3$ must be $-2$ modulo five. There is no such $j$ in this interval, and the two monic order-18 terms cancel. The order-nine coefficient in $[P,V]=2Q$ then gives $6t^2w'-8tw=2t^3$, whose unique integral Laurent solution is $w=t^2/2$. The operator is self-adjoint, regular and has shifts $5n-2$ with $n\ge0$ (shifts below $-2$ in that congruence class are impossible for a regular order-four operator).

The augmented unknowns $P,Q,V$ have orders $m=6,9,4$, initial shifts $s_m=-4,-6,-2$, and top centered coefficients $c_m=2^{-6},2^{-9},2^{-5}$ respectively. Write the shift $d+s_m$ polynomial in $y=2X+1+d+s_m$, where $X$ is the monomial exponent and $d=5n$. In positive layers the three possible lists of degrees $j$ are $(0,2,4)$, $(1,3,5,7)$, $(0,2)$. The leading coefficients are fixed and the adjoint fixes parity. Thus there are nine unknown centered coefficient series in $z=t^5$. The last six are auxiliary functions determined by the original three.

### Highest-derivative matrix at the singular point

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

### Direct convergence proof on the actual coefficients

Let $u_n$ be the maximum absolute centered coefficient in layer $d=5n$ divided by $d^{m-j}$ for its own column. The normalized matrix for the layer-$d$ linear terms depends only on the three constant layers. It converges coefficientwise to the injection just proved. Some fixed nine-row minor therefore has a uniformly bounded inverse for all sufficiently large $n$.

For a term at positive layers $a,b\ge1$ with $a+b=n$, the two coefficients are bounded by $u_a(5a)^{m-i}$ and $u_b(5b)^{l-j}$. The coefficient of $y^h$ in the translated product is bounded by $C(5n)^{i+j-h}$ if nonzero. This bounds the normalized product by $C u_a u_b$, since $a,b\le n$. Only finitely many degree choices occur. The same calculation bounds the $P^2$ products on the right, with one extra inverse power of $5n$. All terms involving one constant layer already belong to the linear matrix. The scalar has finite support. Hence for $n$ sufficiently large
\[
 u_n\le C\sum_{a=1}^{n-1}u_a u_{n-a}.
\]
Choose a polynomial $H$ with nonnegative coefficients, zero constant, and coefficients dominating the finite initial segment. The solution at zero of $G=H+C G^2$ is holomorphic (or use its explicit square-root formula). Its coefficients majorize $u_n$ by induction. Multiplication by a fixed power of $n$ preserves positive radius. Converting each centered polynomial to the falling-factorial basis introduces only polynomial factors in $n$ because the order is bounded. Replacing $z$ by $t^5$ and shifting each Taylor index by a bounded integer preserves positive radius as well. The commutator identity holds as an identity of holomorphic germs because it is already true in their Taylor series.

### Euler system and Newton slopes

For every column express the centered series as its constant layer plus $\delta^{m-j}H_{m,j}$, with $\delta=5z\,d/dz$ and $H_{m,j}(0)=0$. On positive modes the inverse exists, with multiplier $(5n)^{-(m-j)}$. These primitives are initially only formal. Expanding the translated-product formula expresses each output coefficient as a finite differential polynomial in these nine functions. A term of $y$-degree $h$ has total Euler derivative order at most $k_h=m+l-h$: if $\alpha+\beta=i+j-h$ translations supply powers of the shifts, their exponents distribute as derivatives on the opposite factors. Constants in the shifts can only lower the derivative order. The two right-hand sides satisfy the same bound, strictly for the positive-frequency highest symbol.

Select nine rows realizing the full-rank minor and put $M=\max k_h$ for them. Apply $\delta^{M-k_h}$ to each selected equation. The resulting analytic differential system has common order $M$. At $z=0$ on the zero jets of $H$, its Jacobian in $\delta^M H$ is the invertible limiting matrix above. Indeed linearizing on a single mode replaces $\delta$ by $5n$, and padding multiplies the row by the missing power. All positive jets of the background vanish at zero. The analytic implicit function theorem gives $\delta^M H=F(z,H,\ldots,\delta^{M-1}H)$ near the initial jet. Padding need only preserve implications for the selected formal solution.

With $Y=(H,\delta H,\ldots,\delta^{M-1}H)$ the resulting first-order system is $\delta Y=\Phi(z,Y)$ with $\Phi$ holomorphic. Its variational system along the selected solution is Euler regular singular. In the Euler convention its differential-module Newton slopes are all zero, including after $z=t^5$. For instance the companion first-order matrix preserves the standard power-series lattice under $\delta$, and its characteristic indicial polynomial is monic of full system rank. No positive slope remains. This supplies a regular-singular realization for the coefficient equations; a nonminimal scalar differential consequence can have further extraneous slopes. The direct majorant proves convergence without any nonresonance hypothesis or external summability theorem. No irregular Stokes obstruction to local Taylor convergence occurs for either seed. Analytic continuation away from the origin is a separate problem.

The [exact indicial calculation and lattice proof](evidence/CUBIC_NEWTON_REPLAY.md) give the selected minor, the degree-21 indicial determinant at each seed, the numerical radius bound, and the passage of slope zero to the original three-function variational module. The [replay](evidence/check_cubic_convergence.py) also reconstructs the differential partner from P alone and checks all three physical commutators through distance 30. [Output](evidence/CUBIC_CONVERGENCE_RECEIPT.txt)

The proof is mathematical, without a Lean verification of this analytic implication. The Lean endpoint supplies formal existence. Independent review of the analytic argument is pending.

## 2. Certified disks

The consecutive coefficients are holomorphic for $|t|<5173/10000$ and the gapped coefficients for $|t|<1033/2000$. This improves the original $10^{-5}$ lower bound. No value of a Taylor coefficient was extrapolated to establish these disks. The proof extends the exact all-index recurrence in [the first convergence proof](evidence/CUBIC_CONVERGENCE.md). [Replay](evidence/check_cubic_radius_tail.py) · [Cutoff-32 receipt](evidence/CUBIC_RADIUS_TAIL_RECEIPT.txt)

Let $d=5n$. As before $u_n$ is the largest absolute coefficient of the nine centered inputs in layer $d$ after dividing slot $(m,j)$ by $d^{m-j}$. The selected matrix is the raw indicial matrix conjugated by the powers of $d$ from the row and column weights. The replay calculates the first $N=32$ positive layers by the original selected nine equations. It verifies all three physical polynomial identities at every new layer and checks the first six layers against the independent three-distance construction.

For all $n>N$ retain extra factors of the split input indices. In a bilinear term of raw input distances $5i$ and $5j$, their unscaled coefficients contribute $(5i)^{m-p}(5j)^{l-q}$ times $u_i u_j$. Both exponents are at least two. The two absolute shifts are bounded by their respective raw distances. All remaining factors in output degree $h$ are bounded by the total raw distance $d$ to the needed power. After row normalization the contribution is bounded by
\[
 2\binom{p+q}{h}\left(\frac{ij}{(i+j)^2}\right)^2 u_i u_j .
\]
Sum the binomial factors by row to obtain vector $b$. There are no quadratic right-hand terms in the nine selected rows.

Write $A(d)$ for the normalized matrix, $\Delta(d)$ for the degree-21 raw determinant, $\Omega(d)=d^8\Delta(d)$ and $K(d)=\Omega(d)A(d)^{-1}$. These are polynomials of degrees at most 29: entry $(i,h)$ of $K$ is the raw adjugate entry times $d^{8+k_h-w_i}$, with nonnegative exponent. The row/column degree bound gives adjugate degree at most $21-k_h+w_i$. The replay reconstructs all polynomials and verifies the matrix identity at 57 fresh integers. After multiplying the identity by $d^{11}$ its polynomial degree is at most 56, from the raw entry budgets (or 11 plus the row-corrected degree 29). Thus these checks certify the identity. More explicitly a term $d^{11-k_h+w_j}M_{hj}K_{ji}$ has degree at most $11+29=40$ by the certified bound $\deg M_{hj}\le k_h-w_j$.

Put $d_0=5(N+1)$. Every coefficient of $\Omega(d_0+x)$ is positive. Taking the maximum, over output slots and Taylor degrees in $x$, of the ratio of $\sum_h b_h|[x^v]K_{ih}(d_0+x)|$ to $[x^v]\Omega(d_0+x)$ therefore gives a uniform rational $C$ such that
\[
 u_n\le C\sum_{i+j=n}\left(\frac{ij}{(i+j)^2}\right)^2u_i u_j,\qquad n>N.
\]
This bound uses all rows with their own nonlinear forcing counts; the first majorant used a single large bound for every cofactor.

For a proposed $t$-radius $r$ put $R=r^5$, $a_i\ge u_iR^i$ for $i\le N$, rounding the $a_i$ **upward** to dyadic rationals for efficiency. In the weighted sum of the unknown tail, two unknown terms cost at most $D=C/16$. A known term $i\le N$ paired with an unknown $j>N$ has $ij/(i+j)^2\le i(N+1)/(i+N+1)^2$. Thus the linear and constant bounds are
\[
 L=2C\sum_{i\le N}a_i\left(\frac{i(N+1)}{(i+N+1)^2}\right)^2,\qquad
 E=C\sum_{\substack{i,j\le N\\i+j>N}}a_i a_j\left(\frac{ij}{(i+j)^2}\right)^2 .
\]
Each partial tail sum is bounded by $E+L T+D T^2$ in terms of the preceding partial sum $T$. Therefore $L<1$ and $4DE<(1-L)^2$ give a finite bound by the smaller positive fixed point, starting from tail zero. The radius assertions follow by exact comparisons on the recorded rational values. Undoing the polynomial normalization of each slot preserves convergence on the open disk.

At cutoff 20 this first gave $4291/10000$ and $2143/5000$. Increasing to 32 gives the stated values. Run `python -B check_cubic_radius_tail.py --cutoff 32` in the owning directory. Further cutoff increases or sharper norms may improve the certificate; failure of this sufficient inequality gives no upper bound on the actual radius.

## 3. Local spectral monodromy

For either seed and any complex spectral value λ, local analytic continuation around t=0 on the solution space of (P−λ)f=0 has eigenvalues +1 with multiplicity four and −1 with multiplicity two. For the order-nine partner the multiplicities are six and three. These actions are diagonalizable and have exact order two. Every solution becomes meromorphic at zero after t=u². This is a local spectral statement about the two operators separately; the operators themselves do not commute.

Write E=t∂t. After multiplying the equation by t⁴ or t⁶ respectively, it is of the form f₀(E)+Σ_(j>0) t^(5j) f_(5j)(E) − λt^b, b=4 or 6. Use the unscaled Q; scalar normalization just rescales the arbitrary λ. The f are the row polynomials of the [fixed seed](evidence/CubicFormalSeed.lean) and its continuations. The row at zero is monic and all roots are simple. For P the roots are 0,1,2,3 together with 1/2,5/2 (consecutive) or −3/2,9/2 (gapped). For Q they are 0,1,2,3,4,5 together with 1/2,5/2,9/2 or −3/2,5/2,13/2 respectively.

For each root ρ substitute t^ρ Σ c_n t^n, c₀=1. The pivot f₀(ρ+n) vanishes only when n is a positive integral difference of two roots. The [exact replay](evidence/check_cubic_spectral_monodromy.py) sets each compatible resonant coefficient to zero, propagates all preceding coefficients with λ indeterminate, and verifies that the forcing is identically zero at every such gap. No unseen higher coefficient can change a resonance: the largest gap is eight. The six or nine resulting solutions are linearly independent by their distinct leading exponents.

For completeness these Frobenius series converge once the [analytic coefficient result](evidence/CUBIC_CONVERGENCE.md) is used. Express the equation as Σ_k a_k(t) E^k f=0. The coefficients a_k are analytic at zero by the nonnegative raw shifts and the convergent physical coefficients; rewriting the finite differential operator in Euler form introduces only finite powers of t. For any sufficiently small positive R, the positive-index Taylor coefficients of the a_k are bounded by C R^(−i). Beyond the last resonance |f₀(ρ+n)|≥c n^m where m is the order. Each forcing term at index i has an Euler factor bounded by C′n^m, so |c_n|≤MΣ_(i=1)^n R^(−i)|c_(n−i)|. Taking B large enough that MΣ_(i≥1)(BR)^(−i)<1 gives |c_n|≤C″B^n by induction, absorbing finitely many initial coefficients. Continuation therefore multiplies each basis vector by exp(2πiρ), proving the stated signatures. The common local monodromy cannot distinguish the two seeds. The individual exponents can, and the gapped solutions include a pole of order three on the quadratic cover.

## 4. Behaviour above infinity

**Claim.** The two analytic order-(6,9) pairs with the prescribed monic raw leading terms cannot both have rational coefficient functions over $\mathbb C(t)$. The calculation is local at infinity. More strongly, any simultaneous Puiseux-meromorphic branch there has the forced growth weight $5/7$ below, and its ramification index in the variable $t$ is divisible by seven. This local balance allows sevenfold ramification. The [finite-point and covering argument](evidence/CUBIC_NO_ALGEBRAIC.md) excludes a global algebraic coefficient tuple. It does not locate the first finite singularity.

### Coefficient field and filtration

Use $E=t\partial_t$. At the rational endpoints the self-adjoint $P$, skew-adjoint raw $Q$ and self-adjoint $V=(Q^2-P^3)/\lambda$ have orders $6,9,4$ and leading coefficients $t^2,t^3,t^2/2$ respectively. In the Euler basis put
\[
 P=t^{-4}\mathcal A(t,E),\quad Q=t^{-6}\mathcal B(t,E),\quad V=t^{-2}\mathcal C(t,E).
\]
Their leading Euler coefficients are the constants $1,1,1/2$. The three physical relations used here are $[P,Q]=\lambda\ne0$, $Q^2-P^3=\lambda V$, $[P,V]=2Q$. They follow from the selected pair and [the proved order of V](evidence/CUBIC_CONVERGENCE.md#restoring-the-square-minus-cube-operator).

Work in any convergent Puiseux-Laurent field at infinity carrying such a continued triple. Formal Puiseux would suffice. Euler differentiation of a coefficient cannot increase its degree of growth at infinity. The subleading coefficients in left Euler order are constant from adjoint symmetry and the constant top Euler coefficients. More precisely, for each operator of order $m$ and exterior shift $s_0=-4,-6,-2$, expand in centered powers, defined by the shift-layer formula $(2E+1+s_0+d)^j$ when the coefficient is $t^d$. Equivalently on a general coefficient $f(t)$, replace occurrences of $d$ by $t f'(t)$ as an Euler operator on the coefficient, i.e. $(2E+1+s_0+\delta)^j f$ with $\delta=t\,d/dt$ acting only on $f$ and $E$ a formal right polynomial variable. This is a triangular differential change of coordinates commuting with the adjoint parity decomposition. Only degrees $0,2,4$ below the fixed top for $P$, $1,3,5,7$ for $Q$, and $0,2$ for $V$ occur. These coefficients continue from the germs by differentiation and finite sums. For rational inputs they are rational functions as well.

Let $s$ be the maximum of zero and the growth degree of a nonconstant centered coefficient divided by $m-j$ at its slot $j$. At $s=0$, both $P$ and $Q$ have bounded Euler coefficients after stripping the exterior shifts. Their bracket is then $O(t^{-10})$ coefficientwise in Euler order, contradicting $\lambda$. Thus $s>0$. After passing to a further Puiseux field for weights if needed, write $y=E/t^s$. At top weight the three operators have symbols
\[
 t^{6s-4}A(y),\qquad t^{9s-6}B(y),\qquad t^{4s-2}C(y)
\]
with leading terms $y^6,y^9,y^4/2$. They are respectively even, odd, even. Centering affects the top face only by a factor $2^j$ per centered coefficient, since the other terms lower the $E$ degree and Euler derivatives do not raise the coefficient growth degree. At least one lower monomial is occupied, by the definition of the positive maximum.

For Euler symbols $t^u F(E/t^s)$ and $t^v G(E/t^s)$ the commutator has weight at most $u+v-s$, and its term there is
\[
 t^{u+v-s}\big(v F'G-u F G'\big).
\]
Indeed ordinary multiplication in Euler order is $\sum_{h\ge0}(\partial_E^h f)(\delta_t^h g)/h!$ with $\delta_t$ acting at fixed $E$. The zeroth term cancels in a commutator. The first gives the displayed expression because the two terms from differentiating $E/t^s$ cancel, and each further Euler-symbol derivative costs at least a further $s$. Subleading terms cannot contribute to the displayed weight.

### The only possible weight at infinity

The scalar bracket gives $14s-10\ge0$. If $s>5/7$, the $V$ side of $Q^2-P^3=\lambda V$ has weight $4s-2<18s-12$, so $B^2=A^3$. With the specified leading terms the monic polynomials must satisfy $A=H^2$, $B=H^3$. Their parities force $H=y^3+h y$. Write $C=y^4/2+c y^2+e$. The leading term of $[P,V]=2Q$ has the same weight $9s-6$ as the right-hand side. Cancellation of $2H$ gives
\[
 (4s-2)H'C-(3s-2)HC'=H^2 .
\]
Comparison of degrees $4,2,0$ gives
\[
 (6s-2)c=(4s-1)h,\quad
 (12s-6)e+(2-2s)hc=h^2,\quad (4s-2)he=0.
\]
If $h=0$, then $c=e=0$, contradicting occupancy of a lower term. If $h\ne0$, then $e=0$ and $(2-2s)c=h$. Eliminating $c$ gives $4s(1-2s)=0$, also impossible. Accordingly $s=5/7$ on any Puiseux-meromorphic branch.

For at least one occupied centered slot, the coefficient then has growth degree $5(m-j)/7$ in $t$. The possible gaps $m-j$ are $2,4,6,8$. Every such rational exponent has denominator seven. Thus the Puiseux ramification index is divisible by seven, and a Laurent-meromorphic branch at infinity is impossible, even without assuming global fivefold symmetry at infinity. In particular there is no rational pair. Both reciprocal differential recoveries in [the cubic proof](evidence/CUBIC.md#convergence-and-individual-polynomiality) preserve $\mathbb C(t)$, since the normalized top terms require division only by constants and powers of $t$. Thus **each** member of each seed pair has at least one nonrational coefficient. The obstruction applies independently of the denominator-prime route.

A rational continuation would be meromorphic at all finite points and unramified at infinity. This argument rules out its infinity behavior. A nonrational meromorphic function on the plane may have an essential singularity at infinity. Section 6 addresses the essential-singularity alternative separately.


### The seven leading branches at the critical weight

At $s=5/7$, the scalar commutator and the square-minus-cube give
\[
 3A'B-2AB'=7\lambda,\qquad B^2-A^3=\lambda C.
\]
Write $A=y^6+a y^4+b y^2+c$. The second equation with $\deg C=4$ forces $B$ to be the polynomial part of $A^{3/2}$ at $y=\infty$. Set $D=a^2-4b$. The coefficients of $y^4,y^2,1$ in $3A'B-2AB'$ are $15D(aD+16c)/64$, $3(bD^2+4acD-96c^2)/32$, and $-3c(D^2+32ac)/64$. If $D=0$, then $c=0$ and the constant vanishes. Otherwise $c=-aD/16$ and $b=5a^2/8$. Hence
\[
 c=3a^3/32,\quad a^7=-8192\lambda/27,\quad
 B=y^9+\tfrac32a y^7+\tfrac{21}{16}a^2y^5+\tfrac{35}{64}a^3y^3+\tfrac{63}{512}a^4y,\quad
 C=y^4/2+13a y^2/32+a^2/4 .
\]
The [symbolic replay](evidence/check_cubic_infinity.py) checks these formulas and all three leading commutators. This distinguishes seven nonzero leading branches for either fixed nonzero scalar. The divergence coefficient at order four grows as $a t^{10/7}$, since its coefficient in the scaled Euler operator differs from the divergence coefficient only by a fixed constant. A positive circuit in the $t$-argument multiplies this leading determination by $\exp(2\pi i\,10/7)$. This is necessary monodromy **if** a Puiseux branch at infinity exists. No actual continuation to that branch is asserted. [Output](evidence/CUBIC_INFINITY_RECEIPT.txt)

## 5. Finite ramification and the covering argument

**Theorem (hand proof and exact finite certificates, independent finite-point and covering audit).** For each recorded order-(6,9) germ, at least one coefficient of each operator is transcendental over $\mathbb C(t)$. Here algebraicity means ordinary algebraic-function dependence on $t$. The coefficient functions still solve nonlinear algebraic differential equations. No claim is made that every individual coefficient is transcendental.

### Why there are nine cases

At a finite nonzero point set $x=t-t_*$. For a Puiseux branch with a pole, define $s$ as the maximum pole order of an ordinary coefficient divided by $m-j$ over the three operators of orders $m=6,9,4$ and all their lower derivative indices $j$. If $s>1$, give $\partial$ weight $s$ and write the maximal faces as $x^{-ms}A_m(x^s\partial)$. The leading terms are nonzero multiples of $y^m$. At weight $(m+l-1)s+1$ the commutator of two faces has coefficient, up to a common sign, $s(m A_m A_l'-l A_m'A_l)$. This follows from the first Leibniz contraction. Derivation in $x$ raises pole order by at most one and the second contraction loses a further $s-1>0$. Subleading terms are lower as well. All right-hand sides are strictly lower: $2Q$ and $3P^2$ have weights at most $9s$ and $12s$. The scalar has weight zero.

Thus the logarithmic derivatives of the three monic-normalized $A_m$ divided by $m$ coincide. At any finite root their multiplicities are proportional to $6,9,4$. Since these integers are coprime, a shared root must have multiplicities at least $6,9,4$ respectively. All three faces are powers of one common monic linear polynomial. The coefficient at derivative order $m-1$ is holomorphic for each operator by the fixed leading monomial and adjoint parity. Its face entry vanishes. Hence the common linear polynomial is $y$ and all three faces are pure powers, contrary to the definition of $s$. We conclude $s\le1$. In particular $a,b,c$ in the divergence coordinates have pole orders at most $2,4,6$. Here “regular singular” describes the linear spectral equations in $t$; it does not assert a Painlevé property for the nonlinear coefficient system.

#### Leading exponents

At Fuchsian weight one, use $e=x\partial$ and the exact lowest layers $T_m=x^{-m}A_m(e)$, where each indicial polynomial has degree $m$. Absorb its nonzero leading scalar to make each monic. The three $T_m$ commute pairwise: a product at shift $-m-l$ is below the smallest possible shift of each right-hand side. In the skew Laurent ring in $x$ with rational coefficients in $e$, put $D=T_9T_4^{-2}=x^{-1}r(e)$. The rational function $r$ has degree one at infinity and is monic there. Every $T_mD^{-m}$ is shift zero and commutes with $D$, hence is a period-one rational function in $e$ and is constant. Consequently
\[
 A_m(e)=\prod_{i=0}^{m-1}r(e-i).
\]

All finite zeros and poles of $r$ lie in one coset $\alpha+\mathbb Z$. Indeed on each coset the total multiplicity of $A_m$ is $m$ times that of $r$, nonnegative. These totals for $r$ sum to one. On a coset of total zero, $A_m$ has no roots and convolution of the divisor of $r$ with $1+X+\cdots+X^{m-1}$ is zero. This forces the finite divisor there to vanish. Choose the smallest support index as zero on the remaining coset. Let $s_k$ be the cumulative divisor multiplicity through index $k$. Since $D^N$ has polynomial indicial coefficient for all sufficiently large $N$ in $\langle4,6,9\rangle$, the length-$N$ window differences $s_k-s_{k-N}$ are nonnegative. Taking a very long window ending at or starting after $k$ proves $0\le s_k\le1$. Therefore $S=\{k:s_k=1\}$ has minimum zero, is cofinite in the nonnegative integers, and is closed under $+4,+6,+9$. The roots of $A_m$ are simple, at the indices $S\setminus(S+m)$ translated by $\alpha$. They occupy exactly one index in each residue class modulo $m$.

Write $g$ for the number of holes of $S$ in $\mathbb N_0$. The sum of its first occupied indices in the $m$ residue classes is $m(m-1)/2+mg$. The subleading ordinary coefficient is holomorphic, so the coefficient of $e^{m-1}$ in the monic indicial polynomial comes just from the falling factorial $(e)_m$, giving sum $m(m-1)/2$. Hence $\alpha=-g$: **every indicial exponent is integral**. All eigenvalues of local spectral monodromy are one; this permits nontrivial unipotent monodromy from logarithms. Coefficient monodromy is a different question.

The semigroup has gaps $1,2,3,5,7,11$ and conductor 12. Enumerate the subsets of these gaps that can be holes and require the three root sets to be invariant under $e\mapsto m-1-e$ by adjoint symmetry. There are 17 closed semimodules and nine symmetric possibilities. For $P$ the explicit monic indicial polynomial is
\[
 (e)_6+\alpha_2(e)_2(e-4)_2+\beta_4 e(e-5)+\gamma_6,
 \qquad (\alpha_2,\beta_4,\gamma_6)=(a_{-2},b_{-4},c_{-6})/t_*^2 .
\]
The complete list of possible triples is
\[
 (0,0,0),\ (-6,-36,-144),\ (-18,-36,0),\ (-24,36,504),\
 (-30,0,0),\ (-36,144,576),\ (-42,0,0),\ (-60,720,0),\ (-84,756,5544).
\]
These are necessary types, with no local existence claim for a nonzero triple. At a nontrivial type, $a$ has a double pole with one of eight quantized leading coefficients. Its subleading coefficient is then fixed by the [local trace residue](evidence/CUBIC_CONTINUATION.md#local-residue-tests-for-a-rational-meromorphic-continuation). [Exact finite enumeration](evidence/check_cubic_pole_types.py)

### No ramification of a Puiseux branch over a nonzero finite point

Take any Puiseux-meromorphic solution of the physical identities near $t_*\ne0$ with the fixed leading terms, orders and adjoint parity. This includes every place of a hypothetical algebraic coefficient field. Put $x=t-t_*$. The [maximal pole-weight proof and indicial semimodules](evidence/CUBIC_MOVABLE_POLES.md) apply verbatim to Puiseux valuations: differentiation increases pole order by at most one; if the maximal slope exceeds one, the first Poisson coefficient forces all faces to be pure powers and gives a contradiction. At slope one take the exact homogeneous shift $-m$ in each order $m=6,9,4$. Even if every pole ratio is strictly below one, the fixed leading ordinary coefficient still contributes a nonzero multiple of $(e)_m$, with $e=x\partial_x$. The three normalized shift $-m$ pieces therefore fall under the nine enumerated indicial types.

Expand the solution in the distance $r$ above these leading shifts. Suppose $r>0$ is the first noninteger distance at which any of the three operators has a term. Such a least distance exists for Puiseux series. Every previous distance is integral. The coefficient at shift $-m-l+r$ of each physical commutator has only two terms, pairing one new coefficient with one leading coefficient. Previous integral terms cannot give a noninteger sum. On the right the $Q$ term or $P^2$ term would require distance $r-1$, and the scalar contributes only at an integer distance. Thus all three linear homogeneous commutator coefficients vanish. Scaling the leading polynomials independently to monic and the corresponding variations by the same constants preserves these homogeneous equations.

The new layer is $x^{r-m}u_m(e)$, with centered degrees $0,2,4$ for $P$, $1,3,5,7$ for $Q$, $0,2$ for $V$. The two highest ordinary coefficients in every operator are holomorphic fixed functions, so they give no noninteger term; the remaining parity is the formal adjoint rule on this individual shift. The [exact replay](evidence/check_cubic_puiseux.py) forms the full 17-by-9 coefficient matrix of
\[
 [x^{-m}A_m(e),x^{r-l}u_l(e)]+[x^{r-m}u_m(e),x^{-l}A_l(e)]
\]
using ordinary shifted products. The rows are centered output degrees, with no evaluation of the output as a function on a finite field. In each of the nine indicial types the nine rows chosen in [the Euler calculation](evidence/CUBIC_NEWTON_REPLAY.md) yield a determinant of degree 21 in $r$. The degree bound is the sum of the selected row weights minus the sum of the column weights, $59-38$. Indeed the coefficient of output degree $h$ in an input column of degree $j$ against a fixed opposite top degree $l$ has degree at most $j+l-h$ in $r$: both are affine translates of polynomial variables, so total degree in $r$ and the output variable is at most $j+l$. This also proves the degree bound after changing to centered output coordinates. Twenty-two exact rational values determine the polynomial, with two additional checks. All nine factorizations are in the [receipt](evidence/CUBIC_PUISEUX_RECEIPT.txt). None has a positive nonintegral rational root. In four cases a nonlinear irreducible factor occurs; at each such factor, row reduction in $\mathbb Q[r]/(f)$ also gives rank nine for the full matrix. This last test removes those candidate complex resonances as well.

Since $r$ would be a positive noninteger rational number, its layer must vanish, a contradiction. Every Puiseux branch with these identities at a finite nonzero point is therefore Laurent-meromorphic with integral exponents. This statement does not exclude genuinely non-Puiseux singularities of analytic continuation.

### The covering contradiction

If the coefficient tuple were algebraic, let $K$ be the finite extension of $\mathbb C(t)$ generated by its entries, and take its connected smooth projective curve. The identities, leading terms and adjoint constraints persist on every sheet. At every place over a finite $t_*\ne0$, all generators have Laurent expansions in $t-t_*$. Their generated completed field equals the base completed field, so the ramification index is one. At the chosen place over zero, ordinary Taylor regularity gives the same conclusion. Other places over zero have not been assumed regular.

For a degree-$n$ cover, let $r_0,r_\infty$ count the distinct points over zero and infinity. In characteristic zero the Riemann–Hurwitz formula becomes $2g-2=-r_0-r_\infty$, since these are the only possible branch values. Both counts must equal one. The unique point above zero then has ramification index $n$, but the chosen Taylor place has index one. Thus $n=1$. This contradicts the [infinity balance](evidence/CUBIC_INFINITY.md), which requires a ramification index divisible by seven at every Puiseux-meromorphic place over infinity. [Riemann–Hurwitz in characteristic zero, Stacks Project 0C1B](https://stacks.math.columbia.edu/tag/0C1B)

If just one member had all its coefficients algebraic, its [fractional-power recovery of the other member](evidence/CUBIC.md#convergence-and-individual-polynomiality) uses finitely many differentiations, field operations and fixed powers of $t$. Algebraic functions in characteristic zero are closed under differentiation. This would make the entire tuple algebraic. The contradiction applies to each member individually.

The argument uses formal existence, fixed order and leading terms, and the Taylor place at zero. It can be checked independently of the numerical lower radius and of the modular denominator calculations. The separate argument below establishes the existence of finite singularities. Their positions and local types remain unknown.

## 6. A finite first singularity

**Theorem (new hand proof, independent review pending).** Neither selected analytic pair can be holomorphic on the entire $t$ plane. In fact no branch of its physical triple can have all coefficients single-valued holomorphic on a full punctured neighborhood of infinity. If the actual pair admits a single-valued meromorphic continuation to the plane, it must have infinitely many finite poles. These conclusions impose no finite-order growth hypothesis. The exact first singularity and its local type remain open.

Use the two monic raw operators $P,Q$ and $V=(Q^2-P^3)/\lambda$, with the fixed orders, adjoint parities and exterior Euler shifts $(m,s_m)=(6,-4),(9,-6),(4,-2)$. The order and top coefficient of $V$ are proved over the initial germs and persist on continuation. Multiplying an operator by $t^{-s_m}$ leaves a polynomial in $E=t\partial_t$ with holomorphic coefficient functions on any such exterior annulus. Use centered coefficients $a_{m,j}$ as in [the Puiseux infinity calculation](evidence/CUBIC_INFINITY.md). The finite change of coordinates only differentiates coefficients and multiplies by fixed constants. The top ordinary Euler coefficients are fixed at $1,1,1/2$. Lower centered slots have degree $j\le m-2$, with positive weights $w=m-j$. If all the coefficient functions are meromorphic at infinity, a simultaneous Laurent profile there is excluded by the $5/7$ balance. To treat an isolated essential singularity we use the following elementary maximum-modulus argument.

### A joint envelope with controlled derivative scale

Suppose a finite list $a_i$ of functions is holomorphic throughout $|t|>r_0$, and attach positive weights $w_i$. Define
\[
 F(x)=\max\left(0,\max_i w_i^{-1}\log\max_{|t|=e^x}|a_i(t)|\right)
\]
with identically zero slots omitted. It is convex by the three-circles inequality on annuli. If some slot has an essential singularity at infinity, its exterior Laurent series has arbitrarily large positive powers. Cauchy's coefficient bound gives $F(x)/x\to\infty$. In particular $F$ is eventually strictly increasing. Its inverse $g$ on a terminal half-line is increasing, concave and unbounded; its one-sided derivatives decrease to zero. The last assertion follows from $F(x)/x\to\infty$.

There are heights $H\to\infty$ with $g'_+(H)\ge H^{-2}$. Otherwise integration of the upper bound on a terminal half-line would make $g$ bounded. On $[H/2,H]$ all slopes of $g$ are between $H^{-2}$ and a fixed constant $C$. Their total logarithmic variation is at most $\log(CH^2)$. Divide the interval, apart from a possible remainder, into disjoint intervals of length $2H^{1/3}$. One such interval has logarithmic slope variation $O(H^{-2/3}\log H)$, since the variations sum to at most the total. Use the interior endpoint one-sided derivatives, which also cover derivative jumps inside each interval. Write $y_\nu$ for its midpoint, $x_\nu=g(y_\nu)$, and $\sigma_\nu=1/g'_+(y_\nu)$. We have $\sigma_\nu\to\infty$, $\sigma_\nu\le H^2$, and $\sigma_\nu/e^{y_\nu}\to0$.

For each fixed bounded real $s$, inversion of the two nearly equal slope bounds gives
\[
 F(x_\nu+s/\sigma_\nu)-F(x_\nu)\longrightarrow s
\]
uniformly for $s$ in compact intervals. Indeed on the selected height interval all slopes of $g$ differ from $1/\sigma_\nu$ by a factor $1+o(1)$. The height margin $H^{1/3}\to\infty$ ensures that inverting any fixed $s$ stays in that interval. This selection uses unboundedness of the inverse on the entire log-radius half-line. It remains valid at infinite order.

Let $M_\nu=e^{F(x_\nu)}$. Choose $t_\nu$ on $|t|=e^{x_\nu}$ where one slot attains the weighted maximum, and pass to a subsequence on which its index is fixed. The functions
\[
 f_{i,\nu}(u)=M_\nu^{-w_i}a_i(t_\nu e^{u/\sigma_\nu})
\]
are defined on every fixed compact disk in $u$ eventually. Their absolute values are bounded there by $\exp(w_i(F(x_\nu+\Re u/\sigma_\nu)-F(x_\nu)))$. Montel compactness on exhausting disks gives simultaneous locally uniform limits, with convergence of all fixed derivatives. Every limit satisfies $|f_i(u)|\le e^{w_i\Re u}$ on the whole plane. By Liouville, $f_i(u)=c_i e^{w_i u}$. At least one $|c_i|=1$, by the maximizing choice and convergence at zero. No assumption that individual central indices or maximum points agree was used.

### The limiting commutator contradicts a nonzero lower face

Strip each exterior factor and substitute $E=M_\nu y$, dividing its Euler polynomial by $M_\nu^m$. Denote this by $A_{m,\nu}(u,y)$. It converges coefficientwise, locally uniformly with every fixed $u$ derivative, to
\[
 A_{m,\infty}(u,y)=e^{mu}A_m(e^{-u}y).
\]
Indeed the top centered contribution from slot $j$ is $2^jc_i e^{(m-j)u} y^j$. Every drop of $h$ powers of $E$ in the centered-to-ordinary conversion introduces at most $h$ Euler derivatives on that coefficient, hence costs $O(((1+\sigma_\nu)/M_\nu)^h)$. The constant top layers give fixed nonzero leading coefficients. There is no term of degree $m-1$ in the limit, and at least one lower coefficient is nonzero.

For any pair of the operators, multiply its commutator by $t^{-s_m-s_l}$ and normalize by $\sigma_\nu M_\nu^{m+l-1}$. The term with zero Euler-symbol derivatives cancels identically. A term with $h$ contractions in the forward product, after this normalization, is
\[
 \frac{(\sigma_\nu/M_\nu)^{h-1}}{h!}\,
 (\partial_y^h A_{m,\nu})(\partial_u+s_l/\sigma_\nu)^h A_{l,\nu}.
\]
This is the exact Leibniz rule for a right Euler polynomial, since the exterior factor of the right operand shifts its logarithmic derivative by $s_l$. The reverse product uses the exchanged indices. Only $h=1$ survives. At $u=0$ it gives
\[
 l A_m' A_l-m A_m A_l'.
\]
The physical right sides tend to zero. For $[P,Q]=\lambda$ this is because $|\lambda t_\nu^{10}|/(\sigma_\nu M_\nu^{14})\to0$ by $F(x_\nu)/x_\nu\to\infty$. For $[P,V]=2Q$ the exterior shifts already match and $Q$ has order $6+4-1=9$, so division by $\sigma_\nu$ suffices. Those two equations alone yield proportional logarithmic derivatives for all three faces. Equivalently the third right side $3P^2$ in $[Q,V]$ also tends to zero after normalization, since its exterior shift matches and $t^8P^2/M_\nu^{12}$ stays bounded by the same product formula.

The polynomials $A_6,A_9,A_4$ are all nonzero with exact respective degrees $6,9,4$. At any finite root their multiplicities divided by $6,9,4$ must coincide. The three orders have gcd one. Consequently they are fixed scalar multiples of the sixth, ninth and fourth powers of a single monic linear polynomial. The absent $m-1$ coefficients force this linear polynomial to be $y$. This contradicts the nonzero lower coefficient. Thus the essential-singularity alternative is impossible, including when different slots dominate along other radii.

### Consequences for the actual first Taylor singularity

If all coefficients of either normalized member were entire, fractional-power recovery gives entire coefficients of the other. Its finite recursion uses only differentiation, products and division by constants and powers of $t$; the analytic germ at zero removes those possible poles. The resulting triple would be holomorphic on every exterior annulus, a contradiction. The common minimum Taylor radius is therefore finite for each seed. The earlier certified lower bounds are 0.5173 for consecutive and 0.5165 for gapped. At least one coefficient has a genuine singular boundary point, and the fivefold symmetry carries it to five distinct boundary points. At each radius the union of singular boundary points of the two operators agrees: at a nonzero point, the two differential recoveries preserve local holomorphy in either direction. No upper numerical bound or pole classification for the actual first point follows here.

For the same reason a single-valued meromorphic continuation of either member to $\mathbb C$ with only finitely many poles would give a joint holomorphic exterior annulus. Thus any global single-valued meromorphic continuation must have infinitely many poles. The [nine local types](evidence/CUBIC_MOVABLE_POLES.md) restrict such poles. This theorem does not prove global meromorphy or the Painlevé property.

## Verification and reproduction

The Lean kernel checks formal existence for both seeds. For this paper it also checks the elimination of every supercritical face from the three coefficient equations in Section 4, the nonzero seventh-power equation at the critical weight, and the numerical Riemann–Hurwitz contradiction given the two fibre multisets and their degree and ramification identities. The hypotheses of those three lemmas are derived in the text. The analytic estimates, derivation of the face equations, classification of the nine finite types, and application of Riemann–Hurwitz to the coefficient field are hand arguments. Section 6 is a new analytic proof awaiting specialist review. [Lean source](evidence/CubicAnalyticInfinity.lean) · [Kernel output](evidence/CubicAnalyticInfinity.log) · [Independent finite-point and covering audit](evidence/CUBIC_FINITE_COVER_AUDIT.md).

From the workspace root, using the pinned project and Python dependencies listed in the formal replay:

~~~powershell
cd research/astra-dec05/formal
./check_local.ps1 -Module CubicAnalyticInfinity
python -B check_cubic_radius_tail.py --cutoff 32
python -B check_cubic_spectral_monodromy.py
python -B check_cubic_infinity.py
python -B check_cubic_puiseux.py
python -B ../modules/audit_cubic_puiseux.py
~~~

## Supplement. Cubic coefficients beyond linear differential equations

### A non-D-finite coefficient in each operator

Fix either the consecutive or the gapped analytic germ of Paper 16. Each of its two differential operators, of orders six and nine, has at least one coefficient satisfying no nonzero homogeneous linear ordinary differential equation with coefficients in ℂ(t). Such a coefficient is called non-D-finite. The conclusion applies separately to each of the four operators. Which coefficient witnesses it in any given operator remains open.

The argument assumes all coefficients of one operator are D-finite. Finite reciprocal formulas transfer this property to its partner. The differential Galois group of their minimal linear equations would then have unipotent identity component. The finite-point indicial calculations constrain monodromy on a quotient of the solution space. On this quotient, continuation around infinity must preserve the recorded leading amplitude. The infinity balance instead multiplies its nonzero value by a primitive seventh root of unity.

This is a hand proof with two independent internal mathematical reviews. Lean checks the formal constructions and selected scalar identities. The nonlinear differential equations for the germs continue to hold. [Full proof](evidence/CUBIC_DFINITE.md) · [First independent review](evidence/CUBIC_UNIPOTENT_MONODROMY_AUDIT.md) · [Second independent review](evidence/CUBIC_DFINITE_INDEPENDENT_AUDIT.md)

### Rational expressions in linear solutions

A follow-on hand proof shows that no Picard–Vessiot field of any finite-rank linear system over ℂ(t) contains all coefficients of either member of either seed. This excludes rational expressions in fundamental solutions and their derivatives. Allowing denominators matters. For example, 1/(1−exp(t)) belongs to such a field but has infinitely many poles and is non-D-finite. An independent end-to-end internal review checked the specialization and local obstructions. [PV-field proof](evidence/CUBIC_NO_LINEAR_REPRESENTATION.md) · [End-to-end review](evidence/CUBIC_PV_GLUING_AUDIT.md) · [Primary-source comparison](evidence/CUBIC_PV_PRIOR_ART.md)

Beals and Sattinger include the normalized order-(6,9) string equation. Nishioka proves a related field exclusion for a scalar second-order equation. A reduction taking these fixed germs to that scalar equation remains unknown. Historical priority is open.

### Algebraic expressions in linear solutions

For each operator, some coefficient is transcendental over the field generated by solutions of all finite-order linear equations over ℂ(t), in a common differential extension with constants ℂ. Every algebraic formula uses only finitely many such solutions. The hand proof shows that a hypothetical finite algebraic cover arising from these coefficients is unramified along every divisor of the affine Picard–Vessiot torsor. Étale descent would then put the tuple in an ordinary Picard–Vessiot field, already excluded. An independent end-to-end review checked how these steps combine. The statement leaves open towers of linear systems over successively enlarged fields. [Algebraic-over-PV proof](evidence/CUBIC_NO_ALGEBRAIC_LINEAR_REPRESENTATION.md) · [Divisor audit](evidence/CUBIC_PV_DIVISOR_AUDIT.md) · [Descent audit](evidence/CUBIC_ETALE_PV_DESCENT_AUDIT.md) · [End-to-end algebraic review](evidence/CUBIC_ALGEBRAIC_PV_COMPOSITION_AUDIT.md)

### Analytic continuation

A separate hand proof, independently audited, shows that the two operators of each seed have the same finite minimum Taylor radius. The certified lower bounds are 0.5173 for the consecutive seed and 0.5165 for the gapped seed. Each first boundary circle contains at least five singular points. If either member continues holomorphically throughout a punctured disk on a finite cover of a nonzero finite point, every coefficient descends meromorphically there. A genuine singularity under this hypothesis is a pole. Whether a first boundary singularity admits such a continuation remains open. [Finite-radius and finite-sheet proof](evidence/CUBIC_FINITE_RADIUS.md) · [Independent analytic review](evidence/CUBIC_FINITE_RADIUS_AUDIT.md)
