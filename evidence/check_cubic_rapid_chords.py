"""Infinity chord frequencies of the two normalized cubic pairs."""
import sympy as sp

y, x, d, X, Z = sp.symbols("y x d X Z")
A = y**6 + y**4 + 5*y**2/8 + sp.Rational(3,32)
B = y**9 + 3*y**7/2 + 21*y**5/16 + 35*y**3/64 + 63*y/512
C = y**4/2 + 13*y**2/32 + sp.Rational(1,4)

def chord(f):
    return sp.cancel((f.subs(y,x+d) - f.subs(y,x-d))/(2*d))

a = sp.expand(chord(A)/x).subs({x**2:X,d**2:Z})
b = sp.expand(chord(B)).subs({x**2:X,d**2:Z})
c = sp.expand(chord(C)/x).subs({x**2:X,d**2:Z})
quartic = 512*Z**4+768*Z**3+672*Z**2+280*Z+63
assert sp.expand(512*b.subs(X,0)-quartic) == 0
assert sp.cancel(c - (32*X+32*Z+13)/16) == 0
off = -Z-sp.Rational(13,32)
assert sp.monic(sp.gcd(a.subs(X,off), b.subs(X,off)), Z) == Z-sp.Rational(9,64)
assert sp.Poly(quartic,Z).is_irreducible
group, alternating = sp.polys.numberfields.galois_group(quartic,Z)
assert alternating and group.order() == 12
# Alternative pencil tests away from the critical exponent.
assert sp.gcd(A.diff(y),B.diff(y)) == 1
assert sp.gcd_list([(y+1)**m-y**m for m in (6,9,4)]) == 1
# Removing every edge in one parallel class leaves paths for all matrix units.
for edge_sum in range(7):
    for i in range(7):
        for j in range(7):
            if i != j and (i+j)%7 == edge_sum:
                assert any(k not in (i,j) and (i+k)%7 != edge_sum
                           and (k+j)%7 != edge_sum for k in range(7))
print("Four central squared shifts, one off-centre shift, Galois A4,")
print("two noncritical gcds, and all seven root-subgroup matching checks passed.")
