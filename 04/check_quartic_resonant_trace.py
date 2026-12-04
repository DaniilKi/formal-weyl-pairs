"""Check the resonant two-root trace on the ordinary archived (16,12) pair."""
from functools import cache
from math import comb,factorial
from fractions import Fraction
import gzip,json
from pathlib import Path
import numpy as np
from flint import nmod_poly
from check_quartic_167_tangent import coefficients,rational
from check_quartic_167_trace import falling

def detect(k,p,raw_p,raw_q):
    j=k+25
    I,H=j+1,j+3
    shape=(I+1,H+1)
    u,v=np.indices(shape)
    def ordinary(rows,order):
        a=np.zeros(shape,dtype=np.int64)
        for (e,t),c in rows.items():
            if not c:continue
            i,h=order-t,order+e-4*t
            assert h>=0
            if i<=I and h<=H:a[i,h]=c
        C=int(a[0,0])
        return a*pow(C,-1,p)%p,C
    P,C=ordinary(raw_p,16)
    Q,D=ordinary(raw_q,12)
    one=np.zeros(shape,dtype=np.int64);one[0,0]=1
    @cache
    def factors(order,l):
        f=np.ones(shape,dtype=np.int64);g=f.copy()
        for e in range(l):
            f=f*(order-u-e)%p
            g=g*(v+3*order-4*u-e)%p
        return f*pow(factorial(l),-1,p)%p,g
    stride=2*H+1
    def packed(a):return nmod_poly(np.pad(a,((0,0),(0,H))).ravel().tolist(),p)
    def product(a,r,b,s):
        out=np.zeros(shape,dtype=np.int64)
        for l in range(1+min(I,H//3)):
            f,_=factors(r,l);_,g=factors(s,l)
            left=packed(a*f%p);right=packed(b*g%p)
            pol=(left*right).truncate((I-l)*stride+H-3*l+1)
            raw=np.zeros((I+1-l)*stride,dtype=np.int64)
            raw[:len(pol)]=[int(c) for c in pol.coeffs()]
            out[l:,3*l:]+=raw.reshape(I+1-l,stride)[:,:H+1-3*l]
        return out%p
    def power(a,n):
        if n==1:return a
        r=n//2;half=power(a,r)
        full=product(half,r,half,r)
        return product(full,2*r,a,1) if n%2 else full
    def root(a,n):
        x=one.copy();inv=pow(n,-1,p)
        for _ in range(I+H+2):
            err=(a-power(x,n))%p
            if not np.any(err):return x
            x=(x+inv*err)%p
        raise AssertionError('filtered root failed')
    L=root(P,16);M=root(Q,12)
    powers=[one,L]
    for t in range(2,j+1):powers.append(product(powers[-1],t-1,L,1))
    # Embed each L^ell array in the (j+1,j+3) rectangle for M^j.
    residual=power(M,j)
    for ell in range(j,k,-1):
        gap=j-ell
        c=int(residual[gap,gap])
        residual[gap:,gap:]=(residual[gap:,gap:]-c*powers[ell][:I+1-gap,:H+1-gap])%p
        assert not np.any(residual[:,gap])
    tau=int(residual[-1,-1])
    n=28+k
    def binom(x):return falling(x,n)/factorial(n)
    multiplier=rational((-1)**n*(binom(27+Fraction(3*k-1,4))-binom(27+Fraction(3*k-5,4))/5),p)
    multiplier=multiplier*j*pow(48*C*D,-1,p)%p
    assert multiplier
    return -tau*pow(multiplier,-1,p)%p,tau,multiplier

def verify_163():
    p,b=1033,488
    def coeff(s):return sum(rational(c,p)*b**i for i,c in enumerate(coefficients(s.replace('b','a'))))%p
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_162_polynomial_pair.json.gz').read_bytes()))
    assert sum(rational(Fraction(c),p)*b**i for i,c in enumerate(data['modulus']))%p==0
    P,Q=({(e,t):coeff(c) for e,t,c in data[name]} for name in ('P','Q'))
    row,tau,mult=detect(4,p,P,Q)
    assert row and row==-coeff(data['shift_seven_coefficient'])%p
    print('resonant row 163:',row,'trace:',tau,'multiplier:',mult,'mod',p)

def ordinary(poly,p):
    powers=[{(0,0):1}]
    for _ in range(16):
        acc={}
        for (e,t),c in powers[-1].items():
            for key,f in [((e+2,t+1),1),((e+1,t),e),((e-2,t),-1)]:
                acc[key]=(acc.get(key,0)+f*c)%p
        powers.append(acc)
    out={}
    for (i,j),c in poly.items():
        for (e,t),f in powers[j].items():
            key=e-i,t
            out[key]=(out.get(key,0)+c*f)%p
    return out


def verify_179():
    from sympy import primerange
    from check_quartic_167_scalar import seed_evaluator
    from check_quartic_origin_continuation import continue_seed
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    def places():
        for prime in primerange(1009,3000):
            mod=nmod_poly([rational(Fraction(c),prime) for c in data['quartic_modulus']],prime)
            for b,m in mod.roots():
                if m!=1:continue
                def base(s):return sum(rational(c,prime)*int(b)**i for i,c in enumerate(coefficients(s)))%prime
                q,c=map(base,data['first_quadratic'])
                for h,m in nmod_poly([c,q,1],prime).roots():
                    if m!=1:continue
                    def layer(v):return (base(v[0])+int(h)*base(v[1]))%prime
                    q2,c2=map(layer,data['second_quadratic'])
                    for t,m in nmod_poly([c2,q2,1],prime).roots():
                        if m==1:yield prime,int(b),int(h),int(t),base,layer
    for p,b,h,t,base,layer in places():
        def decode(v):return (layer(v[:2])+t*layer(v[2:]))%p
        if decode(data['defects']['(179, (-65, 27))']):break
    else:raise AssertionError('no suitable simple specialization')
    root=base(data['sqrt6'])
    @cache
    def scalar(c):
        value=0
        for q in c.to_list():value=(value*root+rational(q,p))%p
        return value
    ev=seed_evaluator([base(data['seed_coordinates'][i]) for i in (0,3,15)],scalar,lambda x:x%p)
    choices={int(d):{int(i):decode(c) for i,c in vals.items()} for d,vals in data['nonpivot'].items()}
    pair=[];err={}
    continue_seed(179,choices,ev,scalar,lambda v:v%p,err,lambda n:n%p,terminal_pair=pair)
    row,tau,mult=detect(8,p,*(ordinary(op,p) for op in pair))
    assert row==err[179,(-65,27)]==decode(data['defects']['(179, (-65, 27))'])
    print('resonant row 179:',row,'trace:',tau,'multiplier:',mult,'mod',p,'roots',b,h,t)
if __name__=='__main__':
    verify_163()
    verify_179()
