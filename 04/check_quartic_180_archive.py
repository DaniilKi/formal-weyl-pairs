"""Reconstruct a sextic-quotient jet in characteristic zero and multiply it in ordinary order."""
from pathlib import Path
import json,gzip
from functools import cache
from flint import fmpq_poly,fmpq,fmpz,nmod_poly
from flint.types._gr import gr_nf_ctx,gr_gr_poly_ctx
from check_quartic_167_scalar import seed_evaluator
from check_quartic_prefix import continue_seed
from check_quartic_seed_plane import ordinary_check

def prove_degree(data,R,modulus):
    from fractions import Fraction
    from check_quartic_167_tangent import coefficients,rational
    p,b=1051,456
    quartic=fmpq_poly([fmpq(c) for c in data['quartic_modulus']])
    factors=quartic.factor()[1]
    assert quartic.degree()==4 and len(factors)==1 and factors[0][0].degree()==4
    f=nmod_poly([rational(Fraction(c),p) for c in data['quartic_modulus']],p)
    assert not f(b) and f.derivative()(b)
    g=nmod_poly([225,931,310,796,634,942,1],p)
    x=R.gen()
    assert R.euclidean_divrem(modulus,x**6)[0]==1
    for i in range(7):
        c=repr(R.euclidean_rem(modulus,x-i)).strip('()')
        assert sum(rational(v,p)*b**j for j,v in enumerate(coefficients(c)))%p==int(g(i))
    assert g.factor()[1]==[(g,1)]

def trace_183(data,F,R,modulus):
    import re
    import sympy as sp
    source=Path(__file__).with_name('quartic_183_trace_polynomial.txt').read_text()
    names=sorted(set(re.findall(r'C[0-9]+x[0-9]+|[XAS]',source)))
    syms={n:sp.Symbol(n) for n in names}
    r=sp.sqrt(6)
    expr=sp.sympify(source.replace('^','**'),locals=syms|{'a':r})
    polynomial=sp.Poly(expr,*syms.values(),extension=r)
    vals={n:R(F(data['seed_coordinates'][j])) for n,j in zip(('X','A','S'),(0,3,15))}
    vals.update({f'C{d}x{j}':R(v) for d,q in data['nonpivot'].items() for j,v in q.items()})
    value=R(0)
    for mon,c in polynomial.terms():
        c1=c.coeff(r)
        term=R(F(fmpq(str(c-c1*r)))+F(data['sqrt6'])*F(fmpq(str(c1))))
        for n,e in zip(names,mon):
            if e:term=R.euclidean_rem(term*vals.get(n,R(0))**e,modulus)
        value+=term
    assert R.euclidean_divrem(value,R.gen()**2)[0] and not R.euclidean_divrem(value,R.gen()**3)[0]
    return value

def verify(path):
    data=json.loads(gzip.decompress(Path(path).read_bytes()))
    F=gr_nf_ctx.new(fmpq_poly([fmpq(v) for v in data['quartic_modulus']]))
    R=gr_gr_poly_ctx.new(F)
    root=F(data['sqrt6'])
    modulus=R(data['sextic_modulus'])
    prove_degree(data,R,modulus)
    assert root*root==6
    @cache
    def scalar(v):
        out=F(0)
        for a in v.to_list():out=out*root+F(fmpq(int(a.numerator),int(a.denominator)))
        return R(out)
    def fix(n):return R(F(fmpz(n)))
    def red(v):
        return R.euclidean_rem(v if not isinstance(v,int) else fix(v),modulus)
    ev=seed_evaluator([R(F(data['seed_coordinates'][i])) for i in (0,3,15)],scalar,red)
    choices={int(d):{int(j):R(c) for j,c in vals.items()} for d,vals in data['nonpivot'].items()}
    rows={};pair=[]
    continue_seed(183,choices,ev,scalar,red,rows,fix,terminal_pair=pair)
    assert all(d>data['valid_through'] for d,_ in rows)
    print('nonzero residuals through 183',sorted(rows),flush=True)
    defect=rows[183,(-66,27)]
    assert defect==trace_183(data,F,R,modulus)
    gcd=R.gcd(modulus,defect)
    assert gcd==1
    ordinary_check(pair,defect,fix,12,red)
def tangent_183(path):
    from fractions import Fraction
    from check_quartic_167_tangent import coefficients,rational,linearized_projection
    p,b,z=1031,714,107
    data=json.loads(gzip.decompress(Path(path).read_bytes()))
    F=gr_nf_ctx.new(fmpq_poly([fmpq(v) for v in data['quartic_modulus']]))
    R=gr_gr_poly_ctx.new(F)
    @cache
    def base(s):return sum(rational(c,p)*b**i for i,c in enumerate(coefficients(s)))%p
    def decode(v):
        c=R.euclidean_rem(R(v),R.gen()-z)
        return base(repr(c).strip('()'))
    assert sum(rational(Fraction(c),p)*b**i for i,c in enumerate(data['quartic_modulus']))%p==0
    assert decode(data['sextic_modulus'])==0
    c=decode(repr(trace_183(data,F,R,R(data['sextic_modulus']))))
    assert c==257 and data['valid_through']==182
    return linearized_projection(data,p,base,decode,(183,(-66,27)),{(183,(-66,27)):c},(b,z))

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path',nargs='?',type=Path,default=Path(__file__).with_name('quartic_180_sextic.json.gz'))
    parser.add_argument('--tangent',action='store_true')
    args=parser.parse_args()
    if args.tangent:tangent_183(args.path)
    else:verify(args.path)
