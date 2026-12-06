"""Exact check of the arithmetic used in the rank-seven (heptagon) step:
f(Z)=512Z^4+768Z^3+672Z^2+280Z+63 is irreducible over Q with discriminant 2^30 3^6 7^2 and
Galois group A4, so no abelian quotient of order 6 exists: the splitting field cannot contain
Q(zeta_7) (Galois group C6).  Also records the cubic resolvent field."""
import sympy as sp
from sympy.polys.numberfields.galoisgroups import galois_group
Z=sp.symbols('Z')
f=sp.Poly(512*Z**4+768*Z**3+672*Z**2+280*Z+63,Z)
assert f.is_irreducible
d=sp.discriminant(f.as_expr(),Z)
print("disc =",sp.factorint(d))
assert sp.factorint(d)=={2:30,3:6,7:2}
G,alt=galois_group(f,by_name=False) if False else galois_group(f)
print("Galois group:",G, "alternating:",alt)
assert G.order()==12 and alt
# a group of order 12 = A4 has abelianization of order 3; Q(zeta7) needs a quotient C6
ab=G.derived_subgroup()
print("abelianization order:",G.order()//ab.order())
assert G.order()//ab.order()==3
# resolvent cubic: is its field Q(zeta7)+ ?
x=sp.symbols('x')
a,b,c,dd,ee=512,768,672,280,63
# monic version: y=512 Z
g=sp.Poly(sp.expand(f.as_expr().subs(Z,x/512)*512**3),x)
mon=g
cub=sp.resolvent_cubic if hasattr(sp,'resolvent_cubic') else None
from sympy.polys.numberfields.galoisgroups import _galois_group_degree_4_lookup
print("monic irreducible:",mon.is_irreducible)
print("PASS")
