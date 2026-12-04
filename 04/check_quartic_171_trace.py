"""Read the momentum-27 compatibility condition at deficit 171 from the first operator."""
import re
from flint import fmpz
from check_quartic_167_trace import ordinary_principal, trace_value, graph_ring, continue_seed, correction_matrix

def projection(k=6, return_change=False, archive="quartic_168_tower.json.gz", symbolic_only=False):
    cutoff=4*k+32
    keys = [(d,j) for d in range(17,cutoff+1) for j in range(len(correction_matrix(d)[3]))
            if j not in correction_matrix(d)[4]]
    names = [f'C{d}x{j}' for d,j in keys]
    evaluate,scalar,R = graph_ring(names)
    choices = {}
    for (d,j),v in zip(keys,R.gens()[3:]):
        choices.setdefault(d,{})[j] = v
    pair = []
    assert continue_seed(cutoff,choices,evaluate,scalar,lambda x:x,None,lambda n:R(fmpz(n)),terminal_pair=pair) is None
    value = trace_value(ordinary_principal(pair[0],R,k+1,k+3),R,k)
    terms = repr(value)
    active = [name for name in names if re.search(r'\b'+name+r'\b',terms)]
    print("support",active,"characters",len(terms),flush=True)
    if symbolic_only:
        return value
    if k == 8:
        assert not value
        return value
    expected = {6:'C46x6',7:'C50x6',9:'C63x7'}
    latest = expected[k]
    assert active[-1] == latest
    from check_quartic_octic_archive import read_archive
    from pathlib import Path
    from fractions import Fraction
    data,point,_,_,fix,decode = read_archive(Path(__file__).with_name(archive))
    def archived(s):
        return decode([s,'0','0','0'])
    vals = dict(zip(['X','A','S'],(archived(data['seed_coordinates'][j]) for j in (0,3,15))))
    vals.update({n:point.get(d,{}).get(j,fix(0)) for n,(d,j) in zip(names,keys)})
    variables = dict(zip(['X','A','S',*names],R.gens()))
    pattern = r'(X|A|S|C\d+x\d+)(?:\^(\d+))?'
    rad = archived(data['sqrt6'])
    def lift(c):
        # FLINT writes a coefficient in 1,a with a^2=6.
        out = fix(0)
        for term in re.findall(r'[+-]?[^+-]+',repr(c).replace(' ','')):
            num = term.replace('*a','').replace('a','')
            f = Fraction({'':'1','-':'-1','+':'1'}.get(num,num))
            out += (rad if 'a' in term else fix(1))*fix(f.numerator)/fix(f.denominator)
        return out
    slope = R.base_ring(0)
    restored = R(0)
    at_archive = fix(0)
    for term in re.split(r' (?=[+-] )',terms):
        term = term.replace(' ','').lstrip('+')
        factors = re.findall(pattern,term)
        c = R.base_ring(re.sub(pattern,'1',term))
        sym, numeric = R(c),lift(c)
        for name,e in factors:
            power = int(e or 1)
            sym *= variables[name]**power
            for _ in range(power):
                numeric *= vals[name]
        restored += sym
        at_archive += numeric
        if latest in [name for name,e in factors]:
            assert factors == [(latest,'')]
            slope += c
    assert restored == value and slope
    print("constant slope",repr(slope),"archive trace nonzero",bool(at_archive),flush=True)
    if k == 9 and archive == "quartic_176_tower.json.gz":
        assert at_archive*(fix(1)/at_archive) == fix(1)
        print("all archived prefixes through 63 fail the 183 trace",flush=True)
    if k == 6 and archive == "quartic_168_tower.json.gz":
        assert at_archive*(fix(1)/at_archive) == fix(1)
        print("the archived prefix through 46 cannot extend through 171",flush=True)
    if return_change:
        return -at_archive/lift(slope)
    return value
if __name__ == "__main__":
    import sys
    projection(int(sys.argv[1]) if len(sys.argv)>1 else 6)
