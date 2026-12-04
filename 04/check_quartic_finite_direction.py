"""Check the entire finite correction as a polynomial in its amplitude modulo 1031."""
import argparse
import json
from pathlib import Path
from flint import nmod_mpoly_ctx
from check_quartic_204_place import P,place
from check_quartic_origin_continuation import continue_seed
from check_quartic_prefix import substitute

def check(d, data, scalar, ev, slope):
    end=d+130
    assert d%4==1 and end<=data['through']
    choices={int(s):{int(j):v for j,v in row.items()} for s,row in data['nonpivot'].items()}
    coords=sorted([(s,7) for s in range(d+14,end-33,4)]+[(s,6) for s in range(d+9,end-67,4)])
    R=nmod_mpoly_ctx.get(tuple([f'x{i}' for i in range(len(coords))]+['w']),P)
    w=R.gen(len(coords))
    for (s,j),val in zip([(d,6),(d+5,6),(d+10,7),*coords],[w,3*w,3*w,*R.gens()[:-1]]):
        row=choices.setdefault(s,{})
        row[j]=row.get(j,0)+val
    errors={}
    continue_seed(end,choices,ev,scalar,lambda v:v%P if isinstance(v,int) else v,errors,lambda n:n%P)
    def mod(poly):return {m:c%P for m,c in poly.items() if c%P}
    pivots=[]; rest={}
    for row,v in sorted(errors.items()):
        assert not isinstance(v,int)
        poly={tuple(i for i,k in enumerate(m) for _ in range(k)):int(c) for m,c in v.to_dict().items()}
        for i,a in pivots:poly=mod(substitute(poly,i,a))
        if not poly:continue
        candidates={m[0] for m in poly if len(m)==1 and m[0]<len(coords)}-{i for m in poly if len(m)>1 for i in m}
        if row[1][1] in (25,26) and candidates:
            i=max(candidates);c=poly.pop((i,))
            a=mod({m:-v*pow(c,-1,P) for m,v in poly.items()})
            pivots.append((i,a))
            rest={r:mod(substitute(p,i,a)) for r,p in rest.items()}
        else:rest[row]=poly
    rest={r:v for r,v in rest.items() if v}
    assert len(pivots)==len(coords)
    assert rest=={(end,((-end-81)//4,27)):{(len(coords),):slope}}
    print("all earlier changes zero, row",end,"equals",slope,"times arbitrary w",flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',nargs='*',type=int,default=[85,97])
    args=parser.parse_args()
    here=Path(__file__).parent
    data=json.loads((here/'quartic_424_mod1031.json').read_text())
    slopes={d:s for d,s,_,_ in json.loads((here/'quartic_424_slopes_mod1031.json').read_text())}
    scalar,ev,_=place(check_repair77=True)
    for d in args.inputs:check(d,data,scalar,ev,slopes[d])
