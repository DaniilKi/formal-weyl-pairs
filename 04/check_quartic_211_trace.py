"""Evaluate the independent two-root detector before the row-211 repair."""
from check_quartic_204_place import P, reconstruct
from check_quartic_origin_continuation import continue_seed
from check_quartic_resonant_trace import detect, ordinary

def check():
    scalar, ev, choices = reconstruct(210, True)
    pair, errors = [], {}
    continue_seed(211, choices, ev, scalar, lambda x: x%P, errors,
                  lambda n: n%P, terminal_pair=pair)
    value, trace, multiplier = detect(16, P, *(ordinary(op,P) for op in pair))
    assert value and errors == {(211,(-73,27)):value}
    print("unrepaired 211 row, trace, multiplier:",value,trace,multiplier,flush=True)

if __name__=='__main__':
    check()
