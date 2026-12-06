# The two rational (6,9) seeds

**Analytic update.** Both seed pairs have positive Taylor radius, with certified lower bounds of 0.5173 and 0.5165 respectively and optimal nonnegative Gevrey exponent zero. Convergence proof and Euler system · Sharper certified radii · Transcendence of at least one coefficient in each member

For the consecutive and gapped seeds the weighted right inverse below gives, for every scalar Taylor coefficient series of either operator,

\[
 |f_N|\le C A^N(N!)^{12/5}.
\]

The older bound on this same construction was 15. The norm here is the usual complex absolute value on the rational coefficients. The estimate permits zero Taylor radius. Owning induction and original estimate

## Exact three-distance inverse

Use distances in multiples of five, with the shifts of the two operators equal to distance minus 4 and minus 6. On monomials the two shifted products give the output polynomial

\[
 f(X+u)g(X)-g(X+s)f(X)
\]

for input shifts \(s,u\). Starting directly with the rational Horner polynomials in the Lean seed, the replay checks both initial brackets through distance 20, with scalars \(-351/56,-6831/56\). In the centered variable \(y=2X+1+s+u\), the inputs of centered degrees \(p,q\) give the product difference

\[
 (y+u)^p(y-s)^q-(y-u)^p(y+s)^q.
\]

The allowed positive-distance degrees are \(p=0,2,4\) and \(q=1,3,5,7\). At the first repair distance \(r=15+5z\), allow seven directions, then the first six directions at \(r+5,r+10\). Let \(L(r)\) be their actual \(21\times19\) response matrix at all seven nodes \(y=0,\ldots,6\) at all three distances. Its entries come from the fixed seed distances 0,5,10. Let \(M(r)\) retain the first six nodes of each of the first two blocks and all seven of the last. Let \(V_{ij}=i^{2j}\) for \(0\le i,j\le6\). The replay constructs \(H(r)\in\mathbb Q[r]^{19\times7}\) and \(d(r)=\det M(r)\), and checks by polynomial multiplication

\[
 L(r)H(r)=d(r)\begin{pmatrix}0\\0\\V\end{pmatrix}.
\]

Both zero blocks have seven rows. A polynomial residual \(\sum b_h y^h\) at the last distance is therefore removed by \(-H(r)b/d(r)\), where \(h\) runs over the seven even exponents. This preserves the entire two earlier rows of shift polynomials. Every positive-distance output is even of degree at most 12, so seven nodes determine it. No product of two new corrections enters by \(r+10\) since \(2r>r+10\). Higher corrections begin at increasing distances. The limits have finite differential order and regular coefficients since a shift going to positive infinity contributes only increasing powers of \(t\). Division of the partner by its seed scalar gives the unit bracket. The leading coefficients before division are exactly \(t^2,t^3\).

The four determinant degrees are 30, zero polynomial, zero polynomial, 77 for both seeds. For the two nonzero determinants, every coefficient after translating \(r\mapsto r+15\) is nonnegative, with positive constant term. The interpolation bounds are 45,51,96,141 from the column bounds nine for first-operator columns and six for partner columns. The adjugate interpolation bound is 135. The final 147 identities per seed are checked as identities over \(\mathbb Q[r]\), independently of the bound used to reconstruct their candidate left factors. Replay

## Lean realization over the rationals

The all-index minors also imply uniqueness for each three-layer prefix within this symmetric five-shift branch. The characteristic-zero argument and the first exact modular extension obstructions use the actual reduced Taylor coefficients. Prefix rigidity and denominator certificates

The combined theorem takes the exact three-block inverse condition as input. For each seed it produces two finite-order operators on rational formal series. The induction retains the shift layers of raw distances 0, 5, 10. The normal expansions and limit theorem prove the action on arbitrary formal inputs. The unscaled leading coefficients are exactly t² and t³. After division by the seed scalar the second leading coefficient is −56t³/351 on the consecutive branch and −56t³/6831 on the gapped branch. The commutator sends every input f to f.

The final theorem instantiates the inverse for both shapes. Its only parameter is the choice of seed. For the explicit inverse the exported variable is the raw repair distance minus 15. Removing common polynomial factors leaves denominators of degrees 18 and 22. Their constant terms are positive and all other coefficients nonnegative. The matrix bridge uses this on all repair stages. Reproducible arithmetic and compiler status · Current checkpoint

## Size of a repair

For the column of \(H\) multiplying \(y^h\), the largest polynomial degree is exactly \(84+h\), for \(h=0,2,\ldots,12\). The tighter **row-dependent** bounds actually used below are

\[
 \deg H_{c,h}\le 77+h+b_c,\qquad
 b_c=5-p\ \text{in a first-operator direction},\quad
 b_c=8-q\ \text{in a partner direction}.
\]

These inequalities include all 19 directions and are tested directly on the polynomial entries. Since \(d\) has degree 77 and no zeros on the progression, its division costs at most \(C n^{h+b_c}\) in entry \((c,h)\) for \(r=5(n-2),\ n\ge5\).

Let \(A_n=\max_c |U_{n,c}|/n^{b_c}\) for the repair at target \(5n\). Before that repair, each factor at a positive distance comes from the seed or from a preceding repair at index \(i<n\), at one of its three distances \(5i,5(i-1),5(i-2)\). There is no term using distance zero in the residual at \(5n\), since no earlier repair has supplied a coefficient there. A coefficient of \(y^h\) in the displayed product of two centered basis terms is bounded by \(C n^{p+q-h}\) for \(h\le p+q\), and is zero otherwise. Both shifts have size \(O(n)\).

For two earlier repairs \(i,j\) supplying first-operator and partner terms, respectively, their contribution to \(A_n\) is at most

\[
 C n^{p+q}i^{5-p}j^{8-q} A_iA_j
 \le C n^{12}\min(i,j) A_iA_j .
\]

Indeed both exponents \(5-p,8-q\) are at least one, and the total degree is 13. For a single repair and one fixed seed component, assign the seed the index of its positive distance divided by five, an integer at most 4. The same estimate gives \(C n^{12}A_i\), up to a fixed seed constant. Only a bounded number of single-repair indices can enter. Seed-only terms end at \(n=8\).

## Closing the factorial estimate

Write \(l=n-4\). The quadratic indices have \(n\le i+j\le n+4\). Thus \(a=i-4,b=j-4\) are positive and \(l-4\le a+b\le l\). At a fixed sum \(L=a+b\),

\[
 \sum_{a,b\ge1,\ a+b=L}(4+\min(a,b))(a!b!)^{12}
 \le C ((L-1)!)^{12}.
\]

At the two endpoints the factorial product is \((L-1)!\). In the interior the ratio to \((L-1)!\) is \(L/\binom{L}{a}\le 2/(L-1)\). There are at most \(L\) terms, with weights at most \(L+4\). At most five such diagonals enter the bound for \(A_n\), with bounded multiplicity per pair from the three placement choices.

Induct on \(A_n\le\epsilon B^{l}(l!)^{12}\). Since \(n/l\) is bounded, the quadratic sum costs at most \(K\epsilon^2 B^l(l!)^{12}\). The single-repair sum costs at most \(K\epsilon B^{l-1}(l!)^{12}\), since \(i<n\). First choose \(\epsilon>0\) small enough for the quadratic sum; then choose \(B\ge1\) large enough for the linear sum and the finitely many initial values. This proves the estimate.

A coefficient at distance \(5s\) receives at most three repairs, at indices \(s,s+1,s+2\). Conversion to the falling-factorial basis of differential monomials costs a fixed polynomial in \(s\). The Taylor exponent of a derivative coefficient differs from \(5s\) by a bounded integer. Using \((s!)^5\le (5s)!\) and absorbing fixed polynomial factors into the exponential gives the claimed exponent \(12/5\).

## Convergence and individual polynomiality

In the normalization before scalar division the exact pair also satisfies

\[
 Q=(P^{3/2})_+,\qquad P=(Q^{2/3})_+ .
\]

The first identity is in the owning proof. For the reverse, take the unique formal pseudodifferential cube root of \(Q\) with top term \(t\partial^3\), and square it. Every coefficient needed for its differential part uses only finitely many derivatives and divisions by \(3t^2\) in the root recursion. The chosen root has character 3 for the rotation by a primitive fifth root, since its leading term has that character, \(Q\) has character 4, and the normalized root is unique. The differential part of its square therefore has character 1, just as \(P\) does. Its bracket with \(Q\) has order at most seven because the omitted tail has order at most minus one. A nonzero difference from \(P\), of order \(j<6\), would have a top coefficient satisfying \(9t^3 w'-3j t^2w=0\). Integral Laurent order forces \(j=0\) or 3; the leading shifts \(0,-2\) both miss character 1. This proves the reverse identity.

Consequently the minimum Taylor radius among coefficients of \(P\) equals that for \(Q\). Each direction of recovery uses finitely many derivatives, products and divisions by powers of \(t\); regularity removes the pole at zero. The same formulas preserve Laurent polynomials. A polynomial member of either seed pair would force both to be polynomial, which the existing polynomial obstruction excludes. Thus each member has a nonpolynomial coefficient. The subsequent analytic test proves positive radius and Gevrey exponent zero. The exterior rescaling proof also shows that the common radius is finite. Its exact value remains undetermined. Forward recovery · Polynomial obstruction
