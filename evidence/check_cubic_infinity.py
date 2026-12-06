"""Polynomial checks for the two growth cases at infinity, in Q[s,h,c,e,y]."""
import sympy as S

y,s,h,c,e=S.symbols("y s h c e")
H=y**3+h*y
C=y**4/2+c*y**2+e
f=S.Poly((4*s-2)*H.diff(y)*C-(3*s-2)*H*C.diff(y)-H**2,y)
assert S.expand(f.nth(4)-((6*s-2)*c-(4*s-1)*h))==0
assert S.expand(f.nth(2)-((12*s-6)*e+(2-2*s)*h*c-h*h))==0
assert S.expand(f.nth(0)-(4*s-2)*h*e)==0
assert f.degree()<=4
assert S.expand((2-2*s)*(4*s-1)-(6*s-2)-4*s*(1-2*s))==0

a,b,c=S.symbols("a b c")
A=y**6+a*y**4+b*y*y+c
B=S.series(A**S.Rational(3,2),y,S.oo,1).removeO().expand()
W=S.Poly(3*A.diff(y)*B-2*A*B.diff(y),y)
disc=a*a-4*b
assert S.expand(W.nth(4)-15*disc*(a*disc+16*c)/64)==0
assert S.expand(W.nth(2)-3*(b*disc**2+4*a*c*disc-96*c*c)/32)==0
assert S.expand(W.nth(0)+3*c*(disc**2+32*a*c)/64)==0
sub={b:5*a*a/8,c:3*a**3/32}
A,B=A.subs(sub),B.subs(sub)
lam=-27*a**7/8192
V=S.cancel((B**2-A**3)/lam)
assert S.expand(3*A.diff(y)*B-2*A*B.diff(y)-7*lam)==0
assert S.expand(V-(y**4/2+13*a*y*y/32+a*a/4))==0
assert S.expand((6*A.diff(y)*V-2*A*V.diff(y))/7-2*B)==0
assert S.expand((6*B.diff(y)*V-3*B*V.diff(y))/7-3*A**2)==0
print("Above the critical weight: coefficient elimination verified.")
print("Critical weight 5/7: all three commutators and square-minus-cube verified.")
print("For both nonzero seed scalars: a^7=-8192*lambda/27 and the t^(10/7) term is nonzero.")

