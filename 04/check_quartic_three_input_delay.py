"""Check the lower rows for the 1,3,3 direction, uniformly in the input index."""
import argparse
import json
from functools import cache
from pathlib import Path
from flint import fmpq
from check_quartic_uniform_delay import context,projection
from check_quartic_origin_continuation import correction_matrix

def verify(directory, vary):
    F,R,sc,_,_=context()
    z=R.gen()
    one=R(1)
    @cache
    def raw(first,column,horizon,bump=None):
        path=directory/f"quartic-three-{first}-{horizon}-{bump}.json"
        if path.exists():
            return {int(h):(R(n),R(d)) for h,(n,d) in json.loads(path.read_text()).items()}
        impulses=((5,6,3),(10,7,3)) if first==85 else ()
        v=projection(first,column,horizon,bump=bump,impulses=impulses)[0]
        path.write_text(json.dumps({h:(repr(n),repr(d)) for h,(n,d) in v.items()}))
        return v
    def translated(v,i):
        if not i:return v
        coeff=[]
        while v:
            v,c=R.euclidean_divrem(v,z)
            coeff.append(c)
        result=R(0)
        for c in reversed(coeff):result=result*(z+i)+c
        return result
    def add(a,b):
        n,d=a;m,q=b
        if d==q:return n+m,d
        return n*q+m*d,d*q
    def plus(poly,mon,value):
        if not value[0]:return
        if mon in poly:value=add(poly[mon],value)
        if value[0]:poly[mon]=value
        else:poly.pop(mon,None)
    def family(first,column,horizon):
        rows={h:{():c} for h,c in raw(first,column,horizon).items()}
        if vary:
            for d in range(52,horizon+1):
                _,_,_,cols,piv,*_=correction_matrix(d,sc)
                for j in range(len(cols)):
                    if j in piv:continue
                    bump=(d,j)
                    changed=raw(first,column,horizon,bump)
                    for h,c in changed.items():
                        plus(rows.setdefault(h,{}),(bump,),c)
        return rows
    a=family(85,6,73)
    assert not any(a.get(h) for h in range(51))
    b=family(99,7,59)
    assert set(b[34])=={()}
    for h in range(74):
        v=a.get(h,{})
        if not v:continue
        if h%4==0:
            assert h>=48,("early 25",h)
            steps=(h-48)//4
            n,d=(translated(t,steps) for t in b[34][()])
            amplitudes={m:(-x*d,y*n) for m,(x,y) in v.items()}
            for off,ws in b.items():
                target=h-34+off
                if target>73:continue
                for mono,(p,q) in ws.items():
                    p,q=translated(p,steps),translated(q,steps)
                    for m,(x,y) in amplitudes.items():
                        plus(a.setdefault(target,{}),tuple(sorted(m+mono)),(p*x,q*y))
            assert not a[h]
        elif h%4==1:
            assert not v,("uncancelled 26",h,list(v))
    print("all lower rows vanish through relative layer 73; earliest permitted extra input is at +14; varying trunk",vary,flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--vary',action='store_true')
    args=parser.parse_args()
    verify(args.directory,args.vary)
