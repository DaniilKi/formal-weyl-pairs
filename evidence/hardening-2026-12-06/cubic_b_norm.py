"""Multiplication pencil on the smooth isolated points of a square polynomial system.

Inputs are already specialized in the exact coefficient field. The small
control includes a double point removed by the Jacobian localization.
"""
from collections import deque
from math import prod
import sympy as sy


def localized_basis(equations,coordinates,domain,extra=()):
    jacobian = sy.Matrix(equations).jacobian(coordinates).det()
    inverse = sy.Dummy('inverse')
    variables = tuple(coordinates)+(inverse,)
    ideal = sy.groebner([*equations,*extra,inverse*jacobian-1],*variables,
                        domain=domain,order='grevlex')
    if not ideal.is_zero_dimensional:
        raise ValueError("Empty or nonfinite chart")
    return ideal,variables


def multiplication_matrices(equations,coordinates,observables,domain):
    ideal,variables = localized_basis(equations,coordinates,domain)
    leading = [p.LM(order=ideal.order).exponents for p in ideal.polys]
    zero = (0,)*len(variables)
    queue = deque([zero])
    seen = {zero}
    basis = []
    while queue:
        exponent = queue.popleft()
        if any(all(i>=j for i,j in zip(exponent,lm)) for lm in leading):
            continue
        basis.append(exponent)
        for i in range(len(variables)):
            child = exponent[:i]+(exponent[i]+1,)+exponent[i+1:]
            if child not in seen:
                queue.append(child)
                seen.add(child)
    positions = {e:i for i,e in enumerate(basis)}
    matrices = []
    for observable in observables:
        mat = sy.zeros(len(basis))
        for col,e in enumerate(basis):
            m = prod(v**k for v,k in zip(variables,e))
            r = ideal.reduce(sy.expand(m*observable))[1]
            for exponent,value in sy.Poly(r,*variables,domain=domain).terms():
                mat[positions[exponent],col] = value
        matrices.append(mat)
    return matrices


def norm_pair(T,X,Z):
    """Return numerator and denominator before specialization of Z."""
    identity = sy.eye(T.rows)
    polynomial = T.charpoly(Z).as_poly()
    cs = polynomial.all_coeffs()
    pencil = identity
    numerator = sy.trace(X)
    for c in cs[1:-1]:
        pencil = T*pencil+c*identity
        numerator = Z*numerator+sy.trace(X*pencil)
    return sy.factor(numerator),sy.factor(polynomial.diff().as_expr())


def cubic_equations(t,lam,a_jets,domain):
    """Specialize the finite equations in t and the ten values a0,...,a9.

    The field domain must implement exact arithmetic for these input germs.
    Independent transcendental placeholders specify a generic fibre.
    """
    from cubic_b_equations import Equations
    if len(a_jets)!=10:
        raise ValueError("Expected a0,...,a9")
    eq = Equations()
    rows,numerator = eq.separator()
    L = lam*t**10
    coordinates = sy.symbols('b0:8 c0:4')
    indices = [eq.ids[str(x)] for x in coordinates]
    coeff_vars = {0:L,**{eq.ids[f'a{i}']:v for i,v in enumerate(a_jets)}}

    def specialize(f):
        terms = {}
        for e,c in f.terms():
            exponent = tuple(e[j] for j in indices)
            coeff = sy.Rational(int(c.numerator),int(c.denominator))
            coeff *= prod(value**e[j] for j,value in coeff_vars.items() if e[j])
            terms[exponent] = terms.get(exponent,0)+coeff
        return sy.Poly.from_dict(terms,coordinates,domain=domain).as_expr()

    return [specialize(h) for h in rows],coordinates,specialize(numerator)/L


def cubic_pencil(t,lam,a_jets,domain):
    rows,coordinates,T = cubic_equations(t,lam,a_jets,domain)
    return multiplication_matrices(rows,coordinates,(T,coordinates[0]),domain)


def selected_b(t,lam,a_jets,domain):
    """Use the selected eigenvalue early. The quotient must be one point."""
    if len(a_jets)!=11:
        raise ValueError("Expected a0,...,a10")
    rows,coordinates,T = cubic_equations(t,lam,a_jets[:-1],domain)
    basis,variables = localized_basis(rows,coordinates,domain,(T-a_jets[-1],))
    answer = basis.reduce(coordinates[0])[1]
    if any(answer.has(v) for v in variables):
        raise ValueError("The selected fibre did not give a scalar normal form")
    return sy.cancel(answer/t**2)


if __name__=='__main__':
    x,z,t,Z = sy.symbols('x z t Z')
    # Two simple solutions x=+/-t and a doubled extraneous point x=2t.
    T,X = multiplication_matrices([(x*x-t*t)*(x-2*t)**2,z-x*x],
                                  (x,z),(x+t,x**3+z),sy.QQ.frac_field(t))
    n,d = norm_pair(T,X,Z)
    assert T.rows==2 and sy.simplify(d.subs(Z,2*t)-2*t)==0
    assert sy.cancel((n/d).subs(Z,2*t))==t**3+t*t
    ideal,_ = localized_basis([(x*x-t*t)*(x-2*t)**2,z-x*x],(x,z),
                              sy.QQ.frac_field(t),(x+t-2*t,))
    assert sy.cancel(ideal.reduce(x**3+z)[1])==t**3+t*t
    # A collision in the observed value really makes this denominator vanish.
    _,collision = norm_pair(T*0,X,Z)
    assert collision.subs(Z,0)==0
    print("localized width",T.rows,"selected denominator",d.subs(Z,2*t))
