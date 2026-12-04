"""Universal characteristic-zero propagation on the affine three-dimensional seed scheme."""
from functools import cache
import sympy as sp
from flint import fmpq,fmpq_poly,fmpz
from flint.types._gr import gr_nf_ctx,gr_gr_mpoly_ctx
from check_quartic_origin_continuation import continue_seed
from check_quartic_seed_family import variables,test

def graph_ring(extra=(),seed_values=None):
    G=test(16,15,return_basis=True)
    J=sp.groebner(list(G),*variables[::-1],domain=G.domain)
    field=gr_nf_ctx.new(fmpq_poly([-6,0,1]))
    ring=gr_gr_mpoly_ctx.new(field,['X','A','S',*extra])
    @cache
    def scalar(c):
        out=field(0)
        for r in c.to_list():
            out=out*field.gen()+field(fmpq(int(r.numerator),int(r.denominator)))
        return ring(out)
    def terms(monomials,order):
        total=ring(0)
        for m,c in monomials:
            coeff=scalar(c)
            for x,e in zip(order,m):
                if e: coeff*=point[x]**e
            total+=coeff
        return total
    point=dict(zip([variables[i] for i in (0,3,15)],ring.gens()))
    if seed_values is not None:
        assert len(seed_values)==3
        point={x:(point[x] if v is None else ring(field(v))) for x,v in zip(point,seed_values)}
    for g in J.polys:
        lead=g.LM().as_expr()
        assert lead not in point
        rep=g.rep.to_dict().copy()
        assert rep.pop(g.monoms()[0])==G.domain.one
        point[lead]=-terms(rep.items(),variables[::-1])
    assert len(point)==18
    assert all(not terms(g.rep.to_dict().items(),variables) for g in G.polys)
    return (lambda p:terms(p.to_dict().items(),variables)), scalar, ring

def run(limit=105):
    ev,scalar,ring=graph_ring()
    first=continue_seed(limit,{},ev,scalar,lambda a:a,None,lambda n:ring(fmpz(n)))
    print("first nonzero polynomial residual",first[:2] if first else None,flush=True)
    return first

def late(limit=125,early=()):
    shifts=tuple(range(71,limit-33,4))
    names=[f'B{i}' for i in range(len(shifts))]
    early_names=[f'E{i}' for i in range(len(early))]
    ev,scalar,ring=graph_ring(early_names+names)
    generators=ring.gens()[3+len(early):]
    choices={d:{7:v} for d,v in zip(shifts,generators)}
    for (d,j),v in zip(early,ring.gens()[3:]):
        choices.setdefault(d,{})[j]=v
    residual={}
    continue_seed(limit,choices,ev,scalar,lambda a:a,residual,lambda n:ring(fmpz(n)))
    import re
    repairs=[]
    remaining={}
    for (d,key),v in sorted(residual.items()):
        # Split the canonical polynomial into its constant and affine parts.
        # Rebuild it in the same exact ring to verify the extraction.
        coeff=[ring(0) for _ in range(1+len(names))]
        gen=dict(zip(["X","A","S",*early_names,*names],ring.gens()))
        pattern=r"(X|A|S|[EB][0-9]+)(?:\^([0-9]+))?"
        for term in re.split(r" (?=[+-] )",repr(v)):
            term=term.replace(" ","").lstrip("+")
            monomial=ring(ring.base_ring(re.sub(pattern,"1",term)))
            idx=0
            for name,exponent in re.findall(pattern,term):
                degree=int(exponent or 1)
                if name in names:
                    assert not idx and degree==1
                    idx=names.index(name)+1
                else:
                    monomial*=gen[name]**degree
            coeff[idx]+=monomial
        assert coeff[0]+sum(c*g for c,g in zip(coeff[1:],generators))==v
        value=coeff[0]+sum(c*b for c,b in zip(coeff[1:],repairs))
        if d in range(105,limit+1,4) and key[1]==25:
            n=len(repairs)
            diagonal=coeff[n+1]
            assert diagonal and not any(coeff[n+2:])
            inverse=ring(1/ring.base_ring(repr(diagonal)))
            assert inverse*diagonal==1
            repairs.append(-value*inverse)
        else:
            assert not any(coeff[len(repairs)+1:])
            if value:
                remaining[d,key]=value
    print("triangular repairs",len(repairs),"remaining rows",sorted(remaining),flush=True)
    for k,v in remaining.items():
        print("remaining",k,"characters",len(repr(v)),repr(v)[:180])
    return repairs,remaining

if __name__=="__main__":
    repairs,remaining=late()
    assert len(repairs)==6 and not remaining
