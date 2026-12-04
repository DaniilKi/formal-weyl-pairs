"""Test the first compatibility equations after opening coefficients 57 and 61."""
from check_quartic_183_intersection import quartic_baseline
from check_quartic_prefix import response, substitute


def run():
    field, scalar, evaluate, base, _, _ = quartic_baseline()
    early = {(d,6) for d in (54,57,58,61,62)} | {(63,7),(67,7)}
    late = {(d,7) for d in range(71,96,4)}
    keys, rows = response(field, scalar, evaluate, base, 54, 130, early | late)
    free = [keys.index((d,6)) for d in (57,61)]
    pivots = []
    for target, polynomial in sorted(rows.items()):
        for idx, value in pivots:
            polynomial = substitute(polynomial,idx,value)
        if not polynomial:
            continue
        deficit = target[0]
        if deficit == 126:
            print('126 support', [tuple(keys[i] for i in m) for m in polynomial])
            assert {keys[i] for m in polynomial for i in m} == {(58,6),(63,7)}
            assert max(map(len,polynomial)) == 2
            continue
        if deficit == 130:
            idx = keys.index((54,6))
            assert [m for m in polynomial if idx in m] == [(idx,)]
            assert polynomial[idx,] and all(free[1] not in m for m in polynomial)
            print("130 solves coefficient 54 with constant nonzero slope")
            break
        idx = keys.index((deficit-34,7))
        assert [m for m in polynomial if idx in m] == [(idx,)]
        slope = polynomial.pop((idx,))
        repair = {m:-c/slope for m,c in polynomial.items()}
        pivots.append((idx,repair))
        if deficit == 105:
            i = free[1]
            assert [m for m in repair if i in m] == [(i,)]
            assert repair[i,] == field(-1)
            assert all(free[0] not in m for m in repair)
            print("effective 191 slope relative to 71",repr(repair[i,]+field("704/615")))
        print('row', deficit, 'pivot', keys[idx], 'new inputs',
              [keys[i] for i in free if any(i in m for m in repair)])
    from check_quartic_171_trace import projection
    from flint import fmpq_poly
    from flint.types._gr import gr_nf_ctx
    import re
    small = gr_nf_ctx.new(fmpq_poly([-6,0,1]))
    for power, bound, ratio in [(10,67,'440/399'),(11,71,'704/615')]:
        trace = repr(projection(power,symbolic_only=True))
        assert max(map(int,re.findall(r'C(\d+)x',trace))) <= bound
        early_name, late_name = ('C57x6','C67x7') if power==10 else ('C61x6','C71x7')
        assert ('C61x6' if power==10 else 'C57x6') not in trace
        if power == 10:
            assert 'C54x6' not in trace
        def slope(name):
            terms=[t for t in re.split(r' (?=[+-] )',trace) if name in t]
            assert len(terms)==1 and terms[0].endswith('*'+name)
            return small(terms[0].removesuffix('*'+name).replace(' ','').lstrip('+'))
        assert slope(late_name) and slope(early_name)==small(ratio)*slope(late_name)
    assert [keys[i] for i,_ in pivots] == sorted(late)


if __name__ == '__main__':
    run()
