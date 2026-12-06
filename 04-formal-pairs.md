# Formal Weyl pairs and their polynomial obstructions at orders (6,9) and (16,12)

**Daniil Kiselev · Revised manuscript for review · 6 December 2026**

**Abstract.** Write $\partial=d/dt$ and $[P,Q]=PQ-QP$. We give regular formal differential operators of exact orders $(6,9)$ over $\mathbb Q$ and $(16,12)$ over a number field of degree 24, in each case with $[P,Q]=1$. Both constructions have leading coefficients vanishing at $t=0$. We show that over $\mathbb C[t]$ neither order pair admits a nonzero scalar commutator, for arbitrary leading coefficients. The existence proofs combine finite exact algebra with a stabilizing induction. The exclusions use a local classification of leading zeros, weighted symbols and published results on plane Jacobian pairs. For the two rational $(6,9)$ seeds the existence statement, including the unit identity on arbitrary rational power series, has been checked by the Lean kernel. The $(16,12)$ induction and both polynomial exclusions are written proofs with exact computation; fifteen Lean modules check auxiliary lemmas of the $(16,12)$ argument but not the construction itself (Section 7). A separate two-chart obstruction rules out every positive corrected-order pair of gcd three in the specified polynomial intersection.

## 1. Statements and notation

For a characteristic-zero field $K$, the ring $K[[t]][\partial]$ consists of finite sums $\sum_{j=0}^m a_j(t)\partial^j$, multiplied using $\partial a=a\partial+a'$. Its elements have bounded differential order even when individual Taylor series have infinitely many nonzero coefficients. Write $\operatorname{ord}_\partial P=m$ when $a_m\ne0$, and $v_t$ for order of vanishing at zero.

**Theorem.** For orders $(6,9)$ there is a pair over $\mathbb Q[[t]]$ with leading coefficients $t^2$ and a nonzero rational multiple of $t^3$. For orders $(16,12)$ there is a pair over $E[[t]]$, $[E:\mathbb Q]=24$, with leading valuations $(48,36)$. Both have commutator one. For either order pair, and for every $P,Q\in\mathbb C[t][\partial]$ of those orders, the commutator cannot be a nonzero constant.

**Verification scope.** Section 7 states exactly what the Lean kernel has checked. In short: the rational existence theorem at $(6,9)$ is kernel-checked end to end for both seeds, as a statement about every rational formal power series. The degree-24 construction at $(16,12)$ and the two unrestricted polynomial exclusions are written mathematical proofs with exact computational lemmas; Lean checks only auxiliary lemmas of the $(16,12)$ argument. [Formal endpoint and replay](evidence/REPLAY.md) · [Quartic proof and verification](evidence/QUARTIC_REPLAY.md)

The supplement contains the shift calculations, the characteristic-zero seed data, the local classification and the global obstruction used below. The long local proof for $(16,12)$ is indexed chronologically in the supplement; the section entitled *An all-orders regular formal pair of orders 16 and 12* states its final conclusion.

## 2. The rational pair at (6,9)


Write $E=t\partial_t$. A term $t^s f(E)$ sends $t^n$ to $f(n)t^{n+s}$. Denote its coefficient in a commutator with $t^u g(E)$ by
$$
D_{s,u}(f,g)(X)=f(X+u)g(X)-g(X+s)f(X).
$$
The formal adjoint takes $t$ to $t$, $\partial_t$ to $-\partial_t$, and reverses products. On a shift coefficient it sends $f(X)$ to $f(-1-s-X)$. Thus a self-adjoint coefficient is even in $2X+1+s$, and a skew-adjoint coefficient is odd in that variable.

Take $P$ self-adjoint and $Q$ skew-adjoint. Call their terms of shifts $r-4$ and $r-6$ distance $r$. Keep only distances divisible by five. A pair of distances $i,j$ contributes to commutator distance $i+j$, of shift $i+j-10$. At distance zero $P,Q$ have orders $6,9$; at all positive distances we use orders at most $4,7$. The commutator is self-adjoint. At every positive distance its coefficient has degree at most 12: the maximum order is $6+7-1=4+9-1=12$. It is therefore determined by its seven values at $y=0,\ldots,6$, where $y=2X+1+(r-10)$, since these give distinct $y^2$.

### Starting operators through distance 20

Use either of the two following endpoints. The table gives the extra roots after the compulsory ones of $P_0$ and $Q_0$, namely $(X)_4$ and $(X)_6$.

| Shape | $\eta$ | Extra roots for $P_0$ | Extra roots for $Q_0$ | Initial scalar $\lambda$ |
|---|---:|---|---|---:|
| Consecutive | $1/2$ | $\eta,\eta+2$ | $\eta,\eta+2,\eta+4$ | $-351/56$ |
| Gapped | $-3/2$ | $\eta,\eta+6$ | $\eta,\eta+4,\eta+8$ | $-6831/56$ |

The seed recurrence gives rational polynomial operators through distance 20 using its parameter $z=0$. For clarity, it first constructs self-adjoint $P,V$ of orders $6,4$ and puts $Q=[P,V]/2$, discarding distances greater than 20. The initial monic polynomial $A$ of $P$ has the listed roots. The initial shift $-2$ coefficient of $V$ is $(X)_2(X-1/2)^2/2$ in the consecutive case and $(X)_2(X+3/2)(X-5/2)/2$ in the gapped case. At distance five the two free coefficients of $V$ in the symmetric basis are $1,0$. The program solves rational linear equations for the remaining seed coefficients. No symbolic assumption about solvability at higher distances is used.

Three finite facts are needed: the seed bracket is $\lambda$ through distance 20, the leading coefficients are exactly $t^2,t^3$, and all seed coefficients are regular. The independent product check reconstructs the operators in ordinary $t^i\partial^j$ notation, checks nonnegative $i$, and verifies these facts by the Leibniz product formula. This also fixes the normalization and sign of the scalar.

### The three successive distances used for a repair

For a correction at distance $r\ge15$ use seven coordinates. The three $P$-directions are the powers $0,2,4$ of $2X+1+r-4$; the four $Q$-directions are the powers $1,3,5,7$ of $2X+1+r-6$. Let $B(r,k)$ be the $7\times7$ matrix giving the change in output at distance $r+k$ from the correction paired with fixed seed distance $k$. Its columns are the seven evaluations of $D_{r-4,k-6}(F,Q_k)$ or $D_{k-4,r-6}(P_k,G)$, as appropriate. Only $k=0,5,10$ is used. Write $M_r=B(r,0)$; a subscript $6$ on rows or columns below means the first six in the stated order.

For each endpoint the following four identities/inequalities hold for **every** $r=15+5n,\ n\ge0$.

1. The leading $6\times6$ minor of $M_r$ is nonzero.
2. $\det M_r=0$.
3. The following $13\times13$ determinant vanishes:
$$
\det\begin{pmatrix}
 M_r[6,:]&0\\
 B(r,5)&M_{r+5}[:,6]
\end{pmatrix}=0.
$$
4. The following $19\times19$ determinant is nonzero:
$$
\det\begin{pmatrix}
 M_r[6,:]&0&0\\
 B(r,5)[6,:]&M_{r+5}[6,6]&0\\
 B(r,10)&B(r+5,5)[:,6]&M_{r+10}[:,6]
\end{pmatrix}\ne0.
$$

**Why finitely many rational calculations certify all $n$.** At evaluation node $y$, put $X=(y+9-r-k)/2$. The arguments of the centered correction powers are then independent of $r$. An entry in a $P$-column has degree at most nine in $r$ from $Q_k$, and a $Q$-column entry has degree at most six from $P_k$. This bounds the degrees of the four determinants by $45,51,96,141$, also after substituting $r=15+5n$. The all-orders certificate evaluates each polynomial at $n=0$ through its degree bound using exact rational determinants. Its forward differences give all coefficients in the basis $\binom{n}{j}$. For both endpoints the second and third determinants have every coefficient zero. The first and fourth have degrees 30 and 77, strictly positive constant coefficients, and every other coefficient nonnegative. Since $\binom{n}{j}\ge0$ for integers $n\ge0$, the required nonvanishing follows for the entire progression.

### Induction and formal limit

Suppose the coefficients give the required commutator through distance $R-5$, where $R\ge25$ is a multiple of five. Start with $R=25$ and put $r=R-10$. Alter all seven coordinates at $r$, the first six at $r+5$, and the first six at $R$. Terms before $r$ are unchanged. No two alterations interact through $R$, since $2r>R$, and all other interactions through $R$ use only the permanent seed distances $0,5,10$.

Use determinant 4 to solve for the 19 alterations, requiring zero change in the first six rows at $r,r+5$ and cancellation of the entire residual at $R$. The seventh row at $r$ also stays fixed by facts 1–2. At $r+5$ the relevant 13-column matrix in fact 3 has rank exactly 12: its first twelve rows are independent by the two invertible leading minors from fact 1. Thus zero change in those twelve forces zero change in its last row as well. No intervening distances outside the multiples of five can occur. This completes the induction.

Each coefficient at a fixed distance is altered in at most three successive repairs. Their stabilized values define formal operators: the differential orders stay bounded, and the coefficient valuations of added terms tend to infinity with $r$. Each commutator row depends on finitely many distances and is preserved by all sufficiently late repairs. Therefore $[P,Q]=\lambda$ exactly. Replacing $Q$ by $Q/\lambda$ proves the theorem. This is a formal construction; it requires no analytic convergence.


## 3. The number-field pair at (16,12)

Here is the normalization for the exceptional local branch. Use $u=t^{-1}$ and $v=t^2\partial-t^{-2}$, and write each operator in normal order $u^iv^j$. The momentum is $j$. In the terminal weight $\mathrm{wt}(u)=4$, $\mathrm{wt}(v)=3$, the deficit of a monomial is the amount by which its weight falls below the initial weight of the operator (4 for $P$ and 3 for $Q$). Layers group terms of equal deficit. The finite seed fixes a triple-root upper face and the normalized inputs through layer 51. At each later layer the low rows of the coefficient equations are solved by an invertible minor. The remaining scalar rows have momenta 25, 26 and 27 in the three nonzero residue classes modulo four. The supplement gives the normal-product recurrence and the precise choice of free columns in *All late correction ranks and a test using fifteen negative coefficients*.

The direct correction at momentum 25 starts 34 layers before its target. The compensated momentum-26 correction starts 68 layers before its target. Both have nonzero linear response and preserve all earlier equations. They are proved in the supplement sections *A uniform 34-layer delay* and *A uniform 68-layer correction*. For momentum 27 put
$$
G(D)=\frac{(D-9)(D-5)\prod_{i=0}^{5}\prod_{j=0}^{2}(D+3+16i+4j)}
{(D+111)(D+127)\prod_{i=0}^{8}(3D-19+48i)\prod_{i=0}^{7}(3D+13+48i)} .
$$
The following argument gives the response 130 layers after a variation and explains why it applies at every late target. Here $\tau$ is the iterated residue trace, the coefficient of $t^{-1}\partial^{-1}$ on pseudodifferential symbols. The supplement develops its equivalent expression in the terminal chart and the detector at the two roots.
**Starting the recursion.** In the full system through 212, reopen the normalized column-six input at 81. Forty-seven constant pivots leave the old 21 equations and one further equation at 211. The ideal of the first 21 is exactly the 208 ideal extended by this input. Over its six-point quotient the last equation cuts out the graph of a unique new element of $E$. Its slope is the predicted $C G(81)$, also checked directly against the full ordinary row. The repair reduces to 294 at the place above 1031. Correct 213 and 214 by the established momentum-25 and momentum-26 rules. This gives a starting solution through 214 for every embedding of the six-point family. Complete characteristic-zero certificate · Exact repair and slope.

**The direction at $D=85+4z$.** Here $z$ is any nonnegative integer and $k=(D-17)/4$. Start with changes of amplitudes $w,3w,3w$ at $(D,6),(D+5,6),(D+10,7)$. Through relative deficit 73 this is an exact linear variation because $2D>D+73$. Cancel every momentum-25 change in that window using the 34-layer rule. The following finite identities hold in the indeterminate $z$.

* All raw changes through relative deficit 50 vanish.
* No column-seven correction before $D+14$ is needed. After these corrections every momentum-26 and momentum-25 change through $D+73$ vanishes.

The verifier works over the quartic field. It translates the same-layer minors and normal product factors in the input index, with the determinant and adjugate reconstructed exactly as in the 34-layer proof. It computes the raw three-input response to depth 73 and the auxiliary column-seven response from $D+14$ to depth 59. Every independent normalized input at deficits 52 through 73 is then varied: each raw response is affine in these deviations because two would cost at least 104. During the elimination the verifier multiplies the resulting parameter polynomials, including mixed terms. The momentum-25 pivot is independent of these deviations. Thus both identities hold for every background on the fixed-through-51 branch. Reproduce with an empty cache directory using the verifier's option `--vary`. Uniform lower-row identities · Translated recurrence.

Now remove subsequent lower-row changes through $D+130$ in target order, using the direct 25 and compensated 26 rules. For 26 the earliest additional primary input is $D+9$ (target $D+77$), with column-seven auxiliaries at $D+14$ or later. All these rules preserve earlier residuals up to their targets. They work for finite amplitudes and divide only by the previously proved nonzero slopes. The resulting curve in input space is polynomial in $w$ and preserves every lower row in the window. It preserves every residual through 135 on a background already valid there: for $D\ge85$ the possibly relevant offsets are at most 50. Later lower-row corrections preserve those rows.

**The upper face of the first variation.** Write $U=t^{-1}$, $Z=t^4\xi$, $f=Z(Z-1)^3$, $W=Uf^{1/4}$ and $C_P$ for the upper-face constant of $P$. For a raw unit change in each of the three displayed inputs, its first-operator upper weight is $13-k$. On removing $U^{13-k}$ the three faces, with $y=Z-1$, are
$$
 y^{13}+y^{16},\qquad y^{14}-y^{16},\qquad y^{15}+y^{16}.
$$
The translated same-layer calculation through offsets 15, 10 and 5, respectively, checks that no term has higher upper weight and that the displayed coefficients are exactly $1$ or $-1$. Only the fixed first 15 background layers enter. Later layers have smaller upper weight by the momentum bound 16. The same identities apply to each additional column-six input at $D+9,D+13,\ldots$ and column-seven input at $D+14,D+18,\ldots$ with its corresponding index shift, giving strictly lower upper weight. Thus the compensated variation of $P$ has the single face
$$
 U^{13-k}\, Z^3(Z-1)^{13}.
$$
It is the binomial expansion with coefficients $1,3,3,1$. Face and factor verifier.

**The missing rows, including resonances.** First work infinitesimally at any fixed normalized background satisfying all equations through 135 and agreeing with the quartic branch through 51. Continue its inputs arbitrarily, always solving the same-layer low pivots; the subsequent residuals may be nonzero. Put $B=[P,Q]-1$. Its upper weight is strictly negative: each remaining terminal monomial has deficit $d>135$, momentum $j\le27$, and upper weight at most $(5j-d)/4$. For each offset $h=2,6,\ldots,130$ the scalar change at the momentum-27 row is a rational function of $z$. Indeed the linearized raw response and the lower corrections all start at or after $D$, use only background layers through 130 and use polynomial translated normal products and nonvanishing same-layer or lower pivots. These pivot denominators are nonzero for every integer $z\ge0$.

Proceed in order of $h$. Suppose all earlier momentum-27 responses vanish identically. For infinitely many $z$ the integer $r=(D+h-147)/4$ is positive and $4\nmid r$. Earlier rows of $\dot B$ vanish, so the trace detector reads the current scalar from $\tau(\dot B L^r)$, with $L=(P/C_P)^{1/16}$. This use of the detector concerns the *change* of the residual. The background itself only needs agreement through 135. Differentiating the exact cyclic identity $\tau([P,Q]L^r)=0$ gives
$$
 \tau(\dot B L^r)=-\tau(\dot L^r)-\tau(B\dot L^r),
$$
where $\dot L^r$ denotes the variation of the whole power. Its upper weight is at most $13-k+r-16=r-k-3$. This follows by differentiating $L^{16}=P/C_P$: on the top face the sixteen summands are identical, so solving for $\dot L$ lowers the bound by 15; differentiating a power then adds $r-1$. Since $r\le k$ and $B$ has strictly negative upper weight, the second trace always vanishes. For $h<130$ we have $r<k$, so the first trace also vanishes. The nonresonant detector multiplier is nonzero. This proves vanishing for infinitely many $z$ at this fixed offset, hence identically by rationality. The induction includes the indices where the original single-root multiplier vanishes.

At $h=130$ we have $r=k$. For $4\nmid k$ put $a=3+3k/4$. The raw momentum-15 slope is $b_k=-k(\binom{a}{k}-\binom{a+1}{k+1})/(16C_P\binom{a+24}{k+28})$, by extraction of the single-root residue. Cyclicity gives $\tau(\dot L^k)=k\tau(\dot P L^{k-16})/(16C_P)$. Only the indicated upper face enters. Dividing by the nonresonant detector gives the slope $b_k$ times
$$
 \frac{37k^2+120k+128}{3(k+4)(3k+8)}
 -3\frac{7k+16}{3(k+4)}+3
 =\frac{(k-8)(k-4)}{3(k+4)(3k+8)}.
$$
The first two terms before their amplitudes are the raw momentum-13 and momentum-14 face ratios obtained by taking the coefficient of $Z^{-1}$; the third uses the momentum-15 face. Simplifying the binomials gives $CG(D)$ with the factored $G$ in this section and $C=-2^{48}/(3^9 C_P)$. Both the infinitesimal response and this expression are rational in $z$. Agreement at the infinitely many nonresonant indices proves equality at every $z\ge0$, including resonances. Every numerator and denominator factor in $G(D)$ is positive at $D\ge85$.

**From the derivative to a finite correction.** Along the polynomial curve in $w$ the first three prescribed inputs have derivatives $1,3,3$. The other directions are the same selected direct and compensated lower pivots. The compensators inside each 26 direction depend only on the fixed layers through 68; those layers stay fixed because $D\ge85$. Equivalently the compensators can be differentiated as part of the lower triangular system. In target order its nonzero diagonal determines all additional amplitudes uniquely. Thus the tangent at each $w$ is exactly the infinitesimal direction just proved for the current background. That background agrees through 135 for every $w$. All earlier row derivatives are zero, and at $D+130$ the derivative is the constant $CG(D)$, independent of $w$. In characteristic zero the finite change is consequently $wCG(D)$ at the target and zero in every preceding row.

**Passage to the formal pair.** Having solved through 214, take $D=85$ and $w=-e_{215}/(CG(85))$. Repair the intervening lower rows with their uniform corrections, then use $D=89$ for 219, and continue with $D$ increasing by four. A residue-zero layer has no omitted row. Each corrected prefix may change as a tuple, but all previously satisfied equations persist. The earliest input touched tends to infinity, so each normalized coefficient eventually stabilizes in $E$. The limit solves every normalized commutator row. In the original chart $u=t^{-1}$ and $v=t^2\partial_t-t^{-2}$; a term $u^iv^j$ has coefficient valuations bounded below by $-i-2j$. For a first-operator term of deficit $d$ this is at least $(d-84)/4$, and the partner has the analogous bound $(d-63)/4$. Thus the tails converge coefficientwise in $t$, preserve regularity and preserve the leading valuations. This proves the claimed equality in the ordinary regular formal differential-operator ring.

**Independent checks and formalization scope.** On the archived 424 tuple modulo 1031, imposing the three input changes with an indeterminate amplitude and solving the complete original lower rows gives exactly $302w$ at 215 and $338w$ at the resonant row 227. Every earlier change reduces identically to zero in the polynomial ring. The full characteristic-zero ideal at 211 supplies a separate resonant check of the predicted slope. The earliest Lean file for this section, QuarticFormalLift.lean, verifies four lemmas: the rational factor identity, extension of rational responses from infinitely many evaluations, passage from constant derivative to finite change, and the coefficientwise-limit lemma for finitely dependent rows. Later modules, listed in Section 7, check further auxiliary statements. The construction of the operators, the translated recurrence, the seed through 214 and the residue calculation are supplied by the mathematical proof and exact algebra verifiers, not by Lean.


## 4. Excluding polynomial pairs

We first treat order $(16,12)$. The supplementary local classification restricts the multiplicity of a root of the common leading factor to $1,2,12$. The exceptional multiplicity 12 has a separate global obstruction. For that case, reduction to the centre in sufficiently large characteristic and lifting the finite system of face equations gives a plane Keller pair with total degrees $4(D+4),3(D+4)$, where $D$ is the degree of the common factor. The characteristic-zero lift preserves the marked multiplicity and the two specified faces. If $D=12$, the resulting plane degree pair $(64,48)$ is excluded by Moh’s degree-pair result and the degree-divisibility theorem for plane automorphisms. If $D>12$, the sloping and vertical faces form two regular corners. In the notation of the polygon theorem their normalized endpoints are $(4,12)$ and $(4,D)$, and their reduced fractions are $3/4$ and $1/4$. Their equal denominators violate the consecutive-corner divisibility restriction. The full face checks and a second proof via rational primitives appear in *No polynomial pair on the exceptional (16,12) triple-root branch* in the supplement. [Plane corner theorem](https://arxiv.org/abs/1708.07936) · [Specific degree-pair exclusion, §5](https://arxiv.org/abs/1406.0886).


The order-27 commutator identity gives $p_{16}=a g^4,\ q_{12}=b g^3$ with nonzero constants and monic polynomial $g$, by logarithmic differentiation and unique factorization. At each root of $g$, translate the root to zero and use the local gcd-four classification. The only possible multiplicities in $g$ are $1,2,12$. The exceptional polynomial theorem removes multiplicity 12 at any point, regardless of the other roots.

Write $D=\deg g$, and let $s$ count its distinct roots. If $s\ge2$, the global residue equation gives a polynomial $A$ vanishing at all those roots, with $A'-(g'/4g)A=1$. Since $\deg A\ge s\ge2$, comparison at infinity forces $\deg A=D/4$. But $D\le2s$, a contradiction. Thus $D=0,1,2$, and after translation $g=t^D$, including the constant case.

### From differential orders to total degrees

Give $t,\partial_t$ weights $1,h$. A polynomial shift of the derivative changes $p_{15}$ by $16p_{16}$ times the shift polynomial. Divide with remainder to achieve $\deg p_{15}<4D$, meaning $p_{15}=0$ if $D=0$. The shift preserves the scalar bracket and both leading coefficients.

For large $h$ the unique top term of $P$ is $a t^{4D}\xi^{16}$. Suppose there is a first tie as $h$ decreases at a rational $h>1$. Its symbol is $t^W f(Y)$, where $W=4D+16h$, $Y=t^{-h}\xi$, and $f$ has degree 16 with at least two terms. Apply Guccione–Guccione–Valqui, Theorem 4.1(4), to the primitive integer weights proportional to $(1,h)$. The positive weight and scalar-partner hypotheses hold. There is a polynomial homogeneous symbol $H$ of weight $1+h$ whose Poisson bracket with the symbol of $P$ equals that symbol, up to sign. [Published theorem, page 16](https://arxiv.org/pdf/1111.6100)

Write $H=t^{1+h}B(Y)$. Polynomiality and $2h>1+h$ give $\deg B\le1$. Differentiating the two symbols gives
$$
 (1+h)f'B-W fB'=\pm f .
$$
Hence at every root of $f$, the simple pole of $f'/f$ forces $B$ to vanish. The equation excludes $B=0$. Thus $f=a(Y-c)^{16}$, with $c\ne0$ because there is a tie. The nonzero coefficient of $Y^{15}$ would require a term of degree $4D+h$ in $p_{15}$, impossible. There are no ties for $h>1$.

For generic $h>1$, let $t^i\xi^j$ be the top monomial of $Q$. Its bracket with the top monomial of $P$ must vanish at the first possible weight, since that weight is at least $7D+28h-(1+h)>0$. Thus $16i=4Dj$. Along this ray the weight increases with $j$, and $Q$ already contains $t^{3D}\xi^{12}$ at maximal order. It follows that the two weighted degrees are $4D+16h$ and $3D+12h$. Taking $h\downarrow1$ gives the exact total degrees $4(D+4)$ and $3(D+4)$. A tie at $h=1$ does not affect either degree.

### Final contradiction

Use the degree-preserving passage to a complex plane Keller pair, here requiring only the two total degrees. The three plane degree pairs would be $(16,12),(20,15),(24,18)$. Their gcds are 4, 5 and 6. The plane gcd theorem forces each Keller map with these degrees to be an automorphism, since a counterexample requires gcd at least 16. The total degrees of a plane polynomial automorphism divide one another, whereas none of these three pairs has that property. This gives the contradiction in each case. [Plane gcd theorem](https://arxiv.org/abs/1401.1784)


### Extension to orders (6,9)


Let the orders be $ad,bd$ with $a,b>1$ coprime and let the leading coefficients be scalar multiples of $g^a,g^b$, where $D=\deg g$. A necessary condition is $d+D\ge16$.

Indeed the same derivative shift puts the next coefficient of $P$ below degree $aD$. In the first-tie proof replace $16,4D$ by $ad,aD$. The homogeneous auxiliary polynomial still has degree at most one in $Y$ for $h>1$, so the identical pole argument forbids a tie. The generic leading monomial of $Q$ lies on the ray through $(aD,ad)$ and has endpoint $(bD,bd)$. The first possible commutator weight is positive because $(a+b)(D+dh)>1+h$. Consequently the total degrees after this single polynomial shift are $a(d+D), b(d+D)$. Centre transfer gives those exact plane degrees. Neither divides the other, so the plane gcd bound gives the claim.

If all root multiplicities of $g$ are at most $d-2$, then $D\le d-2$. Indeed if there are $s\ge2$ distinct roots the residue equation gives $D/d=\deg A\ge s$, whereas $D\le(d-2)s$. For at most one root the bound is immediate. Thus for $2\le d\le8$ this entire class is excluded, since $2d-2<16$. The finite exceptional-line theorem gives this multiplicity hypothesis away from finitely many affine lines in the reduced order plane for each such $d$. For $d=3$ the local slope classification gives it everywhere. In particular this closes the polynomial constant-leading case at (6,9) as well. 
## 5. Arithmetic supplement and verification scope

The supplement is in the folder **support/04**. Its computational files reproduce the exact checks cited in the proof. The two seed and limit arguments use characteristic-zero arithmetic. Reductions modulo 1031 provide separate finite checks. The four Lean lemmas in **QuarticFormalLift.lean** and the fifteen later quartic modules listed in Section 7 establish auxiliary steps in the lifting argument. For the degree-24 construction and the global polynomial exclusions, the conclusions rely on the hand proofs and their computational lemmas. For the rational construction the final Lean declaration now supplies the entire existence assertion. Independent assessment of the combined theorem is pending.

For the rational construction, run **check_cubic_regular_pair.py** for the two seeds and sample lifts, and **check_cubic_all_orders.py** for the rational determinant certificates. For the exceptional construction, **quartic_212_certificate.cocoa5.gz** contains the compressed CoCoA certificate through 212 and **quartic_211_repair.txt.gz** gives the exact repair. The proof then treats rows 213 and 214 using the lower pivots. The original translated recurrence and its verification files are included. The flag **--vary** for **check_quartic_three_input_delay.py** tests the variable background; supply a freshly created empty directory as its positional argument.

## 6. The rational endpoint and the two-chart obstruction

For either shape, the declaration CubicEndpoints.regular_pair gives an order-six operator $A$ with $A_6=t^2$ and an order-nine operator $B$ with $B_9=t^3/\lambda$, where $\lambda$ is the corresponding initial scalar in Section 2. For the consecutive and gapped seeds the multipliers of $t^3$ are respectively $-56/351$ and $-56/6831$. Its conclusion is $A(Bf)-B(Af)=f$ for every $f\in\mathbb Q[[t]]$. In particular the assertion quantifies over the input series after the operators have been chosen. The named lifts retain the three prescribed initial layers.

Six blocks of 49 rational polynomial identities provide the linear repair data. The verified induction uses the nonvanishing repair denominator at every admissible stage. The assembly step then proves the claimed action on arbitrary inputs. The final declaration was checked with Lean 4.35.0-rc3; its reported axiom dependencies are propext, Classical.choice and Quot.sound. This receipt concerns the formal rational construction. The two rational cubic lifts have since been proved convergent, with certified lower bounds on their radii. Their exact radii and the full Lean formalisation of the degree-24 construction remain open. [Analytic sequel](16-analytic-cubic-germs.md)

**Companion theorem (corrected orders).** In the intersection of the two polynomial Weyl charts over $\mathbb C$ related by $v\mapsto v+u^{-2}$, no pair of positive corrected orders $3p,3q$, with $p,q$ coprime, has a nonzero scalar commutator. Corrected order is differential order in $D=u^{-1}$ after setting $x=u^2v$, with $[D,x]=1$; it is distinct from the original $v$-order.

Here is the reduction connecting the global and local arguments. The leading coefficients are scalar multiples of $h^p,h^q$. The two polynomial chart conditions force zeros of $h$ of multiplicity at least two at both marks. The normalized trace of a primitive on the cubic root cover gives $r'-(h'/3h)r=1$. A pole of $r$ is impossible. At every root of $h$ of multiplicity $s$, one has $r=0$ and $(1-s/3)r'=1$. The roots of $h$ thus give distinct simple zeros of $r$ and $s=3$ is impossible. Comparing top degrees gives $\deg h=3\deg r$; the two marks ensure $\deg r\ge2$. If every root multiplicity were at most two, then $\deg h\le2\deg r$, a contradiction. At a root of multiplicity greater than three the global face argument forces the repeated cubic face to which the local regular obstruction applies. The accompanying proof files give both steps, including the possible intermediate fractional slope. This last theorem is a hand proof with independent internal reconstruction. The Lean endpoint above asserts formal existence.

## 7. What the Lean kernel checks

All Lean files use the toolchain Lean 4.35.0-rc3 (pinned in `04/dec05/lean-toolchain`). Every declaration named below compiled without `sorry` and without new axioms. The axiom lists printed by `#print axioms` are `propext`, `Classical.choice`, `Quot.sound`, except where stated. Earlier drafts of this note gave the number of quartic Lean modules as four, then nine. Those were successive checkpoints of one project, not different projects: the four-lemma file QuarticFormalLift.lean was the first, nine modules had receipts at a later checkpoint, and fifteen quartic modules now have kernel receipts. All of them check auxiliary lemmas; none of them checks the existence of the $(16,12)$ pair.

| Item | What is checked | Status |
|---|---|---|
| $(6,9)$ rational endpoint, `CubicEndpoints.regular_pair`, with the 27 modules of its dependency closure, among them six arithmetic blocks | For each seed shape there exist $A,B$ of exact orders $6$ and $9$ over $\mathbb Q[[t]]$ with $A_6=t^2$, $B_9=t^3/\lambda$ and $A(Bf)-B(Af)=f$ for every $f\in\mathbb Q[[t]]$. Each arithmetic block closes 49 polynomial identities by kernel reduction (294 in all). | Kernel-checked end to end, including the induction, the nonvanishing repair denominators and the passage to the formal limit. Recompilation of the final module against the compiled dependencies on 6 December 2026 exited with code 0 and printed the three axioms above. |
| $(6,9)$ analytic statements (convergence, radii, finite singularities, transcendence) | None, apart from the three scalar lemmas of CubicAnalyticInfinity.lean. | Hand proofs; see the analytic sequel. |
| $(16,12)$ auxiliary lemmas: fifteen quartic modules (QuarticColumns, Face, FaceEndpoint, FaceNormal, MarkedFace, NormalizedWindow, Omitted, PhysicalTrace, QuadraticProfile, SeedFace, SignedFaces, TraceContinuation, TraceGrowth, TraceQuotient, Window) | Conditional statements about normalized finite products and their upper faces (for every eligible layer the momentum-16 coefficients are $+1,-1,+1$ under the stated hypotheses), the all-index trace identity and strict negativity of its rational extension, bounds on the trace slope, locality of finite responses, fixed-prefix dependence and the exact quadratic partner coefficient. | Kernel-checked as lemmas with explicit hypotheses on the background; the hypotheses are the facts the written proof supplies. All fifteen modules, QuarticWords and QuarticFormalLift were recompiled on 6 December 2026 (exit code 0, no `sorry`). |
| QuarticWords.lean; QuarticFormalLift.lean | Word combinatorics (four declarations with printed axiom reports); the four lemmas named in Section 3. | Kernel-checked. QuarticWords prints only `propext` and `Quot.sound`. |
| $(16,12)$ construction | The degree-24 field, the seed through deficit 214, the concrete symbol algebra, invertibility of the lower pivot matrices, the amplitude bound, the limit step, the residue computation. | Written proof with exact computation (CoCoA certificate through 212; modular and rational replays). Not Lean. |
| Polynomial exclusions at $(16,12)$ and $(6,9)$ (Sections 4 and 6) | Local classification of leading zeros, weighted symbols, plane Jacobian pairs, two-chart obstruction. | Hand proofs with exact computations. Not Lean. |

Hence the statement that the unit identity has been checked by the Lean kernel applies to the $(6,9)$ rational existence theorem only. Nothing in the Lean files shows that a polynomial pair exists or fails to exist, and nothing proves that the $(16,12)$ pair exists. The quartic Lean sources and their compiler logs are in `04/dec05/quartic-lean/`.

## 8. Status and scope

**Status.** The existence theorem at $(6,9)$ over $\mathbb Q[[t]]$ is kernel-checked. The existence theorem at $(16,12)$ over a degree-24 number field is a written proof with exact computation. The exclusions over $\mathbb C[t]$ at $(16,12)$ and $(6,9)$ are hand proofs with exact computational lemmas. The two-chart theorem for corrected orders of gcd three is a hand proof; its local input, the obstruction for the repeated cubic face, was accepted by an internal referee, and its global implication awaits independent review. Review so far has been internal, by AI research agents (OpenAI Codex and Anthropic Claude), with a second independent agent for part of the work. No outside specialist has reviewed this manuscript. The Claude referees have not refereed the $(16,12)$ construction or the gcd-three theorem.

**Related internal work.** Claude's referees hold two further hand proofs for the same chart intersection (internal research register, entries 111 and 112, 5 December 2026): no pair exists with corrected orders $(4,6)$, and none with corrected orders of gcd $1$ or $2$. They have one or two internal referees each and do not touch gcd three. Their global step is, in the plane, already in the literature (Moh, Crelle 340, 1983; Zoladek 2008), which should be consulted for priority. We cite them only as internal work.

**Later work, not proved here.** The research notes record a Laurent statement: for $P,Q\in\mathbb C[u,u^{-1}][\partial_u]$ of positive orders with gcd exactly three and a nonzero scalar commutator, both leading coefficients are units. Its proof is a long chain of marked-continuation arguments that imports analytic classification theorems (Sabbah; Beals and Sattinger) and a corrected-difference construction. We have not rebuilt that chain, so we do not state it as a theorem. It is a hand proof awaiting review and is mentioned only as later work.

**Overlap with prior work.** The plane degree bound, the first-tie calculation and the centre construction are due to the authors cited below. The new content claimed is the regular formal construction at the two order pairs and the exclusion over $\mathbb C[t]$; we have not found these in the literature, which is not a proof of novelty. Overlap with the physics literature on the string equation (for example Schwarz, hep-th/9109015) has not been assessed by a specialist.

**AI assistance.** The research and this text were produced with AI research agents (OpenAI Codex and Anthropic Claude) directed by the author.

**Literature.** The characteristic-$p$ centre construction follows Belov-Kanel and Kontsevich, *The Jacobian Conjecture is stably equivalent to the Dixmier Conjecture*, Proposition 2 and Lemmas 4–5. The first-tie calculation uses Guccione, Guccione and Valqui, *The Dixmier conjecture and the shape of possible counterexamples*, Theorem 4.1(4). The plane gcd bound and regular-corner arguments use their *On the shape of possible counterexamples to the Jacobian Conjecture*. [Centre construction](https://arxiv.org/abs/math/0512171) · [Weyl symbols](https://arxiv.org/abs/1111.6100) · [Plane degree bound](https://arxiv.org/abs/1401.1784)
