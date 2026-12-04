"""Check which late inputs can change the trace tests at deficits 199 and 203."""
import argparse
import re
from pathlib import Path

from flint import fmpq_poly
from flint.types._gr import gr_nf_ctx
from check_quartic_171_trace import projection


def check(power, expression):
    field = gr_nf_ctx.new(fmpq_poly([-6,0,1]))
    active = set(re.findall(r'C\d+x\d+',expression))
    early, middle, late = (f'C{4*power+17}x6', f'C{4*power+22}x6', f'C{4*power+27}x7')
    assert {v for v in active if int(v[1:].split('x')[0])>=4*power+17} == {early,middle,late}
    assert ('C73x6' if power==13 else 'C69x6') not in active
    def slope(name):
        terms=[t for t in re.split(r' (?=[+-] )',expression) if re.search(r'\b'+name+r'\b',t)]
        assert len(terms)==1
        term=terms[0].replace(' ','').lstrip('+')
        assert term.endswith('*'+name)
        value=field(term.removesuffix('*'+name))
        assert value
        return value
    base=slope(late)
    ratios=tuple(repr(slope(v)/base) for v in (early,middle,late))
    print(147+4*power,early,middle,late,ratios,flush=True)
    expected={13:('2647/799','-107/51','1'),14:('151/45','-19/9','1')}
    assert ratios == expected[power]
    return ratios


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cached-directory',type=Path)
    args=parser.parse_args()
    for power in (13,14):
        expr=(args.cached_directory/f'quartic-trace-k{power}.txt').read_text() if args.cached_directory else repr(projection(power,symbolic_only=True))
        check(power,expr)
