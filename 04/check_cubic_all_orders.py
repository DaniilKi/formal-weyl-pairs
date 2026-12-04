"""Exact high-row determinant for the self-adjoint/skew-adjoint (6,9) pair."""

from functools import cache
from math import lcm
import sympy as sp
from check_cubic_double import falling, term
from check_cubic_symmetric import continuation


def seed(shape):
    scalar,cond,entries=continuation(shape,10,keep=True)
    gap,eta=((2,sp.S.Half) if shape=="consecutive" else (6,-3*sp.S.Half))
    P={0:lambda x:falling(x,4)*(x-eta)*(x-eta-gap)}
    V={0:lambda x:falling(x,2)*(x-eta)*
       (x/2-sp.S.One/4 if gap==2 else (x-eta-4)/2)}
    for r in (5,10):
        coeff=[sp.Rational(f.as_expr().subs("z",0)) for f in entries[r]]
        def component(vals,shift):
            return lambda x:sum(v*term(x,2*i,shift,True) for i,v in enumerate(vals))
        P[r]=component(coeff[:3],r-4)
        V[r]=component(coeff[3:],r-2)
    def q(r,x):
        return sum(P[i](x+j-2)*V[j](x)-V[j](x+i-4)*P[i](x)
                   for i in P for j in [r-i] if j in V)/2
    return P, {r:(lambda x,k=r:q(k,x)) for r in (0,5,10)}


def interaction(r, k, P, Q):
    """Map a correction at distance r into row r+k using seed coefficients k."""
    rows=[]
    for y in range(7):
        x=sp.Rational(y+9-r-k,2)
        cols=[]
        for j in (0,2,4):
            F=lambda n:(2*n+1+r-4)**j
            cols.append(F(x+k-6)*Q[k](x)-Q[k](x+r-4)*F(x))
        for j in (1,3,5,7):
            G=lambda n:(2*n+1+r-6)**j
            cols.append(P[k](x+r-6)*G(x)-G(x+k-4)*P[k](x))
        rows.append(cols)
    return sp.Matrix(rows)


def exact_det(matrix):
    """Bareiss elimination after clearing each row's constant denominators."""
    rows=[]
    scale=1
    for row in matrix.tolist():
        d=lcm(*(int(x.q) for x in row))
        rows.append([int(x*d) for x in row])
        scale*=d
    previous=1
    sign=1
    for k in range(len(rows)-1):
        if not rows[k][k]:
            pivot=next((j for j in range(k+1,len(rows)) if rows[j][k]),None)
            if pivot is None:
                return sp.S.Zero
            rows[k],rows[pivot]=rows[pivot],rows[k]
            sign=-sign
        p=rows[k][k]
        for i in range(k+1,len(rows)):
            q=rows[i][k]
            for j in range(k+1,len(rows)):
                rows[i][j], remainder = divmod(p*rows[i][j]-q*rows[k][j], previous)
                assert remainder == 0
        previous=p
    return sp.Rational(sign*rows[-1][-1],scale)


def verify(shape):
    P,Q=seed(shape)
    @cache
    def block(r,k):
        return interaction(r,k,P,Q)
    values=[[],[],[],[]]
    # Degree per F column <=9; degree per G column <=6.
    bounds=(45,51,96,141)
    for n in range(max(bounds)+1):
        r=15+5*n
        M=block(r,0)
        if n<=bounds[0]: values[0].append(exact_det(M[:6,:6]))
        if n<=bounds[1]: values[1].append(exact_det(M))
        M5=block(r+5,0)
        first=M[:6,:].row_join(sp.zeros(6,6))
        second=block(r,5).row_join(M5[:,:6])
        if n<=bounds[2]: values[2].append(exact_det(first.col_join(second)))
        two=first.col_join(second[:6,:]).row_join(sp.zeros(12,6))
        last=block(r,10).row_join(block(r+5,5)[:,:6]).row_join(block(r+10,0)[:,:6])
        values[3].append(exact_det(two.col_join(last)))
    for index,(sequence,bound) in enumerate(zip(values,bounds)):
        assert len(sequence)==bound+1
        coeff=[]
        while sequence:
            coeff.append(sequence[0])
            sequence=[b-a for a,b in zip(sequence,sequence[1:])]
        signs={sp.sign(v) for v in coeff if v}
        print(shape,index,"Newton degree",max((j for j,x in enumerate(coeff) if x),default=-1),
              "signs",signs,flush=True)
        if index in (1,2):
            assert not signs
        else:
            assert coeff[0] and len(signs)==1


if __name__=="__main__":
    for shape in ("consecutive","gapped"):
        verify(shape)
