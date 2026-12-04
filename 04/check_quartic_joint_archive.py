"""Pack the joint solution, check its field degree, and reconstruct the original equations."""
import argparse
import gzip
import json
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz, nmod_poly
from flint.types._gr import gr_nf_ctx, gr_gr_poly_ctx
from check_quartic_167_scalar import seed_evaluator
from check_quartic_167_tangent import coefficients
from check_quartic_origin_continuation import continue_seed
from check_quartic_seed_plane import ordinary_check


def contexts(data):
    field = gr_nf_ctx.new(fmpq_poly([fmpq(v) for v in data['quartic_modulus']]))
    return field, gr_gr_poly_ctx.new(field)


def pack(log, archive):
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    field, ring=contexts(data)
    choices={}
    for sd,row in data['nonpivot'].items():
        if int(sd)>=62:
            continue
        choices[sd]={}
        for j,v in row.items():
            assert not any(field(s) for s in v[1:])
            choices[sd][j]=ring(field(v[0]))
    seen=set()
    for line in log.read_text().splitlines():
        if line.startswith('MODULUS '):
            modulus=ring(line[8:].replace('x67','x'))
        if line.startswith('CHANGE '):
            _,d,j,text=line.split(' ',3)
            assert (d,j) not in seen
            seen.add((d,j))
            layer=choices.setdefault(d,{})
            layer[j]=layer.get(j,0)+ring(text.replace('x67','x'))
    assert len(seen)==44
    payload={k:data[k] for k in ('seed_coordinates','sqrt6','quartic_modulus')}
    payload.update(valid_through=192,sextic_modulus=repr(modulus),
                   nonpivot={d:{j:repr(v) for j,v in row.items()} for d,row in choices.items()})
    archive.write_bytes(gzip.compress(json.dumps(payload,separators=(',',':')).encode(),mtime=0))


def verify(archive,ordinary):
    data=json.loads(gzip.decompress(archive.read_bytes()))
    field,ring=contexts(data)
    modulus=ring(data['sextic_modulus'])
    p,b=1033,488
    def reduce_coeff(q):
        return int(q.numerator)*pow(int(q.denominator),-1,p)%p
    quartic=fmpq_poly([fmpq(c) for c in data['quartic_modulus']])
    factors=quartic.factor()[1]
    assert quartic.degree()==4 and len(factors)==1 and factors[0][0].degree()==4
    f=nmod_poly([reduce_coeff(c) for c in quartic.coeffs()],p)
    assert f(b)==0 and f.derivative()(b)
    v=modulus
    coeff=[]
    for _ in range(7):
        v,c=ring.euclidean_divrem(v,ring.gen())
        coeff.append(sum(reduce_coeff(q)*b**i for i,q in enumerate(coefficients(repr(c).strip('()'))))%p)
    assert not v and coeff==[724,33,504,852,271,652,1]
    g=nmod_poly(coeff,p)
    assert g.factor()[1]==[(g,1)]
    print('absolute field degree 24',flush=True)
    root=field(data['sqrt6'])
    assert root*root==6
    @cache
    def scalar(c):
        out=field(0)
        for v in c.to_list():
            out=out*root+field(fmpq(int(v.numerator),int(v.denominator)))
        return ring(out)
    def integer(n):return ring(field(fmpz(n)))
    def reduce(v):return ring.euclidean_rem(integer(v) if isinstance(v,int) else v,modulus)
    ev=seed_evaluator([ring(field(data['seed_coordinates'][i])) for i in (0,3,15)],scalar,reduce)
    choices={int(d):{int(j):ring(v) for j,v in row.items()} for d,row in data['nonpivot'].items()}
    residual, pair={},[]
    continue_seed(195,choices,ev,scalar,reduce,residual,integer,terminal_pair=pair)
    assert all(d>192 for d,_ in residual)
    print('nonzero rows through 195',sorted(residual),flush=True)
    if ordinary:
        defect=residual[195,(-69,27)]
        ordinary_check(pair,defect,integer,15,reduce)


def modular_check(archive,tangent=False):
    import sys
    sys.set_int_max_str_digits(100000)
    from fractions import Fraction
    from check_quartic_167_tangent import rational
    data=json.loads(gzip.decompress(archive.read_bytes()))
    _,ring=contexts(data)
    prime,b,z=1031,712,851
    def base(s):return sum(rational(q,prime)*b**i for i,q in enumerate(coefficients(s)))%prime
    def decode(s):
        c=ring.euclidean_rem(ring(s),ring.gen()-z)
        return base(repr(c).strip('()'))
    assert sum(rational(Fraction(c),prime)*b**i for i,c in enumerate(data['quartic_modulus']))%prime==0
    assert decode(data['sextic_modulus'])==0
    root=base(data['sqrt6'])
    @cache
    def scalar(c):
        v=0
        for q in c.to_list():v=(v*root+rational(q,prime))%prime
        return v
    def red(v):return int(v)%prime
    ev=seed_evaluator([base(data['seed_coordinates'][i]) for i in (0,3,15)],scalar,red)
    choices={int(d):{int(j):decode(v) for j,v in row.items()} for d,row in data['nonpivot'].items()}
    residual,pair={},[]
    continue_seed(195,choices,ev,scalar,red,residual,red,terminal_pair=pair)
    assert all(d>192 for d,_ in residual)
    defect=residual[195,(-69,27)]
    assert residual=={(193,(-67,25)):395,(194,(-68,26)):107,(195,(-69,27)):714}
    print("finite field",prime,"roots",b,z,"rows",residual,flush=True)
    if tangent:
        from check_quartic_167_tangent import linearized_projection
        local=dict(data,nonpivot=choices)
        target=(195,(-69,27))
        names,rows=linearized_projection(local,prime,base,int,target,residual,(b,z))
        allowed=[i for i,k in enumerate(names) if isinstance(k,tuple) and
                 ((k[1]==7 and k[0] in range(127,160,4)) or
                  (k[1]==6 and k[0]==126))]
        pivots=[]
        for key,row in sorted(rows.items()):
            if key==target:continue
            rhs=-residual.get(key,0)
            v=[row[i] for i in allowed]
            for pos,old,val in pivots:
                c=v[pos]
                rhs=(rhs-c*val)%prime
                v=[(a-c*b)%prime for a,b in zip(v,old)]
            pos=next((i for i,c in enumerate(v) if c),None)
            if pos is None:
                assert rhs%prime==0
                continue
            inv=pow(v[pos],-1,prime)
            pivots.append((pos,[c*inv%prime for c in v],rhs*inv%prime))
        changes=[0]*len(allowed)
        for pos,row,rhs in reversed(pivots):
            changes[pos]=(rhs-sum(a*b for a,b in zip(row,changes)))%prime
        for idx,value in zip(allowed,changes):
            d,j=names[idx]; layer=choices.setdefault(d,{})
            layer[j]=(layer.get(j,0)+value)%prime
        repaired={}
        continue_seed(195,choices,ev,scalar,red,repaired,red)
        assert repaired=={target:714}
        print("after late repairs",repaired,flush=True)
        linearized_projection(local,prime,base,int,target,repaired,(b,z))
    from flint import nmod
    def field(v):return nmod(int(v),prime)
    pair=[{key:field(v) for key,v in op.items()} for op in pair]
    ordinary_check(pair,field(defect),field,15,field)


def check_projected(archive, projected):
    import re
    data=json.loads(gzip.decompress(archive.read_bytes()))
    base=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    F,R=contexts(data);g=R(data['sextic_modulus'])
    s=projected.read_text()
    point={}
    for D,j,c in re.findall(r'PrintLn "CHANGE (\d+) (\d+) ",(c\d+);',s):
        orig=base['nonpivot'].get(D,{}).get(j,['0'])[0] if int(D)<62 else '0'
        point[c]=R(data['nonpivot'][D][j])-R(F(orig))
    for c,x in re.findall(r'(c\d+):=NF\((x\d+),J\);',s):point[x]=point[c]
    @cache
    def prod(names):
        if not names:return R(1)
        return R.euclidean_rem(prod(names[:-1])*point[names[-1]],g)
    def evaluate(expr):
        if expr=='zero(R)':return R(0)
        v=R(0)
        for term in re.split(r'\+(?=\()',expr):
            hit=re.fullmatch(r'\((.*)\)((?:\*[cx]\d+)*)',term)
            assert hit,term[:100]
            v+=R(F(hit[1]))*prod(tuple(re.findall(r'[cx]\d+',hit[2])))
        return v
    rows=s.split('L:=[',1)[1].split('];',1)[0].split(',\n')
    for expr in rows:assert not evaluate(expr)
    print(len(rows),'projected rows vanish exactly',flush=True)
    count=0
    for c,expr in re.findall(r'^(c\d+):=NF\((.*),J\);$',s,re.M):
        if expr.startswith('x'):continue
        assert evaluate(expr)==point[c]
        count+=1
    assert len(rows)==17 and count==37 and len(point)==51
    print(count,'pivot identities verified against archived inputs',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive',type=Path)
    parser.add_argument('--from-log',type=Path)
    parser.add_argument('--ordinary',action='store_true')
    parser.add_argument('--modular',action='store_true')
    parser.add_argument('--tangent',action='store_true')
    parser.add_argument('--projected',type=Path)
    args=parser.parse_args()
    if args.from_log:pack(args.from_log,args.archive)
    if args.projected:check_projected(args.archive,args.projected)
    elif args.modular or args.tangent:modular_check(args.archive,args.tangent)
    else:verify(args.archive,args.ordinary)
