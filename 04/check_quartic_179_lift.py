"""Eliminate the later pivot equations before testing the resonant row at 179."""
from check_quartic_prefix import substitute
from sympy.polys.rings import ring
from sympy.polys.groebnertools import groebner
from check_quartic_167_tangent import coefficients
import sympy as sp

def reduce_rows(keys,rows,F):
    y,k,z,w=(keys.index(q) for q in [(58,6),(62,6),(63,7),(67,7)])
    solved=[];rest={}
    for key,p in sorted(rows.items()):
        eq=substitute(substitute(p,z,{(z,):F(1),(y,):F(1)}),w,{(w,):F(1),(k,):F(1)})
        for i,v in solved:eq=substitute(eq,i,v)
        if not eq:continue
        nonlinear={i for m in eq if len(m)>1 for i in m}
        pivots={m[0] for m in eq if len(m)==1}-nonlinear-{z,w}
        if pivots:
            i=max(pivots);a=eq.pop((i,))
            v={m:-c/a for m,c in eq.items()}
            solved.append((i,v))
            rest={d:q for d,old in rest.items() if (q:=substitute(old,i,v))}
        else:rest[key[0]]=eq
    assert all(i in (z,w) for eq in rest.values() for m in eq for i in m)
    return solved,rest,z,w

def basis(keys,rows,F,modulus):
    solved,rest,z,w=reduce_rows(keys,rows,F)
    print('remaining bivariate equations',[(d,len(p),max(len(m) for m in p)) for d,p in rest.items()],flush=True)
    t=sp.Symbol('b')
    K=sp.QQ.alg_field_from_poly(sp.Poly(sum(sp.Rational(a)*t**i for i,a in enumerate(modulus)),t),alias='b')
    R,W,Z=ring('w,z',K,order='lex')
    def coeff(c):return K.new([sp.QQ(v.numerator,v.denominator) for v in reversed(coefficients(repr(c)))])
    eqs=[R.from_dict({(m.count(w),m.count(z)):coeff(c) for m,c in q.items()}) for q in rest.values()]
    G=groebner(eqs,R)
    print('leading monomials',[g.LM for g in G],flush=True)
    assert all(not p.rem(G) for p in eqs)
    return solved,rest,z,w,G

def encode_solution(keys,rows,F,base,data):
    from flint import fmpq
    from flint.types._gr import gr_gr_poly_ctx
    solved,rest,z,w,G=basis(keys,rows,F,data['quartic_modulus'])
    assert [g.LM for g in G]==[(1,0),(0,6)]
    R=gr_gr_poly_ctx.new(F)
    x=R.gen()
    def coefficient(c):
        value=F(0)
        for r in c.to_list():
            value=value*F.gen()+F(fmpq(int(r.numerator),int(r.denominator)))
        return R(value)
    modulus=sum(coefficient(c)*x**j for (i,j),c in G[1].items())
    assert all(i==0 for i,j in G[1])
    def red(v):return R.euclidean_rem(v,modulus)
    vals={z:x,w:-sum(coefficient(c)*x**j for (i,j),c in G[0].items() if not i)}
    def evaluate(poly):
        out=R(0)
        for m,c in poly.items():
            term=R(c)
            for i in m:term=red(term*vals[i])
            out+=term
        return out
    for i,poly in reversed(solved):vals[i]=evaluate(poly)
    y,k=(keys.index(q) for q in [(58,6),(62,6)])
    vals[z]+=vals[y];vals[w]+=vals[k]
    assert len(vals)==len(keys) and all(not evaluate(p) for p in rows.values())
    choices={d:{j:R(c) for j,c in v.items()} for d,v in base.items()}
    for i,c in vals.items():
        d,j=keys[i];q=choices.setdefault(d,{})
        q[j]=q.get(j,0)+c
    return modulus,choices

def make(raw_diagonal=None,raw_rows=None,through=180):
    assert through in (180,182)
    import gzip,json
    from pathlib import Path
    from check_quartic_seed_plane import compute,eliminate,classify,reconstruction
    from check_quartic_prefix import response
    old,left=eliminate(raw_diagonal if raw_diagonal is not None else compute(163,(None,40,None)))
    F,_,scalar,ev,base=reconstruction(old,classify(left))
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    for d in (42,46,50):base.setdefault(d,{})[6]=F(data['nonpivot'][str(d)]['6'][0])
    if raw_rows is None:
        coords={(d,7) for d in range(63,144+(4 if through==182 else 0),4)}|{(d,6) for d in range(58,111+(4 if through==182 else 0),4)}
        keys,rows=response(F,scalar,ev,base,start=58,limit=through,coordinates=coords)
    else:
        import ast
        keys,rr=raw_rows;keys=list(map(tuple,keys))
        rows={ast.literal_eval(k):{ast.literal_eval(m):F(c) for m,c in q.items()} for k,q in rr.items()}
    modulus,choices=encode_solution(keys,rows,F,base,data)
    archive={k:data[k] for k in ['quartic_modulus','sqrt6','seed_coordinates']}
    archive.update(sextic_modulus=repr(modulus),valid_through=through,
                   nonpivot={d:{j:repr(v) for j,v in row.items()} for d,row in choices.items()})
    dest=Path(__file__).with_name(f'quartic_{through}_sextic.json.gz')
    dest.write_bytes(gzip.compress(json.dumps(archive,separators=(',',':')).encode(),mtime=0))
    print('archived characteristic-zero sextic solution',dest.stat().st_size,flush=True)

if __name__=='__main__':
    import argparse,ast,json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through',type=int,choices=(180,182),default=180)
    parser.add_argument('--diagonal',type=Path)
    parser.add_argument('--rows',type=Path)
    args=parser.parse_args()
    diagonal=None
    if args.diagonal:
        diagonal={ast.literal_eval(k):v for k,v in json.loads(args.diagonal.read_text()).items()}
    make(diagonal,json.loads(args.rows.read_text()) if args.rows else None,args.through)
