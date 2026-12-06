"""Recover the cubic repair determinants and the seven needed columns of the adjugate.

Read the rational seed from the Lean definitions. No reference to the old
matrix code, seed solver, degree-77 data, or modular arithmetic is needed.
"""
from functools import cache
from pathlib import Path
import re
from flint import fmpq, fmpq_mat, fmpq_poly
from sympy import Poly, symbols


OWNER = Path(__file__).resolve().parent
T = fmpq_poly([0, 1])


def seeds():
    source = (OWNER / "CubicFormalSeed.lean").read_text(encoding="utf8")
    x = symbols("x")
    for shape in ("Consecutive", "Gapped"):
        block = source.split("namespace " + shape + "\n")[1].split("end " + shape)[0]
        polynomials = {}
        for name, expression in re.findall(r"def ([pq]\d+) \(x : ℚ\) : ℚ := ([^\n]+)", block):
            terms = Poly(expression, x).all_coeffs()
            polynomials[name] = fmpq_poly([fmpq(str(v)) for v in reversed(terms)])
        assert len(polynomials) == 10
        yield shape, polynomials


def check_seed(rows, scalar):
    for d in range(0, 21, 5):
        out = fmpq_poly()
        for i in range(0, d + 1, 5):
            j = d - i
            p, q = rows[f"p{i}"], rows[f"q{j}"]
            out += p(T + j - 6) * q - q(T + i - 4) * p
        assert out == (scalar if d == 10 else 0)


def block(rows, distance, offset):
    """Evaluate centered directions after translating both monomial exponents."""
    p, q = rows[f"p{offset}"], rows[f"q{offset}"]
    s, u = distance - 4, distance - 6
    a, b = offset - 4, offset - 6
    result = []
    for y in range(7):
        x = (y + 9 - distance - offset) * fmpq(1,2)
        # The correction sees one of y+b,y-b or y+a,y-a.
        result.append([(y+b)**j * q(x) - (y-b)**j * q(x+s) for j in (0, 2, 4)] +
                      [(y-a)**j * p(x+u) - (y+a)**j * p(x) for j in (1, 3, 5, 7)])
    return result


def interpolate(values, stride=1, start=0):
    basis, result = fmpq_poly([1]), fmpq_poly()
    for k in range(len(values)):
        result += values[0] * basis
        values = [b-a for a, b in zip(values, values[1:])]
        basis = basis * (T-start-k*stride) / ((k+1)*stride)
    return result


def audit(shape, rows):
    check_seed(rows, fmpq(-351 if shape == "Consecutive" else -6831, 56))
    responses = cache(lambda d,k: block(rows,d,k))
    degrees = (45, 51, 96, 141)
    samples = [[] for _ in degrees]
    cofactors = [[] for _ in range(19*7)]
    # The residual is represented by its coefficients of y^(2j). This
    # Vandermonde change of basis exposes cancellations in the inverse.
    rhs = fmpq_mat([[(i-12)**(2*j) if i >= 12 else 0 for j in range(7)] for i in range(19)])
    for n in range(max(degrees)+1):
        r = 15+5*n
        m = responses(r,0)
        a = [row + [0]*6 for row in m[:6]]
        b = [v + w[:6] for v,w in zip(responses(r,5),responses(r+5,0))]
        front = [row + [0]*6 for row in a+b[:6]]
        tail = [v+w[:6]+z[:6] for v,w,z in zip(responses(r,10),responses(r+5,5),responses(r+10,0))]
        matrices = ([row[:6] for row in m[:6]],m,a+b,front+tail)
        for index, (data, degree) in enumerate(zip(matrices, degrees)):
            if n <= degree:
                matrix = fmpq_mat(data)
                samples[index].append(matrix.det())
        if n <= 135:
            entries = (matrix.solve(rhs)*samples[-1][-1]).entries()
            for seq, value in zip(cofactors, entries):
                seq.append(value)
    for size, values in zip((6,7,13,19),samples):
        det = interpolate(values,5,15)
        print(shape, size, "determinant degree", det.degree(), flush=True)
        if size in (7,13):
            assert det == 0
        else:
            assert det.degree() == (30 if size==6 else 77)
            # Positive constant term and nonnegative coefficients in r-15 suffice.
            shifted = det(T+15)
            assert shifted[0] > 0 and all(c >= 0 for c in shifted)
    # Each minor drops a column of degree at least six, giving bound 135.
    polys = [interpolate(v,5,15) for v in cofactors]
    by_column = [max(p.degree() for p in polys[j::7]) for j in range(7)]
    print(shape, "adjugate degrees for y^0, ..., y^12", by_column, flush=True)
    assert by_column == list(range(84,97,2))
    weights = [max(p.degree()-77-2*j for j,p in enumerate(row) if p)
               if any(row) else None for row in (polys[7*i:7*i+7] for i in range(19))]
    allowed = [5,3,1,7,5,3,1] + 2*[5,3,1,7,5,3]
    assert all(w is None or w <= bound for w,bound in zip(weights, allowed))
    print(shape, "verified bounds 5-p and 8-q for each centered basis direction")
    # Direct 21-by-7 identities in Q[r], including the two discarded rows.
    # This check relies on neither the ranks nor degree bounds for cofactors.
    h = [polys[7*i:7*i+7] for i in range(19)]
    top = [v+[0]*12 for v in block(rows,T,0)]
    mid = [v+w[:6]+[0]*6 for v,w in zip(block(rows,T,5),block(rows,T+5,0))]
    bot = [v+w[:6]+z[:6] for v,w,z in zip(block(rows,T,10),block(rows,T+5,5),block(rows,T+10,0))]
    for i,row in enumerate(top+mid+bot):
        for j in range(7):
            value = sum(c*h[t][j] for t,c in enumerate(row))
            assert value == (det*(i-14)**(2*j) if i >= 14 else 0)
    print(shape, "verified all 147 polynomial identities in Q[r]")
    return h, det


if __name__ == "__main__":
    for shape, rows in seeds():
        audit(shape, rows)
