"""Certify that every exact 204 pivot permits specialization at (1031,712,851)."""
import gzip
import json
from fractions import Fraction
from math import prod
from pathlib import Path
from check_quartic_joint_projection import eliminate
from check_quartic_prefix import response
from check_quartic_183_intersection import quartic_baseline
from check_quartic_167_tangent import coefficients, rational
from check_quartic_204_place import reconstruct, P


def verify():
    F,sc,ev,base,_,_=quartic_baseline()
    early=[(54,6),(57,6),(58,6),(61,6),(62,6),(63,7),(65,6),(67,7),(69,6),(73,6)]
    coords=set(early)|{(d,7) for d in range(71,168,4)}|{(d,6) for d in range(66,135,4)}
    keys,rows=response(F,sc,ev,base,54,204,coords)
    trace=[]
    solved,left=eliminate(rows,{keys.index(k) for k in early},trace)
    def reduce(v):
        return sum(rational(q,P)*712**i for i,q in enumerate(coefficients(repr(v))))%P
    _,_,actual=reconstruct()
    changes={i:(actual.get(d,{}).get(j,0)-reduce(base.get(d,{}).get(j,F(0))))%P
             for i,(d,j) in enumerate(keys)}
    def value(poly):
        return sum(reduce(c)*prod(changes[i] for i in mon) for mon,c in poly.items())%P
    assert len(solved)==len(trace)==43 and len(left)==20
    certificate=[]
    for (row,idx,slope),(i,expr) in zip(trace,solved):
        assert i==idx and reduce(slope) and value(expr)==changes[i]
        certificate.append((row[0],keys[i],reduce(slope),changes[i]))
    assert all(value(eq)==0 for eq in left.values())
    print('43 characteristic-zero pivots are units; all specialized formulas agree',flush=True)
    target=Path(__file__).with_name('quartic_204_pivot_reduction.json')
    target.write_text(json.dumps(certificate,indent=1),encoding='ascii')


if __name__=='__main__':verify()
