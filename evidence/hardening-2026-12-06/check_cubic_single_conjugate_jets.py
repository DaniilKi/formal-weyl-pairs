"""Nonlinear conjugate jets with the physical a fixed; exact rational arithmetic."""
from itertools import product
import sympy as sy
from flint import fmpq, fmpq_mat
from check_cubic_convergence import DATA, ROWS, SLOTS, T, ZERO, comm, multiply, linear_matrix, triple, seeds

def test(shape,raw,limit=17):
    lam=fmpq(-351 if shape=='Consecutive' else -6831,56); actual=triple(raw,lam)
    parameters=sy.symbols('d3 d4 d5'); origin=(0,0,0)
    A={(op,0):{origin:row[0]} for op,row in actual.items()}; rels=[]
    slots=[sl for sl in SLOTS if sl!=('p',4)]
    for n in range(1,limit+1):
        mat=linear_matrix(actual,n); idx=[SLOTS.index(sl) for sl in slots]; fixed=SLOTS.index(('p',4))
        H=fmpq_mat([[r[i] for i in idx] for r in mat]); M=sy.Matrix([[sy.Rational(str(v)) for v in r] for r in H.tolist()]); cols=M.rref()[1]; rows=M.T.rref()[1]; inv=fmpq_mat([[H[i,j] for j in cols] for i in rows]).inv();free=list(set(range(len(slots)))-set(cols)); assert len(free)<=1
        # Coefficients of the centered slot in the TRUE fixed-a series.
        ap=actual['p'].get(n,ZERO)[4]/16
        rhs={origin:[-r[fixed]*ap for r in mat]}
        for left,right in [('p','q'),('p','v'),('q','v'),('p','p')]:
            s,u=DATA[left][1],DATA[right][1]; out={}
            for i in range(1,n):
                for (ex,p),(ey,q) in product(A.get((left,i),{}).items(),A.get((right,n-i),{}).items()):
                    key=tuple(a+b for a,b in zip(ex,ey)); poly=(multiply if left==right else comm)(p,s+i,q,u+n-i)
                    out[key]=out.get(key,ZERO)+poly
            for key,poly in out.items():
                val=poly((T-1-n-s-u)/2); vec=rhs.setdefault(key,[fmpq(0)]*len(ROWS));
                # P² and [Q,V] share the same exterior shift -8.
                for row,(a,b,h) in enumerate(ROWS):
                    if (a,b)==(left,right): vec[row]-=val[h]
                    if left==right and (a,b)==('q','v'): vec[row]+=3*val[h]
        if n==10: rhs[origin][ROWS.index(('p','q',0))]+=lam
        if free and n!=2:
            key=tuple(int(i==n) for i in (3,4,5)); assert any(key)
            rhs.setdefault(key,[fmpq(0)]*len(ROWS))
        obstructions={}
        for key,vec in rhs.items():
            # Parameters denote departures from the known seed's free coordinates.
            fval=fmpq(0)
            if free and n!=2:
                if key==tuple(int(i==n) for i in (3,4,5)): fval=1
                elif key==origin:
                    op,j=slots[free[0]]; fval=actual[op].get(n,ZERO)((T-1-n-DATA[op][1])/2)[j]
            vec=fmpq_mat([[v-(H[i,free[0]]*fval if free else 0)] for i,v in enumerate(vec)])
            sol=inv*fmpq_mat([[vec[i,0]] for i in rows]); residual=vec-fmpq_mat([[H[i,j] for j in cols] for i in range(len(ROWS))])*sol
            for i,val in enumerate(residual.entries()):
                if val:obstructions[i]=obstructions.get(i,0)+sy.Rational(str(val))*sy.prod(g**e for g,e in zip(parameters,key))
            vals={j:sol[i,0] for i,j in enumerate(cols)}
            if free: vals[free[0]]=fval
            for (op,j),v in list(zip(slots,[vals[i] for i in range(8)]))+[(('p',4),ap if key==origin else 0)]:
                if v:
                    block=A.setdefault((op,n),{}); block[key]=block.get(key,ZERO)+v*(2*T+1+n+DATA[op][1])**j
        if obstructions:
            rels+=list(obstructions.values()); G=sy.groebner(rels,*parameters); rels=[g.as_expr() for g in G.polys]
            print(shape,n,rels,flush=True)
            if n==10:
                assert rels==([parameters[0],parameters[1],parameters[2]**2+2*parameters[2]] if shape=='Consecutive' else [parameters[0],parameters[2]**2+2*parameters[2]])
            if all(G.reduce(v)[1]==0 for v in parameters if shape=='Consecutive' or v!=parameters[1]):break
    assert n==15 and rels==([*parameters] if shape=='Consecutive' else [parameters[0],parameters[2]])

if __name__=='__main__':
    for shape,seed in seeds():test(shape,seed)
