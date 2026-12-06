"""Reconstruct the origin test from P alone in ordinary differential order."""
from math import factorial, comb
from pathlib import Path
import re

from flint import fmpq as Q, fmpq_mat, fmpq_poly


R = fmpq_poly([0, 1])
SEED = Path(__file__).resolve().parent / "CubicFormalSeed.lean"   # bundle copy (original: conjecture-E/agent3/lean/CubicFormalSeed.lean)


def physical_prefix(section):
    text = SEED.read_text(encoding="utf-8").split("namespace " + section, 1)[1]
    terms = {}
    for layer, name in enumerate(("p0", "p5", "p10")):
        expression = re.search(r"def " + name + r" .*? := (.*)", text).group(1)
        top_down = re.findall(r"\((-?\d+(?:/\d+)?)\)", expression)
        assert len(top_down) == expression.count("*x") + 1
        poly = fmpq_poly([Q(c) for c in reversed(top_down)])
        values = [poly(k) for k in range(poly.degree()+1)]
        for j in range(len(values)):
            if values[0]:
                terms[layer,j] = values[0]/factorial(j)
            values = [b-a for a,b in zip(values, values[1:])]
    return terms


def multiply(A, B, right_shift, step, limit, floor):
    """t^(shift + grade*step + i) D^i, also for negative i and symbolic step."""
    out = {}
    for (g,i), a in A.items():
        for (h,j), b in B.items():
            if g+h > limit:
                continue
            power = right_shift + h*step + j
            factor = Q(1)
            for k in range(i+j-floor+1):
                key = g+h, i+j-k
                out[key] = out.get(key, 0) + a*b*factor
                if k == i:
                    break
                factor = factor * (i-k) * (power-k) / (k+1)
    return {k:v for k,v in out.items() if v}


def euler_rows(P, step, limit):
    root = {(0,3): Q(1)}
    for i in range(2,-7,-1):
        square = multiply(root, root, -2, step, limit, i+3)
        for g in range(limit+1):
            error = P.get((g,i+3),Q(0)) - square.get((g,i+3),Q(0))
            if error:
                root[g,i] = error/2
    partner = multiply(P, root, -2, step, limit, 0)
    square = multiply(partner, partner, -6, step, limit, 4)
    cube = multiply(multiply(P,P,-4,step,limit,0),P,-4,step,limit,4)
    # Convert the completed differential rows to coefficients of E^8,E^6,E^4.
    rows = [Q(0),Q(0),Q(0)]
    fall = fmpq_poly([1])
    for j in range(19):
        coeff = square.get((limit,j),0) - cube.get((limit,j),0)
        for k,target in enumerate((8,6,4)):
            rows[k] += coeff*fall[target]
        fall *= R-j
    return rows


def displacement(P, step, limit, boosts):
    changed = dict(P)
    for g, add in boosts.items():
        changed[g,0] = changed.get((g,0),0)+add
    return [a-b for a,b in zip(euler_rows(changed,step,limit),euler_rows(P,step,limit))]


def grade_ten(P):
    l = displacement(P,5,2,{2:1})
    plus = displacement(P,5,2,{1:1})
    minus = displacement(P,5,2,{1:-1})
    return fmpq_mat([[v,(p-n)/2,(p+n)/2] for v,p,n in zip(l,plus,minus)])


def check(name):
    P = physical_prefix(name)
    base = {k:v for k,v in P.items() if k[0]==0}
    # Grade 1 here means a first-order dual variation at arbitrary distance R.
    first_rows = displacement(base,R,1,{1:1})
    indicial = first_rows[0]
    expected = (Q(21,16)*(R-6)*(R-5)**2*(R-4) if name == "Consecutive"
                else Q(3,16)*(R-5)**2*(7*R**2-70*R+152))
    assert indicial == expected
    common = first_rows[0].gcd(first_rows[1]).gcd(first_rows[2])
    assert common == ((R-4)*(R-5)*(R-6) if name=="Consecutive" else R-5)
    for distance in (4,6):
        plus = displacement(base, distance, 2, {1:1})
        minus = displacement(base, distance, 2, {1:-1})
        assert (plus[1]+minus[1])/2 == -Q(3,4)
    mat = grade_ten(P)
    truncated = {k:v for k,v in P.items() if k[0]<2}
    assert grade_ten(truncated) == mat
    assert mat.det() == (Q(363285,128) if name=="Consecutive" else -Q(317925,128))
    print(name, "symbolic indicial factors", indicial.factor(),
          "grade-ten determinant", mat.det(), "unchanged after dropping P10")


if __name__ == "__main__":
    for section in ("Consecutive", "Gapped"):
        check(section)
    assert [comb(j,2) for j in range(6,1,-1)] == [15,10,6,3,1]
    assert [comb(j,5) for j in range(9,4,-1)] == [126,56,21,6,1]
