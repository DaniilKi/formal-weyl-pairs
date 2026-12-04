"""Project all normalized commutator equations together on the enlarged quartic slice."""
import argparse
import gzip
import json
import re
from fractions import Fraction
from pathlib import Path

from check_quartic_183_intersection import quartic_baseline
from check_quartic_prefix import response, substitute


def eliminate(rows,keep,record=None):
    pivots = []
    residual = {}
    for row, poly in sorted(rows.items()):
        for idx, change in pivots:
            poly = substitute(poly,idx,change)
        if not poly:
            continue
        nonlinear = {i for m in poly if len(m)>1 for i in m}
        eligible = {m[0] for m in poly if len(m)==1} - nonlinear - keep
        if eligible:
            idx = max(eligible)
            slope = poly.pop((idx,))
            if record is not None:record.append((row,idx,slope))
            change = {m:-c/slope for m,c in poly.items()}
            pivots.append((idx,change))
            residual = {r:q for r,p in residual.items() if (q:=substitute(p,idx,change))}
        else:
            residual[row] = poly
    return pivots,residual


def project(limit, output, archive=False, free65=False, extra_six=()):
    field, scalar, evaluate, base, _, _ = quartic_baseline()
    early = [(54,6),(57,6),(58,6),(61,6),(62,6),(63,7),(67,7)]
    if free65:
        early.append((65,6))
    early.extend((d,6) for d in extra_six if (d,6) not in early)
    coords = set(early) | {(d,7) for d in range(71,limit-33,4)}
    coords |= {(d,6) for d in range(66,limit-67,4)}
    keys, rows = response(field,scalar,evaluate,base,54,limit,coords)
    keep = {keys.index(key) for key in early}
    pivots,residual=eliminate(rows,keep)
    print("linear eliminations",len(pivots),"residual degrees",[r[0] for r in residual],flush=True)
    variables = sorted({i for p in residual.values() for m in p for i in m})
    names = {i:f'x{keys[i][0]}' for i in variables}
    assert len(names)==len(set(names.values()))
    def polynomial(p):
        return '+'.join('('+re.sub(r'(\d+/\d+)(?=\*a)',r'(\1)',repr(c))+')'
                        + ''.join('*'+names[i] for i in m) for m,c in p.items())
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    modulus='+'.join(f'({Fraction(v)})*a^{i}' for i,v in enumerate(data['quartic_modulus']))
    lines=['Use P ::= QQ[a];',f'K:=NewQuotientRing(P,ideal({modulus}));',
           'R:=NewPolyRing(K,"'+','.join(names.values())+'"); use R;']
    lines+=['L:=['+',\n'.join(polynomial(p) for p in residual.values())+'];',
            'J:=ideal(L);','B:=GBasis(J); PrintLn "unit ",B=[one(R)];',
            'If IsZeroDim(J) And B<>[one(R)] Then PrintLn "length ",len(QuotientBasis(J)); EndIf;']
    if archive:
        assert set(variables) == keep and len(keys) == len(pivots)+len(keep)
        lines[2]=lines[2].replace('"); use',f'",LexMat({len(keep)}),0); use')
        lines+=['u:=x67; M:=[g | g In B And LPP(g)=u^6];',
                'If len(M)<>1 Or deg(gcd(M[1],deriv(M[1],u)))<>0 Then error("sextic shape failed"); EndIf;',
                'PrintLn "MODULUS ",M[1];']
        for i in variables:
            lines += [f'c{i}:=NF({names[i]},J);']
            names[i]=f'c{i}'
        for i,expr in reversed(pivots):
            lines += [f'c{i}:=NF('+ (polynomial(expr) or 'zero(R)') +',J);']
            names[i]=f'c{i}'
        for i,(d,j) in enumerate(keys):
            lines += [f'PrintLn "CHANGE {d} {j} ",c{i};']
    output.write_text('\n'.join(lines),encoding='ascii')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('limit',type=int)
    parser.add_argument('output',type=Path)
    parser.add_argument('--archive',action='store_true')
    parser.add_argument('--free65',action='store_true')
    parser.add_argument('--extra-six',type=int,nargs='*',default=[])
    args=parser.parse_args()
    project(args.limit,args.output,args.archive,args.free65,args.extra_six)
