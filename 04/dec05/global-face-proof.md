# Global leading polynomials at corrected-order gcd three

5 December 2026. Work over ℚ for rational coefficients and over ℂ for geometric existence. The characteristic-zero necessity proof commutes with extension to an algebraic closure. Use the exceptional polynomial charts \([v,u]=1\), \(v\mapsto v+u^{-2}\), corrected coordinates \(x=u^2v,D=u^{-1}\) and ordered marked points \(0,1\). Thus \([D,x]=1\). A pair of positive corrected orders \(3p,3q\) has coprime positive \(p,q\). We normalize the top coefficients to \(h^p,h^q\) by scalar rescaling. All degrees below concern the common polynomial \(h\).

**Global result.** After imposing the necessary ordinary edge equations through their first diagonal crossing, both marked roots must be double. Every other root has multiplicity 1, 2 or 6. Some root has multiplicity 6, and **every** sixfold root requires the exact slope-three face \(A\xi(t^3\xi-\rho)^2\), \(A\rho\ne0\). There is no ceiling on root order or slope in this implication. For the primitive and these multiplicity restrictions, §§3–5 classify all possible counts, give a test for the actual positions, exclude real coefficients up to scalar, and exhibit infinitely many marked witnesses over \(ℚ(\sqrt{-3})\). §6 realizes the faces simultaneously in commuting global operators.

**Consequence using the separate local result.** [QUANTUM69, §§1–4](quantum-local-proof.md) excludes regular quantum continuation of precisely this face for all coprime positive powers. Together the two arguments imply that no exceptional pair of positive corrected orders of gcd three has a nonzero scalar commutator. The [independent local referee](../referee/MICROLOCAL69.md) accepts the quantum and Poisson obstruction on this specific face. The global primitive, tree classification and explicit witnesses below do not use it.

## 1. The global primitive forces a root of multiplicity above three

The top commutator coefficient gives proportional powers by logarithmic differentiation. Write \(a^3=h\). In the formal pseudodifferential algebra over \(ℂ(x,a)\), take the \(3p\)-th root of the first operator with leading term \(aD\). Expanding the second in descending left powers of this root makes its coefficients above exponent \(1-3p\) constant. The derivative of the coefficient at that exponent is a nonzero scalar times \(1/a\), by the leading commutator with the \(3p\)-th power. Multiply a normalized primitive by \(a\) and take normalized field trace. This gives

    r' − (h'/3h)r = 1.                                       (1)

The same equation is the classical clock. A rational solution has no finite pole, since at a putative pole of order \(l>0\) the leading multiplier is \(-l-\operatorname{ord}(h)/3\). At every zero of \(h\), the logarithmic derivative forces \(r\) to vanish. Its zeros are simple, and at any zero of \(r\) of \(h\)-multiplicity \(s\), including zero multiplicity, \((3-s)r'=3\). In particular \(s=3\) is impossible.

The top monomial of \(u^a v^b\) is \(x^bD^{2b-a}\), and its coefficient at the top corrected order cannot cancel against a different monomial of the same \(b\). In both polynomial charts this gives marked multiplicities at least two in \(h\). Thus \(e=\deg r\ge2\), and comparing top powers in (1) gives \(\deg h=3e\). If every root had multiplicity at most two, \(\deg h\le2e\). At least one finite root therefore has multiplicity above three. These primitive facts also follow from [the earlier global-root theorem](../../../claude/a1/t1-globalroots/RESULT.md).

## 2. Every such root forces the precise crossing

Here is the cubic specialization of the [edge criterion and backward recursion](../corpus-A/EDGE_PROOF.md). We supply the unbounded implication for actual operator polygons, including the rational-slope and root-extraction points left conditional in the general census. This step precedes quantum continuation at the crossing.

Translate a root to \(t=0\). The coefficients of the two left symbols, including those in negative powers of \(D\), are regular there. Use weight \(mj-i\) on \(t^i\xi^j\). At a pair of active vertices \((pn,pk),(qn,qk)\) with \(n>k\), start just below the preceding tie, or at arbitrarily large slope for the original \(k=3\). At slope \(n/k>1\) the two vertices have weight zero. If nothing strictly exceeds them the bracket has negative degree, since each contraction loses \(n/k-1>0\). Thus there is a first lower tie \(m>n/k\). Finitely many terms compete since exponent in the momentum is bounded above and positive weight requires positive momentum exponent and bounds the exponent of \(t\). Terms with greater momentum exponent than the previous active vertex fall strictly behind as the slope decreases. The leading weights at the tie are \(p\delta,q\delta\), \(\delta=mk-n>0\).

The scalar bracket requires \((p+q)\delta>m-1\). At equality all leading monomials have positive momentum exponent, so the principal Poisson bracket is divisible by \(\xi\) and cannot be the scalar. At strict inequality that principal bracket must vanish. The weight Euler derivation and the Hamiltonian derivation of the first face annihilate the ratio of the second face to power \(p\) over the first to power \(q\). Their determinant is a nonzero multiple of the positive-weight first face. The ratio is constant. Unique factorization gives common polynomial faces \(f^p,f^q\), up to scalars, with \(f\) of momentum degree \(k\). Its lowest momentum exponent \(j\) satisfies \(1\le j<k\), because there was a tie. Write its lower vertex as \((i,j)\), so \(\delta=mj-i\).

At these steps \(k\le3\). Every nonmonomial angular polynomial \(\phi(z)\) of \(f=t^{-\delta}\phi(t^m\xi)\) has a simple root. It has a root at zero and another root off zero, and total degree at most three. This includes arbitrary intermediate coefficients and the square of a linear factor multiplying \(z\). For rational \(m=u/v\), work with descending weights in the discrete lattice \(v^{-1}ℤ\), and homogeneous coefficients \(t^{-d}g(z)\), \(g\inℂ(z)\), \(z=t^m\xi\). Equivalently allow \(t^{1/v}\). The derivatives on these components follow from \(\partial_\xi z=t^m\) and \(t\partial_t z=mz\). Each contraction drops weight by \(m-1>0\), so completion and inversion are valid coefficient by coefficient.

Take the \(p\)-th root \(L\) of the first operator at the chosen face by division by \(pf^{p-1}\) at each succeeding weight. Its bracket with the second is \([Q,L]=(c/p)L^{1-p}\) for \(c=[Q,P]\), by injectivity of the sum of the \(p\) insertions of an unknown commutator into \(L^p\). Above weight \(d_*=m-1-p\delta\), the homogeneous coefficient of the remainder of \(Q\) satisfies \(g'/g=(d/\delta)\phi'/\phi\). At the simple root this forces \(d/\delta\inℤ\). Subtract a constant multiple of that integral power of the full \(L\). Finitely many subtractions suffice. At \(d_*\) put \(g=N\phi^{-p}\). The principal bracket formula has coefficient \(dgk'-eg'k\) for components of weights \(d,e\) and angular parts \(g,k\), respectively. After scalar rescaling this gives

    N' − a(φ'/φ)N = 1,                 a=(m−1)/δ>0.            (2)

A finite pole is impossible by its leading multiplier. The polynomial \(N\) vanishes at every root of \(\phi\), hence has degree \(d\ge2\). Comparison at infinity gives \(d=ka\). At zero, \((1-aj)N'(0)=1\), so a lower vertex with \(i=j\) is impossible. The same calculation applies to classical symbols using the ordinary product and Poisson bracket.

If \(i>j\) the strictly lower angular degree \(j\) must in turn reach a crossing, by the same tie argument. Degree one admits no tie. At a crossing \(i<j\), the identity \(\delta=mj-i\) implies \(aj<1\), hence \(dj<k\). This rules out a crossing for \(k=2\) as well. Consequently a cubic must cross immediately. Now \(dj<3\) forces \(d=2,j=1,i=0\). It follows that \(m=3,n=6\). Since the quadratic \(N\) must vanish at every distinct root of the cubic \(\phi\), and zero is simple in \(\phi\), its other root is double. This is exactly the displayed face. Its first edge equation really passes, for \(\phi=z(z-\rho)^2\) take \(N=-3z(z-\rho)/\rho\).

**Marked chart restriction.** At the endpoint \(x=0\) and any slope \(m>1\), the initial symbol of each physical monomial is \(x^b\xi^{2b-a}\). All ordering corrections lose positive weight and distinct physical monomials have distinct initial monomials. Thus every term of a leading face in that chart obeys \(j\le2i\). At a sixfold crossing the face of the first operator has a nonzero pure term \(\xi^p\), violating the cone. Translate the second physical chart to make the other endpoint its origin. Neither endpoint can be sixfold. The only remaining marked multiplicity is two.

## 3. Exact classification of counts and positions

Let \(A,B,C,W\) count, respectively, the distinct zeros of \(r\) of \(h\)-multiplicity 0, 1, 2 and 6. The first group consists of zeros of the primitive numerator alone. The complete answer for freely positioned roots over \(ℂ\), with both marks double, is

    A,B,C,W ≥ 0 integers,    C ≥ 2,    W ≥ 1,
    3A+2B+C=3W,             e=A+B+C+W ≤ 3W+1.                 (3)

More precisely, these are necessary and sufficient for (1) and the listed multiplicities. Fix any two of the double-root vertices as ordered marks.

Indeed \(F=r^3/h\), rescaled to \(F(\infty)=1\), has logarithmic derivative \(3/r\). Its ordered zero and pole partitions are \((3^A,2^B,1^C)\) and \((3^W)\). Its local mapping degree at infinity is \(e-1\), giving (3). Conversely the partitions have gcd one. [Pakovich–Zvonkin, Theorems 2.24 and 3.1](https://www.labri.fr/perso/zvonkin/Research/wt.pdf) give a weighted plane tree and monic polynomials with these partitions whose difference has degree \(3W-e+1\). The logarithmic derivative of their quotient has exactly \(e\) finite simple poles and vanishes to order \(e\) at infinity. Thus its numerator over the squarefree pole product is a nonzero constant. Set \(r=3F/F'\), recover \(h\) up to a scalar from \(r^3/F\), and move the two chosen vertices to 0 and 1 by an affine change. The tree also parametrizes the possible positions up to affine equivalence via the embedded dessins, with the two marks distinguished. The correspondence and this use of the primitive go back to the [earlier global-root analysis](../../../claude/a1/t1-globalroots/RESULT.md). The specialization (3) uses the new restriction on the permissible vertices.

**Fixed positions.** Write the monic candidate as \(h=B_1 C_1^2 S^6\), with squarefree, mutually coprime factors ordered by multiplicity. Equation (1) is a linear polynomial identity with unknown \(r\) of degree \(e=\deg h/3\). Its solution is unique since any homogeneous solution is proportional to \(h^{1/3}\), which is nonrational at a double root. An equivalent test asks for a monic squarefree polynomial \(A_1\), coprime to the three factors, of degree \(A=e-\deg(B_1C_1S)\), such that

    deg(A₁³ B₁² C₁ − S³) = 3W−e+1.

Necessity follows from the value and local degree at infinity of \(F=A_1^3 B_1^2 C_1/S^3\). Sufficiency follows by the same logarithmic derivative proof. A quick preliminary filter is \(S\mid 3S''B_1C_1+S'(B_1'C_1+2B_1C_1')\). At a sixfold root the residue of \(dx/h^{1/3}\) must vanish, which gives precisely this congruence. It imposes only the residues there.

**Possible degrees.** For fixed \(W\), every integer \(2W+2\le e\le3W+1\) occurs and \(\deg h=3e\). Indeed \(3(e-2W)=B+2C\ge4\), and the upper bound is (3). Start with \((A,B,C)=(W-1,0,3)\). Splitting a positive charge 3 into 2 and 1 raises \(e\) by one, up to \(W-1\) times. In particular the degrees are 12 and all multiples of three from 18 onward. All one-sixfold cases have degree 12. With its sixfold root at \(a\), the single pole and full order at infinity give \(F=1-c/(x-a)^3\). The endpoint conditions force

    3a²−3a+1=0,   c=(−a)³,   h=(x−a)⁶ ((x−a)³−c)².

These are exactly two monic polynomials in the marked coordinate. They are complex conjugates.

## 4. A real-field obstruction in every degree

No monic solution with both real marked points can have real coefficients. Indeed uniqueness in (1) would give real \(r\) and the normalized real map \(F\). Take the dessin over the closed negative real ray from zero to infinity in the target, away from the third value 1. Conjugation acts by an orientation-reversing involution of its weighted bipartite plane tree. To see the induced cyclic order, collapse the consecutive parallel edges bounding the digons into one weighted edge. The unique nondigon face contains the distinguished point at infinity. This construction commutes with conjugation. Our two real double roots give two fixed black leaves of weight one.

The unique tree path between those leaves is fixed pointwise on vertices. At every interior path vertex the two path edges are fixed. An involution reversing a cyclic order fixes at most two edges when valence exceeds two. All other incident edges therefore come in equal-weight pairs. Traverse the path from its first black leaf with edge weight one. At the next white vertex the total weight is three, so the outgoing path edge has even weight and must have weight two. At the next black vertex an arriving weight two permits only an outgoing weight one since the total weight is at most three. Induction shows that the last black leaf must receive weight two. This contradicts its weight one. The proof even gives at most one real double root for such a real normalized map with this passport.

Consequently every number field of definition of a monic marked solution is totally imaginary and has even degree. This bound is attained in §5. An unmarked polynomial can have rational coefficients, as \(x^6(x^3-1)^2\) illustrates. The ordered real marks carry substantive arithmetic information.

## 5. Explicit marked controls at every sixfold count

For each \(W\ge1\) let \(T_W\) be the Chebyshev polynomial of the first kind and put

    R = (−1 + √−3 T_W(2x−1))/2,
    h = R⁶(R³−1)²/(R')³,          r = R(R³−1)/R'.

Both expressions are polynomial over \(ℚ(\sqrt{-3})\). The \(W-1\) finite critical points of \(R\) are simple and their values are nonreal cube roots of 1. At 0 and 1 its derivative is nonzero and its values are also cube roots of 1. These facts follow directly from \(T_W(\cos \theta)=\cos(W\theta)\) and the endpoint limits. Thus the \(W\) zeros of \(R\) are simple and give sixfold roots, the critical points give simple roots of \(h\), and the remaining \(W+2\) zeros above the cube roots of 1 give double roots including both marks. The passport is \((A,B,C,W)=(0,W-1,W+2,W)\), with \(e=3W+1\). Logarithmically differentiating \(F=1-R^{-3}=r^3/h\) proves (1). After making \(h\) monic its coefficient field is exactly the stated quadratic field by §4.

## 6. Simultaneous global realization of the required faces

Fix *any* marked \(h\) of §3. The faces can actually occur simultaneously on a single global operator, so requiring the same global coefficients at the different crossings adds no restriction at this stage. Put \(M=x(x-1)\) and introduce the differential operators

    L₂=D²M,        L₁=D⁻¹L₂=DM,        L₃=D⁻¹L₂².

They belong to the exceptional intersection. Indeed \(L_2=v(x-1)\) becomes \(D^2(x+1)x=v(x+1)\) in the translated chart, while \(D^{-1}=u\) is present in both charts. Their respective top coefficients are \(M,M,M^2\). Start with \(G=(h/M^2)L_3\). Its order-two coefficient is \(4(h/M^2)MM'\) by the product rule. Add a polynomial multiple of \(L_2\) so the order-two coefficient is exactly \(2h/S^3\). This is possible globally because both polynomials are divisible by \(M\). Finally add a polynomial multiple of \(L_1\) to set the order-one coefficient to \(h/S^6\) modulo \(S\). Here \(M\) is invertible modulo \(S\), since no sixfold root is marked.

At each root \(\beta\) of \(S\), put \(t=x-\beta\), \(U=(h/S^6)(\beta)\) and \(s=S'(\beta)\). The three top monomials of \(G\) at slope three are precisely

    U ξ (s³t³ξ+1)²,        Us ≠ 0.

Every lower-order term has weight at most zero. At any simple or double root the constructed order-two coefficient vanishes to at least the multiplicity of that root, so no tie to the leading cubic is forced or occurs at slopes above one. The powers \(G^p,G^q\) realize the common leading polynomial and all the crossing faces simultaneously in the two-chart ring. Their commutator equals zero. This supplies a global compatibility control even when a scalar continuation is impossible.

## Dependencies and scope

**Corrected-order arithmetic for actual unit pairs.** Combine the local continuation with §2 and the [earlier gcd-one and gcd-two exclusions and order floor](../referee/GCD_TWO.md). Neither coordinate can have order six or nine. Fix a coordinate of such an order and subtract matching powers from its mate whenever the mate order is divisible by that coordinate order. The bracket is preserved and the mate order decreases strictly, remaining positive by the exceptional order floor. The resulting gcd is a proper divisor, hence at most three for either six or nine. This contradicts the three exclusions. Together with the earlier order-four and prime exclusions, both coordinates must have order at least eight, with at least one of order twelve or larger. Indeed the only remaining values below twelve are eight and ten. Those have gcd two together, and cancellation at equal orders produces a strictly smaller mate. These are bounds from these three gcd arguments alone.

The [source archive](../corpus-A/archives/Pakovich-Zvonkin-weighted-trees.pdf) contains the original weighted-tree theorem. The [coverage crosswalk](../referee/COVERAGE.md), [gcd-two referee proof](../referee/GCD_TWO.md), and [edge census](../corpus-A/EDGE_PROOF.md) distinguish corrected orders from ordinary local differential orders. An earlier [reduced-weight exclusion](../../../conjecture-E/agent3/EXCEPTIONAL_WEIGHT_CORNERS.md#no-reduced-weight-gcd-three-at-any-index) uses a different descent with an outside corner theorem, and assumes nondividing weights. No such descent is used here. Our consequence draws on the continuation proof linked above and makes no priority claim. The elementary global and arithmetic arguments are hand proofs, with a bounded independent computational replay in [check_global.py](check_global.py).
