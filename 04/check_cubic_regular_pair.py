"""Independent differential-product check of the seeds and successive formal lifts."""

from math import comb, factorial
import sympy as sp
from check_cubic_double import falling, term
from check_cubic_symmetric import continuation
from check_cubic_all_orders import interaction, seed


def add(target, key, value):
    target[key] = target.get(key, 0) + value
    if not target[key]:
        del target[key]


def append_shift(operator, shift, polynomial, degree):
    # Newton interpolation in falling factorials converts directly to t^i d^j.
    values = [polynomial(sp.Integer(n)) for n in range(degree+1)]
    for j in range(degree+1):
        coefficient = values[0]/factorial(j)
        if coefficient:
            assert shift+j >= 0
            add(operator, (shift+j,j), coefficient)
        values = [b-a for a,b in zip(values,values[1:])]


def bracket(left, right, max_shift):
    result = {}
    for f,g,sgn in [(left,right,1),(right,left,-1)]:
        for (i,j),c in f.items():
            for (k,l),d in g.items():
                if i-j+k-l > max_shift:
                    continue
                for h in range(min(j,k)+1):
                    add(result,(i+k-h,j+l-h),sgn*c*d*comb(j,h)*falling(k,h))
    return result


def initial(shape):
    scalar, conditions, entries = continuation(shape,20,keep=True)
    assert not conditions
    scalar = scalar.as_expr().subs("z",0)/2
    eta,gap = ((sp.S.Half,2) if shape=="consecutive" else (-3*sp.S.Half,6))
    P,V = {},{}
    append_shift(P,-4,lambda x:falling(x,4)*(x-eta)*(x-eta-gap),6)
    H=lambda x:falling(x,2)*(x-eta)*(x/2-sp.S.One/4 if gap==2 else (x-eta-4)/2)
    append_shift(V,-2,H,4)
    for r,co in entries.items():
        vals=[f.as_expr().subs("z",0) for f in co]
        for op,shift,coeffs in [(P,r-4,vals[:3]),(V,r-2,vals[3:])]:
            append_shift(op,shift,lambda x:sum(v*term(x,2*i,shift,True)
                                                for i,v in enumerate(coeffs)),2*(len(coeffs)-1))
    Q={key:v/2 for key,v in bracket(P,V,14).items()}
    assert bracket(P,Q,10)=={(0,0):scalar}
    assert max(j for i,j in P)==6 and P[2,6]==1
    assert max(j for i,j in Q)==9 and Q[3,9]==1
    assert scalar==(-351 if gap==2 else -6831)*sp.S.One/56
    return P,Q,scalar


def answer_row(operator, shift):
    terms=[(j,c) for (i,j),c in operator.items() if i-j==shift]
    return sp.Matrix([sum(c*falling(sp.Rational(y-1-shift,2),j) for j,c in terms)
                      for y in range(7)])


def verify_lifts(shape, through=45):
    P,Q,scalar=initial(shape)
    fixed_p,fixed_q=seed(shape)
    for R in range(25,through+1,5):
        r=R-10
        def block(s,k):
            return interaction(s,k,fixed_p,fixed_q)
        first=block(r,0)[:6,:].row_join(sp.zeros(6,6))
        second=block(r,5)[:6,:].row_join(block(r+5,0)[:6,:6])
        system=first.col_join(second).row_join(sp.zeros(12,6))
        last=block(r,10).row_join(block(r+5,5)[:,:6]).row_join(block(R,0)[:,:6])
        residual=bracket(P,Q,R-10)
        rhs=sp.zeros(12,1).col_join(-answer_row(residual,R-10))
        correction=system.col_join(last).inv(method="DM")*rhs
        for s,coords in [(r,list(correction[:7])),
                         (r+5,list(correction[7:13])+[0]),
                         (R,list(correction[13:])+[0])]:
            for op,shift,coeffs,degrees in [(P,s-4,coords[:3],(0,2,4)),
                                            (Q,s-6,coords[3:],(1,3,5,7))]:
                append_shift(op,shift,lambda x:sum(v*(2*x+1+shift)**j
                                             for j,v in zip(degrees,coeffs)),max(degrees))
        assert bracket(P,Q,R-10)=={(0,0):scalar}
    print(shape,"verified by differential products through distance",through,
          "with scalar",scalar)
    return P,Q,scalar


if __name__=="__main__":
    for shape in ("consecutive","gapped"):
        verify_lifts(shape)
