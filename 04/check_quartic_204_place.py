"""Reconstruct the characteristic-1031 place of the degree-24 family through 204."""
from functools import cache
from fractions import Fraction
from pathlib import Path
import gzip
import json
import re
import sys
import sympy as sp
from flint import nmod_mpoly_ctx

from check_quartic_joint_archive import contexts
from check_quartic_167_tangent import coefficients, rational
from check_quartic_167_scalar import seed_evaluator
from check_quartic_origin_continuation import continue_seed
from check_quartic_prefix import substitute

P=1031
HERE=Path(__file__).parent


def place(check_repair77=False):
    sys.set_int_max_str_digits(100000)
    def load(name):
        return json.loads(gzip.decompress((HERE/name).read_bytes()))
    previous=load('quartic_192_sextic.json.gz')
    baseline=load('quartic_176_tower.json.gz')
    _,R=contexts(previous)
    def base(s):
        return sum(rational(q,P)*712**i for i,q in enumerate(coefficients(s)))%P
    def decode(s):return base(repr(R.euclidean_rem(R(s),R.gen()-851)).strip('()'))
    assert decode(previous['sextic_modulus'])==0
    assert sum(rational(Fraction(v),P)*712**i for i,v in enumerate(previous['quartic_modulus']))%P==0
    root=base(previous['sqrt6'])
    assert root*root%P==6
    @cache
    def scalar(c):
        v=0
        for q in c.to_list():v=(v*root+rational(q,P))%P
        return v
    red=lambda v:int(v)%P
    ev=seed_evaluator([base(previous['seed_coordinates'][i]) for i in (0,3,15)],scalar,red)
    choices={int(d):{int(j):base(s[0]) for j,s in row.items()} for d,row in baseline['nonpivot'].items() if int(d)<62}
    early=[(54,6),(57,6),(58,6),(61,6),(62,6),(63,7),(67,7)]
    vals={'a':712}
    for d,j in early:
        c=decode(previous['nonpivot'].get(str(d),{}).get(str(j),'0'))
        vals[f'x{d}']=(c-choices.get(d,{}).get(j,0))%P
        choices.setdefault(d,{})[j]=c
    assert vals['x67']==851
    def evaluate(expr):
        expr=re.sub(r'\d+/\d+',lambda m:str(rational(Fraction(m[0]),P)),expr)
        return int(sp.sympify(expr,locals=vals))%P
    sources=[(HERE/'quartic_195_repair_polynomial.txt').read_text(),
             gzip.decompress((HERE/'quartic_199_203_repairs.txt.gz').read_bytes()).decode()]
    for line in '\n'.join(sources).splitlines():
        for tag in ('QUADRATIC ','CUBIC '):
            if line.startswith(tag):assert evaluate(line[len(tag):])==0
        for tag,d in [('REPAIR ',65),('REPAIR69 ',69),('REPAIR73 ',73)]:
            if line.startswith(tag):
                choices.setdefault(d,{})[6]=evaluate(line[len(tag):])
                assert choices[d][6]
    if check_repair77:
        line=gzip.decompress((HERE/"quartic_207_repair.txt.gz").read_bytes()).decode().strip()
        assert evaluate(line.removeprefix("REPAIR77 "))==832
        data=gzip.decompress((HERE/"quartic_211_repair.txt.gz").read_bytes()).decode().splitlines()
        assert evaluate(next(l[8:] for l in data if l.startswith("REPAIR81 ")))==294
    return scalar,ev,choices


def reconstruct(limit=204, free77=False, free81=False, repair_chain=False,
                previous=None, first_input=81):
    if previous is None:
        scalar,ev,choices=place(check_repair77=free77)
        assert first_input==81
    else:
        assert repair_chain and first_input%4==1
        scalar,ev,old=previous
        choices={d:dict(row) for d,row in old.items()}
    keys=sorted([(d,7) for d in range(71,limit-33,4)]+[(d,6) for d in range(66,limit-67,4)])
    if previous is not None:
        keys=[key for key in keys if key[0]>=first_input-68]
    if free81:
        assert free77
        choices.setdefault(77,{})[6]=832
    if repair_chain:
        assert free81 and limit>=212
        repairs=[(d,6) for d in range(first_input,limit-129,4)]
    else:
        repairs=[(81 if free81 else 77,6)] if free77 else []
    first_repair=len(keys)
    keys.extend(repairs)
    R=nmod_mpoly_ctx.get(tuple(f'v{i}' for i in range(len(keys))),P)
    for i,(d,j) in enumerate(keys):choices.setdefault(d,{})[j]=R.gen(i)
    rows={}
    continue_seed(limit,choices,ev,scalar,lambda v:v%P if isinstance(v,int) else v,
                  rows,lambda n:n%P)
    pivots=[]
    unresolved={}
    for row,p in sorted(rows.items()):
        if isinstance(p,int):assert p%P==0;continue
        poly={tuple(i for i,k in enumerate(m) for _ in range(k)):int(c) for m,c in p.to_dict().items()}
        for i,expr in pivots:
            poly={m:c%P for m,c in substitute(poly,i,expr).items() if c%P}
        if not poly:continue
        candidates={m[0] for m in poly if len(m)==1}-{i for m in poly if len(m)>1 for i in m}
        candidates={i for i in candidates if i<first_repair}
        if not candidates:
            unresolved[row]=poly
            continue
        n=max(candidates);slope=poly.pop((n,))
        pivots.append((n,{m:(-v*pow(slope,-1,P))%P for m,v in poly.items()}))
        unresolved={r:{m:c%P for m,c in substitute(old,n,pivots[-1][1]).items() if c%P}
                    for r,old in unresolved.items()}
    unresolved={r:poly for r,poly in unresolved.items() if poly}
    sol={}
    if repair_chain:
        from math import prod
        assert len(pivots)==first_repair
        assert [row[0] for row in sorted(unresolved)]==[d+130 for d,j in repairs]
        for i,((d,j),(row,poly)) in enumerate(zip(repairs,sorted(unresolved.items())),start=first_repair):
            equation={}
            for monomial,coefficient in poly.items():
                power=monomial.count(i)
                c=coefficient*prod(sol[k] for k in monomial if k!=i)
                equation[power]=(equation.get(power,0)+c)%P
            assert all(power<=1 or c==0 for power,c in equation.items())
            slope=equation.get(1,0)
            assert slope,(row,"singular slope",equation)
            constant=equation.get(0,0)
            sol[i]=-constant*pow(slope,-1,P)%P
            print("repair",row[0],d,slope,constant,sol[i],flush=True)
    elif free77:
        assert len(pivots)+1==len(keys)
        from flint import nmod_poly
        idx=len(keys)-1
        print("projected rows",sorted(unresolved),flush=True)
        polys={}
        for row,poly in unresolved.items():
            assert all(all(i==idx for i in m) for m in poly)
            polys[row]=nmod_poly([poly.get((idx,)*i,0) for i in range(max(map(len,poly))+1)],P)
            print(row,polys[row],flush=True)
        g=nmod_poly([],P)
        for v in polys.values():g=g.gcd(v)
        if free81 and g.degree()!=1:
            raise ValueError(f"compatibility gcd at 81: {g}")
        assert g.degree()==1
        sol[idx]=int(g.roots()[0][0])
        if limit==208:
            assert sol[idx]==832 and set(polys)=={(207,(-72,27))}
            assert polys[207,(-72,27)]==nmod_poly([61,192],P)
    else:assert len(pivots)==len(keys)==43 and not unresolved
    from math import prod
    for i,expr in reversed(pivots):
        sol[i]=sum(c*prod(sol[j] for j in m) for m,c in expr.items())%P
    for i,(d,j) in enumerate(keys):choices[d][j]=sol[i]
    assert continue_seed(limit,choices,ev,scalar,lambda v:v%P,None,lambda n:n%P) is None
    return scalar,ev,choices


if __name__=='__main__':
    _,_,choices=reconstruct()
    print('all rows through 204 verified',len(choices))
