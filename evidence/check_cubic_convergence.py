"""Exact Euler-symbol, seed-indicial and physical-operator checks for the analytic proof."""
from math import comb, factorial
from flint import fmpq, fmpq_mat, fmpq_poly
from sympy import Matrix, Rational
from cubic_ranks import seeds,T
from check_cubic_prime_prefix import repair

ZERO=fmpq_poly()
DATA={"p":(6,-4),"q":(9,-6),"v":(4,-2)}
PAIRS=(("p","q"),("p","v"),("q","v"))
SLOTS=[(op,j) for op,(m,_) in DATA.items() for j in range(m%2,m-1,2)]
ROWS=[(a,b,h) for a,b in PAIRS for h in range((DATA[a][0]+DATA[b][0]-1)%2,
                                                 DATA[a][0]+DATA[b][0]-2,2)]


def multiply(f,s,g,u):
    return f(T+u)*g


def comm(f,s,g,u):
    return multiply(f,s,g,u)-multiply(g,u,f,s)


def principal():
    c={"p":fmpq(1,64),"q":fmpq(1,512),"v":fmpq(1,32)}
    delta={op:(T+1)**m-(T-1)**m for op,(m,_) in DATA.items()}
    def entry(a,b,h,op,j):
        f=ZERO
        if op==a:
            f-=c[b]*delta[b]*T**j
        if op==b:
            f+=c[a]*delta[a]*T**j
        return f[h]
    mat=[[entry(a,b,h,op,j) for op,j in SLOTS] for a,b,h in ROWS]
    # Prefer the rows that need the fewest Euler derivatives after padding.
    order=sorted(range(len(ROWS)),key=lambda i: weight(ROWS[i]))
    rows=Matrix([[Rational(str(v)) for v in mat[i]] for i in order])
    ix=[order[j] for j in rows.T.rref()[1]]
    assert len(ix)==9
    m=fmpq_mat([mat[i] for i in ix])
    # A direct check of the apparent two-operator free direction.
    u={op:(T*c[op]*divmod(delta[op],delta["p"].gcd(delta["q"]))[0]) for op in ("p","q")}
    assert all(x.degree()<=DATA[op][0]-2 for op,x in u.items())
    assert c["p"]*delta["p"]*u["q"]==c["q"]*delta["q"]*u["p"]
    print("rows",len(ROWS),"columns",len(SLOTS),"selected",[ROWS[i] for i in ix])
    print("weights",[weight(ROWS[i]) for i in ix],"principal minor",m.det())
    return ix,mat


def weight(row):
    a,b,h=row
    return DATA[a][0]+DATA[b][0]-h


def conv(A,B,n,commutator=False):
    (a,sa),(b,sb)=A,B
    out=ZERO
    for i,f in a.items():
        k=n-i
        if k in b:
            fn=comm if commutator else multiply
            out+=fn(f,i+sa,b[k],k+sb)
    return out


def triple(rows,scalar):
    # Determine finalized P and Q through 40; no modular computation is used.
    for d in range(15,41,5):
        rows=repair(rows,d)
    p={d:rows[f"p{d}"] for d in range(0,41,5)}
    q={d:rows[f"q{d}"] for d in range(0,41,5)}
    P,Q=(p,-4),(q,-6)
    pp={d:conv(P,P,d) for d in p}
    assert all(conv(Q,Q,d)==conv((pp,-8),P,d) for d in (0,5))
    v={d:(conv(Q,Q,d+10)-conv((pp,-8),P,d+10))/scalar for d in range(0,31,5)}
    V=v,-2
    for d in v:
        assert v[d].degree()<=(4 if d==0 else 2)
        assert v[d](1-d-T)==v[d]
        assert conv(P,V,d,True)==2*q[d]
        assert conv(Q,V,d,True)==3*pp[d]
        assert conv(P,Q,d,True)==(scalar if d==10 else 0)
    assert v[0][4]==fmpq(1,2)
    return {op:tab for op,tab in zip(DATA,(p,q,v))}


def linear_matrix(tr,d):
    """Original ordinary shift products, for a variable positive input frequency d."""
    entries=[]
    for a,b,h in ROWS:
        s,u=DATA[a][1],DATA[b][1]
        y=(T-1-d-s-u)/2
        row=[]
        for op,j in SLOTS:
            shift=d+DATA[op][1]
            f=(2*T+1+shift)**j
            val=ZERO
            if op==a:
                val+=comm(f,shift,tr[b][0],u)
            if op==b:
                val+=comm(tr[a][0],s,f,shift)
            if (a,b)==("p","v") and op=="q":
                val-=2*f
            if (a,b)==("q","v") and op=="p":
                val-=3*(multiply(f,shift,tr["p"][0],-4)+multiply(tr["p"][0],-4,f,shift))
            row.append(val(y)[h])
        entries.append(row)
    return entries


def interpolate(values):
    f=ZERO
    basis=fmpq_poly([1])
    for i,y in enumerate(values):
        f+=(y-f(i))/basis(i)*basis
        basis*=T-i
    return f


def check_fractional_partner(tr,limit=30):
    """Recover the actual differential part from P alone by signed Leibniz contractions."""
    def normal(table):
        out={}
        for d,f in table.items():
            if d>limit:
                continue
            values=[f(j) for j in range(f.degree()+1)]
            for j in range(len(values)):
                if values[0]:
                    out[d,j]=values[0]/factorial(j)
                values=[b-a for a,b in zip(values,values[1:])]
        return out
    def product(a,b,right_shift,floor):
        out={}
        for (d,j),c in a.items():
            for (e,k),v in b.items():
                if d+e>limit:
                    continue
                power=e+right_shift+k
                factor=1
                for h in range(j+k-floor+1):
                    key=d+e,j+k-h
                    out[key]=out.get(key,0)+factor*c*v
                    factor=factor*(j-h)*(power-h)//(h+1)
                    if not factor:
                        break
        return {key:v for key,v in out.items() if v}
    p=normal(tr["p"])
    s={(0,3):fmpq(1)}
    for j in range(2,-7,-1):
        sq=product(s,s,-2,j+3)
        for d in range(0,limit+1,5):
            delta=p.get((d,j+3),0)-sq.get((d,j+3),0)
            if delta:
                s[d,j]=delta/2
    assert product(p,s,-2,0)==normal(tr["q"])


def verify(shape,tr,ix,principal_matrix):
    # Each entry is polynomial in raw d, initially bounded by 9+j from the
    # two monomial evaluations, hence by 16. Check 17 deterministic samples.
    mats=[linear_matrix(tr,d) for d in range(17)]
    polys=[]
    for i,row in enumerate(ROWS):
        out=[]
        for k,(op,j) in enumerate(SLOTS):
            f=interpolate([m[i][k] for m in mats])
            deg=weight(row)-(DATA[op][0]-j)
            assert f.degree()<=deg or not f
            assert (f[deg] if deg>=0 else 0)==principal_matrix[i][k]
            out.append(f)
        polys.append(out)
    # The indicial determinant before padding and after the column primitives.
    degree=sum(weight(ROWS[i]) for i in ix)-sum(DATA[op][0]-j for op,j in SLOTS)
    det=interpolate([fmpq_mat([[f(d) for f in polys[i]] for i in ix]).det() for d in range(degree+1)])
    assert det.degree()==degree
    assert det[degree]==fmpq_mat([principal_matrix[i] for i in ix]).det()
    print(shape,"raw minor degree",degree,"indicial determinant factors",det.factor())
    # Uniform estimates for raw d>=15. Compare coefficients after d=x+15.
    translated=det(T+15)
    denominator=(T+15)**degree
    det_lower=min(translated[k]/denominator[k] for k in range(degree+1))
    assert det_lower>0
    def bound(i,k):
        op,j=SLOTS[k]
        exp=weight(ROWS[i])-(DATA[op][0]-j)
        f=polys[i][k]
        return sum((abs(c)*fmpq(15)**(h-exp) for h,c in enumerate(f)),fmpq(0))
    entry=max(bound(i,k) for i in ix for k in range(9))
    inverse=factorial(9)*entry**8/det_lower
    assert all(ROWS[i][:2]!=("q","v") for i in ix)
    def count(a,b,h):
        return sum(2*comb(j+k,h) for u,j in SLOTS for v,k in SLOTS if u==a and v==b and j+k>=h)
    majorant=inverse*max(count(*ROWS[i]) for i in ix)
    def size(d):
        return max(abs(tr[op][d]((T-1-d-DATA[op][1])/2)[j])/fmpq(d)**(DATA[op][0]-j) for op,j in SLOTS)
    rz=min(fmpq(1),1/(8*majorant*(1+size(5)+size(10))))
    n=0
    while fmpq(1,10)**(5*n)>rz:
        n+=1
    print(shape,"certified Taylor radius at least 10^-"+str(n),
          "in t; exact z radius lower bound",rz)
    print(shape,"verified all three physical identities through raw distance 30, and every limiting matrix entry")


if __name__=="__main__":
    inds,pm=principal()
    for name,raw in seeds():
        triple_data=triple(raw,fmpq(-351 if name=="Consecutive" else -6831,56))
        check_fractional_partner(triple_data)
        print(name,"forced differential partner recovered from P alone through raw distance 30")
        verify(name,triple_data,inds,pm)

