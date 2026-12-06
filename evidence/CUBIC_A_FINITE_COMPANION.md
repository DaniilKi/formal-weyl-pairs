# Finite jet reconstruction from the unshifted cubic coefficient

Both recorded analytic seeds use $E=t\,d/dt$, $S=Q^2-P^3=\lambda V$, with monic partner and the original divergence slots. Write $F$ for the coefficient differential field and $K=\mathbb C(t)\langle a\rangle$. The reader's [degree-one proof](../formal/CUBIC_A_ALONE_RECOVERY.md) supplies $F=K$ by classifying Puiseux conjugates. The calculations below do not use its indicial tests. They distinguish the finite list of derivatives needed for rational reconstruction from a bound on the number of solutions of finite polynomial equations.

## A finite list sufficient for rational reconstruction

In the physical triple allow all nine lower divergence coefficients of the three operators to vary. Their ordinary orders are $4,2,0$ in $P$, $7,5,3,1$ in $Q$, and $2,0$ in $V$. For an odd order $2j+1$ use the average of $D^{j+1}fD^j$ and $D^jfD^{j+1}$. This is an invertible triangular parametrization of skew-adjoint operators. Each coefficient of order $k$ in an operator of order $m$ has weight $m-k$. Each derivative costs one more. At a row of deficit $B$ from the order of the product, the jets of weight exactly $B$ occur linearly with coefficients depending only on the tops. Any additional variable factor costs at least two. Differentiating fixed top coefficients also consumes positive deficit. Prolonging to a larger budget preserves the principal row on the corresponding highest jets.

At $t=1$ the tops of $P,Q,V$ are $1,1,1/2$. Put $x=y+1$, and probe the $k$-th slot by an exponential with unit frequency. Its principal perturbation polynomial is $T_k=(xy)^{\lfloor k/2\rfloor}$, multiplied by $(x+y)/2$ for odd $k$. The product rule gives the three multipliers on $T_k$ for the principal rows of $S-\lambda V$ as

\[
 (-(x^{12}+x^6y^6+y^{12}),\ x^9+y^9,\ 0).
\]

For $[P,V]-2Q$ the multipliers are $(-(x^4-y^4)/2,0,x^6-y^6)$. The lower-order right sides have smaller deficit cost and do not enter these principal rows. Read the coefficient of $y^{18-B}$ in the first equation at $B=2,4,6,8,10$, and that of $y^{10-B}$ in the second at $B=3,5,7,9$. In increasing budget and the stated slot order the nine rows have determinant $1/4$. Thus their corresponding determinants over $\mathbb C(t)$ are nonzero.

At each weight $B\le 9$, take every selected row born by that weight, prolonged to weight $B$. These rows remain independent, including when columns for as-yet absent jets are removed, since those columns have zero entries in the selected rows. Solve for as many jets as there are rows, retaining the remaining ones as generators. Starting at $B=10$ solve for all nine highest jets, then repeat at every higher weight. This is triangular polynomial elimination over $\mathbb C(t)$ with rational top denominators. The number of retained generators is

\[
 \sum_{B=2}^{10} B-\sum_j (m_j-k_j)=54-38=16 .
\]

Consequently the ordinary transcendence degree of $F/\mathbb C(t)$ is at most 16. If $d$ is the first index for which $a,Ea,\ldots,E^d a$ are algebraically dependent, then $d\le16$. Differentiate the minimal polynomial of $E^da$ over the earlier jets. Its separant is nonzero in characteristic zero, and $E^{d+1}a$ is a rational function of jets through $d$. That field is differential. Together with the reader's separate degree-one result this gives

\[
 F=\mathbb C(t)(a,Ea,\ldots,E^{16}a).
\]

## Ten derivatives suffice on the two seeds

Use all nine slots again and linearize the two exact identities \(S-\lambda V=0\), \([P,V]-2Q=0\) over the actual coefficient field. The absolute differentials here are relative only to \(\mathbb C(t)\). With caps \(B\ge10\), the jets of the nine slots through weight \(B\) already generate the entire field as an ordinary field, by the preceding triangular proof. Consequently their Kähler differentials span \(\Omega_{F/\mathbb C(t)}\). Every independent row of a prolonged identity bounds the dimension of that space by the column count minus its rank.

For computation, use centered Euler slots. An input of frequency \(r\) in slot \(j\) of an operator of exterior shift \(s=-4,-6,-2\) gives \(t^{r+s}(2E+1+r+s)^j\). The map to divergence coordinates is invertible, triangular by ordinary order, and preserves weight: moving down by \(k\) ordinary orders uses at most \(k\) coefficient derivatives. It therefore identifies the two lists of generators at every budget. Use the Euler degrees \(0,2,\ldots,16\) for \(t^{12}(S-\lambda V)\) and \(1,3,5,7\) for \(t^6([P,V]-2Q)\). If a row has base deficit \(b\), take all its prolongations \(E^k\) through \(k=B-b\). A perturbation polynomial \(L_n(r)\) at background grade \(5n\) becomes \((r+5n)^kL_n(r)\). Its coefficients act on unrestricted jet differentials. The nine input slots all remain variable.

At cap 18 there are 133 columns. For the consecutive seed a nonzero minor of rank 123 has successive pivot counts \(117,5,1\) over the powers of \(t^5\). For the gapped seed the counts are \(120,3\). These are lower bounds on rank and hence **upper** bounds on ordinary transcendence degree. The [exact physical replay](cubic_triple_dimension.py) recomputes the full cubic and bracket at four scalar perturbations, checking their linear changes against the polynomial inserts, at input frequencies 0 and 5. It uses repaired background coefficients and all coefficient arithmetic is rational. At cap 24 the nullity bound stays ten, through background degree 25. Neither that stability nor the pivot counts prove a lower bound of ten.

The sharper consequence is

\[
 1\le \operatorname{trdeg}_{\mathbb C(t)}F\le10,\qquad
 F=\mathbb C(t)(a,Ea,\ldots,E^{10}a).
\]

Only the equality uses the reader's degree-one theorem. Transcendence of \(a\) gives the lower bound of one. The explicit affine formulas \(p_4=a+6\) and \(q_7=(3t/2)a+r(t)\) with \(r(t)\in\mathbb C(t)\) give the same order-ten statement for either ordinary coefficient. The smallest sufficient order remains open. A subsequent [separating-pencil formula](CUBIC_B_SEPARATING_PENCIL.md) constructs the rational inverse in determinant form. If \(H(a,\ldots,E^d a)=0\) is a minimal separable dependency of first order of occurrence \(d\), the formula for the next jet divides by \(H_{X_d}\) and has numerator \(-E_{\mathrm{coeff}}H-\sum_{i<d} H_{X_i}E^{i+1}a\). No such \(H\) is assumed as input to the rank certificate.

## Explicit elimination with a fixed

Set $z_b=t^2b, z_c=t^4c$. Over the field of known $a$-jets these have weights $4,6$; $E$ raises weight by at most one. Let $S_h$ denote the Euler degree-$h$ coefficient of $t^{12}S$ after subtraction of its known right side for $h=8,6,4$. The rows have weights at most $18-h$. This follows by counting differential-order losses in the product and in the triangular positive-part square-root recursion, whose divisions use only the fixed leading coefficient. Euler conversion adds lower-weight terms. The normalized leading coefficients below are constants: retaining all order loss for derivatives on a single variable leaves only the monomial tops, whose exterior powers are removed by the Euler normalization.

For the principal response of $Q=(P^{3/2})_+$, multiply $T_j=(xy)^j$, $j=1,0$, by $(x^9-y^9)/(x^6-y^6)$, then take the polynomial part in $y$. This is the linearized commuting formal fractional power at the constant principal operator. Multiplication by $x^9+y^9$ and subtraction of $(x^{12}+x^6y^6+y^{12})T_j$ gives the principal response of $S$. At Euler orders eight and six the result is

\[
 M=\begin{pmatrix}-85/64&21/16\\-81/4&20\end{pmatrix},\qquad \det M=1/64 .
\]

At weights 10 and 11 solve for $E^4z_c,E^5z_c$ with multiplier $16/21$ on the negative lower residual (including the top (z_b) term). From $B=12$ onward, multiply the negatives of the two lower residuals by $M^{-1}=\left(\begin{smallmatrix}1280&-84\\1296&-85\end{smallmatrix}\right)$ to recover $E^{B-4}z_b,E^{B-6}z_c$. The retained coordinates are $E^{0..7}z_b,E^{0..3}z_c$. The replacements preserve the weight bound.

At $B=25$ the twelve $S_4$ constraints of weights $14,\ldots,25$ cut a simple isolated point in these twelve coordinates. With the 30 eliminated rows restored, exact characteristic-zero pivot counts by successive powers of $t^5$ are $(30,6,5,1)$ and $(33,2,7)$. The largest required $a$-jet is $E^{23}a$. The affine isolated-point Bézout bound with weights gives

\[
 \left\lfloor{14\cdots25\over(4\cdots11)(6\cdots9)}\right\rfloor=123816.
\]

Indeed, translate each coordinate by a constant avoiding zero on the finitely many conjugates of the seed point. Substitute a power of weight $w_j$ for each translated coordinate. Every conjugate has exactly $\prod w_j$ distinct isolated preimages. The degrees upstairs are at most the stated budgets, so ordinary affine Bézout applies even if other components have positive dimension. This bound applies to the finite jet field of these $b,c$ coordinates over $\mathbb C(t)(a,\ldots,E^{23}a)$ without the reader's local theorem.

## Trace descent for the auxiliary coefficient

Independently of degree one, suppose $F/K$ is finite, as proved by the [single-slot Jacobian](CUBIC_SINGLE_JET_AUDIT.md), and use the actual meromorphic Laurent germ embedding at zero. The normalized field trace commutes with $E$, by uniqueness of derivation on a finite separable extension. By the [order-seven bracket](../formal/CUBIC_SCALAR_RECOVERY.md#exact-triangular-rows), $(E-2/3)v\in K$. Subtract its normalized trace. The result is a Laurent solution of the homogeneous Euler equation, so it is zero. Thus $v\in K$. The Euler coefficient $S_2$ of $t^{12}S$ is known over $K$, since it depends only on $v$ and the top of $V$. Using its weight-16 equation in place of the weight-25 equation gives the same full ranks. The bound over $K$ becomes $\lfloor237728/3\rfloor=79242$. This second bound does not itself give a finite order for $v$ as a function of $a$.

More generally, for any constant \(\kappa\) set $g=w-\kappa b$. Divide the order-five row by $t$ to get $(2-6\kappa)Eb+b=6Eg+F_5/t$, where $F_5\in K$. Over $K(g)$ all derivatives of algebraic $g$ lie in that field. Subtract the normalized trace of $b$ over $K(g)$. The resulting homogeneous Euler solution is either zero or $Ct^n$ for an integer $n$, and the latter also lies in the base and has zero trace-free part. At $\kappa=1/3$, the direct formula is $b=6Eg+F_5/t$. Hence $b\in K(g)$ in every case. The established [two-slot degree-one theorem](CUBIC_NAMED_DEGREE_AUDIT.md) now gives $F=K(b)=K(w-\kappa b)$. Taking $\kappa=0$ includes $w$.

These two bracket rows alone cannot bound the degree by one. The homogeneous order-five control $u=(1+t)^{1/N}, b=6Eu, w=u+2Eu$ satisfies $6Ew-2Eb-b=0$ and has degree $N$ over $\mathbb C(t)$ for every positive $N$, by Eisenstein at $t=-1$ and $b=6tu/(N(1+t))$. A simple point of $u^N=1+t$ also has zero relative tangent space for every $N$. This identifies the limit of a purely linearized symmetry count.

The [companion replay](cubic_a_companion.py) uses the [independent fractional-root implementation](audit_cubic_single_jet.py). The additional order-five equation gave no earlier certified pivot at the tested precision through $t^{20}$. The [prior finite-jet bound](../formal/CUBIC_FINITE_JET_RECOVERY.md) applies to all three fixed-slot choices. The present estimates and reconstruction statements concern the fixed $a$ lane.
