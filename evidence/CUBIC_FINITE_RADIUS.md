# A finite singularity is forced for both cubic analytic pairs

**Theorem (hand proof with an independent analytic audit).** Neither selected analytic pair can be holomorphic on the entire $t$ plane. In fact no branch of its physical triple can have all coefficients single-valued holomorphic on a full punctured neighborhood of infinity. If the actual pair admits a single-valued meromorphic continuation to the plane, it must have infinitely many finite poles. These conclusions impose no finite-order growth hypothesis. The exact first singularity and its local type remain open.

Use the two monic raw operators $P,Q$ and $V=(Q^2-P^3)/\lambda$, with the fixed orders, adjoint parities and exterior Euler shifts $(m,s_m)=(6,-4),(9,-6),(4,-2)$. The order and top coefficient of $V$ are proved over the initial germs and persist on continuation. Multiplying an operator by $t^{-s_m}$ leaves a polynomial in $E=t\partial_t$ with holomorphic coefficient functions on any such exterior annulus. Use centered coefficients $a_{m,j}$ as in the Puiseux infinity calculation. The finite change of coordinates only differentiates coefficients and multiplies by fixed constants. The top ordinary Euler coefficients are fixed at $1,1,1/2$. Lower centered slots have degree $j\le m-2$, with positive weights $w=m-j$. If all the coefficient functions are meromorphic at infinity, a simultaneous Laurent profile there is excluded by the $5/7$ balance. To treat an isolated essential singularity we use the following elementary maximum-modulus argument.

## A joint envelope with controlled derivative scale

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

## The limiting commutator contradicts a nonzero lower face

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

## Consequences for the actual first Taylor singularity

If all coefficients of either normalized member were entire, fractional-power recovery gives entire coefficients of the other. Its finite recursion uses only differentiation, products and division by constants and powers of $t$; the analytic germ at zero removes those possible poles. The resulting triple would be holomorphic on every exterior annulus, a contradiction. The common minimum Taylor radius is therefore finite for each seed. The earlier certified lower bounds are 0.5173 for consecutive and 0.5165 for gapped. At least one coefficient has a genuine singular boundary point, and the fivefold symmetry carries it to five distinct boundary points. At each radius the union of singular boundary points of the two operators agrees: at a nonzero point, the two differential recoveries preserve local holomorphy in either direction. No upper numerical bound or pole classification for the actual first point follows here.

For the same reason a single-valued meromorphic continuation of either member to $\mathbb C$ with only finitely many poles would give a joint holomorphic exterior annulus. Thus any global single-valued meromorphic continuation must have infinitely many poles. The nine local types restrict such poles. This theorem does not prove global meromorphy or the Painlevé property.

## An isolated singularity on a finite cover is a pole

Let $t_*\ne0$ be finite, $x=t-t_*$, and suppose a continuation from the germ is holomorphic in $0<|w|<\epsilon$, where $w^e=x$ for some integer $e\ge1$. This is an assumption about all points of a punctured disk on a finite cover. Single-valuedness on a sector alone is weaker. It suffices to assume this for either member, by reciprocal recovery. In the local Euler variable $E_x=x\partial_t$ write each operator of order $m$ as $x^{-m}$ times an Euler polynomial. Its top coefficient is the original leading coefficient $L_m(t)$, which tends to $t_*^2,t_*^3,t_*^2/2$ respectively. The centered expansion with exterior shift $-m$ has parity $m$ by the adjoint identity. In particular there is no independent degree-$m-1$ slot.

On the punctured cover put $\rho=w^{-1}$, so $\delta_x=x\,d/dx=-(1/e)\rho\,d/d\rho$. If a coefficient has an isolated essential singularity there, the triangular centered conversion implies that at least one lower centered slot does too, since it preserves meromorphic germs in both directions. Apply the joint envelope lemma on the exterior $\rho$ annulus to these lower slots. Each normalized lower slot tends to $c_i e^{(m-j)u}$, and some $|c_i|=1$. On every fixed $u$ disk the top coefficient $L_m(t_*+(\rho_\nu e^{u/\sigma_\nu})^{-e})$ tends to $L_m(t_*)$ with all derivatives. In centered conversion each lost degree costs $O((1+\sigma_\nu)/M_\nu)$ as before. In the bracket formula the scale of $\delta_x$ is now $-\sigma_\nu/e$, so dividing by this signed scale yields the same limiting equations. Stripping the two factors of $x$ on the left of $[P,Q],[P,V],[Q,V]$ gives right sides $\lambda x^{15},2x\,\mathcal B,3x\,(x^{12}P^2)$ respectively, with $\mathcal B=x^9Q$. The first two vanish after normalization and suffice. Consequently the three limiting faces again have proportional root multiplicities, nonzero top coefficients and no terms of degrees $m-1$. The forced pure powers contradict the occupied lower slot.

All coefficient functions on the finite cover therefore extend meromorphically through $w=0$. Their Laurent series in $w$ are convergent Puiseux series in $x$. The finite-place rank test and independent audit exclude every first noninteger exponent, so these meromorphic functions descend to $x$. A genuinely singular such boundary point is a pole in the original variable, with local tau multiplicity among $1,3,4,5,6,7,10,14$. This conditional classification leaves open whether any first boundary point admits the assumed isolated finite-sheet continuation. Pole accumulation, a boundary of analyticity, and infinite local monodromy require different arguments.

At infinity a finite-sheet punctured branch $t=\rho^e$, $|\rho|>R$, gives the same argument with $\delta_t=(1/e)\rho\,d/d\rho$. The scalar $t^{10}$ grows polynomially in $\rho$ and is still negligible in the essential case. Thus every such branch at infinity is Puiseux-meromorphic and the minimal ramification index is divisible by seven. Existence of such a branch at infinity is open.
