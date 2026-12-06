# Necessary local types of a meromorphic movable pole

Let $t_*\ne0$ be finite and $x=t-t_*$. Assume the continued coefficients of the two cubic operators are meromorphic near $t_*$, as required in any proposed rational continuation. Use the raw monic partner and $V=(Q^2-P^3)/\lambda$. The three leading ordinary coefficients at $x=0$ are nonzero. This result restricts hypothetical poles, without asserting one exists.

## Every such pole is regular singular for the spectral operators

At a pole define $s$ as the maximum pole order of an ordinary coefficient divided by $m-j$ over the three operators of orders $m=6,9,4$ and all their lower derivative indices $j$. If $s>1$, give $\partial$ weight $s$ and write the maximal faces as $x^{-ms}A_m(x^s\partial)$. The leading terms are nonzero multiples of $y^m$. At weight $(m+l-1)s+1$ the commutator of two faces has coefficient, up to a common sign, $s(m A_m A_l'-l A_m'A_l)$. This follows from the first Leibniz contraction. Derivation in $x$ raises pole order by at most one and the second contraction loses a further $s-1>0$. Subleading terms are lower as well. All right-hand sides are strictly lower: $2Q$ and $3P^2$ have weights at most $9s$ and $12s$. The scalar has weight zero.

Thus the logarithmic derivatives of the three monic-normalized $A_m$ divided by $m$ coincide. At any finite root their multiplicities are proportional to $6,9,4$. Since these integers are coprime, a shared root must have multiplicities at least $6,9,4$ respectively. All three faces are powers of one common monic linear polynomial. The coefficient at derivative order $m-1$ is holomorphic for each operator by the fixed leading monomial and adjoint parity. Its face entry vanishes. Hence the common linear polynomial is $y$ and all three faces are pure powers, contrary to the definition of $s$. We conclude $s\le1$. In particular $a,b,c$ in the divergence coordinates have pole orders at most $2,4,6$. Here “regular singular” describes the linear spectral equations in $t$; it does not assert a Painlevé property for the nonlinear coefficient system.

## The indicial exponents and a finite list of leading coefficients

At Fuchsian weight one, use $e=x\partial$ and the exact lowest layers $T_m=x^{-m}A_m(e)$, where each indicial polynomial has degree $m$. Absorb its nonzero leading scalar to make each monic. The three $T_m$ commute pairwise: a product at shift $-m-l$ is below the smallest possible shift of each right-hand side. In the skew Laurent ring in $x$ with rational coefficients in $e$, put $D=T_9T_4^{-2}=x^{-1}r(e)$. The rational function $r$ has degree one at infinity and is monic there. Every $T_mD^{-m}$ is shift zero and commutes with $D$, hence is a period-one rational function in $e$ and is constant. Consequently
\[
 A_m(e)=\prod_{i=0}^{m-1}r(e-i).
\]

All finite zeros and poles of $r$ lie in one coset $\alpha+\mathbb Z$. Indeed on each coset the total multiplicity of $A_m$ is $m$ times that of $r$, nonnegative. These totals for $r$ sum to one. On a coset of total zero, $A_m$ has no roots and convolution of the divisor of $r$ with $1+X+\cdots+X^{m-1}$ is zero. This forces the finite divisor there to vanish. Choose the smallest support index as zero on the remaining coset. Let $s_k$ be the cumulative divisor multiplicity through index $k$. Since $D^N$ has polynomial indicial coefficient for all sufficiently large $N$ in $\langle4,6,9\rangle$, the length-$N$ window differences $s_k-s_{k-N}$ are nonnegative. Taking a very long window ending at or starting after $k$ proves $0\le s_k\le1$. Therefore $S=\{k:s_k=1\}$ has minimum zero, is cofinite in the nonnegative integers, and is closed under $+4,+6,+9$. The roots of $A_m$ are simple, at the indices $S\setminus(S+m)$ translated by $\alpha$. They occupy exactly one index in each residue class modulo $m$.

Write $g$ for the number of holes of $S$ in $\mathbb N_0$. The sum of its first occupied indices in the $m$ residue classes is $m(m-1)/2+mg$. The subleading ordinary coefficient is holomorphic, so the coefficient of $e^{m-1}$ in the monic indicial polynomial comes just from the falling factorial $(e)_m$, giving sum $m(m-1)/2$. Hence $\alpha=-g$: **every indicial exponent is integral**. All eigenvalues of local spectral monodromy are one; this permits nontrivial unipotent monodromy from logarithms. Coefficient monodromy is a different question.

The semigroup has gaps $1,2,3,5,7,11$ and conductor 12. Enumerate the subsets of these gaps that can be holes and require the three root sets to be invariant under $e\mapsto m-1-e$ by adjoint symmetry. There are 17 closed semimodules and nine symmetric possibilities. For $P$ the explicit monic indicial polynomial is
\[
 (e)_6+\alpha_2(e)_2(e-4)_2+\beta_4 e(e-5)+\gamma_6,
 \qquad (\alpha_2,\beta_4,\gamma_6)=(a_{-2},b_{-4},c_{-6})/t_*^2 .
\]
The complete list of possible triples is
\[
 (0,0,0),\ (-6,-36,-144),\ (-18,-36,0),\ (-24,36,504),\
 (-30,0,0),\ (-36,144,576),\ (-42,0,0),\ (-60,720,0),\ (-84,756,5544).
\]
These are necessary types, with no local existence claim for a nonzero triple. At a nontrivial type, $a$ has a double pole with one of eight quantized leading coefficients. Its subleading coefficient is then fixed by the local trace residue. Exact finite enumeration


## The ordinary type is removable

For the type with no holes, the normalized leading parts are exactly $\partial^m$. Suppose previous integer layers are holomorphic. Subtract a regular self/skew-adjoint operator carrying the prescribed top two ordinary coefficients (a symmetrized leading monomial suffices). At positive distance $r$, the possibly singular terms that remain are in the same nine centered slots. All source terms in the three equations, including lower-layer right-hand terms, are regular. The commutators with the three normalized leading parts therefore have regular outputs. For an operator $x^{r-m}u(e)$, regularity is equivalent to $u(0)=\cdots=u(m-r-1)=0$ when $r<m$. Apply that criterion to the three inputs and to the three commutator outputs of shifts $r-m-l$. For $r=1,\ldots,8$ the exact ranks of the output test matrix are $9,6,6,3,3,1,1,0$. Appending all input regularity tests leaves each rank unchanged. Thus each input is regular. At $r\ge9$ regularity is automatic. Induction excludes every hidden lower-order pole at the ordinary type. Exact matrix test · Receipt

## An intrinsic divisor for meromorphic poles

Near a nonzero point choose $dx=t^{-1/3}dt$ (here $x$ denotes the new normal coordinate). Conjugate the transformed monic $P$ by a local holomorphic unit to kill its order-five term. That term was holomorphic, since the two initial leading coefficients are fixed. Write the resulting operator as $\partial_x^6+u_4(x)\partial_x^4+\cdots$. Its fourth-order coefficient is $u_4=t^{-4/3}a(t)$ plus a holomorphic function. The simple-pole residue of $u_4\,dx$ vanishes by the trace test above, equivalently by $\mathrm{res}_{\partial_x}\widehat P^{1/6}=u_4/6$. At a genuine meromorphic pole its double-pole coefficient in $x$ is $a_{-2}/t_*^2$. All eight remaining possibilities are $-6\nu$, with
\[
 \nu\in\{1,3,4,5,6,7,10,14\}.
\]
On a simply connected regular patch choose $\tau$ by $(\log\tau)_{xx}=u_4/6$. The ambiguity $\exp(Ax+B)$ has no zeros. At such a pole, zero residue gives $\log\tau=\nu\log(x-x_*)+\text{holomorphic}$. Hence $\tau$ extends with a zero of precisely order $\nu$. Conversely a regular point has nonvanishing $\tau$; on a meromorphic continuation through a nonzero point every pole is detected by this local divisor. This supplies an intrinsic diagnostic for the **meromorphic** first-singularity hypothesis, and does not establish that a zero exists for either seed. A coefficient singularity outside the meromorphic category need not satisfy this local divisor model.
