"""Prolong the linearized physical Euler rows with one divergence slot fixed."""
from math import factorial

from flint import fmpq_poly, fmpq_mat
from cubic_ranks import seeds
from check_cubic_prime_prefix import repair

x = fmpq_poly([0,1]); zero = fmpq_poly(); levels = 5


def mul(A, B, shift):
    return [sum((A[n-i](x+shift+5*i)*B[i] for i in range(n+1)),zero)
            for n in range(levels)]


def linear_rows(P,Q,j,r):
    pr = fmpq_poly([1])
    for i in range(j):
        pr *= (x-i)*(x+r-4+j-i)
    u = [pr]+[zero]*(levels-1)
    rhs = [a+b+c for a,b,c in zip(mul(mul(P,P,-4),u,r-4),
               mul(mul(P,u,r-4),P,-4),mul(mul(u,P,-4),P,-4))]
    v = [zero for _ in P]
    for n in range(levels):
        for k in range(2*j+3,-1,-1):
            rem=rhs[n]-mul(v,Q,-6)[n]-mul(Q,v,r-6)[n]
            v[n]+=rem[9+k]*x**k/2
    return [[(a+b-c)[i] for i in (8,6,4)] for a,b,c in zip(mul(v,Q,-6),mul(Q,v,r-6),rhs)]


def interpolate(values):
    out=zero; basis=fmpq_poly([1]); vs=list(values)
    for k in range(len(values)):
        out+=vs[0]*basis/factorial(k)
        vs=[b-a for a,b in zip(vs,vs[1:])]; basis*=x-k
    return out


def system(seed,slots):
    P=[seed[f'p{5*i}'] for i in range(levels)]
    Q=[seed[f'q{5*i}'] for i in range(levels)]
    ops={}
    for j in slots:
        values=[linear_rows(P,Q,j,r) for r in range(15)]
        for n in range(levels):
            for l in range(3):
                bound=4+2*j+2*l
                op=interpolate([v[n][l] for v in values[:bound+1]])
                assert op(14)==values[14][n][l]
                ops[j,n,l]=op
    return ops


def matrices(ops,slots,cap):
    mats=[[] for _ in range(levels)]
    for l in range(3):
        for k in range(cap-4-2*l+1):
            for n in range(levels):
                row=[]
                for j in slots:
                    f=(x+5*n)**k*ops[j,n,l]
                    row.extend(f[i] for i in range(cap+2*j+1))
                mats[n].append(row)
    return mats


def exact_block_rank(mats,s):
    """Multiplication by the true power series matrix modulo (t^5)^s."""
    m,n=len(mats[0]),len(mats[0][0])
    arr=[sum((mats[i-j][a] if j<=i else [0]*n for j in range(s)),[])
         for i in range(s) for a in range(m)]
    return fmpq_mat(arr).rank()


if __name__=='__main__':
    for shape,seed in seeds():
        for distance in (15,20):
            seed=repair(seed,distance)
        for fixed,slots in [('a',(1,0)),('b',(2,0)),('c',(2,1))]:
            cap = 24 if fixed=='c' else 21
            depth = {('a','Consecutive'):4, ('a','Gapped'):3,
                     ('b','Consecutive'):5, ('b','Gapped'):4}.get((fixed,shape),5)
            mats=matrices(system(seed,slots),slots,cap)
            cols=len(mats[0][0]); low=exact_block_rank(mats,depth-1); high=exact_block_rank(mats,depth)
            assert high-low==cols
            print(shape, 'fixed', fixed, 'cap', cap, 'depth', depth,
                  'ranks', low, high, 'full column increment', cols,flush=True)
