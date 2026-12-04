"""Solve successive finite modular systems, checking every normalized row at each endpoint."""
import argparse
import json
from pathlib import Path
from check_quartic_204_place import P,place,reconstruct
from check_quartic_origin_continuation import continue_seed

def run(limits,archive):
    point=None
    start=81
    for limit in limits:
        assert limit%4==0 and limit>=start+131
        point=reconstruct(limit,True,True,True,point,start)
        with archive.open('w', encoding='ascii') as f:
            json.dump(dict(prime=P,through=limit,nonpivot=point[2]),f,separators=(',',':'))
        print("all original equations verified through",limit,flush=True)
        start=limit-127

def verify(archive):
    data=json.loads(archive.read_text())
    assert data["prime"]==P
    scalar,ev,_=place(check_repair77=True)
    choices={int(d):{int(j):v for j,v in layer.items()} for d,layer in data["nonpivot"].items()}
    assert choices[77][6]==832 and choices[81][6]==294
    assert continue_seed(data["through"],choices,ev,scalar,lambda v:v%P,None,lambda n:n%P) is None
    print("independent replay through",data["through"],"modulo",P)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive',type=Path)
    parser.add_argument('limits',type=int,nargs='*')
    args=parser.parse_args()
    if args.limits:
        run(args.limits,args.archive)
    verify(args.archive)
