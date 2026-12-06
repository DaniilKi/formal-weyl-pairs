"""Physical variational rank bounds at the two fivefold Taylor germs, over Q."""
from collections import Counter

from flint import fmpq, fmpq_mat, fmpq_poly

from cubic_ranks import T, seeds
from check_cubic_convergence import DATA, ROWS, SLOTS, ZERO, conv, interpolate, linear_matrix
from check_cubic_prime_prefix import repair

SQUARE_DEGREES = (16, 14, 12, 10, 8, 6, 4, 2, 0)
LIMIT = 25


def backgrounds(seed, limit, scalar):
    for grade in range(15, limit+11, 5):
        seed = repair(seed, grade)
    p = {i: seed[f"p{i}"] for i in range(0, limit+11, 5)}
    q = {i: seed[f"q{i}"] for i in p}
    pp = {i: conv((p,-4), (p,-4), i) for i in p}
    v = {i: (conv((q,-6), (q,-6), i+10)-conv((pp,-8), (p,-4), i+10))/scalar
         for i in range(0, limit+1, 5)}
    return {"p": p, "q": q, "v": v}


def shift_product(factors):
    result, shift = fmpq_poly([1]), 0
    for poly, grade in reversed(factors):
        result = poly(T+shift)*result
        shift += grade
    return result


def varied_word(ops, slot, varied, backgrounds, grade):
    """One varied insertion, with all ordered background grades summing to grade."""
    def term(pos, remaining, factors, insertion):
        if pos == len(ops):
            return shift_product(factors) if remaining == 0 else ZERO
        if pos == insertion:
            return term(pos+1, remaining, factors+[varied], insertion)
        op = ops[pos]
        return sum((term(pos+1, remaining-k,
                         factors+[(backgrounds[op][k], DATA[op][1]+k)], insertion)
                    for k in range(0, remaining+1, 5)), ZERO)
    return sum((term(0, grade, [], i) for i, op in enumerate(ops) if op == slot), ZERO)


def band(background, r, k, scalar):
    """Indicial matrix from input frequency r to output r+k."""
    columns = []
    for op,j in SLOTS:
        shift = DATA[op][1]+r
        f = (2*T+1+shift)**j
        def variation(word):
            return varied_word(word, op, (f,shift), background, k)
        output = {}
        for row, poly, base_shift in (
            ("square", variation("qq")-variation("ppp")-(scalar*f if op=="v" and k==10 else ZERO), -12),
            ("pq", variation("pq")-variation("qp"), -10),
            ("pv", variation("pv")-variation("vp")-(2*f if op=="q" and k==0 else ZERO), -6),
            ("qv", variation("qv")-variation("vq")-3*variation("pp"), -8),
        ):
            output[row] = poly((T-1-base_shift-r-k)/2)
        columns.append([output["square"][h] for h in SQUARE_DEGREES] +
                       [output[a+b][h] for a,b,h in ROWS])
    return list(map(list,zip(*columns)))


def selected(rows):
    return fmpq_mat(rows[:5] + [rows[9+ROWS.index(("p","v",h))] for h in (7,5,3,1)])


def local_length(factor_power, matrix):
    """Dimension of the column kernel modulo a primary factor power."""
    d = factor_power.degree()
    columns = []
    for j in range(9):
        for b in range(d):
            values = []
            for row in matrix:
                q = (row[j]*T**b) % factor_power
                values.extend(q[i] for i in range(d))
            columns.append(values)
    return 9*d-fmpq_mat(columns).rank()


def log_jet_nullity(bands, start, length, steps):
    # Divided powers of log(t). A coefficient at input t^r is evaluated at r+d/dlog(t).
    num_rows = len(bands[0])
    matrix = fmpq_mat(num_rows*length*(steps+1), 9*length*(steps+1))
    for j in range(steps+1):
        r = start+5*j
        for b in range(j,steps+1):
            for i,row in enumerate(bands[5*(b-j)]):
                for col,poly in enumerate(row):
                    translated = poly(T+r)
                    for hi in range(length):
                        for lo in range(hi+1):
                            matrix[(num_rows*b+i)*length+lo,(9*j+col)*length+hi] = translated[hi-lo]
    return matrix.ncols()-matrix.rank()


def run(name, seed):
    scalar = fmpq(-351 if name=="Consecutive" else -6831,56)
    background = backgrounds(seed, LIMIT, scalar)
    bands = {}
    for k in range(0,LIMIT+1,5):
        # The unexpanded word has total order at most 18. Independent readback at r=19.
        values = [band(background, r, k, scalar) for r in range(20)]
        if k == 0:
            assert values[3][9:] == linear_matrix(background, 3)
            det = interpolate([selected(rows).det() for rows in values[:19]])
            assert det.degree()==16 and det[16]==fmpq(1,2**54) and det(19)==selected(values[19]).det()
        bands[k] = [[interpolate([rows[i][j] for rows in values[:19]]) for j in range(9)]
                    for i in range(len(values[0]))]
        assert all(poly(19)==values[19][i][j] for i,row in enumerate(bands[k])
                   for j,poly in enumerate(row))

    roots = []
    for factor,e in det.factor()[1]:
        dim = local_length(factor**e,bands[0])
        if factor.degree()>1:
            assert name=="Gapped" and factor==4*T**3-96*T**2+751*T-1908 and dim==0
        else:
            assert dim==e
            roots.extend([-factor[0]/factor[1]]*e)
    print(name,"selected determinant",det.factor(),"full frozen length",len(roots))
    classes = {}
    for r in roots:
        classes.setdefault(r-5*(r/5).floor(),[]).append(r)
    bounds = {}
    for cls,rs in sorted(classes.items()):
        start, length = min(rs), len(rs)
        assert max(rs)<=start+5
        ranks = [log_jet_nullity(bands,start,length,i) for i in range(1,6)]
        jordan = [log_jet_nullity(bands,start,l,2) for l in range(1,length+1)]
        assert ranks[1:] == [jordan[-1]]*4
        bounds[cls] = jordan[-1]
        print("  class",cls,"start",start,"steps 1..5",ranks,"log lengths at step 2",jordan)
    return Counter(bounds)


if __name__ == "__main__":
    c,g = [run(name,seed) for name,seed in seeds()]
    common = c & g
    assert sum(c.values()) == sum(g.values()) == 10
    assert dict(common) == {fmpq(0):2,fmpq(1):1,fmpq(2):1,fmpq(3):1,fmpq(4):1}
    print("common class capacities", dict(common), "total", sum(common.values()))
