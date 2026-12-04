"""Coefficient projection of the last row using multiples of momentum-25 and -26 rows."""
from itertools import combinations_with_replacement
from functools import cache
from flint import fmpq,fmpq_poly,fmpz,nmod_mpoly_ctx
from flint.types._gr import gr_nf_ctx
from check_quartic_origin_continuation import continue_seed,correction_matrix
from check_quartic_seed_family import test,variables
import sympy as sp

TARGET=(167,(-62,27))

def scalar_projection(keys,rows,invert_unit,normalize=lambda v:v,bound=179,target=TARGET):
    """Return a polynomial equal to the target modulo previous rows. Division uses units only."""
    active=sorted({i for p in rows.values() for m in p for i in m})
    basis={}
    skipped=[]
    def order(m):return len(m),m
    def reduce(p):
        rest={}
        while p:
            m=max(p,key=order)
            a=p.pop(m)
            if m not in basis:
                rest[m]=a
                continue
            for n,c in basis[m].items():
                if n==m:continue
                p[n]=normalize(p.get(n,0)-a*c)
                if not p[n]:del p[n]
        return rest
    for (d,key),poly in sorted(rows.items()):
        if d>=target[0] or key[1] not in (25,26):continue
        budget=bound-d
        terms=[()]+[(i,) for i in active if keys[i][0]<=budget]
        terms += [(i,j) for i,j in combinations_with_replacement(active,2)
                  if keys[i][0]+keys[j][0]<=budget]
        for t in terms:
            row=reduce({tuple(sorted(m+t)):a for m,a in poly.items()})
            if not row:continue
            lead=max(row,key=order)
            inv=invert_unit(row[lead])
            if inv is None:
                skipped.append((d,t))
                continue
            basis[lead]={m:normalize(a*inv) for m,a in row.items()}
    return reduce(dict(rows.get(target,{}))),len(basis),skipped,() in basis

def group_prefix(keys,rows,parameters,cast):
    grouped={}
    for k,poly in rows.items():
        out={}
        for m,a in poly.items():
            n=tuple(i for i in m if i not in parameters)
            c=cast(a)
            for i in m:
                if i in parameters:c=c*parameters[i]
            out[n]=out.get(n,0)+c
        grouped[k]={m:a for m,a in out.items() if a}
    return grouped

@cache
def seed_graph():
    G=test(16,15,return_basis=True)
    return G,sp.groebner(list(G),*variables[::-1],domain=G.domain)

def seed_evaluator(seed,scalar,normalize):
    assert len(seed)==3
    point=dict(zip((variables[j] for j in (0,3,15)),seed))
    def terms(items,order):
        total=0
        for m,c in items:
            value=scalar(c)
            for v,e in zip(order,m):
                if e:value=normalize(value*point[v]**e)
            total=normalize(total+value)
        return total
    G,J=seed_graph()
    for g in J.polys:
        poly=g.rep.to_dict().copy()
        assert poly.pop(g.monoms()[0])==G.domain.one
        point[g.LM().as_expr()]=normalize(-terms(poly.items(),variables[::-1]))
    assert all(not terms(g.rep.to_dict().items(),variables) for g in G.polys)
    return lambda poly:terms(poly.to_dict().items(),variables)

def exact_rows(seed,early,F=None,root=None,start=45):
    from check_quartic_prefix import response
    if F is None:
        F=gr_nf_ctx.new(fmpq_poly([-6,0,1]))
        root=F.gen()
    assert root*root==6
    @cache
    def scalar(v):
        total=F(0)
        for r in v.to_list():
            total=total*root+F(fmpq(int(r.numerator),int(r.denominator)))
        return total
    evaluate=seed_evaluator([F(v) for v in seed],scalar,lambda a:a)
    choices={}
    for d in range(17,45):
        _,_,_,cols,piv,*_=correction_matrix(d,scalar)
        for j in range(len(cols)):
            if j not in piv:choices.setdefault(d,{})[j]=F(early(d,j))
    keys,rows=response(F,scalar,evaluate,choices,start=start,limit=167)
    return F,keys,rows

def exact_scalar(seed,early,F=None,root=None):
    """Evaluate at exact early inputs. A constant remainder certifies the scalar on this fibre."""
    _,keys,rows=exact_rows(seed,early,F,root)
    return scalar_projection(keys,rows,lambda a:1/a)

def second_prefix():
    from flint.types._gr import gr_gr_mpoly_ctx
    from check_quartic_167_trace import slope
    F,keys,rows=exact_rows((2,7,11),lambda d,j:d*d+3*j,start=41)
    R=gr_gr_mpoly_ctx.new(F,['H41','H42','H43'])
    params={i:R.gens()[d-41] for i,(d,j) in enumerate(keys) if d<=44}
    grouped=group_prefix(keys,rows,params,R)
    inverse=lambda v:None if 'H' in repr(v) else R(1/F(repr(v)))
    r,_,_,unit=scalar_projection(keys,grouped,inverse,bound=159,target=(147,(-57,27)))
    assert not unit and r=={():R(231)}
    r,n,skipped,unit=scalar_projection(keys,grouped,inverse)
    c=F('2169258157781667737851823822479269555944883/13940971389770496045248835155392*a'
        '-135616359012287102579569848070992161824586741/306701370574950912995474373418624')
    a=slope(lambda m,n:F(fmpq(m,n)),F.gen())
    assert not unit and n==145 and not skipped and r=={():R(a)*R.gens()[1]+R(c)}
    return c

def specialized_rows(p,root,seed,early):
    """Specialize the three seed inputs and every free coefficient through 44, over F_p."""
    assert root**2%p==6
    @cache
    def scalar(v):
        total=0
        for r in v.to_list():total=(total*root+int(r.numerator)*pow(int(r.denominator),-1,p))%p
        return total
    evaluate=seed_evaluator(seed,scalar,lambda a:a%p)
    keys=[];choices={}
    for d in range(17,168):
        _,_,_,cols,piv,*_=correction_matrix(d,scalar)
        for j in range(len(cols)):
            if j in piv:continue
            if d<45:
                choices.setdefault(d,{})[j]=early(d,j)%p
            else:keys.append((d,j))
    R=nmod_mpoly_ctx.get(tuple(f'v{i}' for i in range(len(keys))),p)
    for (d,j),v in zip(keys,R.gens()):choices.setdefault(d,{})[j]=v
    errors={}
    norm=lambda x:x%p if isinstance(x,int) else x
    continue_seed(167,choices,evaluate,
                  scalar,norm,errors,lambda n:n%p)
    rows={}
    for key,poly in errors.items():
        if isinstance(poly,int):
            rows[key]={():poly}
        else:
            rows[key]={tuple(i for i,e in enumerate(m) for _ in range(e)):int(c)
                       for m,c in poly.terms()}
    return keys,rows

def verify_archive40(F,keys,rows):
    from pathlib import Path
    import gzip,json
    from flint.types._gr import gr_gr_mpoly_ctx
    ring=gr_gr_mpoly_ctx.new(F,['H41','H42','H43'])
    inputs={i:ring.gens()[d-41] for i,(d,j) in enumerate(keys) if d<=44}
    grouped=group_prefix(keys,rows,inputs,ring)
    def inverse(a):
        return None if 'H' in repr(a) else ring(1/F(repr(a)))
    r,n,skipped,unit=scalar_projection(keys,grouped,inverse)
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_168_tower.json.gz').read_bytes()))
    root=F(data['sqrt6'])
    h,*tail=data['nonpivot']['42']['6']
    assert all(not F(c) for c in tail)
    slope=(F('4986819005910345345662976/62181793391692788127')
           -root*F('18285003021671266267430912/1057090487658777398159'))
    assert n==145 and not skipped and not unit
    assert r=={():ring(slope)*(ring.gens()[1]-ring(F(h)))}
    from check_quartic_167_projection import verify_plane
    verify_plane(keys,rows,F,F(h))
    return slope

if __name__=='__main__':
    import sys
    if sys.argv[1:]==['archive40']:
        from check_quartic_seed_plane import compute,eliminate,classify,reconstruction
        from check_quartic_prefix import response
        old,left=eliminate(compute(163,(None,40,None)))
        F,_,scalar,ev,choices=reconstruction(old,classify(left))
        keys,rows=response(F,scalar,ev,choices,start=41,limit=167)
        print('archived prefix affine slope:',verify_archive40(F,keys,rows))
    elif sys.argv[1:]==['second']:
        print('independent prefix constant:',second_prefix())
    else:
        r,n,skipped,unit=exact_scalar((2,7,11),lambda d,j:d*d+3*j)
        assert n==145 and not skipped and not unit and set(r)=={()}
        print('exact scalar for (2,7,11):',r[()])
