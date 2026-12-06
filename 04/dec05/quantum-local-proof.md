# The repeated-root cubic face has no regular quantum continuation

**Theorem (characteristic zero).** In the ring of left-normal pseudodifferential symbols \(\sum_{j\le J}a_j(t)D^j\) with \(a_j\in K[[t]]\), give \(t^iD^j\) weight \(3j-i\). Suppose the top faces of \(P,Q\) are nonzero scalar multiples of \(f^2,f^3\), where

$$ f=\xi(t^3\xi-\rho)^2,\qquad \rho\ne0.$$

Then \([Q,P]\) cannot be a nonzero scalar. The same conclusion holds for the Poisson bracket. Higher coefficients of the global leading polynomial and every lower quantum coefficient are free. This closes the specified local face over every global shape on which it occurs. The argument also works for coprime positive powers \(f^p,f^q\), as detailed below.

## 1. Quantize the angular coordinate

Extend scalars to an algebraic closure. Use a new formal coordinate \(b\) at the nonzero double root and a momentum \(\eta\) with \([\eta^2/2,b]=1\). More precisely, use the usual pseudodifferential algebra in half-integer powers of \(E=\eta^2/2\), with coefficients in \(K[[b]]\). For left symbols its product is

$$ U\star V=\sum_{l\ge0}\frac1{l!}(\eta^{-1}\partial_\eta)^l U\,\partial_b^l V.$$

The substitution

$$t=\eta^{-1},\qquad D=\eta^3(b+\rho)$$

is an exact homomorphism of the original completed algebra. Indeed \([\eta,b]=\eta^{-1}\), hence \([D,t]=1\), and \(t^3D=b+\rho\) exactly in the displayed operator order. The factor \(b+\rho\) is invertible at zero, so all negative powers of \(D\) have expansions regular in \(b\). A term \(t^iD^j\) has highest \(\eta\)-order \(3j-i\), with coefficient \((b+\rho)^j\). For every order cutoff only finitely many original monomials can contribute above it, since \(j\le J,\ i\ge0\). This proves the continuity and legitimizes the substitutions in infinite Taylor and negative-momentum tails. The classical calculation uses the same substitution and \(\{E,b\}=1\).

After rescaling, the top \(\eta\)-terms of the images are the square and cube of

$$h(b)\eta^3,\qquad h(b)=(b+\rho)b^2.$$

It therefore suffices to rule out regular symbols with this common angular leading order three and vanishing order two in the half-order algebra. Only the valuation and the nonzero leading coefficient of \(h\) are used below.

## 2. The only possible first slopes

Give \(b^i\eta^j\) weight \(mj-i\). For \(m>1/2\), a single contraction lowers weight by \(2m-1>0\). The bracket at the sum of leading weights minus \(2m-1\) is the Poisson bracket with bivector \(\eta^{-1}\partial_\eta\wedge\partial_b\). All faces are finite. At \(m=2/3\) the vertices \((4,6),(6,9)\) have weight zero. A scalar forces some monomial to have positive weight there. Take the largest crossing \(m>2/3\) with the original vertices. Its weights are \(2\delta,3\delta\), where \(\delta=3m-2>0\).

The bound on the bracket is \(5\delta-(2m-1)=13m-9\). Equality would require \(m=9/13\). Every crossing with positive weight has denominator at most eight: the tied exponent is at least one and the top exponent at most nine. Thus equality is impossible. A negative bound cannot reach the scalar. At a positive bound the faces Poisson commute. The weight Euler derivation and the Hamiltonian derivation are independent on a positive-weight nonconstant face (their determinant is a nonzero multiple of its Euler derivative). Applying them to \(Q_m^2/P_m^3\) makes this ratio constant. Unique factorization gives polynomial faces \(F^2,F^3\), after the leading constants are matched.

The polynomial \(F\) contains \(A b^2\eta^3\), with \(A\ne0\), and at least one other monomial. Its positive weight excludes \(j\le0\). At \(j=2\), its \(b\)-exponent must be \(2-m\); at \(j=1\), it must be \(2-2m\). Nonnegative integrality gives just \(m=1,2\). Set \(z=b^m\eta\) and \(F=b^{-\delta}\phi(z)\).

| \(m\) | \(\delta\) | Angular polynomial |
|---|---|---|
| 2 | 4 | \(z^2(Az+B)\), \(B\ne0\) |
| 1 | 1 | \(z(Az^2+Bz+C)\), \((B,C)\ne(0,0)\) |

Each nonmonomial \(\phi\) has a simple root. This also holds when the quadratic factor in the second line has a double nonzero root, since then zero is simple.

## 3. The quantum mate equation at these slopes

Use the weight completion with components \(b^{-d}g(z)\), \(g\in K(z)\), integral \(d\) bounded above. At each weight the star product is a finite sum since contractions drop \(2m-1\). The leading product is commutative. Divide successive errors by \(2F\) to build the square root \(\Lambda^2=P\) with face \(F\). It and its inverse exist in this completion. From the scalar bracket follows \([Q,\Lambda]=(c/2)\Lambda^{-1}\), \(c=[Q,P]\). In the quantum case this follows by injectivity of the anticommutator with \(\Lambda\), whose leading multiplier is \(2F\).

For homogeneous components the principal bracket is

$$\{b^{-d}g,b^{-e}k\}
 = b^{2m-1-d-e}\frac{dgk'-eg'k}{z}.$$

Put \(d_*=2m-1-2\delta\). Above \(d_*\) the leading coefficient \(g\) of the current remainder of \(Q\) satisfies \(g'/g=(d/\delta)\phi'/\phi\). The simple root makes \(d/\delta\) integral; subtract the matching constant power of \(\Lambda\). Finitely many such subtractions reach \(d_*\), where the homogeneous equation has right side \((c/2)\phi^{-1}\). Substituting \(g=N\phi^{-2}\) gives

$$N'-a\frac{\phi'}{\phi}N=C_0z,\qquad
 a=\frac{2m-1}{\delta},\quad C_0=-\frac{c}{2\delta}\ne0. \tag{1}$$

Any rational \(N\) solving (1) is polynomial. A pole of order \(l>0\) at a root of multiplicity \(\mu\) has nonzero leading multiplier \(-l-a\mu\); away from those roots the derivative pole cannot cancel.

At \(m=2\), \(a=3/4\). At zero, \(N\) must vanish to order at least two: the pole term rules out a nonzero constant and the coefficient \(1-2a\ne0\) rules out order one. At the nonzero root \(-B/A\), \(N\) must vanish too. Thus \(\deg N\ge3\). At infinity the multiplier of its leading term in (1) is \(\deg N-9/4\ne0\), so \(\deg N=2\). Contradiction.

At \(m=1\), \(a=1\). Equation (1) becomes

$$ (N/\phi)'=C_0/(Az^2+Bz+C).$$

Distinct roots of the denominator give nonzero residues. A repeated root is necessary, and the nonmonomial face forces it to be a nonzero \(\gamma\). Thus \(F=A\eta(b\eta-\gamma)^2\). This case really passes (1), because the reciprocal of a nonzero multiple of \((z-\gamma)^2\) has a rational primitive.

## 4. The surviving face translates away in the quantum algebra

Apply \(T=\exp(\operatorname{ad}(\gamma\eta))\). This is a well-defined automorphism of the half-order algebra: the commutator lowers integer \(\eta\)-order by at least one, with regular \(b\)-coefficients. Its inverse uses \(-\gamma\). It fixes \(\eta\) and sends \(b\) exactly to \(b+\gamma\eta^{-1}\). At every slope \(m>1\) its nonidentity part has strictly lower weight, since one commutator costs at least \(m-1\) in net weight. At \(m=1\) its induced action on each finite leading face is ordinary substitution \(b\mapsto b+\gamma\eta^{-1}\). Indeed the leading Hamiltonian derivation is \(\gamma\eta^{-1}\partial_b\), locally nilpotent on these polynomial faces; terms with at least two contractions have smaller weight.

This sends \(F=A\eta(b\eta-\gamma)^2\) to the monomial \(A b^2\eta^3\). The square and cube both become monomials. The \(\eta\)-leading coefficients stay fixed, and there are no face ties at any \(m\ge1\): there were none above the original largest tie 1, where the automorphism preserves faces. The transformed pair still has scalar bracket and the original top vanishing orders. Section 2 now demands a largest tie at either 1 or 2. This contradiction proves the theorem. The Hamiltonian translation proves the classical assertion as well.

**Further local consequence.** The same face is impossible for all coprime positive powers \(p,q\). With \(S=p+q\), the zero-bound slope is \((2S-1)/(3S-2)\), in lowest terms since \(3(2S-1)-2(3S-2)=1\). Its denominator exceeds \(3\max(p,q)-1\), the maximum crossing denominator. Euler and unique factorization give \(F^p,F^q\); recursively take \(\Lambda^p=P\). Injectivity of the sum \(\sum_{i=0}^{p-1}\Lambda^i X\Lambda^{p-1-i}\) gives \([Q,\Lambda]=(c/p)\Lambda^{1-p}\). The critical weight becomes \(d_*=2m-1-p\delta\); substitution \(g=N\phi^{-p}\) gives precisely (1) with \(C_0=-c/(p\delta)\). The two slopes and the translating automorphism are unchanged. This assertion concerns this specific cubic face.

## 5. A genuine global leading shape and a sharp pole for a quantum control

For an explicit polynomial passing the global primitive and endpoint tests use

$$h(x)=x^6(1-x^3)^2,\qquad r=x(x^3-1),\qquad 3hr'-h'r=3h.$$

Any two of the three double roots can be marked and sent to the two required chart endpoints by an affine change, with the corresponding rescaling of the primitive. They meet the endpoint divisibilities for the square and cube. At the sixfold root the regular coordinate \(s=x/(1-x^3)^{1/3}\) satisfies \(h(s')^3=s^6\), so a common leading cubic \(s^6D_s^3\) pulls back to the specified global \(hD_x^3\). This is an example at the level of the global necessary leading conditions. The local obstruction in Sections 1–4 applies independently of the other roots.

There is also an **exact quantum control** when poles in the mate are allowed. Write \(t=s\); set \(y=t^2D,\ C=y-t^{-1},\ F=C^2y\). Direct composition gives

$$[y,C]=1,\qquad
F=t^6D^3+(6t^5-2t^3)D^2+(6t^4-3t^2+1)D.$$

Thus \(F\) is a regular polynomial operator with the specified cubic face for \(\rho=1\). Since \([C^{-1},F]=1\),

$$P=F^2,\qquad Q=F^3+\tfrac12 C^{-1}F^{-1}$$

satisfy \([Q,P]=1\) exactly in the meromorphic pseudodifferential ring. The correction starts in \(D^{-4}\) with coefficient \(1/(2t^8)\); it has strictly smaller slope-three weight than the face of \(Q\) (its weight is \(-4\), also obtained by taking the inverses of the two leading faces). Its expansion at \(D=\infty\) is meromorphic in \(t\).

**How far can the pole be delayed?** Fix \(P=F^2\) and the differential part \(Q_+=F^3\). Let \(L=F^{1/3}\) have leading term \(t^2D\). From the \(D^2\) coefficient of \(L^3\) its constant term is \(-2/(3t)\). Subtract the commuting term \(\tfrac12L^{-4}\) from \(Q\). The correction becomes \(\tfrac12(C^{-1}-L^{-1})F^{-1}\). Using \(C^{-1}-L^{-1}=C^{-1}(L-C)L^{-1}\), it starts in \(D^{-5}\) with coefficient \(1/(6t^{11})\).

This is the sharp first failure for this fixed differential part. Any two mates differ by a series of constant powers of \(L\) over \(K((t))\): expand in left powers of \(L\) and use the highest commutator coefficient with \(L^6\) to make each coefficient constant successively. A difference preserving the differential part has only negative powers. To be regular through \(D^{-3}\) the coefficients of \(L^{-1},L^{-2},L^{-3}\) must vanish in succession, because their leading terms have poles \(t^{-2},t^{-4},t^{-6}\). Regularity at \(D^{-4}\) then uniquely forces the subtraction just given. At \(D^{-5}\) the remaining freedom adds only \(c_5t^{-10}\), so the eleventh-order pole persists. The unrestricted obstruction in Sections 1–4 also allows changing \(P\) and the entire differential part of \(Q\).

## 6. Checks, scope and handoff

[Exact replay](check_quantum69.py) verifies the angular Weyl relation, multiplication before and after translation, and simultaneous removal of the leading powers. Independent elimination of the untranslatable faces at \(2/3<m<1\) tests the five possible slopes \(5/7,3/4,4/5,5/6,6/7\) directly in the coefficients of \(P,Q\). All eight individual nonzero-coefficient saturations give the unit ideal. The script also checks the slope-two mate obstruction, the repeated-root slope-one positive control, the global polynomial primitive, and the fixed-prefix pole.

The [corpus-A edge classification](../corpus-A/EDGE_PROOF.md) leaves this cubic as the crossing candidate at angular degree three under its stated local-reduction hypotheses. The [formal construction](../../../conjecture-E/agent3/GCD_THREE_REGULAR_PAIR.md) has top coefficients \(t^2,t^3\), hence the common top polynomial there has a **simple** root. Its [two formal seeds](../formal/CURRENT.md) do not furnish continuations at the sixfold root treated here. The [referee's gcd-two result](../referee/GCD_TWO.md) concerns a different corrected order gcd; the half-order angular change and its translating step are needed here.

**Endpoint.** The assigned regular quantum continuation is excluded by a characteristic-zero hand proof, with exact algebraic controls. The distinct global-gcd-three and corners assignments own the step of proving every admissible global pair must encounter this face, or eliminating alternate chains. Human specialist review and proof-assistant verification of this new obstruction remain outstanding.
