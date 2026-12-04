"""Measure the momentum-27 response after cancelling the two lower rows at a good place."""
import argparse
from flint import nmod_poly
from check_quartic_204_place import reconstruct, P
from check_quartic_origin_continuation import continue_seed


def measure(D,H,point):
    assert D%4 in (1,3) and 2*(D-68)>D+H and H+68<=204
    sc,ev,old=point
    choices={d:dict(v) for d,v in old.items()}
    first=D-68
    keys=[(D,6)]
    keys.extend((d,6) for d in range(first,D+H-67) if d%4==2)
    keys.extend((d,7) for d in range(first,D+H-33) if d%4==3)
    # Each tag is used only linearly below this cutoff, by the displayed inequality.
    for i,(d,j) in enumerate(keys):
        layer=choices.setdefault(d,{})
        layer[j]=nmod_poly([layer.get(j,0)]+[0]*i+[1],P)
    residual={}
    continue_seed(D+H,choices,ev,sc,lambda v:v%P if isinstance(v,int) else v,
                  residual,lambda n:n%P)
    vectors={}
    for i,k in enumerate(keys):
        col={d:int(v[i+1]) for (d,(_,j)),v in residual.items()
             if isinstance(v,nmod_poly) and v[i+1]}
        assert all(limit%4!=0 for limit in col)
        vectors[k]=col
    def cancel(v,w,d):
        c=-v.get(d,0)*pow(w[d],-1,P)%P
        for t,b in w.items():v[t]=(v.get(t,0)+c*b)%P
    for s,j in keys:
        if j!=6 or s==D:continue
        v=vectors[s,j]
        for d in range(s,s+68):
            if d%4==1 and v.get(d,0):
                w=vectors[d-34,7]
                assert min(w)==d
                cancel(v,w,d)
        assert min(k for k,val in v.items() if val)==s+68
    v=vectors[D,6]
    for d in range(D,D+H+1):
        if d%4 in (1,2) and v.get(d,0):
            w=vectors[(d-34,7) if d%4==1 else (d-68,6)]
            assert min(k for k,val in w.items() if val)==d
            cancel(v,w,d)
    hits={t-D:c for t,c in sorted(v.items()) if c}
    assert all((D+t)%4==3 for t in hits)
    print('D',D,'H',H,'compensated nonzero offsets',hits,flush=True)
    return hits


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('D',type=int,nargs='*',default=[281])
    parser.add_argument('--horizon',type=int,default=130)
    parser.add_argument('--repaired-208',action='store_true')
    args=parser.parse_args()
    point=reconstruct(208,True) if args.repaired_208 else reconstruct()
    for d in args.D:
        hits=measure(d,args.horizon,point)
        if args.horizon==130 and (d==281 or (d==285 and not args.repaired_208)):
            assert hits=={130:{281:300,285:605}[d]}
