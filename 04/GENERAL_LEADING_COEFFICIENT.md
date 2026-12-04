# Two general restrictions on a vanishing leading coefficient

Work in characteristic zero over the algebraically closed field ℂ. Normalize the scalar commutator to one. Both differential orders are positive.

## A prime differential order suffices, including noncoprime partners

In the regular formal ring, if either order is prime then both leading coefficients are units.

Here is a self-contained endpoint argument. For a nonzero operator with coefficients $f_i$, let $W(s)=\max_i(i+s v(f_i))$ for $-1\le s\le0$, ignoring zeros. If both endpoint weights at $-1$ were nonpositive, both operators would preserve all $(t^j)$ and act by scalars on their one-dimensional successive quotients, impossible for commutator one. Choose the operator $B$ with endpoint weight at least one. Its weight stays at least one throughout the interval. For the other operator $A$, start at $s=0$ where its weight is positive. While this holds inside the interval, the weight of a possible first bracket term is $W_A+W_B-1-s>0$. Away from ties, write the two maximizing monomials as $t^h\xi^i,t^k\xi^j$. The coefficient of that term is a nonzero common scalar times $ik-jh$, hence $ik=jh$. Indeed each additional differentiated factor in the product rule loses a further $1+s>0$. Consequently $W_A/W_B$ is constant on each such interval. Continuity extends the same positive ratio across ties, prevents $W_A$ reaching zero, and gives the ratio of the differential orders at the endpoint. If the orders are coprime and both leading coefficients vanish, the endpoint weights would therefore be positive integers in the order ratio, each strictly less than its respective order. This is impossible.

For prime order $p$, the remaining partner orders are multiples of $p$. For order $n=jp$, the top commutator coefficient gives $q_n=c p_p^j$, where $p_p$ denotes the leading coefficient of the order-$p$ operator and $c$ is a nonzero constant. Subtract $cP^j$ from $Q$. The order strictly drops, the commutator stays one, and all coefficients remain regular. Repeat while the new order is a multiple of $p$. The remainder cannot be a function: a nonconstant function has commutator of order $p-1>0$ with $P$, and constants commute. Thus the final positive order is coprime to $p$. The endpoint argument forces the leading coefficient of the unchanged $P$ to be a unit. The original top-coefficient relation forces the same for the original $Q$. If only one original coefficient were assumed to vanish, that relation would already force both to vanish.

The same descent plus the existing $(4,6)$ theorem covers $(4,8)$ and $(6,6)$. After leading-power subtractions the possible orders below eight paired with four are coprime to four, or two, four, or six. The order four is removed again. Below six paired with six the possibilities are one through five, each coprime to six or covered by the prime-order result or the $(4,6)$ theorem.

## Exact global test for the first residue obstruction

Let $p(u)$ be a nonconstant **polynomial** leading coefficient of an order-$m$ operator with a scalar-commutator partner over $ℂ(u)$. Write $p=c\prod_i(u-a_i)^{e_i}$, $s=\#\{a_i\}$, $d=\deg p$. There must be a polynomial $A$ satisfying

$$
 m p A'-p'A=mp. \tag{1}
$$

In fact equation (1) is equivalent to exactness of $du/r$ on the cyclic cover $r^m=p$. The [commutator residue identity](ORDER_46.md) gives a primitive $F$ of $1/r$ in $ℂ(u,r)$ using the residue of $P^{-1/m}$. The argument for the fourth root applies with $m$ in place of four. Then $rF$ satisfies $A'-(p'/mp)A=1$; taking its normalized field trace gives a rational solution, since derivation commutes with field trace in characteristic zero. Conversely $A/r$ is a primitive. At an ordinary point a pole of $A$ gives an uncancelled derivative pole. At a root of multiplicity $e$, a pole of order $l>0$ has nonzero leading multiplier $-l-e/m$. Thus $A$ is polynomial and must vanish at each root of $p$. Its zero there is simple and $A'(a_i)=1/(1-e_i/m)$. In particular $e_i=m$ is impossible. All other zeros are simple with derivative one.

If $s\ge2$, comparing the highest term in $1$ gives

$$
m\mid d,\qquad \deg A=d/m\ge s.
$$

This holds for **mixed small and large multiplicities** too. For arbitrary $s\ge2$ and concrete $p$, solving (1) for the $d/m+1$ coefficients of $A$ is a complete finite linear test of this residue obstruction. Passing it is necessary for existence of the operators.

**Two distinct roots, complete classification for this obstruction.** When $p=c(u-a)^h(u-b)^k$ with distinct $a,b$ and positive $h,k$, exactness holds precisely when

$$
m\nmid h,\qquad m\nmid k,\qquad h+k\in m\mathbb Z,\qquad h+k\ge 2m .
$$

The last two conditions follow from the degree result. If $h/m=H$ is an integer, the residue at $a$ on the cover is a nonzero constant times the coefficient of degree $H-1$ in the Taylor series of $(u-b)^{-k/m}$ about $a$. This coefficient is nonzero since $k/m>0$. Interchange the roots for the other exclusion. Conversely put $v=(u-a)/(u-b)$; the differential becomes a constant times $v^{-h/m}(v-1)^{(h+k)/m-2}dv$. The second factor is polynomial. No exponent in the product is minus one, so each monomial integrates on the cover. Indeed $v^{h/m}$ belongs to the cover up to a nonzero constant times a rational factor, as follows from $r=(u-b)^{(h+k)/m}v^{h/m} c^{1/m}$.

**Homogeneous application.** At $R=r_0\ne0$, the leading coefficient of the degree-one homogeneous operator is proportional to $u^{m+1}(2-r_0u)^{m+1}g_m((2-r_0u)/3)$. It has at least two distinct roots. Its degree is $2m+2+\deg g_m$. Thus $m\mid(\deg g_m+2)$ is necessary, in addition to $2+(2+\deg g_m)/m\ge s$. If those are its only two roots, neither multiplicity may be divisible by $m$. These tests exclude whole families at arbitrary order. They do not close the general local lemma for two composite orders.

## Classification at the minimum possible homogeneous degree

Take $m\ge3$ and rescale the independent variable so the compulsory roots are $a,b$, with $a\ne b$. The first possible degree is $3m$, or equivalently $\deg g_m=m-2$. There can be at most three distinct roots.

* With exactly two roots, both multiplicities are strictly between $m$ and $2m$ and sum to $3m$. Every such distribution passes (1) by the two-root classification.
* With a third root, write the endpoint multiplicities as $m+i,m+j$, where $i,j>0$. The remaining root has multiplicity $m-i-j>0$, and its position is forced to be
  $$
  c=\frac{i a+j b}{i+j}.
  $$
  Conversely every such choice passes (1).

Indeed the polynomial $A$ has degree three; in the three-root case its only zeros are $a,b,c$. The partial fraction residues of $1/A$ there must be $-i/m,-j/m,(i+j)/m$. Their sum is zero. Their first moment also vanishes because $1/A=O(u^{-3})$, forcing the displayed formula. Conversely, with that $c$ the sum of the three prescribed simple fractions has constant numerator over $(u-a)(u-b)(u-c)$. The numerator is nonzero because the residues are nonzero. Its reciprocal gives a cubic $A$ with the required slopes. Then $A'-(p'/mp)A-1$ vanishes at each of the three roots and has degree at most two, so it is identically zero.

If the order gcd is two and $\deg p=3m$, each multiplicity is a multiple of $m/2$ by the leading commutator equation. The two compulsory roots already consume at least $3m/2$ each. Hence the only leading polynomial at that degree is a scalar multiple of $((u-a)(u-b))^{3m/2}$. This identifies the triple-root shape across all order pairs of gcd two, for this minimum homogeneous degree. It does not exclude a lift at orders beyond the proved $(4,6)$ case.

[Exact linear-system verifier](check_leading_residue.py)

## Homogeneous pairs of order gcd two beyond minimum degree

Write $p=cg^{m/2}$ on a nonzero fibre, with $g$ polynomial, and set $N=\deg p/m$. The two compulsory roots are $0,2/r$. Measure multiplicities below in $g$. Each compulsory root has multiplicity at least three by divisibility and the homogeneous form. Every other root is a regular point on the punctured line and also has multiplicity at least three, by the [coprime endpoint theorem](COPRIME_ENDPOINT.md). Thus $\deg g=2N$ and the number of distinct roots is at most $\lfloor 2N/3\rfloor$.

* At $N=4$ only the two compulsory roots occur. The two-root exactness criterion rules out $(4,4)$ and leaves $(3,5)$ in either order.
* At $N=5$ two roots allow precisely $(3,7)$ and $(5,5)$ up to permutation. Three roots require $(3,3,4)$, and the root of multiplicity four must be the midpoint of the other two. The midpoint configuration passes the residue test. There are no further configurations at these degrees. The statements concern possible leading terms only.

**Proof of the midpoint rule and a test in arbitrary degree.** More generally, suppose $g$ has exactly two roots of odd multiplicity and all others have even multiplicity. Exactness of $du/\sqrt{g}$ is then equivalent to the following conditions, one per even root $c$ of multiplicity $2l$:
$$
[t^{l-1}]\prod_{a\ne c}(c-a+t)^{-v_a(g)/2}=0 .
$$
Indeed, after removing square factors the cover is $w^2=(u-a)(u-b)$ for the two odd roots. It is rational, as seen by taking $w/(u-a)$ as parameter. A rational differential on the projective line is exact precisely when its partial fractions have no simple-pole terms. At an odd root the covering involution fixes the point and negates the differential, forcing residue zero. At infinity $\deg g=2N$ with $N\ge3$, so the differential is regular. At an even root the two residues are opposite nonzero scalar multiples of the displayed coefficient (which may vanish). This proves necessity and sufficiency for exactness. For multiplicities $(3,3,4)$ this gives $1/(c-a)+1/(c-b)=0$. After sending $a,b$ to $0,1$, the polynomial $A=-2u(u-1)(2u-1)(8u^2-8u+1)$ satisfies $2gA'-g'A=2g$ at $c=1/2$, which also checks sufficiency directly.

## Two odd roots and any number of quadruple roots

Suppose $g$ has precisely two odd roots, of orders $2i+1,2j+1$ with $i,j\ge1$, and all its other roots have multiplicity four. Normalize the odd roots to $+1,-1$ respectively, and let $H$ be the monic polynomial with the other $l$ roots as simple zeros. The first residue obstruction passes **if and only if** $H$ is the monic normalization of the Jacobi polynomial $P_l^{(i-1/2,j-1/2)}(u)$. This determines all the remaining root positions, even when complex positions are allowed initially.

At a root $c$ of $H$, the even-root criterion above takes the logarithmic derivative of all the other factors and gives
$$
\frac{i+1/2}{c-1}+\frac{j+1/2}{c+1}
  +2\sum_{d\ne c,\ H(d)=0}\frac1{c-d}=0 .
$$
The sum including the factor two is $H''(c)/H'(c)$. Thus $H$ divides $(u^2-1)H''+((i+j+1)u+i-j)H'$. Leading coefficients give the quotient $l(l+i+j)$. On polynomials the differential expression is triangular in the monomial basis, with distinct diagonal entries $k(k+i+j)$, $0\le k\le l$. Hence a unique monic eigenpolynomial exists. The displayed equation is the Jacobi differential equation with the indicated parameters. Its eigenpolynomial has only simple roots away from the endpoints, since a multiple zero at an ordinary point would give a nonzero lowest term from $H''$. A zero of order $v>0$ at $+1$ would give a nonzero lowest coefficient proportional to $v(2v+2i-1)$, and the same argument at $-1$ uses $j$. This proves existence and both directions of the criterion. [Jacobi differential equation, NIST DLMF](https://dlmf.nist.gov/18.8)

For two triple roots ($i=j=1$), this is the Chebyshev polynomial of the second kind $U_l$ up to scale. Its roots are $\cos(k\pi/(l+1))$ for $1\le k\le l$. Thus the midpoint at $l=1$ belongs to an infinite family. For a direct check put $k=l+1$, $s^2=u^2-1$ and $g=(u^2-1)^3U_l^4$. An explicit primitive is $-T_k/(k s U_l)$: substituting $u=\cosh v$ makes $T_k/(sU_l)=\coth(kv)$ and differentiation gives $du/\sqrt g$. This identity verifies exactness for arbitrarily large degrees. A compatible leading coefficient is necessary for a homogeneous operator pair; these primitives do not construct the lower coefficients. [Runnable exact checks](check_leading_residue.py)

## Finiteness at every fixed homogeneous degree for order gcd two

There are only finitely many possible $g$ passing the residue test at each fixed $N$, up to affine changes of $u$ and a nonzero scalar. This also holds with the two compulsory roots fixed pointwise, up to a scalar. All root multiplicities $e_1,\ldots,e_s$ here are at least three, as proved above.

Take the degree-$N$ polynomial $A$ from $2gA'-g'A=2g$, and put $F=A^2/g$, scaled to have limit one at infinity. Then $F'/F=2/A$. At every root of $g$, $A$ has a simple zero; there $F$ has pole order $e_i-2$. All remaining $N-s$ zeros of $A$ are simple, and there $F$ has a double zero. At finite points outside those sets, $F$ is unramified by its logarithmic derivative. At infinity, $F-1$ has a zero of order $N-1$, by integrating its logarithmic derivative. Thus $F$ is a rational map with only the three possible branch values $0,1,\infty$. Its degree is $M=2(N-s)$ and its ramification over those values is respectively
$$
(2^{N-s}),\qquad (N-1,1^{M-N+1}),\qquad(e_1-2,\ldots,e_s-2).
$$
In particular $N\ge 2s-1$. Conversely take a map with these data, putting the unique ramified point above one at $u=\infty$ ($N\ge3$). Define $A=2F/F'$ and $g=A^2/F$. At a finite zero or pole of $F$, $A$ has a simple zero. At the double zeros of $F$, $g$ is regular and nonzero; at the poles of orders $e_i-2$, it has zeros of orders $e_i$. There are no other finite poles or zeros of $g$. At infinity $A$ has pole order $N$, so $g$ is polynomial of degree $2N$. Logarithmic differentiation recovers $2gA'-g'A=2g$. This proves the correspondence at the level of the residue equation.

For finiteness, remove the three branch values. Labelling one ordinary fibre attaches to each degree-$M$ connected cover two permutations of $M$ letters, the monodromy around zero and one. These determine the cover up to isomorphism by path lifting since the twice-punctured plane has free fundamental group on those loops. The isomorphism is holomorphic in the local target coordinate and extends at the punctures by the local branched-cover model. For maps from the sphere it is therefore Möbius; fixing the marked point above one makes it affine. There are finitely many permutation pairs, and only finitely many choices of two distinct marked roots to send to the two compulsory positions. Thus at fixed degree there is no continuous family of leading shapes after normalization. No bound on $N$, nor any sufficiency for the full commutator, follows from this argument.
