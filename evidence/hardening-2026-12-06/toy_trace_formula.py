"""Toy control for the determinant (trace) formula for b in Supplement Theorem 2 (item 23).
Algebra A = Q x Q x Q(sqrt 2) x Q[x]/(x^3-2) (a finite etale algebra over Q), acting on itself by multiplication.
T, X = multiplication by elements; a = value of T at the first (Q-rational) point, assumed a simple eigenvalue of T.
Claim:  tr(X adj(aI - T)) / chi'(a) == value of X at that point,  chi = char poly of T.
Prints parameters and PASS.  Exact arithmetic (sympy rationals)."""
import sympy as sp, random
random.seed(7)
x = sp.symbols('x')
def mult_matrix(poly, mod):
    n = sp.degree(mod, x)
    cols = []
    for j in range(n):
        r = sp.rem(sp.expand(poly * x**j), mod, x)
        cols.append([sp.Poly(r, x).coeff_monomial(x**i) for i in range(n)])
    return sp.Matrix(cols).T
mods = [x - 0, x - 0, x**2 - 2, x**3 - 2]    # first two blocks are 1-dim; polynomials below are reduced mod x
# element = tuple of polynomials, one per block
def rnd(): return sp.Integer(random.randint(-9, 9))
T_parts = [rnd(), rnd(), rnd() + rnd()*x, rnd() + rnd()*x + rnd()*x**2]
X_parts = [rnd(), rnd(), rnd() + rnd()*x, rnd() + rnd()*x + rnd()*x**2]
blocks_T = [sp.Matrix([[T_parts[0]]]), sp.Matrix([[T_parts[1]]]), mult_matrix(T_parts[2], mods[2]), mult_matrix(T_parts[3], mods[3])]
blocks_X = [sp.Matrix([[X_parts[0]]]), sp.Matrix([[X_parts[1]]]), mult_matrix(X_parts[2], mods[2]), mult_matrix(X_parts[3], mods[3])]
T = sp.diag(*blocks_T); X = sp.diag(*blocks_X)
a = T_parts[0]
lam = sp.symbols('lam')
chi = (lam*sp.eye(T.shape[0]) - T).det()
simple = sp.diff(chi, lam).subs(lam, a) != 0
print('dimension', T.shape[0], 'a =', a, 'chi simple root at a:', simple)
assert simple, 'random draw gave a non-simple eigenvalue; change seed'
lhs = (X * (a*sp.eye(T.shape[0]) - T).adjugate()).trace() / sp.diff(chi, lam).subs(lam, a)
print('trace formula value', lhs, ' X at the point', X_parts[0])
assert sp.simplify(lhs - X_parts[0]) == 0
print('PASS')
