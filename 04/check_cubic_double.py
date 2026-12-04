"""Euler-shift matrices for normalized order-six/order-four double commutators."""

import sympy as sp
from functools import cache
from sympy.polys.matrices import DomainMatrix


def falling(n, degree):
    return sp.prod(n - i for i in range(degree))


def indices(shift, max_order, symmetric):
    return [j for j in range(max(0,-shift), max_order+1) if not symmetric or j%2==0]


def term(n,j,shift,symmetric):
    if symmetric:
        return falling(n,j//2)*falling(n+j//2+shift,j//2)
    return falling(n,j)


def matrix(r, shape, eta, c=0, symmetric=False):
    def A(n):
        gap = 2 if shape == "consecutive" else 6
        return falling(n, 4)*(n-eta)*(n-eta-gap)

    def H(n):
        if shape == "consecutive":
            return falling(n, 2)*(n-eta)*(n/2+c)
        return falling(n, 2)*(n-eta)*(n-eta-4)/2

    def bracket(f, s, g, u):
        return lambda n: f(n+u)*g(n)-g(n+s)*f(n)

    J = bracket(A, -4, H, -2)
    cols = []
    for j in indices(r-4,4,symmetric):
        f = lambda n: term(n, j, r-4,symmetric)
        inner = bracket(f, r-4, H, -2)
        left = bracket(A, -4, inner, r-6)
        right = bracket(f, r-4, J, -6)
        cols.append([left(n)+right(n) for n in map(sp.Integer, range(15))])
    for j in indices(r-2,2,symmetric):
        h = lambda n: term(n, j, r-2,symmetric)
        inner = bracket(A, -4, h, r-2)
        outer = bracket(A, -4, inner, r-6)
        cols.append([outer(n) for n in map(sp.Integer, range(15))])
    return sp.Matrix(cols).T


@cache
def row_data(r, shape, eta, c=0,symmetric=False):
    m = matrix(r, shape, eta, c,symmetric)
    cols = list(m.rref()[1])
    rows = list(m[:, cols].T.rref()[1])
    free = [i for i in range(m.cols) if i not in cols]
    return m, cols, rows, free, m[rows, cols].inv()


def polynomial_rows(shape, eta, c=0, limit=10,symmetric=False):
    """Eliminate all linear pivots; use exact polynomials for every free entry."""
    from sympy.polys.rings import ring
    names = [f"u{r}_{j}" for r in range(1,limit+1)
             for j in range(len(row_data(r,shape,eta,c,symmetric)[3]))]
    R, *variables = ring(",".join(names), sp.QQ)
    free_vars = iter(variables)
    scalar = R.domain.convert
    def dot(coeff, vals):
        return sum((v*scalar(c) for c,v in zip(coeff,vals) if c and v),R.zero)
    gap = 2 if shape == "consecutive" else 6
    P = {0:lambda n:R(scalar(falling(n,4)*(n-eta)*(n-eta-gap)))}
    def initial(n):
        n=sp.Integer(n)
        return R(scalar(falling(n,2)*(n-eta)*(n/2+c if gap==2 else (n-eta-4)/2)))
    V = {0:initial}
    @cache
    def inner(k,n):
        return sum((P[i](n+j-2)*V[j](n)-V[j](n+i-4)*P[i](n)
                   for i in range(k+1) for j in [k-i] if i in P and j in V), R.zero)
    for r in range(1,limit+1):
        m,cols,rows,free,inverse=row_data(r,shape,eta,c,symmetric)
        rhs=[]
        for n in range(15):
            s=sum((P[i](n+r-i-6)*inner(r-i,n)-inner(r-i,n+i-4)*P[i](n)
                   for i in range(r) if i in P), R.zero)
            rhs.append((2 if r==10 else 0)-s)
        v=[R.zero]*m.cols
        for j in free:
            v[j]=next(free_vars)
        rhs=[u-dot(m.row(n),v) for n,u in enumerate(rhs)]
        for j,co in zip(cols,inverse.tolist()):
            v[j]=dot(co,[rhs[i] for i in rows])
        residuals=[u-dot([m[n,j] for j in cols],[v[j] for j in cols]) for n,u in enumerate(rhs)]
        yield r,R,residuals
        def evaluator(coeffs,degrees,shift):
            @cache
            def value(n):
                return dot([term(n,j,shift,symmetric) for j in degrees],coeffs)
            return value
        pdeg=indices(r-4,4,symmetric)
        P[r]=evaluator(v[:len(pdeg)],pdeg,r-4)
        V[r]=evaluator(v[len(pdeg):],indices(r-2,2,symmetric),r-2)
        inner.cache_clear()


def multipliers(R, weight, start=0):
    if weight == 0:
        yield R.one
        return
    for index in range(start, len(R.gens)):
        variable = R.gens[index]
        degree = int(str(variable).split("_")[0][1:])
        if degree <= weight:
            for suffix in multipliers(R, weight-degree, index):
                yield variable*suffix


def scalar_certificate(shape, eta, c=0,symmetric=False):
    """Build a rational polynomial-ideal certificate with all nonpivots free."""
    consequences = []
    for k, R, residuals in polynomial_rows(shape, eta, c,symmetric=symmetric):
        for f in residuals:
            if f:
                consequences.extend(m*f for m in multipliers(R,10-k))
    monomials = sorted({mon for f in consequences for mon in f})
    assert monomials[0] == (0,)*len(R.gens)
    coefficients = DomainMatrix.from_Matrix(sp.Matrix([
        [sp.Rational(f.get(mon,0)) for mon in monomials] for f in consequences
    ])).to_field()
    positive = coefficients.extract(range(coefficients.shape[0]),range(1,coefficients.shape[1]))
    ranks = positive.rank(), coefficients.rank()
    if ranks[1] > ranks[0]:
        for v in positive.transpose().nullspace().to_Matrix().tolist():
            identity = sum((p*R.domain.convert(q) for p,q in zip(consequences,v) if q),R.zero)
            if identity:
                assert identity.is_ground
                return ranks, True
        raise AssertionError("rank certificate had no witness")
    return ranks, False


if __name__ == "__main__":
    for shape, eta, c, expected in [
        ("consecutive", sp.Rational(1, 3), 0, (24, 25)),
        ("gapped", sp.Rational(1, 3), 0, (16, 17)),
    ]:
        ranks, contradiction = scalar_certificate(shape, eta, c)
        assert contradiction and ranks == expected
        print(shape, eta, "proved unrestricted lower-coefficient exclusion", ranks)
