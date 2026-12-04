"""Same-layer minors for arbitrarily large terminal deficits."""
from math import factorial
import sympy as sp
from check_quartic_origin_continuation import correction_matrix, K, DomainMatrix


def determinant(deficit,rank,selected):
    m=correction_matrix(deficit,lambda c:c)
    columns=m[3][:rank]
    rows=[[col.get(m[2][i],K.zero) for col in columns] for i in selected]
    return DomainMatrix(rows,(rank,rank),K).det()


def check():
    z=sp.Symbol('z')
    for residue in range(4):
        rank=6 if residue else 7
        selected=range(7-rank,7)
        first=84+residue
        values=[determinant(first+4*i,rank,selected) for i in range(rank+1)]
        norm=values[0]
        y=sp.S.Zero
        for j in range(rank+1):
            y+=K.to_sympy(values[0]/norm)*sp.prod(z-k for k in range(j))/factorial(j)
            values=[b-a for a,b in zip(values,values[1:])]
        start=(59,59,60,61)[residue]
        expected=sp.prod((3*z+i)/sp.Integer(i) for i in range(start,start+6))
        assert sp.expand(y-expected)==0
        print(first,sp.factor(y,extension=sp.sqrt(6)))
        assert K.to_sympy(determinant(first+4*(rank+1),rank,selected)/norm)==sp.expand(y).subs(z,rank+1)


if __name__=='__main__':
    check()
