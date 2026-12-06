"""Enumerate the Fuchsian indicial types at an ordinary movable pole of a cubic pair."""
from itertools import combinations
from flint import fmpq_poly

X=fmpq_poly([0,1])


def product(roots):
    f=fmpq_poly([1])
    for r in roots:
        f*=X-r
    return f


def types():
    semigroup={4*a+6*b+9*c for a in range(8) for b in range(6) for c in range(4)}
    assert set(range(12,26))<=semigroup
    gaps=sorted(set(range(12))-semigroup)
    assert gaps==[1,2,3,5,7,11]
    closed=symmetric=0
    result=[]
    for size in range(7):
        for holes in combinations(gaps,size):
            s=lambda k:k>=0 and k not in holes
            if any(s(k) and not s(k+m) for k in range(12) for m in (4,6,9)):
                continue
            closed+=1
            roots={m:[k-size for k in range(12+m) if s(k) and not s(k-m)] for m in (4,6,9)}
            assert all(len(r)==m and sum(r)==m*(m-1)//2 and len({x%m for x in r})==m for m,r in roots.items())
            if any(sorted(m-1-x for x in r)!=r for m,r in roots.items()):
                continue
            symmetric+=1
            a=product(roots[6])-product(range(6))
            alpha=a[4]
            a-=alpha*product((0,1,4,5))
            beta=a[2]
            a-=beta*product((0,5))
            assert a.degree()<=0
            result.append((holes,roots[6],(alpha,beta,a[0])))
    print("semigroup modules",closed,"adjoint-symmetric",symmetric)
    for holes,r,coeff in result:
        print("holes",holes,"P exponents",r,"normalized leading pole coefficients",coeff)
    return result


if __name__=="__main__":
    types()

