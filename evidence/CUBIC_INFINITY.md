# The two cubic analytic pairs cannot continue rationally

**Claim.** The two analytic order-(6,9) pairs with the prescribed monic raw leading terms cannot both have rational coefficient functions over $\mathbb C(t)$. The calculation is local at infinity. More strongly, any simultaneous Puiseux-meromorphic branch there has the forced growth weight $5/7$ below, and its ramification index in the variable $t$ is divisible by seven. This local balance allows sevenfold ramification. The finite-point and covering argument excludes a global algebraic coefficient tuple. It does not locate the first finite singularity.

## Coefficient field and filtration

Use $E=t\partial_t$. At the rational endpoints the self-adjoint $P$, skew-adjoint raw $Q$ and self-adjoint $V=(Q^2-P^3)/\lambda$ have orders $6,9,4$ and leading coefficients $t^2,t^3,t^2/2$ respectively. In the Euler basis put
\[
 P=t^{-4}\mathcal A(t,E),\quad Q=t^{-6}\mathcal B(t,E),\quad V=t^{-2}\mathcal C(t,E).
\]
Their leading Euler coefficients are the constants $1,1,1/2$. The three physical relations used here are $[P,Q]=\lambda\ne0$, $Q^2-P^3=\lambda V$, $[P,V]=2Q$. They follow from the selected pair and the proved order of V.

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

## The only possible weight at infinity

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

For at least one occupied centered slot, the coefficient then has growth degree $5(m-j)/7$ in $t$. The possible gaps $m-j$ are $2,4,6,8$. Every such rational exponent has denominator seven. Thus the Puiseux ramification index is divisible by seven, and a Laurent-meromorphic branch at infinity is impossible, even without assuming global fivefold symmetry at infinity. In particular there is no rational pair. Both reciprocal differential recoveries in the cubic proof preserve $\mathbb C(t)$, since the normalized top terms require division only by constants and powers of $t$. Thus **each** member of each seed pair has at least one nonrational coefficient. The obstruction applies independently of the denominator-prime route.

A rational continuation would be meromorphic at all finite points and unramified at infinity. This argument rules out its infinity behavior. A nonrational meromorphic function on the plane may have an essential singularity at infinity. The exterior rescaling proof excludes an isolated essential infinity for the triple and forces a finite singularity in each pair. The infinity audit checks vanishing lower faces and both directions of recovery.


## The seven leading branches at the critical weight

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
The symbolic replay checks these formulas and all three leading commutators. This distinguishes seven nonzero leading branches for either fixed nonzero scalar. The divergence coefficient at order four grows as $a t^{10/7}$, since its coefficient in the scaled Euler operator differs from the divergence coefficient only by a fixed constant. A positive circuit in the $t$-argument multiplies this leading determination by $\exp(2\pi i\,10/7)$. This is necessary monodromy **if** a Puiseux branch at infinity exists. No actual continuation to that branch is asserted. Output
