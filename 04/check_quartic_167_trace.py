"""Project the deficit-167 residual using the double residue of the fifth power of a root."""
from collections import defaultdict
from fractions import Fraction
from math import factorial,prod
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpz
from check_quartic_universal_graph import graph_ring
from check_quartic_origin_continuation import correction_matrix,continue_seed

def falling(n,k):
    return prod(n-j for j in range(k))

def coefficient(n,k):
    return falling(n,k)//factorial(k)

def ordinary_principal(terminal,R,I=6,H=8):
    powers=[{(0,0):1}]
    for _ in range(16):
        v=defaultdict(int)
        for (e,j),a in powers[-1].items():
            v[e+2,j+1]+=a
            v[e+1,j]+=e*a
            v[e-2,j]-=a
        powers.append(v)
    data={}
    for (a,j),c in terminal.items():
        for (e,k),v in powers[j].items():
            i=16-k;h=16+e-a-4*k
            if h<=0 or (i<=I and h<=H):data[i,h]=data.get((i,h),0)+c*v
    assert all(h>=0 or not c for (i,h),c in data.items())
    C=data[0,0]
    inv=R(1/R.base_ring(repr(C)))
    normal={k:c*inv for k,c in data.items() if c}
    assert all(normal.get((i,0),0)==(-1)**i*coefficient(12,i) for i in range(17))
    return {k:c for k,c in normal.items() if k[0]<=I}

def product(A,p,B,q,I,H):
    out={}
    for (i,h),a in A.items():
        for (k,l),b in B.items():
            limit=min(I-i-k,(H-h-l)//3)
            if limit<0:continue
            c=a*b
            for n in range(limit+1):
                f=coefficient(p-i,n)*falling(l-q+4*(q-k),n)
                if f:
                    key=i+k+n,h+l+3*n
                    out[key]=out.get(key,0)+c*f
    return {key:v for key,v in out.items() if v}

def power(A,n,I,H,one):
    if n==0:return {(0,0):one}
    if n==1:return {key:v for key,v in A.items() if key[0]<=I and key[1]<=H}
    k=n//2
    B=power(A,k,I,H,one)
    C=product(B,k,B,k,I,H)
    return C if n%2==0 else product(C,2*k,A,1,I,H)

def trace_value(P,R,k=5):
    I,H=k+1,k+3
    one=R(1)
    inv16=R(R.base_ring('1/16'))
    L={(0,0):one}
    for i,h in sorted(((i,h) for i in range(I+1) for h in range(H+1) if i or h),key=sum):
        v=P.get((i,h),0)-power(L,16,i,h,one).get((i,h),0)
        if v:L[i,h]=v*inv16
    assert power(L,16,I,H,one)==P
    res=power(L,k,I,H,one).get((I,H),R(0))
    factor=(-1)**(28+k)*falling(27+Fraction(3*k,4),28+k)/factorial(28+k)
    return res*R(R.base_ring(str(-1/factor))) if factor else res

SEED_POLYNOMIALS=(
    (2415000,((-21300733260,-13170922860),(-49636861383,-29805785813),
              (-32468603844,-18765728084),(-8964969330,-5069603630),
              (-1005057720,-583588920),(-45646335,-21671685))),
    (6440000,((-1667234505,-953670555),(-2737731736,-1514224296),
              (-1395936158,-700148338),(-406457820,-184995020),
              (-76854945,-31628395),(-3357060,-1584660))),
    (100625,((2978448,86528),(20152920,3976120),(19866840,4223240))),
    (100625,((259911,79221),(792975,186475),(615090,135240))),
)

def selected_c42(rat,rad,X,A,S,c21=0,c25=0,c27=0,c37=0):
    seed=[]
    for den,coeffs in SEED_POLYNOMIALS:
        value=0
        for u,v in reversed(coeffs):value=value*X+u+v*rad
        seed.append(rat(1,den)*value)
    return (seed[0]+A*seed[1]+S*(seed[2]+A*seed[3])
            +rat(1,32)*(561-121*rad)*c21*c21
            +((rat(11,92)*X-rat(6753,2576))*A-rat(187,46)*X-rat(26106,161))*c25
            +rat(1,23)*((160*X+128)*c27+24*c37))

def slope(rat,rad):
    return rat(4986819005910345345662976,62181793391692788127)-rad*rat(
        18285003021671266267430912,1057090487658777398159)

def verify_archives():
    import gzip,json
    from flint.types._gr import gr_nf_ctx
    for file,old in [('quartic_octic_166.json.gz',True),('quartic_168_tower.json.gz',False)]:
        data=json.loads(gzip.decompress(Path(__file__).with_name(file).read_bytes()))
        F=gr_nf_ctx.new(fmpq_poly([fmpq(c) for c in data['quartic_modulus']]))
        rat=lambda a,b:F(fmpq(a,b))
        rad=F(data['sqrt6'])
        X,A,S=(F(data['seed_coordinates'][i]) for i in (0,3,15))
        def read(d):
            v=data['nonpivot'].get(str(d),{}).get('6',['0'])
            assert all(not F(c) for c in v[1:])
            return F(v[0])
        required=selected_c42(rat,rad,X,A,S,*(read(d) for d in (21,25,27,37)))
        c=slope(rat,rad)*(read(42)-required)
        if old:
            real,second=data['residual_coefficient']
            assert not F(second) and c==F(real) and c
        else:assert not c

def universal():
    keys=[(d,j) for d in range(17,53) for j in range(len(correction_matrix(d)[3]))
          if j not in correction_matrix(d)[4]]
    names=[f'C{d}x{j}' for d,j in keys]
    ev,scalar,R=graph_ring(names)
    choices={}
    for (d,j),v in zip(keys,R.gens()[3:]):
        choices.setdefault(d,{})[j]=v
    terminal=[]
    assert continue_seed(52,choices,ev,scalar,lambda v:v,None,lambda n:R(fmpz(n)),terminal_pair=terminal) is None
    P=ordinary_principal(terminal[0],R)
    c=trace_value(P,R)
    rat=lambda a,b:R(R.base_ring(f'{a}/{b}'))
    rad=R(R.base_ring.gen())
    X,A,S=R.gens()[:3]
    v=dict(zip(keys,R.gens()[3:]))
    required=selected_c42(rat,rad,X,A,S,*(v[d,6] for d in (21,25,27,37)))
    assert c==slope(rat,rad)*(v[42,6]-required)
    return c,['X','A','S',*names]
if __name__=='__main__':
    c,names=universal()
    verify_archives()
    import re
    s=repr(c)
    print('scalar size',len(s),'support',[v for v in names if re.search(r'\b'+v+r'\b',s)],flush=True)
    Path(__file__).with_name('quartic_167_trace_polynomial.txt').write_text(s+'\n',encoding='utf-8')
