"""Reconstruct the normalized candidate partner for one regular polynomial seed."""
from math import comb

from check_quartic_regular import K, P, Q, accumulate, falling, product, regular_word, sqrt


def seed():
    words = {}
    for key,c in P.items():
        for term,v in regular_word(*key).items():
            accumulate(words,term,c*v)
    assert words.pop((1,0))==K.one
    assert all(i<=0 for (i,j),c in words.items() if c)
    # Subtract regular multiplication terms, giving P(1)=u in the terminal chart.
    return {(-i,j):c for (i,j),c in words.items() if j and c}


def reconstruct(p, b, limit):
    # Q_0(v)=v and Q_s(0) is b at s=1, zero thereafter.
    q = {(0,1):K.one}
    for s in range(1,limit+1):
        row = {}
        for (a,j),c in p.items():
            for (r,k),e in q.items():
                l = s-a-r
                if l<1 or l>max(j,k):
                    continue
                coef = (-1)**l*(comb(j,l)*falling(-r,l)-comb(k,l)*falling(-a,l))
                if coef:
                    accumulate(row,j+k-l,coef*c*e)
        if s==1 and b:
            q[s,0] = b
        for j,c in row.items():
            if c:
                q[s,j+1] = -c/(j+1)
    return q


def first_incompatibility(limit):
    p = seed()
    q0,q1 = (reconstruct(p,b,limit) for b in (K.zero,K.one))
    candidate = None
    for s,j in sorted(q0.keys()|q1.keys()):
        if j<=12:
            continue
        const = q0.get((s,j),K.zero)
        slope = q1.get((s,j),K.zero)-const
        if not slope and const:
            return s,j,"nonzero for every b"
        if slope:
            needed = -const/slope
            if candidate is not None and candidate!=needed:
                return s,j,"conflicting values of b"
            candidate = needed
    return None


if __name__ == "__main__":
    assert first_incompatibility(11)==(11,14,"nonzero for every b")
    p = seed()
    pp = {(1,0):K.one,**{(-a,j):c for (a,j),c in p.items()}}
    expected = (1438-82*K.from_sympy(sqrt(6)))/13125
    for b in (K.zero,K.one):
        q = reconstruct(p,b,11)
        assert q[11,14]==expected and expected
        assert all(q.get((-i,j))==c for (i,j),c in Q.items())
        qq = {(-a,j):c for (a,j),c in q.items()}
        pq,qp = product(pp,qq),product(qq,pp)
        for key in pq.keys()|qp.keys():
            if key[0]>=-11:
                assert pq.get(key,K.zero)-qp.get(key,K.zero)==(K.one if key==(0,0) else K.zero)
    print("Order 14 forced at u^-11; both direct normal-order commutator checks passed.")
    repair = (1438-82*K.from_sympy(sqrt(6)))/4875
    for (i,j),v in regular_word(-7,9).items():
        if j:
            accumulate(p,(-i,j),repair*v)
    for b in (K.zero,K.one):
        q = reconstruct(p,b,13)
        assert not q.get((11,14),K.zero)
        assert q[13,15] == (82*K.from_sympy(sqrt(6))-1438)/5625
    print("One free coefficient repairs the order-14 term but forces order 15 at u^-13.")
