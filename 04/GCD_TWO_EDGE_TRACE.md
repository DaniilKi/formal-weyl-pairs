# The local leading-coefficient lemma for every pair of orders of gcd two

**Exceptional (16,12) polynomial status.** The [global obstruction](QUARTIC_POLYNOMIAL_EXCLUSION.md) excludes every polynomial realization of the slope-three branch. The [all-orders construction](#an-all-orders-regular-formal-pair-of-orders-16-and-12) realizes this branch over a degree-24 number field in regular formal differential operators.

**Current scope.** Gcd two is settled in full. For gcd three the final section excludes slope two, leaving only slope $1/3$; the subsequent [exact regular order-(6,9) construction](GCD_THREE_REGULAR_PAIR.md) realizes that slope and disproves the unrestricted leading-unit assertion.

Let $P,Q\in\mathbb C[[t]][\partial_t]$ have positive orders $m,n$ with $\gcd(m,n)=2$. If $[P,Q]=1$, both leading coefficients are units. There is no upper bound on either order. The obstruction comes from an algebraic differential on the shared quadratic edge.

## The edge forced by a hypothetical zero

Write $m=2a,n=2b$, with $a,b$ coprime. The leading commutator coefficient ties the leading coefficients, so both vanish if either does. Write their valuations as $ah,bh$ for a positive integer $h$. The [weight-ratio argument](GENERAL_LEADING_COEFFICIENT.md) gives positive endpoint weights in the ratio $a:b$ for $wi-v_t(f_i)$ at $w=1$. They are strictly below the orders, hence equal $a,b$. The [coprime endpoint theorem](COPRIME_ENDPOINT.md) makes the lowest shifts pure derivatives of these orders. For $w>1$ sufficiently close to one, unique maximizing indices are therefore $a,b$ with coefficient valuations zero.

The ratio of weights stays $a:b$ for $1<w<\infty$ by the same weight argument (divide both weights by $w$ to use its parameter $-1/w$). Differentiating the piecewise-linear maxima away from ties shows that their maximizing indices have ratio $a:b$. Their only possible values are $(a,b)$ and $(2a,2b)$, since the weights are positive and the coefficients regular. For sufficiently large $w$ the maximum is attained at top order. The unique change therefore takes place at $w=h>1$, by equating $aw$ with $2aw-ah$. This also rules out $h=1$. Put $Y=t^h\xi$. At this edge the symbols are $t^{-ah}F(Y)$ and $t^{-bh}G(Y)$ with respective lowest degrees $a,b$ and highest degrees $2a,2b$. The first Poisson bracket vanishes: its possible weight $(a+b)h-(h-1)$ is positive. Thus $aFG'-bF'G=0$. Factoring over $\mathbb C$ shows, after harmless scalar normalizations, $F=H^a$, $G=H^b$, where $H=\gamma Y^2+\beta Y$ and $\gamma\beta\ne0$. In particular $H$ has two distinct simple roots. The scalar commutator after scaling remains nonzero, say $\kappa$.

## A trace in a completed algebra of symbols

Let $K=\mathbb C(Y,s)$ with $s^h=H(Y)$ and use the unique extension of $d/dY$ to this algebraic field. Work in $K((t))$. Introduce the two commuting derivations corresponding to differentiation in the original independent coordinates $(\xi,t)$:
$$
 D_\xi=t^h\partial_Y,\qquad D_t=\partial_t|_Y+hYt^{-1}\partial_Y .
$$
The commutator of these derivations is zero on $t,Y$ and thus on the separable algebraic extension. Define the left-normal product
$$
 A*B=\sum_{j\ge0}\frac{1}{j!}(D_\xi^j A)(D_t^j B).
$$
The $j$th summand gains at least $j(h-1)$ in the $t$ exponent relative to the sum of the input valuations, so each coefficient is a finite sum. The product is associative: expanding either parenthesization by Leibniz gives the same terms indexed by the three numbers of differentiations between each pair of factors, with the same factorial denominators, using commutation of the derivations. It extends the Ore product exactly on left-normal differential symbols, under $\partial_t\mapsto t^{-h}Y$ and coefficient multiplication by functions of $t$. In particular the original scalar commutator holds in this algebra. The lowest $t$ term of a product is the ordinary product of the lowest terms.

Define a linear map to algebraic differentials modulo exact differentials by
$$
 \mathcal T(A)=\big[([t^{h-1}]A)\,dY\big]\in\Omega^1_{K/\mathbb C}/dK .
$$
It kills both derivations. For $D_\xi A$ the relevant coefficient is the $Y$ derivative of $[t^{-1}]A$. For $D_t A$ it is $h(f+Yf')$, with $f=[t^h]A$. It follows by ordinary integration by parts in this quotient that it kills all star commutators. Indeed
$$
 \mathcal T((D_\xi^j A)(D_t^j B))
   =(-1)^j\mathcal T(A D_\xi^jD_t^j B)
   =\mathcal T((D_\xi^j B)(D_t^j A)).
$$
The formula is termwise legitimate by the positive valuation gain above.

## A commuting element with nonzero trace

The lowest term of $P$ is $t^{-ah}H^a$. There is a star root $Z$ with $Z^{*ah}=P$ and lowest term $t^{-1}s$. To construct it, determine the next coefficient at increasing integer distances from the leading exponent. At each distance the unknown coefficient has multiplier $ah\,s^{ah-1}$, a nonzero field element. Differentiated products involving that new coefficient have strictly larger distance, so the recursion gives an element of $K((t))$. The same leading-term recursion gives a two-sided star inverse; the recursively constructed left and right inverses coincide by associativity. Thus $A=Z^{*-(h-1)}$ commutes with $P$ and starts with $t^{h-1}s^{-(h-1)}$. The commutator identity $[P,Q*A]_* =\kappa A$ would force
$$
 0=\mathcal T(A)=[H^{-(h-1)/h}\,dY].
$$

This differential is not exact. Write $\theta=(h-1)/h$. If $df=s^{-(h-1)}dY$ for $f\in K$, then $s^{h-1}f$ solves $B'-\theta(H'/H)B=1$. Taking the normalized field trace to $\mathbb C(Y)$ gives a rational solution, since differentiation commutes with the trace in characteristic zero. At a finite point away from the roots of $H$, a pole cannot cancel its derivative. At a simple root a pole of order $l>0$ gives nonzero leading multiplier $-l-\theta$. Hence $B$ is polynomial; the simple poles of $H'/H$ force it to vanish at both roots. It must have degree $d\ge2$, but the leading term on the left at degree $d-1$ has coefficient $(d-2\theta)\operatorname{lc}(B)\ne0$, since $2\theta<2$. This contradicts the constant right side and proves the theorem.

## Other orders and the original algebra

If one order is four, the result now holds for every positive partner order. Odd partner orders are coprime to four; orders congruent to two modulo four have gcd two. For a multiple of four subtract the constant multiple of the appropriate power of the order-four operator that cancels the leading coefficient. Repeat if needed. A function commutes or gives a commutator of order three, so the remainder has a positive order covered above. The top-coefficient equation transfers the unit conclusion back to the original partner.

Completion at any point of the punctured line gives the same conclusions for $D(\mathbb G_m)$. In particular these order classes cannot give the homogeneous construction with its forced leading zero at $u=2/r$. The nonhomogeneous rank-two witness has unit leading coefficients on the nonzero fibres and is consistent with this result. The coprime endpoint and quadratic-edge reduction used here do not treat general gcd greater than two.

## Every gcd gives only finitely many possible positive leading slopes

For each $d=\gcd(m,n)>1$, the possible positive values of $v_t(p_m)/m=v_t(q_n)/n$ lie in a finite, effectively computable set depending only on $d$. For $d=3$ this set is $\{1/3,2\}$. These are necessary alternatives. The argument does not construct pairs realizing them.

**Trace at a rational edge.** At any change of maximizing index for $w>1$ use $Y=t^w\xi$, and let $t^{-p}F(Y)$ be the symbol of $P$ at that weight. Both $w$ and $p>0$ are rational. The preceding trace construction extends by using Laurent series in $t^{1/e}$, taking a common denominator for the exponents required. The gain per differentiation is $w-1>0$, and the trace extracts $[t^{w-1}]$ times $dY$. The same two integration-by-parts calculations hold verbatim with $h$ replaced by $w$. For $\theta=(w-1)/p$ take the star power $P^{-\theta}$ after adjoining the necessary root of $F$ and enlarging $e$ for its leading $t$ power. Its trace forces $F^{-\theta}dY$ to be exact. The normalized field trace as above gives a rational solution $A'-\theta(F'/F)A=1$. At a root of multiplicity $l$ a pole of order $j$ in $A$ would have leading multiplier $-j-\theta l\ne0$. Thus $A$ is polynomial and vanishes at every distinct root. If $F$ has at least two distinct roots, then $\deg A\ge2$; comparison of leading powers gives
$$
 N=\theta\deg F\in\mathbb Z,\qquad N\ge \#\{\text{distinct roots of }F\}\ge2 .
$$

**Enumerating the edges.** Put $m=ad,n=bd$, $\gcd(a,b)=1$. With a vanishing leading coefficient the positive endpoint weights at $w=1$ are $ak,bk$ for some $1\le k<d$. On an open interval of unique maxima, the weight-ratio result forces indices $(ai,bi)$ and valuations $(av,bv)$ for integers $i,v$, $1\le i\le d$, $v\ge0$. Just above $w=1$ we have $v=i-k$. For $k=1$ the coprime endpoint theorem forces $i=1$; otherwise retain all $k\le i\le d$ as necessary candidates.

At an edge from $i$ to $j>i$, the polynomial $F$ has lowest degree $ai>0$ and highest degree $aj$. Thus zero and at least one nonzero point are roots. The trace requires
$$
 j(w-1)=N(iw-v),\qquad v_{\rm next}=v+(j-i)w\in\mathbb Z.
$$
Here $2\le N<j$. Indeed $D=(iw-v)/(w-1)$ starts above one, being $i+k/(w-1)$ on the first interval. At an edge $D=j/N$ and $D$ is continuous. On the next interval it lies between its value at the edge and its limit $j>1$ as $w\to\infty$, by the formula $D=j+(j-v_{\rm next})/(w-1)$. This propagates the strict inequality $D>1$. The denominator $j-Ni$ can never vanish in a genuine transition: the equation would force $v=i$, whereas initially $v=i-k<i$ and after each edge $D=j/N<j$ forces $v_{\rm next}>j$. Thus the transition weight is uniquely $w=(j-Nv)/(j-Ni)$. Require it to be strictly larger than the preceding weight and the new valuation to be integral. Indices strictly increase and terminate at $d$. The resulting $v/d$ values form a finite necessary set, with no a priori bound on $a,b$ or the input Taylor degrees.

**Gcd three.** If $k=2$, an initial index $2$ cannot jump to $3$, since $3/D<3/2$ on that first interval. Initial index $3$ gives the only low-slope possibility $v/d=1/3$. If $k=1$, index $1$ cannot jump to $2$ and must jump directly to $3$. Then $N=2$, $w=3$ and $v_{\rm next}=6$, giving slope two. The edge polynomials are powers $H^a,H^b$ by their top Poisson equation. The cubic $H$ has lowest degree one, and at most two distinct roots by $N=2$, hence $H=cY(Y-\rho)^2$ with $c\rho\ne0$. This shape passes the edge trace test: for $F=H^a$, $\theta=2/(3a)$, the polynomial $A=-3Y(Y-\rho)/\rho$ satisfies $A'-\theta(F'/F)A=1$. Further commutator equations are needed. The [enumerator](check_edge_slopes.py) implements the transitions exactly using rational arithmetic.

## Lower-coefficient obstructions in the two gcd-three branches

Keep $m=3a$, $n=3b$, $\gcd(a,b)=1$. At slope two scale the polynomial of the weight-three edge to $H^a$, where $H=Y(Y-\rho)^2$, $Y=t^3\xi$, and $\rho\ne0$. For a scalar partner to exist there are at least $a-1$ independent necessary residue equations on the lower coefficients of $P$ alone. The corresponding statement for $Q$ gives $b-1$ equations on its coefficients alone.

To see this work in the weight-three star algebra with coefficient field $\mathbb C(Y)$. The root $W^{*a}=P$ starting with $t^{-3}H$ needs no algebraic extension: its recursion divides by $aH^{a-1}$. Since every $W^{*j}$ commutes with $P$, the rational differential $([t^2]W^{*j})dY$ is exact and has zero residue at $Y=\rho$. Fix $1\le j<a$ and let $k_j=3j+2$. Change the coefficient of $P$ at distance $k_j$ below its leading edge by adding the left symbol
$$
 \lambda t^{-3a+k_j}J_j(Y),\qquad
 J_j(Y)=Y^{a-j}(Y-\rho)^{2(a-j)-1}.
$$
This is a regular differential operator: its lowest differential index is $a-j$, where the power of $t$ is two, and its highest index $3(a-j)-1$ is below $3a$. The coefficient of $W^{*j}$ at distance $k_j$ changes by $(j/a)\lambda H^{j-a}J_j$. Indeed, at its first changed coefficient the root equation is ordinary multiplication by $aH^{a-1}$; differentiated products cost at least two extra weights. Taking the $j$th star power contributes $jH^{j-1}$. Since this coefficient is at exponent two, the change of the residue at $\rho$ is exactly $(j/a)\lambda$, as $H^{j-a}J_j=1/(Y-\rho)$. Lower-distance equations do not change. Thus these $a-1$ tests are triangular with nonzero diagonal with respect to the displayed independent coefficient directions. Later coefficients cannot repair a failed test. Conversely the tests at $\rho$ alone can always be satisfied in sequence by selecting those directions; they do not rule out the branch in full.

For an explicit order-six example take $C=t^6\partial^3-2\rho t^3\partial^2+\rho^2\partial$ and $P=C^2+\lambda(t^5\partial^2-\rho t^2\partial)$. At $\lambda=0$ the root is exactly $C$ and its trace vanishes. For every $\lambda\ne0$ the root has residue $\lambda/2$ at $\rho$; no formal differential partner of any order can give a nonzero scalar commutator. This last contradiction survives arbitrary changes strictly below the fifth edge distance, provided the order and edge are retained. For $P=C^2$ itself there is a separate obstruction: $[C^2,Q]=CT+TC$, $T=[C,Q]$, which is zero or has order at least three by the leading coefficient. The slice therefore contains no scalar partners at any parameter.

At slope $1/3$ the lowest shifts are $-2a,-2b$. Write their terms as $t^{-2a}A(E),t^{-2b}B(E)$. Their degrees are $3a,3b$ respectively because the highest differential terms attain these shifts. Regularity forces $(X)_{2a}\mid A$ and $(X)_{2b}\mid B$. On any orbit $\eta+2\mathbb Z$, let $M(z),N(z)$ be the finite Laurent polynomials recording root multiplicities of $A,B$ at $\eta+2i$ as coefficients of $z^i$. The shifted commutator gives
$$
 (1-z^b)M=(1-z^a)N .
$$
Coprimality implies $M=(1+\cdots+z^{a-1})L$, $N=(1+\cdots+z^{b-1})L$ for the same integral Laurent polynomial $L$ on that orbit. In particular each orbit has total multiplicities $aL(1),bL(1)$, with $L(1)$ a nonnegative integer. More precisely, counts of $A$ on each of the $a$ classes of indices modulo $a$ in that orbit are equal; the corresponding statement for $B$ uses $b$. These follow by reducing the products modulo $z^a-1$ and $z^b-1$.

The sum of $L(1)$ over all orbits is three. Both ordinary parity orbits already require one apiece from the falling factorials. Hence after removing the compulsory consecutive roots with multiplicity one, all $a$ extra roots of $A$ and all $b$ extra roots of $B$ occupy **one common orbit modulo $2\mathbb Z$**. Within that orbit the extra roots occur once per index class modulo $a$ for $A$ and once per index class modulo $b$ for $B$. This allows an extra copy of a compulsory root when the extra orbit has integral parity.

## Gcd three: the high-slope branch is impossible

For orders $3a,3b$ of gcd three, a vanishing leading coefficient in a regular formal pair with nonzero scalar commutator must have normalized valuation **exactly $1/3$**. The proof eliminates the entire slope-two branch, including cubic edges satisfying all the preceding residue tests.

Suppose slope two occurs. At weight three the common factor is $Y(Y-\rho)^2$ up to scale, $\rho\ne0$. In the Laurent differential ring apply the automorphism $\partial_t\mapsto\partial_t+\rho t^{-3}$. The scalar commutator is unchanged. For any integral weight $w>1$ a translation by $c t^{-w}$ translates its edge polynomial by $Y\mapsto Y+c$: reordering derivatives loses $w-1>0$, and terms originally lower cannot enter the edge. At weight three the common factor is now $(Y+\rho)Y^2$. Just below three, the unique maximizing terms have index and valuation $(2a,3a)$ for $P$ and $(2b,3b)$ for $Q$; these are the lowest indices on the translated edges. There are only finitely many possible breakpoints since differential orders are finite.

Set $l=a+b$ and
$$
 w_*=(3l-1)/(2l-1)=3/2+1/(4l-2).
$$
As long as these vertices persist, the weights are $p=a(2w-3)$ and $q=b(2w-3)$. For $w>w_*$ the first commutator weight $p+q-(w-1)$ is positive. At the first tie reached while descending, the same weights hold by continuity. Its edge polynomials must Poisson-commute there, so $aFG'-bF'G=0$ and they are proportional to $K^a,K^b$ for a monic quadratic $K$. Their highest indices are $2a,2b$ since higher indices were already falling strictly behind. This also shows that a tie for one operator entails a tie for the other. The argument applies to the translated Laurent operators: it only uses positivity of $p,q$ and of the candidate bracket weight on this interval.

If the reduced denominator of the tie weight is $e$, indices on a single edge are congruent modulo $e$ because coefficient valuations are integers. For a primitive $e$th root $\zeta$ this gives $K(\zeta Y)^a=\zeta^{2a}K(Y)^a$. Comparing leading coefficients after taking the $a$th root gives $K(\zeta Y)=\zeta^2K(Y)$. If $e>2$, the quadratic must be $Y^2$, which is not a tie. If $e=2$, a genuine tie requires $K=Y^2+c$ with $c\ne0$.

Consequently the sole candidate strictly between two and three is $w=5/2$. At this weight $K$ would have two distinct roots, but the trace degree condition gives $N=2(w-1)/(2w-3)=3/2$, impossible. At $w=2$, if a tie occurs then the trace requires $dY/K$ to be exact. A quadratic with distinct roots gives simple poles with nonzero residues, so $K=(Y-c)^2$. Translate $\partial_t$ once more by $c t^{-2}$ to turn this edge into the pure monomial $Y^2$ (if there was no tie use $c=0$). This preserves the vertices above two and restores the same unique vertices just below two, with unchanged indices and valuations. Because $3/2<w_*<2$, every rational strictly between $w_*$ and two has denominator greater than two. Thus no first tie can occur there.

Finally $w_*$ itself has reduced denominator $2l-1$, since $3l-1$ and $2l-1$ are coprime. This denominator exceeds both $2a$ and $2b$, so a smaller nonnegative index cannot tie either maximizing term at $w_*$. A larger index cannot catch up while decreasing $w$. Hence both edges are still single monomials. At $w_*$ the upper commutator weight is exactly zero. Its component there is the Poisson bracket of $t^{3a}\xi^{2a}$ and $t^{3b}\xi^{2b}$ up to nonzero factors, which vanishes since the monomials are powers of the same monomial. All other contributions have strictly smaller weight. This contradicts the nonzero scalar, of weight zero, and proves the exclusion. It does not exclude the low-slope indicial configuration described above.

## Gcd four: descending through the repeated roots

Write the orders as $4a,4b$ with $\gcd(a,b)=1$, and let $l=a+b$. A positive normalized leading valuation must be $1/4$ or $1/2$, with **one possible additional slope**: slope three requires $3\min(a,b)=2\max(a,b)+1$ and a quartic edge of the form $Y(Y-\rho)^3$ up to scale. None of these necessary alternatives is asserted to give a pair. If $\min(a,b)=1$, the order-four theorem already excludes all zeros. Below take $a,b\ge2$.

The increasing-edge enumeration for $d=4$ gives two paths without ties (slopes $1/4,1/2$), and three others. In normalized vertex indices these are $1\to3\to4$ at weights $3,4$ (slope $5/2$), $1\to4$ at weight $2$ (slope $3/2$), and $1\to4$ at weight $4$ (slope $3$). These follow by substituting $d=4$ in the finite transition formula. On the first path the weight-three cubic is exactly the one excluded in the gcd-three proof. Higher differential indices that are below this edge stay below as weight decreases after translation: at the starting edge their weights are strictly smaller, and their slopes larger than the tracked indices. The entire descending proof applies, excluding $5/2$.

Here are details for the other paths. After translating to a root of multiplicity $i$ in the common factor, suppose the exposed indices and valuations just below the starting weight are $(ia,va),(ib,vb)$. The critical weight is $w_*=(vl-1)/(il-1)$. Above $w_*$ a first tie has common monic factor $K$ of degree $i$, by the same Poisson equation as in the cubic proof. With coefficient valuations in $(1/L)\mathbb Z$, put $e=\operatorname{den}(Lw)$. Then $K(\zeta Y)=\zeta^iK(Y)$ for $\zeta^e=1$. A tie needs $e\le i$; at an integral-lattice tie consisting of a pure shifted power, translation to that root keeps the same vertices below the tie. At a genuine split the trace requires $K^{-\theta}dY$ exact, where $\theta=(w-1)/(iw-v)$ and $N=i\theta$ is an integer at least the number of distinct roots. In particular when $\theta$ is a positive integer no $K$ with two or more distinct roots works: a simple pole is already impossible, and otherwise a rational primitive would have total pole order $\theta i-\#\{\text{roots}\}$ but local degree $\theta i-1$ at infinity. A primitive in a finite algebraic extension descends by normalized field trace. These arguments permit Laurent or Laurent-Puiseux coefficients after translation.

* **Starting weight two.** Here $N=2$ on the starting edge, so its quartic, whose zero root is simple, must be $Y(Y-\rho)^3$. Following the triple root gives $(i,v)=(3,4)$. Between $4/3$ and two, the only candidate tie weights with denominator at most three are $5/3$ and $3/2$. At $5/3$ the nonmonomial $K=Y^3+c$ has three roots but $N=2$. At $3/2$ the nonmonomial $K=Y^3+cY$ has three roots and $\theta=1$. Neither is possible. The critical denominator is $3l-1>3\max(a,b)$ since $4l-1$ is coprime to $3l-1$. Hence neither operator can tie there; their monomial Poisson bracket vanishes at weight zero. This excludes $3/2$.
* **Starting weight four, a double root.** The initial trace gives $N=3$, so the quartic has at most three distinct roots. With the compulsory simple zero, either there is a nonzero triple root or there is a nonzero double root and one further simple root. In the latter case follow the double root to $(i,v)=(2,4)$. Possible tie weights between two and four are $7/2,3,5/2$. At $7/2$ the nonmonomial quadratic has two roots but $N=5/3$. At three, $\theta=1$, so only a pure shifted power is possible and can be translated away. Without a split at $5/2$, the critical denominator $2l-1>2\max(a,b)$ again precludes a tie. With a split there, the factor is $Y^2+c$, $c\ne0$. Follow either simple root using a translation by a multiple of $t^{-5/2}$, allowing half-integral coefficient valuations. The new data are $(i,v,L)=(1,3/2,2)$. Every tie strictly above the new critical weight requires $2w$ integral, and a degree-one factor can always be translated to a monomial. There are only finitely many such weights. At the critical weight $2w_*=(3l-2)/(l-1)$ has reduced denominator $l-1>\max(a,b)$, since $a,b\ge2$. Again no smaller index can tie, giving the scalar contradiction.
* **Starting weight four, a triple root.** Follow this root to $(i,v)=(3,8)$. The candidate weights strictly between $8/3$ and four, and their respective values of $N$, are $(11/3,8/3),(7/2,3),(10/3,7/2),(3,6)$. At the nonintegral values of $N$ the denominator-three symmetry allows only $Y^3+c$ at a tie, with distinct roots. At $7/2$ the nonmonomial factor is $Y^3+cY$ and $\theta=1$. At three, $\theta=2$, forcing a pure shifted power that can be translated away. At the critical weight the reduced denominator $e$ of $(8l-1)/(3l-1)$ is either $3l-1$ or $(3l-1)/5$, since the common divisor divides five. The former is too large for a tie. In the latter case $e>1$ and $\gcd(e,3)=1$. The weight-zero Poisson bracket must be a nonzero constant. The minimum exponents of its two polynomial inputs must sum to at most one, since differentiation lowers degree in $Y$ by at most one. All exponents in the two inputs are congruent respectively to $3a,3b$ modulo $e$; hence $e$ divides $3a$ or $3b$, and therefore $a$ or $b$. Since $2e=2(3l-1)/5>l$ for $l>2$, the divisible index equals $e$ and is the larger. Substituting $5e=3l-1$ now gives $3\min(a,b)=2\max(a,b)+1$, as claimed.

At each critical point where ties were ruled out, both monomials are powers of the same one and their Poisson bracket is zero, while lower weights cannot supply a scalar. The exceptional ratio in the final case is specifically where this denominator argument no longer proves a contradiction.

## A finite exceptional set of order-ratio lines for each gcd

Fix $d>1$ and write $m=ad,n=bd$, $a,b>0$ coprime. There is an effectively computable **finite union of affine lines** in the $(a,b)$ plane, depending only on $d$, outside which a hypothetical leading zero cannot produce any change of maximizing index for $w>1$. In particular outside these lines the only possible positive leading slopes are $1/d,2/d,\ldots,(d-2)/d$. Among $1\le a,b\le X$, at most $O_d(X)$ order pairs can support a leading zero of slope greater than one. The theorem does not assert existence on the exceptional lines.

**Finding a root to follow.** At the first increasing-weight tie let $i\to j$, normalized incoming valuation $v=i-k$, and weight $W>1$, as in the enumeration above. Set $D=(iW-v)/(W-1)>i$. The common factor $K$ has degree $j$, zero-root multiplicity $i$, and at least two distinct roots. The trace requires $K^{-1/D}dY$ exact. The polynomial primitive test gives $j/D=N\in\mathbb Z$ and at most $N$ distinct roots. Some root has multiplicity $I>D$: otherwise the sum of multiplicities could reach $j=ND$ only with exactly $N$ roots all of multiplicity $D$. In that case the differential is a constant times $dY$ divided by a squarefree polynomial, with nonzero simple-pole residues. Thus a heavier root exists and it is nonzero at this first tie.

Translate to this root using $\partial_t\mapsto\partial_t+c t^{-W}$, adjoining a root of $t$ if necessary. Just below $W$ the exposed indices are $aI,bI$, with normalized valuation $V=v+(I-i)W>I$. The last inequality follows from $I>D$. The next argument uses $i,v$ for these new data and $L$ for a common valuation denominator, so $c_0=L(v-i)$ is a positive integer.

**Finite descent independent of $a,b$.** At a general state $(i,v,L,W)$ the two weights just below $W$ are $a(iw-v), b(iw-v)$. Let $l=a+b$. The weight bound for the first commutator becomes zero at $w_*=(vl-1)/(il-1)>v/i>1$. If the starting bound is positive (as it is at the first edge and at every split before criticality), then $w_*<W$. For a tie strictly above $w_*$ the edge factors are again $K^a,K^b$, now with $\deg K=i$. For $e=\operatorname{den}(Lw)$ the root-of-unity argument gives $K(\zeta Y)=\zeta^iK(Y)$, hence $e\le i$ at any tie. There are only finitely many candidate $w$ between $v/i$ and $W$, regardless of $l$.

If there are at least two distinct roots, the same trace argument gives a root of multiplicity $I>(iw-v)/(w-1)$. It satisfies $I<i$. A zero root needs no translation. A nonzero root can be followed after adjoining $t^{1/(Le)}$; its orbit has $e$ members, so $eI\le i$. In either case replace $v$ by $v+(I-i)w$, decrease the index to $I$ and start below $w$. The normalized valuation again exceeds the new index. If instead the whole factor is a pure power of a shifted linear polynomial, a nonzero shift requires $e=1$ (compare its next-to-leading coefficient). Translating to that root leaves $i,v,L$ unchanged and decreases the starting weight. Such translations cannot accumulate since the interval contains only finitely many points of $(1/L)\mathbb Z$. A monomial itself is not a tie. Thus indices strictly decrease at genuine splits, and at fixed index only finitely many pure shifts are possible. There are finitely many numerical states even if we overestimate by branching over every possible eligible multiplicity and ignore the actual locations of roots. The initial choices of $W,i,j$ were already finite as a function of $d$ alone.

**Arithmetic at the final weight.** For some reachable state the descent reaches $w_*$ before another split. At that weight
$$
 e=\operatorname{den}(Lw_*)=\frac{il-1}{\gcd(il-1,c_0)},
 \qquad c_0=L(v-i).
$$
Indeed $L(w_*-1)=l c_0/(il-1)$ and $\gcd(l,il-1)=1$. Higher indices cannot tie as weight decreases. The two edge polynomials therefore have degrees $ai,bi$, with exponents respectively congruent to these degrees modulo $e$. Their Poisson bracket must give a nonzero constant polynomial in $Y$ since the bracket weight is exactly zero. In the homogeneous bracket expression only one $Y$ derivative is taken, so the sum of the least exponents must be at most one. In particular at least one edge polynomial has a nonzero constant coefficient. Thus $e\mid ai$ or $e\mid bi$, equivalently $e\mid a$ or $e\mid b$ since $\gcd(e,i)=1$.

For example write $a=k'e$ and $g=\gcd(il-1,c_0)$ in the former case. The necessary affine equation is
$$
 g a=k'\big(i(a+b)-1\big).
$$
Here $g$ divides $c_0$ and $1\le k'\le2g/i$, since $a<l$ and $il\ge2$. Include also the equations with $a,b$ interchanged. There are finitely many $(i,c_0)$ and hence finitely many such lines. Each contains at most $O(X)$ positive integer points in the square of side $X$. Outside their union no first tie can have occurred. With no tie the top index is already $d$ just above $w=1$, where $v=d-k$; $k=1$ is impossible by the coprime endpoint theorem. This gives the claimed short list of slopes.

The [exact enumerator](check_edge_slopes.py) exposes `terminal_data(d)` and `passes_terminal_test(d,a,b)`. It overestimates reachable states and uses the final divisibility condition. For $d=3$ it returns only $(i,c_0)=(2,1)$, precluding all ties. For $d=4$ it gives $(1,1),(2,1),(2,2),(3,1),(3,5)$; for $a,b\ge2$ only the last can admit the exceptional ratio identified above. A positive divisibility result is a necessary test only.

## Exact terminal-edge solutions at the exceptional gcd-four ratio

Write the larger reduced order as $a$, so $3b=2a+1$, $a\equiv1\pmod3$, $a\ge4$. At the critical weight the exponent congruences force $F(Y)=f(Y^a)$ and $G(Y)=Yg(Y^a)$ with degrees three and two in $x=Y^a$. The weight-zero condition is $aFG'-bF'G=\mathrm{const}\ne0$. In particular $f(0)g(0)\ne0$. After scaling these two constants to one the exact equation is
$$
 f(g+axg')-bx f'g=1
$$
with derivatives now in $x$. There are exactly two solutions up to the remaining scaling of $x$, for every admissible $a$.

In fact the linear coefficient of $f$ cannot vanish: the linear row would then give $[x]g=0$, and the cubic row would force $(1-3b)[x^3]f=0$. Scale $x$ to set $[x]f=1$ and put $f=1+x+kx^2+Cx^3$, $g=1+Dx+Ex^2$. The first three nonconstant rows determine
$$
 D=\frac{2(a-1)}{3(a+1)},\quad
 E=\frac{(12a^2+9a-3)k-2a^2-2a+4}{9(a+1)(2a+1)},\quad
 C=\frac{(a+2)((9a-3)k-2a+2)}{27a(a+1)} .
$$
With these substitutions the entire residual is $x^4R(k)/(81(a+1)^2)$, where
$$
 R(k)=9(a+1)^2(4a-1)k^2-24a(a-1)(a+2)k+4(a-1)^2(a+2).
$$
The discriminant is $144(a-1)^4(a+2)>0$. Neither root cancels a leading coefficient: the resultants of $R$ with the displayed numerators of $C,E$ are respectively $36(a-1)^4(a+1)(a+2)^2$ and $36(a-1)^4(a+1)(a+2)(4a-1)$, both nonzero. Thus both solutions are real and have the claimed degrees. For orders $(16,12)$ the two choices are $k=(32\pm2\sqrt6)/125$. The [symbolic verifier](check_quartic_terminal.py) checks the residual and degree conditions as identities in the parameter. This settles feasibility of the terminal Poisson equation. Lifting either solution to differential operators with regular formal coefficients and scalar commutator remains open.

### All-order differential lift of the smallest exceptional terminal symbols

For $(a,b)=(4,3)$ put $u=t^{-1}$ and $v=t^2\partial_t$, so $[u,v]=1$. With the preceding $f,g$, start from the symmetric symbols $P_0=u f(v^4/u^3)$ and $Q_0=v g(v^4/u^3)$. Their Poisson bracket is one. Both conjugate solutions lift to an exact scalar commutator in $\mathbb Q(\sqrt6)((t))[\partial_t]$ of differential orders 12 and 9.

To prove this, homogenize with $[u,v]=\hbar$, with weights $4,3,7$ for $u,v,\hbar$. In the symmetric (Moyal) product write $P=\sum_{n\ge0}\hbar^{2n}P_{2n}$ and similarly for $Q$. For each $n$ allow all monomials $u^i v^j$ of weights $4-14n$ and $3-14n$, respectively, with $0\le j\le12$ and $0\le j\le9$. At order $2n+1$ the unknowns enter by $L(A,B)=\{A,Q_0\}+\{P_0,B\}$. Every residual has weight $-14n$ and momentum degree at most 20, since each odd bidifferential term differentiates at least once in momentum. Even commutator powers vanish by symmetry.

Order the input basis first by operator ($P$, then $Q$), then by increasing $j$, and order output rows by increasing $j$. On each parity class, the output dimension $s$ is fixed and the determinant of the first $s$ columns is a polynomial in $n$ of degree at most $s$. Indeed, the momentum exponents stay fixed and each monomial Poisson coefficient is $iy-jx$ for exponent pairs $(i,j),(x,y)$ with only the correction exponents depending on $n$. Up to a nonzero constant the determinants are
$$
\prod_{r\in\{1,3,5,7,9\}}(21n-r)\quad(n\text{ odd}),\qquad
\prod_{r\in\{0,2,4,6,8,10\}}(21n-r)\quad(n\text{ even}).
$$
The [exact verifier](check_quartic_quantum.py) evaluates each identity at $s+1$ distinct arguments in the quadratic field, which proves the polynomial identity. Field conjugation gives the second solution. Both determinants are nonzero for every integer $n\ge1$, so the linear equations are surjective at every step. Setting the unused input coefficient to zero selects one lift.

Specialization at $\hbar=1$ converges coefficientwise in the formal Laurent topology. For fixed $j$, the $u$ exponent $i=(w-14n-3j)/4$ tends to minus infinity ($w=4$ or $3$). Normal ordering a symmetric monomial gives a finite sum proportional termwise to $u^{i-l}v^{j-l}$, $0\le l\le j$. After substituting $u=t^{-1}$, $v=t^2\partial_t$, these terms have coefficients of valuations tending uniformly to infinity because $j$ is bounded. Products have bounded differential order and are continuous in this topology. Thus the formal commutator identity specializes to $[P,Q]=1$. The leading momentum terms of $P_0,Q_0$ survive because higher corrections at the same momentum degree have strictly higher $t$-valuation. The multiplication term $t^{-1}$ of $P_0$ also survives: every other term of $P_0$ and every correction has negative $u$ exponent. This construction is meromorphic. The extension to a regular pair of orders $(16,12)$ remains open.

### Pole obstruction and the missing weights at orders (16,12)

Neither bounded-order lift above becomes regular under **any** scalar momentum translation $v\mapsto v+h(u)$, even with $h\in\mathbb C((u^{-1/e}))$ for any positive integer $e$. Test regularity by applying each translated operator to $1$. Write $h\sim c u^s$, $c\ne0$. For $s>-1$, the largest possible exponent in the scalar term of a translated symmetric monomial $u^iv^j$ is $i+sj$, with coefficient $c^j$. Indeed $v=-\partial_u$, and replacing a multiplication by $h$ with a derivative lowers the exponent by at least $1+s$. For $s\le-1$ the corresponding bound is $i-j$, by induction on the number of derivatives and multiplications, including normal ordering. The zero translation also preserves the pole.

For $s<3/4$ the unique largest exponent of the first output is one, from its term $u$. For $s>3/4$ the unique largest exponent of the first output is $-8+12s>1$, from its terminal momentum degree 12. Indeed a correction at level $n$ has translated exponent bounded by $1-7n/2+(s-3/4)j$ for $s>-1$, with $j\le12$. For $s=3/4$ the two leading scalar coefficients at exponents $1,3/4$ are $f(c^4)$ and $c g(c^4)$. They cannot both vanish, by the identity $f(g+4xg')-3xf'g=1$. This applies to every choice of the free correction coefficients in the bounded-order lifts.

Even raising the allowed momentum degrees to **16 and 12** cannot repair the inverse translation of the original triple root ($s=2$, since $v=t^2\partial_t$ and the derivative shift starts at $t^{-4}$) while retaining only the even Moyal correction weights. The initial top exponents are 16 and 12. At level one the largest possible $j$ are 14 and 11 by congruence, and the largest translated exponents are 15 and 11. At every level $n\ge2$ the bounds $1-7n/2+5(16)/4$ and $3/4-7n/2+5(12)/4$ are strictly below 16 and 12. Thus both leading poles survive in that larger ansatz, for any choice of coefficients. This is an all-order contradiction for this ansatz.

For a lift preserving the terminal face and restoring the preceding face, a monomial on the upper face must satisfy $i+2j=16$ or $i+2j=12$, respectively. Relative to the terminal weights $4,3$, its weight deficit is therefore $5(j-12)$ or $5(j-9)$. In particular the nonzero original highest derivative terms at $j=16,12$ require deficits **20 and 15**, respectively. Both lie outside the even correction sequence $14,28,42,\ldots$. They give necessary terms for the full lifting equations. Existence with these additional weights is open.

### Restoring the full upper face through terminal weight deficit 89

Fix the preceding face in the translated variable $z=v/u^2$ to have scalar symbols $C u^{16} z^{12}(1+z)^4$ and $E u^{12} z^9(1+z)^3$. Here $C,E$ are the leading coefficients of the terminal polynomials $f,g$. The shift of the nonzero root to $z=-1$ specifies this test. At deficit $d$ use monomials $4i+3j=4-d$ or $3-d$, with $j\le\min(16,12+\lfloor d/5\rfloor)$ or $j\le\min(12,9+\lfloor d/5\rfloor)$ respectively. These inequalities enforce both the differential order and upper face bounds. At equality on the upper face prescribe the corresponding binomial coefficient, including the terms at deficits 15 and 20.

The [exact verifier](check_quartic_restore.py) constructs an extension satisfying the scalar commutator through every integer deficit from 0 through 89. At each row it includes all odd Moyal brackets of orders $r$ for which the two input deficits plus $7(r-1)$ equal the row deficit. It checks each solved equation back against the unreduced coefficient matrix over $\mathbb Q(\sqrt6)$. Conjugation gives the second terminal candidate.

Setting all free coefficients to zero works through 64 and is inconsistent at 65. In the positive-square-root branch choosing the coefficient of $u^{-17}v^{12}$ in the second operator at deficit 35 to be $-22/5+\sqrt6$ removes that failure. Further free choices at 39, 55 and 59 give the verified extension through 89. This is a finite existence calculation with the full upper face imposed. The all-order continuation and regularity of the lower faces after inverse translation remain open.

### A proved obstruction for both selected deficit-89 jets

For the two conjugate coefficient choices just constructed, **no continuation** in the stated order bounds can have scalar commutator. Apply the algebra automorphism $v\mapsto v-u^2$ and order the result with $v$ on the right. Use weights $1,-1/2$ on $u,v$, respectively. Write $Y=u^{1/2}v$ in the commutative symbol. The [exact verifier](check_quartic_restore.py) obtains top symbols $u^6 F(Y)$ and $u^{9/2}G(Y)$, with supports exactly $\{0,2,4\}$ and $\{1,3\}$. In particular $F(0)G'(0)\ne0$.

These faces are permanent for each fixed jet. A missing monomial at deficit $d$ has $i+2j=(w-d+5j)/4$, at most $(84-d)/4$ in the first operator and $(63-d)/4$ in the second. In translated normal form its coefficient at $v^b$ has exponent at most $i+2j-2b$; a derivative falling on a coefficient can only lower this bound. Thus for $d>89$ every such term has strictly negative weight. The same bounds give a finite regularity test for any full-order lift with this inverse shift. Deficits $d\ge84$ in the first operator or $d\ge63$ in the second contribute only regular coefficients in $t$, since $v=t^2\partial_t$ preserves regularity.

Since $[u,v]=1$ lowers weight by $1/2$, the leading commutator symbol is the Poisson bracket at weight $10$. Its constant coefficient in $Y$ is $6F(0)G'(0)$. For the positive-square-root branch the exact value is $(40605516-16217349\sqrt6)/125$, and its conjugate is also nonzero. This gives an unavoidable $u^{10}$ multiplication term. The obstruction holds for all later coefficients. Other choices in the early jet can change these faces and remain open.

### A regular finite lift for both terminal solutions

There exist polynomial-coefficient differential operators of orders $(16,12)$ with the prescribed upper and terminal faces whose commutator equals one through terminal weight deficit 109. The two constructions are conjugate over $\mathbb Q(\sqrt6)$. This finite agreement uses different early coefficients from the two jets excluded above.

For a terminal monomial $u^iv^j$, put $r=\max(0,\lceil(i+2j)/4\rceil)$. Use the normally ordered word
$$
 W_{ij}=u^{i-4r}v^j(u^2v+u^4)^r.
$$
Its top terminal term is $u^iv^j$ with coefficient one. Under the inverse translation the word is precisely $t^{4r-i}(t^2\partial_t-t^{-2})^j\partial_t^r$. The coefficients in the parenthesized power have valuation at least $-2j$, by induction using the Leibniz rule. Since $4r-i\ge2j$, all coefficients of the word are polynomials in $t$. Its differential order is $j+r$. This imposes regularity on each summand, including the final finite approximants.

Lift the initial $P_0,Q_0$ by these words. Their highest upper faces come from the terms with $(i,j)=(-8,12),(-6,9)$ and give the required factors $z^{12}(1+z)^4,z^9(1+z)^3$. All later words have strictly smaller $i+2j$ and respect the order bounds. Consequently the leading coefficients of the finite original operators have valuations 48 and 36. The [exact normal-order calculation](check_quartic_regular.py) imposes the commutator rows successively, using $[u,v]=1$ and the full ordered differential product. Taking every free coefficient zero first fails at 105. Changing an earlier free coefficient at deficit 63 repairs that row. A second choice at 67 repairs row 109. The verifier solves again with both choices and checks the original row equations through 109. Higher commutator rows are unverified. This is an actual pair of regular finite differential operators satisfying a truncated identity; the exact identity required by the local lemma is still open.

### A finite necessary test in the original regular ring

For any regular completion of these terminal data and upper faces, the constant term of $[P,Q](1)$ is determined by terminal deficits at most **96 for $P$ and 79 for $Q$**. In particular this coefficient must equal one. This test applies even when later corrections are allowed outside the particular word basis.

Indeed, write $t^a\partial_t^j$ for a term in an original regular operator of upper degree at most $m$, so $a\ge0$ and $4j-a\le m$. Its valuation shift $a-j$ is at least $-m/4$ (minimize $\max(0,4j-m)-j$). Thus $P,Q$ can lower input valuation by at most 4 and 3. In the translated chart, a normal monomial $u^iv^j$ at deficit $d$ of an operator of terminal weight $w$ sends $t^n$ after inverse translation to terms of valuation at least $n-i-2j$. This follows by iterating $t^2\partial_t-t^{-2}$ and then multiplying by $t^{-i}$. Since $i+2j=(w-d+5j)/4$, the $P$ tail beyond 96 raises valuation by at least 4, and the $Q$ tail beyond 79 raises it by at least 5. Neither tail can affect the constant term in either composition on 1. The same argument works for combinations of omitted terms in a formal completion.

Direct evaluation in the original variable of the selected regular deficit-109 operators gives
$$
 [t^0][P,Q](1)=
 \frac{18981639387766235619103591851451946381
 -7749395205597536547543324349421319359\sqrt6}
 {49437496980713581740000000}
$$
for the positive-square-root branch, and the conjugate for the other. A short arithmetic check reduces the two values modulo 19, where the denominator is 12 and the images of $\sqrt6$ are 5 and 14. The two values reduce to 9 and 2. Each differs from 1. The [verifier](check_quartic_regular.py) computes the displayed value by acting with the original regular words directly on monomials. This proves that neither selected regular jet admits any exact continuation. New choices must change the indicated early coefficients sufficiently to pass this scalar test.

### Matching both filtrations at the first ordinary diagonal

Varying the free coefficients at deficits 75 and 79 and readjusting the earlier choices at 63 and 67 gives regular polynomial operators for both conjugate terminal data with **both** of the following properties. Every terminal commutator equation through deficit 109 holds, and for every $n\ge0$,
$$
[P,Q](t^n)=t^n+O(t^{n+1}).
$$
The [joint verifier](check_quartic_joint.py) recomputes all terminal rows with the selected coefficients and evaluates the four ordinary entries directly in the original polynomial ring.

Here is why four entries suffice for the second assertion. The residual $B=[P,Q]-1$ has differential order at most 27, and each surviving terminal monomial $u^iv^j$ has $4i+3j\le-110$. Thus $i+2j\le(5\cdot27-110)/4$, so its integral upper degree is at most 6. Under inverse translation $u=t^{-1}$, $v=t^2\partial_t-t^{-2}$, both summands of $v$ have upper degree 2 when a term $t^a\partial_t^b$ has degree $4b-a$. Derivatives on coefficients only lower this degree. Since $B$ has regular coefficients, a term of shift $h=a-b\le0$ requires $0\le a=b+h$ and $3b-h\le6$. The only possibilities are $\partial_t$ at shift $-1$ and $1,t\partial_t,t^2\partial_t^2$ at shift zero. Evaluating the constant coefficient on $t$ and the respective diagonal coefficients on $1,t,t^2$ determines all four. The verifier checks that each residual entry is exactly zero. Higher positive shifts still matter for exact equality.

**Rank-one checkpoint.** An exact polynomial pair in $A_1(\mathbb C)$ with $[P,Q]=1$ defines a unital endomorphism by $\partial\mapsto P$, $t\mapsto Q$. If either image has a verified product decomposition into two nonscalars, surjectivity would yield an inverse by simplicity. That inverse would express a standard generator of Bernstein degree one as a product of two nonscalars. Their Bernstein degrees add to at least two, a contradiction. This sufficient test is triggered by exact polynomial equality. A solution in $\mathbb C[[t]][\partial]$ would independently answer the local existence question under these leading-coefficient hypotheses.

The direct test also finds a nonzero coefficient of $t$ in $([P,Q]-1)(1)$ for both new choices. It is permanent once the coefficients through deficits 100 for $P$ and 83 for $Q$ are fixed: beyond those bounds the respective tails raise valuation by at least 5 and 6, while the other operator lowers valuation by at most 3 and 4. Thus the two fixed choices cannot extend exactly. An exact solution must change earlier coefficients while preserving the successfully matched ordinary diagonals.

### When arbitrarily accurate regular approximants suffice

Fix the orders $m,n$, fixed leading valuations, and any prescribed finite system of polynomial conditions on the coefficient jets. For example the normalized upper and terminal symbols are such conditions for the chosen triple-root chart: with bounded derivative orders, sufficiently high $t$ powers have terminal weight below either face. The following are equivalent over $\mathbb C$.

1. A regular formal pair of the prescribed type has $[P,Q]=1$.
2. For every $N$ there is a polynomial-coefficient pair of that type for which every coefficient of $[P,Q]-1$ in ordinary differential normal form is divisible by $t^N$.

The witnesses in (2) may change all their early coefficients with $N$. To see the forward implication, truncate the formal coefficients high enough to preserve the prescribed jets. For the commutator modulo $t^N$ it suffices to retain the coefficients of $P$ through $N-1+n$ and of $Q$ through $N-1+m$, since the opposing operator differentiates them at most $n$ and $m$ times. Take a larger cutoff when needed for the prescribed jets.

For the converse introduce one complex indeterminate per Taylor coefficient. Impose the jet conditions and every scalar row of the ordinary commutator identity. Encode a required nonzero coefficient $c$ by $cz=1$ with an extra variable. Each equation involves only finitely many variables by the Leibniz formula. Condition (2) yields a solution for each finite set of equations. The ideal generated by all rows is therefore proper: any expression for one as a member would use only finitely many rows. Extend it to a maximal ideal. A polynomial algebra on countably many variables over the uncountable algebraically closed field $\mathbb C$ has residue field $\mathbb C$ at each maximal ideal. Its coordinate values give the required formal pair. Hence for each fixed normalized type, **failure of formal existence has a finite inconsistent coefficient system**, though the proof gives no bound on the first inconsistent precision. [Stacks Project, Theorem 10.35.11](https://stacks.math.columbia.edu/tag/00FU)

For the polynomial question there is an explicit additional check. If all coefficients of one candidate pair have degrees at most $B_P,B_Q$, then each coefficient of its residual has polynomial degree at most $\max(0,B_P+B_Q-1)$. Undifferentiated products cancel in a commutator; every surviving Leibniz term differentiates at least once. Thus ordinary precision $N>\max(0,B_P+B_Q-1)$ certifies exact polynomial equality for that candidate. A single fixed terminal-weight cutoff or a fixed number of checked ordinary shifts does not provide arbitrarily high ordinary precision. For bounded orders, however, if the residual raises valuation by at least $N$ on every $t^k$, its coefficients are divisible by $t^N$: writing each shift as a polynomial in $k$ in the falling-factorial basis shows that all its lower shifts vanish individually.

For the regular order-$(16,12)$ search this equivalence also applies directly to arbitrarily large **terminal** cutoffs. If the residual vanishes through terminal deficit $D$, each surviving terminal monomial has $4i+3j\le-D-1$ and $j\le27$. Its upper degree $i+2j$ is at most $\lfloor(134-D)/4\rfloor$. In the original chart, upper degree bounds $4b-a$ for each $t^a\partial_t^b$. Consequently every coefficient of the residual is divisible by $t^N$ as soon as $D\ge131+4N$. Conversely, truncating a formal pair at sufficiently large $t$-degree preserves any fixed terminal cutoff because the translated terminal weight of $t^a\partial_t^b$ is bounded by $16b-4a$ for bounded $b$. Thus arbitrarily long regular terminal solutions with the same defining face conditions would yield an exact regular formal pair, even if successive truncations choose different early coefficients.

### Cancelling the first positive ordinary shift

There exist regular polynomial approximants for both conjugate normalized terminal symbols with all terminal equations satisfied through deficit 109 and
$$
[P,Q](t^n)=t^n+O(t^{n+2})\qquad(n\ge0).
$$
Take the affine family generated by directions at deficits 79, 75, 83 and 71, with the compensating changes at 63 and 67 in the [joint verifier](check_quartic_joint.py). Every difference starts at deficit at least 63. Products of two differences first enter the terminal commutator at deficit at least 126. Since the origin and the four unit choices pass every row through 109, the full affine family passes those rows. The prescribed upper faces and regularity are preserved under these affine combinations.

The residual in the original variable has upper degree at most 6. At shift $+1$ its normal monomials are $t^{b+1}\partial_t^b$, with $3b-1\le6$, so $b\le2$. In addition to the four earlier entries it is enough to set $[t^{n+1}]([P,Q]-1)(t^n)=0$ for $n=0,1,2$. The resulting seven equations are at most quadratic in the four parameters, including the mixed commutators. In lexicographic order their exact reduced Gröbner basis over $\mathbb Q(\sqrt6)$ has leading monomials $x_0,x_1,x_2,x_3^4$. Its gcd with its derivative is one, so there are four distinct complex parameter tuples for each normalized terminal symbol. Every complex root of the final monic quartic determines the three other parameters, yielding a regular pair with the asserted finite agreement. Field conjugation supplies the second terminal branch. The preceding nonzero $t$ coefficient was specific to its fixed early choices. Higher positive shifts and unbounded terminal precision remain open.

### A finite obstruction at the second positive ordinary shift

Fix an integer $h\ge0$. To determine all ordinary commutator entries of shifts at most $h$, terminal deficits through $96+4h$ for $P$ and $79+4h$ for $Q$ suffice. Indeed, a later monomial of $P$ raises input valuation by at least $4+h$ and a later monomial of $Q$ by at least $5+h$, by the bound on $i+2j$. Combining these tails with the other regular operator, whose valuation drop is at most 3 or 4 respectively, raises valuation by at least $h+1$. This bound applies to every monomial input and to formal tails. In particular the second positive shift is fixed at deficits 104 and 87.

None of the four parameter tuples at shift one for either normalized terminal symbol satisfies shift two. In fact the same impossibility holds on the eight-parameter affine family varying the second free coefficient at deficits $79,75,83,71,87,91,95,99$ with the compensating changes at 63 and 67. For the residual of terminal precision 109, upper degree is at most six. At shift two the only possible normal terms are $t^{b+2}\partial_t^b$ for $b=0,1,2$. Append to the seven earlier equations the coefficients of $t^{n+2}$ on inputs $t^n$ for $n=0,1,2$. Including all mixed commutators gives ten polynomial equations of degree at most two. Their reduced Gröbner basis over $\mathbb Q(\sqrt6)$ is the singleton $[1]$ on the four-parameter family, and remains $[1]$ after each of the four enlargements. Thus there is no complex solution on the eight-parameter family, with the same result for the conjugate branch. Arbitrary subsequent corrections above the two cutoffs cannot change this obstruction. This exclusion concerns the specified directions and fixed complementary early choices. [Exact test, using solve(2)](check_quartic_joint.py)

### Restoring the second shift with an earlier parameter

An independent direction at deficit 62 repairs the preceding eight-direction obstruction. Use the six directions at 79, 75, 83, 71, 87 and 62, and compensate at 63 and 67 to preserve the terminal rows. Each selected unit direction and the origin satisfies all rows through deficit 109. Differences start no earlier than 62, so a bracket of two differences enters only from deficit 124 on. Hence every affine combination of these six directions has the same terminal precision, original orders $(16,12)$ and regularity.

The exact ten-equation ideal on this family has lexicographic leading monomials $x_0,x_1,x_2,x_3,x_4,x_5^4$. It is proper, and its triangular basis constructs a parameter tuple from a root of a monic quartic in $x_5$. Conjugating the field coefficients supplies the other normalized symbol. Consequently both admit regular polynomial approximants satisfying
$$
 [P,Q](t^n)=t^n+O(t^{n+3})\quad\text{for every }n\ge0.
$$
This proves agreement through the second positive ordinary shift. It does not provide unbounded precision. [Exact test, using solve(2, earlier=True)](check_quartic_joint.py)

The eliminant is square-free, so it gives four distinct parameter tuples per normalized terminal symbol. At shift three the upper degree bound permits $t^{b+3}\partial_t^b$ only for $0\le b\le3$. For each of the four tests on inputs $1,t,t^2,t^3$, reduce its parameter polynomial modulo the triangular basis and take the gcd of the resulting univariate polynomials with the quartic. The gcd has degree zero. Thus none of the four tuples survives all third-shift tests. Deficits through 108 in $P$ and 91 in $Q$ already determine this shift, so later corrections cannot repair these fixed choices. Exact existence with different early data remains open.

### A third-shift condition determined by the two leading coefficients

For any regular order-$(16,12)$ pair satisfying terminal precision 109 and ordinary agreement through shift two, let $B=[P,Q]-1=\sum B_j(t)\partial_t^j$. Then
$$
[t^5]B_2=-[t^{105}]B_{27}
=-[t^{105}](16p_{16}q'_{12}-12q_{12}p'_{16}).
$$
This identity holds for all early parameter choices under those two precision hypotheses.

Indeed the largest upper degree $L$ of $B$ is at most six. Here a monomial $t^a\partial_t^j$ has upper degree $4j-a$. If $B\ne0$, take the homogeneous symbol at its largest upper degree in the translated chart, in the form $u^L H(z)$ with $z=v/u^2$. The polynomial $H$ has degree at most 27. Each terminal monomial on this face has deficit $5j-4L\ge110$, so $z^{\lceil(110+4L)/5\rceil}$ divides $H$ for the positive $L$ under consideration. Undoing the shift replaces $z$ by $Z-1$, with $Z=t^4\xi$. Leibniz corrections have strictly lower upper degree. A surviving term of degree $j$ in $H(Z-1)$ has ordinary shift $3j-L$. Since the residual raises valuation by at least three, the polynomial has a zero of multiplicity at least $\lceil(L+3)/3\rceil$ at $Z=0$. For $L=4,5,6$ these multiplicities at the two distinct roots sum to more than 27, excluding these degrees. At $L=3$ they are exactly 25 and 2. The face therefore equals $c(Z-1)^{25}Z^2$ in original coordinates, or is zero when the largest degree is less than three. Its coefficients of $Z^2$ and $Z^{27}$ are $-c$ and $c$, which gives the identity. The order-27 commutator coefficient follows directly from the Leibniz rule.

Write $p_{16}=a t^{48}A$, $q_{12}=b t^{36}C$ with $A(0)=C(0)=1$. The top coefficient is $4ab t^{84}(4AC'-3CA')$. The upper degree bound of three forces $C^4/A^3=1+O(t^{22})$. The second-derivative component of the third-shift equation is therefore equivalent to the explicit next requirement $[t^{22}](C^4/A^3)=0$. This pins one obstruction to ordinary Taylor coefficients of the two leading terms alone. Lower-order terms still enter the other third-shift equations.

### Restoring the third shift and locating the remaining fourth-shift freedom

The eight directions at $79,75,83,71,87,62,91,58$, with the compensations at 63 and 67, admit simultaneous agreement through ordinary shift three. The seven-direction subfamily omitting 58 has unit ideal. On the eight-direction family every parameter difference starts at deficit at least 58. Thus all fourteen ordinary coefficient tests are quadratic in the parameters and all affine combinations retain the terminal equations through 109. Five parameters can be eliminated by equations with nonzero constant linear coefficient in the eliminated variable. Substitution gives a bijection of solution sets at each step. On the remaining parameters $x_1,x_3,x_7$ the lexicographic basis has leading monomials $x_1,x_3,x_7^4$. A complex root of the last equation therefore yields polynomial operators of orders $(16,12)$ with $[P,Q](t^n)=t^n+O(t^{n+4})$ for all $n\ge0$. Conjugation gives the other terminal symbol. [Exact quadratic equations and elimination, using solve(3, earlier=True)](check_quartic_joint.py)

The fourth shift is the first one for which fixing the terminal coefficients through 109 leaves a possible contribution from the uncomputed tail. The general cutoff is 112 for $P$ and 95 for $Q$. For deficits $110,111,112$, the largest allowed momentum indices of $P$ are $14,15,16$ by congruence. Their respective largest upper degrees $i+2j$ are $-9,-8,-7$. Thus only $u^{-39}v^{16}$ at deficit 112 can affect the fourth shift. After inverse translation its lowest ordinary shift is multiplication by $t^7$. The lowest ordinary shift of $Q$ is a multiple of $\partial_t^3$, since regularity and upper degree at most 12 force $a=0,j=3$ when $a-j=-3$. Therefore the entire later correction to $[t^{n+4}]([P,Q]-1)(t^n)$ must be a scalar multiple of $(n)_3-(n+7)_3$. This allows the missing coefficient to be eliminated exactly when screening the fourth shift. The residual has upper degree at most six, so the first four monomial inputs determine this diagonal.

The final quartic is square-free. At each of its four roots let $E(n)$ denote the fourth-shift residual of the finite pair and $H(n)=(n)_3-(n+7)_3$. Since $H(0)=-210$, eliminating the unrestricted missing scalar leaves three tests $H(0)E(n)-H(n)E(0)=0$ for $n=1,2,3$. After the five coordinate substitutions and reduction modulo the triangular basis, their gcd with the quartic is constant. None of the four tuples per normalized symbol extends to an exact pair, even allowing all as-yet uncomputed terminal coefficients. Other early choices remain open.

### Conditional rank-one nonsurjectivity, with a specific missing element

Suppose $P,Q\in\mathbb C[t][\partial_t]$ have $[P,Q]=1$, and the leading coefficient $a$ of $P$ has finite valuation $s\ge m$ at $t=0$, where $m=\operatorname{ord}P\ge1$. The endomorphism $\Phi(\partial_t)=P,\Phi(t)=Q$ then omits the original coordinate $t$. In particular an exact polynomial pair of the current orders and leading valuations would already be a counterexample in rank one. The additional factorization test would give a second possible certificate.

To prove this, put $B_0=t$, $B_{r+1}=[P,B_r]$. Inductively $B_r$ has order $j_r=r(m-1)$ and its leading coefficient $b_r$ has valuation $e_r=1+r(s-1)$. In the row of order $m+j_r-1$ the coefficient of the bracket is $mab_r'-j_ra'b_r$ by Leibniz. At valuation $s+e_r-1$ its lowest coefficient is the product of the lowest coefficients of $a,b_r$ times
$$m e_r-j_r s=m+r(s-m)>0.$$
Hence that row survives and proves the induction. In particular every $B_r$ is nonzero. For the order-16 branch the orders are $15r$, the valuations are $1+47r$, and the successive factors are $16+32r$.

On the image of $\Phi$, the derivation $[P,-]$ is locally nilpotent. Indeed $[\partial_t,-]$ differentiates polynomial coefficients, so enough iterations kill each polynomial differential operator, and $\Phi$ intertwines the brackets. If $t$ had a preimage, some $B_r$ would vanish. This proves the specific omission. Simplicity of $A_1(\mathbb C)$ also makes $\Phi$ injective. The same bracket induction holds for formal coefficients and then proves $t\notin\mathbb C\langle P,Q\rangle$ whenever $[P,Q]=1$: on polynomial words in the pair, taking $[P,-]$ repeatedly lowers the number of $Q$ factors. A formal pair alone still supplies no endomorphism of the polynomial Weyl algebra unless its two images are polynomial. This argument makes no existence assertion for either coefficient ring.

The same argument covers **every positive leading valuation**, including the low slopes in the original local lemma. If $0<s<m$, start with $B_0=\partial_t$ instead. The inductive orders and valuations are $j_r=1+r(m-1)$ and $e_r=r(s-1)$. The scalar factor in the next top coefficient is $me_r-j_rs=-s+r(s-m)<0$. This proves that all iterates survive, including $s=1$ when the first derivative term may have zero leading coefficient. The omitted element is now $\partial_t$. Together the two cases show that any positive-order operator with nonconstant polynomial leading coefficient cannot be the image of a standard generator under an automorphism of $A_1(\mathbb C)$: pick a complex zero and use $t-t_0$ or $\partial_t$ according to its multiplicity. For a polynomial canonical pair, either image with such a zero thus proves nonsurjectivity. The argument is a criterion, with no claim of historical priority.

### Fourth-shift repair at terminal precision 109

Extend the preceding eight directions by the second free coefficient at 95 and the free coefficient at 66. For each parameter direction and the origin the terminal commutator holds through 109, and all pairwise variations enter the terminal commutator only beyond 109. The ordinary equations through shift three stay in the system. For shift four write $E(n)$ for the current residual on $t^n$ at $t^{n+4}$ and $H(n)=(n)_3-(n+7)_3$. Use the three equations $H(0)E(n)-H(n)E(0)=0$, $n=1,2,3$. They are sufficient for the finite test: one can add a scalar multiple of $u^{-39}v^{16}$ to $P$. Its third-order partner coefficient is nonzero because the upper face of $Q$ in original variables is $E_0(Z-1)^9Z^3$ with $E_0\ne0$, so $q_3(0)=-E_0$. The missing multiplier can therefore be chosen to annul the whole diagonal. This added word is regular before translation (its minimal valuation shift is seven) and its deficit is 112, above the enforced terminal cutoff.

On nine directions (ending at 95), the reduced Gröbner basis is $[1]$. Adding 66 gives a proper ideal. After exact coordinate substitutions the remaining variables are $x_1,x_3,x_7,x_9$, with leading monomials $x_1,x_3,x_7,x_9^4$. A root of the univariate quartic gives an approximant over the algebraic closure for each normalized terminal symbol. The proved statement is simultaneous terminal precision 109 and $[P,Q](t^n)=t^n+O(t^{n+5})$ for every $n\ge0$. In particular, choosing the coefficient at deficit 112 enforces an ordinary condition; the terminal equations at deficits 110 through 112 have not been required in this construction. [Exact verifier, solve(4, earlier=True)](check_quartic_joint.py)

### A leading-coefficient check for the missing terminal row

Let $B=[P,Q]-1$ for any regular approximant with terminal agreement through 109 and ordinary agreement through shift four, including its chosen correction at deficit 112. If nonzero, its largest upper degree $L$ is at most two. In fact the terminal and ordinary root multiplicities on the top face are at least $\lceil(110+4L)/5\rceil$ and $\lceil(L+5)/3\rceil$, respectively, wherever these bounds are positive. Their sum exceeds the order bound 27 for $L=3,4,5,6$. At $L=2$ the sum is exactly $24+3=27$. Hence the only possible degree-two face in translated coordinates is $c z^{24}(z+1)^3$, with $z=v/u^2$. The coefficient at momentum degree 24 (terminal deficit 112) equals the coefficient at momentum degree 27. In original coordinates the latter is $[t^{106}](16p_{16}q'_{12}-12q_{12}p'_{16})$. Thus this terminal equation at 112 is equivalent to a test on the two leading coefficients alone. With $p_{16}=a t^{48}A,q_{12}=b t^{36}C$ and $A(0)=C(0)=1$, it asks for $[t^{23}](C^4/A^3)=0$, since the lower relative coefficients already vanish by $L\le2$.

Once terminal agreement through 112 and ordinary agreement through four both hold, the upper degree is at most one: at $L=2$ the new terminal multiplicity is at least 25, and the ordinary multiplicity is at least three. At $L=1$ the possible top face in original coordinates is $(Z-1)^{24}Z^2(cZ+d)$, where $Z=t^4\xi$. Comparing its coefficients at powers $2,26,27$ gives the next necessary relation
$$[t^7]B_2=[t^{103}]B_{26}+24[t^{107}]B_{27}.$$
The common value must vanish for agreement through shift five. The other fifth-shift coefficients require separate checks.

### A uniform next-shift test at growing terminal precision

For the normalized order-$(16,12)$ family let $h\ge0$ and $D_h=96+4h$. Suppose a regular pair satisfies terminal precision $D_h$ and ordinary agreement through shift $h$. The entire next ordinary shift, allowing **every** coefficient beyond $D_h$ to vary, can be tested on $1,t,t^2,t^3$ with one adjustable scalar. The result is uniform in $h$.

Indeed a terminal monomial of the residual has order $j\le27$, deficit $d>D_h$, and upper degree $i+2j=(5j-d)/4\le9-h$. In original coordinates this implies $4b-a\le9-h$ for each $t^a\partial_t^b$. At shift $a-b=h+1$ one obtains $3b\le10$, so its action on $t^n$ at $t^{n+h+1}$ is a polynomial $E(n)$ of degree at most three. The four initial values determine it.

A later $P$ monomial can affect this shift only if $i+2j\ge-h-4$, because $Q$ lowers valuation by at most three. Since $d=4+5j-4(i+2j)>96+4h$ and $j\le16$, the only possibility is $j=16$, $i=-h-36$, $d=D_h+4$. To check equality, $j\le15$ would imply $d\le95+4h$, while for $j=16$ the deficit is a multiple of four. All later $Q$ coefficients lie beyond their cutoff $79+4(h+1)$ and cannot contribute. Under the inverse shift, $u^{-h-36}v^{16}$ is regular and its lowest ordinary shift acts by multiplication by $t^{h+4}$. Consequently the only adjustable direction in $E(n)$ is the nonzero multiple $q_3(0)H_h(n)$, where $H_h(n)=(n)_3-(n+h+4)_3$. This quadratic polynomial has nonzero constant term. Exactly three projected equations
$$H_h(0)E(n)-H_h(n)E(0)=0\qquad(n=1,2,3)$$
are necessary and sufficient to achieve shift $h+1$ **while preserving terminal precision $D_h$**. Sufficiency follows by adding the indicated monomial with its uniquely determined scalar. To establish terminal precision $D_{h+1}$ as well, the four new terminal rows still require verification. The countable-variable result above explains why solving the joint stages for unbounded $h$ would settle formal existence, even if different initial coefficients are selected at each stage.

### Simultaneous terminal precision 112 and ordinary shift four

Running the regular recursion through 112 for the origin and every unit direction fixes the coefficient at 112 by the terminal equations themselves. The full fourth-shift equations are imposed on the resulting words, with no independently chosen tail parameter. Nine directions give the unit ideal. On the ten directions ending at deficit 66, the ordinary commutator equations reduce to a proper ideal with leading monomials $x_1,x_3,x_7,x_9^4$ after six exact coordinate substitutions. More directly, the ordinary tests are the four nonpositive-shift entries and the $3+3+4+4$ entries for positive shifts one through four. All variations start at deficit at least 58; quadratic products of variations first enter at deficit at least 116. The affine-family terminal check thus covers every row through 112. This proves simultaneous agreement at $(D,h)=(112,4)$ for both normalized symbols. [Exact verifier, solve(4, True, 112)](check_quartic_joint.py)

The quartic is square-free, giving four distinct parameter tuples per normalized symbol. Applying the uniform test at $h=4$ permits the still-uncomputed coefficient at deficit 116 in $P$ to vary freely. For $n=1,2,3$ the three projected equations reduce modulo the triangular basis to univariate polynomials with constant common gcd with the quartic. No root survives. Thus none of these fixed tuples extends exactly, even with every later coefficient allowed to vary. Solvability for different early coefficients remains open.

### Two ordinary scalar equations and a joint leading-coefficient obstruction

At any joint stage $(D_h,h)=(96+4h,h)$, let $B=[P,Q]-1$. If $B\ne0$, its largest upper degree $L$ actually satisfies $L\le5-h$. Write $k=L+h$. The coarse bound above gives $k\le9$. At the top face the terminal root multiplicity is at least $\lceil(97+4k)/5\rceil$ and the ordinary root multiplicity is at least $\lceil(k+1)/3\rceil$. For $k=6$ their sum is $25+3=28$, and both are nondecreasing. This excludes all $k\ge6$ because the face polynomial has degree at most 27. In particular the shift-$h+1$ polynomial now has degree at most **two**: $3b\le(5-h)+(h+1)=6$. This sharpens the four-input bound above.

Write $b_j=[t^{h+1+j}]B_j$ for $j=0,1,2$. Then the full residual on the next diagonal is $E(n)=b_0+b_1 n+b_2(n)_2$. With $s=h+4$, the available tail direction is proportional to
$$
 (n)_3-(n+s)_3=-3s(n)_2-3s(s-1)n-s(s-1)(s-2).
$$
Consequently the next ordinary shift can be made zero, preserving the current terminal cutoff, **if and only if**
$$b_1=(h+3)b_2,\qquad 3b_0=(h+3)(h+2)b_2.$$
It suffices to test the inputs $1,t,t^2$; the previous fourth input is redundant under the joint hypotheses.

There is also a necessary test for the *new terminal cutoff*. At $L=5-h$, the two multiplicity bounds are 24 and 2. In original symbol coordinates $Z=t^4\xi$ the face must have the form $(Z-1)^{24}Z^2(cZ+d)$, with $c=d=0$ when the actual upper degree is smaller. Here $c=[t^{103+h}]B_{27}$ and $d=b_2$. In particular $d=[t^{99+h}]B_{26}+24c$. Reaching $(D_{h+1},h+1)$ would lower the maximum upper degree to $4-h$, so the entire displayed face must vanish.

Only the same tail coefficient can affect this face. For a new coefficient of $P$, its upper degree must be at least $-h-4$, since the upper degree of $Q$ is 12 and a bracket lowers upper degree by at least three. The unique possible term is $u^{-h-36}v^{16}$. Every $Q$ tail term has upper degree at most $-h-9$, hence its bracket with $P$ has upper degree at most $4-h$. To compute the change, write $z=Z-1$, $A=-h-4$. The translated upper symbols of the added term and of $Q$ are $u^A z^{16}$ and $E_0u^{12}z^9(z+1)^3$, with $E_0\ne0$. The upper Poisson coefficient for $u^A f(z),u^{12}g(z)$ is $Af g'-12f'g$. Factoring it gives
$$E_0 z^{24}(z+1)^2\big[-12(h+20)(z+1)+3(h+4)\big].$$
Therefore the invariant
$$ (h+4)[t^{103+h}]B_{27}+4(h+20)[t^{h+3}]B_2 $$
must already be zero for a joint extension with those initial coefficients. Together with the two ordinary tests this is sufficient to remove both the next ordinary diagonal and this whole highest face, using the same tail scalar. Lower terminal rows still have to be solved. This necessary check uses the top and second-order coefficients of the residual and involves no Gröbner basis.

The quadratic bound is sharp from order and filtration data alone. For $b=0,1,2$ take $j=19,21,24$, respectively, and consider the test operator
$$R_b=t^{h+1+2j+b}(t^2\partial_t-t^{-2})^j\partial_t^b.$$
It is regular: all powers of $t$ in the coefficients after multiplying on the left are nonnegative. Its order $j+b$ is at most 27, and its terminal deficit starts at $4h+4+5j-12b>96+4h$. Its first ordinary shift is $h+1$, acting by $(-1)^j(n)_b$. Thus each of the three coefficients of a quadratic can occur separately for regular residual operators obeying the stated bounds. Quotienting by the one available tail direction leaves a two-dimensional obstruction space at this level of information. These test operators describe the filtration bounds; they are not asserted to be residuals of the specific canonical-pair search.

The joint leading-coefficient test also distinguishes information invisible on that ordinary diagonal. The operator $t^{h+55}(t^2\partial_t-t^{-2})^{24}\partial_t^3$ has upper degree $5-h$, translated upper face proportional to $z^{24}(z+1)^3$, terminal deficit $4h+100$, and initial ordinary shift $h+4$. It therefore passes the two ordinary tests with $b_0=b_1=b_2=0$, while its order-27 coefficient at degree $103+h$ is nonzero. This witnesses independence of the joint face condition within the ambient filtered operator space.

### Fifth-shift repair and failure of the joint step at 116

At $(D,h)=(112,4)$, add the direction at 99 to the earlier ten directions and eliminate the single possible tail correction from the two fifth-shift tests. The ideal on eleven directions is the unit ideal. Adding a twelfth direction at deficit 70 changes the result: exact row reduction and coordinate substitution leave three polynomial equations in $x_7,x_9,x_{11}$. The reduced Gröbner basis is proper, with standard monomials $1,z,z^2,y,yz,y^2,x,xz$ for $(x,y,z)=(x_7,x_9,x_{11})$. Thus the solution algebra has dimension eight over $\mathbb Q(\sqrt6)$, counting multiplicity. In particular the complex solution set is nonempty. Both normalized branches admit polynomial approximants satisfying terminal precision 112 and $[P,Q](t^n)=t^n+O(t^{n+6})$ for every $n\ge0$. The adjustable regular word at deficit 116 is included when making this last assertion.

For the same entire twelve-direction family the joint obstruction at $h=4$ is
$$8[t^{107}]B_{27}+96[t^7]B_2.$$
The verifier computes the first term using just the leading polynomial coefficients of the two input words and the second by the second finite difference on $1,t,t^2$. It forms the full quadratic parameter polynomial including all cross terms. Adjoining it to the successful fifth-shift ideal gives the unit ideal over the quadratic field. Therefore **no fifth-shift solution on this family can retain that ordinary agreement and pass all terminal rows through 116**, even if every coefficient beyond 112 is allowed to vary. This is an exact incompatibility on the twelve directions and their fixed complementary early data. It is independent of any particular root, multiplicity, or solver timeout. Other early choices remain open. [Verifier, solve(5, True, 112)](check_quartic_joint.py)

### Three scalar tests characterize a full joint step

At $(D_h,h)=(96+4h,h)$ the necessary equations above are also sufficient to extend a fixed regular jet to $(D_h+4,h+1)$. Specifically they are
$$b_1=(h+3)b_2,\qquad 3b_0=(h+3)(h+2)b_2,\qquad (h+4)[t^{103+h}]B_{27}+4(h+20)b_2=0,$$
where $B=[P,Q]-1$ and $b_j=[t^{h+1+j}]B_j$. Choose the momentum-16 tail coefficient at $D_h+4$ to kill the ordinary diagonal. The third equation kills the whole upper face of degree $5-h$ with the same choice. Hence the residual has upper degree at most $4-h$.

For deficit $d=D_h+l$ the next unknowns enter through the terminal Poisson map $L(A,C)=\{A,Q_0\}+\{P_0,C\}$, on weights $4-d,3-d$ with momentum bounds 16 and 12. All these terms have negative upper degree and are regular after inverse translation. Apart from the already prescribed momentum-16 term, their upper degrees are at most $-h-5$ in $P$ and $-h-9$ in $Q$. They preserve the ordinary diagonal and do not create a residual above upper degree $4-h$. Solve in increasing deficit, including previous corrections in the known right-hand side.

For $l=1,2,3$ the last possible output momenta are 25, 26, 27 of respective upper degrees $7-h,8-h,9-h$. Their residuals already vanish. Order the input columns first by operator ($P$, then $Q$) and then by increasing momentum. Take all output rows through momentum 24 in increasing order, and take the first square set of columns. For $l=1,2,3,4$ the determinant is a nonzero constant times
$$\prod_{j=0}^{s_l-1}(3h+k_l+j),\qquad (s_l,k_l)=(6,68),(6,69),(6,70),(7,70).$$
All entries are affine in $h$: the momentum indices stay fixed, and each Poisson coefficient is linear in the varying $u$ exponent. The [verifier](check_quartic_step.py) proves each identity by $s_l+1$ exact evaluations over the quadratic field and checks the scale. Conjugation treats the other normalized symbol. For $l=4$ the last row, momentum 24, has upper degree $5-h$ and already vanishes. Only the prescribed momentum-16 column can hit it. Expanding that nonzero determinant on its last row leaves an invertible minor on the other six rows. Thus all remaining terminal equations are solvable for every $h\ge0$. The four rows leave $1,1,2,1$ free coefficients, respectively.

### Testing two successive stages with one extension

Two joint extensions of the same fixed jet agree on the prescribed momentum-16 term. Use representatives truncated at $D_{h+1}$; higher tails do not affect the tests at that stage. On the next relevant upper faces their differences are $a u^{-h-5}z^{15}$ in $P$ and $b u^{-h-9}z^{12}$ in $Q$, both at deficit $D_h+3$. These are the only degrees able to affect residual upper degree $4-h$. Only the first difference affects the ordinary shift $h+2$, and its leading ordinary part is multiplication by $-a t^{h+5}$. Its bracket with the lowest part of $Q$ is a multiple of the available tail direction $H_{h+1}$. Hence both projected ordinary tests are unchanged.

Write the translated upper faces of the initial pair as $C u^{16}z^{12}(z+1)^4$ and $E u^{12}z^9(z+1)^3$. Momentum 23 at residual upper degree $4-h$ has terminal deficit $D_h+3$, already matched in both extensions. Its Poisson coefficient gives $-9(h+25)Ea+12(h+25)Cb=0$. The contribution at momentum 27 is therefore $16(h+21)Cb=12(h+21)Ea$. The coefficient of $(n)_2$ in the next ordinary diagonal changes by $-3(h+5)Ea$, because the lowest part of $Q$ is $-E\partial_t^3$. In the joint invariant for stage $h+1$ these changes cancel:
$$(h+5)12(h+21)Ea+4(h+21)(-3(h+5)Ea)=0.$$
The verifier also checks these identities symbolically. Thus the five free coefficients cannot change any of the following three tests. Testing any one extension decides whether the same early jet admits a second successive step. This gives no assertion that some jet passes indefinitely.

### Normalizing two of the five free coefficients

Work in terminal normal order with $u=t^{-1}$, $[u,v]=1$, and $v=t^2\partial_t-t^{-2}$ in the original chart. At any of the four new deficits $d=96+4h+l$, the complete kernel of the row map has basis
$$
  (\{H,P_0\},\{H,Q_0\}),\qquad H=u^iv^j,\quad 4i+3j=7-d,\quad 0\le j\le4.
$$
Indeed the brackets have the required weights and momentum degrees at most 15 and 12. Jacobi and $\{P_0,Q_0\}=1$ put them in the kernel. The two brackets determine both partial derivatives of $H$ because the Jacobian determinant is one. Their common kernel on Laurent polynomials consists of constants. All the displayed monomials have negative weight, so the directions are independent. Their momentum indices at the four successive deficits are $\{2\},\{3\},\{0,4\},\{1\}$, exactly exhausting the four nullities established by the determinant calculation. This describes the freedom at each row after fixing the preceding rows. [Verified identities](check_quartic_step.py)

The $j=0,1$ choices arise from actual formal changes preserving the original ring and derivative orders. Use $\exp(\lambda\operatorname{ad} H)$ for the normally ordered monomial. When $j=0$, $H=u^i=t^{-i}$ is multiplication. When $j=1$, $H=t^{2-i}\partial_t-t^{-2-i}$ is first order. For $i\le-2$ its vector-field part raises valuation by at least three; its scalar part is constant or has positive valuation. Subtracting the constant has no effect on the adjoint action. The exponential and its inverse are therefore well-defined in the formal topology. More explicitly, on series these are formal substitutions tangent to the identity combined with multiplication by units, as follows by solving the flow of the vector field and integrating the resulting scalar term. Conjugation preserves regular coefficients and finite derivative order. In terminal weights the first change occurs at deficit $d=7-4i-3j$ by the Poisson formula, with repeated brackets strictly lower. The upper face is preserved since the generators used here have upper degree at most zero and an upper bracket lowers degree by three.

At $v=0$ the terminal derivatives satisfy $(P_{0,u},P_{0,v})=(1,0)$ and $(Q_{0,u},Q_{0,v})=(0,1)$. The leading change of the multiplication coefficient in $P$ is therefore $-u^i$ for the generator $u^iv$, and that in $Q$ is $i u^{i-1}$ for $u^i$. The other multiplication coefficient has zero leading change in each case. In the $j=0$ family one can start at $i=-1$ (deficit 11), since multiplication by $t$ also gives a regular conjugation. In the $j=1$ family start at $i=-2$ (deficit 12). In increasing deficit these operations kill every terminal multiplication coefficient with $u$ exponent at most $-2$ in both operators. Subsequent steps preserve the earlier choices. The generators tend to arbitrarily high original valuation, so their compositions and inverses converge coefficientwise. Every regular formal pair with the prescribed faces consequently has a representative satisfying, in the terminal representation $v=-\partial_u$,
$$
 P(1)=u+a_0+a_1/u,\qquad Q(1)=b_0+b_1/u.
$$
This reduces the five row choices to three per full high-deficit stage for the formal existence question. An infinite formal change of variable can take polynomial operators to formal operators; polynomiality of an exact witness must be checked in its own coordinates.

There is an additional exact elimination in this normal form. Write $P=\sum p_j(u)v^j$ and $Q=\sum q_j(u)v^j$. Applying $[P,Q]=1$ to $1$, using $v(u)=-1$ and $v^j(u^{-1})=j!u^{-j-1}$, gives
$$
 (1-a_1u^{-2})q_1
 =1-b_1\sum_{j=1}^{16}j!p_j u^{-j-1}
   +a_1\sum_{j=2}^{12}j!q_j u^{-j-1}.
$$
The multiplier has constant term one in $t$. Thus the entire terminal coefficient $q_1$ is determined by the other positive-order coefficients and two scalars. This is only the commutator equation on the input $1$; the other derivative rows are still required.

The constant translations $P\mapsto P-a_0$, $Q\mapsto Q-b_0$ preserve the commutator, the two faces and the original coefficient ring. Hence only $a_1,b_1$ need be kept in the two terminal multiplication coefficients if generator translations are allowed. In the special case $a_1=b_1=0$ the input-$1$ equation reads $q_1=1$.

### Reconstructing the partner from its action on 1

In terminal normal order write $P=u+\sum_{s\ge0}u^{-s}A_s(v)$, $Q=\sum_{s\ge0}u^{-s}B_s(v)$, with $v=-\partial_u$. Each coefficient is a polynomial in $v$. This expansion is forced by the prescribed terminal weights. For given $P$ and multiplication coefficients $B_s(0)$, there is exactly one solution of $[P,Q]=1$ in this row-by-row completion. It may have unbounded differential order. In row zero $B_0'=1$. For $s\ge1$,
$$
 B_s'=-\sum_{a+r+l=s,\ l\ge1}\frac{r^{\overline l} A_a^{(l)}B_r-a^{\overline l}B_r^{(l)}A_a}{l!}.
$$
Primes and superscripts in parentheses denote derivatives in $v$, and the overline denotes a rising factorial. Only $r<s$ enters. This follows from normal ordering via $[u,Q]=\partial_v Q$ and $v=-\partial_u$. Integration in $v$ followed by adding $B_s(0)$ gives the row. Each row is finite even when the orders of successive rows grow. In the normal form just obtained, $B_s(0)$ is zero except for $B_1(0)=b_1$, so the problem reduces to a single operator $P$ and a scalar. The result still has to satisfy the order-12 bound, face conditions and regularity after inverse translation.

In fact for a fixed $P$ of order 16 there is **at most one** order-at-most-12 exact partner modulo adding a constant, even before choosing these multiplication coefficients. Here is a differential-field argument. Work over $\mathbb C((t))$ on the order-16 branch, where the leading coefficient has a sixteenth root $r$ since its valuation is 48. In the pseudodifferential operator ring one constructs $R=P^{1/16}$ with leading term $r\partial_t$: equating the next coefficient of $R^{16}$ successively divides by $16r^{15}$. Every pseudodifferential operator commuting with $P$ has an expansion in powers of $R$ with constant coefficients, bounded above in exponent. For a commuting leading term $c\partial^j$ the leading bracket gives $(c/r^j)'=0$; subtract its constant multiple of $R^j$ and continue downward. These series commute with each other. If an exact differential partner $Q$ exists, $[Q,R]$ centralizes $P$ by Jacobi and hence commutes with $R$. Therefore $[Q,R]=-R^{1-16}/16$. On a centralizing operator with top power $R^j$ the derivation $[Q,-]$ lowers the top power by 16 whenever $j\ne0$. If a nonzero centralizing differential operator has order not divisible by 16, iteration produces a nonzero differential operator of negative order, an impossibility. If its order is divisible by 16, subtract a scalar multiple of the corresponding power of $P$ and induct. The differential centralizer is thus $\mathbb C[P]$. Two order-12 partners differ by a constant. In particular the normalized scalar $b_1$ is unique for a fixed $P$ if an exact partner exists. The polynomial Weyl-algebra centralizer statement is also a published theorem. [Guccione, Guccione and Valqui](https://arxiv.org/abs/0912.5202)

**Exact test on a regular seed.** Take $P$ to be the sum of the regular words $W_{ij}$ for the four terms in $P_0$, with the coefficients of $P_0$. Subtract all terminal multiplication terms other than $u$. Those removed terms have nonpositive $u$ exponents, so this is a polynomial correction in $t$ and leaves both faces intact. The seed has order 16 and original leading valuation 48. For the positive-square-root terminal branch the recursion forces
$$
 [u^{-11}v^{14}]Q=(1438-82\sqrt6)/13125.
$$
The conjugate value is also nonzero. This coefficient is independent even of arbitrary lower multiplication data for $Q$ consistent with its face. Subtract an arbitrary scalar first. A change in $B_s(0)$ with $s\ge1$ has weight at most $-4$. By induction all terms it produces in the recursion have weight at most $-4$: a bracket with a term of $P$ of weight at most 4 lowers the combined weight by at least 7, and integration in $v$ adds 3. The displayed monomial has weight $-2$. It therefore cannot be changed. No order-12 partner with these terminal data exists for this particular seed. [Exact recursion and independent normal-product checks](check_quartic_partner.py)

**Which scalar can be removed.** Put $P(1)=u+a/u$ and $Q(1)=b/u$ after translations. If $b\ne0$, the target shear $P\mapsto P-(a/b)Q$ sets $a=0$ without altering the prescribed faces or orders. There is another regular formal coordinate change worth checking when $b=0$. Write the coefficient of $u^{-1}$ in the full normal symbol of $P$ as $A_1(v)$, of degree at most two. The row recursion at $s=1$ gives $B_1(v)=b$ identically. Make the original coordinate substitution $u\mapsto\phi=(u^2+2c)^{1/2}=u+c/u+O(u^{-3})$ with leading term $u$. It is tangent to the identity in $t$. The terminal momentum transforms to $(\phi')^{-1}(v+u^2)-\phi^2$, whose multiplication part is $-c+O(u^{-2})$ and whose $v$ coefficient is $1+O(u^{-2})$. Consequently the transformed $u^{-1}$ coefficients in the actions on $1$ are $c+A_1(-c)$ and $b$, respectively. Derivatives on the transformed coefficients introduce no terms of that order. This change preserves the two faces, since $u$ and $v$ keep their leading symbols in both filtrations. Subsequent high-deficit normalizations and constant translations preserve those two $u^{-1}$ coefficients. Over $\mathbb C$ the first can therefore be set to zero unless $A_1(v)=v+a$ with $a\ne0$. Only the simultaneous subcase $b=0$, $A_1(v)=v+a$ and $a\ne0$ resists both displayed reductions. No impossibility for that subcase is claimed.

A free correction does remove this first defect: add $(1438-82\sqrt6)/4875$ times $W_{-7,9}$ with its terminal multiplication part subtracted. Direct reconstruction now makes $[u^{-11}v^{14}]Q=0$, but forces $[u^{-13}v^{15}]Q=(82\sqrt6-1438)/5625$. The latter has weight $-7$, so multiplication data from $u^{-2}$ onward cannot affect it. The verifier checks that the coefficient of the remaining scalar $b_1$ also vanishes. Thus this corrected seed and its conjugate are excluded even with arbitrary allowed terminal multiplication data.


### Simultaneous corrections to the regular seed

Let $s=\sqrt6$. Add $x,y,z$ times the regular words at $(-1,1),(-4,5),(-7,9)$ to the seed above, always removing the terminal multiplication part of each addition. For a partner of order at most 12 with the prescribed terminal face, all equations through deficit five reduce to
$$
x+(-27+19s/2)z-3+2s=0,\qquad
y+(-21/2+3s)z-2/5+3s/5=0.
$$
These give a line. At deficit seven the residual coefficient at $u^{-7}v^7$, after solving independent partner rows, is $176(1+s)/25$ throughout this line.

Enlarge the seed by $a,b,c$ times the words at $(-3,3),(-6,7),(-9,11)$ with the same multiplication normalization. The deficit-seven conditions now reduce to
$$
a+(-17+11s/3)c+44=0,\qquad b+(-8+4s/3)c+(1408+88s)/125=0.
$$
All equations through deficit nine admit the resulting two-parameter family. At deficit ten the exact compatibility ideal contains 1. Field conjugation gives both exclusions for the other symbol.

For verification, write the normal-symbol layers at weights $4-i$ and $3-j$ as $P_i,Q_j$. At deficit $d$ the normal product uses derivative indices $l$ with $i+j+7(l-1)=d$. The new partner layer enters only as $\{P_0,Q_d\}$. Use every monomial of weight $3-d$ and momentum degree at most 12, removing only the irrelevant additive constant at $d=3$. The verifier checks full column rank, solves independent rows, and appends every remaining row to the compatibility ideal over $\mathbb Q(s)$. This allows arbitrary partner multiplication data. Higher layers cannot alter these equations. These are contradictions for the two specified seed families. Independent changes to the first operator in other layers are outside the test. [Exact elimination](check_quartic_seed_family.py)


### A compulsory change at deficit twelve

Three additional regular words at $(-3,2),(-6,6),(-9,10)$ repair deficit ten. Through eleven the elimination leaves $c$ free and a nonconstant monic quadratic in the coefficient of $W_{-6,6}$ with the coefficient of $W_{-9,10}$ free. This system has complex solutions. At twelve it gives the unit ideal.

There is a shorter contradiction independent of the entire deficit-ten calculation. Keep the tested first-operator layers through seven and its inherited layer twelve. Allow *arbitrary* changes at layers eight through eleven and above twelve. In the deficit-twelve normal-product equation the first-order bracket uses layer pairs whose deficits sum to twelve. Changes at eight through eleven would have to pair with deficits one through four, all zero on both sides after scalar translation. The same statement holds for the induced changes to the partner at eight through eleven. The second-order terms use only deficits summing to five. Higher derivatives do not enter. Thus the obstruction survives all these changes.

After eliminating $x,y,a,b$ by the two preceding linear systems, the remaining three equations at deficit twelve are linear in the three quantities $cz,c,z$. Solving them as independent unknowns on the positive-square-root branch forces $cz>0$, $c<0$, and $z>0$. All three forced values lie in the real quadratic field even when the search is over the complex numbers. The identity between the product and its factors is impossible. Field conjugation excludes the other branch as well. Hence an exact solution with these early layers requires a different layer twelve.

Such a change exists through this precision. Add the regular words at $(-5,4),(-8,8),(-11,12)$ with independent coefficients, stripping their multiplication terms as before. The full compatibility ideal stays proper through thirteen and contains 1 at fourteen. A proper ideal gives a common complex solution of the finite equations. The unit ideal at fourteen excludes this twelve-parameter family, leaving independent changes at other layers open. [Exact verifier including the independent product contradiction](check_quartic_seed_family.py)


### Independent equations at deficits fourteen and fifteen

For regular-word seeds with initial deficits in $5\mathbb N+7\mathbb N$, the terminal equations have an additional grading through deficit 34. Every represented $d<35$ has a unique expression $5a+7b$ with $a,b\ge0$. Indeed, two representations would differ by $(7k,-5k)$, forcing $d\ge35$ for $k\ne0$. Normal expansion of $W_{ij}$ can add five when the $u^2v$ summand replaces $u^4$, and seven per normal-order contraction. Removing multiplication terms preserves the support assertion. In the commutator recurrence the extra $7(l-1)$ adds to the second index. The partner layers at gaps outside the semigroup vanish by injectivity of the leading-bracket matrix (modulo scalars). Consequently at a pure multiple of five or seven below 35 only earlier layers on the same axis and the current layer can enter. This statement assumes semigroup support for the first operator. It imposes no such restriction separately on its partner: the recurrence forces it in this range.

In particular, for the tested seeds, deficit fourteen only needs the equations at seven and fourteen. After eliminating the two linear constraints at seven, the three remaining rows at fourteen are quadratic polynomials in $c$. Their coefficient matrix in $(c^2,c,1)$ is invertible over $\mathbb Q(\sqrt6)$. Thus any solution would have $1=0$. Independent changes on the five-axis, including the previous deficit-ten repairs, cannot cure this obstruction. Adding the three normalized regular words at $(-4,2),(-7,6),(-10,10)$ repairs fourteen, even with all previous equations imposed.

At deficit fifteen, the five-axis equations at five, ten and fifteen alone give the unit ideal if the layer fifteen is inherited. The fourteen repair has no effect here. Adding the three words at $(-5,3),(-8,7),(-11,11)$ repairs fifteen. The full ideal stays proper through sixteen. At the mixed deficit $17=2\cdot5+7$, it contains 1, excluding this eighteen-parameter seed family for either conjugate symbol. These computations concern the indicated early choices; new mixed corrections are allowed in the unrestricted problem. [Exact matrix and ideal checks](check_quartic_seed_family.py)


### Rank of the correction matrix for a normalized first operator

For $d>7$, let $I_d$ consist of the positive momentum degrees $j$ of the regular-word corrections to $P$ at deficit $d$. Explicitly $i=(4-d-3j)/4$ must be integral, $j\le16$, $i+2j<16$, and $j+\max(0,\lceil(i+2j)/4\rceil)\le16$. These words preserve the upper face and are stripped of their terminal multiplication part. Let $J_d$ consist of the nonnegative degrees $j\le12$ with $3-d-3j$ divisible by four. Allow the full terminal partner layer on $J_d$.

The rank of the linear map $(A,B)\mapsto\{A,Q_0\}+\{P_0,B\}$ on these columns is
$$
 |I_d|+|J_d|-\#\{0\le j\le4:7-d-3j\equiv0\pmod4,\ j\ne1,\ j+11\in I_d\}.
$$
To see this, for a kernel pair the Laurent polynomial one-form $B\,dP_0-A\,dQ_0$ is closed by the kernel equation. It has nonzero Euler weight $7-d$. Contracting with $4u\partial_u+3v\partial_v$ and dividing by $7-d$ gives a Laurent polynomial primitive $G$. Since $\{P_0,Q_0\}=1$, the pair is $(\{G,P_0\},\{G,Q_0\})$. For a monomial $u^iv^j$ of $G$, the two top momentum degrees are $j+11$ and $j+8$. Neither leading coefficient cancels: cancellation requires $i=-2j/3$, which forces $7-d=j/3\ge0$. Thus $j\le4$ by the partner bound. Distinct monomials of this homogeneous weight have distinct top degrees. Those whose top degree exceeds the first-operator bound are successively eliminated from highest to lowest. The allowed positive first-operator degrees form an initial segment of a residue class, so once the top degree fits, all positive lower terms fit. A multiplication term occurs only for $j=1$, from the bracket with $u$, and precludes that monomial. This gives the count. Output rows of momentum degree above 24 are independent of all these columns and must be checked separately.

At $d=17$ the six rows of momentum degrees $1,5,9,13,17,21$ have six independent columns. Three come from $Q$ and three from $W_{-4,1},W_{-7,5},W_{-10,9}$ in $P$. For the eighteen-parameter family above, every higher residual coefficient at seventeen vanishes identically as a polynomial in the parameters, even before imposing earlier compatibility. Inverting the matrix gives and verifies a unique repair for **every** parameter point that survived through sixteen. This is a terminal order-bounded extension; regularity of the reconstructed partner in the original chart remains a separate constraint. [Exact inverse check and rank checks for deficits 8–104](check_quartic_seed_family.py)


### Automatic regularity of a bounded terminal partner

Fix a regular first operator on the $(16,12)$ branch with the prescribed upper face. An exact order-at-most-twelve partner in the terminal chart with the prescribed terminal symbol is automatically regular after inverse translation. Its upper face is also forced. Thus in the exact search one may enforce regularity and the upper face on the first operator alone.

Here is a pole test which also applies at finite precision. Put $O=\mathbb C[[t]]$. A finite-order Laurent differential operator $A$ has $A(O)\subseteq t^{-b}O$ for some $b\ge0$ because differentiation preserves $O$. If $A(O)\subseteq O$, every normal coefficient of $A$ lies in $O$: evaluate on $1,t,\ldots,t^{\operatorname{ord}A}$ successively, dividing by the nonzero factorials. Otherwise take the least such $b>0$ and an input attaining pole order $b$.

The lowest ordinary shift of $P$ is a nonzero multiple of $\partial_t^4$. Indeed, for an original term $t^a\partial_t^j$, regularity gives $a\ge0$ and the upper bound gives $4j-a\le16$. Equality $a-j=-4$ is possible only at $(a,j)=(0,4)$, and the prescribed face supplies its nonzero coefficient. Hence applying $P$ to a series of pole order $b>0$ gives pole order exactly $b+4$, since $(-b)_{\underline4}\ne0$. On the input above, $AP$ has pole order at most $b$ since $P(O)\subseteq O$. Therefore $[P,A]$ attains pole order $b+4$ on $O$. In particular $[P,A](O)\subseteq t^{-4}O$ forces regularity of $A$. The argument works with four replaced by any positive $a$ when the lowest shift of the regular first operator is a nonzero multiple of $\partial_t^a$.

For a bounded terminal partner the inverse translation makes sense coefficientwise over $\mathbb C((t))$: $j\le12$ bounds the pole contributed by $v^j$, while successive negative powers of $u$ tend to zero $t$-adically. At exact equality the pole test applies immediately. It already applies to any such order-bounded approximant satisfying the terminal commutator through deficit $D\ge115$. The residual $[P,A]-1$ has order at most 27 and terminal weight at most $-D-1$. Its inverse translation has upper degree at most $\lfloor(134-D)/4\rfloor\le4$, so it maps $O$ into $t^{-4}O$. This argument requires an actually regular $P$ with its prescribed face; it does not assume regularity of $A$.

For the upper face let $L$ be the largest upper degree of $A$, with symbols $t^{-L}G(Z)$ for $A$ and $t^{-16}F(Z)$ for $P$, where $Z=t^4\xi$ and $F=C(Z-1)^{12}Z^4$. The terminal monomial $u^{-6}v^9$ gives upper degree at least twelve: the inverse translation preserves the largest upper degree by an invertible affine substitution on its symbol. If $L\ge12$, the commutator face at degree $16+L-3$ vanishes for any residual of upper degree at most four. The Poisson equation is $16FG'=LF'G$. Comparing leading powers gives $\deg G=L$ since $\deg F=16$. The partner order bound gives $L\le12$, hence $L=12$ and $G$ is proportional to $(Z-1)^9Z^3$. Its normalization is determined by the terminal symbol. In particular a finite Laurent-polynomial partner satisfying exact equality in this setting gives an actual polynomial partner upon inverse translation.

At deficit seventeen the uniform cutoff does not yet apply. A separate finite check expands the partner in regular words by increasing deficit, subtracting all tails inherited from earlier words. At every layer through sixteen each forbidden coefficient reduces to zero modulo the terminal compatibility ideal. At seventeen the unique repair also admits these words. This supplies regular polynomial representatives of the partner through the stated precision for every surviving parameter point, on both conjugate branches. [Exact finite check](check_quartic_seed_family.py)


### The low-slope gcd-four endpoints and a scalar shift obstruction

For orders $4a,4b$ with $\gcd(a,b)=1$, let $l=3$ at leading slope $1/4$, or $l=2$ at slope $1/2$. On these no-tie paths the lowest shifts are $-la,-lb$ and their indicial polynomials $A,B$ have degrees $4a,4b$. There is a complete description of the commuting lowest terms. First remove the compulsory falling factorials $(X)_{la},(X)_{lb}$ from $A,B$. The remaining roots split into $4-l$ packets counted with multiplicity. Each packet lies on an orbit $\theta+l\mathbb Z$. In integer coordinates on that orbit take a subset $D$ bounded below, containing every sufficiently large integer, and closed under adding both $a$ and $b$. Its contributions to $A,B$ are the indices in $D\setminus(D+a)$ and $D\setminus(D+b)$ respectively. Conversely every such choice gives commuting lowest terms after restoring the falling factorials. It need not extend to a full canonical pair.

Indeed the falling factorials satisfy the commuting equation on their own, since their operators are powers of the derivative. For the extra root multiplicity polynomials $M,N$ on a given orbit the Euler product identity gives $(1-z^b)M=(1-z^a)N$. Expand $H=M/(1-z^a)=N/(1-z^b)$ at zero. Its coefficients are nonnegative integers, zero sufficiently far to the left. They are nondecreasing under steps $a,b$ and eventually periodic with both periods, hence eventually constant with value $h$. Their $h$ superlevel sets are the required sets $D$; taking differences recovers $M,N$. Each such set contributes exactly $a,b$ indices, one per residue class for each step. Counting degrees gives $\sum h=4-l$.

In particular for $(8,12)$ there are only **two shapes per packet**. Normalize the minimum of $D$ to zero. Closure under two and three forces $0,2,3,4,\ldots$, leaving only the choice of including one. In the consecutive case the extra roots of $A$ are $\theta,\theta+l$ and of $B$ are $\theta,\theta+l,\theta+2l$. In the gapped case they are $\theta,\theta+3l$ and $\theta,\theta+2l,\theta+4l$. At slope $1/4$ choose one packet; at slope $1/2$ choose two, allowing coincident orbits. This classification permits arbitrary complex centres.

**A restriction on the lower terms for any regular formal pair.** Collect normal monomials of an operator by shift as $t^s P_s(E)$, $E=t\partial_t$. For $s=-h<0$, regularity forces $(X)_h\mid P_{-h}(X)$. In the zero shift of the bracket, a term pairing shifts $-h,+h$ is $C(X)-C(X-h)$ where $C(X)=P_{-h}(X+h)Q_h(X)$. Reversing the two roles contributes the same expression with a minus sign and exchanged operators. Shift-zero terms commute. Only finitely many opposite shifts can contribute since both differential orders are finite.

If all nonzero opposite-shift contributions have magnitudes divisible by $g\ge2$, telescope every such difference with step $g$. For $h=kg$ its primitive is $C(X)+C(X-g)+\cdots+C(X-(k-1)g)$. At each of $X=-1,\ldots,-g$ the arguments to $P_{-h}$ in these terms lie between zero and $h-1$. Hence the total primitive vanishes at all $g$ points. Its backward difference cannot be a nonzero constant, as that would require a linear primitive. Thus the magnitudes of the contributing shifts of a canonical pair have gcd one. Here a contributing magnitude means that the sum of its two oriented commutators is nonzero; a zero sum has zero telescoped primitive since that primitive is constant and vanishes at $-1$.

For both low-slope branches this excludes *every* continuation in which all negative shifts remain multiples of $l$, even with arbitrary positive-shift coefficients. At least one intermediate negative shift off that lattice must pair nontrivially with its opposite positive shift. Merely adding corrections at the first distance that can yield the scalar cannot work, whatever the packet centres and shapes. [Exact packet and telescoping checks](check_gcd_four_endpoints.py)

## Joint propagation of the normalized seed through terminal deficit 40 (3 December 2026)

On the eighteen-parameter seed of the correction-rank section, every point surviving the equations through deficit sixteen has a regular bounded-order extension through deficit forty on both conjugate symbols. At each deficit 17 through 40 form the columns of the correction-rank lemma for both operators, retain the lexicographically first independent columns in the existing order (partner first), and set the remaining coordinates to zero. Solve on independent output rows. Insert the first-operator repairs as full regular words stripped of their multiplication part, carrying all lower terms into the subsequent rows. Insert the partner terms in terminal normal order and separately test inverse-translation regularity using the accumulated regular-word tails.

The [exact verifier](check_quartic_seed_family.py) obtained rank six at each of these 24 layers and zero residual polynomials in every output row, including the rows outside the chosen minor. The partner-regularity remainders vanish modulo the preceding proper ideal. Computations use the field of rational numbers with sqrt(6) adjoined; conjugation covers the second symbol. The new result propagates this particular normalized seed family. It does not improve the independent terminal-deficit-112/ordinary-shift-five bound or give a compatible infinite sequence.

## All late correction ranks and a test using fifteen negative coefficients

For the normalized first operator \(P\) on the order-\((16,12)\) branch, at every terminal deficit \(d\ge84\) the correction map fills all available output rows of momentum degree at most 24. It misses exactly one row, of degree \(24+(d\bmod 4)\), when \(4\nmid d\); it misses none when \(4\mid d\). Here the output is the full commutator layer through momentum degree 27. This concerns the effect of new coefficients at that deficit on previously fixed data.

Indeed, if \(d\ge84\), every positive momentum index through 16 in its residue class satisfies the regular-word constraints above: \(i+2j=(4-d+5j)/4\le0\). In residue classes \(0,1,2,3\), the numbers of first-operator columns are \(4,4,4,4\), the partner counts are \(3,3,3,4\), and the Hamiltonian kernel counts in the proved rank formula are \(0,1,1,2\). This gives ranks \(7,6,6,6\), exactly the low-row dimensions. The two terminal leading symbols have degrees 12 and 9, so no linear correction reaches beyond \(\max(16+9-1,12+12-1)=24\). Exact matrices were also checked at deficits 84–87 and 1001–1004. The omitted high row can carry a nonlinear residual; full low-row rank alone supplies no infinite lift.

**A finite identity for the entire operator problem.** Work in \(K=\mathbb C((t))\), write \(L^{16}=P\) for the pseudodifferential root with leading term \(r\partial_t\), and fix \(H\in K\) with \(H'=1/(16r)\). For an exact branch candidate the preceding residue condition supplies this primitive. The existence of a Laurent differential partner of order 12 is equivalent to the following fifteen identities in \(K\). Choose constants \(c_{-15},\ldots,c_{12}\) with \(c_{12}\ne0\), and set
\[
 T=\sum_{j=-15}^{12}c_j L^j + H L^{-15}.
\]
Require every coefficient of \(\partial_t^{-1},\ldots,\partial_t^{-15}\) in \(T\) to vanish. The multiplication by \(H\) is on the left. The coefficients \(c_0\) and the additive constant in \(H\) can be fixed to zero by translating the partner and adjusting \(c_{-15}\), respectively. If the identities hold, the partner is \(Q=T_+\).

For necessity expand \(Q=\sum_{j\le12}a_j L^j\) with coefficients on the left, by successive leading-term subtraction. The coefficient at order \(15+j\) of \([P,a_jL^j]\) is \(16r^{15+j}(r a_j')\). Terms above index \(j\) are absent from the bracket once their coefficients are known to be constant. Descending to \(j=-14\) therefore forces constants, and at \(j=-15\) the scalar target forces \(16r a_{-15}'=1\). Hence \(Q-T\) has order at most \(-16\). Conversely the fifteen identities imply \(Q-T\) has order at most \(-16\), so \([P,Q-T]\) has order at most \(-1\). The nonnegative part of \([P,T]\) consists of the scalar one from \(H L^{-15}\). As \([P,Q]\) is differential this proves exact equality. The earlier pole test makes the reconstructed partner regular for a first operator with the prescribed ordinary lowest shift; fixing a particular terminal symbol still requires matching that symbol.

This trades all commutator rows for fifteen Laurent-series identities linear in constants for fixed \(P\). Only a finite range of differential orders in the root is needed: knowing \(L\) down to order \(-26\) suffices, since an error of order \(-27\) enters \(L^{12}\) at order at most \(-16\). Taylor precision in \(t\) is unrestricted. The criterion gives neither a surviving exact formal partner nor a contradiction on every first operator.

## The triple-root face excludes adjoint symmetry and differential intertwiners

Let \(K=\mathbb C((t))\). For either operator \(L\) on the slope-three branch write its order as \(m=4a\) and its upper symbol as \(c\,t^{-m}H(Y)^a\), where \(Y=t^4\xi,\ H(Y)=Y(Y-\rho)^3,\ c\rho\ne0\). For any \(g\in K\) take the formal adjoint fixing coefficients and sending \(\partial_t\) to \(-\partial_t+g\), denoted by \(\dagger_g\). Then \(L\) and \(L^{\dagger_g}\) are never conjugate in the quotient division ring of \(K[\partial_t]\). In particular there is no nonzero finite differential operator \(U\) satisfying \(UL=L^{\dagger_g}U\). This holds for every completion of the prescribed face, before enforcing the partner equation.

**Weight proof.** Use the maximum of \(4i-v_t(f_i)\) on \(\sum f_i\partial_t^i\). Derivative contractions cost at least three, so leading symbols multiply in a commutative domain. This symbol extends to Ore fractions by taking the quotient of leading symbols. Inner conjugation consequently preserves the symbol of every element. If \(g\) has pole order \(h>4\), the term from \(f_m g^m\) uniquely dominates the adjoint at weight \(m+m(h-4)>m\): all lower input indices have weight at most \(m+i(h-4)\), and replacing any factor \(g\) by a derivative or differentiating a coefficient lowers that bound. Otherwise the adjoint face is \(c\,t^{-m}H(\gamma-Y)^a\), where \(\gamma=[t^{-4}]g\). Reversal of products has no effect on this commutative symbol. Equality would require the reflection \(Y\mapsto\gamma-Y\) to fix both \(0\) and \(\rho\), since their multiplicities are distinct. This is impossible.

**First compulsory coefficient.** Write \(L=\sum f_i\partial_t^i\). The unique choice matching the coefficient at order \(m-1\) is
\[
 g=f_m'/f_m-2 f_{m-1}/(m f_m).
\]
Indeed the adjoint coefficient is \(m f_m'-m g f_m-f_{m-1}\). The difference \(L-L^{\dagger_g}\) is skew for this involution, so its highest nonzero order is odd. After cancellation it has order at most \(m-3\). Here \(\gamma=3\rho/2\), and centering the two root positions at \(3\rho/4\) gives offsets \(-3\rho/4,\rho/4\) with multiplicities \(a,3a\). Their first power sum vanishes and their third is \(-3a\rho^3/8\). Newton's identity makes the coefficient at degree \(m-3\) in the centered monic polynomial \(a\rho^3/8\). Reflection doubles it in the difference. Therefore the order is exactly \(m-3\) and its leading coefficient begins with \(ca\rho^3 t^{3m-12}/4\). Direct polynomial expansion checks both \(m=12\) and \(m=16\). The criterion excludes adjoint-based searches preserving this face; it leaves asymmetric formal pairs open.

## The eighteen-parameter seed has six generic choices over three free coefficients

Use the variable order of the [exact seed verifier](check_quartic_seed_family.py), with base field \(K=\mathbb Q(\sqrt6)\). The space of seeds satisfying the equations through deficit 16 is finite and surjective over affine three-space with coordinates \(r,t,w\) (here \(t\) labels a seed coefficient). For generic values it has exactly six distinct geometric points. At \(r=t=w=0\) its coordinate ring is a field of degree six over \(K\), giving six conjugate exact choices. This describes the full eighteen-parameter seed ansatz at the indicated precision.

**Elimination.** The leading monomials in the reduced lexicographic basis are the first ten variables individually and
\[
 n^2,\ no,\ nq,\ nr,\ ns,\ nt,\ o^2,\ os,\ ot,\ p,\ q^2,\ s^3.
\]
Standard monomials give a finite module over \(K[r,t,w]\), generated by \(1,s,s^2,q,qs,qs^2,o,oq,n\). No leading monomial divides a pure base monomial, so the base injects. Lying over gives a seed over every complex base point. Eliminating through \(p\) gives precisely two monic polynomials \(f(q,r)\), \(g(s,t,w)\) of respective degrees two and three in \(q,s\). In the equations with leaders \(nr,ot\), the coefficients of \(n,o\) respectively depend only on the base and are nonzero at its origin. Inverting these two coefficients expresses \(o\) and then \(n\) in the five remaining variables. The individual linear leaders solve for \(p\) and the first ten variables. By elimination and localization the resulting algebra is exactly the base algebra with \(q,s\) adjoined subject to \(f,g\).

At the parameter origin the two polynomials are irreducible over \(K\). Their root fields have degrees two and three, so their compositum has degree divisible by six and at most six. Thus their tensor product is a field, and both discriminants are nonzero. This proves the six-point assertion on the open set where the two divisors and discriminants are nonzero. Reproduce the leading-ideal, elimination and irreducibility checks from the verifier directory with \(\texttt{python -c "from check_quartic_seed_family import check_seed_projection; check_seed_projection()"}\).

**Continuation through 44.** Running the full symbolic verifier with \(\texttt{test(44,15,repair_seventeen=True,require_regular=True)}\) gives rank six and identically zero terminal residuals at every deficit from 17 through 44. The inverse-translation regularity tests also pass modulo the seed equations. Thus every point just described extends through 44 on the specified repair rule. This finite computation does not assert that the six branches survive at all later deficits.

## A characteristic-zero obstruction and three modular repairs for the origin seeds

At \(r=t=w=0\) the six conjugate seeds have **no exact continuation with every nonpivot correction set to zero** under the preceding column convention. The obstruction occurs by terminal deficit 105. Allowing nonzero choices changes the answer at finite precision: one reduction of the seed has a regular order-bounded continuation through 116 in characteristic 599.

**Certificate.** The [origin continuation verifier](check_quartic_origin_continuation.py) reduces \(\sqrt6\) to 60 modulo 599 and the two seed coordinates \(q,s\) to 177,168. It solves the triangular seed equations, checks every reduced Gröbner basis equation, and checks that the linear divisors are invertible. This gives a reduction of the characteristic-zero origin field: its presentation is by the two monic polynomials of coprime degrees described above, with the linear denominators inverted. At every subsequent layer the checker selects the pivots and independent rows over \(\mathbb Q(\sqrt6)\) in the same ordering as the characteristic-zero search. It verifies that the selected determinant remains a unit before reducing the inverse. Thus zero nonpivot choices define reducible coefficients all the way to the test row, even if some nonpivot residual already fails in characteristic zero.

The first nonzero residual in this reduction has value 362 at \(u^{-45}v^{25}\), deficit 105. A zero coefficient in the origin number field could not have this image. The six origin points form a single conjugacy orbit over the leading quadratic field, so the same prescribed rule fails by this bound on all six; field conjugation also transfers the statement to the other terminal symbol. This is an exact exclusion of the rule. Vanishing modulo one prime before 105 does not locate the first characteristic-zero failure.

**Changing earlier choices.** In the modular run, set nonpivot column 7 (zero-based, partner first) at deficits \(71,75,79\) to \(205,203,339\), respectively, with all other nonpivot columns zero. In sequence these changes cancel residuals \(362,152,358\) at deficits \(105,109,113\), all of momentum degree 25. Rerunning the full recursion verifies every commutator row and the word-tail conditions for inverse-translation regularity through 116. The 34-step delay here is observed at these three rows. A uniform delay theorem, a characteristic-zero lift of these repairs, and an infinite solution remain open.

## Lifting the delayed repairs over the origin number field

**Arithmetic.** At the parameter origin the two monic seed equations define a degree-six field over \(K=\mathbb Q(\sqrt6)\). The [exact verifier](check_quartic_origin_exact.py) adds \(z^2=6\) and the primitive element \(b=z+q+s\) over the rationals. Its lexicographic basis has leaders \(z,q,s,b^{12}\), so the three generators are explicitly represented as polynomials in \(b\) in an absolute degree-twelve field. The verifier reconstructs every early coefficient there and checks all 22 seed equations. Every equality then holds at each conjugate. Rational arithmetic and the FLINT number-field operations (python-flint 0.9.0) suffice; the characteristic-zero computation uses no modular equality test.

**Linearity.** For free choices first entering at deficit \(h\), their mutual products first contribute at deficit \(2h\) or later. Products of two different choices first contribute at the sum of their deficits. This follows from the commutator formula \(d=a+b+7(l-1)\), \(l\ge1\), and from linearity of each pivot solve and the regular-word tails. Thus all commutator and regularity rows through 126 are affine in any set of choices starting at 64 or later, with earlier choices fixed. A difference between the zero and unit trials gives the exact slope. At a row with residual \(e\) and nonzero slope \(v\), the unique repair in that direction is \(-e/v\).

**Independent modular boundary.** At the previously specified characteristic-599 seed, leave the prescribed coefficients through deficit 63 fixed and vary *all* nonpivot columns at deficits 64 through 126. There are 62 such coefficients. The [modular verifier](check_quartic_origin_continuation.py) evaluates the baseline and each unit input, records all residuals without stopping at the first one, and builds the affine system. Fourteen commutator rows occur; the coefficient and augmented ranks are six and seven. Hence even over the algebraic closure of this residue field these 62 choices cannot repair the full system through 126 with that earlier data. Run the verifier's function named "check_late_rank" to reproduce the ranks. This stronger exclusion is in characteristic 599; a change before 64 or a characteristic-zero choice failing to specialize here is outside its scope.

**Exact outcome.** Allow column 7 (zero-based, partner first) independently at deficits \(71,75,79,83,87,91\) and set all other nonpivot columns to zero. Successive zero and unit trials prove a nonzero slope at each momentum-degree-25 row, with deficits \(105,109,113,117,121,125\) respectively. Each new direction preserves every previously solved row, verified in the same trials. The six equations are triangular with nonzero diagonal and determine the six coefficients uniquely. Running the entire repaired recurrence checks every commutator row and inverse-translation regularity condition through deficit 125. At 126 its momentum-degree-26 row \(u^{-51}v^{26}\) is nonzero. Thus the six directions alone cannot extend any of the six origin seeds through 126. This is a characteristic-zero contradiction on the specified family only. The unrestricted formal problem still allows other corrections.

## A one-parameter characteristic-zero repair at deficit 126

For each of the six origin seeds, the order-\((16,12)\) equations and regularity conditions through terminal deficit 126 have a family parametrized by the affine line over the seed's own number field. Allow the free coordinate \(x\) in column 7 at deficit 63 and \(y\) in column 6 at deficit 58. Retain the six late columns of the preceding theorem, and set every other nonpivot coordinate to zero. On this slice the affine-line description is exact.

**Projection.** The six late columns are independent on the six momentum-degree-25 rows. Their linear responses are independent of \(x,y\) through 126, because \(58+71>126\). The full residual is at most quadratic in \(x,y\) because \(3\cdot58>126\). These bounds also hold after all pivot solves, word-tail propagation and inverse-translation regularity tests. Eliminate the six late coordinates successively on their pivot rows. Over the absolute degree-twelve origin field the [exact conic verifier](check_quartic_origin_quadratic.py) evaluates the remaining rows at \((0,0),(1,0),(2,0),(0,1),(0,2),(1,1)\). These six evaluations determine every polynomial of degree at most two. All residuals vanish identically except the coefficient of \(u^{-51}v^{26}\). Write that coefficient as
\[
 F(x,y)=a x^2+hxy+e y^2+b x+f y+c .
\]
Interpolation in the number field gives \(a\ne0,\ h^2=4ae,\ b^2-4ac\ne0\) and \(4aec-af^2-eb^2-h^2c+hbf\ne0\). The last quantity is four times the determinant of the symmetric matrix of the homogenized conic. Thus its single point at infinity is smooth. All regularity tests pass on the unprojected sample runs and the six column runs; linearity in the late coordinates and quadratic interpolation in the early ones prove regularity throughout the family.

**Parameter.** Put \(z=2ax+hy\). Multiplication of \(F=0\) by \(4a\) gives \(z^2+2bz+(4af-2bh)y+4ac=0\). The coefficient \(4af-2bh\) is nonzero by the determinant check. Each \(z\) therefore gives
\[
 y=-\frac{z^2+2bz+4ac}{4af-2bh},\qquad x=\frac{z-hy}{2a}.
\]
The inverse is the displayed linear expression for \(z\). The six late coefficients are recovered by the triangular projection. In particular the earlier restriction \(y=0\) gives exactly two geometric points, whereas freeing both inputs gives infinitely many points over the original field.

**Further modular check.** At the chosen reduction modulo 599 the interpolated equation is \(268(x-y)^2+416x+534y+151=0\). On \(y=0\) its roots are \(44,321\). After adjusting the six late columns and one additional column at deficit 95, both branches pass all commutator and regularity tests through 129 in this residue field. With all other nonpivot coordinates zero, their first further residuals are respectively 20 and 275 at \(u^{-52}v^{26}\), deficit 130. Run the function "check_early_branches" in the [modular verifier](check_quartic_origin_continuation.py). This is a finite modular extension; the characteristic-zero family above is certified through 126. Exact infinite formal existence remains open.

## Two characteristic-zero branches beyond the first quadratic repair

On the slice with the deficit-58 coordinate zero, write \(x,w\) for column 7 at deficits 63 and 67. Allow the eight late coordinates in column 7 at deficits \(71,75,\ldots,99\); all other nonpivot corrections are fixed to zero. The late coordinates have independent triangular responses at the eight momentum-degree-25 rows of deficits \(105,109,\ldots,133\). They enter linearly, with slopes independent of \(x,w\), since \(63+71>133\). After projecting out these rows, every remaining polynomial has the form
\[
 C+B x+A x^2+(v+h x)w .
\]
Indeed \(2\cdot67>133\) and \(3\cdot63>133\). Normal-order contractions add nonnegative deficit and solving the fixed minor at a layer is linear. The five unisolvent inputs \((0,0),(1,0),(2,0),(0,1),(1,1)\) determine all coefficients. The same degree bounds and sample checks apply to inverse-translation regularity.

Row 126 gives the earlier squarefree quadratic \(F(x)=a x^2+b x+c\). In row 130 write \(U=C+Bx+Ax^2\), \(V=v+hx\). To extend both roots, the [exact verifier](check_quartic_origin_133.py) tests the scalar \(av^2-bhv+ch^2\), then substitutes \(w=-U/V\) in every projected row, clears \(V\), and takes the remainder modulo \(F\). This tests both roots simultaneously over the seed field and avoids choosing an approximate root.

At the chosen residue place over 599 the two equations are \(268x^2+416x+151=0\) and \(319+388x+(96+403x)w=0\). The roots \(x=44,321\) give \(w=152,196\), respectively. With additional modular corrections at deficits 66 and 70 and refitted late coefficients, both pass all rows through 141. Their first residuals with those choices fixed are 389 and 216 at \(u^{-55}v^{26}\) in deficit 142. The modular checks in the verifier use the actual normal-ordered products and include the regular-word tail tests.

**Exact result.** The number-field run verifies that the resultant is nonzero and every remainder vanishes. In this projection the momentum-degree-27 residual at 131 even equals the residual at 126 as a polynomial. Thus each of the two geometric roots over each origin seed has a unique deficit-67 repair in its own root field, and the eight late coordinates are determined there. All commutator and regularity conditions hold through 133. This proves extension for the two points on the specified slice, without asserting it for every point of the earlier affine line.

**A later modular boundary.** Starting with \(x=44\), changing further free coordinates gives a regular modular jet through 146. Its first residual is 596 at \(u^{-57}v^{27}\), deficit 147. Fix its data through deficit 73 and allow all 75 nonpivot coordinates from 74 through 147. Every row is affine in these changes since \(2\cdot74>147\). The full residual matrix has 27 potentially nonzero rows, rank 12, and augmented rank 13 modulo 599. Thus a modular repair requires changing some data at or before deficit 73, even over an extension of the residue field. The function "check_modular_boundary" in the linked verifier reproduces the jet and ranks. This exclusion concerns this specialized prefix and makes no characteristic-zero assertion at 147.

## Weighted interpolation at deficit 147

Fix the reduction of the origin seed used above in characteristic 599. In the normalized correction system let one variable stand for the change in each nonpivot coefficient relative to the jet that reaches deficit 146. Give a variable first introduced at deficit $d$ weight $d$. The pivot minor at each layer is invertible. Thus a simultaneous solution must occur among the points parametrized by these free coordinates.

The row at deficit $s$ has weighted degree at most $s$. Indeed, a contraction of order $l\ge1$ combines layers $a,b$ with $a+b+7(l-1)=s$. Solving pivot rows uses a constant inverse matrix, and regular-word tails propagate linearly to higher deficits. Induction gives the bound for every residual.

For every exponent vector $\alpha$ of weight at most 147, evaluate the full residual vector at the corresponding integer tuple of changes. Subtract the baseline vector. These differences span the nonconstant coefficient vectors. In the multivariate binomial basis the evaluation matrix on this downward-closed index set is triangular with diagonal one. All factorials used are units modulo 599. Consequently a rank increase on adjoining the baseline proves inconsistency even over the algebraic closure. Using commutator rows alone already suffices for such a contradiction.

Allowing every correction from deficit 21 onward gives 113 variables and 13,427 nonconstant interpolation points. The response rank is 20 and the augmented rank is 21. This proves that the specified prefix has no extension through 147, including all nonlinear interactions in the normalized ansatz. The [verifier](check_quartic_147_response.py) uses [batched normal ordering](quartic_modular_batch.py).

**Complete reduced-seed certificate, 3 December 2026.** Now fix only the seed through 16. There are no new free coordinates at 17 or 18. All 114 available coordinates from 17 through 147 produce 19,941 nonconstant interpolation points. The ranks are still 20 and 21. Write $E_{s,j}$ for the residual at deficit $s$ and momentum degree $j$ after solving the pivot equations. The separating functional gives the polynomial identity
\[
598E_{113,25}+129E_{125,25}+442E_{130,26}+185E_{135,27}
+554E_{137,25}+243E_{142,26}+E_{147,27}=596\pmod{599}.
\]
Thus, whenever all earlier rows vanish, the last displayed row must equal 596. The verified jet through 146 makes this boundary sharp for this seed. The calculation covers arbitrary corrections in the normalized system over any extension of the residue field. A characteristic-zero lift integral at this place with that reduction would reduce to a solution and is therefore excluded. The existence of a complex formal lift remains open, including the possibility of corrections with denominators at this prime.

## The six origin seeds above the residue place 599

At the base origin with the chosen reduction of the leading symbol ($\sqrt6=60$), the two elimination equations specialize to
\[
(q-177)(q-483)=0,\qquad(s-168)(s^2-143s+229)=0
\quad\text{in }\mathbb F_{599}.
\]
The quadratic factor has nonsquare discriminant 365. Thus two seeds have coordinates in the prime field, and the remaining four form two Frobenius pairs over its quadratic extension. The triangular reconstruction uses the same unit divisors at the base origin for every choice.

For the second rational seed $(q,s)=(483,168)$ the seven-row functional displayed above is identically 9, using the same pivot conventions. The full weighted interpolation again gives response rank 20 and augmented rank 21. Hence both rational seeds are excluded through 147 for arbitrary normalized corrections, including over the algebraic closure. Only the first seed has a documented regular jet through 146 here. Reproduce the second certificate with `python check_quartic_147_response.py --q 483`.

**4 December 2026.** The identical seven-row combination excludes all six geometric seeds. For each rational value of $q$ the [quadratic-field verifier](check_quartic_147_conjugates.py) reconstructs the seed with $s=z$, where $z^2-143z+229=0$. It compares two complete residual vectors with the scalar recurrence and tests the functional at all 19,942 interpolation points including the origin. The constants are 596 for $q=177$ and 9 for $q=483$ in the quadratic field. Frobenius sends $z$ to $143-z$, fixes these constants and preserves every recurrence equation. The lower-set interpolation proof applies over the quadratic field because its binomial diagonal is still one. It covers variables in the algebraic closure.

Equivalently, on the reduced six-point origin algebra the residual combination equals $94q+131$, independently of $s$ and of all 114 free corrections. This is a unit with norm $(596\cdot9)^3=84$ in the prime field. Hence the full normalized origin fibre for this leading symbol is empty at precision 147. It is nonempty through 146 by the earlier witness. Any characteristic-zero continuation of an origin seed integral at a place inducing this choice of $\sqrt6$ would reduce to an impossible solution. This argument leaves open nonintegral lifts, other base points, and the other reduction of the leading symbol.

## Parametrizing the initial seed equations away from the origin

**4 December 2026.** Over $K=\mathbb Q(\sqrt6)$ the normalization of the eliminated deficit-16 seed variety is affine three-space. In particular the dense chart on which the other thirteen seed coordinates are recovered by triangular elimination admits rational coordinates. This concerns the initial seed equations alone.

For the monic quadratic equation $f(q,r)=0$, put $v=2q+[q]f$. Its discriminant is $a r+b$ with $a\ne0$ and $[q]f$ is affine in $r$. Thus $v$ recovers $r$ and then $q$ polynomially. In the monic cubic $g(s,t,w)$ replace the old $s$ by $S-([s^2w]g)w/3$. In the resulting polynomial replace the old $t$ by $T-([tw]g_1)w/(2[T^2]g_1)$, where the bracket extracts the indicated monomial coefficient (use the old $t$ for coefficient extraction). The resulting $h(S,T)$ is independent of $w$ and quadratic in $T$ with constant nonzero leading coefficient $A$. Completing the square gives
\[
(2AT+[T]h)^2=c(S-e_1)(S-e_2)^2
\]
for distinct $e_1,e_2\in K$ and $c\in K^\times$. The [exact verifier](check_quartic_seed_normalization.py) factors this discriminant over $K$ and checks both translations. Put $z=(2AT+[T]h)/(S-e_2)$. Then $S=e_1+z^2/c$ and $2AT+[T]h=z(S-e_2)$. These formulas give a finite birational parametrization by $(v,z,w)$: $z$ is integral by its monic quadratic, generates the same function field, and the polynomial ring in the three parameters is integrally closed. The inverse formulas for the thirteen eliminated coordinates need their previously specified unit divisors.

On the slice $t=w=0,\ s=168$ in the chosen residue field, $v=2q+538+255r$ and $v^2=192-210r$. Trials of the old seven-row obstruction suggested $v=446$, giving $(q,r)=(380,497)$. The continuation below is tested directly at this point independently of extrapolating those trials.

**A regular nonorigin jet through 154.** At $(q,r,s,t,w)=(380,497,168,0,0)$ modulo 599 the [exact search and scalar verifier](check_quartic_nonorigin.py) produce normalized corrections satisfying every commutator row and every inverse-translation regularity condition through deficit 154. The script prints the free coefficients and reconstructs both operators. To find the initial corrections it interpolates the residuals as quadratic polynomials in a specified list of coordinates starting at 58. Three changes have combined deficit at least 174. Linear elimination and direct substitution give a jet through 152. The final solve frees all 79 coordinates from 78 through 155, keeping the chosen prefix through 77. These changes enter affinely because $2\cdot78>155$. Through the first inconsistent row the matrix has 14 pivots, and eliminating them leaves residual 34 at $(155,u^{-59}v^{27})$. The scalar recurrence checks the repaired jet and its first failure independently.

Thus 154 is sharp for this fixed prefix. For the broader search allowing the specific early and late coordinates listed by the verifier at cutoff 165, the reduced equations have Gröbner basis $[1]$. This is a proved exclusion of that coordinate list. Freeing every normalized coordinate before 78 is a larger system. The modular jet alone gives neither a complex formal lift nor an exact polynomial pair.

## The full seed graph and jets beyond deficit 155

**4 December 2026.** The full eighteen-coordinate seed scheme through deficit 16 is itself affine three-space over $K=\mathbb Q(\sqrt6)$. Its global coordinates in the original variable order are $x,a,s$. To verify this, compute the reduced Gröbner basis of the same ideal in the reverse variable order. Its fifteen leading monomials are the fifteen other individual variables. Each occurs with coefficient one and its tail belongs to $K[x,a,s]$. Substitution gives inverse homomorphisms between the quotient and the polynomial ring. This includes points at which a minor in the earlier projection vanishes. Giving $x,a,s$ weights 5, 7, 15, each reconstructed coefficient has weighted degree at most its original deficit. The [exact graph verifier](check_quartic_seed_normalization.py) checks every leading monomial, tail and bound. On this graph the earlier normalization parameters $v,z$ are invertible affine functions of $a,x$ respectively, and $w$ is a nonzero constant multiple of $s$ plus a polynomial in $x$. Consequently the map from the full seed scheme to the eliminated variety realizes its normalization globally.

**Modular continuations.** Work at the same place $\sqrt6=60$ modulo 599, with $(q,r)=(380,497)$. Use the nodal parameter $z$ and put
\[
S=z^2/(-206)-185,\qquad T=(z(S-141)-570S-587)/702,\qquad
s=S-203w,\quad t=T-228w/702.
\]
On $w=0$, the [nodal verifier](check_quartic_nodal_search.py) finds a point at $z=537$, giving $(s,t,w)=(343,388,0)$. It reconstructs a jet through 158 and independently checks all commutator and regularity rows. Fixing its prefix through 79 gives an affine inconsistent system at 159 with residual 351.

Next take a root of $113z^2+5z+564$ and put
\[
w=-\frac{74z^4+34z^3-11z^2+102z+447}{67+234z}.
\]
The discriminant 271 is nonsquare modulo 599. In the quadratic extension both roots give regular jets through deficit 162. The [extension-field verifier](check_quartic_nodal_quadratic.py) uses $Z^2-143Z+229=0$, takes $z=(-5+35(2Z-143))/226$, and checks the result using the scalar normal-order recurrence. Frobenius transfers the check to the other root. The next residual for the specified jet is $332+308Z$ at $(163,u^{-61}v^{27})$.

Fix all nonpivot choices through 66 for this jet. The 98 free coordinates from 67 through 163 contribute 342 nonconstant interpolation columns. The polynomial response has degree at most two since $3\cdot67>163$. Its column rank is 24 and the augmented rank is 25 over the quadratic field. Hence every continuation with that prefix fails even over the algebraic closure. Allowing the deficit-66 variable puts the baseline inside the linear span. This leaves the nonlinear equations with that additional variable open.

The finite-field search can be replayed with the nodal verifier's `--scan` option. Fix $(q,r)=(380,497)$ and allow the listed column-7 and column-6 corrections starting at 63 and 58, respectively. Their full quadratic response on $w=0$ has first inconsistent row 155 with residual $C(z)=74z^4+34z^3-11z^2+102z+447$ at each of the 598 prime-field points where it is nonzero. The only prime-field root is 537 and its actual jet is checked above. On the selected curve $w=-C(z)/(67+234z)$, the verifier checks all 598 prime-field parameters with defined denominator. The first inconsistent row on that restricted list is 159 with nonzero residual $113z^2+5z+564$. These are exhaustive finite-field tests on the specified slices. The quadratic-extension witnesses are checked separately by direct reconstruction.

**Universal characteristic-zero continuation through 125.** Every point of the full deficit-16 seed scheme extends regularly to deficit 125 by the same polynomial rule over $K$. In particular the field of definition of an individual seed suffices. To verify the rule, adjoin six independent variables $B_i$ to $K[x,a,s]$, one in column 7 at each deficit $71+4i$ for $0\le i\le5$. Set all other nonpivot corrections to zero. The [universal polynomial verifier](check_quartic_universal_graph.py) substitutes the global graph in all 22 seed equations, propagates the normal-ordered coefficients over the resulting ring, and checks every regular-word tail.

Only thirteen commutator rows are nonzero through 125 before choosing the six corrections. The rows are affine in the $B_i$, since two such corrections cost at least 142. At the six rows of momentum degree 25 and deficits $105+4i$, the coefficient of $B_i$ is a nonzero scalar in $K$, and only earlier $B_j$ can occur in the other terms. Thus these six rows successively determine polynomials $B_i(x,a,s)$ on the entire affine seed space. The verifier reconstructs each affine row exactly from its coefficients in the polynomial ring and checks that these substitutions annihilate all seven additional rows as polynomial identities. Hence the repair works at every specialization, with no excluded divisor. Setting all six corrections to zero already gives vanishing through 104. No claim of infinite continuation follows from this finite calculation. Reproduction uses SymPy and python-flint 0.9.0.

## A universal affine plane of characteristic-zero repairs through 133

**4 December 2026.** Over $K=\mathbb Q(\sqrt6)$ take an arbitrary initial seed $(x,a,s)$. In column order (deficit, column), introduce the four correction coefficients at $(58,6),(63,7),(62,6),(67,7)$. Write them as $(y,y+u,k,k+v)$, respectively. Also allow the eight column-7 corrections at deficits $71,75,\ldots,99$ and set the other nonpivot corrections to zero.

The eight rows of momentum degree 25 and deficits $105,109,\ldots,133$ have nonzero scalar diagonal coefficients. Solving them successively determines the eight late corrections polynomially. Exactly three residual polynomials survive. The rows at 126 and 131 coincide, and the equations at 126 and 130 are
\[
 L y+F(x,a,s,u)=0,\qquad M k+H(x,a,s,u,v)=0,
\]
where $L=-64(\sqrt6+6)/75$ and $M=-22(\sqrt6+6)/5$. The first polynomial $F$ has degree at most two in $u$. The second $H$ has degree at most one in each of $u,v$. Both multipliers are units. Thus $u,v$ are free and the other ten corrections are uniquely determined polynomials in the three seed coordinates and these two parameters. This identifies the solution scheme on this correction slice with affine five-space over $K$. Projection to the initial seed space has affine-plane fibres over every field extending $K$, including at the exceptional points of the old seed projection. Taking $u=v=0$ gives a polynomial section over the whole seed space.

The [universal verifier](check_quartic_universal_133.py) propagates normal-ordered products and regularity over a polynomial ring with all seed and correction variables, eliminates the eight pivot rows, and checks the three remaining polynomials coefficient by coefficient after the displayed change of variables. This extends the earlier two choices over the origin on a narrower slice. The statement concerns finite jets.

## The first seed equation on the diagonal correction family

**4 December 2026.** Every characteristic-zero seed on the full affine three-space admits a polynomially determined regular jet through deficit 146. On the following correction family the remaining row at 147 is exactly $280-7a$. Thus the seeds that pass 147 form the entire plane $a=40$, with $x,s$ arbitrary.

In the normalized nonpivot coordinates use a variable $Y_d$ in column 6 at deficit $d$ and add the same value to column 7 at $d+5$, for $d=58,62,\ldots,78$. Independently add $B_j$ to column 7 at $j=71,75,\ldots,111$. Overlapping entries are added. All other nonpivot entries vanish. The coefficient ring throughout is the polynomial ring over $K=\mathbb Q(\sqrt6)$.

The [exact diagonal verifier](check_quartic_universal_diagonal.py) computes the full normal-ordered commutator and checks inverse-translation regularity before solving the residual equations. The eleven momentum-degree-25 rows at $j+34$ solve for the $B_j$; the six momentum-degree-26 rows at $d+68$ solve for the $Y_d$. In increasing row order, after substitution each chosen variable occurs only linearly with a coefficient in $K^\times$. Consequently reverse substitution gives a unique polynomial choice for every one of the seventeen corrections. Every other row through 146 vanishes. At 147 the coefficient of $u^{-57}v^{27}$ is $280-7a$, with no dependence on $x,s$ or any correction. The verifier reconstructs each input polynomial from its grouped coefficients in the exact polynomial ring before elimination. This identifies the exact solution scheme on the specified correction family. Other normalized corrections before 147 remain available in the unrestricted search.

There is also a direct reading in the original variable. For $u=t^{-1}$, $v=t^2\partial_t-t^{-2}$, the monomial $u^iv^j$ sends $t^n$ to $(-1)^jt^{n-i-2j}$ plus terms of strictly higher valuation. This follows by induction because the multiplication part of $v$ lowers valuation by two and its derivative part raises it by at least one. A residual monomial of terminal deficit $D=-4i-3j$ shifts valuation by at least $(D-5j)/4$. The commutator has order at most 27. Thus if its first residual is $c\,u^iv^{27}$ at deficit $D=135+4h$, other rows at that deficit and all higher deficits start above shift $h$. In every order-bounded regular completion of this jet,
\[
([P,Q]-1)(t^n)=-c\,t^{n+h}+O(t^{n+h+1})\qquad(n\ge0).
\]
In particular the displayed family gives coefficient $7a-280$ at shift three, independently of $n$. This explains how the finite obstruction can be observed directly on polynomial inputs.

## Two characteristic-zero polynomial approximants through deficit 162

**4 December 2026.** Restrict the preceding seed graph to $a=40$. Extend the same diagonal rule to $Y_{58},Y_{62},\ldots,Y_{94}$ and $B_{71},B_{75},\ldots,B_{127}$. The 25 successive scalar pivots determine all corrections. Through 163 only three further residuals survive, at deficits 155, 159 and 163. The [exact elimination and reconstruction](check_quartic_seed_plane.py) computes their cumulative Gröbner bases in $K[s,x]$, with $s$ first.

Through 154 both $x,s$ are free. At 155 the equation is $(x+1)s=P_4(x)$ with
\[
P_4(x)=
(\sqrt6/32+3/64)x^4+(3\sqrt6/4+15/16)x^3+
(85\sqrt6/16+197/32)x^2+(17\sqrt6+267/16)x+
2135\sqrt6/96+1035/64 .
\]
Since $P_4(-1)=59\sqrt6/6+19/4\ne0$, the solutions through 158 form the affine line with $x=-1$ removed. At 159 one must additionally impose
\[
2591668657x^2+(43999256\sqrt6-7306703606)x+
64039472\sqrt6-9942180863=0 .
\]
These two equations give exactly two geometric points through 162 for the chosen leading symbol. The norm of the monic quadratic from $K$ to $\mathbb Q$ is an irreducible quartic, checked over the rationals. Thus both solutions exist in an absolute degree-four field, and one is carried to the other by conjugation over $K$. At 163 the cumulative Gröbner basis is $[1]$. This is a contradiction over the algebraic closure for the specified diagonal correction family; other lower corrections remain open. Field conjugation also gives the corresponding conclusions for the other normalized leading symbol.

**Explicit coefficients in the original variable.** The [compressed coefficient file](quartic_162_polynomial_pair.json.gz) records the monic quartic, its power-basis generator $b$, and all terms of one conjugate pair in ordinary Weyl order $t^e\partial_t^j$. There are 911 nonzero terms in $P$ and 656 in $Q$. Their orders are 16 and 12 and their leading valuations are 48 and 36. Reconstruction from the seed in the quartic field verifies every regularity and commutator row through 162. Ordinary Weyl multiplication gives, for a stored nonzero coefficient $\gamma$ in the quartic field,
\[
 [P,Q](t^n)=t^n+\gamma t^{n+7}+O(t^{n+8})\qquad(n\ge0).
\]
The [standalone archive check](check_quartic_162_archive.py) independently evaluates the two compositions on $1,t,\ldots,t^{27}$. Each shift coefficient in their difference has degree at most 27 in $n$, proving the formula for all $n$. Run this check with python-flint 0.9.0. The archive is an explicit finite near-solution with a proved nonzero defect. Its coefficients do not define a polynomial canonical pair in $A_1$.

## An octic repair through 166 and a scalar obstruction at 167

Fix one of the archived quartic seeds and its diagonal corrections through a specified deficit. A fixed prefix refers to the normalized free coefficients of the recurrence above. At each later deficit the pivot equations determine the pivot coefficients uniquely. Giving every other coefficient its own independent indeterminate therefore tests **all** continuations of that prefix, including nonlinear ones.

At deficit 163, fixing through 62 is impossible even over the algebraic closure. After the linear eliminations the change in coordinate (63,7) satisfies a split quadratic with distinct roots. On either branch (67,7) is forced, leaving a nonzero constant. Fixing only through 61 changes the answer. Of the 103 coordinates at deficits 62 through 163, the same split quadratic fixes (63,7) in two ways. On each branch 24 more coordinates are solved by equations with invertible constant linear coefficient, and (62,6) satisfies one monic quadratic. Its discriminant reduces to 3 at the simple quartic root 17 modulo 19 on the first branch and to 90 at the simple root 82 modulo 97 on the second. Both residues are nonsquares. The simple roots embed the quartic field into the respective local fields, so both quadratics are irreducible over the archived field. This gives four geometric affine spaces of dimension 77 over the chosen seed, and an exact degree-eight field suffices on either branch. The [elimination verifier](check_quartic_prefix.py) reconstructs the residual rows and checks both factorizations.

The [finite witness](quartic_octic_166.json.gz) encodes the two field moduli, the seed, the normalized free coefficients, and the first residual. The [archive verifier](check_quartic_octic_archive.py) reconstructs the pair and multiplies the two compositions in ordinary Weyl order. The operators have respectively 928 and 669 nonzero terms, orders 16 and 12, and leading valuations 48 and 36. For every integer $n\ge0$ one obtains
\[
 [P,Q](t^n)=t^n+\gamma t^{n+8}+O(t^{n+9}),\qquad \gamma\ne0.
\]
The same identity holds under field conjugation with conjugated coefficients. With python-flint 0.9.0 run `python check_quartic_octic_archive.py` in this directory.

**Next target.** Decide whether the normalized triple-root branch admits compatible jets at every deficit. The first gate is to project the deficit-167 equation onto progressively earlier coefficients, ultimately letting the initial seed vary. An explicit compatible jet at 167 would pass this gate. A unit ideal with the initial seed unrestricted would exclude the normalized branch. The all-order determinant in the [(6,9) construction](GCD_THREE_REGULAR_PAIR.md) gives a model for the eventual induction. The [two-level Abel calculation](ABEL_LOCAL_PERIOD.md) suggests looking for a small collection of equations which detects the full obstruction. Those two methods concern different recurrences, so a transfer needs its own proof.

**A contradiction for every continuation of the prefix through 44.** Free every normalized coefficient from 45 through 167 simultaneously over the quartic seed field. Keep the residual rows of momentum 25 and 26 and the single row (167,(-62,27)). Elimination solves 27 variables by constant-coefficient linear equations. After substitution the only remaining polynomial is a nonzero constant in the last row. Hence even an algebraic closure cannot repair this prefix. With the earlier momentum-27 rows restored the full elimination leaves a 160-term quartic equation at 163 and the same type of scalar contradiction at 167. The reduced test is sufficient on its own. Since the archived octic pair shares this prefix through 44 and reaches 166, the maximum attainable deficit for this prefix is exactly **166**. Varying coefficients at or before 44, or varying the initial seed, remains open.

## The deficit-167 projection and a lift past the old obstruction

Write $b$ for the power-basis generator with the monic quartic in the archived seed. Write $H$ for the change of normalized coordinate $(42,6)$ from its archived value. Keeping the seed and earlier coefficients fixed, allow $H$, all column-7 changes at deficits $63,67,\ldots,131$, and all column-6 changes at $62,66,\ldots,98$. On this chart the deficit-167 row, modulo the momentum-25 and momentum-26 equations, is a nonzero multiple of $H-H_*$. The exact value is
\[
 H_* = \frac{2958029353532730522613077014283504487198648824 b^3
 -19548925824927733581026133583665440847168936292 b^2
 +20190372351741846428921672806065561499059205803 b
 +43206215350881249903798881491806259669285958535}
 {84092455495828004788268834086246082375}.
\]
The [projection calculation](check_quartic_167_projection.py) eliminates 25 linear pivots. Row reduction against multiples of the remaining low rows yields the affine equation. At its unique root row 126 gives a monic quadratic in the coordinate at 63. Row 130 solves the coordinate at 67 linearly in the coordinate at 62. Row 163 then gives a monic quadratic in the latter. Direct substitution into every original row gives zero through 167. Two monic quadratic extensions of the quartic field suffice; no irreducibility claim for these two quadratics is needed.

The [coefficient archive](quartic_168_tower.json.gz) includes these two relations and the complete normalized choices. Independent reconstruction also passes 168. With the archived choices, the next three nonzero rows are 169, 170 and 171 at momenta 25, 26 and 27. In ordinary Weyl order the resulting polynomials have 948 and 684 terms, orders 16 and 12, and leading valuations 48 and 36. Direct multiplication gives $[P,Q](t^n)=t^n+\gamma t^{n+9}+O(t^{n+10})$ for all $n\ge0$. The coefficient $\gamma$ is a unit in the two-stage quotient, so every complex specialization has this defect. Run `python check_quartic_octic_archive.py quartic_168_tower.json.gz` with python-flint 0.9.0. No optimality at 168 is asserted. Conversely, freeing all normalized corrections from 43 onward leaves a nonzero constant at 167 if the archived prefix through 42 stays fixed. Thus 42 is the latest layer one can first change to pass 167 on this archived seed.

As a separate diagnostic, the [first-order calculation](check_quartic_167_tangent.py) varies all three seed coordinates and all normalized coefficients starting at deficit 17 around the *previous* degree-eight witness. Modulo 1033 at $(b,h)=(488,315)$, the reduced differential after eliminating the previous rows is $167\,dX+759\,dS+746\,dc_{27,6}+932\,dc_{37,6}+312\,dc_{42,6}$. At the degree-one place $(1402,229)$ over 2011 the five coefficients are respectively $1403,968,326,975,1328$. Row elimination prioritizes later coordinates. These finite-field differentials identify candidate directions and do not decide the unrestricted characteristic-zero projection.

### A coefficient-matrix formula for earlier inputs

Let $e$ denote $(X,A,S)$ and the fourteen normalized nonpivot choices through 44. Let $Z_i$ stand independently for every later normalized nonpivot of deficit $d_i$ from 45 through 167. Solve the same-layer pivots over the chosen exact coefficient field. Write $L_{dj}(e,Z)$ for the resulting low residuals of momenta $j=25,26$ and $T(e,Z)$ for the last row $(167,(-62,27))$.

Form a coefficient matrix in the monomial basis of $Z$. Its rows are $Z^m L_{dj}$ for $|m|\le2$ and $\sum_i m_i d_i\le179-d$, including the unmultiplied rows. Let $J$ be a set of independent rows and $I$ their pivot monomials, ordered by total degree and then by index tuple. Denote their square coefficient matrix by $M_{J,I}$, the earlier rows' constant column by $M_{J,0}$, and the target coefficient row by $T_I$. On any input where reduction leaves only a constant, the scalar is
\[
 \Phi(e)=T_0-T_I M_{J,I}^{-1}M_{J,0}.
\]
All entries depend only on $e$. The [exact evaluator](check_quartic_167_scalar.py) also checks the identity in **every other monomial column**. When those columns cancel, $T-\Phi$ is explicitly a linear combination of the earlier equations and their multiples. If any survive, this matrix alone gives a residual polynomial in the later choices. A unit in the earlier row span already excludes the input. The bound 179 supplies a sufficient certificate when the calculation succeeds.

With the quartic seed and its prefix through 40 fixed, this computation works **identically** over the polynomial ring in the changes at 41, 42 and 43, keeping every later normalized choice free. All 145 pivot coefficients used are units and the final remainder is exactly $a(H-H_*)$ with $a\ne0$ in the quartic field. Thus only the coefficient at 42 appears. The explicit tower witness above attains the required value. As a separate characteristic-zero test, take $(X,A,S)=(2,7,11)$ and set each early free coefficient to $d^2+3j$. The same 145-pivot calculation excludes this entire prefix by the nonzero scalar
\[
 \frac{2169258157781667737851823822479269555944883}{13940971389770496045248835155392}\sqrt6-
 \frac{135616359012287102579569848070992161824586741}{306701370574950912995474373418624}.
\]
The formula and the monomial checks apply input by input. Universal cancellation of every nonconstant column across all seventeen early parameters has not been established here. The earlier momentum-27 equations still have to hold even when the projected scalar vanishes.

### The whole zero plane lifts through 167

Fix the archived seed and prefix through 40. In the early coordinates $U=c_{41,6}$, $H=c_{42,6}$ and $V=c_{43,6}$ (changes from the archived values), the image of the full solution set through 167 is exactly the plane $H=H_*$. Necessity follows from the matrix calculation with every later input free. Its unnormalized slope is
\[
 a=\frac{4986819005910345345662976}{62181793391692788127}
 -\frac{18285003021671266267430912}{1057090487658777398159}\sqrt6.
\]

For sufficiency work over the polynomial ring $F[U,V]$ of the quartic seed field. Use the correction family of the explicit witness and leave $U,V$ symbolic. After the 25 linear pivots, row 126 gives a monic quadratic in $z=c_{63,7}$. Over this quadratic algebra write row 130 as $Aw+Lk+C$ and the degree-two part of row 163 as $q_{20}k^2+q_{11}kw+q_{02}w^2$, with $k=c_{62,6},w=c_{67,7}$. Exact arithmetic gives $D=q_{20}A^2-q_{11}AL+q_{02}L^2\in F^*$. Put $a_0=(q_{20}A-q_{11}L)/D$ and $b_0=q_{02}L/D$. Then $Aa_0+Lb_0=1$. The substitution $k=-Cb_0+At$, $w=-Ca_0-Lt$ kills the linear row over the entire plane. All remaining rows vanish identically except 163, which becomes a quadratic in $t$ with leading coefficient $D$. Dividing by $D$ yields the second monic relation. This constructs a finite free algebra of rank four over $F[U,V]$, so every complex point of the plane has a lift, including the exceptional fibres of the first linear parametrization. Deficit 168 adds no missing high row. Reproduce necessity and sufficiency with `python check_quartic_167_scalar.py archive40`.

For the independent seed (2,7,11) with early inputs set to d^2+3j, repeating the coefficient calculation with the changes at 41, 42 and 43 symbolic gives exactly the same slope a. The constant is the distinct value above. Thus on this second three-parameter slice the necessary value for the change at 42 is minus that constant divided by a. Sufficiency of this second slice would require its earlier momentum-27 equations as well.

## A universal formula for the deficit-167 scalar

**Theorem.** Fix either normalized triple-root symbol, using $r=\sqrt6$ for the branch in the verifier and algebraic conjugation for the other. Write $x,A,s$ for the three coordinates of the initial seed graph and $c_d$ for the absolute normalized coefficient $(d,6)$. For **every** regular jet satisfying the commutator equations through deficit 166, the coefficient of $u^{-62}v^{27}$ at 167 is
\[
 e_{167}=a\,(c_{42}-F),\qquad
 a=\frac{4986819005910345345662976}{62181793391692788127}
   -\frac{18285003021671266267430912}{1057090487658777398159}r\ne0,
\]
where
\[
\begin{aligned}
F={}& B_0(x)+A B_1(x)+s\big(B_2(x)+A B_3(x)\big)
 +\frac{561-121r}{32}c_{21}^2\\
 &+\left[A\left(\frac{11x}{92}-\frac{6753}{2576}\right)
      -\frac{187x}{46}-\frac{26106}{161}\right]c_{25}
 +\frac{160x+128}{23}c_{27}+\frac{24}{23}c_{37}.
\end{aligned}
\]
The following coefficient lists are in **ascending** powers of $x$. Write $B_j(x)=D_j^{-1}\sum_i (u_i+r v_i)x^i$.

| Polynomial | $D_j$ | $(u_i,v_i)$ |
|---|---:|---|
| $B_0$ | 2415000 | $(-21300733260,-13170922860),(-49636861383,-29805785813),(-32468603844,-18765728084),(-8964969330,-5069603630),(-1005057720,-583588920),(-45646335,-21671685)$ |
| $B_1$ | 6440000 | $(-1667234505,-953670555),(-2737731736,-1514224296),(-1395936158,-700148338),(-406457820,-184995020),(-76854945,-31628395),(-3357060,-1584660)$ |
| $B_2$ | 100625 | $(2978448,86528),(20152920,3976120),(19866840,4223240)$ |
| $B_3$ | 100625 | $(259911,79221),(792975,186475),(615090,135240)$ |

Thus the zero locus of this equation in the seventeen early inputs is a polynomial graph. For a jet already valid through 166, lying on the graph is necessary and sufficient for the next layer. The same-layer correction fills every other output row at 167 and every row at 168, by the all-late-rank calculation above. For an arbitrary choice of early inputs, earlier compatibility equations remain in force. For example the independent seed $(2,7,11)$ with coefficients $d^2+3j$ through 40 has projected row 147 equal to 231, even when the changes at 41, 42 and 43 are free. The trace formula and the earlier low-row-only projection can have different values off the earlier compatibility locus.

**Proof by double residue.** Use left normal symbols and put $Z=t^4\xi$. Give $t^e\xi^j$ upper weight $4j-e$. Let $C$ be the coefficient of $t^{48}\partial^{16}$ and choose $L=(P/C)^{1/16}$ with leading derivative coefficient $t^3(1+O(t))$. The upper face of $P/C$ in these symbols is $t^{-16}Z^4(Z-1)^{12}$. Each contraction in a normal product lowers upper weight by three, so the upper face of $L^5$ is $t^{-5} Z^5(1-Z^{-1})^{15/4}$, expanded at $Z=\infty$.

Let $\tau$ extract $t^{-1}\partial^{-1}$. It kills commutators. Indeed for $a(t)\partial^m,b(t)\partial^n$ with $l=m+n+1\ge0$, taking the Laurent residue kills total derivatives, and $\binom ml=(-1)^l\binom nl$. Integration by parts proves cyclicity; for $l<0$ both residues are zero. Only finitely many derivative orders can contribute. Since $L$ commutes with $P$, one has $\tau([P,Q]L^5)=\tau([P,QL^5])=0$. This uses the classical [Adler trace](https://arxiv.org/pdf/hep-th/9207092); the weight and row calculation here is specific to this branch.

Write $B=[P,Q]-1$. A terminal monomial at deficit $d$ and momentum $j$ has upper weight $(5j-d)/4$ before lower contractions. Agreement through 166 and $j\le27$ imply that the only possible contribution at weight $-8$ is $e_{167} t^8(Z-1)^{27}$. Every term of higher deficit has smaller weight. The trace monomial has weight $-3$, so only the product of these two faces contributes to $\tau(BL^5)$. Its scalar multiplier is
\[
 [Z^{-1}](Z-1)^{27}Z^5(1-Z^{-1})^{15/4}
  =(-1)^{33}\binom{123/4}{33}\ne0.
\]
Consequently $e_{167}=-\tau(L^5)/\big((-1)^{33}\binom{123/4}{33}\big)$.

**Finite symbolic verification.** Computing $\tau(L^5)$ takes relative derivative orders $0$ through $6$ and upper-weight drops $0$ through $8$. Both indices add, with an extra $(l,3l)$ for a contraction of order $l$. In this rectangle the verifier solves $L^{16}=P/C$ successively by dividing by 16, and checks its sixteenth power against the full input rectangle. A first-operator terminal term at deficit $d$ and momentum $j\le16$ has upper weight $(4-d+5j)/4$; a term of upper weight at least eight therefore requires $d\le52$. The verifier introduces independent variables for **every** normalized nonpivot through 52 and all three initial seed parameters. The resulting polynomial identity is checked over $\mathbb Q(r)$, including the displayed factorization $a(c_{42}-F)$. It reproduces the nonzero archived octic error including its sign, and the vanishing row in the repaired tower. Run `python check_quartic_167_trace.py`. [Exact verifier and solved formula](check_quartic_167_trace.py) · [Expanded residual polynomial, with a denoting the number-field generator](quartic_167_trace_polynomial.txt).

The same weight argument is available for a first residual at $d=135+4h$. For $k=h-3>0$ the multiplier for $\tau(BL^k)$ is $(-1)^{28+k}\binom{27+3k/4}{28+k}$. It detects the row when $4\nmid k$. When $4\mid k$ that multiplier vanishes. This explains the scope of this trace method and gives further finite tests without deciding all-orders existence.

## A two-root trace detects the resonant rows

For the normalized (16,12) triple-root branch, the missing momentum-27 row at every $d=147+4k$ with $k\ge0$ has a trace detector, including the resonances $4\mid k$. The test is conditional on earlier rows. In fact it suffices that the upper weight of $B=[P,Q]-1$ be at most $-k-3$ and its face there consist of the one terminal monomial. This weaker hypothesis allows nonzero earlier rows of strictly smaller upper weight.

Put $U=t^{-1}$, $Z=t^4\xi$, $f=Z(Z-1)^3$ and $W=Uf^{1/4}$ expanded at $Z=\infty$. The upper faces of $P,Q$ are $CW^{16},DW^{12}$ respectively, with $C,D\ne0$. This section uses the normalized pseudodifferential roots $L=(P/C)^{1/16}$ and $M=(Q/D)^{1/12}$, each with upper face $W$. For $4\nmid k$ the preceding single-root detector applies. For $4\mid k$, set $j=k+25$ and start with $M^j$. For $\ell=j,j-1,\ldots,k+1$, subtract $a_\ell L^\ell$ to cancel upper weight $\ell$, taking $a_\ell=0$ for an absent face. Denote the remainder by $H$.

**Why the subtractions exist.** A normal contraction lowers upper weight by three and the leading bracket is Poisson, with $\{U,Z\}=U^{-2}$. Since $[P,Q]$ has upper face 1, expanding $[P,M^{12}]$ and $[P,M^j]$ gives $[P,M^j]$ upper face $j W^{j-12}/(12D)$. The leading term in each power commutator is the sum of identical commutative symbols, with nonzero integer multiplier. The subtractions do not change this bracket. At any remaining weight $\ell>k$ its putative Poisson bracket of weight $\ell+13$ must vanish because $j-12=k+13$. Writing that face as $U^\ell g(Z)$ yields $16 f^4 g'-\ell(f^4)'g=0$, whose Laurent-series solutions are the constant multiples of $f^{\ell/4}$. This determines each subtraction uniquely.

At weight $k$ write the face of $H$ as $W^k g(Z)$. The bracket now forces $g'=j f^{-3/4}/(192CD)$. With $w=(Z/(Z-1))^{1/4}$ expanded with constant term one, $f^{-3/4}dZ=-4(w^4-1)dw$. Hence
\[
 H_{\rm face}=W^k\left(b+\frac{j}{48CD}(w-w^5/5)\right).
\]
The double residue $\tau$ kills $[P,Q]H$ because it kills each $[P,Q]L^\ell=[P,QL^\ell]$ and $[P,Q]M^j=[PM^j,Q]$. If $c$ is the scalar in the missing row, the matching face of $B$ is $c\,t^{k+3}(Z-1)^{27}$. The trace monomial has upper weight $-3$, so only its product with the displayed face of $H$ contributes to $\tau(BH)$. The unknown constant $b$ contributes zero at resonance. Put $n=28+k$ and $x=(107+3k)/4$. This gives the explicit test
\[
 c=-\tau(H)/\mu_k,\qquad
 \mu_k=\frac{j(-1)^n}{48CD}\left[\binom{x}{n}-\tfrac15\binom{x-1}{n}\right].
\]
For $4\mid k$ and $k\ge0$, $x$ is positive and nonintegral and $x-n=-(5+k)/4<0$. The bracket equals $\binom{x}{n}(1-(x-n)/(5x))\ne0$. Thus the scalar is determined even at 147, 163, 179 and every later resonance. This provides an equation at each such stage; satisfying all stages simultaneously remains open.

**Finite scope.** The necessary root powers use relative derivative orders through $j+1$ and upper drops through $j+3$. A first-operator layer need only be known through $32+4j=d-15$; the corresponding bound for the partner is $27+4j=d-20$. These are bounds for reading the trace, and need not be the latest coefficients that actually survive in its expansion. The [independent modular verifier](check_quartic_resonant_trace.py) constructs both roots by filtered powering and checks every upper cancellation. At the archived first failure 163 it gives $(c,\tau(H),\mu)=(219,198,84)$ modulo 1033. At 179 on the order-176 archive it gives $(662,542,971)$ modulo 1031. In both cases the independently stored nonzero residual equals $-\tau(H)/\mu$.

### One characteristic-zero pair satisfies the 167, 171 and 175 equations together

For every jet through 170, the [expanded deficit-171 scalar](quartic_171_trace_polynomial.txt) is affine in $c_{46,6}$ with a constant nonzero slope, using the other corrections at 19, 21, 25, 29, 31 and 41. For every jet through 174, the [expanded deficit-175 scalar](quartic_175_trace_polynomial.txt) is affine in $c_{50,6}$ with a constant nonzero slope, using the other corrections at 19, 21, 23, 25, 29, 33, 35 and 45. Both use the seed coordinates. The [symbolic calculation](check_quartic_171_trace.py) introduces every normalized coefficient through 56 or 60, respectively.

The [lift](check_quartic_176_lift.py) fixes the archived quartic seed, sets the three trace-selected inputs at 42, 46 and 50, and solves the remaining normalized equations simultaneously. Row 126 supplies a monic quadratic; 130 is linear in the next coordinate, and 163 supplies the second monic quadratic. Substitution checks all residual equations in this finite free tower. The [explicit archive through 176](quartic_176_tower.json.gz) has its next nonzero rows at 177, 178 and 179, of momenta 25, 26 and 27. In particular this is a finite approximant in characteristic zero.

## Working backward from deficits 171, 175 and 183

4 December 2026. The double residue of the first operator gives **three more explicit polynomial graphs** on the full normalized three-parameter seed space. Write L=(P/C)^(1/16) with the leading sign of the preceding proof. For k=6,7,9 use the same double-residue formula with relative orders up to k+1 and weight drops up to k+3. The bound on the first-operator deficit is 4k+32. On a jet satisfying all lower rows the normalized trace is the actual momentum-27 residual at deficit 147+4k. Its vanishing is necessary for any full continuation even before the intervening equations have been solved.

| Deficit | Root power k | Latest free coefficient | Other deficits of free coefficients in its trace |
|---|---:|---|---|
|171|6|(46,6)|19,21,25,29,31,41|
|175|7|(50,6)|19,21,23,25,29,33,35,45|
|179|8|none|The unscaled trace vanishes identically and its row multiplier is zero.|
|183|9|(63,7)|19,21,23,25,27,29,31,33,37,41,42,43,46,53,58|

For each of the three nonzero polynomials the latest coefficient occurs linearly, alone, with nonzero constant slope in Q(√6). The rows at 171 and 175 can therefore be prescribed independently in the early data. The latest coefficient at 183 is in a different column. The [universal calculation](check_quartic_171_trace.py) reconstructs each polynomial across all inputs of the requisite weight, checks the computed root by taking its sixteenth power, and verifies the constant slope by exact coefficient comparison. Run it with arguments 6, 7, 8 and 9. Verification is computational in characteristic zero. Historical priority has not been assessed.

The archived prefix through 46 of the 168-jet already gives a unit at 171. It cannot pass 171 with that prefix. A [direct late repair](check_quartic_171_repair.py) nevertheless reaches 169 on the same prefix using only column 7 at 135. Imposing the trace values at 46 and 50 *before* solving the lower rows instead gives a simultaneous lift through 175. The [independent reconstruction](check_quartic_175_lift.py) eliminates 29 linear coordinates. A monic quadratic at 126, a linear equation at 130, and another monic quadratic at 163 suffice. Substitution back into every original row through 175 gives zero. The [176 coefficient archive](quartic_176_tower.json.gz) supplies the resulting finite example through the next layer.

### The trace at 183 selects two earlier repairs

Even after the 176 repair, the ninth trace is a **unit** in the archived two-stage quadratic algebra. This excludes the archived prefix through 63 at every complex specialization and for every possible change to later coefficients. Freeze the same data through 61 except for the coefficient at (58,6). Write t for its change and z for the absolute coefficient at (63,7). For the calculation through 126 set the other free coefficients after 61 to zero except the six momentum-25 repairs at 71,75,...,91. For the trace calculation all free inputs after 63 are immaterial.

Eliminating those six repairs leaves one conic in t,z at 126. In this slice the ninth trace solves for z as an affine polynomial in t. Substituting into the conic gives a quadratic in t with nonzero discriminant, verified in the quartic seed field. Thus there are exactly two complex choices for these two early coefficients for each fixed embedding of the seed field. Both pass the full equations through 126 and the future ninth-trace test. The [exact intersection verifier](check_quartic_183_intersection.py) checks the monomials, reconstructs the univariate polynomial from its three coefficients, and tests its discriminant. This intersection alone does not decide the intervening compatibility equations.

Direct Weyl multiplication of this archive gives 986 and 711 nonzero ordinary terms, orders 16 and 12, leading valuations 48 and 36, and first commutator error at shift eleven. Run `python check_quartic_octic_archive.py quartic_176_tower.json.gz`.

### A single surviving row through 183

The [full residual calculation](check_quartic_183_lift.py) incorporates both roots of the preceding quadratic without choosing a complex embedding. Set (54,6) to its archived value. In addition to (58,6), allow column 6 at 62,66,...,114 and column 7 at 63,67,...,147. Fix all other choices as in the verifier. After imposing the ninth trace, eliminate the available linear rows. Row 130 eliminates the coordinate at 67 over the first quadratic algebra. Row 163 gives a second monic quadratic in the coordinate at 62. All divisions in both quadratic algebras use units. Back-substitution into every original mixed row through 183 leaves exactly one nonzero coefficient, at (179,(-65,27)). This coefficient is a unit, verified by multiplication by its inverse. Thus all specializations in this family give jets through 178; the four freely counted lifts over each seed embedding, with multiplicities, fail at 179. The later original rows through 183 vanish even when this preceding row fails. These are exact characteristic-zero calculations on the specified slice.

### Six distinct repairs through 184

Free one further coefficient, s=c₅₄,₆ (change from its archived value), leaving all other choices as in the previous slice. The ninth trace still gives the same affine expression for z=c₆₃,₇ in t, the change at (58,6), since its universal polynomial omits (54,6). Work over the quartic seed field. Keep k=c₆₂,₆ and w=c₆₇,₇. Eliminate every other available coordinate by a linear pivot with nonzero constant coefficient. This substitution is reversible. The [projection and certificate generator](check_quartic_183_free54.py) builds all original rows before these eliminations.

The remaining ideal J in F[s,t,k,w] has 15 displayed rows. Exactly four suffice to generate it, at deficits **126, 130, 163 and 179**. CoCoA computes a Gröbner basis of ten polynomials, with six standard monomials. The ideal obtained by adding the determinant of the four-by-four Jacobian of those four equations is the unit ideal. Thus the quotient has length six, every geometric point is simple, and there are exactly six distinct solutions of this restricted system over the algebraic closure for each fixed seed embedding. Working separately over Q with the quartic modulus imposed as a fifth equation gives length 24. Deficit 184 has seven target rows and seven pivots in the same-layer map, checked exactly, so each solution extends through 184. Counts refer to the four coordinates in this normalization and correction family, without a quotient by operator equivalences. This proves existence using exact equations without selecting or rounding any algebraic root.

To reproduce, run the Python generator with python-flint 0.9.0 and execute its emitted CoCoA file with CoCoA 5.4. The simultaneous ideal equality is important here. Repeating the four-equation argument on a larger family requires checking the other residual rows there as well. The two-root trace identifies which scalar is resonant. It was the freedom at 54 that made its zero locus intersect the other three equations in this calculation.

## A sextic number field over the quartic seed repairs deficit 179

The [archive through 178](quartic_178_tower.json.gz) repairs the two lower-momentum rows at 177 and 178; the momentum-27 row at 179 stays nonzero. A modular tangent calculation around the preceding witness pointed to the normalized column $(58,6)$. Its characteristic-zero repair exists. Keep the inputs at 42, 46 and 50 selected by the nonresonant traces. Allow the column-6 coefficients at deficits $58,62,\ldots,110$ and the column-7 coefficients at $63,67,\ldots,143$, relative to the archived quartic diagonal. After writing the column-7 changes at 63 and 67 as $y+z,k+w$ with $y,k$ the corresponding column-6 changes at 58 and 62, eliminate all scalar linear pivots. The remaining rows at 163, 175 and 179 are two quadratics and a cubic in $(w,z)$. Their reduced lexicographic basis has the form $w-h(z),g(z)$ with $g$ monic of degree six. Every original row was evaluated in the quotient, after undoing the two coordinate changes. [Exact elimination](check_quartic_179_lift.py)

The quartic seed polynomial has a simple root 456 modulo 1051. At that place the sextic becomes
\[
 z^6+942z^5+634z^4+796z^3+310z^2+931z+225
\]
and is irreducible. A monic factorization over the quartic field would specialize to a monic factorization at this place, by integrality of monic factors over the local valuation ring. Thus the sextic is irreducible and separable over the quartic field. On this specified correction family there are six conjugate solutions over a fixed embedded quartic seed. The coefficient field used by the archive has absolute degree 24.

The [explicit polynomial pair through 180](quartic_180_sextic.json.gz) is stored by its number-field data and normalized coefficients. Reconstructing the full operators and multiplying in ordinary Weyl order gives 1003 and 724 nonzero terms, orders 16 and 12, and leading valuations 48 and 36. Their commutator sends $t^n$ to $t^n+\gamma t^{n+12}+O(t^{n+13})$ for every $n\ge0$, with $\gamma\ne0$. The earliest remaining terminal rows for these archived choices are 181, 182 and 183. The [deficit-183 trace](quartic_183_trace_polynomial.txt) uses seed data and normalized coefficients only through 63. On all six points it reduces to a nonzero quadratic polynomial in the sextic generator, a unit modulo $g$. Therefore **no continuation fixing any of these six prefixes through 63 can pass 183**, even if every subsequent normalized coefficient can change. This is a contradiction on the specified prefixes; the larger initial-parameter space is open. [Archive and field verifier](check_quartic_180_archive.py)

The [ready-to-run CoCoA certificate](quartic_184_certificate.cocoa5) checks the four generators, length and Jacobian directly. The first-operator traces of powers ten and eleven give a further test at deficits 187 and 191. Specializing either universal polynomial separately to the six-point quotient makes it a unit: both ideals J+(trace) equal the whole ring. Hence all six branches already fail the necessary condition at 187 if their early data used by that trace are retained, regardless of subsequent free corrections. The independent 191 test also excludes every point. These exclusions do not require solving 185 or 186.

There are independent ways to repair both future trace values before reimposing the remaining rows. In the universal trace at 187, the entire dependence on (57,6) and (67,7) is a nonzero constant times c₆₇,₇+(440/399)c₅₇,₆. At 191, the analogous expression is c₇₁,₇+(704/615)c₆₁,₆. The 187 trace omits (61,6) and the 191 trace omits (57,6). Neither early coefficient enters the single-root traces at 167, 171, 175 or 183. Hence, holding every other input fixed, there is exactly one simultaneous change at 57 and 61 that kills both future trace values. Whether the full earlier equations and the resonant constraints have a common solution after those changes is the next question. The certificate generator compares both pairs of slopes in Q(√6).

**Sharp cutoff for the six fixed prefixes.** Adding the two late directions used to solve 181 and 182 gives the [degree-24 archive through 182](quartic_182_sextic.json.gz). Both archives have identical seed coordinates, sextic modulus and every normalized coefficient through 63. The changes between their free coefficients occur only at 114, 119, 131, 139, 143 and 147. The equations through 182 have the same reduced bivariate basis, and direct substitution annihilates every original row. Thus each of these six prefixes reaches 182. The universal 183 trace involves no later input that could change its nonzero value. Together these facts make **182 the exact maximum for each of the six prefixes** over the algebraic closure. Rebuild with `python check_quartic_179_lift.py --through 182` and verify with `python check_quartic_180_archive.py quartic_182_sextic.json.gz`.
Independent ordinary Weyl multiplication of the archive through 182 gives 1003 and 724 nonzero normal terms, orders 16 and 12, leading valuations 48 and 36, and first nonzero shift 12 in the commutator minus the identity.

### Simultaneous future trace repairs preserve all equations through 130

Work on the fixed quartic-seed slice of the six-point calculation. Free the inputs $(d,6)$ for $d=54,57,58,61,62$, the inputs $(63,7),(67,7)$, and $(d,7)$ for $d=71,75,79,83,87,91,95$. Use the same baseline values below 62 as in the projection through 184. Write changes relative to that baseline. Fix any values of 58 and 63 on the row-126 conic and arbitrary values of 62 and 67. There is a unique choice of the other ten displayed inputs satisfying **every original row through 130 and both future trace polynomials at 187 and 191**. In particular the two distinct choices of 58 and 63 previously obtained by imposing the 183 trace on the conic both qualify. A future trace here is a necessary polynomial condition for a lift to that row. The intervening equations above 130 still have to be imposed.

The projected rows at 105, 109, 113, 117, 121, 125 and 129 successively solve the seven inputs from 71 to 95 with nonzero constant multipliers. The resulting row 126 uses only 58 and 63. In row 130 the coefficient of 54 is a nonzero constant and 61 is absent. The 187 trace omits 54 and 61 and every pivot from 71 onward. Its nonzero constant slope in 57 first determines that input. Next use row 130 to determine 54. Only the first pivot, at 71, can feed back into the 191 trace. Row 105 gives slope exactly $-1$ for the dependence of 71 on 61. Consequently the effective slope of the 191 equation in 61 is $704/615-1=89/615$ times its nonzero slope in 71. This determines 61, after which the seven pivot formulas give all remaining corrections. All eliminations divide only by field constants. The omitted rows through 130 reduce identically to zero. [Exact characteristic-zero projection and slope checks](check_quartic_early_trace_repairs.py)

### Six conjugate jets satisfy every commutator equation through 192

Use the same fixed quartic seed and baseline below 62 as in the preceding calculation. Open the seven coordinates at $(54,6),(57,6),(58,6),(61,6),(62,6),(63,7),(67,7)$, the momentum-seven coordinates at deficits 71 through 155 in steps of four, and the momentum-six coordinates at 66 through 122 in steps of four. The original normalized equations through 192 give 37 constant-coefficient linear eliminations in these 44 inputs. The residual polynomials occur at 126, 130, 131, 135, 143, 147, 151, 155, 159, 163, 167, 171, 175, 179, 183, 187 and 191. Their ideal is generated by the seven at 126, 130, 163, 179, 183, 187 and 191. These are calculations using the actual commutator rows. In particular every earlier compatibility condition is included.

Lexicographic elimination in the seven surviving coordinates has leading monomials given by the first six variables and the sixth power of the last variable, the change at $(67,7)$. Its monic sextic has gcd one with its derivative. At the simple quartic residue root 488 modulo 1033 its coefficients are integral and it reduces to the irreducible polynomial
$$
 z^6+652z^5+271z^4+852z^3+504z^2+33z+724 .
$$
Thus the quotient is a degree-six field over the quartic seed field. Indeed any monic factorization at the fraction-field level would be integral over the local discrete valuation ring and would give a monic factorization of the same degrees after reduction. There are exactly six geometric solutions per seed embedding on this slice. The solutions through 192 are finite jets. [Projection from the full equations](check_quartic_joint_projection.py)

**Exact endpoint on the enlarged slice.** Add $(159,7)$ and $(126,6)$ and run the same projection through 196. There are now 39 linear eliminations. Their first 17 surviving polynomials agree coefficient for coefficient with the system through 192. Their only additional polynomial is at 195. Every eliminated equation can be solved back by a constant pivot; in particular the first 17 polynomials give six distinct solutions through 194 after the late choices. Adjoining the row at 195 gives the unit ideal. Thus 194 is sharp for this correction family, even over the algebraic closure. More general normalized inputs, including other late directions, remain open. [Exact CoCoA certificate, gzip compressed](quartic_194_certificate.cocoa5.gz)
The [normalized coefficient archive through 192](quartic_192_sextic.json.gz) gives the finite pair by explicit field elements. The [archive verifier](check_quartic_joint_archive.py) also supports a direct independent ordinary-product check modulo 1031 at $a=712,z=851$. The specialized residuals through 195 are 395, 107 and 714 at 193, 194 and 195, respectively. The specialized ordinary operators have 1053 and 761 terms, with orders 16 and 12 and leading valuations 48 and 36. Direct multiplication gives first nonzero shift 15. Solving the late linear equations through 194 at this place removes the first two residuals and leaves 714 at 195. Imposing the linearizations of all 65 preceding rows (rank 53) leaves the latest nonzero component of the 195 differential at $(65,6)$, with coefficient 890. These numerical values are in the indicated finite field.

### Coefficient 65 repairs the resonance at 195

Open the single additional input $(65,6)$ on the slice through 196. Computing every original row again gives 39 constant linear pivots in 47 coordinates, leaving 18 equations in eight variables. Their quotient has length six. In lexicographic order with $(58,6)$ last and $(67,7)$ next to last, the leading monomials are the six other variables, the square of the change at 58 and the cube of the change at 67. The resulting quadratic and cubic are separable on the quotient. Eliminating 58 between them gives **the identical monic irreducible sextic in the change at 67** found through 192. Finally all seven defining equations of the earlier coordinate scheme reduce to zero in this quotient, and the new change at 65 is nonzero. Both coordinate rings are the same degree-six field over the fixed quartic seed since the common element at 67 generates each. Thus each of the six earlier points has exactly one repair in the enlarged family preserving its seven original coordinates. Later pivot values may change. This proves that all commutator equations through 196 hold simultaneously. [Exact certificate](quartic_196_free65_certificate.cocoa5.gz) · [Projection with the free65 option](check_quartic_joint_projection.py)

**The scalar that selects 65.** Let $K$ be the quartic seed field, $E$ the degree-six field of the seven retained coordinates over $K$, and $u$ the change at $(65,6)$ from the baseline. After the 39 constant-pivot eliminations, the ideal before row 195 is exactly the old seven-coordinate ideal extended to $K[x_{54},x_{57},x_{58},x_{61},x_{62},x_{63},x_{65},x_{67}]$. Thus $u$ ranges freely over the entire earlier locus. In $E[u]$ the reduced row 195 is exactly $A(u-h)$, with $A$ a nonzero constant already in $K$ and $h$ nonzero in $E$. The [explicit slope and repair](quartic_195_repair_polynomial.txt) give $h$ as a polynomial in $x_{58},x_{67}$ reduced modulo the displayed quadratic and cubic. The same slope works at all six points of a fixed seed embedding.

For the archive through 192, exact substitution in the degree-24 field verifies all 17 projected commutator rows and all 37 pivot identities. Use the projection script with limit 192 and the archive option, then give its CoCoA file to the archive verifier with the projected option. Ordinary Weyl multiplication was separately checked at the finite-field place above. The longer independent direct characteristic-zero multiplication was stopped after verification by exact substitution.

### The first-operator traces at 199 and 203

On the normalized triple-root seed graph write $c_{d,j}$ for the absolute nonpivot input, and take the same sign for the residual as in the deficit-167 trace. The thirteenth and fourteenth powers of the normalized sixteenth root give the next two nonresonant momentum-27 tests. Each expression below gives the entire dependence of its trace on inputs at or beyond the indicated deficit, up to a nonzero constant multiplier:
$$
\begin{array}{c|c|l}
d & \text{starting input deficit} & \text{linear expression}\\
199 & 69 & c_{79,7}-\frac{107}{51}c_{74,6}+\frac{2647}{799}c_{69,6}\\
203 & 73 & c_{83,7}-\frac{19}{9}c_{78,6}+\frac{151}{45}c_{73,6}.
\end{array}
$$
The 203 trace also omits $c_{69,6}$. The calculation includes all independent inputs through 84 and 88 respectively. The bounds follow from the first-operator upper-weight cutoff $4k+32$ for root power $k$. Necessity uses agreement through the preceding row. [Trace verifier](check_quartic_199_203_traces.py) · [199 polynomial](quartic_199_trace_polynomial.txt.gz) · [203 polynomial](quartic_203_trace_polynomial.txt.gz).

For the six solutions previously constructed through 196, each trace reduces to a nonzero field element. To evaluate their early inputs, recompute all rows through 156 with every coordinate in the 196 family up to that point. Repeated constant pivots express all needed nonpivots in the eight early coordinates. Substitute in the quadratic-cubic presentation of the previously verified degree-six field over the quartic seed. Both normal forms are nonzero. Since each embedding is injective, every one of those six prefixes through 79 fails the 199 trace, even with arbitrary later inputs. The analogous independent exclusion through 83 holds at 203. [Specialization verifier](check_quartic_196_next_traces.py)

### Two independent scalar equations repair the family through 204

Retain the eight coordinates from the 196 calculation and open $(69,6)$ and $(73,6)$. Use the same quartic baseline below 62. The late variables are $(d,7)$ for $71\le d\le167$ in steps of four, and $(d,6)$ for $66\le d\le134$ in steps of four. In the complete normalized recurrence through 204, 43 constant linear pivots eliminate all remaining inputs outside the ten retained coordinates. The surviving rows are the 18 previously identified through 195, followed by 199 and 203. Deficits 197, 198, 201 and 202 are included in the elimination. The ideal of the first 18 rows equals the old 196 ideal extended by the two free variables. Thus its quotient is $E[u,v]$, where $E$ is the same sextic field over the quartic seed, $u$ is the change at 69 and $v$ the change at 73.

Write $b_{199},b_{203}$ for the nonzero coefficients of $c_{79,7},c_{83,7}$ in the respective universal trace polynomials. Exact substitution of the earlier pivots gives
$$
 e_{199}=b_{199}\frac{15}{799}(u-h_{69}),\qquad
 e_{203}=b_{203}\frac{1}{45}(v-h_{73}),
$$
where $h_{69},h_{73}$ are nonzero elements of $E$. The second identity for the original commutator row is taken modulo the first equation. Each trace was calculated separately from the first operator; comparison with the full projected equations gives identical residues. The ideal through 204 is exactly the graph of these two repairs over $E$. All six points over a fixed quartic seed embedding have one solution each, preserving the eight retained coordinates. Other later coefficients are reconstructed from the pivots. Among the choices satisfying the 43 pivot formulas, holding $u=0$ makes 198 the maximum, even if $v$ varies. Fixing $u=h_{69}$ and holding $v=0$ makes 202 the maximum. Allowing both changes gives simultaneous agreement through 204. The all-orders question is open. [Exact CoCoA certificate](quartic_204_certificate.cocoa5.gz) · [Both explicit repair values](quartic_199_203_repairs.txt.gz) · [Full row projection](check_quartic_joint_projection.py)
 
### A uniform 34-layer delay and a nonzero correction at every momentum-25 row

Fix the quartic branch's normalized coefficients through deficit 34, as given by the baseline in the 196 and 204 calculations. All subsequent inputs may vary. For $z\ge0$ integral change only the normalized nonpivot $(87+4z,7)$ by $v$ and recalculate the same-layer pivots. Every preceding residual is unchanged up to and including deficit $120+4z$. At $121+4z$ the momentum-25 row changes by
$$
 v\,C\,\frac{(z+5)(z+6)(3z+92)}{2760}.
$$
Here $C$ is the nonzero element $(6690623296555973a^3-47463793772867494a^2+54956422894933541a+111327965215899480)/22090226380215$ of the same quartic field. The quartic generator has degree four, so the displayed cubic represents a nonzero element. This is an exact finite change for every $v$ over any characteristic-zero extension of the seed field.

**Proof.** For $D=84+r+4z$, $0\le r\le3$, the ordered momentum lists are fixed within each residue class. Each same-layer Poisson column is affine in $z$. Take the first seven columns and all seven rows when $r=0$. Otherwise take the first six columns and all rows below momentum 25. Every omitted row is identically zero in the same-layer matrix since the leading symbols have maximum momenta 12 and 9, and the corrections have maximum momenta 16 and 12. The selected determinant divided by its value at $z=0$ is
$$
 \prod_{i=s_r}^{s_r+5}\frac{3z+i}{i},\qquad (s_0,s_1,s_2,s_3)=(59,59,60,61).
$$
The determinant has degree at most the minor size. Exact interpolation at that many plus one nodes proves the identity. Hence the minor never vanishes at an eligible integer. The same bounds apply to shifted layers, and each adjugate entry has degree at most six. [Minor verifier](check_quartic_uniform_minor.py)

Represent a changed monomial in a high layer by shifting its $u$ exponent by $-z$ from the value at $z=0$. The regular word there is a single monomial: for first-operator momentum $j\le16$ the quantity $i+2j=(4-D+5j)/4$ is nonpositive, and the partner bound is even smaller. Finite differences of the recurrence through $D+34$ are exactly linear because two changed coefficients would first contribute at $2D>D+34$. Only unchanged layers through 34 can multiply a changed coefficient. At relative layer $h$, a prior change at relative layer $r<h$ interacts at contraction order $l$ with the fixed layer $h-r-7(l-1)$. Use the original normal-product factor with the shifted exponent, which is a falling-factorial polynomial in $z$. The fixed minor and its adjugate solve the low rows over the rational function field of $z$. Direct polynomial arithmetic leaves zero in every omitted row through 33 and the displayed cubic at 34. This last computation is an identity in the indeterminate $z$. Independent substitution in the original full recurrence gives exactly the same responses at $z=0,3$. [Symbolic response and direct checks](check_quartic_uniform_delay.py)

Consequently every momentum-25 obstruction at deficit $121+4z$ can be removed by exactly one change at the stated input, preserving all earlier rows. The inputs for successive such rows strictly increase. Applying this to the family through 204 gives agreement through 205 by adjusting $(171,7)$. The theorem alone does not settle the intervening momentum-26 and momentum-27 equations.

### A uniform 68-layer correction at every late momentum-26 row

Fix only the quartic branch's normalized inputs through 51. All six 204 choices have these inputs. For $D=86+4z$ and every integer $z\ge0$, change $(D,6)$ by $v$. Use the preceding momentum-25 rule to cancel each momentum-25 change up to $D+67$. The auxiliary inputs used are $(D+5+4i,7)$ for $0\le i\le7$. After these changes **every residual before $D+68$ is unchanged**, including momentum 27. At $D+68$ the momentum-26 residual changes by
$$
 v C_{26}\frac{(z+8)(z+9)(z+10)(z+11)(z+39)}{308880},
$$
where
$$
 C_{26}=-\frac{124794669314022279}{14726817586810}a^3
 +\frac{442651468012177281}{7363408793405}a^2
 -\frac{1025056757475064743}{14726817586810}a
 -\frac{207650856859221204}{1472681758681}.
$$
This constant is nonzero by the quartic degree. The correction works for arbitrary characteristic-zero values of $v$ and of the later normalized inputs.

**Proof of the delayed response.** First take the quartic baseline used for the 34-layer calculation. Write $A_h(z)$ for the change in the unsolved high row at relative layer $h$ caused by a unit input at $(86+4z,6)$, with zero at a layer without a high row. Define $B_h(z)$ in the same way for $(91+4z,7)$. Compute $A$ through 68 and $B$ through 63 by the polynomial-matrix recurrence above. For $i=0,\ldots,7$, put $h=39+4i$ and subtract the current response at $h$ times the translated sequence $B_{h'-(5+4i)}(z+i)/B_{34}(z+i)$ from the response at $h'$. Negative indices contribute zero. These denominators never vanish by the 34-layer formula. Exact arithmetic over the rational function field leaves a single nonzero row, at 68. Dividing by the value at $z=0$ gives the factored quintic above. The high input and every auxiliary input start strictly beyond 68. Two of these changes cannot multiply before the output cutoff, so the computation gives exact finite changes.

**Why the verification covers every choice after 51.** Only background layers through 68 enter. Giving each nonpivot its deficit as weight, a change in a background input at $s\ge52$ first enters at layer $s$. Two such changes cannot multiply within the first 68 background layers. Thus $A,B$ are each affine in all these inputs, and their nonconstant parts start at relative layer 52 or later. In the cancellation recurrence $B_{34}$ is independent of those inputs. An auxiliary amplitude first depending on them at row $h\ge52$ is applied at offset $h-34$. Multiplying that dependence by another nonconstant part of $B$ can first appear at relative layer $52-34+52=70$. Hence the whole compensated response through 68 remains affine, and unit changes in every background nonpivot from 52 through 68 test all possible dependence. For each unit change the verifier recomputes the mixed response. It multiplies the changed background by the original high response through $68-s$, and the original background by the change in the high response. A product of both changes would require two background perturbations. Every test gives the identical rational function. Inputs beyond 68 have no effect. Independent substitution into the original recurrence checks deficits 154 and 206, with all background nonpivots from 52 through 68 changed together in the second test. Run the [compensated-response verifier](check_quartic_compensated_delay.py) with the option `--vary-trunk`.

**Consequence for the all-orders problem.** On this fixed early branch every momentum-25 row at deficit $121+4z$ and every momentum-26 row at $154+4z$ can now be corrected while preserving all preceding equations. Successive corrections define coefficientwise limits: the earliest input they change tends to infinity with the target deficit. Starting with any of the six parameter choices satisfying all rows through 204, use $(171,7)$ for 205 and the compensated change beginning at $(138,6)$ for 206. This yields agreement through 206 after recalculating the affected coefficients. From there the remaining possible obstructions are the momentum-27 scalars at $207,211,215,\ldots$, one every four layers. A proof that these scalars can all be removed compatibly is still needed for an exact formal pair.

**Finite test for eventual control of momentum 27.** Fix a horizon $H$ and the background through $H+68$, in addition to the preceding branch hypotheses. Vary a column-six input at $D\equiv1\pmod4$. Beginning at row $D$, cancel each momentum-25 or momentum-26 response in increasing row order with the two proven rules. For $D$ sufficiently large, the resulting momentum-27 responses through $D+H$ are rational functions of $(D-1)/4$. Indeed each compensating input occurs at or beyond $D-68$, so its response uses only background through $H+68$. Each shifted Poisson minor, contraction and correction multiplier is rational in the common index. A finite change agrees with its linear response whenever $2(D-68)>D+H$. If any one of these functions is proved nonzero, the first nonidentically zero one has finitely many exceptional indices. Outside this finite set it supplies a correction at every sufficiently late momentum-27 row while preserving earlier rows. A nonzero evaluation at a good finite-field place of the chosen characteristic-zero background would suffice for nonidentity. The next section supplies the nonzero evaluation. The first offset, its exceptional indices and compatibility across the intervening finite interval require separate arguments.

### Eventual control of the remaining momentum-27 equations

For the background given by the six-point family through 204, the finite nonidentity test above succeeds with $H=130$. At the place modulo 1031 with quartic generator $a=712$ and sextic generator $x_{67}=851$, the following are **all** nonzero momentum-27 responses in the tested window, after removing the two lower rows.

| Input deficit $D$, column 6 | Window | Nonzero offset | Value in the residue field |
|---|---|---|---|
| 281 | through 411 | 130 | 300 |
| 285 | through 415 | 130 | 605 |

To reconstruct the place, specialize the verified early roots and the three repair formulas at 65, 69 and 73. Solve the 43 late pivot equations over the residue field and substitute into every original row through 204. The specialization check independently takes the full characteristic-zero equations, verifies the 43 pivot slopes are units at this place, and evaluates the exact pivot formulas and remaining 20 equations there. [Place reconstruction](check_quartic_204_place.py) · [Characteristic-zero pivot specialization](check_quartic_204_specialization.py).

For each experiment tag the input at $D$ and all the required lower-row correction inputs by different monomials over the residue field. The earliest tagged layer is at least $D-68$, so $2(D-68)>D+130$ makes the output exactly affine in every tag throughout the window. Read the columns directly from the commutator recurrence. First combine each column-six, residue-two correction with its earlier momentum-25 repairs. The verifier checks its first nonzero row is exactly 68 layers after its input. Next cancel the momentum-25 and momentum-26 entries of the column at $D$ in increasing row order, checking every used pivot is nonzero and preserves prior rows. [Full-window verifier](check_quartic_late_27.py).

**Characteristic-zero conclusion.** For a fixed early profile through 198, let $f_h(z)$ denote the resulting momentum-27 response at offset $h$ from an input $D=1+4z$, for $2\le h\le130$ and $h\equiv2\pmod4$. The rationality proof above applies over the degree-24 field. The nonzero reduction proves $f_{130}$ is not identically zero. Let $h_*$ be the first index for which $f_{h_*}$ is not identically zero in characteristic zero. Then $h_*\le130$. At all sufficiently large integers $z$, the response through $D+h_*$ vanishes at earlier momentum-27 rows, and its value at $D+h_*$ is nonzero. Hence any desired scalar at that row can be obtained by a finite correction preserving every earlier equation. The lower rows have already been removed in this calculation. All sufficiently late momentum-27 row indices are covered as $D$ advances in steps of four. Conjugating the field transports the statement to all six profiles.

Thus for each of these fixed profiles there exists a finite threshold such that agreement through the threshold suffices for an all-orders regular formal lift: after that, all three row classes can be corrected successively. The threshold can be taken large enough that subsequent corrections leave the first 198 inputs fixed. Every fixed coefficient eventually stabilizes since the earliest altered deficit tends to infinity. The experiment does not determine the first nonidentically zero offset, the exceptional integer indices, or whether the required finite initial segment can be solved for the chosen profile. In particular this is an eventual rank theorem, not an existence proof of an exact formal or polynomial pair. The same nonidentity criterion persists wherever its denominators and the witnessed characteristic-zero evaluation stay nonzero when earlier inputs are allowed to vary on the fixed-through-51 branch.
 
**A finite failure for the original six profiles.** Correct row 205 and then use the compensated 26 direction for row 206. Direct reconstruction at the same place gives a single residual through 207, at $(207,(-72,27))$, equal to 61 modulo 1031. The fifteenth first-operator trace reads that scalar on every jet already satisfying the equations through 206. The a priori input bound is $4\cdot15+32=92$. In the [expanded exact trace](quartic_207_trace_polynomial.txt.gz), the largest input deficit is 87 and the only inputs at or above 77 are $(77,6),(82,6),(87,7)$. The changes for 205 and 206 start at 138, so they preserve this trace. Since the trace has nonzero reduction in the same sextic field, it is nonzero at every conjugate point. Thus each of these six original prefixes through 87 has exact maximum 206 even if **every** subsequent normalized nonpivot is reopened. This explains why the eventual rank theorem for a frozen profile can coexist with failure at a finite earlier row. [Exact specialization and ordinary normalized rows](check_quartic_207_place.py)

### A unique change at 77 repairs row 207 on all six branches

Reopen the column-six coefficient at 77 in the family through 204. Write $E$ for the same sextic extension of the quartic seed field and $w$ for the change at 77. The full normalized equations through 208 have 45 constant linear pivots and 21 remaining rows. The ideal of the first 20 equals the previous ideal extended to the additional variable. Its quotient is $E[w]$. There, with $b_{207}$ the nonzero coefficient of $c_{87,7}$ in the universal trace,
$$
 e_{207}=b_{207}rac{77}{3021}(w-h_{77}).
$$
The complete ordinary row and the independently computed trace have identical normal forms. The ideal of all 21 rows equals the graph ideal of $h_{77}$ over the previous six points and has quotient dimension six over the quartic seed field. Thus each of the six points has exactly one repair within the stated family, and every normalized row through 208 holds. [Complete CoCoA certificate](quartic_208_certificate.cocoa5.gz) · [Value of the repair in the sextic field](quartic_207_repair.txt.gz) · [Certificate builder](check_quartic_208_certificate.py).

The uniform corrections at $(175,7)$ and then at $(142,6)$ with its column-seven compensators remove rows 209 and 210, respectively. They preserve all earlier equations after recalculating the coefficients. The next scalar is the resonant row 211.

At the place above 1031 the exact value $h_{77}$ is integral and reduces to 832. Solving the complete recurrence independently at this prime leaves the single equation $192w+61=0$ through 208. To compare the late inputs, first solve the 18 constant pivots through 153 in the reduced input set (column seven through 119 and column six in the progression through 82). Their slopes are units. Beyond this set one can use the uniform compensated directions starting at 86 in column six and the direct directions starting at 123 in column seven. Their first affected rows start at 154 and 157. Their leading multipliers through 208 are units at 1031 and all compensators use unit column-seven pivots. They give triangular coordinates on these remaining inputs: each column-six direction changes its own input and only column-seven auxiliaries, and each direct direction changes a single column-seven input. Removing these directions from the characteristic-zero solution leaves the 18-pivot solution through 153. Restoring them in order of the first affected row reconstructs all remaining inputs by divisions by units. Hence the ordinary modular solution is the specialization of the exact family. [Early and late unit checks](check_quartic_208_early_units.py) · [Ordinary recurrence](check_quartic_204_place.py).

On this repaired background the compensated input at 281 again gives residue 300 at offset 130 and zero at all earlier offsets in the window. Thus the eventual momentum-27 correction theorem also applies to these six new profiles. The full finite bridge to an all-orders solution remains open.

**First test at the resonance.** Fix the reduction of the exact 77 repair and reopen column six at 81. After eliminating the lower rows through 212 the sole remaining equation modulo 1031 is $757c_{81,6}+138=0$ at row 211. The unique value 294 passes direct substitution into every original modular row through 212. A characteristic-zero certificate at 211 remains open. Reproduce with `reconstruct(212, True, True)` in the ordinary recurrence verifier.
### A degree bound for the unknown exceptional indices

On either of the preceding profiles with a witnessed nonzero response, at most **1856** integer input indices $D=1+4z\ge269$ can be zeros of the first nonidentically zero compensated momentum-27 response. This bounds the number of exceptions. Their locations can be larger than 1856. The following square polynomial matrix also gives a finite interpolation procedure for the exact rational functions.

Use every layer from $D-68$ through $D+130$, inclusive. The earliest layer is at least 201, where the regular words are individual monomials. Two changes cannot multiply within this window since $2(D-68)>D+130$. The usual same-layer low equations have 1243 pivot columns in total (150 layers of size six and 49 of size seven). Open each column-seven input in the window whose 34-layer target also lies there, and each residue-two column-six input whose 68-layer target lies there. This gives 41 and 33 extra columns. Add their target rows. Use the residue-one column-six input at $D$ as a distinguished right-hand side of amplitude one. This defines a $1317\times1317$ polynomial system in $z$. The finite background through 198 supplies its coefficients.

The determinant is nonzero at every eligible integer. First eliminate the same-layer pivots in increasing order, with diagonal determinants of degree six. For the remaining matrix add the column-seven compensators to each residue-two column-six direction. Every required compensator occurs in the window. The transformation has determinant one. In target-row order, the remaining matrix is triangular with the established cubic or quintic slope on each diagonal. Thus the denominator determinant has degree $199\cdot6+41\cdot3+33\cdot5=1482$, and is known up to a nonzero constant. This procedure also includes the extra column-seven target rows before $D$. In compensated coordinates their net response is zero, since every compensated column-six input has its first response at or after $D$. The output agrees with the earlier successive correction procedure.

For an entry from input layer $s$ to row $d$, a contraction of order $l$ requires $7(l-1)\le d-s$. Its shifted falling factorial has degree at most $l$ in $z$. Entries with $s>d$ vanish. Border the matrix by the distinguished input column and the momentum-27 output at $D+h$. The determinant divided by the preceding denominator gives the response up to a fixed sign. In each nonzero determinant term the sum of row minus input layers is independent of the permutation. Low pivots contribute zero to this sum; the remaining contribution is $41\cdot34+33\cdot68+h=3638+h$. Summing the entry degree bounds gives
$$
\deg N_h\le 1318+\lfloor(3638+h)/7\rfloor\le1856.
$$
Consequently 1857 distinct exact evaluations in characteristic zero suffice to reconstruct each numerator with the denominator normalized, including identically zero numerators. The earlier nonidentity certificate guarantees a nonzero numerator by offset 130. The root bound then gives the claimed count. No interpolation over all 1857 nodes or determination of the exceptional set is asserted here. [Exact layer and degree counts](check_quartic_index_bound.py).

**Sharp cutoff for the unmodified 210 profiles.** Construct the characteristic-zero 210 correction of the old 208 family and retain its normalized coefficients through 196. The resonant detector with $k=16$ and $j=41$ uses only first-operator inputs through 196 and partner inputs through 191. At the verified place modulo 1031 the ordinary pair gives $\tau(H)=293$ and $\mu_{16}=95$, so the scalar is $-293/95=138$ in the residue field. The original normalized commutator independently has this one nonzero row through 211. The two intervening slopes at 209 and 210 are units at the place by the explicit cubic and quintic formulas, so the modular 210 point indeed specializes the exact one. Therefore none of the six original 210 prefixes through 196 can pass 211, even with arbitrary later coefficients. [Independent two-root trace test](check_quartic_211_trace.py).

### A candidate formula for the 130-layer slope and a modular lift through 424

Starting with the 77 repair at the place above 1031, open a column-six coefficient at each $D=81,85,\ldots,293$. At row $D+130$, after all lower rows have been eliminated, the remaining equation is affine in this input and its slope is nonzero in the residue field. Earlier primary repairs remain fixed. Recalculate the other free coefficients in each batch. The last tuple passes a separate replay of **every original normalized equation through 424**. This is a single compatible finite-field jet. [Archived normalized coefficients](quartic_424_mod1031.json) · [Replay and elimination](check_quartic_modular_bridge.py) · [Slopes, constants and repair values](quartic_424_slopes_mod1031.json).

The slopes suggest a specific function in characteristic zero. Define
$$
G(D)=\frac{(D-9)(D-5)\displaystyle\prod_{i=0}^{5}\prod_{j=0}^{2}(D+3+16i+4j)}
{(D+111)(D+127)\displaystyle\prod_{i=0}^{8}(3D-19+48i)
\prod_{i=0}^{7}(3D+13+48i)} .
$$
Normalize by the exact slope at row 207, putting $C=e'_{207}/G(77)$. Rational interpolation in the residue field using inputs 77 through 261 gave the numerator of degree 20 and denominator of degree 19. All eight withheld slopes at 265 through 293 agree. Lifting the factors as displayed, the same $C G(D)$ reproduces the exact slopes at $D=69,73,77$ in the quartic number field. It also reproduces all 54 modular slopes starting at 81. In particular the slopes at inputs 281 and 285 match the separate direct perturbations of the original 204 profile. [Exact formula and comparison](check_quartic_index_formula.py).

No factor of $G(D)$ vanishes or has a pole for $D\ge69$. If the offsets below 130 vanish identically on a fixed profile and its 130 response equals $CG(D)$, then every target $D+130\ge399$ admits the correction. Agreement through 398 on such a profile suffices for a characteristic-zero formal lift because all these changes preserve the inputs through 198. The 424 modular replay meets that finite target in the residue field. Both the uniform formula on the required profile and a characteristic-zero bridge through 398 need proof. The determinant bound above gives one exact identity test: multiply the proposed equality by the two known denominators. Its polynomial degree is at most $1856+19=1875$, so 1876 distinct eligible characteristic-zero evaluations on that same profile suffice to prove it, along with all lower-offset identities if tested at those nodes.

### A proved all-index factor in the nonresonant response

Let $k\ge15$, $4\nmid k$, and let $b_k$ be the coefficient of the normalized column-seven input at $s=27+4k$ in the single-root detector for row $147+4k$. Write $C_P$ for the upper-face constant in $P=C_P W^{16}+\cdots$. Then, with $a=3+3k/4$,
$$
 b_k=-\frac{k}{16C_P}
 \frac{\binom a k-\binom{a+1}{k+1}}{\binom{a+24}{k+28}}.
$$
This identity is independent of the later choices on the fixed early quartic branch. It also agrees with the archived values at $k=13,14,15$.

Indeed, a unit change at $s$ has first-operator momentum-15 coefficient one. The next four layers of its linear response vanish, because the background has no layers at deficits 1 through 4. At $s+5$ the momentum-16 coefficient is exactly one. Write $z=k-15$. The symbolic five-layer calculation gives numerator $z^2+42z+3965/9$ and denominator $(z+61/3)(z+65/3)$ for that coefficient. Higher layers have strictly smaller upper weight, even at momentum 16. Hence the upper face of the variation is $U^{13-k}[(Z-1)^{15}+(Z-1)^{16}]$. In the double trace, cyclicity gives $\delta\tau(L^k)=k\tau(\delta P\, L^{k-16})/(16C_P)$. The two face weights sum to $-3$, so lower terms and positive contractions make no contribution. Taking the coefficient of $Z^{-1}$ in the product with $f^{(k-16)/4}$ and dividing by the trace detector gives the stated formula. Higher powers of the input change have lower weight; the dependence is affine. [Symbolic five-layer identity and archived comparisons](check_quartic_last_trace_input.py).

This removes most of the interpolation from the proposed slope at $D=17+4k$. Exact cancellation of the products gives the much smaller remaining conjectural multiplier
$$
 \frac{CG(17+4k)}{b_k}=
 \frac{(k-8)(k-4)}{3(k+4)(3k+8)} .
$$
Here $C C_P=-2^{48}/3^9$ in the quartic field. The equality of the two displayed expressions is algebraic. Identifying their common value with the **actual compensated response divided by** $b_k$ for every nonresonant index remains open. Resonant rows require the two-root detector or the original equations.

## An all-orders regular formal pair of orders 16 and 12

**Theorem.** The normalized slope-three, triple-root branch admits $P,Q\in E[[t]][\partial_t]$ of orders 16 and 12 with $[P,Q]=1$, where $E$ is the degree-24 number field of the six-point family. The leading coefficients have valuations 48 and 36. The construction is recursive. Every sufficiently late obstruction is removed using a nonzero explicit slope. The polynomial exclusion for this branch still applies.

**Starting the recursion.** In the full system through 212, reopen the normalized column-six input at 81. Forty-seven constant pivots leave the old 21 equations and one further equation at 211. The ideal of the first 21 is exactly the 208 ideal extended by this input. Over its six-point quotient the last equation cuts out the graph of a unique new element of $E$. Its slope is the predicted $C G(81)$, also checked directly against the full ordinary row. The repair reduces to 294 at the place above 1031. Correct 213 and 214 by the established momentum-25 and momentum-26 rules. This gives a starting solution through 214 for every embedding of the six-point family. [Complete characteristic-zero certificate](quartic_212_certificate.cocoa5.gz) · [Exact repair and slope](quartic_211_repair.txt.gz).

**The direction at $D=85+4z$.** Here $z$ is any nonnegative integer and $k=(D-17)/4$. Start with changes of amplitudes $w,3w,3w$ at $(D,6),(D+5,6),(D+10,7)$. Through relative deficit 73 this is an exact linear variation because $2D>D+73$. Cancel every momentum-25 change in that window using the 34-layer rule. The following finite identities hold in the indeterminate $z$.

* All raw changes through relative deficit 50 vanish.
* No column-seven correction before $D+14$ is needed. After these corrections every momentum-26 and momentum-25 change through $D+73$ vanishes.

The verifier works over the quartic field. It translates the same-layer minors and normal product factors in the input index, with the determinant and adjugate reconstructed exactly as in the 34-layer proof. It computes the raw three-input response to depth 73 and the auxiliary column-seven response from $D+14$ to depth 59. Every independent normalized input at deficits 52 through 73 is then varied: each raw response is affine in these deviations because two would cost at least 104. During the elimination the verifier multiplies the resulting parameter polynomials, including mixed terms. The momentum-25 pivot is independent of these deviations. Thus both identities hold for every background on the fixed-through-51 branch. Reproduce with an empty cache directory using the verifier's option `--vary`. [Uniform lower-row identities](check_quartic_three_input_delay.py) · [Translated recurrence](check_quartic_uniform_delay.py).

Now remove subsequent lower-row changes through $D+130$ in target order, using the direct 25 and compensated 26 rules. For 26 the earliest additional primary input is $D+9$ (target $D+77$), with column-seven auxiliaries at $D+14$ or later. All these rules preserve earlier residuals up to their targets. They work for finite amplitudes and divide only by the previously proved nonzero slopes. The resulting curve in input space is polynomial in $w$ and preserves every lower row in the window. It preserves every residual through 135 on a background already valid there: for $D\ge85$ the possibly relevant offsets are at most 50. Later lower-row corrections preserve those rows.

**The upper face of the first variation.** Write $U=t^{-1}$, $Z=t^4\xi$, $f=Z(Z-1)^3$, $W=Uf^{1/4}$ and $C_P$ for the upper-face constant of $P$. For a raw unit change in each of the three displayed inputs, its first-operator upper weight is $13-k$. On removing $U^{13-k}$ the three faces, with $y=Z-1$, are
$$
 y^{13}+y^{16},\qquad y^{14}-y^{16},\qquad y^{15}+y^{16}.
$$
The translated same-layer calculation through offsets 15, 10 and 5, respectively, checks that no term has higher upper weight and that the displayed coefficients are exactly $1$ or $-1$. Only the fixed first 15 background layers enter. Later layers have smaller upper weight by the momentum bound 16. The same identities apply to each additional column-six input at $D+9,D+13,\ldots$ and column-seven input at $D+14,D+18,\ldots$ with its corresponding index shift, giving strictly lower upper weight. Thus the compensated variation of $P$ has the single face
$$
 U^{13-k}\, Z^3(Z-1)^{13}.
$$
It is the binomial expansion with coefficients $1,3,3,1$. [Face and factor verifier](check_quartic_last_trace_input.py).

**The missing rows, including resonances.** First work infinitesimally at any fixed normalized background satisfying all equations through 135 and agreeing with the quartic branch through 51. Continue its inputs arbitrarily, always solving the same-layer low pivots; the subsequent residuals may be nonzero. Put $B=[P,Q]-1$. Its upper weight is strictly negative: each remaining terminal monomial has deficit $d>135$, momentum $j\le27$, and upper weight at most $(5j-d)/4$. For each offset $h=2,6,\ldots,130$ the scalar change at the momentum-27 row is a rational function of $z$. Indeed the linearized raw response and the lower corrections all start at or after $D$, use only background layers through 130 and use polynomial translated normal products and nonvanishing same-layer or lower pivots. These pivot denominators are nonzero for every integer $z\ge0$.

Proceed in order of $h$. Suppose all earlier momentum-27 responses vanish identically. For infinitely many $z$ the integer $r=(D+h-147)/4$ is positive and $4\nmid r$. Earlier rows of $\dot B$ vanish, so the trace detector reads the current scalar from $\tau(\dot B L^r)$, with $L=(P/C_P)^{1/16}$. This use of the detector concerns the *change* of the residual. The background itself only needs agreement through 135. Differentiating the exact cyclic identity $\tau([P,Q]L^r)=0$ gives
$$
 \tau(\dot B L^r)=-\tau(\dot L^r)-\tau(B\dot L^r),
$$
where $\dot L^r$ denotes the variation of the whole power. Its upper weight is at most $13-k+r-16=r-k-3$. This follows by differentiating $L^{16}=P/C_P$: on the top face the sixteen summands are identical, so solving for $\dot L$ lowers the bound by 15; differentiating a power then adds $r-1$. Since $r\le k$ and $B$ has strictly negative upper weight, the second trace always vanishes. For $h<130$ we have $r<k$, so the first trace also vanishes. The nonresonant detector multiplier is nonzero. This proves vanishing for infinitely many $z$ at this fixed offset, hence identically by rationality. The induction includes the indices where the original single-root multiplier vanishes.

At $h=130$ we have $r=k$. Cyclicity gives $\tau(\dot L^k)=k\tau(\dot P L^{k-16})/(16C_P)$. Only the indicated upper face enters. Dividing by the nonresonant detector gives the slope $b_k$ from the preceding section times
$$
 \frac{37k^2+120k+128}{3(k+4)(3k+8)}
 -3\frac{7k+16}{3(k+4)}+3
 =\frac{(k-8)(k-4)}{3(k+4)(3k+8)}.
$$
The first two terms before their amplitudes are the raw momentum-13 and momentum-14 face ratios obtained by taking the coefficient of $Z^{-1}$; the third uses the momentum-15 face. Simplifying the binomials gives $CG(D)$ with the factored $G$ above and $C=-2^{48}/(3^9 C_P)$. Both the infinitesimal response and this expression are rational in $z$. Agreement at the infinitely many nonresonant indices proves equality at every $z\ge0$, including resonances. Every numerator and denominator factor in $G(D)$ is positive at $D\ge85$.

**From the derivative to a finite correction.** Along the polynomial curve in $w$ the first three prescribed inputs have derivatives $1,3,3$. The other directions are the same selected direct and compensated lower pivots. The compensators inside each 26 direction depend only on the fixed layers through 68; those layers stay fixed because $D\ge85$. Equivalently the compensators can be differentiated as part of the lower triangular system. In target order its nonzero diagonal determines all additional amplitudes uniquely. Thus the tangent at each $w$ is exactly the infinitesimal direction just proved for the current background. That background agrees through 135 for every $w$. All earlier row derivatives are zero, and at $D+130$ the derivative is the constant $CG(D)$, independent of $w$. In characteristic zero the finite change is consequently $wCG(D)$ at the target and zero in every preceding row.

**Passage to the formal pair.** Having solved through 214, take $D=85$ and $w=-e_{215}/(CG(85))$. Repair the intervening lower rows with their uniform corrections, then use $D=89$ for 219, and continue with $D$ increasing by four. A residue-zero layer has no omitted row. Each corrected prefix may change as a tuple, but all previously satisfied equations persist. The earliest input touched tends to infinity, so each normalized coefficient eventually stabilizes in $E$. The limit solves every normalized commutator row. In the original chart $u=t^{-1}$ and $v=t^2\partial_t-t^{-2}$; a term $u^iv^j$ has coefficient valuations bounded below by $-i-2j$. For a first-operator term of deficit $d$ this is at least $(d-84)/4$, and the partner has the analogous bound $(d-63)/4$. Thus the tails converge coefficientwise in $t$, preserve regularity and preserve the leading valuations. This proves the claimed equality in the ordinary regular formal differential-operator ring.

**Independent checks and formalization scope.** On the archived 424 tuple modulo 1031, imposing the three input changes with an indeterminate amplitude and solving the complete original lower rows gives exactly $302w$ at 215 and $338w$ at the resonant row 227. Every earlier change reduces identically to zero in the polynomial ring. The full characteristic-zero ideal at 211 supplies a separate resonant check of the predicted slope. Lean verifies the rational factor identity, extension of rational responses from infinitely many evaluations, passage from constant derivative to finite change, and the coefficientwise-limit lemma for finitely dependent rows. The construction of the operators, translated recurrence, and residue calculation are supplied by the mathematical proof and exact algebra verifiers. [Finite-amplitude polynomial checks](check_quartic_finite_direction.py) · [Lean source](lean/QuarticFormalLift.lean).

## A denominator congruence on the leading-slope transitions

For every transition in the finite-edge enumeration the reduced denominator $e$ of $w$ divides $N-1$. Indeed integer coefficient valuations force all powers in the edge polynomial $F(Y)$ to agree modulo $e$. Thus $F(\zeta Y)$ is proportional to $F(Y)$ for each $e$th root of unity. If $A'-\theta(F'/F)A=1$, each $\zeta^{-1}A(\zeta Y)$ solves the same equation. Their average still has right side one and only contains powers congruent to one modulo $e$. It vanishes at every root of $F$, including zero and a nonzero root, so its degree is at least two. Comparison at infinity forces its degree to equal $\theta\deg F=N$. This proves the congruence even for a nonunique primitive.

At the first transition the congruence is sufficient for a passing edge symbol. Since $e\mid j-i$, take $F=H^a$ with $H=Y^i(Y^e-1)^{(j-i)/e}$. Substituting $z=Y^e$, $A=Y(z-1)C(z)$ yields
\[
 e z(z-1)C'+((1-N+e)z-(1-Ni/j))C=1.
\]
The operator preserves degree at most $M=(N-1)/e-1\ge0$ and has diagonal $-(ek+1-Ni/j)$ on $z^k$. These entries are nonzero: at the first edge $j/N=(iw-v)/(w-1)=i+k_0/(w-1)>i$ for the positive initial shift magnitude $k_0$. Hence the triangular system is invertible. This concerns the first edge trace only.

The [updated rational enumerator](check_edge_slopes.py) reduces the original list at gcd nine from 30 slopes to 25, excluding $5/3,17/9,41/9,49/9,23/3$. At gcd ten it additionally excludes $23/5$. Each path strictly increases indices through $d$, so these exclusions require no Taylor cutoff or bound on reduced orders.
