"""Even Moyal corrections for the localized (a,b)=(4,3) terminal model."""
from math import comb, factorial, prod

import sympy as sp
from sympy.polys.matrices import DomainMatrix

K = sp.QQ.algebraic_field(sp.sqrt(6))
k = K.from_sympy((32 + 2*sp.sqrt(6))/125)
P = {(1, 0): K.one, (-2, 4): K.one, (-5, 8): k, (-8, 12): (11*k-2)/30}
Q = {(0, 1): K.one, (-3, 5): K(2)/5, (-6, 9): (25*k-4)/45}


def falling(n, r):
    return prod(n-i for i in range(r))


def bracket(left, right, r):
    out = {}
    for (u, v), c in left.items():
        for (x, y), d in right.items():
            if v+y < r:
                continue
            factor = sum((-1)**i * comb(r, i) * falling(u, r-i) * falling(v, i)
                         * falling(x, i) * falling(y, r-i) for i in range(r+1))
            key = (u+x-r, v+y-r)
            out[key] = out.get(key, K.zero) + c*d*factor/(2**(r-1)*factorial(r))
    return {key: val for key, val in out.items() if val}


def basis(weight, bound):
    return [((weight-3*j)//4, j) for j in range(bound+1) if (weight-3*j)%4 == 0]


def check_all_orders():
    # The momentum exponents are fixed on each parity class. Every matrix
    # entry is affine in n, since a Poisson bracket differentiates once.
    for parity, roots in [(1, (1, 3, 5, 7, 9)), (0, (0, 2, 4, 6, 8, 10))]:
        size = len(roots)
        scale = None
        for n in range(2+parity, 2+parity+2*(size+1), 2):
            pkeys, qkeys = basis(4-14*n, 12), basis(3-14*n, 9)
            cols = [bracket({key: K.one}, Q, 1) for key in pkeys]
            cols += [bracket(P, {key: K.one}, 1) for key in qkeys]
            keys = basis(-14*n, 20)
            assert len(keys) == size
            rows = [[col.get(key, K.zero) for col in cols[:size]] for key in keys]
            det = DomainMatrix(rows, (size, size), K).det()
            product = prod(21*n-root for root in roots)
            if scale is None:
                scale = det/product
                assert scale
            assert det == scale*product


def run(p_bound, q_bound):
    ps, qs = [P], [Q]
    for n in range(1, 20):
        residual = {}
        for i, left in enumerate(ps):
            for j, right in enumerate(qs):
                r = 2*(n-i-j)+1
                if r < 1 or r > p_bound+q_bound:
                    continue
                for key, c in bracket(left, right, r).items():
                    residual[key] = residual.get(key, K.zero)+c
        pkeys, qkeys = basis(4-14*n, p_bound), basis(3-14*n, q_bound)
        cols = [bracket({key: K.one}, Q, 1) for key in pkeys]
        cols += [bracket(P, {key: K.one}, 1) for key in qkeys]
        cols.append(residual)
        keys = sorted(set().union(*cols))
        rows = [[col.get(key, K.zero) for col in cols] for key in keys]
        matrix = DomainMatrix(rows, (len(keys),len(cols)), K)
        reduced, pivots = matrix.rref()
        print((p_bound,q_bound), 'h power', 2*n+1, 'unknowns', len(cols)-1,
              'pivots', pivots, flush=True)
        assert len(cols)-1 not in pivots, (n, "inconsistent coefficient equations")
        # Select zero for each free coefficient in this particular continuation.
        coeff = [-reduced.to_list()[pivots.index(j)][-1] if j in pivots else K.zero
                 for j in range(len(cols)-1)]
        assert all(sum((a*c for a,c in zip(row,coeff)), row[-1]) == K.zero
                   for row in rows)
        ps.append(dict(zip(pkeys, coeff)))
        qs.append(dict(zip(qkeys, coeff[len(pkeys):])))


if __name__ == "__main__":
    assert bracket(P, Q, 1) == {(0, 0): K.one}
    check_all_orders()
    for bounds in [(12, 9), (16, 12), (24, 21)]:
        run(*bounds)
