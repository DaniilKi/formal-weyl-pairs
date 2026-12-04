"""Reconstruct and multiply the degree-eight polynomial (16,12) approximant."""
from functools import cache
import gzip
import json
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpz
from flint.types._gr import gr_nf_ctx
from check_quartic_prefix import extension,continue_seed
from check_quartic_seed_plane import ordinary_check

def read_archive(path):
    data=json.loads(gzip.decompress(Path(path).read_bytes()))
    F=gr_nf_ctx.new(fmpq_poly([fmpq(v) for v in data["quartic_modulus"]]))
    if "second_quadratic" in data:
        B=extension(F,*(F(v) for v in data["first_quadratic"]))
        base_int=lambda n:B(F(fmpz(n)))
        E=extension(base_int,*(B(F(a),F(b)) for a,b in data["second_quadratic"]))
        embed=lambda c:E(B(c))
        decode=lambda v:E(B(F(v[0]),F(v[1])),B(F(v[2]),F(v[3])))
    else:
        E=extension(F,*(F(v) for v in data["quadratic_coefficients"]))
        embed=E
        decode=lambda v:E(F(v[0]),F(v[1]))
    root=F(data["sqrt6"])
    assert root**2==6
    @cache
    def scalar(v):
        c=F(0)
        for r in v.to_list():
            c=c*root+F(fmpq(int(r.numerator),int(r.denominator)))
        return embed(c)
    seed=[F(v) for v in data["seed_coordinates"]]
    assert len(seed)==18
    def evaluate(poly):
        value=E()
        for m,c in poly.items():
            term=scalar(c)
            for e,x in zip(m,seed):
                if e:term*=embed(x**e)
            value+=term
        return value
    point={int(d):{int(j):decode(v) for j,v in layer.items()}
           for d,layer in data["nonpivot"].items()}
    fix=lambda n:embed(F(fmpz(n)))
    return data,point,evaluate,scalar,fix,decode

def verify(path):
    data,point,evaluate,scalar,fix,decode=read_archive(path)
    residual={}
    pair=[]
    limit=data["cutoff"]
    continue_seed(limit,point,evaluate,scalar,lambda c:c,residual,fix,terminal_pair=pair)
    if "defects" in data:
        from ast import literal_eval
        expected={literal_eval(k):decode(v) for k,v in data["defects"].items()}
        assert residual==expected and all(d>data.get('valid_through',168) for d,_ in residual)
        key=(limit,(-(limit+81)//4,27))
        c=residual[key]
        assert c*(fix(1)/c)==fix(1)
    else:
        key=(limit,tuple(data["residual_monomial"]))
        c=decode(data["residual_coefficient"])
        assert c and residual=={key:c}
    assert key[1][1]==27 and (limit-135)%4==0
    return ordinary_check(pair,c,fix,(limit-135)//4)

if __name__=="__main__":
    import sys
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("quartic_octic_166.json.gz"))
