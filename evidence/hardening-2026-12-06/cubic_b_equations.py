"""Reduced cubic equations over Q[L,a0,...,a24,b0,...,b7,c0,...,c3].

L is lambda*t^10, b0=t^2*b and c0=t^4*c. The default replay constructs
the twelve-coordinate vector field and its first scalar constraint.
"""
from math import comb
from flint import fmpq_mpoly_ctx, fmpq


class Equations:
    def __init__(self):
        groups = dict(a=25,b=11,c=9)
        names = ['L']+[f'{s}{k}' for s,count in groups.items() for k in range(count)]
        self.ring = fmpq_mpoly_ctx.get(tuple(names))
        self.g = self.ring.gens()
        self.ids = {name:i for i,name in enumerate(names)}
        self.zero, self.one = (self.ring.constant(n) for n in (0,1))
        self.flow = [None]*len(names)
        self.flow[0] = 10*self.g[0]
        for s,count in groups.items():
            for k in range(count-1):
                self.flow[self.ids[f'{s}{k}']] = self.var(s,k+1)

    def var(self,s,k):
        return self.g[self.ids[f'{s}{k}']]

    def E(self,f):
        v = self.zero
        for i,d in enumerate(f.degrees()):
            if d>0:
                assert self.flow[i] is not None, self.ring.name(i)
                v += self.flow[i]*f.derivative(i)
        return v

    def product(self,left,right,shift,minimum=0):
        """Euler product at angular powers >= minimum; exterior powers stripped."""
        out = {}
        for j,g in right.items():
            if not g:
                continue
            powers = [g]
            for i,f in left.items():
                if not f or i+j<minimum:
                    continue
                for k in range(min(i,i+j-minimum)+1):
                    if k==len(powers):
                        powers.append(self.E(powers[-1])+shift*powers[-1])
                    h = i+j-k
                    out[h] = out.get(h,self.zero)+comb(i,k)*f*powers[k]
        return out

    def raw(self):
        P = {}
        for j,z in enumerate((self.var('c',0),self.var('b',0),self.var('a',0),self.one)):
            poly = {0:z}
            for step in range(2*j):
                # The first j factors are (y)_j, which act on the test monomial.
                # The last j factors are (y+j-4+E_coeff)_j.
                offset = step % j
                left_factor = step >= j
                nxt = {}
                for h,co in poly.items():
                    extra = self.E(co)+(j-4-offset)*co if left_factor else -offset*co
                    nxt[h] = nxt.get(h,self.zero)+extra
                    nxt[h+1] = nxt.get(h+1,self.zero)+co
                poly = nxt
            for h,f in poly.items():
                P[h] = P.get(h,self.zero)+f
        pp = self.product(P,P,-4)
        cube = self.product(pp,P,-4,4)
        Q = {9:self.one}
        for j in reversed(range(9)):
            sq = self.product(Q,Q,-6,j+9)
            Q[j] = (cube.get(j+9,self.zero)-sq.get(j+9,self.zero))/2
        sq = self.product(Q,Q,-6,4)
        return [sq[h]-cube[h]-(self.g[0]/2 if h==4 else 0) for h in (8,6,4)]

    def companion(self):
        eight,six,four = self.raw()
        c4,c5,c6 = (self.ids[f'c{k}'] for k in (4,5,6))
        b8 = self.ids['b8']
        assert eight.derivative(c4) == fmpq(21,16)
        one_higher = self.E(eight)
        two_higher = self.E(one_higher)
        sub = list(self.g)
        sub[c4] = -fmpq(16,21)*eight.subs({c4:0})
        sub[c5] = -fmpq(16,21)*one_higher.subs({c5:0}).compose(*sub)
        r1,r2 = (row.subs({b8:0,c6:0}).compose(*sub) for row in (two_higher,six))
        sub[b8] = -1280*r1+84*r2
        sub[c6] = -1296*r1+85*r2
        self.flow[self.ids['c3']] = sub[c4]
        self.flow[self.ids['b7']] = sub[b8]
        assert self.E(sub[c4])==sub[c5] and self.E(sub[c5])==sub[c6]
        for s,first,last in (('b',8,10),('c',6,8)):
            for k in range(first,last):
                sub[self.ids[f'{s}{k+1}']] = self.E(sub[self.ids[f'{s}{k}']])
        assert not eight.compose(*sub) and not six.compose(*sub)
        return four.compose(*sub)

    def residuals(self,count=13):
        h = self.companion()
        for i in range(count):
            yield h
            if i+1<count:
                h = self.E(h)

    def separator(self):
        rows = list(self.residuals())
        for f in rows[:-1]:
            assert all(d==0 for d in f.degrees()[self.ids['a10']:self.ids['b0']])
        g = rows[-1]
        assert g.derivative(self.ids['a10']) == -(rows[0]+self.g[0]/2)/4
        assert all(d==0 for d in g.degrees()[self.ids['a11']:self.ids['b0']])
        # T = numerator/L in the quotient by the first twelve rows.
        numerator = 8*g.subs({self.ids['a10']:0})
        return rows[:-1], numerator


if __name__=='__main__':
    eq = Equations()
    rows,numerator = eq.separator()
    h = rows[0]
    print("companion b8, c4, H0 term counts",
          len(eq.flow[eq.ids['b7']]),len(eq.flow[eq.ids['c3']]),len(h))
    print("H0 inputs",[eq.ring.name(i) for i,d in enumerate(h.degrees()) if d])
    print("equation sizes",[len(f) for f in rows],"T numerator size",len(numerator))
