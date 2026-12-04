"""Continue the two symmetric endpoints using corrections at multiples of five."""

from functools import cache
import sympy as sp
from sympy.polys.rings import ring
from check_cubic_double import falling, indices, matrix, term


def continuation(shape, limit=30, infinity=False, keep=False):
    eta, c = ((sp.Rational(-3,2),0) if shape=="gapped" else
              (sp.Rational(1,2),sp.Rational(-1,4)))
    R,z=ring("z",sp.QQ)
    gap=6 if shape=="gapped" else 2
    P={0:lambda n:R(falling(n,4)*(n-eta)*(n-eta-gap))}
    V={0:lambda n:R(falling(n,2)*(n-eta)*
                    ((sp.Rational(n,2)+c) if gap==2 else (n-eta-4)/2))}
    scalar=None
    condition=R.zero
    saved={}
    @cache
    def inner(k,n):
        return sum((P[i](n+j-2)*V[j](n)-V[j](n+i-4)*P[i](n)
                    for i in P for j in [k-i] if j in V),R.zero)
    def dot(row, values):
        return sum((w*R.domain.convert(q) for q,w in zip(row,values) if q and w),R.zero)
    for r in range(5,limit+1,5):
        M=matrix(r,shape,eta,c,True)
        if r==10:
            M=M.row_join(-sp.ones(15,1))
        rhs=[-sum((P[i](n+r-i-6)*inner(r-i,n)-inner(r-i,n+i-4)*P[i](n)
                   for i in P if i<=r),R.zero) for n in range(15)]
        cols=list(M.rref()[1]); rows=list(M[:,cols].T.rref()[1])
        free=[j for j in range(M.cols) if j not in cols]
        values=[R.zero]*M.cols
        if r==5:
            assert len(free)==2
            values[free[0]],values[free[1]]=(R.zero,R.one) if infinity else (R.one,z)
        else:
            assert not free,(r,free)
        residual=[x-dot(M.row(n),values) for n,x in enumerate(rhs)]
        inv=M[rows,cols].inv()
        for j,row in zip(cols,inv.tolist()):
            values[j]=dot(row,[residual[n] for n in rows])
        defects=[x-dot(M.row(n),values) for n,x in enumerate(rhs)]
        for f in defects:
            if f:
                condition=f.monic() if not condition else condition.gcd(f).monic()
        if r==10:
            scalar=values.pop()
        saved[r]=values.copy()
        if not keep:
            print(shape,r,"scalar",sp.factor(scalar.as_expr()) if r==10 else "",
                  "conditions",sp.factor(condition.as_expr()),flush=True)
        if condition and (condition.is_ground or (scalar and not scalar%condition)):
            break
        def evaluator(coeffs, degrees, shift):
            @cache
            def value(n):
                return dot([term(n,j,shift,True) for j in degrees],coeffs)
            return value
        pd,vd=indices(r-4,4,True),indices(r-2,2,True)
        P[r]=evaluator(values[:len(pd)],pd,r-4)
        V[r]=evaluator(values[len(pd):],vd,r-2)
        inner.cache_clear()
    return scalar,condition,saved


if __name__=="__main__":
    for shape in ("consecutive","gapped"):
        continuation(shape)
        continuation(shape,infinity=True)
