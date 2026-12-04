"""Evaluate the 199 and 203 trace tests on all six characteristic-zero 196 points."""
import argparse
import gzip
import json
import re
from pathlib import Path

from check_quartic_183_intersection import quartic_baseline
from check_quartic_prefix import response
from check_quartic_joint_projection import eliminate
from check_quartic_171_trace import projection


def build(output, cached=None, varying=False, test207=False):
    F,scalar,ev,base,seed,_=quartic_baseline()
    keep_keys=[(54,6),(57,6),(58,6),(61,6),(62,6),(63,7),(65,6),(67,7)]
    if varying or test207:keep_keys.extend([(69,6),(73,6)])
    if test207:keep_keys.append((77,6))
    coords=set(keep_keys)|{(d,7) for d in range(71,156,4)}|{(d,6) for d in range(66,139 if test207 else 135,4)}
    keys,rows=response(F,scalar,ev,base,54,156,coords)
    keep={keys.index(k) for k in keep_keys}
    pivots,_=eliminate(rows,keep)
    formula=dict(pivots)
    assert all(keys[i][0]<=122 for i in formula)
    data=json.loads(gzip.decompress(Path(__file__).with_name('quartic_176_tower.json.gz').read_bytes()))
    cert=gzip.decompress(Path(__file__).with_name('quartic_196_free65_certificate.cocoa5.gz').read_bytes()).decode()
    header=cert.split('B:=GBasis(J);')[0]
    if varying:
        header=header.replace('"x65,x54','"x73,x69,x65,x54').replace('LexMat(8)','LexMat(10)')
    if test207:
        old=gzip.decompress(Path(__file__).with_name('quartic_204_certificate.cocoa5.gz').read_bytes()).decode()
        previous=old.split('newRows:=[',1)[1].split('];',1)[0]
        header=old.split('R:=',1)[0]+'R:=NewPolyRing(K,"x77,x73,x69,x65,x54,x57,x61,x62,x63,x67,x58",LexMat(11),0); use R;\nJ:=ideal(['+previous+']);'
    lines=[header]
    def cocoa(s):
        return re.sub(r'(\d+/\d+)(?=\*a)',r'(\1)',s)
    names={i:f'x{keys[i][0]}' for i in keep}
    def coordinate(i):
        if i not in names:
            terms=[]
            for mon,c in formula[i].items():
                terms.append('('+cocoa(repr(c))+')'+''.join('*'+coordinate(j) for j in mon))
            name=f'v{i}'
            lines.append(name+':=NF('+('+'.join(terms) or 'zero(R)')+',J);')
            names[i]=name
        return names[i]
    for k in ((15,) if test207 else (13,14)):
        trace=(cached/f'quartic-trace-k{k}.txt').read_text() if cached else repr(projection(k,symbolic_only=True))
        def translate(m):
            n=m.group()
            if n in ['X','A','S']:return '('+cocoa(repr(seed[{'X':0,'A':3,'S':15}[n]]))+')'
            if n=='a':return '('+cocoa(data['sqrt6'])+')'
            d,j=map(int,n[1:].split('x'))
            c=base.get(d,{}).get(j,F(0))
            change=coordinate(keys.index((d,j))) if (d,j) in keys else '0'
            return '('+cocoa(repr(c))+'+'+change+')'
        expression=re.sub(r'\b(?:a|X|A|S|C\d+x\d+)\b',translate,trace)
        expression=re.sub(r'(\d+/\d+)(?=\*)',r'(\1)',expression)
        if varying or test207:
            lines += [f'trace{k}:=NF('+expression+',J);']
            continue
        lines+=['vTrace:=NF('+expression+',J);',
                f'If IsZero(vTrace) Then error("unexpected zero trace at {147+4*k}"); EndIf;',
                f'PrintLn "{147+4*k} vanishes ",IsZero(vTrace);']
    if test207:
        lines+=['s207:=deriv(trace15,x77); PrintLn "207 slope ",s207;']
    elif varying:
        lines+=['PrintLn "199 slopes ",deriv(trace13,x69)," / ",deriv(trace13,x73);',
                'PrintLn "203 slopes ",deriv(trace14,x69)," / ",deriv(trace14,x73);']
    output.write_text('\n'.join(lines),encoding='ascii')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    p.add_argument('--cached-directory',type=Path)
    p.add_argument('--varying',action='store_true')
    p.add_argument('--test-207',action='store_true')
    args=p.parse_args()
    build(args.output,args.cached_directory,args.varying,args.test_207)
