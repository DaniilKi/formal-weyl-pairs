"""Read back the exact Lean literals and verify their 294 product identities over Q[z]."""
from pathlib import Path
import re
from flint import fmpq, fmpq_poly
from cubic_ranks import T, block, seeds

HERE = Path(__file__).resolve().parent


def coeffs(source):
    return fmpq_poly([fmpq(c) for c in source.split(",") if c])


def check_export(shape, seed):
    src=(HERE/("Repair"+shape+"Data.lean")).read_text("utf8")
    D=coeffs(re.search(r"def D : Coeffs := \[([^\]]+)\]",src)[1])
    H={(int(t),int(c),int(h)):coeffs(a) for t,c,h,a in re.findall(
        r"^  \| (\d+),(\d+),(\d+) => \[([^\]]*)\]",src,re.M)}
    assert D[0]>0 and all(c>=0 for c in D)
    for o in range(3):
        L=[block(seed,T+15+5*t,5*(o-t)) for t in range(o+1)]
        for n in range(7):
            for h in range(7):
                value=sum(L[t][n][c]*H.get((t,c,h),0) for t in range(o+1) for c in range(7))
                assert value==(D*n**(2*h) if o==2 else 0)
    print(shape,"all 147 identities verified from generated Lean literals; positive denominator degree",D.degree())


if __name__ == "__main__":
    for shape,seed in seeds():
        check_export(shape,seed)
