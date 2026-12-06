"""Independent exact controls for the gcd-three global necessity proof."""

from fractions import Fraction
from math import comb, gcd, prod

import sympy as sp


z = sp.symbols("z")


def clock(polynomial, primitive, exponent):
    return sp.cancel(sp.diff(primitive, z)
                     - exponent * sp.diff(polynomial, z) * primitive / polynomial)


def edge_controls():
    cubic = z * (z**2 + 1)
    # t^9 xi^3 + t^2 xi. The first edge equation passes at m=7/2.
    primitive = -sp.Rational(3, 4) * cubic * (3 * z**2 + 2)
    assert clock(cubic, primitive, sp.Rational(5, 3)) == 1

    rho = sp.symbols("rho", nonzero=True)
    assert clock(z * (z - rho)**2, -3*z*(z-rho)/rho, sp.Rational(2, 3)) == 1
    three_roots = z*(z-1)*(z-2)
    terms = [sp.expand(3*three_roots*sp.diff(z**i, z)
                       - 2*sp.diff(three_roots, z)*z**i) for i in range(3)]
    matrix = sp.Matrix([[term.coeff(z, i) for term in terms] for i in range(5)])
    rhs = sp.Matrix([sp.expand(3*three_roots).coeff(z, i) for i in range(5)])
    assert (matrix.rank(), matrix.row_join(rhs).rank()) == (3, 4)


def crossings(n, k):
    """Finite arithmetic check. Ignore constraints other than degree and diagonal."""
    paths = []
    for j in range(1, k):
        for i in range(n):
            slope = Fraction(n-i, k-j)
            if slope <= Fraction(n, k):
                continue
            mate_degree = k * (slope-1) / (slope*k-n)
            if mate_degree < 2 or mate_degree.denominator != 1 or i == j:
                continue
            edge = (n, k, i, j, slope, mate_degree)
            if i < j:
                paths.append([edge])
            else:
                paths.extend([edge, *tail] for tail in crossings(i, j))
    return paths


def primitive_controls():
    h = z**6*(z**3-1)**2
    r = z*(z**3-1)
    third = sp.Rational(1, 3)
    assert clock(h, r, third) == 1
    # Six at 0 and two at 1 pass the primitive even with both marks present.
    # Pullback branching over a double zero yields a genuinely simple unmarked root.
    substitution = 1+z**2
    derivative = sp.diff(substitution, z)
    pulled_h = sp.cancel(h.subs(z, substitution)/derivative**3)
    pulled_r = sp.cancel(r.subs(z, substitution)/derivative)
    assert sp.Poly(pulled_h, z).nth(0) == 0 and sp.Poly(pulled_h, z).nth(1) != 0
    assert clock(pulled_h, pulled_r, third) == 1


def left_product(left, right):
    result = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            for contraction in range(k+1):
                fall = prod(j-r for r in range(contraction))
                exponent = i+k-contraction, j+ell-contraction
                result[exponent] = result.get(exponent, 0) + a*b*comb(k, contraction)*fall
    return {key: value for key, value in result.items() if value}


def physical_controls():
    physical_v = {(1, 2): 1, (0, 1): 2}
    power = {(0, 0): 1}
    count = 0
    for b in range(7):
        for a in range(10):
            expression = left_product({(0, -a): 1}, power)
            for slope in [Fraction(5, 4), Fraction(3), Fraction(7, 2)]:
                weights = {key: slope*key[1]-key[0] for key in expression}
                maximum = max(weights.values())
                assert [key for key in expression if weights[key] == maximum] == [(b, 2*b-a)]
                assert expression[(b, 2*b-a)] == 1
                count += 1
        power = left_product(power, physical_v)
    return count


if __name__ == "__main__":
    edge_controls()
    primitive_controls()
    paths = [path for k in (1, 2, 3) for n in range(k+1, 81) for path in crossings(n, k)]
    assert paths == [[(6, 3, 0, 1, 3, 2)]]
    candidates = [(a, b) for b in range(1, 16) for a in range(1, b)
                  if b % a and gcd(a, b) >= 4]
    assert candidates == [(8, 12), (10, 15)]
    print("Primitive, unmarked simple root, fractional mate, repeated and split cubics: pass")
    print("Crossings through n=80:", paths)
    print("Physical left-product leading faces:", physical_controls())
    print("Reduced pairs through max=15 after gcd 1,2,3:", candidates)
