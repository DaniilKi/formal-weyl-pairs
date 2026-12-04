"""Check successive polynomial repairs for the universal normalized triple-root seed."""
from collections import defaultdict
from functools import cache
import re
from flint import fmpz
from check_quartic_universal_graph import graph_ring,continue_seed

def compute(limit,seed_values=None):
    bshifts=list(range(71,limit-33,4))
    yshifts=list(range(58,limit-67,4))
    specs=[('B',d) for d in bshifts]+[('Y',d) for d in yshifts]
    names=[f'{k}{d}' for k,d in specs]
    ev,scalar,ring=graph_ring(names,seed_values)
    choice={}
    def add(d,j,v):
        row=choice.setdefault(d,{})
        row[j]=row.get(j,0)+v
    for (k,d),v in zip(specs,ring.gens()[3:]):
        if k=='Y':
            add(d,6,v)
            add(d+5,7,v)
        else: add(d,7,v)
    residual={}
    continue_seed(limit,choice,ev,scalar,lambda a:a,residual,lambda n:ring(fmpz(n)))
    return {key:repr(v) for key,v in residual.items()}

def eliminate(raw):
    from flint import fmpq_poly
    from flint.types._gr import gr_nf_ctx,gr_gr_mpoly_ctx
    field=gr_nf_ctx.new(fmpq_poly([-6,0,1]))
    names=sorted({n for text in raw.values() for n in re.findall(r'[BY][0-9]+',text)},
                 key=lambda n:(n[0],int(n[1:])))
    ring=gr_gr_mpoly_ctx.new(field,['X','A','S',*names])
    gens=dict(zip(['X','A','S'],ring.gens()))
    unknowns=dict(zip(names,ring.gens()[3:]))
    pattern=r'(X|A|S|[BY][0-9]+)(?:\^([0-9]+))?'
    def compact(p):
        return {m:c for m,c in p.items() if c}
    def mul(p,q):
        out=defaultdict(lambda:ring(0))
        for k,v in p.items():
            for m,c in q.items():
                out[tuple(sorted(k+m))]+=v*c
        return compact(out)
    def subst(p,name,value):
        out=defaultdict(lambda:ring(0))
        for m,c in p.items():
            if name not in m:
                out[m]+=c
                continue
            factors={tuple(v for v in m if v!=name):c}
            for _ in range(m.count(name)):
                factors=mul(factors,value)
            for k,v in factors.items(): out[k]+=v
        return compact(out)
    @cache
    def cast(text):
        return ring(field(text))
    solved=[]
    left={}
    for (d,key),expr in sorted(raw.items()):
        poly=defaultdict(lambda:ring(0))
        for term in re.split(r' (?=[+-] )',expr):
            term=term.replace(' ','').lstrip('+')
            coeff=cast(re.sub(pattern,'1',term))
            m=[]
            for name,exponent in re.findall(pattern,term):
                degree=int(exponent or 1)
                if name in gens: coeff*=gens[name]**degree
                else:m.extend([name]*degree)
            poly[tuple(sorted(m))]+=coeff
        restored=ring(0)
        for m,c in poly.items():
            for name in m: c=c*unknowns[name]
            restored+=c
        assert repr(restored)==expr
        for name,value in solved:
            poly=subst(poly,name,value)
        if not poly:continue
        pivot=(f'B{d-34}' if key[1]==25 else f'Y{d-68}' if key[1]==26 else '')
        if any(pivot in m for m in poly):
            coeff=poly.pop((pivot,))
            assert all(pivot not in m for m in poly)
            inv=ring(1/field(repr(coeff)))
            assert inv*coeff==1
            value={m:-v*inv for m,v in poly.items()}
            solved.append((pivot,value))
            left={k:q for k,p in left.items() if (q:=subst(p,pivot,value))}
            print("solved",d,pivot,flush=True)
        else:
            left[(d,key)]=poly
            print("remaining",d,key,[(k,len(repr(v))) for k,v in poly.items()],flush=True)
    return solved,left

def scalar_check(limit,seed_values):
    assert None not in seed_values
    raw=compute(limit,seed_values)
    solved,left=eliminate(raw)
    ev,scalar,ring=graph_ring(seed_values=seed_values)
    values={}
    for name,poly in reversed(solved):
        value=ring(0)
        for m,c in poly.items():
            term=ring(ring.base_ring(repr(c)))
            for other in m: term*=values.get(other,ring(0))
            value+=term
        values[name]=value
    choices={}
    def add(d,j,v):
        row=choices.setdefault(d,{})
        row[j]=row.get(j,0)+v
    for name,v in values.items():
        d=int(name[1:])
        if name.startswith("Y"):
            add(d,6,v)
            add(d+5,7,v)
        else: add(d,7,v)
    actual={}
    continue_seed(limit,choices,ev,scalar,lambda a:a,actual,lambda n:ring(fmpz(n)))
    expected={k:repr(p[()]) for k,p in left.items()}
    assert {k:repr(v) for k,v in actual.items()}==expected
    print("Direct scalar recurrence",seed_values,expected,flush=True)
    return actual

if __name__=='__main__':
    raw=compute(147)
    solved,left=eliminate(raw)
    assert len(solved)==17
    assert {k:repr(p[()]) for k,p in left.items()}=={(147,(-57,27)):'-7*A + 280'}
    assert all(set(p)=={()} for p in left.values())
