# Referee verdict on the repeated cubic face

**Holds over characteristic zero in the stated regular, integral-order source algebra.** If the \(3j-i\) leading symbols are scalar multiples of \(f^2,f^3\), with \(f=\xi(t^3\xi-\rho)^2\) and \(\rho\ne0\), neither the Weyl commutator nor the Poisson bracket is a nonzero scalar. I checked the quantum coordinate homomorphism, both completions, the critical equation and the translated second-breakpoint contradiction. I get the same local conclusion for coprime positive powers \(f^p,f^q\). The argument requires discrete integer powers of the new \(\eta\), equivalently half-integer powers of \(E\). Membership for roots of a rational symbol in intermediate calculations does not confer regularity on those roots. No global statement about which shapes encounter this face enters this verdict. Compare [the construction worker's proof](quantum-local-proof.md) and the [independent exact replay](check_microlocal.py).

## Coordinate homomorphism and its filtrations

Use the regular target \(B=K[[b]]((\eta^{-1}))\) with the star product for \(E=\eta^2/2,\ [E,b]=1\). Enlarge constants if necessary. Explicitly, moving \(\eta^j\) past \(b^i\) gives terms
\[
 \binom{i}{l}j(j-2)\cdots(j-2l+2)b^{i-l}\eta^{j-2l},\qquad 0\le l\le i .
\]
For a power series coefficient the analogous derivative sum is finite at each \(\eta\)-order. This includes negative odd \(j\), the genuinely negative half-integral \(E\)-orders.

Put \(x=b+\rho,\ t'=\eta^{-1}\) and \(D'=\eta^3\star x=x\eta^3+3\eta\). Then \([D',t']=1,\ (t')^3D'=x\), and \(D'^{-1}=x^{-1}\eta^{-3}\) in left order. The last identity holds on both sides by reversal of the factors; \(x\) is a unit in \(K[[b]]\). For example, the \(\eta^{-2l}\) coefficient of \(D'\star D'^{-1}\), \(l\ge1\), is proportional to \((3)_{l,2}-3(1)_{l-1,2}=0\), where \((j)_{l,2}\) is the descending product above. Odd powers such as \(\eta^3\) do not obey the usual finite integer-power Leibniz truncation in \(E\); the cancellation uses that infinite expansion.

The top target term of \(t^iD^j\) is \(x^j\eta^{3j-i}\) for every \(j\in\mathbb Z\). At a fixed lower cutoff \(H\), \(3j-i\ge H\) and the source bound \(j\le J\) force \(H/3\le j\le J,\ 0\le i\le3J-H\). Thus Taylor sums and the negative-order tail map coefficientwise. For multiplicativity, on finite pieces \([D',a(t')]=a'(t')\) follows from \([D',t']=1\); for negative \(D'\) powers the generalized Leibniz identity follows by multiplying by \(D'\) and recursion. Each further contraction from \(t^iD^j\) and \(t^kD^l\) lowers \(3(j+l)-i-k\) by two, so the formal identity passes to each cutoff. The Laurent polynomials in \(x\) on a top face have independent powers even after expansion at \(b=0\). Consequently the stated top face maps exactly to the corresponding power of \(h(b)\eta^3,\ h=x b^2\), with no hidden cancellation. At \(\rho=0\), \(D'^{-1}\) would have a coefficient \(b^{-1}\); that case is outside the theorem.

## The first breakpoint, including the equality case

Let \(S=p+q\). At slope \(2/3\), the two vertices \((2p,3p),(2q,3q)\) have zero weight; the bracket loses \(2m-1>0\), so a scalar forces a positive-weight monomial there. The largest crossing \(m>2/3\) exists: only finitely many exponents have positive weight at \(2/3\) and can challenge either top vertex. Exponents on each leading face at the crossing have \(\eta\)-degree at least one since \(\delta=3m-2>0\). The critical bound \(S\delta-(2m-1)=0\) occurs at \(m=(2S-1)/(3S-2)\), already reduced. Its denominator exceeds \(3\max(p,q)-1\). A tie has denominator at most that latter number, since the other \(\eta\)-exponent is an integer at least one and strictly below its original vertex. This handles the case in which a Poisson bracket of two positive-degree faces could otherwise be scalar. A negative bound is impossible; a positive bound forces commuting top faces.

The weighted Euler derivative and the Hamiltonian derivative of the first face are independent over the rational field: their determinant is a nonzero multiple of the positive weight times the face. Hence the homogeneous ratio \(Q_L^p/P_L^q\) is constant. Positive-weight faces here are polynomials. Unique factorization and coprimality give a common polynomial \(F\) after normalization. Its highest monomial is \(Ab^2\eta^3\); at least one other monomial is present. For a term of \(\eta\)-degree 2 or 1 the required \(b\)-exponents are respectively \(2-m\) and \(2-2m\), nonnegative integers. The only slopes are \(m=1,2\).

At either of those integer slopes set \(z=b^m\eta,\ F=b^{-\delta}\phi(z)\). The larger completion of descending integer weights permits \(b^{-d}g(z),\ g\in K(z)\) at each degree \(d\). Multiplication is associative by the commuting symbol derivations \(\partial_E,\partial_b\); each fixed weight receives finitely many contractions and pairs of source weights because \(2m-1>0\). The regular algebra embeds degreewise (each face finite). We may divide by the face here, rather than in \(B\). A root \(\Lambda^p=P\) with face \(F\) is obtained by correcting successive weights using leading multiplier \(pF^{p-1}\), nonzero in the field. The same leading multiplier gives \([Q,\Lambda]=(c/p)\Lambda^{1-p}\). In both shapes \(\phi\) has at least one simple root: for \(m=2\) it is the nonzero root of \(z^2(Az+B)\); for \(m=1\) either zero or a nonzero quadratic root is simple. A commuting leading coefficient at degree \(d\) has \(g'/g=(d/\delta)\phi'/\phi\), so that root forces \(d/\delta\) integral. Subtract the full matching power of \(\Lambda\). Degrees decrease discretely.

Critical degree is \(2m-1-p\delta\). Substitution \(g=N/\phi^p\) in the homogeneous bracket gives
\[
 N'-a(\phi'/\phi)N=Cz,\qquad a=(2m-1)/\delta,\quad C=-c/(p\delta)\ne0.
\]
In particular the factor \(z\) is retained from the transformed Poisson bivector. A rational solution cannot have a finite pole: at a root of \(\phi\) the highest pole coefficient has multiplier \(-l-a\mu\ne0\) for pole order \(l\), and elsewhere only the derivative can have that pole. For \(m=2,\ a=3/4,\ \phi=z^2(Az+B)\). Zero must be a double zero of \(N\) (the putative linear term has multiplier \(1-2a\ne0\)); the other root is also a zero. The degree at infinity is instead forced to be two, since \(3a=9/4\) is not integral. For \(m=1,\ a=1\), the derivative \((N/\phi)'=C/(Az^2+Bz+C_1)\) cannot have a nonzero residue. The only surviving case is a repeated nonzero root \(\gamma\), giving \(F=A\eta(b\eta-\gamma)^2\). Its first-edge ODE genuinely has a rational solution.

## Translation and the second breakpoint

For \(T=\exp(\operatorname{ad}(\gamma\eta))\), a separate calculation via the formal test exponential gives
\[
 T(e^{vb}\eta^j)
 =e^{vb}\exp\!\big(\gamma(\sqrt{\eta^2+2v}-\eta)\big)\eta^j ,
 \qquad \sqrt{\eta^2+2v}=\eta+v/\eta-v^2/(2\eta^3)+\cdots .
\]
This is a generating function in \(v\); the unbounded-order operator \(\exp(\gamma\eta)\) is not introduced as an element of \(B\). The identity follows because \(\eta\star e^{vb}=e^{vb}\sqrt{\eta^2+2v}\) while \(e^{vb}\star\eta=e^{vb}\eta\). In the exponentiated difference, \(n\) factors of total \(v\)-degree \(d\) contribute \(\eta^{n-2d}\), with \(1\le n\le d\). Acting on \(b^i\eta^j\) their output is proportional to \(b^{i-d}\eta^{j+n-2d}\), \(d\le i\). Therefore all terms are regular. A fixed output \(\eta\)-order sees finitely many input orders, contraction counts, and derivatives of each formal coefficient. The negative and odd values of \(j\) introduce no exceptional case. \(T_{-\gamma}\) is the inverse by the order-convergent exponential of a derivation.

The weight change is \(mn-(2m-1)d\). For \(m>1\) every nonidentity term strictly lowers weight. For \(m=1\) the unchanged-weight terms have \(n=d\), giving precisely \(b\mapsto b+\gamma\eta^{-1}\) on each *polynomial face*. A useful quantum correction is exact on the left-normal representative:
\[
 T(b^2\eta^3-2\gamma b\eta^2+\gamma^2\eta)=b^2\eta^3-\gamma .
\]
The constant is invisible at the leading face but would be lost by treating the change as ordinary substitution everywhere. For \(P\) and \(Q\) with the repeated face, lower-weight terms cannot return to that face, and the two leading faces at slope one now contain only their vertex. The highest \(\eta\)-order coefficient is unchanged because every nonidentity contribution lowers ordinary \(\eta\)-order. Slopes above one retain their pretranslation leading faces, which were monomials by maximality of the first breakpoint. A hypothetical regular pair after translation must still have a breakpoint above \(2/3\), and the preceding argument again forces its largest breakpoint to be 1 or 2. Neither is possible. The Poisson case uses the same weight argument with the Hamiltonian translation.

**A genuine failure of a stronger continuity claim.** At slope one the exponential on a general rational face \(z^{-1}\) would have terms \((-\gamma)^n z^{-n-1}\), all at the same weight. The weight completion used to build \(\Lambda\) does not sum this series. The proof translates the original regular pair in \(B\), not \(\Lambda\) or any rational \(g(z)\). Arbitrary finer Puiseux lattices in \(\eta\) would also require rechecking the crossing denominators. Neither extension is needed.

## Exact singular quantum near miss

Keep \(h=b^2(b+\rho)\) but allow the punctured coefficient field \(K((b^{1/3}))\) after extending constants. Choose \(w=((b+\rho)/b)^{1/3}\), set \(a=2h^{2/3},\ L=aE,\ M=w/(2\rho)\). In the rational parameter \(w\) one has \(b=\rho/(w^3-1)\) and precisely \(L=-(2\rho/3)\partial_w\); hence \([M,L]=1/3\). Define
\[
 P=L^3,\qquad Q=L^{9/2}+M L^{-2}.
\]
The square root is legitimate in the punctured half-order algebra with chosen leading coefficient; \(L^{9/2}\) commutes with \(L^3\) and \([Q,P]=1\) exactly. The top \(\eta\)-terms are \(h^2\eta^6,h^3\eta^9\). But the \(\eta^{-4}\) coefficient of \(Q\) is
\[
 4M/a^2=1/\big(2\rho\,b^3(b+\rho)\big).
\]
The \(L^{9/2}\) half-integer \(E\)-order expansion uses only odd \(\eta\)-orders, so it cannot cancel this third-order pole. This exhibits the same transformed top data and scalar equation when the specific regularity hypothesis is removed.

The independent replay checks inverse coefficients through 26 levels, the Weyl relation, the generating-function translation on products and its inverse, the transformed squared/cubed faces, 151 coprime ratios as controls for the equality-slope arithmetic, ranks \(3/4\) at \(m=2\), both residue controls at \(m=1\), and the rational parametrization of the singular exact mate. The unbounded claims follow from the proof. No global classification, formal-assistant check or historical priority determination is implied.

