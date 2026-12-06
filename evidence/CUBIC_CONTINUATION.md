# Continuation away from the center of the two cubic germs

Throughout use one of the two recorded self-adjoint/skew-adjoint order-(6,9) pairs on the five-shift branch, with raw partner and fixed $\lambda\ne0$. The local construction supplies a holomorphic germ. Here $z=t^5$ and $\delta=5z\,d/dz$.

## No finite singular determinant in the continued differential system

In the nine centered variables of the selected equations, write the positive parts as $\delta^{m-j}H_{m,j}$. All column weights $m-j$ are at least two. The equations have constant, linear and bilinear terms, and the scalar forcing is a polynomial in $z$. The coefficients of the linear differential terms are constants because the zero-distance layers are constant. Before padding, a bilinear monomial in row weight $k$ has total Euler derivative order at most $k$ and differentiates each of its factors at least twice. After $\delta^{11-k}$ is applied, neither factor can exceed nine derivatives. Thus the coefficients of the order-eleven jets are constant **for every value of all lower jets and at every $z$**. Their determinant is $243/17179869184$. The selected equations give the explicit polynomial system
\[
 \delta^{11}H=L(\delta^{\le10}H)+B(\delta^{\le9}H,\delta^{\le9}H)+F(z)
\]
for a constant linear map $L$, constant bilinear map $B$ and polynomial $F$. The sign and factors of those maps are determined by the nine rows and inversion of this constant matrix. The additional physical relations continue by the identity theorem. This strengthens invertibility only at the initial jet.

On a finite path to $z_*\ne0$ the companion system is holomorphic at every finite state. If a solution tends along a radial segment to its first finite Taylor boundary point, boundedness of the full state gives a bounded derivative, a unique limit and holomorphic continuation there. In fact even a bounded subsequence approaching that point suffices: a uniform local existence disk at bounded states permits continuation across the endpoint. Consequently a genuinely singular radial boundary point must send the companion state out of all bounded sets. There is no finite jet discriminant on this chart. Compactification can put such a singularity at infinity in the dependent variables. Existence of a finite singularity requires the separate exterior rescaling argument.

## Local residue tests for a rational meromorphic continuation

At a nonzero finite $t_*$ suppose all coefficients of both operators continue meromorphically on a full neighborhood. Choose a local cube root $\beta=t^{1/3}$, a sixth root of the leading coefficient of $P$. Take the unique monic-in-its-leading-term Laurent pseudodifferential root $L^6=P$, with leading term $\beta\partial$. Its coefficients are meromorphic there, since the descending recursion divides only by $6\beta^5$. The map $Y\mapsto\sum_{i=0}^{5}L^iYL^{5-i}$ is injective on operators of bounded-above order, by its leading coefficient. Thus from $[Q,P]=-\lambda$ one obtains $[Q,L]=-(\lambda/6)L^{-5}$ and
\[
 L^k=-\frac6{\lambda(k+6)}[Q,L^{k+6}]\quad (k\ne-6).
\]
For integer $k$, the coefficient of $\partial^{-1}$ of a pseudodifferential commutator is a total derivative of meromorphic functions. For monomials $f\partial^i,g\partial^j$ a residue can only occur at $\ell=i+j+1\ge0$. Its coefficient is $\binom i\ell(fg^{(\ell)}-(-1)^\ell gf^{(\ell)})$ by binomial reflection. For $\ell>0$ the expression in parentheses is the derivative of $\sum_{u=0}^{\ell-1}(-1)^u f^{(u)}g^{(\ell-1-u)}$; for $\ell=0$ it vanishes. At each residue only finitely many pairs of orders enter. In particular every one-form $\mathrm{res}_\partial(L^k)dt$ above has zero period around $t_*$. Nonzero period obstructs a single-valued meromorphic continuation of the pair. This is a necessary test; absence of periods alone supplies no meromorphic extension.

Let $j$ be the highest ordinary coefficient index of $P$ with a pole and suppose the higher coefficients are holomorphic. For $j=4,2,0$ put $k=5-j$. In $\mathrm{res}_\partial L^k$, dependence on $p_j=[\partial^j]P$ is exactly $(k/6)\beta^{k-6}p_j$ modulo holomorphic terms. Indeed a perturbation of $P$ beginning at order $j$ changes $L$ first at order $j-5$ with coefficient $\Delta p_j/(6\beta^5)$. It changes $L^k$ first at order $j+k-6=-1$, with coefficient $k\beta^{k-1}\Delta p_j/(6\beta^5)$. Replace all coefficients through $j$ by holomorphic coefficients (for example zero) to apply this comparison with no smallness assumption. In the divergence coordinates $a,b,c$ the first singular function in that order therefore satisfies
\[
 \operatorname{Res}_{t_*}\,t^{-(j+1)/3}f(t)\,dt=0,\qquad
 (j,f)=(4,a),(2,b),(0,c),
\]
where the earlier functions must be holomorphic. In particular this first pole cannot be simple. For a double pole $f=A(t-t_*)^{-2}+B(t-t_*)^{-1}+O(1)$ the stronger constraint is $B=(j+1)A/(3t_*)$. These tests allow higher-order poles satisfying the residue relation.

The five-shift symmetry carries any finite nonzero singularity into a five-point orbit in the $t$ plane. Conjugation supplies the reflected orbit for these rational germs. A rational continuation is single-valued meromorphic on the sphere, including infinity. Nontrivial analytic continuation of a coefficient around a loop rules it out. Trivial local monodromy around one pole does not establish rationality. No such nontrivial coefficient monodromy is measured here.


## Stronger checked consequences

The finite-pole classification quantizes the leading poles and produces a local zero divisor that detects every meromorphic pole. The infinity expansion and finite ramification test exclude global algebraic continuation of the entire coefficient tuple. The all-index tail majorant gives a rigorous lower bound on the first singular distance. The later exterior rescaling proof forces an actual finite boundary singularity and classifies any isolated finite-sheeted one as a pole.
