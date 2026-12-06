"""Denominator audit in normal Taylor coordinates; original equations over F_p.

Run from the formal folder with python -B check_cubic_prime_prefix.py.
The mod-p system has all seven centered coordinates at all three layers.
It uses coefficients of polynomials (never testing a polynomial as a function).
"""
from math import comb, factorial, prod
from flint import fmpq, fmpq_mat, fmpq_poly
from sympy import factorint

from cubic_ranks import T, seeds

DEGREES = (("p", 0), ("p", 2), ("p", 4), ("q", 1), ("q", 3), ("q", 5), ("q", 7))
ZERO = fmpq_poly()


def bracket(rows, d):
    out = ZERO
    for i in range(0, d+1, 5):
        j = d-i
        p, q = rows.get(f"p{i}", ZERO), rows.get(f"q{j}", ZERO)
        out += p(T+j-6)*q - q(T+i-4)*p
    return out


def direction(op, degree, d):
    return (2*T+1+d-(4 if op == "p" else 6))**degree


def columns(prefix, r, width=3):
    out = []
    for start in range(r, r+5*width, 5):
        for op, degree in DEGREES:
            col = []
            for d in range(r, r+5*width, 5):
                k = d-start
                f = direction(op, degree, start)
                if op == "p":
                    q = prefix.get(f"q{k}", ZERO)
                    value = f(T+k-6)*q-q(T+start-4)*f
                else:
                    p = prefix.get(f"p{k}", ZERO)
                    value = p(T+start-6)*f-f(T+k-4)*p
                col.append(value)
            out.append(col)
    return out


def repair(rows, r):
    cs = columns(rows, r)
    ix = [i for i in range(21) if i not in (13, 20)]
    matrix, rhs = [], []
    for j, d in enumerate(range(r,r+15,5)):
        residual = bracket(rows, d)
        for y in range(7 if j == 2 else 6):
            x = fmpq(y+9-d,2)
            matrix.append([cs[i][j](x) for i in ix])
            rhs.append([-residual(x)])
    coeff = fmpq_mat(matrix).solve(fmpq_mat(rhs)).entries()
    result = rows.copy()
    for i, c in zip(ix, coeff):
        d = r+5*(i//7)
        op, degree = DEGREES[i%7]
        key = f"{op}{d}"
        result[key] = result.get(key, ZERO)+c*direction(op, degree, d)
    assert all(not bracket(result, d) for d in range(15,r+15,5))
    return result


def normal(rows, d, scalar):
    for op, shift, scale in (("p",-4,1),("q",-6,1/scalar)):
        poly = rows[f"{op}{d}"]*scale
        vals = [poly(j) for j in range(poly.degree()+1)]
        restored = ZERO
        fall = fmpq_poly([1])
        for j in range(len(vals)):
            c = vals[0]/factorial(j)
            restored += c*fall
            fall *= T-j
            vals = [b-a for a,b in zip(vals,vals[1:])]
            if c:
                assert d+shift+j >= 0
                yield d+shift+j, op, j, c
        assert restored == poly


def primes(values):
    return {int(p) for _,_,_,v in values for p in factorint(int(v.denominator))}


def mod(x, p):
    return (int(x.numerator)*pow(int(x.denominator),-1,p))%p


def normal_product_check(prefix,r,p,raw):
    """Independently rebuild every column and RHS by ordinary differential multiplication."""
    width=len(raw)//7
    fall=[fmpq_poly([1])]
    for j in range(13):
        fall.append(fall[-1]*(T-j))
    def expand(f):
        terms=[]
        for j in reversed(range(f.degree()+1)):
            c=f[j]
            if c:
                terms.append((j,c))
                f=f-c*fall[j]
        assert not f
        return terms
    def product(op1,i,f,op2,k,g):
        total=ZERO
        for j,c in expand(f):
            for l,b in expand(g):
                power=k-(4 if op2=="p" else 6)+l
                assert power>=0
                for h in range(min(j,power)+1):
                    total+=c*b*comb(j,h)*prod(range(power-h+1,power+1))*fall[j+l-h]
        return total
    def commute(i,f,k,g):
        return product("p",i,f,"q",k,g)-product("q",k,g,"p",i,f)
    for block_index in range(width):
        d=r+5*block_index
        cols=[]
        for s in range(r,r+5*width,5):
            k=d-s
            for op,j in DEGREES:
                f=direction(op,j,s)
                col=(commute(s,f,k,prefix.get(f"q{k}",ZERO)) if op=="p" else
                     commute(k,prefix.get(f"p{k}",ZERO),s,f))
                cols.append(col)
        cols.append(-sum((commute(i,prefix.get(f"p{i}",ZERO),d-i,prefix.get(f"q{d-i}",ZERO))
                          for i in range(0,d+1,5)),ZERO))
        cols=[f((T+9-d)/2) for f in cols]
        for j in range(7):
            assert [mod(f[2*j],p) for f in cols]==raw[7*block_index+j]


def original_system(rows, r, p, width=3):
    prefix = {key:v for key,v in rows.items() if int(key[1:])<r}
    assert 2*r > r+5*(width-1)
    cs = columns(prefix,r,width)
    raw = []
    for b in range(width):
        d = r+5*b
        forcing = bracket(prefix,d)
        # The polynomial is even in y=2X+d-9. Coefficients are safe in all odd characteristics.
        subst = (T+9-d)/2
        polys = [col[b](subst) for col in cs]+[-forcing(subst)]
        assert all(f.degree()<=12 and all(not f[j] for j in range(1,13,2)) for f in polys)
        for h in range(0,13,2):
            raw.append([mod(f[h],p) for f in polys])
    return raw


def certify(raw,p):
    """Track elementary operations and check the witness directly against input."""
    m, n = len(raw),len(raw[0])-1
    a = [row.copy()+[int(i==j) for j in range(m)] for i,row in enumerate(raw)]
    pivots = []
    for k in range(n):
        i=len(pivots)
        j=next((j for j in range(i,m) if a[j][k]),None)
        if j is None:
            continue
        a[i],a[j]=a[j],a[i]
        inv=pow(a[i][k],-1,p)
        a[i]=[v*inv%p for v in a[i]]
        for j,row in enumerate(a):
            if j!=i and row[k]:
                a[j]=[(x-row[k]*v)%p for x,v in zip(row,a[i])]
        pivots.append(k)
    for row in a[len(pivots):]:
        if row[n]:
            w=[v*pow(row[n],-1,p)%p for v in row[n+1:]]
            assert [sum(w[i]*raw[i][j] for i in range(m))%p for j in range(n+1)]==[0]*n+[1]
            return len(pivots),"inconsistent",w
    x=[0]*n
    for i,k in enumerate(pivots):
        x[k]=a[i][n]
    assert all((sum(s*t for s,t in zip(row,x))-row[n])%p==0 for row in raw)
    return len(pivots),"witness",x


def prefix_projection(rows, r, p):
    """Can the enforced short prefix be reopened, starting with only 0,5,10?"""
    for d in range(15,r,5):
        system=original_system(rows,d,p)
        rank,status,witness=certify(system,p)
        later_rank=certify([row[7:-1]+[0] for row in system],p)[0]
        print("  earlier",d,"rank pair",(rank,later_rank),status)
        if status=="inconsistent":
            print("  earlier certificate",witness)
            return
        if rank-later_rank!=7:
            print("  earlier first block has a free direction")
            return
        for op, offset in (("p",0),("q",3)):
            c=rows[f"{op}{d}"]((T-1-d+(4 if op=="p" else 6))/2)
            indices=(0,2,4) if op=="p" else (1,3,5,7)
            expected=[mod(c[j],p) for j in indices]
            assert witness[offset:offset+len(indices)]==expected
    print("  all intervening layers forced from raw 0,5,10")


def run():
    for shape,rows in seeds():
        scalar=fmpq(-351 if shape=="Consecutive" else -6831,56)
        repaired=repair(rows,15)
        prefix=[entry for d in (0,5,10) for entry in normal(rows,d,scalar)]
        tail=sorted(normal(repaired,15,scalar))
        old=primes(prefix)
        print(shape,"prefix primes",sorted(old),"layer 15 new",sorted(primes(tail)-old))
        for n,op,j,c in tail:
            print(f"  {op}[t^{n} d^{j}]={c}")
        for p in sorted(primes(tail)-old):
            for width in (1,2,3):
                raw=original_system(rows,15,p,width)
                if width==3:
                    normal_product_check({k:v for k,v in rows.items() if int(k[1:])<15},15,p,raw)
                print(p,width,certify(raw,p))
        print("First Taylor exponents for new primes", {p: min(n for n,_,_,v in tail if int(v.denominator)%p==0) for p in sorted(primes(tail)-old)})
        # Also distinguish poles already present in the full length-20 starting
        # approximant from a genuinely new prime introduced by continuation.
        seed_primes=primes([entry for d in range(0,21,5) for entry in normal(rows,d,scalar)])
        fixed_primes=old|primes(tail)
        for r in range(20,51,5):
            repaired=repair(repaired,r)
            layer=sorted(normal(repaired,r,scalar))
            fresh=primes(layer)-fixed_primes-seed_primes
            if fresh:
                print("First post-seed prime layer",r,"starting seed primes",sorted(seed_primes),"fixed primes",sorted(fixed_primes))
                for p in sorted(fresh):
                    entry=next(entry for entry in layer if int(entry[-1].denominator)%p==0)
                    print("prime",p,"first coefficient",entry)
                    for width in (1,2,3):
                        raw=original_system(repaired,r,p,width)
                        if width==3:
                            normal_product_check({k:v for k,v in repaired.items() if int(k[1:])<r},r,p,raw)
                        print(p,width,certify(raw,p))
                    prefix_projection(repaired,r,p)
                break
            fixed_primes |= primes(layer)
        else:
            raise AssertionError("No fresh prime in the search range")


if __name__=="__main__":
    run()

