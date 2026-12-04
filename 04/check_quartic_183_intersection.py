"""Intersect the momentum-26 equation at 126 with the universal trace at 183."""
import re
from pathlib import Path
import gzip,json
from functools import cache
from flint import fmpq,fmpq_poly
from flint.types._gr import gr_nf_ctx,gr_gr_mpoly_ctx
from check_quartic_171_trace import projection
from check_quartic_prefix import response,substitute

def quartic_baseline():
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    F=gr_nf_ctx.new(fmpq_poly([fmpq(s) for s in data['quartic_modulus']]))
    root=F(data['sqrt6'])
    @cache
    def scalar(v):
        return sum((F(fmpq(int(r.numerator),int(r.denominator)))*root**i
                    for i,r in enumerate(reversed(v.to_list()))),F(0))
    seed=[F(s) for s in data['seed_coordinates']]
    def evaluate(poly):
        total=F(0)
        for m,c in poly.items():
            v=scalar(c)
            for x,power in zip(seed,m):
                if power:v*=x**power
            total+=v
        return total
    base={}
    for sd,row in data['nonpivot'].items():
        d=int(sd)
        if d>=62:continue
        for sj,c in row.items():
            assert not any(F(s) for s in c[1:])
            base.setdefault(d,{})[int(sj)]=F(c[0])
    return F,scalar,evaluate,base,seed,root

def run(return_data=False):
    F,scalar,evaluate,base,seed,root=quartic_baseline()
    coords={(58,6),(63,7)}|{(d,7) for d in range(71,92,4)}
    keys,rows=response(F,scalar,evaluate,base,58,126,coords)
    changes=[]
    for (d,key),p in sorted(rows.items()):
        for i,s in changes:p=substitute(p,i,s)
        if not p:continue
        if d==126:break
        idx=keys.index((d-34,7))
        assert set(m for m in p if idx in m)=={(idx,)}
        pivot=p.pop((idx,))
        changes.append((idx,{m:-c/pivot for m,c in p.items()}))
    assert d==126 and len(changes)==6
    t,z=(keys.index(key) for key in [(58,6),(63,7)])
    print("126 monomials",list(p),flush=True)
    assert all(set(m)<={t,z} and len(m)<=2 for m in p)
    R=gr_gr_mpoly_ctx.new(F,['t'])
    small=gr_nf_ctx.new(fmpq_poly([-6,0,1]))
    T=R.gens()[0]
    vals=dict(zip(['X','A','S'],[R(seed[i]) for i in (0,3,15)]))
    vals.update({f'C{d}x{j}':R(c) for d,layer in base.items() for j,c in layer.items()})
    vals['C58x6']=vals.get('C58x6',R(0))+T
    slope=R(0)
    trace=projection(9,archive='quartic_176_tower.json.gz')
    out=R(0)
    pattern=r'(X|A|S|C\d+x\d+)(?:\^(\d+))?'
    for term in re.split(r' (?=[+-] )',repr(trace)):
        term=term.replace(' ','').lstrip('+')
        expr=re.sub(pattern,'1',term)
        # Evaluate the quadratic coefficient in the chosen quartic field.
        reduced=small(expr)
        from fractions import Fraction
        c=F(0)
        for mon in re.findall(r'[+-]?[^+-]+',repr(reduced).replace(' ','')):
            num=mon.replace('*a','').replace('a','')
            f=Fraction({'':'1','-':'-1','+':'1'}.get(num,num))
            c+=F(fmpq(f.numerator,f.denominator))*(root if 'a' in mon else 1)
        v=R(c)
        for name,power in re.findall(pattern,term):v*=vals.get(name,R(0))**int(power or 1)
        out+=v
        if 'C63x7' in term:
            assert re.findall(pattern,term)==[('C63x7','')]
            slope+=R(c)
    Z=-out*R(1/F(repr(slope)))
    out=sum((R(c)*T**m.count(t)*Z**m.count(z) for m,c in p.items()),R(0))
    def coefficients(poly):
        coeffs={}
        for part in re.split(r' (?=[+-] )(?!(?:[^()]*)\))',repr(poly)):
            n=re.search(r'\bt(?:\^(\d+))?',part)
            deg=int(n.group(1) or 1) if n else 0
            coeffs[deg]=F(re.sub(r'\bt(?:\^\d+)?','1',part.replace(' ','').lstrip('+')))
        assert sum((R(c)*T**d for d,c in coeffs.items()),R(0))==poly
        return coeffs
    a=coefficients(out)
    zz=coefficients(Z)
    assert set(a)=={0,1,2} and set(zz)<={0,1} and a[1]**2!=4*a[0]*a[2]
    print("two distinct repairs, leading coefficient",repr(a[2]),flush=True)
    if return_data:return F,scalar,evaluate,base,a,zz
    return out
if __name__=='__main__':
    run()
