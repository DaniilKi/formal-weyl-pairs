"""The last input in every nonresonant single-root trace, from its upper face."""
import gzip
import re
from fractions import Fraction
from math import factorial
from pathlib import Path
from flint import fmpq
from check_quartic_uniform_delay import projection, context, trunk

def binomial(a,n):
    from math import prod
    return Fraction(prod(a-i for i in range(n)),factorial(n))

def verify():
    F,R,_,_,_=context()
    solutions,denominators=projection(87,7,5,save_head=True)
    assert all(not any(solutions[i]) for i in range(1,5))
    z=R.gen()
    for i,j in ((0,15),(5,16)):
        numer,=[v for (_,t),v in solutions[i][0].items() if t==j]
        den=R(1)
        for m,n in denominators[i].items():den*= (z+R(F(fmpq(m,3))))**n
        assert numer==den
    for first,j0 in ((85,13),(86,14),(87,15)):
        states,divisors=projection(first,7 if j0==15 else 6,5*(16-j0),save_head=True)
        terms={}
        for h,(p,_) in enumerate(states):
            den=R(1)
            for m,n in divisors[h].items():den*=(z+R(F(fmpq(m,3))))**n
            for (_,j),num in p.items():
                assert 5*(j-j0)<=h
                if 5*(j-j0)==h:
                    sign=(-1)**(j0+1) if j==16 else 1
                    assert num==sign*den
                    terms[j]=sign
        assert terms=={j0:1,16:(-1)**(j0+1)}
    C,=[c for _,j,c in trunk(20)[0][20] if j==16]
    from check_quartic_183_intersection import quartic_baseline
    root=quartic_baseline()[-1]
    for k in (13,14,15):
        a=3+Fraction(3*k,4)
        quotient=(binomial(a,k)-binomial(a+1,k+1))/binomial(a+24,k+28)
        b=F(fmpq(str(-k*quotient/16)))/C
        name=f'C{27+4*k}x7'
        text=gzip.decompress(Path(__file__).with_name(f'quartic_{147+4*k}_trace_polynomial.txt.gz').read_bytes()).decode().strip()
        term=next(t for t in re.split(r' (?=[+-] )',text) if name in t)
        actual=F(term.replace(' ','').lstrip('+').removesuffix('*'+name).replace('a','('+repr(root)+')'))
        assert b==actual
    import sympy as sp
    from math import prod
    from check_quartic_index_formula import checked_slopes
    k=sp.symbols('k')
    a=3+3*k/4
    t=(a+1)/(k+1)
    r13=sp.factor((k*(k-1)/(a*(a-1))-t)/(1-t))
    r14=sp.factor((-k/a+t)/(1-t))
    effective=sp.factor(r13+3*r14+3)
    assert sp.cancel(effective-(k-8)*(k-4)/(3*(k+4)*(3*k+8)))==0
    b=-k* (1-t)*prod(k+i for i in range(1,29))/(16*prod(a+i for i in range(1,25))*prod(a-k-i for i in range(4)))
    d=17+4*k
    g=prod(d+n for n in [-9,-5]+[3+16*i+4*j for i in range(6) for j in range(3)])/(
        (d+111)*(d+127)*prod(3*d+n for n in [-19+48*i for i in range(9)]+[13+48*i for i in range(8)]))
    ff,c=checked_slopes()
    scale=sp.Rational(repr(c*ff(repr(C))))
    assert scale==-sp.Rational(2**48,3**9) and sp.cancel(b*effective-scale*g)==0
    print("three upper faces, four exact slopes and rational factor identity verified")

if __name__=='__main__':
    verify()
