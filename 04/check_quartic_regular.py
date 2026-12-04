"""Restore terminal monomials using differential operators regular before translation."""
from functools import cache
from math import comb
from sympy import sqrt
from check_quartic_quantum import K, P, Q, basis, bracket, falling, DomainMatrix


def accumulate(out, key, value):
    out[key] = out.get(key, K.zero)+value


def product(a, b):
    out = {}
    for (i,j),c in a.items():
        for (x,y),d in b.items():
            for l in range(j+1):
                accumulate(out,(i+x-l,j+y-l),c*d*(-1)**l*comb(j,l)*falling(x,l))
    return {key:c for key,c in out.items() if c}


@cache
def regular_word(i,j):
    r = max(0,(i+2*j+3)//4)
    word = {(i-4*r,j): K.one}
    for _ in range(r):
        word = product(word,{(2,1): K.one,(4,0): K.one})
    assert word[i,j] == K.one
    assert all(4*x+3*y < 4*i+3*j for x,y in word if (x,y)!=(i,j))
    return word


def add_word(layers, weight, key, coeff):
    if coeff:
        for (x,y),c in regular_word(*key).items():
            accumulate(layers.setdefault(weight-4*x-3*y,{}),(x,y),c*coeff)


def run(limit, choices=None, diagnostic=False, return_words=False):
    ps,qs = {},{}
    selected = {4: dict(P), 3: dict(Q)}
    for weight,layers,initial in [(4,ps,P),(3,qs,Q)]:
        for key,c in initial.items():
            add_word(layers,weight,key,c)
    for d in range(limit+1):
        residual = {}
        for h,a in ps.items():
            for g,b in qs.items():
                gap = d-h-g
                if gap<0 or gap%7:
                    continue
                l = 1+gap//7
                for (i,j),c in a.items():
                    for (x,y),e in b.items():
                        coeff = comb(j,l)*falling(x,l)-comb(y,l)*falling(i,l)
                        if coeff:
                            accumulate(residual,(i+x-l,j+y-l),(-1)**l*c*e*coeff)
        if d == 0:
            assert {key:c for key,c in residual.items() if c} == {(0,0):K.one}
            continue
        columns,unknowns = [],[]
        for weight,order,layers in [(4,16,ps),(3,12,qs)]:
            for i,j in basis(weight-d,order):
                level = i+2*j
                r = max(0,(level+3)//4)
                if level>=order or j+r>order:
                    continue
                monomial = {(i,j): K.one}
                columns.append(bracket(monomial,Q,1) if weight==4 else bracket(P,monomial,1))
                unknowns.append((layers,weight,(i,j)))
        columns.append(residual)
        keys = sorted(set().union(*columns))
        rows = [[col.get(key,K.zero) for col in columns] for key in keys]
        system = DomainMatrix(rows,(len(keys),len(columns)),K)
        if diagnostic and d == limit:
            matrix = system.extract(range(len(keys)),range(len(unknowns)))
            target = system.extract(range(len(keys)),[len(unknowns)])
            return (matrix.transpose().nullspace()*target).to_list()
        reduced,pivots = system.rref()
        if len(unknowns) in pivots:
            print("inconsistent at",d)
            return d
        free = [j for j in range(len(unknowns)) if j not in pivots]
        coeffs = [K.zero]*len(unknowns)
        for j,c in zip(free,(choices or {}).get(d,())):
            coeffs[j] = c
        matrix = reduced.to_list()
        for row,j in enumerate(pivots):
            coeffs[j] = -matrix[row][-1]-sum((matrix[row][l]*coeffs[l] for l in free),K.zero)
        assert all(sum((a*b for a,b in zip(row,coeffs)),row[-1])==K.zero for row in rows)
        for args,c in zip(unknowns,coeffs):
            add_word(*args,c)
            if c:
                selected[args[1]][args[2]] = c
    print("regular extension through",limit)
    if return_words:
        return selected
    return None


@cache
def word_on_power(i,j,n):
    r = max(0,(i+2*j+3)//4)
    if n < r:
        return {}
    terms = {n-r: falling(n,r)}
    for _ in range(j):
        nxt = {}
        for e,c in terms.items():
            nxt[e+1] = nxt.get(e+1,0)+e*c
            nxt[e-2] = nxt.get(e-2,0)-c
        terms = nxt
    return {e+4*r-i:c for e,c in terms.items() if c}


def act(words,n,bound):
    out = {}
    for (i,j),a in words.items():
        for e,c in word_on_power(i,j,n).items():
            assert e>=0
            if e<=bound:
                accumulate(out,e,a*c)
    return {e:c for e,c in out.items() if c}


def composite(left,right,n,bound,drop):
    out = {}
    for j,c in act(right,n,bound+drop).items():
        for e,b in act(left,j,bound).items():
            accumulate(out,e,b*c)
    return out


if __name__ == "__main__":
    choices = {}
    for deficit in (105,109):
        slot = deficit-42
        zero = run(deficit,choices,True)
        one = run(deficit,{**choices,slot:(K.zero,K.one)},True)
        assert len(zero)==len(one)==1 and zero!=one
        coeff = zero[0][0]/(zero[0][0]-one[0][0])
        choices[slot] = (K.zero,coeff)
    words = run(109,choices,return_words=True)
    pq = composite(words[4],words[3],0,0,4)
    qp = composite(words[3],words[4],0,0,3)
    constant = pq.get(0,K.zero)-qp.get(0,K.zero)
    radical = K.from_sympy(sqrt(6))
    expected = (K(18981639387766235619103591851451946381)
                -7749395205597536547543324349421319359*radical)/49437496980713581740000000
    assert constant == expected and constant != K.one
    for weight,op in words.items():
        cutoff = 96 if weight==4 else 79
        early = {key:c for key,c in op.items() if weight-4*key[0]-3*key[1]<=cutoff}
        for n in range(5):
            assert act(early,n,3 if weight==4 else 4)==act(op,n,3 if weight==4 else 4)
    print("constant term on 1:",K.to_sympy(constant))
