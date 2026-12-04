"""First-order deficit-167 projection, including all three seed coordinates."""
from functools import cache
from fractions import Fraction
import gzip
import json
from pathlib import Path
import re
import sympy as sp
from flint import nmod_poly
from check_quartic_origin_continuation import continue_seed,correction_matrix
from check_quartic_seed_family import test,variables

@cache
def coefficients(s):
    out=[Fraction(0)]*4
    for term in re.findall(r'[+-]?[^+-]+',s.replace(' ','')):
        c,sep,v=term.partition('a')
        c=c.rstrip('*')
        power=(int(v[1:]) if v else 1) if sep else 0
        out[power]+=Fraction({'':'1','-':'-1','+':'1'}.get(c,c))
    return out

def rational(x,p):
    return int(x.numerator)*pow(int(x.denominator),-1,p)%p

def place(data,minimum):
    for p in sp.primerange(minimum,minimum+2000):
        try:
            f=nmod_poly([rational(Fraction(c),p) for c in data['quartic_modulus']],p)
            for root,m in f.roots():
                if m!=1:continue
                def base(s):
                    return sum(rational(c,p)*int(root)**i for i,c in enumerate(coefficients(s)))%p
                lin,const=map(base,data['quadratic_coefficients'])
                for h,mh in nmod_poly([const,lin,1],p).roots():
                    if mh==1 and (base(data['residual_coefficient'][0])+int(h)*base(data['residual_coefficient'][1]))%p:
                        for layer in data['nonpivot'].values():
                            for pair in layer.values():
                                for s in pair:base(s)
                        return p,int(root),int(h),base
        except ValueError:
            continue
    raise ArithmeticError('no good place in search range')

def projection(minimum=1009):
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_octic_166.json.gz').read_bytes()))
    p,b,h,base=place(data,minimum)
    def octic(pair):return (base(pair[0])+h*base(pair[1]))%p
    return linearized_projection(data,p,base,octic,(167,(-62,27)),
                                 {(167,(-62,27)):octic(data['residual_coefficient'])},(b,h))

def linearized_projection(data,p,base,decode,target,expected,place_roots):
    cutoff=target[0]
    class Jet:
        def __init__(self,value,gradient):
            self.c=value%p
            self.g=gradient
        def __bool__(self):return bool(self.c or self.g)
        def __add__(self,x):
            if isinstance(x,Jet):return Jet(self.c+x.c,self.g+x.g)
            return Jet(self.c+x,self.g)
        __radd__=__add__
        def __neg__(self):return Jet(-self.c,-self.g)
        def __sub__(self,x):return self+(-x)
        def __rsub__(self,x):return (-self)+x
        def __mul__(self,x):
            if isinstance(x,Jet):return Jet(self.c*x.c,self.g*x.c+x.g*self.c)
            return Jet(self.c*x,self.g*(x%p))
        __rmul__=__mul__
        def __pow__(self,n):
            if n==0:return 1
            return Jet(pow(self.c,n,p),self.g*((n*pow(self.c,n-1,p))%p))
    sqrt6=base(data['sqrt6'])
    @cache
    def scalar(c):
        v=0
        for r in c.to_list():v=(v*sqrt6+rational(r,p))%p
        return v
    names=['X','A','S']
    def variable(i,c):
        return Jet(c,nmod_poly([0]*i+[1],p))
    seed=list(map(base,data['seed_coordinates']))
    point={variables[j]:variable(i,seed[j]) for i,j in enumerate((0,3,15))}
    def terms(items,order):
        total=0
        for m,c in items:
            value=scalar(c)
            for v,e in zip(order,m):
                if e:value*=point[v]**e
            total+=value
        return total
    G=test(16,15,return_basis=True)
    J=sp.groebner(list(G),*variables[::-1],domain=G.domain)
    for g in J.polys:
        poly=g.rep.to_dict().copy()
        assert poly.pop(g.monoms()[0])==G.domain.one
        point[g.LM().as_expr()]=-terms(poly.items(),variables[::-1])
    def constant(x):return x.c if isinstance(x,Jet) else x%p
    assert [constant(point[v]) for v in variables]==seed
    choices={int(d):{int(j):decode(v) for j,v in layer.items()} for d,layer in data['nonpivot'].items()}
    for d in range(17,cutoff+1):
        _,_,_,cols,piv,*_=correction_matrix(d,scalar)
        for j in range(len(cols)):
            if j not in piv:
                row=choices.setdefault(d,{})
                row[j]=variable(len(names),row.get(j,0))
                names.append((d,j))
    rows={}
    continue_seed(cutoff,choices,lambda f:terms(f.to_dict().items(),variables),scalar,
                  lambda v:v if isinstance(v,Jet) else v%p,rows,lambda n:n%p)
    assert {k:constant(v) for k,v in rows.items() if constant(v)}==expected
    def vector(k):
        v=rows[k]
        return [int(v.g[i]) for i in range(len(names))] if isinstance(v,Jet) else [0]*len(names)
    raw={k:vector(k) for k in sorted(rows)}
    before=[k for k in raw if k!=target]
    for keys in [[k for k in before if k[1][1]<27],before]:
        g=raw[target].copy()
        reduced=[]
        for k in keys:
            row=raw[k].copy()
            for i,old in reduced:
                c=row[i]
                if c:row=[(a-c*b)%p for a,b in zip(row,old)]
            i=next((i for i in range(len(names)-1,-1,-1) if row[i]),None)
            if i is not None:
                inv=pow(row[i],-1,p)
                reduced.append((i,[a*inv%p for a in row]))
        for i,old in reduced:
            c=g[i]
            if c:g=[(a-c*b)%p for a,b in zip(g,old)]
        coefficients={name:c for name,c in zip(names,g) if c}
        print('place',p,*place_roots,'constraints',len(keys),'rank',len(reduced),
              'reduced differential',coefficients,flush=True)
        if cutoff==167 and p in (1033,2011) and keys==before:
            assert len(reduced)==32
            assert set(coefficients)=={'X','S',(27,6),(37,6),(42,6)}
    return names,raw
if __name__=='__main__':
    projection()
