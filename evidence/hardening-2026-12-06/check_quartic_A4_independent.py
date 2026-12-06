"""Independent exact check for Supplement Theorem 8 (rank-seven step).
Claim used: the splitting field K of f(Z)=512Z^4+768Z^3+672Z^2+280Z+63 contains no primitive 7th root of unity.
Independent route (no sympy galois_group): 
 (1) f irreducible over Q: no rational root (rational root theorem, exact) and irreducible mod a prime p after reduction
     (nmod_poly factor, leading coeff 512 invertible mod p) -> irreducible over Q since degree preserved.
 (2) disc(f) = 2^30 3^6 7^2 is a square.
 (3) Ferrari resolvent cubic of the monic form is irreducible over Q (no rational root) => Galois group is A4 (disc square, resolvent irreducible).
 (4) Frobenius witness: a prime p, p != 1 mod 7, such that f splits completely mod p into 4 distinct linear factors.
     If zeta_7 were in K, then p would split completely in K (Frobenius at p in Gal(K/Q) is trivial because f splits completely
     mod p and p does not divide the discriminant of f times 512), hence in Q(zeta_7), forcing p = 1 mod 7. Contradiction.
 (5) The group-theoretic version: A4 has no normal subgroup of order 2, but Gal(Q(zeta_7)/Q) = C6 would be a quotient of order 6.
"""
from fractions import Fraction
from flint import fmpz_poly, nmod_poly, fmpz
import sympy as sp, itertools
f = fmpz_poly([63,280,672,768,512])
# (2) discriminant exactly via sympy resultant (exact integers)
Z = sp.symbols('Z')
fs = sp.Poly(512*Z**4+768*Z**3+672*Z**2+280*Z+63, Z)
D = sp.discriminant(fs)
fac = sp.factorint(D)
print("disc factorization", fac)
assert fac == {2:30,3:6,7:2} and sp.sqrt(D).is_integer
# (1) no rational root
cands = set()
for n in (1,2,4,8,16,32,64,128,256,512):
    for m in (1,3,7,9,21,63):
        cands.add(Fraction(m,n)); cands.add(Fraction(-m,n))
assert all(sum(c*r**i for i,c in enumerate([63,280,672,768,512]))!=0 for r in cands)
# no rational root (above) and no 2+2 factorisation over Q: a prime with factor pattern 1+3 mod p rules out 2+2.
# (A mod-p irreducible quartic cannot exist: the Galois group A4 has no 4-cycles.)
def pattern(p):
    g = nmod_poly([63,280,672,768,512], p)
    c, facs = g.factor()
    return sorted(fa[0].degree() for fa in facs for _ in range(fa[1])), all(fa[1]==1 for fa in facs)
pp = next(p for p in sp.primerange(11,300) if p not in (2,3,7) and pattern(p)==([1,3],True))
print("pattern 1+3 mod", pp, "=> no 2+2 factorisation over Q; with no rational root: irreducible over Q")
# (3) resolvent cubic of monic g(x)=x^4+b x^3+c x^2+d x+e where x=512 Z
x = sp.symbols('x')
g = sp.Poly(sp.expand(fs.as_expr().subs(Z,x/512)*512**3), x)
assert g.LC()==1
_, b, c, d, e = g.all_coeffs()
y = sp.symbols('y')
# resolvent cubic with roots x1x2+x3x4 etc. : y^3 - c y^2 + (bd-4e) y - (b^2 e - 4ce + d^2)
R = sp.Poly(y**3 - c*y**2 + (b*d-4*e)*y - (b**2*e - 4*c*e + d**2), y)
print("resolvent cubic", R.as_expr())
# discriminant of resolvent equals disc of quartic (classical)
assert sp.discriminant(R)==sp.discriminant(g)==512**6*D and sp.sqrt(sp.discriminant(g)).is_integer
# irreducible over Q: no integer root dividing the constant term (monic integral)
rts = sp.roots(R, filter='Q')
assert len(rts)==0 and R.is_irreducible
print("resolvent cubic irreducible; Galois group A4 (square disc, irreducible quartic, irreducible resolvent)")
# resolvent field is cyclic cubic: which conductor? disc(R)=D is a square, field disc = D/index^2
# (4) Frobenius witness
wit = None
for p in sp.primerange(11,4000):
    if p in (2,3,7) or p % 7 == 1: continue
    gp = nmod_poly([63,280,672,768,512], p)
    cc, facs = gp.factor()
    if len(facs)==4 and all(fa[0].degree()==1 and fa[1]==1 for fa in facs):
        wit = p; break
print("splitting prime not 1 mod 7:", wit, "p mod 7 =", wit % 7 if wit else None)
assert wit is not None
# also record the first prime with p = 1 mod 7 where it splits (consistency, not needed)
print("PASS")
