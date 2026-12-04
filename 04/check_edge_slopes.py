"""Enumerate necessary common leading valuations for a fixed order gcd."""
from fractions import Fraction
from functools import cache


def possible(gcd):
    slopes=set()
    @cache
    def visit(i,v,last):
        if i==gcd:
            if v:
                slopes.add(Fraction(v,gcd))
            return
        # At a change to j the edge degree condition is j*(w-1)=N*(i*w-v).
        # The normalized weight divided by w-1 stays strictly above one.
        for j in range(i+1,gcd+1):
            for N in range(2,j):
                if j==N*i:
                    continue
                w=Fraction(j-N*v,j-N*i)
                u=v+(j-i)*w
                # The averaged polynomial primitive has degree 1 modulo the edge denominator.
                if w>last and u.denominator==1 and (N-1)%w.denominator==0:
                    visit(j,int(u),w)
    for k in range(1,gcd):
        # A coprime endpoint (k=1) has a pure derivative, hence exposed index one.
        for i in ([1] if k==1 else range(k,gcd+1)):
            visit(i,i-k,1)
    return sorted(slopes)


def terminal_data(d):
    """Overestimate terminal (normalized index, integer slope excess) at positive-weight ties."""
    from math import ceil, floor
    result=set()
    seen=set()

    def descend(i,v,L,start):
        state=(i,v,L,start)
        if state in seen:
            return
        seen.add(state)
        excess=L*(v-i)
        assert excess>0 and excess.denominator==1
        result.add((i,int(excess)))
        # Pure shifted powers leave i,v,L unchanged. Enumerating all lower
        # possible split weights also covers intervening pure translations.
        for e in range(1,i+1):
            for n in range(floor(L*e*v/i)+1,ceil(L*e*start)):
                w=Fraction(n,L*e)
                if (L*w).denominator!=e:
                    continue
                D=(i*w-v)/(w-1)
                N=i/D
                if N.denominator!=1 or N<2 or (1/D).denominator==1:
                    continue
                for multiplicity in range(floor(D)+1,i):
                    new_v=v+(multiplicity-i)*w
                    # Nonzero roots occur in complete e-element orbits.
                    if e*multiplicity<=i:
                        descend(multiplicity,new_v,L*e,w)
                    # If the heavy root is zero no field extension is required.
                    if (i-multiplicity)%e==0:
                        descend(multiplicity,new_v,L,w)

    for k in range(1,d):
        for i in ([1] if k==1 else range(k,d)):
            v=i-k
            for j in range(i+1,d+1):
                for N in range(2,j):
                    if j==N*i:
                        continue
                    w=Fraction(j-N*v,j-N*i)
                    if w<=1 or ((j-i)*w).denominator!=1:
                        continue
                    e=w.denominator
                    if (N-1)%e:
                        continue
                    D=Fraction(j,N)
                    # At the first tie the zero root has multiplicity i<D.
                    # All heavier roots are nonzero and consume e slots each.
                    for multiplicity in range(floor(D)+1,(j-i)//e+1):
                        descend(multiplicity,v+(multiplicity-i)*w,e,w)
    return sorted(result)


def passes_terminal_test(d,a,b):
    """A positive answer only means that the terminal denominator test survives."""
    from math import gcd
    for i,excess in terminal_data(d):
        denominator=(i*(a+b)-1)//gcd(i*(a+b)-1,excess)
        if a%denominator==0 or b%denominator==0:
            return True
    return False


if __name__=="__main__":
    for d in range(2,9):
        print(d,", ".join(map(str,possible(d))) or "none")
    assert possible(2)==[]
    assert possible(3)==[Fraction(1,3),Fraction(2)]
