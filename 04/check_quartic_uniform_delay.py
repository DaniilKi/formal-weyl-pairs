"""Symbolic response of the high terminal layers to one normalized free coefficient."""
from collections import Counter, defaultdict
from functools import cache
from math import comb
from flint import fmpz, fmpq
from flint.types._gr import gr_gr_poly_ctx
from check_quartic_183_intersection import quartic_baseline
from check_quartic_origin_continuation import continue_seed, correction_matrix, K, DomainMatrix
from check_quartic_quantum import falling


def identity(c):return c


@cache
def context():
    F,scalar,evaluate,base,_,_=quartic_baseline()
    return F,gr_gr_poly_ctx.new(F),scalar,evaluate,base


@cache
def trunk(delay,bump=None):
    F,R,scalar,evaluate,base=context()
    choices={d:dict(row) for d,row in base.items()}
    if bump:
        d,j=bump
        row=choices.setdefault(d,{})
        row[j]=row.get(j,0)+1
    pair=[]
    assert continue_seed(delay,choices,evaluate,scalar,lambda x:x,None,
                         lambda n:F(fmpz(n)),terminal_pair=pair) is None
    if bump:
        original=trunk(delay)
        for op,group in zip(pair,original):
            for layer in group.values():
                for i,j,c in layer:op[i,j]=op.get((i,j),0)-c
    out=[]
    for op,w in zip(pair,(4,3)):
        group=defaultdict(list)
        for (i,j),c in op.items():
            h=w-4*i-3*j
            if c and 0<=h<=delay:group[h].append((i,j,c))
        if bump:assert all(h>=bump[0] for h in group)
        out.append(group)
    return out


def projection(first,column,delay,verbose=False,bump=None,save_head=False,impulses=()):
    F,R,scalar,_,_=context()
    z=R.gen()
    @cache
    def number(n):return R(F(fmpz(n)))
    zero,one=number(0),number(1)
    low=trunk(delay)
    if bump:
        assert 2*bump[0]>delay
        changed=trunk(delay,bump)
        head,head_den=short_head(first,column,delay-bump[0],impulses)

    def interpolate(vals):
        result=zero
        basis=one
        for i in range(len(vals)):
            result+=R(vals[0])*basis
            vals=[b-a for a,b in zip(vals,vals[1:])]
            basis=basis*(z-number(i))*R(F(fmpq(1,i+1)))
        return result

    @cache
    def matrix(h):
        samples=[]
        for n in range(8):
            q,p,rows,cols,piv,sel,_=correction_matrix(first+h+4*n,identity)
            mat=DomainMatrix([[cols[j].get(rows[i],K.zero) for j in piv] for i in sel],
                             (len(piv),len(piv)),K)
            det=mat.det()
            adj=[[scalar(c*det) for c in row] for row in mat.inv().to_list()]
            samples.append((scalar(det),adj))
        den=interpolate([v[0] for v in samples])
        adj=[[interpolate([v[1][i][j] for v in samples]) for j in range(len(sel))] for i in range(len(piv))]
        q,p,rows,cols,piv,sel,_=correction_matrix(first+h,identity)
        return q,p,rows,cols,piv,sel,den,adj

    @cache
    def factor(i,j,x,y,l,high_left):
        # The high monomial translates by u^(-z); momentum is fixed.
        def fall(a,high):
            if not high:return number(falling(a,l))
            result=one
            for s in range(l):result*=number(a-s)-z
            return result
        return number((-1)**l)*(number(comb(j,l))*fall(x,not high_left)
                                -number(comb(y,l))*fall(i,high_left))

    @cache
    def linear(k):
        return z+R(F(fmpq(k,3)))

    @cache
    def denominator(items):
        out=one
        for k,count in items:out*=linear(k)**count
        return out

    def expand(factors):
        return denominator(tuple(sorted(factors.items())))

    def cancel(values, factors):
        for k in list(factors):
            while factors[k] and all(not R.euclidean_rem(v,linear(k)) for v in values if v):
                values=[R.divexact(v,linear(k)) for v in values]
                factors[k]-=1
            if not factors[k]:del factors[k]
        return values

    # The proven minor factorization gives the possible denominator factors.
    denom=[]
    solutions=[]
    outputs={}
    for h in range(delay+1):
        if bump and h<bump[0]:
            solutions.append(({},{}))
            denom.append(Counter())
            continue
        q,p,rows,cols,piv,sel,det,adj=matrix(h)
        rhs=defaultdict(lambda:zero)
        common=Counter()
        for v in denom:common |= v
        sources=[(low,solutions,denom,h)]
        if bump:
            bound=h-bump[0]+1
            sources.append((changed,head,head_den,bound))
            for v in head_den[:bound]:common |= v
        for group,state,divisors,bound in sources:
            for r in range(bound):
                if not any(state[r]):continue
                diff=h-r
                scale=expand(common-divisors[r])
                for side in (0,1):
                    for l in range(1,2+diff//7):
                        for i,j,c in group[1-side].get(diff-7*(l-1),[]):
                            for (x,y),v in state[r][side].items():
                                key=(i+x-l,j+y-l)
                                f=factor(x,y,i,j,l,True) if side==0 else factor(i,j,x,y,l,False)
                                if f:rhs[key]+=R(c)*f*v*scale
        vals=[zero]*(len(q)+len(p))
        injections=[(0,column,1),*impulses] if not bump else []
        for offset,idx,amplitude in injections:
            if h!=offset:continue
            assert idx not in piv
            unit=number(amplitude)*expand(common)
            vals[idx]=det*unit
            cols1=correction_matrix(first+h+4,identity)[3]
            for i,key in enumerate(rows):
                c=scalar(cols[idx].get(key,K.zero))
                k1=(key[0]-1,key[1])
                c1=scalar(cols1[idx].get(k1,K.zero))
                rhs[key]+=unit*(R(c)+R(c1-c)*z)
        for idx,row in zip(piv,adj):
            vals[idx]=-sum((a*rhs[rows[i]] for i,a in zip(sel,row)),zero)
        # High rows (25,26,27) of every same-layer column vanish.
        for key in rows:
            if key[1]>=25 and rhs[key]:
                factors=common.copy()
                numerator,=cancel([rhs[key]],factors)
                outputs[h]=(numerator,expand(factors))
                n,d=outputs[h]
                n0=R.euclidean_rem(n,z)
                d0=R.euclidean_rem(d,z)
                if verbose:print("start",first,"delay",h,"momentum",key[1],"normalized",
                      repr(R.divexact(n,n0)), "/",repr(R.divexact(d,d0)),flush=True)
        residue=(first+h)%4
        origin=(59,59,60,61)[residue]+3*((first+h-84)//4)
        factors=Counter(range(origin,origin+6))
        unit=R.divexact(det,expand(factors))
        assert R.euclidean_rem(unit,z)==unit and unit
        vals=[R.divexact(v,unit) for v in vals]
        factors+=common
        vals=cancel(vals,factors)
        denom.append(factors)
        solutions.append(({k:v for k,v in zip(p,vals[len(q):]) if v},
                          {k:v for k,v in zip(q,vals) if v}))
    if save_head:return solutions,denom
    return outputs,R,F


@cache
def short_head(first,column,delay,impulses=()):
    return projection(first,column,delay,save_head=True,impulses=impulses)


def verify_first_delay():
    from check_quartic_prefix import response
    outputs,R,F=projection(87,7,34)
    assert set(outputs)=={34}
    n,d=outputs[34]
    z=R.gen()
    constant=R.divexact(R.euclidean_rem(n,z),R.euclidean_rem(d,z))
    normalized=(z+5)*(z+6)*(3*z+92)
    assert n*2760==d*constant*normalized
    _,scalar,ev,base,_,_=quartic_baseline()
    for sample in (0,3):
        start=87+4*sample
        _,rows=response(F,scalar,ev,base,start,start+34,{(start,7)})
        hits=[(key,p[(0,)]) for key,p in rows.items() if (0,) in p]
        assert len(hits)==1 and hits[0][0][0]==start+34 and hits[0][0][1][1]==25
        assert R(hits[0][1])*2760==constant*(sample+5)*(sample+6)*(3*sample+92)
    print('base slope',repr(constant),flush=True)


if __name__=='__main__':
    verify_first_delay()
