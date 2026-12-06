"""Actual reduced chart determinants and a finite-fibre tangency control."""
import sympy as sy
from flint import fmpq_mpoly_ctx

import audit_cubic_single_jet as jet
from cubic_b_equations import Equations


def sign(indices):
    inversions = sum(u>v for i,u in enumerate(indices) for v in indices[i+1:])
    return (-1)**inversions


def complement(series, top_rows, top_cols):
    left = [i for i in range(series[0].nrows()) if i not in top_rows]
    right = [i for i in range(series[0].ncols()) if i not in top_cols]
    a = [jet.sub(m,top_rows,top_cols) for m in series]
    c = [jet.sub(m,left,top_cols) for m in series]
    inv = a[0].inv()
    solution, reduced = [], []
    for n,m in enumerate(series):
        b = jet.sub(m,top_rows,right)
        for h in range(1,n+1):
            b -= a[h]*solution[n-h]
        solution.append(inv*b)
        d = jet.sub(m,left,right)
        for h in range(n+1):
            d -= c[h]*solution[n-h]
        reduced.append(d)
    parity = sign(top_rows+left)*sign(top_cols+right)
    return a[0].det(), parity, reduced


def initial_det(series):
    order,unit,ranks = 0,jet.Q(1),[]
    while series:
        m = series[0]
        cols = jet.pivots(m)
        rank = len(cols)
        ranks.append(rank)
        if rank==m.ncols():
            return order,unit*m.det(),ranks
        if rank:
            rows = jet.pivots(jet.sub(m,range(m.nrows()),cols).transpose())
            d,parity,series = complement(series,rows,cols)
            unit *= parity*d
        assert not any(series[0].entries())
        order += series[0].nrows()
        series = series[1:]
    raise ValueError("More input coefficients are needed")


def chart_minors():
    # Original order: three derivative blocks, then b and c jet columns.
    # Put highest jets and their triangular solving equations first.
    index = {(h,k):i for i,(h,k) in enumerate(
        (h,k) for h,start in ((8,10),(6,12),(4,14)) for k in range(26-start))}
    top_rows = [index[h,B-(18-h)] for B in range(10,26)
                for h in (8,6) if B>=18-h]
    top_cols = [22+B-6 for B in (10,11)]
    top_cols += [j for B in range(12,26) for j in (B-4,22+B-6)]
    for name,seed in jet.seeds():
        for correction in (15,20):
            seed = jet.repair(seed,correction)
        bg = jet.background(seed,4)
        ops = {key:value for slot in (1,0)
               for key,value in jet.symbols(bg,slot,4).items()}
        series = jet.power_series_matrix(ops,(1,0),19,5)
        hd,parity,low = complement(series,top_rows,top_cols)
        assert hd == jet.Q(21,16)**2*jet.Q(1,64)**14
        val,lc,ranks = initial_det(low)
        full_val,full_lc,_ = initial_det(series)
        assert (full_val,full_lc)==(val,parity*hd*lc)
        assert val==(19 if name=="Consecutive" else 16)
        yield name,val,lc,ranks


def tangency_control():
    # At x=t the assigned vector field is correct; at x=-t it is wrong.
    # The raw equation has two simple geometric points over Q(t).
    t,x,s,u = sy.symbols("t x s u")
    f = x*x-t*t
    phi = t
    residual = t*sy.diff(f,t)+phi*sy.diff(f,x)
    X = sy.Matrix([[0,t*t],[1,0]])
    I = sy.eye(2)
    H = -2*t*t*I+2*t*X
    norm = (s*I+H+u*X).det()
    numerator = sy.diff(norm,u).subs({s:0,u:0})
    denominator = sy.diff(norm,s).subs({s:0,u:0})
    assert residual.subs(x,t)==0 and residual.subs(x,-t)==-4*t*t
    assert sy.expand(denominator)==-4*t*t and sy.cancel(numerator/denominator)==t
    # If both branches integrate, the two first derivatives vanish.
    assert sy.expand((s*I+u*X).det()).as_poly(s,u).total_degree()==2
    return numerator,denominator


def seed_equations(depth=5):
    eq = Equations()
    rows,num = eq.separator()
    ctx = fmpq_mpoly_ctx.get(('tau',))
    tau = ctx.gen(0)
    retained = [eq.ids[f'{s}{i}'] for s,stop in (('b',8),('c',4)) for i in range(stop)]
    for name,seed in jet.seeds():
        for k in range(15,5*depth,5):
            seed = jet.repair(seed,k)
        seed_slots = {s:[] for s in 'abc'}
        for n in range(depth):
            r = 5*n
            f = seed[f'p{r}']
            if not n:
                f -= jet.falling(jet.R-1,3)*jet.falling(jet.R,3)
            for s,j in (('a',2),('b',1),('c',0)):
                coeff = f[2*j]
                seed_slots[s].append(coeff)
                f -= coeff*jet.falling(jet.R,j)*jet.falling(jet.R+r+j-4,j)
            assert not f
        lam = jet.Q(-351 if name=='Consecutive' else -6831,56)
        values = [lam*tau**2]
        for s,cap in (('a',25),('b',11),('c',9)):
            for k in range(cap):
                values.append(sum((v*(5*n)**k*tau**n for n,v in enumerate(seed_slots[s])),
                                  ctx.constant(0)))

        def evaluate(f):
            g = f.compose(*values,ctx=ctx)
            return [g[(i,)] for i in range(depth)]

        assert not any(any(evaluate(f)) for f in rows)
        assert not any(evaluate(num-eq.g[0]*eq.var('a',10)))
        # Differentiate the explicit reduced constraints as polynomials. This
        # reconstructs the local determinant independently of fractional roots.
        entries = [[evaluate(f.derivative(j)) for j in retained] for f in rows]
        series = [jet.fmpq_mat([[g[n] for g in row] for row in entries]) for n in range(depth)]
        yield name, initial_det(series)


if __name__=="__main__":
    independent = dict(seed_equations())
    for name,val,lc,ranks in chart_minors():
        assert independent[name]==(val,lc,ranks)
        print(name,"reduced pivot ranks",ranks,"order in t",5*val)
        print("leading coefficient =",lc)
    print("two-point control numerator, denominator",tangency_control())
