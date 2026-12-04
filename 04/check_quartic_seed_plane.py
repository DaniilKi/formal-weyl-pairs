"""Eliminate the seed coordinates from the surviving rows on the plane a=40."""
import sympy as sp
from check_quartic_universal_diagonal import compute, eliminate

def classify(left):
    X,S=sp.symbols("X S")
    equations=[]
    proofs={}
    for (d,key),p in sorted(left.items()):
        assert set(p)=={()}
        expr=sp.sympify(repr(p[()]).replace("^","**"),locals={"X":X,"S":S,"a":sp.sqrt(6)})
        assert expr.free_symbols<={X,S}
        equations.append(expr)
        ideal=sp.groebner(equations,S,X,extension=sp.sqrt(6))
        proofs[d]=ideal
        print("seed ideal",d,"leading monomials",[g.monoms()[0] for g in ideal.polys],flush=True)
        for g in ideal.polys:
            print("basis element",g.as_expr(),flush=True)
    return proofs

def ordinary_check(terminal,defect,field,shift=7,normalize=lambda x:x):
    """Expand both finite operators in t, then multiply in ordinary Weyl order."""
    from collections import defaultdict
    from math import comb,prod
    from flint import fmpz
    from functools import cache
    @cache
    def integer(k):
        return field(fmpz(k))
    powers=[{(0,0):1}]
    for _ in range(16):
        out=defaultdict(int)
        for (e,j),c in powers[-1].items():
            out[e+2,j+1]+=c
            out[e+1,j]+=e*c
            out[e-2,j]-=c
        powers.append({k:v for k,v in out.items() if v})
    def convert(T):
        out=defaultdict(lambda:integer(0))
        for (i,j),v in T.items():
            for (e,k),c in powers[j].items():
                out[e-i,k]+=integer(c)*v
        return {k:c for k,c in out.items() if c}
    P,Q=map(convert,terminal)
    for op,m,expected in [(P,16,48),(Q,12,36)]:
        assert min(e for e,j in op)>=0 and max(j for e,j in op)==m
        valuation=min(e for e,j in op if j==m)
        assert valuation==expected
        print("normal terms",len(op),"order",m,"leading valuation",valuation,flush=True)
    row=defaultdict(lambda:integer(0))
    for (e,j),c in P.items():
        for (h,k),b in Q.items():
            if e+h-j-k>shift: continue
            for l in range(1,max(j,k)+1):
                a=comb(j,l)*prod(h-i for i in range(l))-comb(k,l)*prod(e-i for i in range(l))
                if a:row[e+h-l,j+k-l]+=integer(a)*c*b
    row[0,0]-=1
    assert {k:r for k,v in row.items() if (r:=normalize(v))}=={(shift,0):-defect}
    print("Ordinary Weyl multiplication: first nonzero shift",shift,flush=True)
    return P,Q

def reconstruction(solved,ideals):
    """Reconstruct both conjugate solutions in one exact quartic number field."""
    from functools import cache
    import re
    from flint import fmpq, fmpq_poly, fmpz
    from flint.types._gr import gr_nf_ctx
    from check_quartic_seed_family import test,variables
    from check_quartic_origin_continuation import continue_seed
    X,S=sp.symbols('X S')
    relation,quadratic=ideals[159].polys
    assert relation.monoms()[0]==(1,0) and quadratic.monoms()[0]==(0,2)
    g=sp.Poly(quadratic.as_expr(),X,extension=sp.sqrt(6))
    conj=g.as_expr().xreplace({sp.sqrt(6):-sp.sqrt(6)})
    norm=sp.Poly(sp.expand(g.as_expr()*conj),X,domain=sp.QQ)
    assert norm.degree()==4 and norm.is_irreducible
    def rational(v):
        return fmpq(int(v.p),int(v.q))
    field=gr_nf_ctx.new(fmpq_poly([rational(c) for c in reversed(norm.all_coeffs())]))
    x=field.gen()
    def rational_poly(expr):
        value=field(0)
        for c in sp.Poly(expr,X,domain=sp.QQ).all_coeffs():
            value=value*x+field(rational(c))
        return value
    b=sp.expand(g.as_expr()).coeff(sp.sqrt(6))
    rad=-rational_poly(g.as_expr()-sp.sqrt(6)*b)/rational_poly(b)
    assert rad*rad==6
    @cache
    def scalar(c):
        value=field(0)
        for k in c.to_list():
            value=value*rad+field(fmpq(int(k.numerator),int(k.denominator)))
        return value
    @cache
    def coeff(text):
        return field(text.replace('a','('+repr(rad)+')'))
    def at(expr,vmap):
        total=field(0)
        pattern=r'(X|S|A)(?:\^([0-9]+))?'
        for term in re.split(r' (?=[+-] )',expr):
            term=term.replace(' ','').lstrip('+')
            v=coeff(re.sub(pattern,'1',term))
            for name,power in re.findall(pattern,term): v*=vmap[name]**int(power or 1)
            total+=v
        return total
    seed_s=field(0)
    for (e,),c in sp.Poly(S-relation.as_expr(),X,extension=sp.sqrt(6)).rep.to_dict().items():
        seed_s+=scalar(c)*x**e
    seed={'X':x,'A':field(40),'S':seed_s}
    vals={}
    for name,poly in reversed(solved):
        value=field(0)
        for m,c in poly.items():
            v=at(repr(c),seed)
            for other in m: v*=vals.get(other,field(0))
            value+=v
        vals[name]=value
    choices={}
    def add(d,j,v):
        row=choices.setdefault(d,{})
        row[j]=row.get(j,0)+v
    for name,v in vals.items():
        d=int(name[1:])
        if name.startswith('Y'):
            add(d,6,v); add(d+5,7,v)
        else: add(d,7,v)
    G=test(16,15,return_basis=True)
    J=sp.groebner(list(G),*variables[::-1],domain=G.domain)
    point=dict(zip((variables[i] for i in (0,3,15)),(x,field(40),seed_s)))
    def evaluate(terms,order):
        total=field(0)
        for m,c in terms:
            v=scalar(c)
            for name,e in zip(order,m):
                if e:v*=point[name]**e
            total+=v
        return total
    for g in J.polys:
        terms=g.rep.to_dict().copy()
        assert terms.pop(g.monoms()[0])==G.domain.one
        point[g.LM().as_expr()]=-evaluate(terms.items(),variables[::-1])
    assert all(not evaluate(g.rep.to_dict().items(),variables) for g in G.polys)
    return field,norm,scalar,(lambda p:evaluate(p.to_dict().items(),variables)),choices


def direct_check(solved,ideals,certificate_path=None):
    import sympy as sp
    from flint import fmpz
    from check_quartic_origin_continuation import continue_seed
    field,norm,scalar,ev,choices=reconstruction(solved,ideals)
    residual={}
    terminal=[]
    continue_seed(163,choices,ev,scalar,
                  lambda v:v,residual,lambda n:field(fmpz(n)),terminal_pair=terminal)
    assert set(residual)=={(163,(-61,27))} and residual[163,(-61,27)]
    print("Independent degree-four field reconstruction passes through 162 and fails at 163.",flush=True)
    defect=residual[163,(-61,27)]
    P,Q=ordinary_check(terminal,defect,field)
    if certificate_path is not None:
        import gzip,json
        from pathlib import Path
        def polynomial(op):
            return [[e,j,repr(v).replace("a","b")] for (e,j),v in sorted(op.items())]
        data={"field":"Q[b] modulo the monic quartic, coefficients in ascending powers",
              "modulus":[str(c) for c in reversed(norm.all_coeffs())],
              "term_format":"[t exponent, derivative order, coefficient in Q[b]]",
              "P":polynomial(P),"Q":polynomial(Q),
              "shift_seven_coefficient":repr(-defect).replace("a","b")}
        Path(certificate_path).write_bytes(gzip.compress(json.dumps(data,separators=(",",":")).encode(),mtime=0))
    return P,Q

if __name__=="__main__":
    solved,left=eliminate(compute(163,(None,40,None)))
    ideals=classify(left)
    assert sorted(ideals)==[155,159,163] and list(ideals[163])==[1]
    direct_check(solved,ideals)
