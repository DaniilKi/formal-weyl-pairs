"""Eliminate all permitted normalized corrections above a fixed prefix of the quartic-field jet."""
from collections import defaultdict
from functools import cache
import re
from flint import fmpz
from flint.types._gr import gr_gr_mpoly_ctx
from check_quartic_origin_continuation import continue_seed,correction_matrix

def response(field,scalar,ev,baseline,start=55,limit=163,coordinates=None):
    keys=[]
    for d in range(start,limit+1):
        _,_,_,cols,piv,*_=correction_matrix(d,scalar)
        keys.extend((d,j) for j in range(len(cols)) if j not in piv
                    and (coordinates is None or (d,j) in coordinates))
    if coordinates is not None:
        assert set(keys)==set(coordinates)
    names=[f'V{i}' for i in range(len(keys))]
    ring=gr_gr_mpoly_ctx.new(field,names)
    choices={d:{j:ring(c) for j,c in layer.items()} for d,layer in baseline.items()}
    for (d,j),v in zip(keys,ring.gens()):
        row=choices.setdefault(d,{})
        row[j]=row.get(j,0)+v
    @cache
    def coefficient(c):
        return ring(scalar(c))
    residual={}
    continue_seed(limit,choices,lambda p:ring(ev(p)),coefficient,lambda a:a,residual,
                  lambda n:ring(field(fmpz(n))))
    return keys,parse_rows(field,ring,residual)

def parse_rows(field,ring,residual):
    generators=ring.gens()
    polys={}
    for key,v in residual.items():
        eq={}
        restored=ring(0)
        for term in re.split(r' (?=[+-] )(?!(?:[^()]*)\))',repr(v)):
            term=term.replace(' ','').lstrip('+')
            pattern=r'V(\d+)(?:\^(\d+))?'
            m=tuple(sorted(i for idx,e in re.findall(pattern,term)
                           for i in [int(idx)]*int(e or 1)))
            c=field(re.sub(pattern,'1',term))
            eq[m]=eq.get(m,0)+c
            val=ring(c)
            for i in m: val*=generators[i]
            restored+=val
        assert restored==v
        polys[key]=eq
    return polys

def substitute(poly,i,value):
    out=defaultdict(int)
    for m,c in poly.items():
        count=m.count(i)
        if not count:
            out[m]+=c
            continue
        terms={tuple(j for j in m if j!=i):c}
        for _ in range(count):
            product=defaultdict(int)
            for u,a in terms.items():
                for v,b in value.items(): product[tuple(sorted(u+v))]+=a*b
            terms=product
        for u,a in terms.items():out[u]+=a
    return {m:c for m,c in out.items() if c}

def eliminate_rows(keys,polys,start):
    solved=[]
    pending={}
    for row,p in sorted(polys.items()):
        eq={m:c for m,c in p.items() if all(keys[i][0]>=start for i in m)}
        for i,value in solved:
            eq=substitute(eq,i,value)
        if not eq: continue
        linear={m[0] for m in eq if len(m)==1}
        complex_vars={i for m in eq if len(m)>1 for i in m}
        eligible=linear-complex_vars
        if eligible:
            i=max(eligible)
            a=eq.pop((i,))
            value={m:-c/a for m,c in eq.items()}
            solved.append((i,value))
            pending={k:r for k,p0 in pending.items() if (r:=substitute(p0,i,value))}
        else: pending[row]=eq
    print("start",start,"pivots",len(solved),"unresolved",
          [(k,len(e),max(map(len,e)),[keys[i] for i in sorted({j for m in e for j in m})])
           for k,e in pending.items()],flush=True)
    return solved,pending

def linear_reduce(eqs):
    pivots={}
    for row,p in sorted(eqs.items()):
        v=dict(p)
        for m,poly in pivots.items():
            c=v.get(m)
            if c:
                for n,b in poly.items(): v[n]=v.get(n,0)-c*b
                v={n:b for n,b in v.items() if b}
        if v:
            m=max(v,key=lambda k:(len(k),k))
            a=v[m]
            pivots[m]={n:b/a for n,b in v.items()}
    print("independent equations",len(pivots),"unit",() in pivots,
          "supports",[(m,len(p)) for m,p in pivots.items()],flush=True)
    return pivots

def branch_62(keys,polys):
    """Fix the deficit-63 change to zero, and solve the remaining two inputs."""
    i,j,k=(keys.index((d,n)) for d,n in [(62,6),(63,7),(67,7)])
    eqs={row:{m:c for m,c in p.items() if j not in m} for row,p in polys.items()}
    solved,pending=eliminate_rows(keys,eqs,62)
    independent=linear_reduce(pending)
    for eq in independent.values():
        print("branch support",list(eq),flush=True)
    return solved,independent

def exclude_63(keys,polys):
    _,pending=eliminate_rows(keys,polys,63)
    basis=linear_reduce(pending)
    i=keys.index((63,7))
    f=basis[i,i]
    assert set(f)=={(i,),(i,i)} and f[i,i]==1 and f[i,]
    for val in (0,-f[i,]):
        specialized={k:substitute(eq,i,{():val}) for k,eq in basis.items()}
        after=linear_reduce(specialized)
        k=keys.index((67,7))
        linear=after[k,]
        assert set(linear)<={(k,),()} and linear[k,]==1
        root=-linear.get((),0)
        values=[substitute(eq,k,{():root}) for eq in after.values()]
        assert any(set(r)=={()} and r[()] for r in values)
    print("Both possible deficit-63 changes contradict a remaining scalar row.")

def factor_prefix(keys,polys):
    """The entire fibre with the prefix through 61 fixed, over its quartic field."""
    import sympy as sp
    import gzip,json
    from pathlib import Path
    mod=json.loads(gzip.decompress(Path(__file__).with_name("quartic_162_polynomial_pair.json.gz").read_bytes()))["modulus"]
    _,pending=eliminate_rows(keys,polys,62)
    basis=linear_reduce(pending)
    i,j=(keys.index(key) for key in [(62,6),(63,7)])
    f=basis[j,j]
    assert set(f)=={(j,j),(j,)} and f[j,j]==1 and f[j,]
    assert sum(d>=62 for d,_ in keys)==103
    discs=[]
    for val,(p,root,nonresidue) in zip((0,-f[j,]),[(19,17,3),(97,82,90)]):
        rows={row:substitute(eq,j,{():val}) for row,eq in polys.items()}
        solved,left=eliminate_rows(keys,rows,62)
        reduced=linear_reduce(left)
        assert len(solved)==24 and set(reduced)=={(i,i)}
        g=reduced[i,i]
        assert set(g)=={(i,i),(i,),()} and g[i,i]==1
        D=g[i,]**2-4*g[()]
        def reduce_q(c):
            r=sp.Rational(c)
            return int(r.p)*pow(int(r.q),-1,p)%p
        fc=[reduce_q(c) for c in mod]
        assert sum(c*root**k for k,c in enumerate(fc))%p==0
        assert sum(k*c*root**(k-1) for k,c in enumerate(fc) if k)%p
        b=sp.Symbol("a")
        dc=sp.Poly(sp.sympify(repr(D).replace("^","**"),locals={"a":b}),b).all_coeffs()
        assert sum(reduce_q(c)*root**k for k,c in enumerate(reversed(dc)))%p==nonresidue
        assert pow(nonresidue,(p-1)//2,p)==p-1
        discs.append(D)
    print("Four geometric affine 77-spaces; each arithmetic branch requires a quadratic extension.")
    return discs

def extension(field,linear,constant):
    """Arithmetic in the power basis 1,h with h^2+linear*h+constant=0."""
    zero=field(0)
    class Element:
        __slots__=("a","b")
        def __init__(self,a=zero,b=zero):
            self.a=a
            self.b=b
        def __bool__(self):
            return bool(self.a or self.b)
        def __add__(self,other):
            if isinstance(other,Element):
                return Element(self.a+other.a,self.b+other.b)
            return Element(self.a+other,self.b)
        __radd__=__add__
        def __neg__(self):
            return Element(-self.a,-self.b)
        def __sub__(self,other):
            return self+(-other)
        def __rsub__(self,other):
            return (-self)+other
        def __mul__(self,other):
            if not isinstance(other,Element):
                return Element(self.a*other,self.b*other)
            if not self.b:return Element(self.a*other.a,self.a*other.b)
            if not other.b:return Element(self.a*other.a,self.b*other.a)
            cross=self.b*other.b
            return Element(self.a*other.a-constant*cross,
                           self.a*other.b+self.b*other.a-linear*cross)
        __rmul__=__mul__
        def __truediv__(self,other):
            if not isinstance(other,Element):
                return Element(self.a/other,self.b/other)
            if not other.b: return self/other.a
            conj=Element(other.a-linear*other.b,-other.b)
            norm=other*conj
            assert not norm.b
            return (self*conj)/norm.a
        def __eq__(self,other):
            return not (self-other)
    Element.relation=(linear,constant)
    return Element

def replay(keys,polys,field,scalar,ev,baseline,limit=175):
    solved,reduced=branch_62(keys,polys)
    i=keys.index((62,6))
    assert set(reduced)=={(i,i)}
    eq=reduced[i,i]
    assert set(eq)=={(),(i,),(i,i)} and eq[i,i]==1
    # At the simple root b=17 modulo 19 of the archived monic quartic,
    # the quadratic discriminant reduces to 3, a quadratic nonresidue.
    import sympy as sp
    from pathlib import Path
    import json,gzip
    mod=json.loads(gzip.decompress(Path(__file__).with_name("quartic_162_polynomial_pair.json.gz").read_bytes()))["modulus"]
    def reduce19(c):
        r=sp.Rational(c)
        return int(r.p)*pow(int(r.q),-1,19)%19
    f=[reduce19(c) for c in mod]
    assert sum(c*17**i for i,c in enumerate(f))%19==0
    assert sum(i*c*17**(i-1) for i,c in enumerate(f) if i)%19!=0
    D=eq[i,]**2-4*eq[()]
    b=sp.Symbol("a")
    dc=sp.Poly(sp.sympify(repr(D).replace("^","**"),locals={"a":b}),b).all_coeffs()
    assert sum(reduce19(c)*17**j for j,c in enumerate(reversed(dc)))%19==3
    assert pow(3,9,19)==18
    E=extension(field,eq[i,],eq[()])
    h=E(field(0),field(1))
    assert not (h*h+h*eq[i,]+eq[()])
    vals={i:h}
    for j,poly in reversed(solved):
        total=E()
        for m,c in poly.items():
            term=E(c)
            for t in m:term*=vals.get(t,E())
            total+=term
        vals[j]=total
    # Verify every initial polynomial row before the independent recurrence.
    for poly in polys.values():
        total=E()
        for m,c in poly.items():
            term=E(c)
            for j in m:term*=vals.get(j,E())
            total+=term
        assert not total
    point={d:{j:E(c) for j,c in layer.items()} for d,layer in baseline.items()}
    for idx,value in vals.items():
        d,j=keys[idx]
        layer=point.setdefault(d,{})
        layer[j]=layer.get(j,E())+value
    @cache
    def coeff(c): return E(scalar(c))
    def inputs(p):return E(ev(p))
    def integer(v):return E(field(fmpz(v)))
    err=continue_seed(limit,point,inputs,coeff,lambda c:c,None,integer)
    print("independent degree-eight recurrence first failure",err[:2] if err else None,flush=True)
    assert err is None or err[0]>163
    return point,E,inputs,coeff,integer,err

if __name__=="__main__":
    from check_quartic_seed_plane import compute,eliminate,classify,reconstruction
    old,left=eliminate(compute(163,(None,40,None)))
    field,_,scalar,ev,base=reconstruction(old,classify(left))
    keys,polys=response(field,scalar,ev,base,start=62)
    exclude_63(keys,polys)
    factor_prefix(keys,polys)
    keys,polys=response(field,scalar,ev,base,start=45,limit=167)
    final_row=(167,(-62,27))
    lower_rows={k:p for k,p in polys.items() if k[1][1]<27 or k==final_row}
    solved,pending=eliminate_rows(keys,lower_rows,45)
    assert len(solved)==27 and set(pending)=={final_row}
    assert set(pending[final_row])=={()} and pending[final_row][()]
