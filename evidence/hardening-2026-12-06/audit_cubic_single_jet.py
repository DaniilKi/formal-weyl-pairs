"""Ordinary-Ore Frechet derivative and truncated DVR elimination, over Q."""
from math import comb, factorial, prod
from pathlib import Path
import sys

from flint import fmpq as Q, fmpq_mat, fmpq_poly
from audit_cubic_named_degree import R, multiply

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cubic_ranks import seeds
from check_cubic_prime_prefix import repair


def falling(arg, n):
    return prod((arg-i for i in range(n)), start=fmpq_poly([1]))


def add(*terms):
    out = {}
    for weight, A in terms:
        for key, value in A.items():
            out[key] = out.get(key, 0) + weight*value
    return {key:v for key,v in out.items() if v}


def background(seed, limit):
    # Only the fixed physical position rows are shared with the owner.
    P = {}
    for n in range(limit+1):
        poly = seed[f"p{5*n}"]
        values = [poly(i) for i in range(poly.degree()+1)]
        for i in range(len(values)):
            if values[0]:
                P[n,i] = values[0]/factorial(i)
            values = [b-a for a,b in zip(values, values[1:])]
    root = {(0,3): Q(1)}
    for i in range(2,-7,-1):
        sq = multiply(root,root,-2,5,limit,i+3)
        for n in range(limit+1):
            delta = P.get((n,i+3),Q(0))-sq.get((n,i+3),Q(0))
            if delta:
                root[n,i] = delta/2
    return P, root, multiply(P,root,-2,5,limit,0)


def symbols(bg,j,limit,targets=(8,6,4)):
    P,root,partner = bg
    def mul(A,B,right_shift,floor):
        return multiply(A,B,right_shift,5,limit,floor)
    dP = {(0,2*j-h):comb(j,h)*falling(R-4+2*j,h) for h in range(j+1)}
    droot = {}
    for i in range(2*j-3,-7,-1):
        lhs = add((1,mul(root,droot,R-2,i+3)),(1,mul(droot,root,-2,i+3)))
        for n in range(limit+1):
            delta = dP.get((n,i+3),Q(0))-lhs.get((n,i+3),Q(0))
            if delta:
                droot[n,i] = delta/2
    dQ = add((1,mul(dP,root,-2,0)),(1,mul(P,droot,R-2,0)))
    pp = mul(P,P,-4,0)
    dpp = add((1,mul(dP,P,-4,0)),(1,mul(P,dP,R-4,0)))
    floor = min(targets)
    out = add((1,mul(dQ,partner,-6,floor)),(1,mul(partner,dQ,R-6,floor)),
              (-1,mul(dpp,P,-4,floor)),(-1,mul(pp,dP,R-4,floor)))
    ops = {}
    for n in range(limit+1):
        for l,target in enumerate(targets):
            f = sum((v*falling(R,k)[target] for (grade,k),v in out.items()
                     if grade==n and k>=target),fmpq_poly())
            assert f.degree() <= 12+2*j-target
            ops[j,n,l] = f
    return ops


def power_series_matrix(ops,slots,cap,depth):
    mats = []
    for n in range(depth):
        rows = []
        for l in range(3):
            for k in range(cap-4-2*l+1):
                row = []
                for j in slots:
                    poly = (R+5*n)**k*ops[j,n,l]
                    assert poly.degree() <= cap+2*j
                    row.extend(poly[i] for i in range(cap+2*j+1))
                rows.append(row)
        mats.append(fmpq_mat(rows))
    return mats


def pivots(A):
    rref, rank = A.rref()
    return [next(j for j in range(A.ncols()) if rref[i,j]) for i in range(rank)]


def sub(A,rows,cols):
    return fmpq_mat([[A[i,j] for j in cols] for i in rows])


def pivot_profile(series):
    # Invert the constant-unit block, take its Schur complement, divide by T.
    profile = []
    while series:
        A = series[0]
        cols = pivots(A)
        rank = len(cols)
        profile.append(rank)
        if rank == min(A.nrows(), A.ncols()):
            return profile
        if not rank:
            series = series[1:]
            continue
        rows = pivots(sub(A,range(A.nrows()),cols).transpose())
        tail_i = [i for i in range(A.nrows()) if i not in rows]
        tail_j = [j for j in range(A.ncols()) if j not in cols]
        leading_inv = sub(A,rows,cols).inv()
        solution, residual = [], []
        for n,M in enumerate(series):
            b = sub(M,rows,tail_j)
            for h in range(1,n+1):
                b -= sub(series[h],rows,cols)*solution[n-h]
            solution.append(leading_inv*b)
            d = sub(M,tail_i,tail_j)
            for h in range(n+1):
                d -= sub(series[h],tail_i,cols)*solution[n-h]
            residual.append(d)
        assert not any(residual[0].entries())
        series = residual[1:]
    return profile


if __name__ == "__main__":
    for name,seed in seeds():
        for d in (15,20):
            seed = repair(seed,d)
        bg = background(seed,4)
        ops = {}
        for j in range(3):
            ops.update(symbols(bg,j,4))
        for label,slots,cap in (("a",(1,0),21),("b",(2,0),21),("c",(2,1),24)):
            series = power_series_matrix(ops,slots,cap,5)
            profile = pivot_profile(series)
            assert sum(profile) == series[0].ncols()
            print(name,label,"unit pivots by invariant-factor valuation",profile,flush=True)
