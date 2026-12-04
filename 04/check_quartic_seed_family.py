"""Exact terminal-layer compatibility for simultaneous regular-word corrections."""
from math import comb
import sympy as sp
from check_quartic_partner import seed, regular_word
from check_quartic_quantum import K, P, Q, basis, bracket, falling, DomainMatrix

variables = sp.symbols("x y z a b c h i j m n o p q r s t w")
ring = K.poly_ring(*variables)


def layers(last_deficit):
    words = {(1, 0): ring.one}
    words.update({(-a, j): ring.convert(c, K) for (a, j), c in seed().items()})
    corrections = [(-1, 1), (-4, 5), (-7, 9)]
    if last_deficit >= 7:
        corrections += [(-3, 3), (-6, 7), (-9, 11)]
    if last_deficit >= 10:
        corrections += [(-3, 2), (-6, 6), (-9, 10)]
    if last_deficit >= 12:
        corrections += [(-5, 4), (-8, 8), (-11, 12)]
    if last_deficit >= 14:
        corrections += [(-4, 2), (-7, 6), (-10, 10)]
    if last_deficit >= 15:
        corrections += [(-5, 3), (-8, 7), (-11, 11)]
    for x, key in zip(ring.gens, corrections):
        for term, c in regular_word(*key).items():
            if term[1]:
                words[term] = words.get(term, ring.zero) + x * c
    out = {}
    for (i, j), c in words.items():
        out.setdefault(4-4*i-3*j, {})[i, j] = c
    return out


def partner_word_tails(tails, layer, deficit, limit):
    for (i,j), value in layer.items():
        for (h,k), coeff in regular_word(i,j).items():
            target = 3-4*h-3*k
            if deficit < target <= limit:
                row = tails.setdefault(target,{})
                row[h,k] = row.get((h,k),ring.zero) + value*coeff


def partner_regularity(tails, layer, deficit, limit):
    inherited = tails.get(deficit,{})
    errors, corrections = [], {}
    for key in layer.keys() | inherited.keys():
        i,j = key
        value = layer.get(key,ring.zero) - inherited.get(key,ring.zero)
        if i+2*j >= 12 or j+max(0,(i+2*j+3)//4) > 12:
            errors.append(value)
        elif value:
            corrections[key] = value
    partner_word_tails(tails, corrections, deficit, limit)
    return [error for error in errors if error]


def test(limit, last_deficit=5, isolate_twelve=False, axis=None, repair_seventeen=False, require_regular=False,
         return_basis=False):
    ps = layers(last_deficit)
    qs = {0: {key: ring.convert(c, K) for key, c in Q.items()}}
    tails = {}
    if require_regular:
        partner_word_tails(tails, qs[0], 0, limit)
    equations = []
    for d in range(1, limit+1):
        if axis is not None:
            assert axis in (5,7) and limit < 35
            if d % axis:
                continue
        rhs = {}
        for a, p in ps.items():
            for b, q in qs.items():
                gap = d-a-b
                if gap < 0 or gap % 7:
                    continue
                l = 1+gap//7
                for (i,j), c in p.items():
                    for (h,k), e in q.items():
                        f = (-1)**l * (comb(j,l)*falling(h,l)-comb(k,l)*falling(i,l))
                        if f:
                            key = (i+h-l,j+k-l)
                            rhs[key] = rhs.get(key,ring.zero) + c*e*f

        keys = [key for key in basis(3-d,12) if key != (0,0)]
        cols = [bracket(P,{key:K.one},1) for key in keys]
        rows = sorted(set(rhs).union(*cols))
        matrix = DomainMatrix([[c.get(key,K.zero) for c in cols] for key in rows],
                              (len(rows),len(cols)),K)
        selected = matrix.transpose().rref()[1]
        assert len(selected) == len(cols)
        inverse = matrix.extract(selected,range(len(cols))).inv().to_list()
        values = [-sum((rhs.get(rows[s],ring.zero)*c for s,c in zip(selected,row)),ring.zero)
                  for row in inverse]
        errors = [rhs.get(row,ring.zero) + sum((v*col.get(row,K.zero) for v,col in zip(values,cols)),ring.zero)
                  for row in rows]
        if repair_seventeen and d >= 17:
            assert last_deficit == 15
            p_keys = [(i,j) for i,j in basis(4-d,16) if j and i+2*j < 16
                      and j+max(0,(i+2*j+3)//4) <= 16]
            repair_cols = cols + [bracket({key:K.one},Q,1) for key in p_keys]
            low = basis(-d,24)
            residual_rows = sorted(set(low) | {key for key,value in rhs.items() if value})
            matrix = DomainMatrix([[col.get(key,K.zero) for col in repair_cols]
                                   for key in residual_rows],
                                  (len(residual_rows),len(repair_cols)),K)
            # Set nonpivot directions to zero and keep the induced word tails.
            pivots = matrix.rref()[1]
            independent = matrix.transpose().rref()[1]
            inverse = matrix.extract(independent,pivots).inv().to_list()
            repair = [ring.zero]*len(repair_cols)
            for index,row in zip(pivots,inverse):
                repair[index] = -sum((rhs.get(residual_rows[t],ring.zero)*c
                                      for t,c in zip(independent,row)),ring.zero)
            errors = [rhs.get(key,ring.zero)+sum((v*col.get(key,K.zero)
                      for v,col in zip(repair,repair_cols)),ring.zero) for key in residual_rows]
            values = repair[:len(keys)]
            for key,coef in zip(p_keys,repair[len(keys):]):
                for (i,j),c in regular_word(*key).items():
                    if j and coef:
                        layer = ps.setdefault(4-4*i-3*j,{})
                        layer[i,j] = layer.get((i,j),ring.zero)+coef*c
            print("joint repair",d,"rank",len(pivots),"residuals",sum(bool(e) for e in errors),flush=True)
        if require_regular:
            extra = partner_regularity(tails, dict(zip(keys,values)), d, limit)
            if extra:
                terminal = sp.groebner(equations+[ring.to_sympy(e) for e in errors if e],
                                       *variables,domain=K)
                assert all(terminal.reduce(ring.to_sympy(e))[1] == 0 for e in extra)
        if isolate_twelve and d == 10:
            continue  # This layer cannot enter the deficit-twelve equations.
        if isolate_twelve and d == 12:
            previous = sp.groebner(equations, *variables, domain=K)
            z, c = variables[2], variables[5]
            residuals = [previous.reduce(ring.to_sympy(e))[1] for e in errors if e]
            polys = [sp.Poly(e, c, z, domain=K) for e in residuals if e]
            powers = [(1,1), (1,0), (0,1), (0,0)]
            assert len(polys) == 3 and all(set(p.monoms()) <= set(powers) for p in polys)
            rows = [[p.rep.to_dict().get(power,K.zero) for power in powers] for p in polys]
            reduced, pivots = DomainMatrix(rows,(3,4),K).rref()
            assert pivots == (0,1,2)
            cz_value, c_value, z_value = [-row[-1] for row in reduced.to_list()]
            assert cz_value != c_value*z_value
            assert all(K.to_sympy(v).is_positive for v in [cz_value,-c_value,z_value])
        if axis == 7 and d == 14 and last_deficit < 14:
            previous = sp.groebner(equations, *variables, domain=K)
            residuals = [previous.reduce(ring.to_sympy(e))[1] for e in errors if e]
            polys = [sp.Poly(e, variables[5], domain=K) for e in residuals if e]
            assert len(polys) == 3 and all(p.degree() <= 2 for p in polys)
            rows = [[p.rep.to_dict().get((j,), K.zero) for j in (2,1,0)] for p in polys]
            assert DomainMatrix(rows,(3,3),K).det()
        if any(errors):
            ideal = sp.groebner(equations+[ring.to_sympy(e) for e in errors if e],
                                *variables,domain=K)
            if list(ideal) != equations:
                print("deficit", d, "basis size", len(ideal.polys), "unit ideal", list(ideal) == [1], flush=True)
            equations = list(ideal)
            if equations == [1]:
                return d
        qs[d] = {k:v for k,v in zip(keys,values) if v}
    if return_basis:
        return sp.groebner(equations, *variables, domain=K)
    return None


def check_seed_projection():
    """Certify the finite projection on the three coordinates r,t,w at deficit 16."""
    ideal = test(16, 15, return_basis=True)
    by_leader = {f.LM().as_expr(): f.as_expr() for f in ideal.polys}
    n, o, p, q, r, s, t, w = variables[10:]
    assert set(by_leader) == set(variables[:10]) | {
        n**2, n*o, n*q, n*r, n*s, n*t, o**2, o*s, o*t, p, q**2, s**3}
    quadratic, cubic = by_leader[q**2], by_leader[s**3]
    assert quadratic.free_symbols == {q,r} and cubic.free_symbols == {s,t,w}
    for polynomial, var in [(quadratic,q),(cubic,s)]:
        at_origin = sp.Poly(polynomial.subs({r:0,t:0,w:0}), var, domain=K)
        assert at_origin.is_irreducible and at_origin.degree() in (2,3)
    for key, var in [(n*r,n),(o*t,o)]:
        divisor = by_leader[key].coeff(var)
        assert sp.degree(by_leader[key],var) == 1
        assert divisor.free_symbols <= {r,t,w} and divisor.subs({r:0,t:0,w:0}) != 0
    print("Finite projection to r,t,w; the origin fibre is a degree-six field.")


def check_repair_rank(d):
    p_keys = [(i,j) for i,j in basis(4-d,16) if j and i+2*j < 16
              and j+max(0,(i+2*j+3)//4) <= 16]
    q_keys = basis(3-d,12)
    cols = [bracket({key:K.one},Q,1) for key in p_keys]
    cols += [bracket(P,{key:K.one},1) for key in q_keys]
    rows = basis(-d,24)
    kernel = sum(j != 1 and any(n == j+11 for _,n in p_keys)
                 for _,j in basis(7-d,4))
    matrix = DomainMatrix([[col.get(key,K.zero) for col in cols] for key in rows],
                          (len(rows),len(cols)),K)
    assert matrix.rank() == len(cols)-kernel


if __name__ == "__main__":
    for deficit in range(8, 105):
        check_repair_rank(deficit)
    assert test(7) == 7
    assert test(10, 7) == 10
    assert test(12, 10) == 12
    assert test(12, 10, isolate_twelve=True) == 12
    assert test(14, 12) == 14
    assert test(14, 12, axis=7) == 14
    assert test(15, 14, axis=5) == 15
    assert test(15, 14) == 15
    assert test(17, 15) == 17
    assert test(17, 15, repair_seventeen=True) is None
    assert test(40, 15, repair_seventeen=True, require_regular=True) is None
