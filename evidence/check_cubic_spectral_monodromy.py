"""Test every possible logarithmic resonance, with an indeterminate eigenvalue."""

import sympy as sp

from cubic_ranks import seeds


energy = sp.Symbol('energy')
for shape, seed in seeds():
    for label, offset, signature in [('p', 4, (4, 2)), ('q', 6, (6, 3))]:
        roots = []
        for factor, multiplicity in seed[label+'0'].factor()[1]:
            assert multiplicity == 1 and factor.degree() == 1
            roots.append(-sp.Rational(str(factor[0])) / sp.Rational(str(factor[1])))
        assert (sum(r.q == 1 for r in roots), sum(r.q == 2 for r in roots)) == signature
        for root in roots:
            coeff = [sp.Integer(1)]
            gaps = [int(other-root) for other in roots if (other-root).is_Integer and other > root]
            for n in range(1, max(gaps, default=0)+1):
                rhs = energy * coeff[n-offset] if n >= offset else sp.Integer(0)
                for shift in range(5, n+1, 5):
                    row = seed[label+str(shift)]
                    x = root+n-shift
                    rhs -= sum(sp.Rational(str(v))*x**j for j, v in enumerate(row.coeffs())) * coeff[n-shift]
                leading = seed[label+'0']
                pivot = sum(sp.Rational(str(v))*(root+n)**j for j, v in enumerate(leading.coeffs()))
                if pivot == 0:
                    assert sp.expand(rhs) == 0, (shape, label, root, n, rhs)
                    coeff.append(sp.Integer(0))
                else:
                    coeff.append(sp.expand(rhs/pivot))
        print(shape, label, 'exponents', sorted(roots), 'resonances compatible at every energy')
