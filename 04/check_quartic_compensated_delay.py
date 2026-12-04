"""Eliminate the earlier momentum-25 responses and test the next high row."""
import json
from pathlib import Path
from flint import fmpq
from check_quartic_183_intersection import quartic_baseline
from check_quartic_uniform_delay import projection,context
from check_quartic_origin_continuation import correction_matrix
from check_quartic_prefix import response


def verify(cache_dir=None, vary_trunk=False):
    F,R,scalar,_,_=context()
    z=R.gen(); zero,one=R(0),R(1)
    def read(first,column,delay,name):
        path=cache_dir/name if cache_dir else None
        if path and path.exists():
            data=json.loads(path.read_text())
        else:
            v,_,_=projection(first,column,delay)
            data={h:[repr(n),repr(d)] for h,(n,d) in v.items()}
            if path:path.write_text(json.dumps(data))
        return {int(h):(R(n),R(d)) for h,(n,d) in data.items()}
    a=read(86,6,68,'quartic-uniform6-68.json')
    b=read(91,7,63,'quartic-uniform7-63.json')
    def shift(poly,step):
        if not step:return poly
        coeff=[]
        while poly:
            poly,c=R.euclidean_divrem(poly,z)
            coeff.append(c)
        out=zero
        for c in reversed(coeff):out=out*(z+step)+c
        return out
    def simp(n,d):
        if not n:return zero,one
        # All possible nonconstant denominator factors come from minor roots
        # and from the translated, factored cubic controlling momentum 25.
        c=R.euclidean_rem(d,z)
        n,d=R.divexact(n,c),R.divexact(d,c)
        for k in range(1,220):
            if d==one:break
            f=one+z*R(F(fmpq(3,k)))
            while not R.euclidean_rem(d,f):
                if R.euclidean_rem(n,f):break
                n,d=R.divexact(n,f),R.divexact(d,f)
        return n,d
    def compensated(a,b):
        remaining=dict(a)
        for sh in range(0,8):
            h=39+4*sh; offset=h-34
            n,d=remaining.get(h,(zero,one))
            if not n:continue
            p,q=(shift(v,sh) for v in b[34])
            n,d=simp(-n*q,d*p)
            for k,(p,q) in b.items():
                out=offset+k
                if out>68:continue
                p,q=shift(p,sh),shift(q,sh)
                x,y=remaining.get(out,(zero,one))
                remaining[out]=simp(x*d*q+n*p*y,y*d*q)
            assert not remaining[h][0]
        support={h for h,(n,_) in remaining.items() if n}
        assert support=={68}
        n,d=remaining[68]
        c=R.divexact(R.euclidean_rem(n,z),R.euclidean_rem(d,z))
        return n,d,c

    n,d,c=compensated(a,b)
    print('normalized 68 numerator',repr(R.divexact(n,R.euclidean_rem(n,z))),flush=True)
    print('normalized 68 denominator',repr(R.divexact(d,R.euclidean_rem(d,z))),flush=True)
    print('constant',repr(c),flush=True)

    norm=(z+8)*(z+9)*(z+10)*(z+11)*(z+39)
    assert n*308880==d*c*norm
    if vary_trunk:
        def combine(base,extra):
            out=dict(base)
            for h,(n,d) in extra.items():
                p,q=out.get(h,(zero,one))
                out[h]=simp(p*d+n*q,q*d)
            return out
        for low_d in range(52,69):
            _,_,_,cols,piv,*_=correction_matrix(low_d,scalar)
            for j in range(len(cols)):
                if j in piv:continue
                bump=(low_d,j)
                da=projection(86,6,68,bump=bump)[0]
                db=projection(91,7,63,bump=bump)[0] if low_d<=63 else {}
                n1,d1,_=compensated(combine(a,da),combine(b,db))
                assert n1*d==n*d1,bump
                print('trunk direction verified',bump,flush=True)

    # Compare two finite changes directly with full normalized recurrences.
    FF,sc,ev,base,_,_=quartic_baseline()
    for sample in (0,13):
        start=86+4*sample
        choices={d:dict(row) for d,row in base.items()}
        if sample:
            for low_d in range(52,69):
                _,_,_,cols,piv,*_=correction_matrix(low_d,sc)
                for j in range(len(cols)):
                    if j not in piv:choices.setdefault(low_d,{})[j]=FF(low_d+j)
        coords={(start,6)}|{(d,7) for d in range(start+5,start+34,4)}
        keys,rows=response(FF,sc,ev,choices,start,start+68,coords)
        changes={keys.index((start,6)):FF(1)}
        hits=[]
        for (layer,(_,momentum)),poly in sorted(rows.items()):
            assert all(len(mon)<=1 for mon in poly)
            v=sum((poly.get((idx,),FF(0))*val for idx,val in changes.items()),FF(0))
            next_key=(layer-34,7)
            if momentum==25 and next_key in coords:
                idx=keys.index(next_key)
                changes[idx]=-v/poly[idx,]
            elif v:
                hits.append((layer,momentum,R(F(repr(v)))))
        assert len(hits)==1
        layer,momentum,v=hits[0]
        assert (layer,momentum)==(start+68,26)
        assert v*308880==c*(sample+8)*(sample+9)*(sample+10)*(sample+11)*(sample+39)
        print('direct full-recurrence check',layer,flush=True)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache-dir',type=Path)
    p.add_argument('--vary-trunk',action='store_true')
    args=p.parse_args()
    verify(args.cache_dir,args.vary_trunk)
