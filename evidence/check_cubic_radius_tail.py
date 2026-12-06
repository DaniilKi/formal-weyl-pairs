"""Certified complex convergence radii by an all-index majorant about a fixed finite jet."""
from argparse import ArgumentParser
from math import comb
from flint import fmpq, fmpq_mat, fmpq_poly
from check_cubic_convergence import (DATA, ROWS, SLOTS, T, ZERO, comm, conv,
                                    interpolate, linear_matrix, principal, seeds, triple, weight)


def raw_matrix(tr,d,ix):
    mat=linear_matrix(tr,d)
    return fmpq_mat([mat[i] for i in ix])


def layers(tr,ix,nmax):
    """Solve the selected nine physical equations; verify all unused equations."""
    inputs={op:{d:f for d,f in rows.items() if d<=10} for op,rows in tr.items()}
    w=[DATA[op][0]-j for op,j in SLOTS]
    norms=[]
    for n in range(1,nmax+1):
        d=5*n
        if n>2:
            pairs={}
            for a,b in (("p","q"),("p","v")):
                s,u=DATA[a][1],DATA[b][1]
                poly=conv((inputs[a],s),(inputs[b],u),d,True)
                pairs[a,b]=poly((T-1-d-s-u)/2)
            rhs=[[-pairs[a,b][h]] for a,b,h in (ROWS[i] for i in ix)]
            x=raw_matrix(tr,d,ix).solve(fmpq_mat(rhs)).entries()
            for op in DATA:
                inputs[op][d]=sum((v*(2*T+1+d+DATA[op][1])**j for v,(sym,j) in zip(x,SLOTS)
                                    if op==sym),ZERO)
            p,q,v=((inputs[a],DATA[a][1]) for a in DATA)
            assert not conv(p,q,d,True)
            assert conv(p,v,d,True)==2*inputs["q"][d]
            assert conv(q,v,d,True)==3*conv(p,p,d)
            if d<=30:
                assert all(inputs[op][d]==tr[op][d] for op in DATA)
        coeff=[inputs[op][d]((T-1-d-DATA[op][1])/2)[j] for op,j in SLOTS]
        norms.append(max(abs(v)/fmpq(d)**k for v,k in zip(coeff,w)))
    return norms


def inverse_polynomials(tr,ix):
    """Degree-29 common numerator and denominator for the normalized inverse."""
    den=[]
    samples=[[] for _ in range(81)]
    w=[DATA[op][0]-j for op,j in SLOTS]
    k=[weight(ROWS[i]) for i in ix]
    for d in range(15,45):
        raw=raw_matrix(tr,d,ix)
        omega=d**8*raw.det()
        den.append(omega)
        inv=raw.inv()
        for i in range(9):
            for j in range(9):
                samples[i*9+j].append(omega*inv[i,j]*fmpq(d)**(k[j]-w[i]))
    out=[interpolate(v)(T-15) for v in samples]
    denom=interpolate(den)(T-15)
    assert denom.degree()==29
    # Independent polynomial identity after clearing primitive and row powers.
    # Raw matrix entries have degree <= 16; interpolate them at fresh nodes too.
    for d in range(50,50+16+29+11+1):
        raw=raw_matrix(tr,d,ix)
        actual=fmpq_mat(9,9,[raw[i,j]*fmpq(d)**(w[j]-k[i]) for i in range(9) for j in range(9)])
        res=actual*fmpq_mat(9,9,[f(d) for f in out])
        assert res==fmpq_mat(9,9,[denom(d) if i==j else 0 for i in range(9) for j in range(9)])
    return out,denom


def constants(ix,polys,denom,ncut):
    """Uniform inverse with row-dependent quadratic forcing bounds."""
    start=5*(ncut+1)
    den=denom(T+start)
    assert all(den[k]>0 for k in range(30))
    num=[f(T+start) for f in polys]
    counts=[]
    for i in ix:
        a,b,h=ROWS[i]
        counts.append(sum(2*comb(v+w,h) for op,v in SLOTS for side,w in SLOTS
                          if op==a and side==b and v+w>=h))
    return max(sum(abs(num[9*i+j][r])*counts[j] for j in range(9))/den[r]
               for i in range(9) for r in range(30))


def compare(norms,C,R):
    n=len(norms)
    # Enclose each norm upwards on a dyadic grid at its own scale.
    def upper(x):
        if not x:
            return fmpq(0)
        e=int(x.numerator).bit_length()-int(x.denominator).bit_length()-40
        step=fmpq(2)**e
        return (x/step).ceil()*step
    a=[upper(x*R**i) for i,x in enumerate(norms,1)]
    linear=2*C*sum(x*fmpq(i*(n+1),(i+n+1)**2)**2 for i,x in enumerate(a,1))
    defect=C*sum(x*y*fmpq(i*j,(i+j)**2)**2 for i,x in enumerate(a,1) for j,y in enumerate(a,1) if i+j>n)
    return linear,4*(C/16)*defect


def check(shape,tr,ix,ncut):
    norms=layers(tr,ix,ncut)
    polys,denom=inverse_polynomials(tr,ix)
    C=constants(ix,polys,denom,ncut)
    # Exact binary search on a fixed t-radius grid. Only successful certificates count.
    def fits(j):
        r=fmpq(j,10000)
        l,b=compare(norms,C,r**5)
        return l<1 and b<(1-l)**2
    lo,hi=0,10000
    while fits(hi):
        hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if fits(mid):
            lo=mid
        else:
            hi=mid
    linear,b=compare(norms,C,fmpq(lo,10000)**5)
    assert linear<1 and b<(1-linear)**2
    print(shape,"cutoff",ncut,"certified t-radius",fmpq(lo,10000),
          "L <=",fmpq((linear*10**7).ceil(),10**7),
          "4DE <=",fmpq((b*10**14).ceil(),10**14),
          "C <=",C.ceil(),flush=True)


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--cutoff",type=int,default=20)
    ncut=parser.parse_args().cutoff
    assert ncut>=2
    ix,_=principal()
    for shape,raw in seeds():
        tr=triple(raw,fmpq(-351 if shape=="Consecutive" else -6831,56))
        check(shape,tr,ix,ncut)

