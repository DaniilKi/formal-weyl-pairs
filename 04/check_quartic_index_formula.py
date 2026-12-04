"""Test the factored index formula against exact characteristic-zero slopes and modular data."""
import gzip
import re
from fractions import Fraction
from math import prod
from pathlib import Path
import json
from flint import fmpq
from check_quartic_183_intersection import quartic_baseline

HERE=Path(__file__).parent

def shape(d):
    numerator=[-9,-5]+[3+16*i+4*j for i in range(6) for j in range(3)]
    denominator=[-19+48*i for i in range(9)]+[13+48*i for i in range(8)]
    return Fraction(prod(d+a for a in numerator),
                    (d+111)*(d+127)*prod(3*d+a for a in denominator))

def checked_slopes():
    F,_,_,_,_,root=quartic_baseline()
    certificate=gzip.decompress((HERE/'quartic_204_certificate.cocoa5.gz').read_bytes()).decode()
    slopes={d:F(re.search(fr'slope{k}:=([^;]*);',certificate)[1]) for d,k in ((69,13),(73,14))}
    trace=gzip.decompress((HERE/'quartic_207_trace_polynomial.txt.gz').read_bytes()).decode().strip()
    term=next(v for v in re.split(r' (?=[+-] )',trace) if 'C87x7' in v)
    last=F(term.replace(' ','').lstrip('+').removesuffix('*C87x7').replace('a','('+repr(root)+')'))
    slopes[77]=last*F(fmpq(77,3021))
    log=gzip.decompress((HERE/'quartic_211_repair.txt.gz').read_bytes()).decode().splitlines()
    slopes[81]=F(next(l[6:] for l in log if l.startswith('SLOPE ')))
    scaling={d:c/F(fmpq(str(shape(d)))) for d,c in slopes.items()}
    print("ratios of exact observed to predicted slopes, relative to 207",
          {d:repr(c/scaling[77]) for d,c in scaling.items()},flush=True)
    assert all(c==scaling[77] for c in scaling.values())
    return F,scaling[77]

if __name__=='__main__':
    F,scale=checked_slopes()
    from check_quartic_167_tangent import coefficients,rational
    p=1031
    residue=sum(rational(c,p)*712**i for i,c in enumerate(coefficients(repr(scale))))%p
    rows=json.loads((HERE/"quartic_424_slopes_mod1031.json").read_text())
    assert [r[0] for r in rows]==list(range(81,294,4))
    for d,slope,constant,repair in rows:
        assert rational(shape(d),p)*residue%p==slope
        assert (constant+slope*repair)%p==0
    print("all 54 successive slopes, inputs 81 through 293, match modulo 1031")
