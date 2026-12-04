"""Compare the ordinary equations through 208 with the independent fifteenth trace."""
import argparse
import gzip
from pathlib import Path

def build(trace, rows, output):
    program = trace.read_text().split('s207:=', 1)[0]
    equations = rows.read_text().split('L:=[', 1)[1].split('];', 1)[0]
    program += 'L208:=[' + equations + '];\n'
    program += """
If len(L208)<>21 Then error("row count"); EndIf;
If ideal([L208[i] | i In 1..20])<>J Then error("earlier compatibility ideal"); EndIf;
If NF(L208[21]-trace15,J)<>0 Then error("trace disagrees with original row"); EndIf;
s207:=deriv(trace15,x77);
If IsConstant(s207)=false Or s207=0 Then error("repair slope"); EndIf;
fix207:=NF(x77-trace15/s207,J);
If deriv(fix207,x77)<>0 Then error("implicit repair"); EndIf;
J208:=ideal(L208);
If J208<>J+ideal(x77-fix207) Then error("repair ideal"); EndIf;
If len(QuotientBasis(J208))<>6 Then error("fiber length"); EndIf;
PrintLn "SLOPE ",s207;
PrintLn "REPAIR77 ",fix207;
PrintLn "Six exact solutions through 208";
"""
    with gzip.open(output,'wt',encoding='ascii') as f:
        f.write(program)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('trace','rows','output'):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    build(args.trace,args.rows,args.output)
