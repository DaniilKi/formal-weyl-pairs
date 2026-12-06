"""Independent re-enumeration of the local pole types of the (6,9) coefficient system.
Rebuilds, from the semigroup <4,6,9> only, the closed semimodules S (0 in S, cofinite in N0,
S+{4,6,9} in S), the adjoint-symmetric ones, the roots of the indicial polynomials A_m, and the
triple (alpha2,beta4,gamma6) in A_6 = (e)_6 + alpha2 (e)_2 (e-4)_2 + beta4 e(e-5) + gamma6.
Scope: finite enumeration over gaps {1,2,3,5,7,11}; says nothing about existence of a pole."""
import itertools, sys, sympy as sp
e=sp.symbols('e')
gens=(4,6,9)
# gaps of <4,6,9>
sg={0}
for n in range(1,60):
    if any(n-g in sg for g in gens if n-g>=0): sg.add(n)
gaps=[n for n in range(60) if n not in sg]
print("gaps of <4,6,9>:",gaps)
assert gaps==[1,2,3,5,7,11]
N=40
found=[]
for k in range(len(gaps)+1):
  for H in itertools.combinations(gaps,k):
    S=set(range(N))-set(H)
    if not all((s+g in S) for s in S for g in gens if s+g<N-12 ): continue
    g=len(H)
    def roots(m): return sorted(s-g for s in S if s-m not in S and s<N-12)
    ok=True
    for m in (6,9,4):
        r=roots(m)
        if len(r)!=m or sorted(m-1-x for x in r)!=r: ok=False
    if not ok: continue
    r6=roots(6)
    A=sp.expand(sp.prod([e-x for x in r6]))
    ff=lambda a,n: sp.prod([a-i for i in range(n)])
    a2,b4,c6=sp.symbols('a2 b4 c6')
    eq=sp.Poly(sp.expand(A-(ff(e,6)+a2*e*(e-1)*(e-4)*(e-5)+b4*e*(e-5)+c6)),e).all_coeffs()
    sol=sp.solve(eq,[a2,b4,c6],dict=True)
    assert len(sol)==1, (H,eq)
    found.append((H,(sol[0][a2],sol[0][b4],sol[0][c6])))
for f in found: print(f)
expected=[(0,0,0),(-6,-36,-144),(-18,-36,0),(-24,36,504),(-30,0,0),(-36,144,576),(-42,0,0),(-60,720,0),(-84,756,5544)]
got=sorted(t for _,t in found)
assert got==sorted(expected), got
nu=sorted(-t[0]//6 for t in got if t[0]!=0)
print("closed semimodules symmetric:",len(found)," nu =",nu)
assert nu==[1,3,4,5,6,7,10,14]
print("PASS")
