# Cubic Newton calculation and analytic read-back

Run the exact check from this directory with `python -B check_cubic_convergence.py`. It starts from the rational Lean seed literals. It checks the three commutator identities through raw distance 30 on both continued profiles, including the degree and parity of every computed layer of $V=(Q^2-P^3)/\lambda$. The coefficient and radius calculations below use rational arithmetic. Output

## Indicial calculation

Use the row labels (pair, centered output degree). From the 17 possible rows the following nine give an invertible principal minor, in the specified order:
\[
 (PQ,12),(PV,7),(PQ,10),(PV,5),(PQ,8),(PV,3),(PQ,6),(PV,1),(PQ,4).
\]
The weights are $3,3,5,5,7,7,9,9,11$. Thus the two relations $[P,Q]=\lambda$ and $[P,V]=2Q$ already suffice for the convergence estimate once $V$ has its proved order and leading term. The third relation is an independent physical check. The limiting minor equals $243/17179869184$ in both cases.

The replay also builds the actual nine-column indicial matrix at each seed by ordinary shifted products with its full constant layers, including the low-degree coefficients and the right-hand sides. Each entry before row and column normalization is a polynomial in raw frequency $d$ of degree at most 16 from the two monomial evaluations. Seventeen exact samples therefore determine it. For row $h$ and column $(m,j)$ its degree is at most $k_h-(m-j)$, and the coefficient of that degree is precisely the limiting entry. These identities pass for all 153 entries at each seed. If the degree bound is negative the entry vanishes identically.

The raw selected determinant $\Delta(d)$ has degree 21 and leading coefficient $243/17179869184$. The complete factorizations for the two seeds appear in the receipt. Adding the column primitives multiplies this polynomial by $d^{38}$. Padding the rows to order 11 multiplies it by $d^{40}$. Thus the rank-99 first-order realization has characteristic indicial polynomial $d^{78}\Delta(d)/\mathrm{lc}(\Delta)$, and the slope-zero part has full rank 99. The rank counts the auxiliary primitives and padded equations. The choice $d=5n$ corresponds to $\delta=5z\,d/dz=t\,d/dt$.

For comparison, in the unaugmented three-function system the degree-four, two and zero equations have a singular frozen indicial matrix. The full seven-column $P,Q$ block has rank six over $\mathbb Q(d)$ by the owning determinants. The four high equations of degrees 12,10,8,6 solve for the four partner variations over $\mathbb Q(d)$. In descending ordinary differential order their diagonal multipliers are proportional to $6(d-6)+4j$ for $j=7,5,3,1$, all nonzero over this field. The fractional-power differential part supplies that solution since its high commutator rows vanish. Eliminating these columns leaves rank two, hence a free direction on freezing the equations at distance zero. That computation on its own cannot decide the selected solution's irregularity.

## A numerical lower bound with exact arithmetic

Write $A(d)$ for the actual normalized nine-row matrix. For $d\ge15$ its determinant is $\Delta(d)/d^{21}$. Every coefficient of $\Delta(x+15)$ is positive for both seeds. The minimum of its coefficient ratios to $(x+15)^{21}$ is a positive rational lower bound $L$ for the determinant. For an unnormalized entry $f(d)=\sum c_i d^i$ with degree budget $e=k_h-(m-j)$, the absolute normalized entry is at most $\sum |c_i|15^{i-e}$. Take the maximum $B$ of those bounds. Cofactor expansion then gives $\|A(d)^{-1}\|_\infty\le9!\,B^8/L$ uniformly.

For a row of degree $h$ in the bracket of orders $m,l$, summing $2\binom{i+j}{h}$ over its positive-layer input degrees bounds its normalized quadratic coefficient count. Indeed the absolute size of each input shift is at most its raw input distance, including the raw distance 5 case for the partner. There is no quadratic right-hand term in the nine selected rows. Let $C$ be the product of the maximum coefficient count and the inverse norm bound. Compute the actual normalized coefficient norms $u_1,u_2$ by exact rational forward conversion. For $n\ge 3$ the scalar forcing has ended, so
\[
 u_n\le C\sum_{a=1}^{n-1}u_a u_{n-a}.
\]
For $H=u_1z+u_2z^2$, the solution $G=H+C G^2$ is holomorphic on the disk
\[
 |z|<r_z=\min(1,[8C(1+u_1+u_2)]^{-1}).
\]
Its Taylor coefficients dominate the sequence termwise. The replay prints the exact positive rational $r_z$ for each branch, each exceeding $10^{-25}$. Since $z=t^5$, all coefficient germs converge on $|t|<10^{-5}$. Fixed scalar normalization of the partner leaves the radius unchanged.

## Passing from the augmented system to the three-function variational equations

The positive-radius proof already applies to the actual branch. There is also a slope statement for the linearization of the three differential equations on $a,b,c$ in the main proof. This extra step addresses perturbations of the differential equations without requiring their auxiliary fourth-order constraint as a separate assumption.

Work over the meromorphic germ field $K=\mathbb C(\{z\})$, with holomorphic ring $\mathcal O=\mathbb C\{z\}$ and derivation $\delta=5z\,d/dz$. Use the equivalent three centered first-operator variables, which convert triangularly by Euler derivatives and fixed powers of $t$ to and from the divergence coordinates. Form the differential module generated by their three infinitesimal variations modulo the linearized equations. Write $p,q,W$ for the variations of $P,Q,V$. The variations $q,W$ are differential expressions over $K$ by the fractional-power recursion and the square-minus-cube definition. Thus
\[
 [P,q]+[p,Q]=0,\qquad [P,W]+[p,V]=2q.
\]
Here $p,q$ are self/skew-adjoint of orders at most 4 and 7. This is valid for module-valued variations, equivalently in the square-zero extension of the base differential ring. The fixed top terms and skew symmetry bound $q$: varying the square root gives order at most one, so varying $(PS)_+$ gives order at most seven.

Unlike in the selected nonlinear solution, the upper coefficients of $W$ need to be controlled in this differential module. Its order is at most 16 from the defining product. Write $P=t^{-4}\sum P_i(z)E^i$ and $W=t^{-2}\sum w_j E^j$ in left normal order for $E=t\partial_t$, with $P_6=1$. The $P_i$ are holomorphic by the majorant. For $16\ge j\ge4$ the coefficient of $E^{j+5}$ in $t^6([P,W]+[p,V]-2q)$ is
\[
 (6\delta+4j-12)w_j + \text{a holomorphic linear combination of Euler derivatives of }w_{k>j}.
\]
The $P_5w_j$ contributions cancel, the two shifts contribute $-12$ and $4j$, and $[p,V],q$ have order at most seven. Lower $w_k$ cannot contribute. Descending induction now gives a finite $\delta$-stable $\mathcal O$-span of all $w_j$ for $j\ge4$. Change to centered coefficients by triangular Euler differentiation, then subtract the centered terms of degrees $\ge4$. The discarded high coefficients and all their Euler derivatives are in the same stable span. Self-adjointness leaves a low $W$ of centered degrees 0 and 2.

The same selected nine rows now govern $p,q,W_{\rm low}$ with extra right-hand terms in this stable span. To justify using primitives, one may adjoin $k=m-j$ formal Euler antiderivative variables for each low coefficient $u$: adjoin $k$ independent $K$-vectors in succession with last derivative $u$ and preceding derivatives equal to their successors. This extends the module without imposing a relation on its original vectors. Call the resulting primitives $h$. Padding the nine rows gives a unit analytic matrix times $\delta^{11}h$ equal to holomorphic linear combinations of the lower jets and the stable high span. The unit determinant at zero is the computed principal minor. Consequently the span of the high variables and $\delta^i h$ for $0\le i<11$ is finite over $\mathcal O$ and stable under $\delta$. It contains the original generators, whose highest primitive derivative has order at most eight. Its $K$-span therefore contains their original differential module. Intersecting that module with this lattice gives a full stable lattice there as well: the holomorphic germ ring is a Noetherian discrete valuation ring, and denominators of finitely many basis vectors can be cleared.

Thus the three-function variational module has only slope zero at the selected solution, even though directly freezing its three equations gives rank two. The padded system has rank 99; the argument supplies no minimal-rank count for the original three-function module. The lattice characterization of regular singularity and the slope-zero convention are standard. [Bremer and Sage, regular-singular lattice and slope](https://doi.org/10.1093/imrn/rnw338)
