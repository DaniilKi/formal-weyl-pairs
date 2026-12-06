"""All positive rational resonances at finite nonzero points on the nine Fuchsian types."""
from flint import fmpq, fmpq_mat
from check_cubic_convergence import SLOTS,ROWS,DATA,PAIRS,T,ZERO,comm,principal,weight,interpolate
from check_cubic_pole_types import types,product


def matrix(r,top):
    mat=[]
    for a,b,h in ROWS:
        m,l=DATA[a][0],DATA[b][0]
        rows=[]
        for op,j in SLOTS:
            u=r-DATA[op][0]
            f=(2*T+1+u)**j
            out=ZERO
            if op==a:
                out+=comm(f,u,top[b],-l)
            if op==b:
                out+=comm(top[a],-m,f,u)
            rows.append(out((T-1-r+m+l)/2)[h])
        mat.append(rows)
    return mat


def rank_mod_factor(entries,p):
    """Rank over Q[r]/p with an irreducible p."""
    base=[[f%p for f in row] for row in entries]
    rk=0
    for col in range(9):
        pivot=next((i for i in range(rk,len(base)) if base[i][col]),None)
        if pivot is None:
            continue
        base[rk],base[pivot]=base[pivot],base[rk]
        g,inv,_=base[rk][col].xgcd(p)
        assert g==1
        for i in range(rk+1,len(base)):
            v=(base[i][col]*inv)%p
            if v:
                base[i]=[(a-v*b)%p for a,b in zip(base[i],base[rk])]
        rk+=1
    return rk


def check():
    ix,_=principal()
    degree=sum(weight(ROWS[i]) for i in ix)-sum(DATA[op][0]-j for op,j in SLOTS)
    assert degree==21
    for holes,_,_ in types():
        def in_set(i):
            return i>=0 and i not in holes
        top={op:product([j-len(holes) for j in range(12+m) if in_set(j) and not in_set(j-m)])
             for op,(m,_) in DATA.items()}
        def det(r):
            mat=matrix(r,top)
            return fmpq_mat([mat[i] for i in ix]).det()
        f=interpolate([det(r) for r in range(degree+1)])
        assert f.degree()==degree and all(det(r)==f(r) for r in (25,31))
        candidates=[]
        factors=f.factor()[1]
        print("  minor factors",factors)
        samples=[matrix(r,top) for r in range(17)]
        polys=[[interpolate([mat[i][j] for mat in samples]) for j in range(9)] for i in range(17)]
        complex_tests=[(p,rank_mod_factor(polys,p)) for p,_ in factors if p.degree()>1]
        print("  nonlinear factors and full ranks",complex_tests)
        assert all(rk==9 for _,rk in complex_tests)
        for p,_ in factors:
            if p.degree()==1:
                root=-p[0]/p[1]
                if root>0 and root.denominator!=1:
                    candidates.append((root,fmpq_mat(matrix(root,top)).rank()))
        print("holes",holes,"positive nonintegral roots and full ranks",candidates,flush=True)
        assert all(rk==9 for _,rk in candidates)


def ordinary_type():
    """No mild Laurent pole can hide behind the ordinary type."""
    top={op:product(range(m)) for op,(m,_) in DATA.items()}
    for r in range(1,9):
        inp=[]
        out=[]
        for a,(m,_) in DATA.items():
            inp.extend([[((2*n+1+r-m)**j if op==a else 0) for op,j in SLOTS] for n in range(m-r)])
        for a,b in PAIRS:
            m,l=DATA[a][0],DATA[b][0]
            cols=[]
            for op,j in SLOTS:
                u=r-DATA[op][0]
                f=(2*T+1+u)**j
                col=ZERO
                if op==a:
                    col+=comm(f,u,top[b],-l)
                if op==b:
                    col+=comm(top[a],-m,f,u)
                cols.append(col)
            out.extend([[f(n) for f in cols] for n in range(m+l-r)])
        ro,ri=fmpq_mat(out).rank(),fmpq_mat(out+inp).rank()
        print("ordinary-type layer",r,"output and stacked ranks",ro,ri)
        assert ro==ri


if __name__=="__main__":
    check()
    ordinary_type()

