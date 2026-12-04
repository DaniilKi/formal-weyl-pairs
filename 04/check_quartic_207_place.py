"""Test the first remaining scalar on the repaired 206 jet at its good prime."""
from flint import nmod_poly
from check_quartic_204_place import P, reconstruct
from check_quartic_origin_continuation import continue_seed


def repair_206(point):
    scalar,ev,choices=point
    keys=[(138,6)]+[(d,7) for d in range(143,172,4)]
    trial={d:dict(v) for d,v in choices.items()}
    for i,(d,j) in enumerate(keys):
        row=trial.setdefault(d,{})
        row[j]=nmod_poly([row.get(j,0)]+[0]*i+[1],P)
    rows={}
    normalize=lambda v:v%P if isinstance(v,int) else v
    continue_seed(207,trial,ev,scalar,normalize,rows,lambda n:n%P)
    change=[0]*len(keys)
    for d in range(177,206,4):
        value=rows[d,((-d-75)//4,25)]
        i=keys.index((d-34,7))
        change[i]=(-int(value[1])-sum(int(value[k+1])*change[k] for k in range(1,len(keys))))*pow(int(value[i+1]),-1,P)%P
    # change[0]=1 generates the compensated 26 direction.
    change[0]=1
    row=rows[206,(-71,26)]
    slope=sum(int(row[k+1])*v for k,v in enumerate(change))%P
    # Remove 205 first, then correct 206 without affecting the repaired 205 row.
    w=rows[205,(-70,25)]
    delta=-int(w[0])*pow(int(w[len(keys)]),-1,P)%P
    magnitude=-(int(row[0])+delta*int(row[len(keys)]))*pow(slope,-1,P)%P
    change=[v*magnitude%P for v in change]
    change[-1]=(change[-1]+delta)%P
    for (d,j),v in zip(keys,change):
        layer=choices.setdefault(d,{})
        layer[j]=(layer.get(j,0)+v)%P
    check={}
    continue_seed(207,choices,ev,scalar,normalize,check,lambda n:n%P)
    assert check=={(207,(-72,27)):61}
    print('207 residual',check,'late changes',list(zip(keys,change)),flush=True)
    return check


if __name__=='__main__':
    repair_206(reconstruct())
