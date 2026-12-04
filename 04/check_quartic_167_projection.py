"""Solve the deficit-167 equation on the quartic seed with the (42,6) change."""
from itertools import combinations_with_replacement
from functools import cache
from flint import fmpz
from check_quartic_prefix import eliminate_rows,substitute,extension,response,continue_seed
from check_quartic_seed_plane import compute,eliminate,classify,reconstruction

def scalar_row(keys,rows):
    y,k,z,w=(keys.index(q) for q in [(42,6),(62,6),(63,7),(67,7)])
    solved,rest=eliminate_rows(keys,rows,42)
    previous=[p for (d,(_,j)),p in rest.items() if j<27]
    basis=[]
    def reduce_row(p):
        v=p.copy()
        for m,eq in basis:
            a=v.get(m)
            if a:
                for n,c in eq.items():v[n]=v.get(n,0)-a*c
                v={n:c for n,c in v.items() if c}
        return v
    for degree in range(3):
        for m in combinations_with_replacement(sorted((y,k,z,w)),degree):
            for p in previous:
                v=reduce_row({tuple(sorted(m+n)):a for n,a in p.items()})
                if v:
                    lead=max(v,key=lambda n:tuple(n.count(i) for i in (w,z,k,y)))
                    a=v[lead]
                    basis.append((lead,{n:c/a for n,c in v.items()}))
    v=reduce_row(rest[167,(-62,27)])
    assert set(v)=={(),(y,)}
    return -v[()]/v[y,],solved,rest

def witness(keys,rows,F):
    Y,solved,rest=scalar_row(keys,rows)
    y,k,z,w=(keys.index(q) for q in [(42,6),(62,6),(63,7),(67,7)])
    rem={key:substitute(p,y,{():Y}) for key,p in rest.items()}
    def row(d):
        return next(p for (i,_),p in rem.items() if i==d)
    f=row(126)
    assert set(f)<={(),(z,),(z,z)} and f[z,z]
    B=extension(F,f.get((z,),0)/f[z,z],f.get((),0)/f[z,z])
    Z=B(F(0),F(1))
    def put_z(p):
        total={}
        for m,a in p.items():
            coeff=B(a)
            for _ in range(m.count(z)):coeff*=Z
            n=tuple(i for i in m if i!=z)
            total[n]=total.get(n,0)+coeff
        return {n:c for n,c in total.items() if c}
    lin=put_z(row(130))
    assert set(lin)<={(),(w,),(k,)} and lin[w,]
    W={m:-c/lin[w,] for m,c in lin.items() if m!=(w,)}
    eq=substitute(put_z(row(163)),w,W)
    assert set(eq)<={(),(k,),(k,k)} and eq[k,k]
    lift=lambda v:B(F(fmpz(v)))
    T=extension(lift,eq.get((k,),lift(0))/eq[k,k],eq.get((),lift(0))/eq[k,k])
    K=T(lift(0),lift(1))
    vals={y:T(B(Y)),z:T(Z),k:K,w:T(W.get((),lift(0)))+K*T(W.get((k,),lift(0)))}
    def value(p):
        total=T()
        for m,c in p.items():
            term=T(B(c))
            for j in m:term*=vals[j]
            total+=term
        return total
    for j,p in reversed(solved):vals[j]=value(p)
    assert len(vals)==len(keys) and all(not value(p) for p in rows.values())
    print('all deficit-167 equations vanish in the two monic quadratic quotients',flush=True)
    return vals,B,T,Y

def verify_pair(keys,rows,F,scalar,ev,base,limit=171):
    vals,B,T,Y=witness(keys,rows,F)
    choices={d:{j:T(B(c)) for j,c in v.items()} for d,v in base.items()}
    for idx,v in vals.items():
        d,j=keys[idx]
        layer=choices.setdefault(d,{})
        layer[j]=layer.get(j,T())+v
    @cache
    def coeff(c):return T(B(scalar(c)))
    fix=lambda n:T(B(F(fmpz(n))))
    defects={}
    continue_seed(limit,choices,lambda p:T(B(ev(p))),coeff,lambda a:a,defects,fix)
    assert all(d>167 for d,_ in defects)
    print('independent reconstruction through',limit,'nonzero rows',sorted(defects),flush=True)
    return choices,B,T,Y,defects

def verify_plane(keys,rows,F,H):
    """Exhibit a finite free family over the whole (41,43)-plane when (42,6)=H."""
    from check_quartic_167_scalar import group_prefix
    from flint.types._gr import gr_gr_mpoly_ctx
    R=gr_gr_mpoly_ctx.new(F,['U','V'])
    u,v=R.gens()
    early={(41,6):u,(42,6):R(H),(43,6):v}
    kept={(d,7) for d in range(63,132,4)}|{(d,6) for d in range(62,99,4)}
    fixed={i:early.get(q,R(0)) for i,q in enumerate(keys) if q not in kept}
    grouped=group_prefix(keys,rows,fixed,R)
    k,z,w=(keys.index(q) for q in [(62,6),(63,7),(67,7)])
    solved=[]
    remaining={}
    for row,poly in sorted(grouped.items()):
        for i,val in solved:poly=substitute(poly,i,val)
        if not poly:continue
        nonlinear={i for m in poly if len(m)>1 for i in m}
        pivots={m[0] for m in poly if len(m)==1}-nonlinear-{k,z,w}
        if pivots:
            i=max(pivots)
            inv=R(1/F(repr(poly[i,])))
            val={m:-a*inv for m,a in poly.items() if m!=(i,)}
            solved.append((i,val))
            remaining={d:q for d,p in remaining.items() if (q:=substitute(p,i,val))}
        else:
            assert row[0] not in remaining
            remaining[row[0]]=poly
    assert len(solved)==25
    f=remaining[126]
    assert set(f)<={(),(z,),(z,z)}
    inv=R(1/F(repr(f[z,z])))
    B=extension(R,f[z,]*inv,f[()]*inv)
    Z=B(R(0),R(1))
    def put_z(poly):
        out={}
        for m,c in poly.items():
            term=B(c)
            for _ in range(m.count(z)):term*=Z
            n=tuple(i for i in m if i!=z)
            out[n]=out.get(n,B())+term
        return {m:c for m,c in out.items() if c}
    lin=put_z(remaining[130])
    assert set(lin)<={(),(w,),(k,)}
    A,L,C=lin[w,],lin[k,],lin.get((),B())
    quad=put_z(remaining[163])
    q20,q11,q02=(quad.get(m,B()) for m in [(k,k),tuple(sorted((k,w))),(w,w)])
    D=q20*A*A-q11*A*L+q02*L*L
    assert not D.b
    inv=B(R(1/F(repr(D.a))))
    a,b=(q20*A-q11*L)*inv,q02*L*inv
    assert A*a+L*b==B(R(1))
    for d,poly in remaining.items():
        along=substitute(put_z(poly),k,{():-C*b,(-1,):A})
        along=substitute(along,w,{():-C*a,(-1,):-L})
        if d==163:
            assert set(along)<={(),(-1,),(-1,-1)} and along[-1,-1]==D
        else:assert not along
    return D.a

if __name__=='__main__':
    old,left=eliminate(compute(163,(None,40,None)))
    F,_,scalar,ev,base=reconstruction(old,classify(left))
    coords={(42,6)}|{(d,7) for d in range(63,132,4)}|{(d,6) for d in range(62,99,4)}
    keys,rows=response(F,scalar,ev,base,start=42,limit=167,coordinates=coords)
    verify_pair(keys,rows,F,scalar,ev,base)
