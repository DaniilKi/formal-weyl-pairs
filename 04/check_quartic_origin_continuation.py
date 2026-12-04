"""Exact specialization test for the prescribed regular (16,12) seed continuation."""
from functools import cache
from math import comb
import sympy as sp
from check_quartic_seed_family import (K, P, Q, DomainMatrix, basis, bracket, falling,
                                       layers, regular_word, test, variables)

PRIME = 599
ROOT = 60


@cache
def reduce_scalar(a):
    value = 0
    for c in a.to_list():
        value = (value * ROOT + int(c.numerator) * pow(int(c.denominator), -1, PRIME)) % PRIME
    return value


@cache
def seed_equations():
    ideal = test(16, 15, return_basis=True)
    return [[(powers, reduce_scalar(value)) for powers, value in g.rep.to_dict().items()]
                 for g in ideal.polys]

@cache
def seed_point(q_value=177, s_value=168, base=(0,0,0)):
    equations=seed_equations()
    coords=dict(zip((variables[i] for i in (14,16,17)),base))
    coords.update({variables[13]: q_value, variables[15]: s_value})

    def evaluate(poly, point):
        result = 0
        for powers, value in poly:
            for symbol, degree in zip(variables, powers):
                if degree:
                    value = value * pow(point[symbol], degree, PRIME) % PRIME
            result += value
        return result % PRIME

    # Solve the two linear localized equations, then the individual linear leaders.
    for index, row in [(11,18), (10,13), (12,19)] + [(i,i) for i in reversed(range(10))]:
        symbol = variables[index]
        b, b_plus_a = [evaluate(equations[row], dict(coords) | {symbol: x}) for x in (0,1)]
        if not (b_plus_a-b) % PRIME and all(isinstance(x,int) for x in (q_value,s_value,*base)):
            # The projected chart can still have a unique lift where this minor vanishes.
            fixed=dict(zip(variables[-5:],(q_value,base[0],s_value,*base[1:])))
            equations_fixed=[sum(c*sp.prod(fixed.get(x,x)**i for x,i in zip(variables,m) if i)
                                 for m,c in poly) for poly in equations]
            basis=sp.groebner(equations_fixed,*variables[:-5],modulus=PRIME)
            assert len(basis.polys)==len(variables)-5
            for x,g in zip(variables[:-5],basis.polys):
                val=x-g.as_expr()
                assert val.is_Integer
                coords[x]=int(val)%PRIME
            break
        coords[symbol] = -b * pow(b_plus_a-b, -1, PRIME) % PRIME
    assert all(not evaluate(poly, coords) for poly in equations)
    return lambda poly: evaluate([(m, reduce_scalar(c)) for m,c in poly.items()], coords)


@cache
def product_factor(i,j,h,k,l):
    return (-1)**l * (comb(j,l)*falling(h,l)-comb(k,l)*falling(i,l))


@cache
def correction_matrix(d, scalar=reduce_scalar):
    q_keys = [k for k in basis(3-d,12) if k != (0,0)]
    p_keys = [(i,j) for i,j in basis(4-d,16) if d>=17 and j and i+2*j<16
              and j+max(0,(i+2*j+3)//4)<=16]
    cols = [bracket(P,{key:K.one},1) for key in q_keys]
    cols += [bracket({key:K.one},Q,1) for key in p_keys]
    rows = sorted(basis(-d,27))
    matrix = DomainMatrix([[c.get(key,K.zero) for c in cols] for key in rows],
                          (len(rows),len(cols)),K)
    pivots = matrix.rref()[1]
    selected = matrix.transpose().rref()[1]
    minor = matrix.extract(selected,pivots)
    assert scalar(minor.det()) != 0
    inverse = [[scalar(c) for c in row] for row in minor.inv().to_list()]
    cols = [{key:scalar(c) for key,c in col.items()} for col in cols]
    return q_keys,p_keys,rows,cols,pivots,selected,inverse


def first_error(limit=160, free_values=None, residuals=None, q_value=177, s_value=168):
    assert ROOT**2 % PRIME == 6 and sp.isprime(PRIME)
    return continue_seed(limit,free_values,seed_point(q_value,s_value),reduce_scalar,lambda v:v%PRIME,residuals)


def continue_seed(limit, free_values, ev, scalar, normalize, residuals=None, integer=int, terminal_pair=None):
    ps = {a:{key: ev(c) for key,c in layer.items()} for a,layer in layers(15).items()}
    qs = {0:{key:scalar(c) for key,c in Q.items()}}
    tails = {}

    full_partner={} if terminal_pair is not None else None

    def propagate(layer, d):
        for key,value in layer.items():
            for term,c in regular_word(*key).items():
                if full_partner is not None:
                    full_partner[term]=normalize(full_partner.get(term,0)+value*scalar(c))
                target = 3-4*term[0]-3*term[1]
                if d < target <= limit:
                    tail = tails.setdefault(target,{})
                    tail[term] = normalize(tail.get(term,0)+value*scalar(c))

    propagate(qs[0],0)
    for d in range(1, limit+1):
        rhs = {}
        for a, p_layer in ps.items():
            for b in range((d-a)%7, d-a+1, 7):
                l = 1+(d-a-b)//7
                for (i,j),c in p_layer.items():
                    if not c:
                        continue
                    for (h,k),e in qs.get(b,{}).items():
                        key = (i+h-l,j+k-l)
                        f = product_factor(i,j,h,k,l)
                        if f:
                            rhs[key] = normalize(rhs.get(key,0)+integer(f)*c*e)
        q_keys,p_keys,rows,cols,pivots,selected,inverse = correction_matrix(d,scalar)
        assert all(key in rows for key,c in rhs.items() if c)
        values = [0]*len(cols)
        adjusted = dict(rhs)
        for idx,v in (free_values or {}).get(d,{}).items():
            assert idx not in pivots
            values[idx] = v
            for key,c in cols[idx].items():
                adjusted[key] = normalize(adjusted.get(key,0)+c*v)
        for idx,row in zip(pivots,inverse):
            values[idx] = normalize(-sum(c*adjusted.get(rows[t],0)
                               for t,c in zip(selected,row)))
        for key in rows:
            residual = normalize(rhs.get(key,0)+sum(v*col[key] for v,col in
                                          zip(values,cols) if key in col))
            if residual:
                if residuals is None:
                    return d,key,residual
                residuals[d,key] = residual
        for key,v in zip(p_keys,values[len(q_keys):]):
            if not v:
                continue
            for (i,j),c in regular_word(*key).items():
                if j:
                    layer = ps.setdefault(4-4*i-3*j,{})
                    layer[i,j] = normalize(layer.get((i,j),0)+v*scalar(c))
        qs[d] = {key:v for key,v in zip(q_keys,values) if v}
        inherited = tails.pop(d,{})
        layer = {}
        for key in set(qs[d]) | set(inherited):
            v = normalize(qs[d].get(key,0)-inherited.get(key,0))
            if v:
                i,j = key
                assert i+2*j<12 and j+max(0,(i+2*j+3)//4)<=12, (d,key,v)
                layer[key] = v
        propagate(layer,d)
    if terminal_pair is not None:
        terminal_pair.extend(({k:v for layer in ps.values() for k,v in layer.items() if v},
                              {k:v for k,v in full_partner.items() if v}))
    return None


def late_ranks(limit,start,choices):
    """Test the affine residual equations for all corrections at and above start."""
    assert 2*start > limit
    baseline = {}
    first_error(limit,choices,residuals=baseline)
    columns = []
    for d in range(start,limit+1):
        _,_,_,cols,pivots,_,_ = correction_matrix(d)
        for j in sorted(set(range(len(cols)))-set(pivots)):
            response = {}
            trial = dict(choices)
            trial[d] = dict(choices.get(d,{}))
            trial[d][j] = (trial[d].get(j,0)+1)%PRIME
            first_error(limit,trial,response)
            columns.append({k:(response.get(k,0)-baseline.get(k,0))%PRIME
                            for k in response.keys() | baseline.keys()})
    rows = sorted(baseline.keys() | set().union(*(c.keys() for c in columns)))
    field = sp.GF(PRIME)
    def rank(cols):
        entries = [[field(c.get(k,0)) for c in cols] for k in rows]
        return DomainMatrix(entries,(len(rows),len(cols)),field).rank()
    return len(columns),len(rows),rank(columns),rank(columns+[baseline])


def check_late_rank():
    """All freedoms introduced at deficits 64--126 enter these rows affinely."""
    result = late_ranks(126,64,{})
    assert result == (62,14,6,7), result
    print("Modular late system: 62 unknowns, 14 rows, rank 6, augmented rank 7.")


def check_early_branches():
    """Two solutions of the projected quadratic with the deficit-58 input fixed at zero."""
    for x,late,expected in [(44,(331,577,249,325,496,46,510),20),
                            (321,(498,236,472,165,182,55,592),275)]:
        choices = {63:{7:x}}
        choices.update({d:{7:value} for d,value in zip(range(71,96,4),late)})
        assert first_error(130,choices) == (130,(-52,26),expected)
    print("Both modular branches pass through 129 and fail at 130 with these corrections.")


if __name__ == "__main__":
    choices = {}
    for d, residual, coefficient in [(105,362,205),(109,152,203),(113,358,339)]:
        key = ((-d-75)//4,25)
        assert first_error(d, choices) == (d,key,residual)
        choices[d-34] = {7:coefficient}
        assert first_error(d, choices) is None
        print("repaired modular residual", d, residual, "using deficit", d-34, coefficient)
    assert first_error(116,choices) is None
    print("All modular commutator and regularity checks pass through deficit 116.")
