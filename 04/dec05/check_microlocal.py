"""Microlocal controls independent of the construction worker. Python 3, SymPy."""
from collections import defaultdict
from fractions import Fraction
from math import comb, factorial, gcd

import sympy as S


def falling2(j, r):
    result = 1
    for k in range(r):
        result *= j - 2*k
    return result


def clean(entries):
    return {key: value for key, value in entries.items() if value}


def multiply(left, right):
    """Regular polynomial b-coefficients; eta exponents can be negative and odd."""
    out = defaultdict(Fraction)
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            for r in range(k+1):
                out[i+k-r, j+l-2*r] += a*b*comb(k, r)*falling2(j, r)
    return clean(out)


def translate(A, gamma):
    # The exponent on a test exponential exp(v*b) is
    # gamma*(sqrt(eta^2+2v)-eta). Its v^r coefficient is
    # gamma*falling2(1,r)*eta^(1-2r)/r!. Use the derivative of
    # the generating series to get the coefficients of its exponential.
    highest = max(i for i, _ in A)
    coeff = [{0: Fraction(1)}]
    for n in range(1, highest+1):
        row = defaultdict(Fraction)
        for r in range(1, n+1):
            scale = gamma*Fraction(r*falling2(1,r), n*factorial(r))
            for j, x in coeff[n-r].items():
                row[j+1-2*r] += scale*x
        coeff.append(clean(row))
    result = defaultdict(Fraction)
    for (i, j), a in A.items():
        for d in range(i+1):
            for e, x in coeff[d].items():
                result[i-d,j+e] += a*x*(factorial(i)//factorial(i-d))
    return clean(result)


def face(A, slope):
    peak = max(slope*j-i for i,j in A)
    return {k:v for k,v in A.items() if slope*k[1]-k[0] == peak}


def translation_test():
    gamma = Fraction(3,2)
    A = {(2, -5): 3, (1, 3): -2, (5, 0): 7}
    B = {(3, 1): 2, (2, -4): -5, (0, 2): 9}
    assert translate(translate(A, gamma), -gamma) == A
    assert translate(multiply(A,B), gamma) == multiply(translate(A,gamma), translate(B,gamma))
    F = {(2,3): 1, (1,2): -2*gamma, (0,1): gamma**2}
    assert translate(F, gamma) == {(2,3): 1, (0,0): -gamma}
    F2, F3 = multiply(F,F), multiply(multiply(F,F),F)
    for A, powers in ((F,1),(F2,2),(F3,3)):
        B = translate(A,gamma)
        assert face(B,Fraction(1)) == {(2*powers,3*powers):1}
        for m in (Fraction(8,7), Fraction(2), Fraction(7,2)):
            assert face(B,m) == face(A,m)


def inverse_test():
    # D = eta^3*(b+rho) = (b+rho)eta^3+3eta, inverse = (b+rho)^-1 eta^-3.
    # Check eta^(-2r) on both sides as identities, including odd negative eta.-order.
    x = S.Symbol("x")
    for r in range(26):
        term = x*falling2(3,r)*S.diff(1/x,x,r)/factorial(r)
        if r:
            term += 3*falling2(1,r-1)*S.diff(1/x,x,r-1)/factorial(r-1)
        assert S.cancel(term) == int(r==0)
    assert falling2(-3,1)+3 == 0
    D = {(1,3):1,(0,3):2,(0,1):3}
    t = {(0,-1):1}
    comm = defaultdict(Fraction,multiply(D,t))
    for key,value in multiply(t,D).items():
        comm[key] -= value
    assert clean(comm) == {(0,0):1}


def breakpoint_test():
    pairs = 0
    for p in range(1,15):
        for q in range(p,25):
            if gcd(p,q) != 1:
                continue
            total = p+q
            zero = Fraction(2*total-1,3*total-2)
            assert zero.denominator > 3*q-1
            pairs += 1
    allowed = {Fraction(2-i,3-j) for j in (1,2) for i in (0,1,2)
               if Fraction(2-i,3-j) > Fraction(2,3)}
    assert allowed == {1,2}
    z = S.Symbol("z")
    # m=2: bound deg N<=2; solve the unscaled polynomial equation for arbitrary N.
    phi = z**2*(z+2)
    cols = []
    for j in range(3):
        v = S.Poly(4*phi*S.diff(z**j,z)-3*S.diff(phi,z)*z**j,z)
        cols.append(S.Matrix([v.nth(i) for i in range(5)]))
    mat = S.Matrix.hstack(*cols)
    rhs = S.Poly(4*z*phi,z)
    aug = mat.row_join(S.Matrix([rhs.nth(i) for i in range(5)]))
    assert (mat.rank(),aug.rank()) == (3,4)
    assert S.residue(1/((z-2)*(z-3)),z,2) == -1
    assert S.diff(-1/(z-2),z) == 1/(z-2)**2
    return pairs


def singular_quantum_control():
    # Uniformize b=rho/(w^3-1); then 2*h^(2/3)*E is a constant multiple
    # of d/dw and [w/(2*rho),L]=1/3. No formal numerical powers needed.
    w, rho = S.symbols("w rho", nonzero=True)
    b = rho/(w**3-1)
    h = b**2*(b+rho)
    a = 2*rho**2*w**2/(w**3-1)**2
    M = w/(2*rho)
    assert S.cancel(a**3 - 8*h**2) == 0
    assert S.cancel(a/S.diff(b,w)+2*rho/3) == 0
    assert S.cancel(-a*S.diff(M,w)/S.diff(b,w)) == S.Rational(1,3)
    assert S.cancel(4*M/a**2-1/(2*rho*b**3*(b+rho))) == 0


if __name__ == "__main__":
    inverse_test()
    translation_test()
    pairs = breakpoint_test()
    singular_quantum_control()
    print("PASS: two-sided inverse and Weyl relation; exponential-symbol translation;")
    print(f"opposite translation, products, squared/cubed faces, {pairs} coprime ratios;")
    print("m=2 ranks 3/4, split/repeated pole controls, singular exact quantum mate.")

