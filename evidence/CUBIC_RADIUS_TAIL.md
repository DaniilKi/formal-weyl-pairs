# Larger certified disks for the two cubic germs

The consecutive coefficients are holomorphic for $|t|<5173/10000$ and the gapped coefficients for $|t|<1033/2000$. This improves the original $10^{-5}$ lower bound. No value of a Taylor coefficient was extrapolated to establish these disks. The proof extends the exact all-index recurrence in the first convergence proof. Replay · Cutoff-32 receipt

Let $d=5n$. As before $u_n$ is the largest absolute coefficient of the nine centered inputs in layer $d$ after dividing slot $(m,j)$ by $d^{m-j}$. The selected matrix is the raw indicial matrix conjugated by the powers of $d$ from the row and column weights. The replay calculates the first $N=32$ positive layers by the original selected nine equations. It verifies all three physical polynomial identities at every new layer and checks the first six layers against the independent three-distance construction.

For all $n>N$ retain extra factors of the split input indices. In a bilinear term of raw input distances $5i$ and $5j$, their unscaled coefficients contribute $(5i)^{m-p}(5j)^{l-q}$ times $u_i u_j$. Both exponents are at least two. The two absolute shifts are bounded by their respective raw distances. All remaining factors in output degree $h$ are bounded by the total raw distance $d$ to the needed power. After row normalization the contribution is bounded by
\[
 2\binom{p+q}{h}\left(\frac{ij}{(i+j)^2}\right)^2 u_i u_j .
\]
Sum the binomial factors by row to obtain vector $b$. There are no quadratic right-hand terms in the nine selected rows.

Write $A(d)$ for the normalized matrix, $\Delta(d)$ for the degree-21 raw determinant, $\Omega(d)=d^8\Delta(d)$ and $K(d)=\Omega(d)A(d)^{-1}$. These are polynomials of degrees at most 29: entry $(i,h)$ of $K$ is the raw adjugate entry times $d^{8+k_h-w_i}$, with nonnegative exponent. The row/column degree bound gives adjugate degree at most $21-k_h+w_i$. The replay reconstructs all polynomials and verifies the matrix identity at 57 fresh integers. After multiplying the identity by $d^{11}$ its polynomial degree is at most 56, from the raw entry budgets (or 11 plus the row-corrected degree 29). Thus these checks certify the identity. More explicitly a term $d^{11-k_h+w_j}M_{hj}K_{ji}$ has degree at most $11+29=40$ by the certified bound $\deg M_{hj}\le k_h-w_j$.

Put $d_0=5(N+1)$. Every coefficient of $\Omega(d_0+x)$ is positive. Taking the maximum, over output slots and Taylor degrees in $x$, of the ratio of $\sum_h b_h|[x^v]K_{ih}(d_0+x)|$ to $[x^v]\Omega(d_0+x)$ therefore gives a uniform rational $C$ such that
\[
 u_n\le C\sum_{i+j=n}\left(\frac{ij}{(i+j)^2}\right)^2u_i u_j,\qquad n>N.
\]
This bound uses all rows with their own nonlinear forcing counts; the first majorant used a single large bound for every cofactor.

For a proposed $t$-radius $r$ put $R=r^5$, $a_i\ge u_iR^i$ for $i\le N$, rounding the $a_i$ **upward** to dyadic rationals for efficiency. In the weighted sum of the unknown tail, two unknown terms cost at most $D=C/16$. A known term $i\le N$ paired with an unknown $j>N$ has $ij/(i+j)^2\le i(N+1)/(i+N+1)^2$. Thus the linear and constant bounds are
\[
 L=2C\sum_{i\le N}a_i\left(\frac{i(N+1)}{(i+N+1)^2}\right)^2,\qquad
 E=C\sum_{\substack{i,j\le N\\i+j>N}}a_i a_j\left(\frac{ij}{(i+j)^2}\right)^2 .
\]
Each partial tail sum is bounded by $E+L T+D T^2$ in terms of the preceding partial sum $T$. Therefore $L<1$ and $4DE<(1-L)^2$ give a finite bound by the smaller positive fixed point, starting from tail zero. The radius assertions follow by exact comparisons on the recorded rational values. Undoing the polynomial normalization of each slot preserves convergence on the open disk.

At cutoff 20 this first gave $4291/10000$ and $2143/5000$. Increasing to 32 gives the stated values. Run `python -B check_cubic_radius_tail.py --cutoff 32` in the owning directory. Further cutoff increases or sharper norms may improve the certificate; failure of this sufficient inequality gives no upper bound on the actual radius.
